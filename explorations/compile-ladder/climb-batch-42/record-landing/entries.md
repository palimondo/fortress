<!-- The record-landing workflow's evidence of the entries: each FACTS and POSITIONS entry that cc98657cc..bde02a523 added, changed or removed (the batch 42, landed at a2c2e06c7, and the landing's own steps to bde02a523), written by evidence.py. -->

# The entries that the range changed

- The batch, cc98657cc..a2c2e06c7: 54 entries: F-53, F-119, F-133, F-140, F-146, F-181, F-182, F-222, F-240, F-264, F-333, F-347, F-354, F-356, F-373, F-386, F-406, F-435, F-446, F-451, F-456, F-479, F-482, F-483, F-490, F-492, F-493, F-502, F-503, F-507, F-512, F-516, F-521, F-523, F-525, F-532, F-536, F-537, F-539, F-540, F-547, F-548, F-549, F-550, F-551, F-552, F-553, F-554, F-555, F-556, F-557, F-558, F-559, P-102
- After the landing, a2c2e06c7..bde02a523: 0 entries
- Now over 600 characters: 51 of 54: F-53, F-119, F-133, F-140, F-146, F-181, F-182, F-240, F-264, F-333, F-347, F-354, F-356, F-373, F-386, F-406, F-435, F-446, F-451, F-456, F-479, F-482, F-483, F-490, F-492, F-493, F-502, F-503, F-507, F-512, F-516, F-521, F-523, F-525, F-532, F-536, F-537, F-539, F-540, F-547, F-548, F-549, F-550, F-553, F-554, F-555, F-556, F-557, F-558, F-559, P-102

Each entry below: its size at the base, at the landing and now, its section now, its line at the base and now, the history blocks of the range (oldest first, each with who wrote it and its note), and the report sections that it or a block cites, as numbers [S1], [S2] ... into the last part, "The cited sections". Print an entry's whole history with `facts-extract.sh 'history:F-N'`.

## F-53, changed

- Size: at the base 1904 characters; at the landing 1904 characters; now 1904 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-53 **At the last landed gate, climb batch 41's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 41's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

Now:

- F-53 **At the last landed gate, climb batch 42's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 42's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-18 23:34Z · rewritten · by climb batch 42 commit stage: the last landed gate is climb batch 42's: compile-ladder/climb-batch-42/gate/distance.txt '#total 0' and '#crash none', checker-count.txt '#total 0' and '#crash none'

## F-119, changed

- Size: at the base 2661 characters; at the landing 2661 characters; now 2661 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-119 **The library declares `+`, `-`, `MIN` and `MAX` between an array and a number as sixteen generic declarations, the scalar extension, and declares `+` and `-` with a number also as two functional methods of trait `Vector`.** The sixteen are the four operators between an `Array[\T,I\]` and a scalar `T`, in both orders, answering the unsized `Array[\T,I\]`, and the same four between a `Matrix[\T,n,m\]` and a `T`, in both orders, answering the sized `Matrix[\T,n,m\]`. At `Array`, `T` is bounded by `Number` and `AdditiveGroup[\T\]` for `+` and `-`, by `Number` and `StandardMin[\T\]` for `MIN`, and by `Number` and `StandardMax[\T\]` for `MAX`; `I` is bounded by `Index`. At `Matrix`, `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, and also by `StandardMin[\T\]` for `MIN` and by `StandardMax[\T\]` for `MAX`. At a `Vector[\T,n\]`, trait `Vector` declares `+` and `-` with the vector first as functional methods answering `Vector[\T,n\]` (`Library/FortressLibrary.fsi:1790-1791`; `one_library_tests/SizedScalarExtensionVectorChecked`). Not declared at a `Vector`: `+` and `-` with the number first, and `MIN` and `MAX` in either order. As top-level sized declarations P-45's positional rule refuses them beside the unsized block (F-75); as functional methods, a trait's number-first `+` breaks the Meet Rule beside the library's number-first `+` of an array unless the trait excludes `HasRank` (`tests/GenericTraitNumberFirstOperatorWalk.fss`; walk's reading of a generic trait's functional methods, F-252), and both paths refuse `MIN` and `MAX` under a method condition on the trait's parameter (R-1342). At a number type that a program declares, the two `Vector` methods run, and the eight declarations between a `Matrix` and a number raise `CastError` (F-264, the operators that cast and those built by `tabulate`). The bounds are read in `Library/FortressLibrary.fsi`. Gated by `tests/ArrayScalarExtension.fss`, `tests/ArrayOperatorsBesideLibrary.fss`, `one_library_tests/SizedScalarExtensionChecked`, `one_library_tests/SizedScalarExtensionVectorChecked` and `tests/SizedScalarExtensionWalk.fss`. The second imports the fixture `test_library/ArrayOperatorVocabulary`, which declares two overloads each of `MINMAX`, `+` and juxtaposition over the library's arrays. Walk checks such overloads against the library's only on a cold cache (F-269). So a pass of that test shows that they coexist with the library only if the run started from an empty cache. Detail: `reviews/library-scalar-extension-review.md`, change 1, the block's origin; the `Matrix` four, `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

Now:

- F-119 **The library declares `+`, `-`, `MIN` and `MAX` between an array and a number as sixteen generic declarations, the scalar extension, and declares `+` and `-` with a number also as two functional methods of trait `Vector`.** The sixteen are the four operators between an `Array[\T,I\]` and a scalar `T`, in both orders, answering the unsized `Array[\T,I\]`, and the same four between a `Matrix[\T,n,m\]` and a `T`, in both orders, answering the sized `Matrix[\T,n,m\]`. At `Array`, `T` is bounded by `Number` and `AdditiveGroup[\T\]` for `+` and `-`, by `Number` and `StandardMin[\T\]` for `MIN`, and by `Number` and `StandardMax[\T\]` for `MAX`; `I` is bounded by `Index`. At `Matrix`, `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, and also by `StandardMin[\T\]` for `MIN` and by `StandardMax[\T\]` for `MAX`. At a `Vector[\T,n\]`, trait `Vector` declares `+` and `-` with the vector first as functional methods answering `Vector[\T,n\]` (`Library/FortressLibrary.fsi:1802-1803`; `one_library_tests/SizedScalarExtensionVectorChecked`). Not declared at a `Vector`: `+` and `-` with the number first, and `MIN` and `MAX` in either order. As top-level sized declarations P-45's positional rule refuses them beside the unsized block (F-75); as functional methods, a trait's number-first `+` breaks the Meet Rule beside the library's number-first `+` of an array unless the trait excludes `HasRank` (`tests/GenericTraitNumberFirstOperatorWalk.fss`; walk's reading of a generic trait's functional methods, F-252), and both paths refuse `MIN` and `MAX` under a method condition on the trait's parameter (R-1342). At a number type that a program declares, the two `Vector` methods run, and the eight declarations between a `Matrix` and a number raise `CastError` (F-264, the operators that cast and those built by `tabulate`). The bounds are read in `Library/FortressLibrary.fsi`. Gated by `tests/ArrayScalarExtension.fss`, `tests/ArrayOperatorsBesideLibrary.fss`, `one_library_tests/SizedScalarExtensionChecked`, `one_library_tests/SizedScalarExtensionVectorChecked` and `tests/SizedScalarExtensionWalk.fss`. The second imports the fixture `test_library/ArrayOperatorVocabulary`, which declares two overloads each of `MINMAX`, `+` and juxtaposition over the library's arrays. Walk checks such overloads against the library's only on a cold cache (F-269). So a pass of that test shows that they coexist with the library only if the run started from an empty cache. Detail: `reviews/library-scalar-extension-review.md`, change 1, the block's origin; the `Matrix` four, `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-18 21:53Z · rewritten · by climb batch 42 gather: citations re-mapped through git diff -U0 cc98657cc4 HEAD -- Library/FortressLibrary.fsi, by rungs A's and C's hunks above

Report sections that the entry cites: [S1] `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

## F-133, changed

- Size: at the base 2527 characters; at the landing 2527 characters; now 2527 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-133 **The one library's scalar ranges are over `ZZ32` alone, plain and strided, and a mapped range is indexed by `ZZ32`.** It builds P-77 (scalar ranges over `ZZ32` only). In the interpreter's library, a range that reaches `ZZ32`'s minimum or maximum has the right size and elements, with no overflow, strided ones included, where a difference of its bounds leaves `ZZ32` (`tests/StridedSpanWalk.fss`); such a strided range still raises `IntegerOverflow` under walk in some of its operations (R-1474). A strided range `a:b:c` is declared `Range[\ZZ32\]`, which is no generator, so the compiled checker refuses `seq(a:b:c)` (R-661, with its workaround); for that reason `SUFFIX_SUM` on a `ZZ32` array loops over `seq((0 # (|x| - 1)).reverse)`. Under walk, the full sequential ranges' `map` answers a `SimpleMappedSeqIndexed`, whose elements may be of any type, whose own `reverse` is a `SimpleMappedIndexed` over the range's reverse: `seq(0:6:2).map(fn x => x + 1).reverse.asString` prints `mapped(7,5,3,1)`. On the compiled path, the compiler library has no strided range (R-514), and its range `IN` and `=` are always `false` (R-479, R-481). When the compiled checker reads the one library, a `case` with no comparison operator, whose clauses' values are typed by a type variable bounded by a `Contains` type or by a union of them, never matches (R-480, the comparison by `=` where the specification gives ∈); over the compiler library the checker picks ∈. Open defect, read in the code and shown by no run: the strided split's midpoint, `midAmt = ((hi BITAND (BITNOT (split DOTMINUS 1))) - 1) - lo` (`Library/RangeInternals.fss:1580`), can leave `ZZ32` in a parallel reduction or loop over a strided range whose span leaves `ZZ32` and that has many elements. Gated by `tests/RangeZZ32RungJ.fss`, `tests/RangeBoundsRungO.fss`, `tests/SeqRangeTopRungO.fss` and `tests/RangeEmptyHashRungO.fss`; the mapped reverse by `tests/RangeDeclarations.fss`; `SUFFIX_SUM`'s values under walk by `tests/IntegerOrderNumerals.fss`. Detail: `compile-ladder/rung-ranges-zz32/REPORT.md` sections 4 and 10; for the strided range's construction and R-1474, `compile-ladder/rung-library-grain-knob/REPORT.md`, "1. What changed and why", and `SKEPTIC.md` beside it, "The fixes"; for the strided split's midpoint, the same `REPORT.md`, "11. Defects and their homes"; for the mapped reverse, `compile-ladder/rung-library-arrays-strings/REPORT.md` section 1, item 3; for `SUFFIX_SUM`, `compile-ladder/rung-library-slips/REPORT.md` sections 1 and 6.

Now:

- F-133 **The one library's scalar ranges are over `ZZ32` alone, plain and strided, and a mapped range is indexed by `ZZ32`.** It builds P-77 (scalar ranges over `ZZ32` only). In the interpreter's library, a range that reaches `ZZ32`'s minimum or maximum has the right size and elements, with no overflow, strided ones included, where a difference of its bounds leaves `ZZ32` (`tests/StridedSpanWalk.fss`); such a strided range still raises `IntegerOverflow` under walk in some of its operations (R-1474). A strided range `a:b:c` is declared `Range[\ZZ32\]`, which is no generator, so the compiled checker refuses `seq(a:b:c)` (R-661, with its workaround); for that reason `SUFFIX_SUM` on a `ZZ32` array loops over `seq((0 # (|x| - 1)).reverse)`. Under walk, the full sequential ranges' `map` answers a `SimpleMappedSeqIndexed`, whose elements may be of any type, whose own `reverse` is a `SimpleMappedIndexed` over the range's reverse: `seq(0:6:2).map(fn x => x + 1).reverse.asString` prints `mapped(7,5,3,1)`. On the compiled path, the compiler library has no strided range (R-514), and its range `IN` and `=` are always `false` (R-479, R-481). When the compiled checker reads the one library, a `case` with no comparison operator, whose clauses' values are typed by a type variable bounded by a `Contains` type or by a union of them, never matches (R-480, the comparison by `=` where the specification gives ∈); over the compiler library the checker picks ∈. Open defect, read in the code and shown by no run: the strided split's midpoint, `midAmt = ((hi BITAND (BITNOT (split DOTMINUS 1))) - 1) - lo` (`Library/RangeInternals.fss:1595`), can leave `ZZ32` in a parallel reduction or loop over a strided range whose span leaves `ZZ32` and that has many elements. Gated by `tests/RangeZZ32RungJ.fss`, `tests/RangeBoundsRungO.fss`, `tests/SeqRangeTopRungO.fss` and `tests/RangeEmptyHashRungO.fss`; the mapped reverse by `tests/RangeDeclarations.fss`; `SUFFIX_SUM`'s values under walk by `tests/IntegerOrderNumerals.fss`. Detail: `compile-ladder/rung-ranges-zz32/REPORT.md` sections 4 and 10; for the strided range's construction and R-1474, `compile-ladder/rung-library-grain-knob/REPORT.md`, "1. What changed and why", and `SKEPTIC.md` beside it, "The fixes"; for the strided split's midpoint, the same `REPORT.md`, "11. Defects and their homes"; for the mapped reverse, `compile-ladder/rung-library-arrays-strings/REPORT.md` section 1, item 3; for `SUFFIX_SUM`, `compile-ladder/rung-library-slips/REPORT.md` sections 1 and 6.

History blocks of the range:

- Written by the gather: 2026-12-18 21:53Z · rewritten · by climb batch 42 gather: citations re-mapped through git diff -U0 cc98657cc4 HEAD -- Library/RangeInternals.fss, by rung C's hunks above

Report sections that the entry cites: [S2] `compile-ladder/rung-library-grain-knob/REPORT.md`, "1. What changed and why"; [S3] `REPORT.md`, "11. Defects and their homes".

## F-140, changed

- Size: at the base 1736 characters; at the landing 1788 characters; now 1788 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-140 **A `nat` or `int` size outside its kind's range is refused, by the compiled checker and by walk.** The compiled checker refuses one that is a literal or folded from literals; walk refuses one at run time, where it binds it to a static parameter. The range is 0 to 4294967295 for `nat`, and `ZZ32`'s range for `int`. It builds P-40, the curator's decision that sizes are checked, which sets this range. The compiled class loader checks no size that it computes at instantiation against its kind (R-675). A size read as a value converts as a numeral does (P-40, P-173): a `ZZ32` where it is a size, refused statically where the checker knows it and it does not fit, and otherwise an `IntegerOverflow` where the value is made. The checker refuses it only as a written static argument of the unit's own generic function (`compiler_tests/XXXSizeAsValueTooLargeRefused.test`); a size that it infers at the call, a method's, an imported function's or an object's, and a size written at a name of several declarations compile and raise `IntegerOverflow` (R-1408). Walk departs at a size of 2^31 or more: it is a `ZZ64` under walk (F-20; R-387, walk's unconverted return); the compiled path raises `IntegerOverflow` there (`compiler_tests/SizeAsValueOverflowCompiled`). The checker types a size read as a value `ZZ32` (F-67). Gated by `compiler_tests/XXXNatRangeChecker`, `XXXNatArithRangeChecker` and `NatRtBigSize`, which compiles and dispatches in-range sizes above 2^31-1, and by `tests/XXXNatBeyondNN32Walk`, `XXXIntBeyondZZ32Walk`, `XXXIntBelowZZ32Walk`, `XXXNatArithProductWalk` and `XXXNatArithSumWalk`; each `XXX` test passes because its program is refused. Detail: `compile-ladder/rung-size-range/REPORT.md` sections 6 and 12.

Now:

- F-140 **A `nat` or `int` size outside its kind's range is refused, by the compiled checker and by walk.** The compiled checker refuses one that is a literal or folded from literals; walk refuses one at run time, where it binds it to a static parameter. The range is 0 to 4294967295 for `nat`, and `ZZ32`'s range for `int`. It builds P-40, the curator's decision that sizes are checked, which sets this range. The compiled class loader refuses to make a class at a size outside its parameter's kind (`Naming.refusedInstance`; `compiler_tests/NatArithBeyondRun`). A size read as a value converts as a numeral does (P-40, P-173): a `ZZ32` where it is a size, refused statically where the checker knows it and it does not fit, and otherwise an `IntegerOverflow` where the value is made. The checker refuses it only as a written static argument of the unit's own generic function (`compiler_tests/XXXSizeAsValueTooLargeRefused.test`); a size that it infers at the call, a method's, an imported function's or an object's, and a size written at a name of several declarations compile and raise `IntegerOverflow` (R-1408). Walk departs at a size of 2^31 or more: it is a `ZZ64` under walk (F-20; R-387, walk's unconverted return); the compiled path raises `IntegerOverflow` there (`compiler_tests/SizeAsValueOverflowCompiled`). The checker types a size read as a value `ZZ32` (F-67). Gated by `compiler_tests/XXXNatRangeChecker`, `XXXNatArithRangeChecker` and `NatRtBigSize`, which compiles and dispatches in-range sizes above 2^31-1, and by `tests/XXXNatBeyondNN32Walk`, `XXXIntBeyondZZ32Walk`, `XXXIntBelowZZ32Walk`, `XXXNatArithProductWalk` and `XXXNatArithSumWalk`; each `XXX` test passes because its program is refused. Detail: `compile-ladder/rung-size-range/REPORT.md` sections 6 and 12.

History blocks of the range:

- Written by the gather: 2026-12-18 21:35Z · rewritten · from `explorations/compile-ladder/rung-size-conditions-step-one/REPORT.md`, "1. What changed and why" · by climb batch 42 gather: rung Z record.md, Sentences of FACTS made false: F-140 (cites [S4])

## F-146, changed

- Size: at the base 1294 characters; at the landing 1287 characters; now 1287 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-146 **The compiled checker accepts arithmetic in a size.** It builds P-55, the curator's decision on arithmetic in a size. Two sizes are the same where their written forms match once each operation on numerals is computed. They differ only where they are two different numerals or two different size parameters, so the checker calls a `typecase` clause unreachable that walk reaches at equal arguments, where two size parameters are not known to differ: an instance may make a parameter equal to what it is compared with (F-176, the specification's identity of sizes), as the team's Q&A reads a parameter (`Specification/appendices/internal-document.tex:162-163`) (R-683). Any other pair, such as a size name against a numeral, or two operations written differently, is not known to differ. Neither path infers a static parameter that a parameter type writes inside an operation (R-767): no solver of sizes is built, a worker's choice (`compile-ladder/rung-checker-four-rows/REPORT.md`, "9. Decisions, each with the ways not taken", 7). The compiled class loader checks no size that it computes against its kind's range (F-140, R-675). Gated by `compiler_tests/NatArith*`. Detail: `compile-ladder/rung-size-expressions/REPORT.md` section 1, "Item 15, 15a with its part (b)", and section 12.

Now:

- F-146 **The compiled checker accepts arithmetic in a size.** It builds P-55, the curator's decision on arithmetic in a size. Two sizes are the same where their written forms match once each operation on numerals is computed. They differ only where they are two different numerals or two different size parameters, so the checker calls a `typecase` clause unreachable that walk reaches at equal arguments, where two size parameters are not known to differ: an instance may make a parameter equal to what it is compared with (F-176, the specification's identity of sizes), as the team's Q&A reads a parameter (`Specification/appendices/internal-document.tex:162-163`) (R-683). Any other pair, such as a size name against a numeral, or two operations written differently, is not known to differ. Neither path infers a static parameter that a parameter type writes inside an operation (R-767): no solver of sizes is built, a worker's choice (`compile-ladder/rung-checker-four-rows/REPORT.md`, "9. Decisions, each with the ways not taken", 7). The compiled class loader refuses a size that it computes outside its kind's range (F-140). Gated by `compiler_tests/NatArith*`. Detail: `compile-ladder/rung-size-expressions/REPORT.md` section 1, "Item 15, 15a with its part (b)", and section 12.

History blocks of the range:

- Written by the gather: 2026-12-18 21:35Z · rewritten · from `explorations/compile-ladder/rung-size-conditions-step-one/REPORT.md`, "1. What changed and why" · by climb batch 42 gather: rung Z record.md, Sentences of FACTS made false: F-146 (cites [S4])

Report sections that the entry cites: [S5] `compile-ladder/rung-checker-four-rows/REPORT.md`, "9. Decisions, each with the ways not taken".

## F-181, changed

- Size: at the base 1282 characters; at the landing 1432 characters; now 1432 characters, over 600.
- Section now: "The territory map".

At the base:

- F-181 **The code generator compiles a function, method, object or trait declaration that carries a `where` clause in its own header, and emits nothing for the clause.** The clause's constraints are the checker's. The code generator refuses every function or method with a contract (R-701). A trait's or object's contract does not reach that refusal: the disambiguator drops it (R-781). F-255 says how each path reads a `where` clause on an `extends` entry (R-774). A trait whose `comprises` clause lists a type at a `where`-clause size, of `NatParam`'s shape, compiles, and a call that opens its value to the size runs (F-456, the compiled call at an opened size). Where a generic type that such a clause lists gives a member's body, the member compiles too, through the kind environment (F-384). A function's or method's own clause that introduces a `where`-clause variable compiles, and the compiled call dies (R-867). Tests: `compiler_tests/WhereBoundFunctionCompiled`, `WhereBoundMethodCompiled`, `WhereBoundObjectCompiled`, `WhereBoundTraitMethodCompiled`, `ComprisesWhereFunctionalMethodCompiled`; `XXXFunctionContractCodeGeneration`; the `NatOpenRun` pair; the `XXXWhereVariableCallCompiled` pair. Detail: `compile-ladder/rung-codegen-where/REPORT.md`, sections 1, 2 and 5.

Now:

- F-181 **The code generator compiles a function, method, object or trait declaration that carries a `where` clause in its own header, and emits nothing for the clause but a trait's or object's size conditions, which it writes into the template's translation data for the class loader (`NamingCzar.addSizeConditions`).** The clause's constraints are the checker's. The code generator refuses every function or method with a contract (R-701). A trait's or object's contract does not reach that refusal: the disambiguator drops it (R-781). F-255 says how each path reads a `where` clause on an `extends` entry (R-774). A trait whose `comprises` clause lists a type at a `where`-clause size, of `NatParam`'s shape, compiles, and a call that opens its value to the size runs (F-456, the compiled call at an opened size). Where a generic type that such a clause lists gives a member's body, the member compiles too, through the kind environment (F-384). A function's or method's own clause that introduces a `where`-clause variable compiles, and the compiled call dies (R-867). Tests: `compiler_tests/WhereBoundFunctionCompiled`, `WhereBoundMethodCompiled`, `WhereBoundObjectCompiled`, `WhereBoundTraitMethodCompiled`, `ComprisesWhereFunctionalMethodCompiled`; `XXXFunctionContractCodeGeneration`; the `NatOpenRun` pair; the `XXXWhereVariableCallCompiled` pair. Detail: `compile-ladder/rung-codegen-where/REPORT.md`, sections 1, 2 and 5.

History blocks of the range:

- Written by the gather: 2026-12-18 21:35Z · rewritten · from `explorations/compile-ladder/rung-size-conditions-step-one/REPORT.md`, "1. What changed and why" · by climb batch 42 gather: rung Z record.md, Sentences of FACTS made false: F-181 (cites [S4])

## F-182, changed

- Size: at the base 1047 characters; at the landing 1023 characters; now 1023 characters, over 600.
- Section now: "The territory map".

At the base:

- F-182 **Both paths refuse a `type` alias, a `test` declaration of the form `test Id[gens] = Expr`, and a `property` declaration, in the index builder that both paths run.** At top level, `IndexBuilder`'s match on a declaration answers `TypeAlias`, `TestDecl` and `PropertyDecl` with an internal error, `bug("Not yet implemented: " + d)` (`scala_src/typechecker/IndexBuilder.scala`). Each row holds its case's messages, the forms inside an object among them (inside an object, a `test` declaration does not parse): the type alias R-18, the `test` declaration R-121, and the `property` declaration R-122. R-18 observes the type alias under walk, `typecheck` and `compile`, and R-122 the top-level `property` declaration under walk and `compile`; the `test` declaration is observed under walk, and on the compiled path by reading, from the shared index builder. A function with the `test` modifier is another form, and it runs under `fortress test` (R-120, measured). Evidence: the three rows; `explorations/aliases-units-report.md`, "Q1.3 Probes".

Now:

- F-182 **Both paths refuse a `test` declaration of the form `test Id[gens] = Expr` and a `property` declaration, in the index builder that both paths run.** At top level, `IndexBuilder`'s match on a declaration answers `TestDecl` and `PropertyDecl` with an internal error, `bug("Not yet implemented: " + d)` (`scala_src/typechecker/IndexBuilder.scala`). Each row holds its case's messages, the forms inside an object among them (inside an object, a `test` declaration does not parse): the `test` declaration R-121, and the `property` declaration R-122. R-122 observes the top-level `property` declaration under walk and `compile`; the `test` declaration is observed under walk, and on the compiled path by reading, from the shared index builder. A function with the `test` modifier is another form, and it runs under `fortress test` (R-120, measured). A type alias no longer reaches the index builder in a component: it expands before (F-549). Evidence: the two rows; `explorations/aliases-units-report.md`, "Q1.3 Probes".

History blocks of the range:

- Written by the gather: 2026-12-18 21:31Z · rewritten · from `explorations/compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why" · by climb batch 42 gather: rung A record.md, sentences made false: the type alias dropped, R-18 fixed (cites [S6])

Report sections that the entry cites: [S7] `explorations/aliases-units-report.md`, "Q1.3 Probes".

## F-222, changed

- Size: at the base 533 characters; at the landing 546 characters; now 546 characters.
- Section now: "Landed semantics".

At the base:

- F-222 **Walk computes a power in a size exactly, as the compiled path does.** Walk refuses a negative exponent, which can come only from a static parameter. A power beyond its parameter's kind is refused at binding, as any size is (F-140, the range of a size). On the compiled path the class loader checks no size that it computes (F-140), and a negative exponent stops it with a Java exception (R-675). Gated by `tests/NatArithPowerWalk` and `NatPower*Walk`. Detail: `compile-ladder/rung-popl-examples/REPORT.md` sections 3 and 6.

Now:

- F-222 **Walk computes a power in a size exactly, as the compiled path does.** Walk refuses a negative exponent, which can come only from a static parameter. A power beyond its parameter's kind is refused at binding, as any size is (F-140, the range of a size). On the compiled path the class loader refuses a computed size outside its kind (F-140); what a negative exponent does there no run shows since that change. Gated by `tests/NatArithPowerWalk` and `NatPower*Walk`. Detail: `compile-ladder/rung-popl-examples/REPORT.md` sections 3 and 6.

History blocks of the range:

- Written by the gather: 2026-12-18 21:35Z · rewritten · from `explorations/compile-ladder/rung-size-conditions-step-one/REPORT.md`, "1. What changed and why" · by climb batch 42 gather: rung Z record.md, Sentences of FACTS made false: F-222 (cites [S4])

## F-240, changed

- Size: at the base 976 characters; at the landing 976 characters; now 976 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-240 **The checker's count stage takes about 80 s and its distance stage 165 s at the last landed gate, climb batch 41's.** The count table records no seconds, so its time is read from the file times of the gate's log. Those are the times of `checker-count/javac.txt` and `checker-count/run.txt`, and nothing ran beside the count stage. The distance table's `#seconds` row gives 165 s for its 14 components, 102 s of them for `FortressLibrary`. The stages ran on a 2.30 GHz Intel Xeon with 4 CPUs, as the table's `#machine` row gives. The distance stage started at a load of 0.09, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load and on a like host. Source: the file times of the gate's log, and `compile-ladder/climb-batch-41/gate/distance.txt`. Detail, for how load lengthens a stage: `reviews/batch-16-review.md`, section 2.

Now:

- F-240 **The checker's count stage takes about 90 s and its distance stage 172 s at the last landed gate, climb batch 42's.** The count table records no seconds, so its time is read from the file times of the gate's log. Those are the times of `checker-count/javac.txt` and `checker-count/run.txt`, and nothing ran beside the count stage. The distance table's `#seconds` row gives 172 s for its 14 components, 106 s of them for `FortressLibrary`. The stages ran on a 2.10 GHz Intel Xeon with 4 CPUs, as the table's `#machine` row gives. The distance stage started at a load of 0.40, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load and on a like host. Source: the file times of the gate's log, and `compile-ladder/climb-batch-42/gate/distance.txt`. Detail, for how load lengthens a stage: `reviews/batch-16-review.md`, section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-18 23:34Z · rewritten · by climb batch 42 commit stage: count stage: the file times of the gate's log, checker-count/javac.txt 23:12:20 to checker-count/run.txt 23:13:49, 89 s, step 7's log written before the stage's start; distance stage: compile-ladder/climb-batch-42/gate/distance.txt '#seconds 172 FortressLibrary 106', '#machine nproc=4; Intel(R) Xeon(R) Processor @ 2.10GHz; ... load at start 0.40', its first line's 14 components

## F-264, changed

- Size: at the base 2351 characters; at the landing 2351 characters; now 2351 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-264 **In the interpreter's library, eighteen `Vector` and `Matrix` operators and three branches of the array factories get their declared type through the function `cast`, and so does the sub-array that `Array2`'s column and row subscripts pass to `Col` and `Row`.** `cast[\T\](x)` returns `x` if it has type `T`, and raises `CastError` if not (`Library/FortressLibrary.fss`). The operators are `Vector`'s `+`, binary and unary `-`, `scale` and `pmul`, and `Matrix`'s `+`, binary and unary `-`, `scale` and `pmul`, and the scalar extension's eight `+`, `-`, `MIN` and `MAX` between a `Matrix` and a scalar (F-119). Each builds its result with the inherited `map` or `ivmap`, typed `Array1` or `Array2`, and so through `replica`, the method that makes an array of the same layout. The factory branches are those of `__builtinFactory1`, `__immutableFactory1` and `__builtinFactory2` for an array whose lowest indices are 0, each cast to its factory's declared result type. The subscripts are `a[:, j]` and `a[i, :]`. Each builds its sub-array with a range subscript, which answers an unsized `Array`, and the cast gives it the sized `Array2` that the field of `Col` or `Row` takes. Seven bodies build with `fill` or `tabulate` and need no cast, since `Vector` and `Matrix` redeclare those two at their own type (F-158): the factories `vector(v)`, `tabulatedVector` and `matrix(v)`, `Matrix`'s `rmul` and `lmul`, and `Vector`'s `+` and `-` with a number (`Library/FortressLibrary.fss:2809-2810`; `tests/VectorOwnNumberScalarWalk.fss`, and compiled `one_library_tests/OneLibraryVectorOwnNumberScalar`). So the compiled checker accepts all these bodies (the distance stage). Under walk the first ten operators' casts hold at the eight number types (`tests/VectorMatrixCastsWalk.fss`). A `Vector` whose `replica` answers an array that is not a `Vector`, or a `Matrix` whose `replica` answers one that is not a `Matrix`, raises `CastError` at the first ten operators; this was observed in the rung's review, and no test asserts it. A `Matrix` at a number type that a program declares raises `CastError` at each operator that casts to `Matrix` (R-1356). Detail: `compile-ladder/rung-array-sites/REPORT.md` sections 1 and 5 (each change with its sites; walk's runs); `compile-ladder/rung-array-sites/SKEPTIC.md` section 3, finding 3 (the `CastError` case).

Now:

- F-264 **In the interpreter's library, eighteen `Vector` and `Matrix` operators and three branches of the array factories get their declared type through the function `cast`, and so does the sub-array that `Array2`'s column and row subscripts pass to `Col` and `Row`.** `cast[\T\](x)` returns `x` if it has type `T`, and raises `CastError` if not (`Library/FortressLibrary.fss`). The operators are `Vector`'s `+`, binary and unary `-`, `scale` and `pmul`, and `Matrix`'s `+`, binary and unary `-`, `scale` and `pmul`, and the scalar extension's eight `+`, `-`, `MIN` and `MAX` between a `Matrix` and a scalar (F-119). Each builds its result with the inherited `map` or `ivmap`, typed `Array1` or `Array2`, and so through `replica`, the method that makes an array of the same layout. The factory branches are those of `__builtinFactory1`, `__immutableFactory1` and `__builtinFactory2` for an array whose lowest indices are 0, each cast to its factory's declared result type. The subscripts are `a[:, j]` and `a[i, :]`. Each builds its sub-array with a range subscript, which answers an unsized `Array`, and the cast gives it the sized `Array2` that the field of `Col` or `Row` takes. Seven bodies build with `fill` or `tabulate` and need no cast, since `Vector` and `Matrix` redeclare those two at their own type (F-158): the factories `vector(v)`, `tabulatedVector` and `matrix(v)`, `Matrix`'s `rmul` and `lmul`, and `Vector`'s `+` and `-` with a number (`Library/FortressLibrary.fss:2821-2822`; `tests/VectorOwnNumberScalarWalk.fss`, and compiled `one_library_tests/OneLibraryVectorOwnNumberScalar`). So the compiled checker accepts all these bodies (the distance stage). Under walk the first ten operators' casts hold at the eight number types (`tests/VectorMatrixCastsWalk.fss`). A `Vector` whose `replica` answers an array that is not a `Vector`, or a `Matrix` whose `replica` answers one that is not a `Matrix`, raises `CastError` at the first ten operators; this was observed in the rung's review, and no test asserts it. A `Matrix` at a number type that a program declares raises `CastError` at each operator that casts to `Matrix` (R-1356). Detail: `compile-ladder/rung-array-sites/REPORT.md` sections 1 and 5 (each change with its sites; walk's runs); `compile-ladder/rung-array-sites/SKEPTIC.md` section 3, finding 3 (the `CastError` case).

History blocks of the range:

- Written by the gather: 2026-12-18 21:53Z · rewritten · by climb batch 42 gather: citations re-mapped through git diff -U0 cc98657cc4 HEAD -- Library/FortressLibrary.fss, by rungs A's and C's hunks above

## F-333, changed

- Size: at the base 2808 characters; at the landing 2808 characters; now 2808 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-333 **The one library's arrays hold their elements in a Java-backed store in a field, which walk answers with its own `AtomicArray`.** `NativeArray` is a plain component: `PrimitiveArray` and `PrimImmutableArray` hold a `JavaArrayStore` of `FortressLibrary` in the field `mem` and read through `cast[\T\]`, and `PrimImmutableRR64Array` holds a `JavaRR64ArrayStore`. `PrimImmutableRR64Array` is in the api, and no factory chooses it (P-84, arrays stored unboxed; P-192, array decision A: the loader's layout by the element type's representation). The stores' 7 bindings name `nativeHelpers/arrayOps` over the compiled `FortressArrayStore`, an `Object[]`, and `FortressRR64ArrayStore`, a `double[]`; NamingCzar's walk-world table reads the two classes as the two traits. Every array that the one library's factories make, a `Vector`, `Matrix`, `Array1`, `Array2` or `Array3` at any element type, holds its elements in one `PrimitiveArray`: the `mem` field of `__DefaultVector`, `__DefaultMatrix`, `__DefaultArray2` or `__DefaultArray3`, or `array1`'s last arm bare (`Library/FortressLibrary.fss:2819`, `:3250`, `:3043`, `:3512`, `:2866`). So `PrimitiveArray`'s field chooses the store of every array, below the factories, with no change to the code generator or the class loader: a probe's scratch patch gave every `RR64` array of C4 and C5 a `double[]` store there, with the quick checks' values unchanged (`perf-probes/unboxed-store/REPORT.md`, sections 2 and 3). The class loader can instead give the instance a `double[]` field, and neither way makes microGPT's step faster at one thread while its reads return boxes (F-497, the `double[]` stores' speed). Walk's loader answers each `arrayOps` name with `ArrayOps$<name>` over `FortressBuiltin`'s private `JavaArrayStoreObject`, an `AtomicArray`, and `JavaRR64ArrayStoreObject`, a `double[]`, and refuses a name with no operation at load. A second initialisation of an element is ignored by walk's `AtomicArray` store and by the compiled `FortressArrayStore` (R-466); the two `RR64` stores, walk's `JavaRR64ArrayStoreObject` and the compiled `FortressRR64ArrayStore`, write it and answer `true`, as `PrimImmutableRR64Array`'s glue did. Walk's former glue classes of the three arrays, `interpreter/glue/prim/PrimitiveArray.java`, `PrimImmutableArray.java` and `PrimImmutableRR64Array.java`, stay in the tree, and no file names them, a worker's choice (`rung-array-store/REPORT.md`, "Decisions", item 9); the reader's and the writer's glue classes stay too. Tests: `tests/ArrayStoreWalk`, `ArrayStoreRR64Walk`, `ArrayInitOnceWalk`, `ArrayOpsMisspeltWalk`, `compiler/runtimeValues/ArrayStoreJUTest`. Detail: `compile-ladder/rung-array-store/REPORT.md`, "What changed and why"; where the elements live, `perf-probes/unboxed-store/REPORT.md`, "2. The ways".

Now:

- F-333 **The one library's arrays hold their elements in a Java-backed store in a field, which walk answers with its own `AtomicArray`.** `NativeArray` is a plain component: `PrimitiveArray` and `PrimImmutableArray` hold a `JavaArrayStore` of `FortressLibrary` in the field `mem` and read through `cast[\T\]`, and `PrimImmutableRR64Array` holds a `JavaRR64ArrayStore`. `PrimImmutableRR64Array` is in the api, and no factory chooses it (P-84, arrays stored unboxed; P-192, array decision A: the loader's layout by the element type's representation). The stores' 7 bindings name `nativeHelpers/arrayOps` over the compiled `FortressArrayStore`, an `Object[]`, and `FortressRR64ArrayStore`, a `double[]`; NamingCzar's walk-world table reads the two classes as the two traits. Every array that the one library's factories make, a `Vector`, `Matrix`, `Array1`, `Array2` or `Array3` at any element type, holds its elements in one `PrimitiveArray`: the `mem` field of `__DefaultVector`, `__DefaultMatrix`, `__DefaultArray2` or `__DefaultArray3`, or `array1`'s last arm bare (`Library/FortressLibrary.fss:2831`, `:3262`, `:3055`, `:3524`, `:2878`). So `PrimitiveArray`'s field chooses the store of every array, below the factories, with no change to the code generator or the class loader: a probe's scratch patch gave every `RR64` array of C4 and C5 a `double[]` store there, with the quick checks' values unchanged (`perf-probes/unboxed-store/REPORT.md`, sections 2 and 3). The class loader can instead give the instance a `double[]` field, and neither way makes microGPT's step faster at one thread while its reads return boxes (F-497, the `double[]` stores' speed). Walk's loader answers each `arrayOps` name with `ArrayOps$<name>` over `FortressBuiltin`'s private `JavaArrayStoreObject`, an `AtomicArray`, and `JavaRR64ArrayStoreObject`, a `double[]`, and refuses a name with no operation at load. A second initialisation of an element is ignored by walk's `AtomicArray` store and by the compiled `FortressArrayStore` (R-466); the two `RR64` stores, walk's `JavaRR64ArrayStoreObject` and the compiled `FortressRR64ArrayStore`, write it and answer `true`, as `PrimImmutableRR64Array`'s glue did. Walk's former glue classes of the three arrays, `interpreter/glue/prim/PrimitiveArray.java`, `PrimImmutableArray.java` and `PrimImmutableRR64Array.java`, stay in the tree, and no file names them, a worker's choice (`rung-array-store/REPORT.md`, "Decisions", item 9); the reader's and the writer's glue classes stay too. Tests: `tests/ArrayStoreWalk`, `ArrayStoreRR64Walk`, `ArrayInitOnceWalk`, `ArrayOpsMisspeltWalk`, `compiler/runtimeValues/ArrayStoreJUTest`. Detail: `compile-ladder/rung-array-store/REPORT.md`, "What changed and why"; where the elements live, `perf-probes/unboxed-store/REPORT.md`, "2. The ways".

History blocks of the range:

- Written by the gather: 2026-12-18 21:53Z · rewritten · by climb batch 42 gather: citations re-mapped through git diff -U0 cc98657cc4 HEAD -- Library/FortressLibrary.fss, by rungs A's and C's hunks above

Report sections that the entry cites: [S8] `rung-array-store/REPORT.md`, "Decisions"; [S9] `compile-ladder/rung-array-store/REPORT.md`, "What changed and why"; [S10] `perf-probes/unboxed-store/REPORT.md`, "2. The ways".

## F-347, changed

- Size: at the base 2155 characters; at the landing 2390 characters; now 2390 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-347 **A place of a numeral as written, on the compiled path, is one value, made once.** Where the fold of the place type's own numeral coercion ends in an `int`, `long`, `float` or `double`, the value is a JVM constant; else it is a static field `numeral$coercion$N` of the component's class, filled once in its static initializer by the coercion's method of the four numbers as `ZZ` values. A place whose type names a type parameter is a static field of the class that its code is in, which the class loader makes for each instance, filled once, at the place's first evaluation, by a synchronized method of that class (`compiler_tests/NumeralGenericPlaceCompiled`). By reading the code, such a place in a JVM interface, as a trait's class, keeps the call at each evaluation (`CodeGen.genericNumeralPlace`), and the runs of the rung that built it met none. The code generator folds the body of the place's type's coercion, the library's or a program's, over a fragment of constants, bound names, natives over the built-in types' representations and calls of functions and methods in the fragment (`compiler/codegen/NumeralCoercionFold.java`); the method, `coerce_T№natural` or `coerce_T№point`, is compiled once in the declaring component and called from any component, and a program type's minus on a negative constant runs once with it (`compiler/codegen/CodeGen.java`). A number of the four that the checker typed at a bounded number type converts in the method from the `ZZ` that holds it, and in the fold into the type's representation (F-407). The component's class is initialized in a root task before `run` (F-348). Tests: `compiler/desugarer/NumeralCoercionFoldJUTest`, `library_tests/NumeralFoldIntegers`, `NumeralFoldFloats`, `compiler_tests/NumeralAcrossComponent`, `NumeralMinusOnceCompiled`, `NumeralCoercionOnceCompiled`, `NumeralGenericPlaceCompiled`. Detail: `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why"; the place whose type names a type parameter, `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)".

Now:

- F-347 **A place of a numeral as written, on the compiled path, is one value, made once.** Where the fold of the place type's own numeral coercion ends in an `int`, `long`, `float` or `double`, the value is a JVM constant; else it is a `static final` field `numeral$coercion$N` of the component's class, written once, in its static initializer alone, with the value that the place's method makes once, by the coercion's method of the four numbers as `ZZ` values, into a private field `numeral$early$N`, where a read before the initializer's turn also finds it (`compiler/codegen/CodeGen.java`, `emitNumeralCoercionSites`; F-554). A place whose type names a type parameter is a static field of the class that its code is in, which the class loader makes for each instance, filled once, at the place's first evaluation, by a synchronized method of that class (`compiler_tests/NumeralGenericPlaceCompiled`). By reading the code, such a place in a JVM interface, as a trait's class, keeps the call at each evaluation (`CodeGen.genericNumeralPlace`), and the runs of the rung that built it met none. The code generator folds the body of the place's type's coercion, the library's or a program's, over a fragment of constants, bound names, natives over the built-in types' representations and calls of functions and methods in the fragment (`compiler/codegen/NumeralCoercionFold.java`); the method, `coerce✎T№natural` or `coerce✎T№point`, is compiled once in the declaring component and called from any component, and a program type's minus on a negative constant runs once with it (`compiler/codegen/CodeGen.java`). A number of the four that the checker typed at a bounded number type converts in the method from the `ZZ` that holds it, and in the fold into the type's representation (F-407). The component's class is initialized in a root task before `run` (F-348). Tests: `compiler/desugarer/NumeralCoercionFoldJUTest`, `library_tests/NumeralFoldIntegers`, `NumeralFoldFloats`, `compiler_tests/NumeralAcrossComponent`, `NumeralMinusOnceCompiled`, `NumeralCoercionOnceCompiled`, `NumeralGenericPlaceCompiled`. Detail: `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why"; the place whose type names a type parameter, `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)".

History blocks of the range:

- Written by the gather: 2026-12-18 21:37Z · rewritten · from `explorations/compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why" · by climb batch 42 gather: rung F record.md, Sentences that the change makes false: F-347 (cites [S11])
- Written by the gather: 2026-12-18 21:39Z · rewritten · from `explorations/compile-ladder/rung-lifted-coercion-name/REPORT.md`, "1. What changed and why" · by climb batch 42 gather: rung L record.md: the fold method named by the new prefix (cites [S12])

Report sections that the entry cites: [S13] `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why"; [S14] `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)".

## F-354, changed

- Size: at the base 11145 characters; at the landing 11266 characters; now 11266 characters, over 600.
- Section now: "The harness and the gate".

At the base:

- F-354 **Two cold compiles of one source by one build of the compiler give the same class files, whatever else their JVMs compiled and wherever the source sits, and two runs of one compiled program stamp the same classes.** Two exceptions measured earlier are fixed. In the checker (R-1487): the checker wrote an overloaded function value's intersection type with its arrows in the order of the reference's overloadings, which the disambiguator takes from the component's index in identity-hash order, so `compiler_tests/XXXOverloadedFnValueCaptured.fss`'s captured `f` was `Intersection⟦Arrow⟦Any,ZZ32⟧,Arrow⟦ZZ32,ZZ32⟧⟧` or the reverse, in the component class's cast and the closure's constructor descriptor; the site is the checker's typing of a reference to an overloaded name, in `scala_src/typechecker/impls/Functionals.scala` (`declaredBefore`), not `STypeEnv`, and it lists the arrows of the reference's type, and of its overloading type and schema, which the code generator names a reference with written static arguments by, in the order of their declarations: the file's name without its folder, line, column, then the printed arrow (observed in runs before and after, under the default hashes, `-XX:hashCode=0` and `=3`; the reference's own overloadings, which calls read, and `STypeEnv`'s binding of the name keep identity order, read in the code, and no run shows bytes that depend on them). In the code generator (R-1488): it numbers a component's task classes within the component, `<component>$task<N>` from 0 in the order in which it meets them (`NamingCzar.gensymTaskName(String, int[])`, `CodeGen.taskClasses`), so a component's jar does not depend on what else its JVM compiled: `RangeInternals` compiled alone and inside `OneLibraryComponents.test` gave the same jar, and the fourteen jars of that group equalled the old code's after their task classes were renumbered (observed in runs at `09abfe223b`'s code); no prelude component, compiled test or other group was compared. The desugarer numbers its temporaries (`unit✎N`, `reduction✎N`, `x✎N`, the assignment and pattern temporaries), which a closure keeps as field names (`compiler/codegen/VarCodeGen.java:626`), by a counter of the compilation unit that its first desugaring starts and its later ones continue (`nodes_util/DesugarerUtil.java`, `beginUnit`, `resumeUnit`, `endUnit`; walk's own rewriting keeps one counter over the JVM, whose names reach no class file), so `Library/String.fss` compiled alone gives the jar that `OneLibraryComponents.test` gives, and `TempNames` alone the jar it gives after another component in one JVM. A DSL template's binder that the expansion renames for hygiene (`k-gN`), which a closure that captures it keeps as a field name, is numbered within the unit's expansion (`syntax_abstractions/phases/Transform.java`, `fresh`), so a component that imports a grammar gives alone the jar that it gives after another grammar's user in one JVM (observed in a probe at `a0655dde47`'s code: `k-g1` both ways, where the JVM's counter gave `k-g6` and `k-g15`). No generated name holds a folder: each class's SourceFile attribute is the source's base name, as javac's (`compiler/codegen/ManglingClassWriter.java`, `visitSource`), and a generic function's instance-table field and the method of a reference that admits several overloads are named by places whose files keep their names and lose their folders (`runtimeSystem/Naming.java`, `withoutFolders`, called by `cacheTableName` and `compiler/OverloadRewriteVisitor.java`), so 26 programs compiled as one group from a folder inside the tree and one outside gave the same jars, and no jar of the prelude, the one library or the one-library tests names a folder (a closure's class name would hold the two files of a span that begins in one file and ends in another, `nodes_util/Span.java`, `toStringWithoutFiles`: read in the code, and no jar of these runs or of the APL program names a folder); the fourteen one-library jars and the prelude's five equal the old code's once SourceFile paths, place folders and temporaries' numbers are normalized (observed in runs at `26e87ab7d7`'s code). The choices a later worker would get wrong: a new generated-class counter must be per component, shared by the component's `CodeGen`s as `genericNumeralPlaces` is, never a static; a desugarer's or a template expansion's counter is the unit's, never the JVM's; a name made from a declaration's place goes through `Naming.withoutFolders`. Elsewhere this holds under the default identity hashes, `-XX:hashCode=0` and `-XX:hashCode=3`: where two members of an overload set share a JVM signature, the dispatch method dispatches over the less specific member's set of members, which holds the other's, so the four `RangeInternals` classes whose `narrowToRange` dispatch varied (R-1484) all take the 21-`instanceof` form with its two redundant arms; the code generator writes a dispatch method's tests, a trait's forwarders and a component class's closure-table fields in one order (`compiler/codegen/DispatchOrderJUTest`, `ForwarderOrderJUTest`, `ClosureTableOrderJUTest`: by name, then line and column), a type's narrowing bridges within a name and a generic call's finder where two declarations give its schema by place, and a dispatch method's inference of a static parameter by the parameters' order (`NarrowingBridgeOrderJUTest`, `GenericFinderOrderJUTest`, `DispatchInferenceOrderJUTest`). Before these orders were fixed (R-996), the prelude's jars of two builds of different code differed in 32 of 590 classes (probe Y); since the fix, no run has compared two builds, so the tests, not a comparison of jars, are the check that a change of the compiler left the compiled code as it was. The choice a later worker would get wrong: a loop over a set of `Functional`s, of triples holding them or of `TypeStructure`s iterates in identity-hash order; sort it before it writes bytes. The place order compares absolute file names (`PLACE_ORDER`, `compiler/codegen/CodeGen.java:1395-1403`), so where a program's declaration ties with the library's, the bridges and finders ordered by place, and the override a hidden declaration's bridge goes to, follow where the program sits on disk: read in the code; no run shows it, and 110 compiled tests that extend a trait, compiled from a folder that sorts before the prelude's two library folders, one between them and one after both, gave the same jars. Two closure-table declarations of one name, line and column keep the order of the sets that hold them; only an orphaned functional method, cloned from another file's trait for an `opr` parameter, could make such a pair: read in the code, and no run shows it. A dispatch method tests two arms that neither is more specific than the other in one order, by `OverloadSet.split`'s comparator (`ARM_ORDER`: the name, the static parameters with their bounds, the return type, the line and column, the file's name), so where the checker accepts a pair that breaks the rules of overloading, as R-918's, the method that runs does not vary between builds (read in the code). Evidence: measured once, two cold compiles by the build of `5b42143876`, one under each hash mode, of the prelude's `CompilerBuiltin` (241 classes) and of the one library's fourteen components (2,194 classes), with no class differing. The comparison is by jar entry, never by jar file: `runtimeSystem/ByteCodeWriter.java:33` makes each `JarEntry` that takes the current time when written, so two equal compiles give jar files whose raw bytes differ (`cmp` reports them different); the review's comparator `jarcmp.py` (its appendix) compares each jar's set of entry names and each entry's bytes, and catches one flipped bit in one class. The loader's output is reproducible too: two runs of `CC64MandelbrotStored` at `FORTRESS_THREADS=1` with `-Dfortress.bytecodes.expanded.directory` wrote equal `expanded.jar`s, 894 stamped classes, and the JVM's verifier fell back for the same seven classes in each, those of F-521; the 894 counts seven classes that only the fall-back verifier loads, so with its fix the program stamps 887 (F-536, the class under construction). Together these are the oracle that a behaviour-preserving change of the compiler changed no class: same entries before and after, for the cold compiles, the native wrappers and the stamped classes, with the same fall-back list. Limits of that trial: one trial at `6c7b36080f` on the base build `b8fccfd90d`, one build run twice, JDK 25, a loaded machine; cold were `AnyType`, `CompilerBuiltin` (242 classes), the 16 prelude native wrappers and the program's own jar (64 classes); the one library's fourteen jars were copied, not compiled, so they prove nothing there; the frames probe then compiled the fourteen cold, twice by the base build of `b8fccfd90d`, one run under each hash mode, and outside R-1484's classes no class differed (`perf-probes/frames-probe/REPORT.md`, sections 3.4 and 7); no other program's stamped classes, and no run at more than one thread. After R-1484's fix, by the build of `6445e57a9b`'s code, which `808c6ef236` landed unchanged: `RangeInternals` (271 classes) compiled under the default hashes, `-XX:hashCode=0` and `=3`, `FortressLibrary` (1,575) and `CompilerBuiltin` (241) under the default and `=3`, and 53 jars of `compiler_tests` (1,109 classes) under the default and `=3`, each component alone in its own JVM, gave the same classes in each mode, but for `XXXOverloadedFnValueCaptured`'s. Detail: the desugarer's temporaries and the names without folders, their causes, fixes and comparisons, `compile-ladder/fix-deterministic-compile/NAMES.md`, "3. Before and after", and `compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md`, "3. Is it correct?"; the template's binders, the place order's folders and the spans, the same SKEPTIC, "4. The three sites read in the code"; the task classes' cause, fix and comparison, `compile-ladder/fix-deterministic-compile/TASKS.md`, "3. Before and after", and `compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md`, "3. Is it correct?"; R-1484's cause, fix and the comparisons before and after, `compile-ladder/fix-deterministic-compile/REPORT.md`, "6. Before and after (step 3)", and `compile-ladder/fix-deterministic-compile/SKEPTIC.md`, "3. Correctness"; the two exceptions, the same REPORT, "5. Findings beside the fix"; the checker's exception's cause, fix and comparisons, `compile-ladder/fix-deterministic-compile/CHECKER.md`, "5. Before and after", and `compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md`, "4. Correctness"; `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after"; the two builds' jars, `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; the reading, `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; the closure-table order and its tie, `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings"; the oracle and its trial, `reviews/compiler-architecture-review-2026-12-14.md`, "3.3 The result".

Now:

- F-354 **Two cold compiles of one source by one build of the compiler give the same class files, whatever else their JVMs compiled and wherever the source sits, and two runs of one compiled program stamp the same classes.** Two exceptions measured earlier are fixed. In the checker (R-1487): the checker wrote an overloaded function value's intersection type with its arrows in the order of the reference's overloadings, which the disambiguator takes from the component's index in identity-hash order, so `compiler_tests/XXXOverloadedFnValueCaptured.fss`'s captured `f` was `Intersection⟦Arrow⟦Any,ZZ32⟧,Arrow⟦ZZ32,ZZ32⟧⟧` or the reverse, in the component class's cast and the closure's constructor descriptor; the site is the checker's typing of a reference to an overloaded name, in `scala_src/typechecker/impls/Functionals.scala` (`declaredBefore`), not `STypeEnv`, and it lists the arrows of the reference's type, and of its overloading type and schema, which the code generator names a reference with written static arguments by, in the order of their declarations: the file's name without its folder, line, column, then the printed arrow (observed in runs before and after, under the default hashes, `-XX:hashCode=0` and `=3`; the reference's own overloadings, which calls read, and `STypeEnv`'s binding of the name keep identity order, read in the code, and no run shows bytes that depend on them). In the code generator (R-1488): it numbers a component's task classes within the component, `<component>$task@<N>` from 0 in the order in which it meets them (`NamingCzar.gensymTaskName(String, int[])`, `CodeGen.taskClasses`), so a component's jar does not depend on what else its JVM compiled: `RangeInternals` compiled alone and inside `OneLibraryComponents.test` gave the same jar, and the fourteen jars of that group equalled the old code's after their task classes were renumbered (observed in runs at `09abfe223b`'s code); no prelude component, compiled test or other group was compared. The desugarer numbers its temporaries (`unit✎N`, `reduction✎N`, `x✎N`, the assignment and pattern temporaries), which a closure keeps as field names (`compiler/codegen/VarCodeGen.java:626`), by a counter of the compilation unit that its first desugaring starts and its later ones continue (`nodes_util/DesugarerUtil.java`, `beginUnit`, `resumeUnit`, `endUnit`; walk's own rewriting keeps one counter over the JVM, whose names reach no class file), so `Library/String.fss` compiled alone gives the jar that `OneLibraryComponents.test` gives, and `TempNames` alone the jar it gives after another component in one JVM. A DSL template's binder that the expansion renames for hygiene (`k-gN`), which a closure that captures it keeps as a field name, is numbered within the unit's expansion (`syntax_abstractions/phases/Transform.java`, `fresh`), so a component that imports a grammar gives alone the jar that it gives after another grammar's user in one JVM (observed in a probe at `a0655dde47`'s code: `k-g1` both ways, where the JVM's counter gave `k-g6` and `k-g15`). No generated name holds a folder: each class's SourceFile attribute is the source's base name, as javac's (`compiler/codegen/ManglingClassWriter.java`, `visitSource`), and a generic function's instance-table field and the method of a reference that admits several overloads are named by places whose files keep their names and lose their folders (`runtimeSystem/Naming.java`, `withoutFolders`, called by `cacheTableName` and `compiler/OverloadRewriteVisitor.java`), so 26 programs compiled as one group from a folder inside the tree and one outside gave the same jars, and no jar of the prelude, the one library or the one-library tests names a folder (a closure's class name would hold the two files of a span that begins in one file and ends in another, `nodes_util/Span.java`, `toStringWithoutFiles`: read in the code, and no jar of these runs or of the APL program names a folder); the fourteen one-library jars and the prelude's five equal the old code's once SourceFile paths, place folders and temporaries' numbers are normalized (observed in runs at `26e87ab7d7`'s code). The choices a later worker would get wrong: a new generated-class counter must be per component, shared by the component's `CodeGen`s as `genericNumeralPlaces` is, never a static; a desugarer's or a template expansion's counter is the unit's, never the JVM's; a name made from a declaration's place goes through `Naming.withoutFolders`. Elsewhere this holds under the default identity hashes, `-XX:hashCode=0` and `-XX:hashCode=3`: where two members of an overload set share a JVM signature, the dispatch method dispatches over the less specific member's set of members, which holds the other's, so the four `RangeInternals` classes whose `narrowToRange` dispatch varied (R-1484) all take the 21-`instanceof` form with its two redundant arms; the code generator writes a dispatch method's tests, a trait's forwarders and a component class's closure-table fields in one order (`compiler/codegen/DispatchOrderJUTest`, `ForwarderOrderJUTest`, `ClosureTableOrderJUTest`: by name, then line and column), a type's narrowing bridges within a name and a generic call's finder where two declarations give its schema by place, and a dispatch method's inference of a static parameter by the parameters' order (`NarrowingBridgeOrderJUTest`, `GenericFinderOrderJUTest`, `DispatchInferenceOrderJUTest`). Before these orders were fixed (R-996), the prelude's jars of two builds of different code differed in 32 of 590 classes (probe Y); since the fix, no run has compared two builds, so the tests, not a comparison of jars, are the check that a change of the compiler left the compiled code as it was. The choice a later worker would get wrong: a loop over a set of `Functional`s, of triples holding them or of `TypeStructure`s iterates in identity-hash order; sort it before it writes bytes. The place order compares absolute file names (`PLACE_ORDER`, `compiler/codegen/CodeGen.java:1395-1403`), so where a program's declaration ties with the library's, the bridges and finders ordered by place, and the override a hidden declaration's bridge goes to, follow where the program sits on disk: read in the code; no run shows it, and 110 compiled tests that extend a trait, compiled from a folder that sorts before the prelude's two library folders, one between them and one after both, gave the same jars. Two closure-table declarations of one name, line and column keep the order of the sets that hold them; only an orphaned functional method, cloned from another file's trait for an `opr` parameter, could make such a pair: read in the code, and no run shows it. A dispatch method tests two arms that neither is more specific than the other in one order, by `OverloadSet.split`'s comparator (`ARM_ORDER`: the name, the static parameters with their bounds, the return type, the line and column, the file's name), so where the checker accepts a pair that breaks the rules of overloading, as R-918's, the method that runs does not vary between builds (read in the code). Evidence: measured once, two cold compiles by the build of `5b42143876`, one under each hash mode, of the prelude's `CompilerBuiltin` (241 classes) and of the one library's fourteen components (2,194 classes), with no class differing. The comparison is by jar entry, never by jar file: `runtimeSystem/ByteCodeWriter.java:33` makes each `JarEntry` that takes the current time when written, so two equal compiles give jar files whose raw bytes differ (`cmp` reports them different); the review's comparator `jarcmp.py` (its appendix) compares each jar's set of entry names and each entry's bytes, and catches one flipped bit in one class. The loader's output is reproducible too: two runs of `CC64MandelbrotStored` at `FORTRESS_THREADS=1` with `-Dfortress.bytecodes.expanded.directory` wrote equal `expanded.jar`s, 894 stamped classes, and the JVM's verifier fell back for the same seven classes in each, those of F-521; the 894 counted seven classes that only the fall-back verifier loaded; the frames fix alone stamped 887, the probe's registry 918, and the landed registry's count is not measured; at 69 there is no fall-back list, since a frame that the verifier refuses is a `VerifyError` at load (F-521, F-554). Together these are the oracle that a behaviour-preserving change of the compiler changed no class: same entries before and after, for the cold compiles, the native wrappers and the stamped classes. Limits of that trial: one trial at `6c7b36080f` on the base build `b8fccfd90d`, one build run twice, JDK 25, a loaded machine; cold were `AnyType`, `CompilerBuiltin` (242 classes), the 16 prelude native wrappers and the program's own jar (64 classes); the one library's fourteen jars were copied, not compiled, so they prove nothing there; the frames probe then compiled the fourteen cold, twice by the base build of `b8fccfd90d`, one run under each hash mode, and outside R-1484's classes no class differed (`perf-probes/frames-probe/REPORT.md`, sections 3.4 and 7); no other program's stamped classes, and no run at more than one thread. After R-1484's fix, by the build of `6445e57a9b`'s code, which `808c6ef236` landed unchanged: `RangeInternals` (271 classes) compiled under the default hashes, `-XX:hashCode=0` and `=3`, `FortressLibrary` (1,575) and `CompilerBuiltin` (241) under the default and `=3`, and 53 jars of `compiler_tests` (1,109 classes) under the default and `=3`, each component alone in its own JVM, gave the same classes in each mode, but for `XXXOverloadedFnValueCaptured`'s. Detail: the desugarer's temporaries and the names without folders, their causes, fixes and comparisons, `compile-ladder/fix-deterministic-compile/NAMES.md`, "3. Before and after", and `compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md`, "3. Is it correct?"; the template's binders, the place order's folders and the spans, the same SKEPTIC, "4. The three sites read in the code"; the task classes' cause, fix and comparison, `compile-ladder/fix-deterministic-compile/TASKS.md`, "3. Before and after", and `compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md`, "3. Is it correct?"; R-1484's cause, fix and the comparisons before and after, `compile-ladder/fix-deterministic-compile/REPORT.md`, "6. Before and after (step 3)", and `compile-ladder/fix-deterministic-compile/SKEPTIC.md`, "3. Correctness"; the two exceptions, the same REPORT, "5. Findings beside the fix"; the checker's exception's cause, fix and comparisons, `compile-ladder/fix-deterministic-compile/CHECKER.md`, "5. Before and after", and `compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md`, "4. Correctness"; `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after"; the two builds' jars, `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; the reading, `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; the closure-table order and its tie, `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings"; the oracle and its trial, `reviews/compiler-architecture-review-2026-12-14.md`, "3.3 The result".

History blocks of the range:

- Written by the gather: 2026-12-18 21:37Z · rewritten · from `explorations/compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why" · by climb batch 42 gather: rung F record.md, Sentences that the change makes false: F-354 (cites [S11])
- Written by the gather: 2026-12-18 21:40Z · rewritten · from `explorations/compile-ladder/rung-compiled-task-class-names/REPORT.md`, "1. What changed and why" · by climb batch 42 gather: rung T record.md: task class names $task@<N> (cites [S15])

Report sections that the entry cites: [S16] `compile-ladder/fix-deterministic-compile/NAMES.md`, "3. Before and after"; [S17] `compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md`, "3. Is it correct?"; [S18] `compile-ladder/fix-deterministic-compile/TASKS.md`, "3. Before and after"; [S19] `compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md`, "3. Is it correct?"; [S20] `compile-ladder/fix-deterministic-compile/REPORT.md`, "6. Before and after (step 3)"; [S21] `compile-ladder/fix-deterministic-compile/SKEPTIC.md`, "3. Correctness"; [S22] `compile-ladder/fix-deterministic-compile/CHECKER.md`, "5. Before and after"; [S23] `compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md`, "4. Correctness"; [S24] `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after"; [S25] `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; [S26] `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; [S27] `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings"; [S28] `reviews/compiler-architecture-review-2026-12-14.md`, "3.3 The result".

## F-356, changed

- Size: at the base 1679 characters; at the landing 1679 characters; now 1679 characters, over 600.
- Section now: "Execution model".

At the base:

- F-356 **In the fork/join shape that the library and the compiled runtime gave parallel work at the measurement, the range split at 16 elements and the matrix product to single elements, a Java model of microGPT's step with unboxed arrays ran 19 to 80 times slower than plain loops.** With the matrix product stopped at blocks of 16, it runs 1.4 to 4.8 times slower. The library's matrix product stops at blocks of at most the grain knob, 16 where unset, in each dimension (`Library/FortressLibrary.fss:3174`, `:3202`; F-506, the grain knob), and its range at that knob (F-350, the forks), so of the model's cases the one stopped at blocks of 16 is the nearest to the library's shape, by reading. The model is the baseline of F-355 with its vocabulary on a `ForkJoinPool` and plain loops at the leaves, so its times are a floor for compiled Fortress with this structure. At the measurement's grains a step takes 19 to 32 times the plain step on one thread, 55 times on two and 80 on four. Threads gain only from a product of about 128 by 128 with blocks of 64, and a dot product only from about 260,000 elements with a grain of 1,024; the model's products are 16 by 16 to 64 by 16. So at microGPT's sizes the measured shape costs time at any thread count, and the matrix product's split to single elements is the largest part of that cost. The compiled step agrees in direction (F-489, the compiled step's split). Measured once on a shared machine of 4 CPUs; every configuration passes the checks. Commands: `java-baseline/run.sh steps`, `kernels` and `scale`. Detail: `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

Now:

- F-356 **In the fork/join shape that the library and the compiled runtime gave parallel work at the measurement, the range split at 16 elements and the matrix product to single elements, a Java model of microGPT's step with unboxed arrays ran 19 to 80 times slower than plain loops.** With the matrix product stopped at blocks of 16, it runs 1.4 to 4.8 times slower. The library's matrix product stops at blocks of at most the grain knob, 16 where unset, in each dimension (`Library/FortressLibrary.fss:3186`, `:3214`; F-506, the grain knob), and its range at that knob (F-350, the forks), so of the model's cases the one stopped at blocks of 16 is the nearest to the library's shape, by reading. The model is the baseline of F-355 with its vocabulary on a `ForkJoinPool` and plain loops at the leaves, so its times are a floor for compiled Fortress with this structure. At the measurement's grains a step takes 19 to 32 times the plain step on one thread, 55 times on two and 80 on four. Threads gain only from a product of about 128 by 128 with blocks of 64, and a dot product only from about 260,000 elements with a grain of 1,024; the model's products are 16 by 16 to 64 by 16. So at microGPT's sizes the measured shape costs time at any thread count, and the matrix product's split to single elements is the largest part of that cost. The compiled step agrees in direction (F-489, the compiled step's split). Measured once on a shared machine of 4 CPUs; every configuration passes the checks. Commands: `java-baseline/run.sh steps`, `kernels` and `scale`. Detail: `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

History blocks of the range:

- Written by the gather: 2026-12-18 21:53Z · rewritten · by climb batch 42 gather: citations re-mapped through git diff -U0 cc98657cc4 HEAD -- Library/FortressLibrary.fss, by rungs A's (+9 at :1288) and C's (:1832, :1914) hunks

Report sections that the entry cites: [S29] `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

## F-373, changed

- Size: at the base 2602 characters; at the landing 2602 characters; now 2602 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-373 **The compiled path runs `label` and `exit`: an exit is a thrown `LabelExit` that names one evaluation of its label block, and reaches it from a loop's body and from another task.** `CodeGen.forLabel` makes a new target for each evaluation of the block and takes, in a handler, the exits that name it; `CodeGen.forExit` throws `LabelExit.of(value, target)` (`runtimeSystem/LabelExit.java`). A function expression or a task whose body exits captures the target as it captures any immutable variable. A group of forked arms joins the arms that it forked before the exit passes it: at four threads every forked iteration of a parallel `for` runs to its end or to its own exit, and the label's value is the exit of the first arm in the arms' order; at one thread the iterations after the exit do not run. An exit out of an `atomic` block commits the block's transaction (F-401). So the one library's `Indexed.indexOf` compiles unchanged (copied into the test as `Holder.indexOf`). The specification's reading of an exit, which completes abruptly with its value and runs only the `finally` clauses on its way (`Specification/basic/expressions/label.tex:39-78`), settles three cases, each built on both paths: an exit leaves the evaluation of its label block in which it was made; an exit after its label block has completed throws the libraries' `LabelException` (`Library/FortressLibrary.fss:2007`), which a `catch` may take; and no `catch` clause takes an exit. Walk's exits, with their tests: F-470. Compiled, each evaluation of a label block records that it has completed, normally, by its exit or by a throw, and an exit from a completed evaluation throws `LabelException` as an `FException` (`LabelExit.of`; for the prelude, `compiler/runtimeValues/LibraryNames.java`'s `exceptionClass` names `CompilerLibrary`'s); as an exception, it discards an enclosing `atomic` block's writes (F-401, the late exit). A `finally` clause on the exit's way runs (F-468, the `finally` clause on every way out). Limit: a label block as a call's later argument fails verification (R-322). A label block whose value joins a numeral with a number compiles and runs, the numeral at the label's expected type (P-50; `compiler_tests/LabelNumeralValueCompiled`). Tests: `compiler_tests/LabelExitCompiled`, which fails with 'Can't compile Label' without `forLabel` and `forExit`, and `ExitAfterLabelCompletedCompiled`. Detail: `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why" and "Points to report reached"; the late exit, `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why".

Now:

- F-373 **The compiled path runs `label` and `exit`: an exit is a thrown `LabelExit` that names one evaluation of its label block, and reaches it from a loop's body and from another task.** `CodeGen.forLabel` makes a new target for each evaluation of the block and takes, in a handler, the exits that name it; `CodeGen.forExit` throws `LabelExit.of(value, target)` (`runtimeSystem/LabelExit.java`). A function expression or a task whose body exits captures the target as it captures any immutable variable. A group of forked arms joins the arms that it forked before the exit passes it: at four threads every forked iteration of a parallel `for` runs to its end or to its own exit, and the label's value is the exit of the first arm in the arms' order; at one thread the iterations after the exit do not run. An exit out of an `atomic` block commits the block's transaction (F-401). So the one library's `Indexed.indexOf` compiles unchanged (copied into the test as `Holder.indexOf`). The specification's reading of an exit, which completes abruptly with its value and runs only the `finally` clauses on its way (`Specification/basic/expressions/label.tex:39-78`), settles three cases, each built on both paths: an exit leaves the evaluation of its label block in which it was made; an exit after its label block has completed throws the libraries' `LabelException` (`Library/FortressLibrary.fss:2019`), which a `catch` may take; and no `catch` clause takes an exit. Walk's exits, with their tests: F-470. Compiled, each evaluation of a label block records that it has completed, normally, by its exit or by a throw, and an exit from a completed evaluation throws `LabelException` as an `FException` (`LabelExit.of`; for the prelude, `compiler/runtimeValues/LibraryNames.java`'s `exceptionClass` names `CompilerLibrary`'s); as an exception, it discards an enclosing `atomic` block's writes (F-401, the late exit). A `finally` clause on the exit's way runs (F-468, the `finally` clause on every way out). Limit: a label block as a call's later argument fails verification (R-322). A label block whose value joins a numeral with a number compiles and runs, the numeral at the label's expected type (P-50; `compiler_tests/LabelNumeralValueCompiled`). Tests: `compiler_tests/LabelExitCompiled`, which fails with 'Can't compile Label' without `forLabel` and `forExit`, and `ExitAfterLabelCompletedCompiled`. Detail: `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why" and "Points to report reached"; the late exit, `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-18 21:53Z · rewritten · by climb batch 42 gather: citations re-mapped through git diff -U0 cc98657cc4 HEAD -- Library/FortressLibrary.fss, by rungs A's and C's hunks above

Report sections that the entry cites: [S30] `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why"; [S31] `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why".

## F-386, changed

- Size: at the base 1498 characters; at the landing 1575 characters; now 1575 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-386 **A dotted call on a value whose static type is an intersection in which no conjunct lies below the others compiles as a call on the conjunct that has the declaration the checker chose.** Such a type comes from a call typed by an intersection of return types (F-408) and from a `typecase` binder whose arm's type neither lies below nor above the selector's. The code generator casts the receiver to that conjunct, the most specific where several qualify, else the first in the intersection's order; the value's own method runs, as under walk. Where the conjuncts are two instances of one generic trait, as `List[\E\] ∩ List[\T\]` in the one library's `app`, the choice changes no answer, by reading: no type extends two instances of one generic trait (P-43, the exclusion rule), so such a value exists only where `E` and `T` are one type; no test calls such a method. A getter goes to a conjunct whose method of that name takes no argument; a method overloaded across the conjuncts and a generic method compile too. On the one library this emits `__filter`. The checker refuses a method of a type parameter's bound on such a value where a conjunct is the parameter (R-1072). A generic declaration instantiated at an intersection type dies as it loads (R-559). Tests: `compiler_tests/CoverageReturnMethodCall.test`, `compiler_tests/TypecaseBinderMethodCall.test`. Detail: `compile-ladder/rung-intersection-receiver/REPORT.md`, "1. What changed and why" and "5. Programs run old against new".

Now:

- F-386 **A dotted call on a value whose static type is an intersection in which no conjunct lies below the others compiles as a call on the conjunct that has the declaration the checker chose.** Such a type comes from a call typed by an intersection of return types (F-408) and from a `typecase` binder whose arm's type neither lies below nor above the selector's. The code generator casts the receiver to that conjunct, the most specific where several qualify, else the first in the intersection's order; the value's own method runs, as under walk. Where the conjuncts are two instances of one generic trait, as `List[\E\] ∩ List[\T\]` in the one library's `app`, the choice changes no answer, by reading: no type extends two instances of one generic trait (P-43, the exclusion rule), so such a value exists only where `E` and `T` are one type; no test calls such a method. A getter's or a setter's call goes, as every dotted call, to a conjunct that has the declaration whose arrow the checker records on the field access; a method overloaded across the conjuncts and a generic method compile too. On the one library this emits `__filter`. The checker refuses a method of a type parameter's bound on such a value where a conjunct is the parameter (R-1072). A generic declaration instantiated at an intersection type dies as it loads (R-559). Tests: `compiler_tests/CoverageReturnMethodCall.test`, `compiler_tests/TypecaseBinderMethodCall.test`. Detail: `compile-ladder/rung-intersection-receiver/REPORT.md`, "1. What changed and why" and "5. Programs run old against new".

History blocks of the range:

- Written by the gather: 2026-12-18 21:33Z · rewritten · from `explorations/compile-ladder/rung-checker-dotted-member-path/REPORT.md`, "1. What changed and why" · by climb batch 42 gather: rung C record.md: the getter and setter by the recorded arrow, takesArgumentOf deleted (cites [S32])

Report sections that the entry cites: [S33] `compile-ladder/rung-intersection-receiver/REPORT.md`, "1. What changed and why".

## F-406, changed

- Size: at the base 1870 characters; at the landing 1940 characters; now 1940 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-406 **The code generator compiles two calls on a class's members: a setter's call, at the field's type, and a call that the checker leaves several declarations, through an overload method that the class holds.** The desugarer makes `c.t := v` the dotted call `c.t(v)`, which carries no arrow, the type that the checker gives every other call, and the code generator passes its value at the setter's parameter type at the receiver's instance (`CodeGen.setterParamType`). It does so also on a receiver typed by a type variable whose bounds hold the setter, cast below self's trait where it has self's type (F-377). Where the checker leaves a call several declarations, it writes the overload method that the call names, its set split with its principal member (`CodeGen.for_RewriteFnOverloadDecl`), and, where the call's arrow is not the principal member's, a method at the call's signature that passes its arguments on (`CodeGen.forwardToPrincipal`). The written method (fork M2 of `coordinator/CLIMB-BATCH-35.md`, section 3) and the forwarder are a worker's choice, where the way not taken was to make each call through the trait (`compile-ladder/rung-compiled-missing-methods/REPORT.md`, "8. Decisions" 3 and 4). So `c.t := High`, `s.r := self` at a type that a `comprises` clause lists, `num(R)` beside a trait's `num(self)`, a call on `self` in such a trait, and a call that one declaration takes without coercion and another by a coercion run compiled; the one library's `FortressLibrary` holds the overload methods `numerator{...}` and `denominator{...}`. Tests: `compiler_tests/VarFieldAssignedSubtypeRun`, `FunctionalMethodComprisedObject`, `ComprisesSelfAbstractFunctionalMethodCall`, `CoercionAnyOverloadRungC`. Detail: `compile-ladder/rung-compiled-missing-methods/REPORT.md`, "1. What changed and why" and "5. Programs run on the old code and on the new".

Now:

- F-406 **The code generator compiles two calls on a class's members: a setter's call, at the field's type, and a call that the checker leaves several declarations, through an overload method that the class holds.** The checker judges `c.t := v` as a call of the setter `t` with `v` as its argument and records the chosen setter's arrow on the field access (`FieldRef`'s `overloadingType`); the desugarer makes it the dotted call `c.t(v)` with that arrow, and the code generator passes the value at the arrow's domain, as at every dotted call. It does so also on a receiver typed by a type variable whose bounds hold the setter, cast below self's trait where it has self's type (F-377). Where the checker leaves a call several declarations, it writes the overload method that the call names, its set split with its principal member (`CodeGen.for_RewriteFnOverloadDecl`), and, where the call's arrow is not the principal member's, a method at the call's signature that passes its arguments on (`CodeGen.forwardToPrincipal`). The written method (fork M2 of `coordinator/CLIMB-BATCH-35.md`, section 3) and the forwarder are a worker's choice, where the way not taken was to make each call through the trait (`compile-ladder/rung-compiled-missing-methods/REPORT.md`, "8. Decisions" 3 and 4). So `c.t := High`, `s.r := self` at a type that a `comprises` clause lists, `num(R)` beside a trait's `num(self)`, a call on `self` in such a trait, and a call that one declaration takes without coercion and another by a coercion run compiled; the one library's `FortressLibrary` holds the overload methods `numerator{...}` and `denominator{...}`. Tests: `compiler_tests/VarFieldAssignedSubtypeRun`, `FunctionalMethodComprisedObject`, `ComprisesSelfAbstractFunctionalMethodCall`, `CoercionAnyOverloadRungC`. Detail: `compile-ladder/rung-compiled-missing-methods/REPORT.md`, "1. What changed and why" and "5. Programs run on the old code and on the new".

History blocks of the range:

- Written by the gather: 2026-12-18 21:33Z · rewritten · from `explorations/compile-ladder/rung-checker-dotted-member-path/REPORT.md`, "1. What changed and why" · by climb batch 42 gather: rung C record.md: the setter judged by the checker, setterParamType deleted (cites [S32])

Report sections that the entry cites: [S34] `compile-ladder/rung-compiled-missing-methods/REPORT.md`, "8. Decisions"; [S35] `compile-ladder/rung-compiled-missing-methods/REPORT.md`, "1. What changed and why".

## F-435, changed

- Size: at the base 2043 characters; at the landing 2014 characters; now 2014 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-435 **Walk's load check reads two generic dotted methods of an object on their declared domains, each with its receiver, by the No Duplicates, Return Type and Meet Rules.** Walk, `OverloadedFunction.methodPairValid` with `genericMeetCovered` and `methodMeetCovered` (`interpreter/evaluator/values/OverloadedFunction.java`): each symbolic instance is read with the type that declares it as its receiver, as the Meet Rule for Dotted Methods reads a dotted method (`Specification/advanced/overloading.tex:417-430`); a pair one inside the other is read by the No Duplicates and Return Type Rules, and a pair neither inside the other is valid where a method whose receiver is below both holds their overlap, else refused, 'fails the Meet Rule'. Walk's inference reads a generic functional method that an object holds with a parameter list without `self` (`GenericMethod.getParams`), as the method's declared domain has none, so a nested pair of a generic trait's generic functional methods is read on its declared domains in an extending object, which dispatches among them. Limits: a plain method, or a generic beside a plain one, is compared without the receiver (R-444); two of one key (F-405, the generic dotted methods) and one domain share one instance, the second dropped (R-1268); a generic object is checked at the first instance that a run makes, and a generic trait in no object is not checked (R-1269); two of one key whose overlap a third covers are refused (R-1270). An object's generic method that widens an inherited generic method's bound without `override` is refused at load. Tests: `tests/GenericMethodBoundsInheritedNoMeetWalk`, `GenericMethodBoundsMeetWalk`, `GenericMethodObjectWiderBoundNoMeetWalk`, `GenericTraitFunctionalMethodsNestedWalk`, `GenericFunctionalMethodsExcludingWalk`, `GenericMethodBoundSameNameWalk`. Detail: `compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why"; R-1270 and R-1271, `compile-ladder/rung-walk-generic-method-load/SKEPTIC.md`, "Defects my programs measured".

Now:

- F-435 **Walk's load check reads an object's dotted methods with their receivers, and two of them, generic or without static parameters, on their declared domains by the No Duplicates, Return Type and Meet Rules.** Walk, `Constructor` (`interpreter/evaluator/values/Constructor.java:399-403`) builds each name's check set of `Overload.MethodOverload`s, the receiver first among the parameter types, as the Meet Rule for Dotted Methods reads a dotted method (`Specification/advanced/overloading.tex:417-430`); `OverloadedFunction.methodPairValid` with `genericMeetCovered`, `methodMeetCovered` and `methodOverlapCovered` reads a pair that the position-by-position check does not accept: one inside the other by the No Duplicates and Return Type Rules, neither inside valid where a method whose receiver is below both holds their overlap, else 'fails the Meet Rule'. Walk's inference reads a generic functional method that an object holds with a parameter list without `self` (`GenericMethod.getParams`), and such a pair is read so too. Limits: a generic dotted method beside a plain one is read position by position, receiver included (R-1289); two of one key (F-405) and one domain share one instance (R-1268); a generic object is checked at the first instance that a run makes, a generic trait in no object not at all (R-1269); two of one key whose overlap a third covers are refused (R-1270); two inherited declarations of one signature never meet (R-735); a trait's own dotted method and an inherited one are compared only in an object that extends the trait (R-1552); a call reads no receiver (R-1550, R-1271). Tests: `tests/DottedMethodMeetOwnWiderWalk.fss`, `tests/DottedVarargsMethodDispatch.fss`, `tests/GenericMethodObjectWiderBoundNoMeetWalk.fss`. Detail: `compile-ladder/rung-walk-load-check-overloads/REPORT.md`, "1. What changed and why" and "2. The tests, failing and passing"; the varargs count with `self`, `compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md`, "Fixes, corrections and rows".

History blocks of the range:

- Written by the gather: 2026-12-18 21:44Z · rewritten · from `explorations/compile-ladder/rung-walk-load-check-overloads/REPORT.md`, "1. What changed and why" · by climb batch 42 gather: rung W1 record.md, For FACTS: F-435 rewritten (cites [S36])

Report sections that the entry cites: [S36] `compile-ladder/rung-walk-load-check-overloads/REPORT.md`, "1. What changed and why"; [S37] `compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md`, "Fixes, corrections and rows".

## F-446, changed

- Size: at the base 1860 characters; at the landing 1933 characters; now 1933 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-446 **Under walk, a generic function's own `where` clause bounds its instances: an instance whose type argument breaks a constraint `T extends S` is refused, 'X must subtype S', and the clause keys the function's symbolic instance.** The check runs at every instance whose static arguments are not symbolic, inferred at a call or written, in `FGenericFunction.Factory.make` (`interpreter/evaluator/values/FGenericFunction.java`, `checkWhere`); a declaration so refused is not applicable in its overload set, so two generic overloads that differ only in their clauses, over excluding traits, load and each runs where its clause holds (`GenericFunctionOrMethod.GenericComparer` reads the clause). Walk's load check reads the clause beside a plain declaration (F-27, a generic declaration beside a plain one), and reads the clause as a bound when it compares two declared domains, so a declaration with the clause beside the same declaration without one loads (F-274). Limits: not checked for a `where` clause that introduces variables, a dotted generic method's own clause (R-1313), or a dotted method's condition on its object's parameter (R-777); a generic functional method's own clause is checked, its call refused 'Failed to find any matching overload', but not among overloads, where a call runs a declaration whose clause the argument breaks (R-1393). The compiled checker refuses such a call, and accepts two overloads that differ only in their clauses over excluding traits (F-250, a `where` constraint read as a bound). Tests: `tests/WhereBoundFunctionCallWalk.fss`, `tests/GenericWhereOverloadsSameParamNameWalk.fss`. Detail: `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why", "7. The stages and the compiled suite" and "14. Decisions"; the functional method, its `SKEPTIC.md`, "4. My programs, old code against new".

Now:

- F-446 **Under walk, a generic function's own `where` clause bounds its instances: an instance whose type argument breaks a constraint `T extends S` is refused, 'X must subtype S', and the clause keys the function's symbolic instance.** The check runs at every instance whose static arguments are not symbolic, inferred at a call or written, in `FGenericFunction.Factory.make` (`interpreter/evaluator/values/FGenericFunction.java`, `checkWhere`); a declaration so refused is not applicable in its overload set, so two generic overloads that differ only in their clauses, over excluding traits, load and each runs where its clause holds (`GenericFunctionOrMethod.GenericComparer` reads the clause). Walk's load check reads the clause beside a plain declaration (F-27, a generic declaration beside a plain one), and reads the clause as a bound when it compares two declared domains, so a declaration with the clause beside the same declaration without one loads (F-274). Limits: not checked for a `where` clause that introduces variables, a dotted generic method's own trait constraint (R-1313; its size conditions are decided, `GenericMethod.Factory.make`), or a dotted method's condition on its object's parameter (R-777); a generic functional method's own clause is checked, its call refused 'Failed to find any matching overload', but not among overloads, where a call runs a declaration whose clause the argument breaks (R-1393). The compiled checker refuses such a call, and accepts two overloads that differ only in their clauses over excluding traits (F-250, a `where` constraint read as a bound). Tests: `tests/WhereBoundFunctionCallWalk.fss`, `tests/GenericWhereOverloadsSameParamNameWalk.fss`. Detail: `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why", "7. The stages and the compiled suite" and "14. Decisions"; the functional method, its `SKEPTIC.md`, "4. My programs, old code against new".

History blocks of the range:

- Written by the gather: 2026-12-18 21:35Z · rewritten · from `explorations/compile-ladder/rung-size-conditions-step-one/REPORT.md`, "1. What changed and why" · by climb batch 42 gather: rung Z record.md, Sentences of FACTS made false: F-446 (cites [S4])

Report sections that the entry cites: [S38] `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why"; [S39] `SKEPTIC.md`, "4. My programs, old code against new".

## F-451, changed

- Size: at the base 1883 characters; at the landing 1883 characters; now 1883 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-451 **On the compiled path against the one library, vectors sized by a generic object's `nat` static parameters, or by arithmetic on them, run.** Each such size has its value at run time: in `Gpt[\16, 16, 4, 4, 27\]`, `4 nEmbd` is 64 as the vector's length, as a static argument that a generic function reads back, and in class names such as `Gpt⟦16,16,4,4,27⟧`. The same vectors run with the sizes as static parameters of a generic function, of a generic trait with method bodies that an object extends at numerals, or of witnesses passed as values. So do a loader generic in its size, called at a static argument that the object computes, which checks the count that it reads (`loadN[\2 vocabSize nEmbd + …\](count, f)`), and a program's own views below `Matrix` over one flat vector: objects that extend `Matrix[\RR64,r,c\]` at an offset that is a value or a static parameter, read by `get((i, j))`, also over a vector that a whole-vector update made. The read `a[i, j]` of a matrix runs (`one_library_tests/OneLibraryRunMatrixRead`). Limits: an unsized array moved into a sized vector by a copy, `cast` or `typecase` is not measured; the library's `scale` of a vector, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (`Library/FortressLibrary.fss:2811`; the ladder's `L14VecArith`, observed at `deddc90f83`), but is not run at a vector sized by a generic object's parameters. Observed in runs at code equal to `690f0eaa69`, the verifier on, with no test: `ShpVec`, `ShpFn`, `ShpTrait`, `ShpWitness`, `ShpDataSized` and `ShpViews` in `compile-ladder/plan-39/probes/static-hyperparameters/` print PASS under its `shp.sh`, which compiles with `FORTRESS_LIBRARY=one`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs"; `scale`, `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new".

Now:

- F-451 **On the compiled path against the one library, vectors sized by a generic object's `nat` static parameters, or by arithmetic on them, run.** Each such size has its value at run time: in `Gpt[\16, 16, 4, 4, 27\]`, `4 nEmbd` is 64 as the vector's length, as a static argument that a generic function reads back, and in class names such as `Gpt⟦16,16,4,4,27⟧`. The same vectors run with the sizes as static parameters of a generic function, of a generic trait with method bodies that an object extends at numerals, or of witnesses passed as values. So do a loader generic in its size, called at a static argument that the object computes, which checks the count that it reads (`loadN[\2 vocabSize nEmbd + …\](count, f)`), and a program's own views below `Matrix` over one flat vector: objects that extend `Matrix[\RR64,r,c\]` at an offset that is a value or a static parameter, read by `get((i, j))`, also over a vector that a whole-vector update made. The read `a[i, j]` of a matrix runs (`one_library_tests/OneLibraryRunMatrixRead`). Limits: an unsized array moved into a sized vector by a copy, `cast` or `typecase` is not measured; the library's `scale` of a vector, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (`Library/FortressLibrary.fss:2823`; the ladder's `L14VecArith`, observed at `deddc90f83`), but is not run at a vector sized by a generic object's parameters. Observed in runs at code equal to `690f0eaa69`, the verifier on, with no test: `ShpVec`, `ShpFn`, `ShpTrait`, `ShpWitness`, `ShpDataSized` and `ShpViews` in `compile-ladder/plan-39/probes/static-hyperparameters/` print PASS under its `shp.sh`, which compiles with `FORTRESS_LIBRARY=one`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs"; `scale`, `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new".

History blocks of the range:

- Written by the gather: 2026-12-18 21:53Z · rewritten · by climb batch 42 gather: citations re-mapped through git diff -U0 cc98657cc4 HEAD -- Library/FortressLibrary.fss, by rungs A's and C's hunks above

Report sections that the entry cites: [S40] `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs"; [S41] `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new".

## F-456, changed

- Size: at the base 3217 characters; at the landing 3217 characters; now 3217 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-456 **A compiled call that opens a value to its size instantiates the called function when the call runs, at the size read off the value.** Compiled path, both libraries. Where the checker opens a value of a trait whose `comprises` clause lists a type at a `where`-clause size (F-270) at a call, the code generator loads the callee's template at run time through `RTHelpers.loadClosureClass`, as a dispatch method's generic arm does, with the opened size's descriptor read off the argument that carries it and every other static argument's descriptor pushed, a static parameter of the enclosing generic's through the class loader's `CONST.RTTI` (`CodeGen.openedSizeCall`, `MethodInstantiater.RTTI_METHOD`); at the call no class name holds the opened size, and a type that names it is written at its nearest supertype that names none. So `array[\E\](n)` at a size computed at run time, which passes `reflect(n)` to a generic of rank 1 to 3, runs, and so do a list that grows and the ten programs of the compile ladder that stopped at load at such a size, as `V01Vec` and `V20Heads`, observed once at `ac5c0f3140`; at a tuple element type, `array[\(ZZ32,String)\](m)` runs (F-477, the run time's names of tuples; `one_library_tests/OneLibraryRunOpenedSizeTupleElement`). Limits, shown by runs: a value that the call returns at a type naming the opened size dies at a later dotted or functional call on it (R-1369); the checker refuses such a call as a juxtaposition operand (R-1370). Limits (read in the code): an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, or at a varargs parameter keeps the callee's class named by the opened size, and dies at load. Each call site keeps its instance table in a static field of its class, made at the site's first run (`CodeGen.openedSizeTable`; `compiler/codegen/OpenedSizeTableJUTest`), so a call misses only on an instance that the table lacks; a site in code that the code generator writes into a Java interface makes a fresh table at each call, read in the code (`CodeGen.openedSizeTable`). The share that the fresh table at each call held of microGPT's step at `8f138278c7`: F-489, the compiled step's split. Open defect, read in the code and shown by no run: a later arm that the code generator compiles twice (F-507, the arms run in line) holds two copies of a call site's table, each its own static field (`CodeGen.java:10182`); they hold the same instances, so only the table's cost doubles. The choice a later worker would get wrong: a static argument of the enclosing generic has no RTTI class of its own name (`E$RTTIc` does not exist); push it with `CONST.RTTI⟦E⟧`, which only a template's instantiation rewrites. Tests: `compiler_tests/NatOpenRun`, `one_library_tests/OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`, `compiler/codegen/OpenedSizeTableJUTest`. Detail: `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why", R-1173, and "The ladder"; the table: `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row"; the two copies, `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "Defects and their homes", item 5.

Now:

- F-456 **A compiled call that opens a value to its size instantiates the called function when the call runs, at the size read off the value.** Compiled path, both libraries. Where the checker opens a value of a trait whose `comprises` clause lists a type at a `where`-clause size (F-270) at a call, the code generator loads the callee's template at run time through `RTHelpers.loadClosureClass`, as a dispatch method's generic arm does, with the opened size's descriptor read off the argument that carries it and every other static argument's descriptor pushed, a static parameter of the enclosing generic's through the class loader's `CONST.RTTI` (`CodeGen.openedSizeCall`, `MethodInstantiater.RTTI_METHOD`); at the call no class name holds the opened size, and a type that names it is written at its nearest supertype that names none. So `array[\E\](n)` at a size computed at run time, which passes `reflect(n)` to a generic of rank 1 to 3, runs, and so do a list that grows and the ten programs of the compile ladder that stopped at load at such a size, as `V01Vec` and `V20Heads`, observed once at `ac5c0f3140`; at a tuple element type, `array[\(ZZ32,String)\](m)` runs (F-477, the run time's names of tuples; `one_library_tests/OneLibraryRunOpenedSizeTupleElement`). Limits, shown by runs: a value that the call returns at a type naming the opened size dies at a later dotted or functional call on it (R-1369); the checker refuses such a call as a juxtaposition operand (R-1370). Limits (read in the code): an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, or at a varargs parameter keeps the callee's class named by the opened size, and dies at load. Each call site keeps its instance table in a static field of its class, made at the site's first run (`CodeGen.openedSizeTable`; `compiler/codegen/OpenedSizeTableJUTest`), so a call misses only on an instance that the table lacks; a site in code that the code generator writes into a Java interface makes a fresh table at each call, read in the code (`CodeGen.openedSizeTable`). The share that the fresh table at each call held of microGPT's step at `8f138278c7`: F-489, the compiled step's split. Open defect, read in the code and shown by no run: a later arm that the code generator compiles twice (F-507, the arms run in line) holds two copies of a call site's table, each its own static field (`CodeGen.java:10161`); they hold the same instances, so only the table's cost doubles. The choice a later worker would get wrong: a static argument of the enclosing generic has no RTTI class of its own name (`E$RTTIc` does not exist); push it with `CONST.RTTI⟦E⟧`, which only a template's instantiation rewrites. Tests: `compiler_tests/NatOpenRun`, `one_library_tests/OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`, `compiler/codegen/OpenedSizeTableJUTest`. Detail: `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why", R-1173, and "The ladder"; the table: `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row"; the two copies, `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "Defects and their homes", item 5.

History blocks of the range:

- Written by the gather: 2026-12-18 21:53Z · rewritten · by climb batch 42 gather: citations re-mapped through git diff -U0 cc98657cc4 HEAD -- compiler/codegen/CodeGen.java, by rungs H's, C's, Z's and F's hunks, `openedSizeTable` found again by its name (the cited line was already stale at the base, where it is :10214)

Report sections that the entry cites: [S42] `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why"; [S43] `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row"; [S44] `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "Defects and their homes".

## F-479, changed

- Size: at the base 1838 characters; at the landing 1838 characters; now 1838 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-479 **Beside the library's sized generic `DOT` and number-by-vector or number-by-matrix products, a vocabulary's declaration at arrays without sizes is valid only generic in the element type.** At `RR64` alone, as `opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\])`, it overlaps the library's `opr DOT[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](me: Vector[\T,n\], other: Vector[\T,n\])` (`Library/FortressLibrary.fsi:1827-1842`, `:1955-1965`) at `RR64`, neither more specific, nothing at the meet: the Meet Rule refuses it (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"), and both paths refuse it in one component, though both accept it against the library (R-918); walk refuses the number-by-array case in one component at load (`tests/NumberTimesArrayBesideGenericVectorWalk.fss`). Generic in `T` by the library's bound, the library's sized declarations lie inside it and the pair is valid; the number-by-array products need one declaration per rank (F-75, the checker's positional rule). Neither C4's vocabulary nor `FlatArrays2` declares them now: the models' arrays carry their sizes, and the library's sized `DOT` and number products serve them (decision D, P-87). Evidence: `explorations/compile-ladder/rung-model-vocabularies-checker/probes/meet/SkDotCopy.fss`, `SkJuxCopy.fss` refused, `SkDotCopyGen.fss`, `SkJuxCopyGen2.fss` accepted, by `FORTRESS_LIBRARY=one bin/fortress typecheck` and by walk with empty caches (walk refuses `SkJuxCopy`'s shape at load, `tests/NumberTimesArrayBesideGenericVectorWalk.fss`; the probe itself was not run again). Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type"; `SKEPTIC.md` beside it, "Findings and fixes"; the ruling, `JUDGE.md`.

Now:

- F-479 **Beside the library's sized generic `DOT` and number-by-vector or number-by-matrix products, a vocabulary's declaration at arrays without sizes is valid only generic in the element type.** At `RR64` alone, as `opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\])`, it overlaps the library's `opr DOT[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](me: Vector[\T,n\], other: Vector[\T,n\])` (`Library/FortressLibrary.fsi:1839-1854`, `:1967-1977`) at `RR64`, neither more specific, nothing at the meet: the Meet Rule refuses it (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"), and both paths refuse it in one component, though both accept it against the library (R-918); walk refuses the number-by-array case in one component at load (`tests/NumberTimesArrayBesideGenericVectorWalk.fss`). Generic in `T` by the library's bound, the library's sized declarations lie inside it and the pair is valid; the number-by-array products need one declaration per rank (F-75, the checker's positional rule). Neither C4's vocabulary nor `FlatArrays2` declares them now: the models' arrays carry their sizes, and the library's sized `DOT` and number products serve them (decision D, P-87). Evidence: `explorations/compile-ladder/rung-model-vocabularies-checker/probes/meet/SkDotCopy.fss`, `SkJuxCopy.fss` refused, `SkDotCopyGen.fss`, `SkJuxCopyGen2.fss` accepted, by `FORTRESS_LIBRARY=one bin/fortress typecheck` and by walk with empty caches (walk refuses `SkJuxCopy`'s shape at load, `tests/NumberTimesArrayBesideGenericVectorWalk.fss`; the probe itself was not run again). Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type"; `SKEPTIC.md` beside it, "Findings and fixes"; the ruling, `JUDGE.md`.

History blocks of the range:

- Written by the gather: 2026-12-18 21:53Z · rewritten · by climb batch 42 gather: citations re-mapped through git diff -U0 cc98657cc4 HEAD -- Library/FortressLibrary.fsi, by rungs A's (+9 at :783) and C's (:1082, :1151) hunks

Report sections that the entry cites: [S45] `Specification/advanced/overloading.tex`, "Declarations with Static Parameters"; [S46] `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type".

## F-482, changed

- Size: at the base 891 characters; at the landing 891 characters; now 891 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-482 **A generic method call's string of static arguments is made at load wherever a static argument names a type variable or a size, also inside a tuple or an arrow, so a whole array prints compiled.** Compiled path, both libraries. `CodeGen.isSymbolic` reads the whole static argument, so the call's string, from which the closure's class is named, comes from `Naming.hashMethod` and `RTHelpers.symbolicLdc` at load, as at `ReadableArray1`'s `asString`, which calls `mapReduce[\String\]` on an `Indexed[\(ZZ32,T),ZZ32\]` (`Library/FortressLibrary.fss:2616-2627`). Limits: `AnyList`'s `||` of two lists of different element types still dies (R-1430). Evidence: `one_library_tests/OneLibraryRunArrayAsString` (`"" u` for `u = vector[\RR64,3\](1.5)` equals walk's `[0#3][ 1.5 1.5 1.5 ]`). Detail: `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "A whole array printed (R-1434)".

Now:

- F-482 **A generic method call's string of static arguments is made at load wherever a static argument names a type variable or a size, also inside a tuple or an arrow, so a whole array prints compiled.** Compiled path, both libraries. `CodeGen.isSymbolic` reads the whole static argument, so the call's string, from which the closure's class is named, comes from `Naming.hashMethod` and `RTHelpers.symbolicLdc` at load, as at `ReadableArray1`'s `asString`, which calls `mapReduce[\String\]` on an `Indexed[\(ZZ32,T),ZZ32\]` (`Library/FortressLibrary.fss:2628-2639`). Limits: `AnyList`'s `||` of two lists of different element types still dies (R-1430). Evidence: `one_library_tests/OneLibraryRunArrayAsString` (`"" u` for `u = vector[\RR64,3\](1.5)` equals walk's `[0#3][ 1.5 1.5 1.5 ]`). Detail: `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "A whole array printed (R-1434)".

History blocks of the range:

- Written by the gather: 2026-12-18 21:53Z · rewritten · by climb batch 42 gather: citations re-mapped through git diff -U0 cc98657cc4 HEAD -- Library/FortressLibrary.fss, by rungs A's and C's hunks above

Report sections that the entry cites: [S47] `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "A whole array printed (R-1434)".

## F-483, changed

- Size: at the base 1431 characters; at the landing 1596 characters; now 1596 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-483 **A dotted method's signature in the compiled overloading check is its plain receiver and its parameters, a one tuple-typed parameter read as the tuple's elements.** `OverloadingChecker.toMethodArrows` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:209`) puts the receiver in front of the parameters after the type's static arguments are put in, spreads one parameter of a tuple type of two or more elements without varargs or keywords (`tupleParamSpread`, `:242`), and reads a self-typed trait's receiver at its plain trait type (`plainReceiver`, `:232`), its self type kept for the exclusion test alone (P-157); a trait with a `comprises` clause keeps its self type (R-1438). So `m(x: I)` at `I = (ZZ32, ZZ32)` beside `m(a: ZZ32, b: ZZ32)` is refused by the Meet Rule for dotted methods, 'Invalid overloading of m in object Both', and no valid program reaches a bridge tie of the code generator's place order (F-455). Limits: a parameter of type `()` is not spread (R-1439), and a generic trait's two methods that meet only where its type parameter is a pair are accepted (R-1440). Evidence: the refusals observed in the tests named, and the members read in `OverloadingChecker.scala`. Tests: `compiler_tests/XXXMeetRuleDottedTupleParamRefused.test`, `XXXSelfTypedDottedReceiverRefused.test`. Detail: `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1382" and "R-1391".

Now:

- F-483 **A dotted method's signature in the compiled overloading check is its plain receiver and its parameters, a one tuple-typed parameter read as the tuple's elements.** `OverloadingChecker.toMethodArrows` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:211`) puts the receiver in front of the parameters after the type's static arguments are put in, spreads one parameter of a tuple type of two or more elements without varargs or keywords (`tupleParamSpread`, `:245`), and reads a self-typed trait's receiver at its plain trait type (`plainReceiver`, `:235`), its self type kept for the exclusion test alone (P-157); a trait with a `comprises` clause keeps its self type (R-1438). So `m(x: I)` at `I = (ZZ32, ZZ32)` beside `m(a: ZZ32, b: ZZ32)` is refused by the Meet Rule for dotted methods, 'Invalid overloading of m in object Both', and no valid program reaches a bridge tie of the code generator's place order (F-455). Limits: a parameter of type `()` is not spread (R-1439); a method whose one parameter has a type variable's type is read beside one of two or more parameters with those parameters as one tuple (`atOneParameter`, F-555), so a generic trait's or object's two methods that meet only where its type parameter is a tuple are refused. Evidence: the refusals observed in the tests named, and the members read in `OverloadingChecker.scala`. Tests: `compiler_tests/XXXMeetRuleDottedTupleParamRefused.test`, `XXXSelfTypedDottedReceiverRefused.test`. Detail: `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1382" and "R-1391".

History blocks of the range:

- Written by the gather: 2026-12-18 21:39Z · rewritten · from `explorations/compile-ladder/rung-checker-type-parameter-beside-tuple/REPORT.md`, "What changed and why" · by climb batch 42 gather: rung D record.md: R-1440 closed by atOneParameter; citations moved by rung C hunks in OverloadingChecker.scala (cites [S48])

Report sections that the entry cites: [S49] `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1382".

## F-490, changed

- Size: at the base 2662 characters; at the landing 2662 characters; now 2662 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-490 **A compiled class dispatches among a method's inherited overloads where a more specific one comes through a supertrait not its first, whether the type is generic or not.** Compiled path, both libraries, functional and dotted methods. A trait's or object's class still extends the class of its first supertrait only, and `dumpOverloadedMethodChaining` writes a dispatch method for each name that the type declares and for each inherited name that `CodeGen.laterSupertraitOverloadNames` finds (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1763`, `:1946-1950`): two declarations whose `self` parameter is at the same position, one whose domain lies strictly below the other's at the type's instance, that do not both come through the first supertrait; a domain that names the type's own static parameters is compared with them in scope. So where a trait's more specific overload, at another parameter type, comes through a later supertrait, the object's class holds the dispatch, and a call that reaches it at the wider declaration's method runs the narrower body, as walk does; the order of an `extends` clause does not decide which overload runs, outside the cases left out below. A narrowing at the same parameter types is bridged (F-455, the bridges of a later supertrait). In the one library, `CompactFullRange2D` and `CompactFullRange3D` list `CompactFullRange` before `FullRange2D` and `FullRange3D` (`Library/RangeInternals.fss:1461-1462`, `:1497-1498`), and they and the other rank-2 and rank-3 range objects hold the dispatch, so `=`, `INTERSECTION` and `FORWARD_CMP` between two rank-2 or rank-3 ranges at `Range`'s type run the ranges' own declarations, and `m[:] := n` between two arrays of one shape assigns. Left out: a declaration with static parameters of its own, a parametric operator, and a domain that names a static parameter other than the type's own. A generic dotted method that a subtrait declares again at a narrower parameter type runs the trait's body where a call reaches the object at the trait's type, whatever the order of the object's `extends` clause, so that case is no matter of the supertrait's place (R-1464, `compiler_tests/XXXGenericMethodNarrowedBySubtrait`). Tests: `compiler_tests/OverloadThroughLaterSupertrait`, `compiler_tests/OverloadThroughLaterSupertraitGeneric`, `one_library_tests/OneLibraryRunMatrixBoundsEquality`, each red on the base. Detail: `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row" and "2. The tests"; the cause as traced before the fix: `compile-ladder/plan-41/probes/r1435/REPORT.md`, "3. The cause, traced".

Now:

- F-490 **A compiled class dispatches among a method's inherited overloads where a more specific one comes through a supertrait not its first, whether the type is generic or not.** Compiled path, both libraries, functional and dotted methods. A trait's or object's class still extends the class of its first supertrait only, and `dumpOverloadedMethodChaining` writes a dispatch method for each name that the type declares and for each inherited name that `CodeGen.laterSupertraitOverloadNames` finds (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1763`, `:1946-1950`): two declarations whose `self` parameter is at the same position, one whose domain lies strictly below the other's at the type's instance, that do not both come through the first supertrait; a domain that names the type's own static parameters is compared with them in scope. So where a trait's more specific overload, at another parameter type, comes through a later supertrait, the object's class holds the dispatch, and a call that reaches it at the wider declaration's method runs the narrower body, as walk does; the order of an `extends` clause does not decide which overload runs, outside the cases left out below. A narrowing at the same parameter types is bridged (F-455, the bridges of a later supertrait). In the one library, `CompactFullRange2D` and `CompactFullRange3D` list `CompactFullRange` before `FullRange2D` and `FullRange3D` (`Library/RangeInternals.fss:1476-1477`, `:1512-1513`), and they and the other rank-2 and rank-3 range objects hold the dispatch, so `=`, `INTERSECTION` and `FORWARD_CMP` between two rank-2 or rank-3 ranges at `Range`'s type run the ranges' own declarations, and `m[:] := n` between two arrays of one shape assigns. Left out: a declaration with static parameters of its own, a parametric operator, and a domain that names a static parameter other than the type's own. A generic dotted method that a subtrait declares again at a narrower parameter type runs the trait's body where a call reaches the object at the trait's type, whatever the order of the object's `extends` clause, so that case is no matter of the supertrait's place (R-1464, `compiler_tests/XXXGenericMethodNarrowedBySubtrait`). Tests: `compiler_tests/OverloadThroughLaterSupertrait`, `compiler_tests/OverloadThroughLaterSupertraitGeneric`, `one_library_tests/OneLibraryRunMatrixBoundsEquality`, each red on the base. Detail: `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row" and "2. The tests"; the cause as traced before the fix: `compile-ladder/plan-41/probes/r1435/REPORT.md`, "3. The cause, traced".

History blocks of the range:

- Written by the gather: 2026-12-18 21:53Z · rewritten · by climb batch 42 gather: citations re-mapped through git diff -U0 cc98657cc4 HEAD -- Library/RangeInternals.fss, by rung C's hunks above (isEmpty declarations)

Report sections that the entry cites: [S43] `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row"; [S50] `compile-ladder/plan-41/probes/r1435/REPORT.md`, "3. The cause, traced".

## F-492, changed

- Size: at the base 1783 characters; at the landing 1783 characters; now 1783 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-492 **Under `FORTRESS_LIBRARY=one`, the compiled checker's walks of an api leave its `grammar` declarations to their expansions.** The three walks that entered them, `TypeWellFormedChecker.walk`, its `parameterTypeSpans` finder, which runs where the api writes a numeral type, and `assertAfterTypeChecking`'s `outFinder`, each leave a `GrammarDecl` as it is (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala:69`, `:477`; `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:2530`), as the disambiguator does (`ExprDisambiguator.scala:321`); a template is checked where it expands. So a program that imports a grammar api with an `Id` gap, as `fn i => b` for `i:Id`, a template that names the program's function, as R-291's `(userDouble(a))`, and a typed function expression in a template, R-1202's, compile, and the APL program links (F-491, microGPT's programs compiled). Limits: the generated Scala `Walker` still rebuilds a template gap of a concrete class from its null fields: a `TemplateGapId` has null `apiName` and `text`, and the `Walker` reaches it through its parameter's `SParam` case, matches it as `SId` and rebuilds it as `new Id(info, null, null)`, which throws (`scala_src/nodes/FortressAst.scala:643`), so a walk that enters a grammar declaration crashes; none of the checker's walks enters one. Without the selector, R-288 stops a grammar first. Test: `one_library_tests/GrammarApiTemplatesUse.test`, red on the base with 'Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null'. Detail: `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why"; the crash as traced before the fix, `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "2. Wall 1: R-1063".

Now:

- F-492 **Under `FORTRESS_LIBRARY=one`, the compiled checker's walks of an api leave its `grammar` declarations to their expansions.** The three walks that entered them, `TypeWellFormedChecker.walk`, its `parameterTypeSpans` finder, which runs where the api writes a numeral type, and `assertAfterTypeChecking`'s `outFinder`, each leave a `GrammarDecl` as it is (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala:70`, `:486`; `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:2559`), as the disambiguator does (`ExprDisambiguator.scala:321`); a template is checked where it expands. So a program that imports a grammar api with an `Id` gap, as `fn i => b` for `i:Id`, a template that names the program's function, as R-291's `(userDouble(a))`, and a typed function expression in a template, R-1202's, compile, and the APL program links (F-491, microGPT's programs compiled). Limits: the generated Scala `Walker` still rebuilds a template gap of a concrete class from its null fields: a `TemplateGapId` has null `apiName` and `text`, and the `Walker` reaches it through its parameter's `SParam` case, matches it as `SId` and rebuilds it as `new Id(info, null, null)`, which throws (`scala_src/nodes/FortressAst.scala:643`), so a walk that enters a grammar declaration crashes; none of the checker's walks enters one. Without the selector, R-288 stops a grammar first. Test: `one_library_tests/GrammarApiTemplatesUse.test`, red on the base with 'Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null'. Detail: `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why"; the crash as traced before the fix, `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "2. Wall 1: R-1063".

History blocks of the range:

- Written by the gather: 2026-12-18 21:53Z · rewritten · by climb batch 42 gather: citations re-mapped through git diff -U0 cc98657cc4 HEAD -- TypeWellFormedChecker.scala and STypesUtil.scala, by rung Z's hunks above and rung A's in STypesUtil

Report sections that the entry cites: [S51] `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why"; [S52] `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "2. Wall 1: R-1063".

## F-493, changed

- Size: at the base 1940 characters; at the landing 1940 characters; now 1940 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-493 **A template's gap or use written in parentheses keeps them through the expansion, on both paths.** At the template's parse, `ExprFactory.makeInParentheses` marks a `TemplateGapExpr` parenthesized and gives a macro use (`_SyntaxTransformationExpr`) a parenthesized copy (`ProjectFortress/src/com/sun/fortress/nodes_util/ExprFactory.java:1979`, `:1984`); at the expansion `Transform.forTemplateGapOnly` gives a parenthesized gap's value in parentheses, and `Transform.defaultTransformationNodeCase` a parenthesized use's expansion (`ProjectFortress/src/com/sun/fortress/syntax_abstractions/phases/Transform.java:556-559`, `:660-663`). So the APL grammar's binding template `(fn n => (r))((e))` arrives as written, and the compiled checker's rule for an applied function expression, which needs a parenthesized argument (`scala_src/typechecker/impls/Operators.scala:341-348`), fires as it does for the form written in a program; `<[ (a) ]>` and `<[ 42 ]>` passed as an argument compile. Limits: where the api's entry is read back from the analyzed cache in a later JVM, a gap loses its parentheses, so a second program of the APL grammar's form is refused (R-1468); a use's parentheses are the using component's and carry over. The choice a later worker would get wrong: a second compile of a grammar program in one caches folder can refuse what the first accepted, by the cache, not by the program. Walk runs the APL program's quick check 7 of 7 and the team's seventeen grammar programs print the same, old code and new. Tests: `one_library_tests/GrammarParenGapUse.test`, `GrammarWholeTemplateUse.test`; R-1468 by the commands in its row. Detail: `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why", "4. R-290, traced" and "5. The analyzed cache drops a template gap's info (R-1468)"; the use read back from the cache, `compile-ladder/rung-grammar-templates-compiled/SKEPTIC.md`, "What I checked".

Now:

- F-493 **A template's gap or use written in parentheses keeps them through the expansion, on both paths.** At the template's parse, `ExprFactory.makeInParentheses` marks a `TemplateGapExpr` parenthesized and gives a macro use (`_SyntaxTransformationExpr`) a parenthesized copy (`ProjectFortress/src/com/sun/fortress/nodes_util/ExprFactory.java:1992`, `:1997`); at the expansion `Transform.forTemplateGapOnly` gives a parenthesized gap's value in parentheses, and `Transform.defaultTransformationNodeCase` a parenthesized use's expansion (`ProjectFortress/src/com/sun/fortress/syntax_abstractions/phases/Transform.java:556-559`, `:660-663`). So the APL grammar's binding template `(fn n => (r))((e))` arrives as written, and the compiled checker's rule for an applied function expression, which needs a parenthesized argument (`scala_src/typechecker/impls/Operators.scala:341-348`), fires as it does for the form written in a program; `<[ (a) ]>` and `<[ 42 ]>` passed as an argument compile. Limits: where the api's entry is read back from the analyzed cache in a later JVM, a gap loses its parentheses, so a second program of the APL grammar's form is refused (R-1468); a use's parentheses are the using component's and carry over. The choice a later worker would get wrong: a second compile of a grammar program in one caches folder can refuse what the first accepted, by the cache, not by the program. Walk runs the APL program's quick check 7 of 7 and the team's seventeen grammar programs print the same, old code and new. Tests: `one_library_tests/GrammarParenGapUse.test`, `GrammarWholeTemplateUse.test`; R-1468 by the commands in its row. Detail: `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why", "4. R-290, traced" and "5. The analyzed cache drops a template gap's info (R-1468)"; the use read back from the cache, `compile-ladder/rung-grammar-templates-compiled/SKEPTIC.md`, "What I checked".

History blocks of the range:

- Written by the gather: 2026-12-18 21:53Z · rewritten · by climb batch 42 gather: citations re-mapped through git diff -U0 cc98657cc4 HEAD -- nodes_util/ExprFactory.java, by rung C's hunks above

Report sections that the entry cites: [S51] `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why"; [S53] `compile-ladder/rung-grammar-templates-compiled/SKEPTIC.md`, "What I checked".

## F-502, changed

- Size: at the base 2547 characters; at the landing 2547 characters; now 2547 characters, over 600.
- Section now: "Execution model".

At the base:

- F-502 **The team's traces of unboxing are a table of representations by type, a comment in the code generator, and a bytecode optimizer that does not run on today's class files.** The table, `compiler/optimization/Unbox.java`, lists what to unbox (a primitive, a singleton object, unboxed fields, and a `comprises` clause whose types are unboxable) with a JVM representation for each; it says nothing of generics, of instantiation or of arrays, and no code calls it (F-129). The comment, at the loads of an object factory's parameters, says "when we unbox, this will be type-dependent" (`compiler/codegen/CodeGen.java:6280`). The optimizer, `compiler/asmbytecodeoptimizer/`, reads a compiled jar, inlines native wrappers, removes pairs of boxing and unboxing calls by abstract interpretation (`DefUseChains.java`) and writes `optimizedbytecode_cache` (`bin/BytecodeOptimize`); its tests are switched off (F-185). Run on the expanded leaf of `Matrix.mul` at `RR64` in `ByteCodeOptimizer.optimize`'s order: `Inlining` stops with a `NullPointerException`, since it reads the compiler's prelude jars by a relative path (`Inlining.java:308-310`) and inlines only calls into `CompilerBuiltin` and `CompilerLibrary`; `AbstractInterpretation` throws "pushStack: … causes stack overflow" (`AbstractInterpretationContext.java:153`); `DefUseChains` marks no value boxed, and its removal is commented out (`DefUseChains.java:57`); the class written back fails ASM's `CheckClassAdapter`. The class loader's empty stub, `if (false)`, whose comment promises "all the magic expando-stuff" (`InstantiatingClassloader.getClass`), is in the loader's first commit, before generic instantiation was built; the expansion is in another method (F-18), and nothing read ties the stub to unboxing (inferred). The specification's future-work appendix summarises a note in which a `value` type is an unboxed type, and a field or an element of such a type carries no header (`Specification/appendices/future.tex:29-44`); the note itself is not in the tree. No source read states a design in which the class loader unboxes. So an unboxing pass on compiled bytecode cannot build on the optimizer as it is. Evidence: read in the code and in the git history; the optimizer's failures observed once, on one class, by a scratch harness (`perf-probes/unboxing-sliceH/TeamOptHarness.java`). Detail: `perf-probes/unboxing-plan/PLAN.md`, "5. The team's design: one design in two layers?"; `perf-probes/unboxing-sliceH/REPORT.md`, "The mechanism: the team's optimizer first, then ASM".

Now:

- F-502 **The team's traces of unboxing are a table of representations by type, a comment in the code generator, and a bytecode optimizer that does not run on today's class files.** The table, `compiler/optimization/Unbox.java`, lists what to unbox (a primitive, a singleton object, unboxed fields, and a `comprises` clause whose types are unboxable) with a JVM representation for each; it says nothing of generics, of instantiation or of arrays, and no code calls it (F-129). The comment, at the loads of an object factory's parameters, says "when we unbox, this will be type-dependent" (`compiler/codegen/CodeGen.java:6282`). The optimizer, `compiler/asmbytecodeoptimizer/`, reads a compiled jar, inlines native wrappers, removes pairs of boxing and unboxing calls by abstract interpretation (`DefUseChains.java`) and writes `optimizedbytecode_cache` (`bin/BytecodeOptimize`); its tests are switched off (F-185). Run on the expanded leaf of `Matrix.mul` at `RR64` in `ByteCodeOptimizer.optimize`'s order: `Inlining` stops with a `NullPointerException`, since it reads the compiler's prelude jars by a relative path (`Inlining.java:308-310`) and inlines only calls into `CompilerBuiltin` and `CompilerLibrary`; `AbstractInterpretation` throws "pushStack: … causes stack overflow" (`AbstractInterpretationContext.java:153`); `DefUseChains` marks no value boxed, and its removal is commented out (`DefUseChains.java:57`); the class written back fails ASM's `CheckClassAdapter`. The class loader's empty stub, `if (false)`, whose comment promises "all the magic expando-stuff" (`InstantiatingClassloader.getClass`), is in the loader's first commit, before generic instantiation was built; the expansion is in another method (F-18), and nothing read ties the stub to unboxing (inferred). The specification's future-work appendix summarises a note in which a `value` type is an unboxed type, and a field or an element of such a type carries no header (`Specification/appendices/future.tex:29-44`); the note itself is not in the tree. No source read states a design in which the class loader unboxes. So an unboxing pass on compiled bytecode cannot build on the optimizer as it is. Evidence: read in the code and in the git history; the optimizer's failures observed once, on one class, by a scratch harness (`perf-probes/unboxing-sliceH/TeamOptHarness.java`). Detail: `perf-probes/unboxing-plan/PLAN.md`, "5. The team's design: one design in two layers?"; `perf-probes/unboxing-sliceH/REPORT.md`, "The mechanism: the team's optimizer first, then ASM".

History blocks of the range:

- Written by the gather: 2026-12-18 21:53Z · rewritten · by climb batch 42 gather: citations re-mapped through git diff -U0 cc98657cc4 HEAD -- compiler/codegen/CodeGen.java, by rung H's hunks above

Report sections that the entry cites: [S54] `perf-probes/unboxing-plan/PLAN.md`, "5. The team's design: one design in two layers?"; [S55] `perf-probes/unboxing-sliceH/REPORT.md`, "The mechanism: the team's optimizer first, then ASM".

## F-503, changed

- Size: at the base 2045 characters; at the landing 2045 characters; now 2045 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-503 **The compiled checker instantiates a generic functional method's own and lifted static parameters in one substitution, and renames the method's own parameters apart from the receiver's inferred static arguments and its type's lifted parameters apart from the static arguments written at its call.** Compiled path. So a call whose own static argument, inferred or written, has the name of one of the type's static parameters (the method's `e` inferred as `r` beside `Bx`'s own `r`, or `glue[\r\](a, b)`) and a call whose receiver's static argument has the name of one of the method's own (the receiver's `p` inferred as `e` beside `glue[\nat e\]`) each compile and run. The checker's check of a written static argument against its bounds is F-70's (the bound check at a call). Open defect, read in the code and shown by no run: `instantiateMethodApart` (`scala_src/useful/STypesUtil.scala:2227`, R-627's renaming apart) builds its renamed static parameters with `NF.makeStaticParam`, which drops their lower bounds, so a call where such a lower bound decides whether the method applies would be judged without it (inferred). The choice a later worker would get wrong: a renaming apart of the own parameters is keyed by the names that the solved receiver's arguments mention, after the solve (`inferStaticParamsHelper`, `renameApart`), not by the call's argument types. Tests: `compiler_tests/GenericObjectFunctionalMethodCompiled` (its `glueAt`, `productAt` and `glueWrittenAt`), `GenericFunctionalMethodReceiverArgOwnName`. Evidence: observed in those tests' runs on `8d32d70a88`, and on `f9234b30f3` for `glueWrittenAt`; C5's quick check, whose step calls such a method, runs compiled (F-491, microGPT's programs compiled). Detail: `compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why"; the renaming apart at a written static argument and the dropped lower bounds, `compile-ladder/rung-checker-static-name-capture/SKEPTIC.md`, "3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)".

Now:

- F-503 **The compiled checker instantiates a generic functional method's own and lifted static parameters in one substitution, and renames the method's own parameters apart from the receiver's inferred static arguments and its type's lifted parameters apart from the static arguments written at its call.** Compiled path. So a call whose own static argument, inferred or written, has the name of one of the type's static parameters (the method's `e` inferred as `r` beside `Bx`'s own `r`, or `glue[\r\](a, b)`) and a call whose receiver's static argument has the name of one of the method's own (the receiver's `p` inferred as `e` beside `glue[\nat e\]`) each compile and run. The checker's check of a written static argument against its bounds is F-70's (the bound check at a call). Open defect, read in the code and shown by no run: `instantiateMethodApart` (`scala_src/useful/STypesUtil.scala:2256`, R-627's renaming apart) builds its renamed static parameters with `NF.makeStaticParam`, which drops their lower bounds, so a call where such a lower bound decides whether the method applies would be judged without it (inferred). The choice a later worker would get wrong: a renaming apart of the own parameters is keyed by the names that the solved receiver's arguments mention, after the solve (`inferStaticParamsHelper`, `renameApart`), not by the call's argument types. Tests: `compiler_tests/GenericObjectFunctionalMethodCompiled` (its `glueAt`, `productAt` and `glueWrittenAt`), `GenericFunctionalMethodReceiverArgOwnName`. Evidence: observed in those tests' runs on `8d32d70a88`, and on `f9234b30f3` for `glueWrittenAt`; C5's quick check, whose step calls such a method, runs compiled (F-491, microGPT's programs compiled). Detail: `compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why"; the renaming apart at a written static argument and the dropped lower bounds, `compile-ladder/rung-checker-static-name-capture/SKEPTIC.md`, "3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)".

History blocks of the range:

- Written by the gather: 2026-12-18 21:53Z · rewritten · by climb batch 42 gather: citations re-mapped through git diff -U0 cc98657cc4 HEAD -- scala_src/useful/STypesUtil.scala, by rung Z's hunks above

Report sections that the entry cites: [S56] `compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why"; [S57] `compile-ladder/rung-checker-static-name-capture/SKEPTIC.md`, "3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)".

## F-507, changed

- Size: at the base 1819 characters; at the landing 1821 characters; now 1821 characters, over 600.
- Section now: "Execution model".

At the base:

- F-507 **Compiled, a group's later arm is made a task only where it may fork; elsewhere it runs in line under a stand-in in its task's place in the pedigree.** `CodeGen.genParallelExprs` asks `BaseTask.armInLine()` at the group's start for each arm after the first that holds no `try`, `label` or `atomic`; where `forkIfProfitable` would not fork, always at one thread, it takes the arm's pedigree value there and makes no task, and runs the arm at its join under the worker's reusable `BaseTask.ArmInLine`, which takes the parent, transaction, depth, magic number and that value, and gives the task trace the arm's task class's name. The arm's code is compiled twice, and a later arm nested inside d - 1 later arms 2^d times, with a new task class for each copy of its enclosing arm (R-1475); each numeral place in it is one place, read by every copy (`CodeGen.placeOf`). Draws, every value and the task trace equal those of the arm made a task, but for a nested later arm at one thread, whose trace names its copy's task class (`$task2` where the arm made a task names `$task1`). Tests: `compiler/codegen/ArmInLineJUTest`, `compiler_tests/ArmInLineNumeralOnceCompiled`, `ArmInLinePedigreeCompiled`, `DrandomScheduleFreeCompiled`. The choice a later worker would get wrong: a lazy task must take its pedigree value where the task would have been made, at the group's start, since a value taken at the join gives other draws, and the trace's chain (`runtime.printTaskTrace`, which reads `BaseTask.parent`) must still name the task's class. Detail: `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "What changed and why"; the nested later arm, `compile-ladder/rung-compiled-arms-in-line/SKEPTIC.md`, "Finding 1: a later arm nested in a later arm gets a new task class and copy for each copy of its enclosing arm".

Now:

- F-507 **Compiled, a group's later arm is made a task only where it may fork; elsewhere it runs in line under a stand-in in its task's place in the pedigree.** `CodeGen.genParallelExprs` asks `BaseTask.armInLine()` at the group's start for each arm after the first that holds no `try`, `label` or `atomic`; where `forkIfProfitable` would not fork, always at one thread, it takes the arm's pedigree value there and makes no task, and runs the arm at its join under the worker's reusable `BaseTask.ArmInLine`, which takes the parent, transaction, depth, magic number and that value, and gives the task trace the arm's task class's name. The arm's code is compiled twice, and a later arm nested inside d - 1 later arms 2^d times, with a new task class for each copy of its enclosing arm (R-1475); each numeral place in it is one place, read by every copy (`CodeGen.placeOf`). Draws, every value and the task trace equal those of the arm made a task, but for a nested later arm at one thread, whose trace names its copy's task class (`$task@2` where the arm made a task names `$task@1`). Tests: `compiler/codegen/ArmInLineJUTest`, `compiler_tests/ArmInLineNumeralOnceCompiled`, `ArmInLinePedigreeCompiled`, `DrandomScheduleFreeCompiled`. The choice a later worker would get wrong: a lazy task must take its pedigree value where the task would have been made, at the group's start, since a value taken at the join gives other draws, and the trace's chain (`runtime.printTaskTrace`, which reads `BaseTask.parent`) must still name the task's class. Detail: `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "What changed and why"; the nested later arm, `compile-ladder/rung-compiled-arms-in-line/SKEPTIC.md`, "Finding 1: a later arm nested in a later arm gets a new task class and copy for each copy of its enclosing arm".

History blocks of the range:

- Written by the gather: 2026-12-18 21:40Z · rewritten · from `explorations/compile-ladder/rung-compiled-task-class-names/REPORT.md`, "1. What changed and why" · by climb batch 42 gather: rung T record.md: task class names $task@<N> (cites [S15])

Report sections that the entry cites: [S58] `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "What changed and why"; [S59] `compile-ladder/rung-compiled-arms-in-line/SKEPTIC.md`, "Finding 1: a later arm nested in a later arm gets a new task class and copy for each copy of its enclosing arm".

## F-512, changed

- Size: at the base 1393 characters; at the landing 1393 characters; now 1393 characters, over 600.
- Section now: "Execution model".

At the base:

- F-512 **In microGPT's compiled step every call of the library's bounds check `offset` comes from a subscript in the programs' vocabularies; the library's matrix product reads by `get` and makes none.** `Matrix.mul`'s leaf and the library's element-wise closures read by the 0-based `get`, which checks nothing (`Library/FortressLibrary.fss:2405`, the team's "0-based non-bounds-checked indexing"), so a read of the product makes one check, the JVM's range check of the store, and a subscript `a[i]` or `m[i,j]`, which runs `get(offset(i))` (`:2393`), makes two. A step makes 114,489 calls in C5, over 99 % at lines of `explorations/run-c5/fable/lib/ArrayAlgebra.fss`, and 39,785 in C4, at lines of `explorations/run-c4/src/FlatArrays.fss`, against the product's 438,384 and 496,752 reads (F-499); about 67,600 of C5's calls and 7,200 of C4's are of the rank-2 `offset`. Under slice 3's Java product (F-500) C5 makes 104,169. Limits: counted on the scratch floor F1 (F-497), one pair of runs a program; the sites from one call in 97, sampled. The counter is a measuring device, not a way to build: a scratch class-loader hook that counts the calls of the library's `offset` and changes no value (`perf-probes/sized-bounds/sized-kernels.patch`, `sites.py`). Evidence: measured, two runs of different step counts differenced. Detail: `perf-probes/sized-bounds/REPORT.md`, "Where `offset` runs".

Now:

- F-512 **In microGPT's compiled step every call of the library's bounds check `offset` comes from a subscript in the programs' vocabularies; the library's matrix product reads by `get` and makes none.** `Matrix.mul`'s leaf and the library's element-wise closures read by the 0-based `get`, which checks nothing (`Library/FortressLibrary.fss:2417`, the team's "0-based non-bounds-checked indexing"), so a read of the product makes one check, the JVM's range check of the store, and a subscript `a[i]` or `m[i,j]`, which runs `get(offset(i))` (`:2405`), makes two. A step makes 114,489 calls in C5, over 99 % at lines of `explorations/run-c5/fable/lib/ArrayAlgebra.fss`, and 39,785 in C4, at lines of `explorations/run-c4/src/FlatArrays.fss`, against the product's 438,384 and 496,752 reads (F-499); about 67,600 of C5's calls and 7,200 of C4's are of the rank-2 `offset`. Under slice 3's Java product (F-500) C5 makes 104,169. Limits: counted on the scratch floor F1 (F-497), one pair of runs a program; the sites from one call in 97, sampled. The counter is a measuring device, not a way to build: a scratch class-loader hook that counts the calls of the library's `offset` and changes no value (`perf-probes/sized-bounds/sized-kernels.patch`, `sites.py`). Evidence: measured, two runs of different step counts differenced. Detail: `perf-probes/sized-bounds/REPORT.md`, "Where `offset` runs".

History blocks of the range:

- Written by the gather: 2026-12-18 21:53Z · rewritten · by climb batch 42 gather: citations re-mapped through git diff -U0 cc98657cc4 HEAD -- Library/FortressLibrary.fss, by rungs A's and C's hunks above

Report sections that the entry cites: [S60] `perf-probes/sized-bounds/REPORT.md`, "Where `offset` runs".

## F-516, changed

- Size: at the base 2337 characters; at the landing 2337 characters; now 2337 characters, over 600.
- Section now: "Execution model".

At the base:

- F-516 **The arrays' static sizes prove 55 % of C5's and 77 % of C4's compiled calls of `offset` in range, by two rules that the tree does not build.** The first: an index bound by a range written with the array's size, as `for j <- 0#c` over a `Matrix[\T,r,c\]`, 7.0 % of C5's calls and none of C4's. The second: an index that is the parameter of a function given to a tabulator of the array's size, which rests on a promise, that the tabulator applies its function only inside its range, that nothing in the tree states. Reading those sites by `get`, by hand in scratch copies of the vocabularies (9 and 11 lines), took 1.12 ms (19.4 %) off C5's step on slice 3's Java product (F-500), every round by the fastest step and mixed by the median step, and nothing measurable off C4's; on the floor F1 both moved within the spread. The gain is in the rank-2 `offset`, whose cost F-513 explains. By reading, a `for` loop reaches the compiled checker as `exp.loop(fn x => body)` (`compiler/desugarer/PreTypeCheckDesugaringVisitor.java:378`), and a subscript as the call of `opr[]` that `AssignmentAndSubscriptDesugarer` writes before the checker (`compiler/PreTypeCheckDesugarer.java:110-114`; F-452), so the code generator and the class loader see neither the range nor the subscript. A proof by the first rule is a fact that the checker would hold about a function literal's parameter. A rule that trusts `(lo#n).loop` names the library's `#` and `loop`, which P-190's words reach (way 8a of `reviews/array-design-decisions-2026-12-12.md`, fork 8), and a table of the library's tabulators in the checker is the one that P-190 declines (8c). The form that names no library function is an index type that carries its range, with the unchecked subscript chosen by overloading (8i), neither built nor measured. Limits: the sites classified by reading; the proof not built. Evidence: measured, the sized-bounds probe's rounds 1 to 7 on the scratch floor F1 (F-497), 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), boot 2026-12-12 02:08:46, JDK 25.0.5, at `nice -n 19`, loads 0.7 to 4.2; the quick checks' lines the floor's; the desugaring read in the code. Detail: `perf-probes/sized-bounds/REPORT.md`, "What the sizes prove, and how a compiler would prove it" and "The numbers"; the ways, `reviews/array-design-decisions-2026-12-12.md`, fork 8.

Now:

- F-516 **The arrays' static sizes prove 55 % of C5's and 77 % of C4's compiled calls of `offset` in range, by two rules that the tree does not build.** The first: an index bound by a range written with the array's size, as `for j <- 0#c` over a `Matrix[\T,r,c\]`, 7.0 % of C5's calls and none of C4's. The second: an index that is the parameter of a function given to a tabulator of the array's size, which rests on a promise, that the tabulator applies its function only inside its range, that nothing in the tree states. Reading those sites by `get`, by hand in scratch copies of the vocabularies (9 and 11 lines), took 1.12 ms (19.4 %) off C5's step on slice 3's Java product (F-500), every round by the fastest step and mixed by the median step, and nothing measurable off C4's; on the floor F1 both moved within the spread. The gain is in the rank-2 `offset`, whose cost F-513 explains. By reading, a `for` loop reaches the compiled checker as `exp.loop(fn x => body)` (`compiler/desugarer/PreTypeCheckDesugaringVisitor.java:378`), and a subscript as the call of `opr[]` that `AssignmentAndSubscriptDesugarer` writes before the checker (`compiler/PreTypeCheckDesugarer.java:120-124`; F-452), so the code generator and the class loader see neither the range nor the subscript. A proof by the first rule is a fact that the checker would hold about a function literal's parameter. A rule that trusts `(lo#n).loop` names the library's `#` and `loop`, which P-190's words reach (way 8a of `reviews/array-design-decisions-2026-12-12.md`, fork 8), and a table of the library's tabulators in the checker is the one that P-190 declines (8c). The form that names no library function is an index type that carries its range, with the unchecked subscript chosen by overloading (8i), neither built nor measured. Limits: the sites classified by reading; the proof not built. Evidence: measured, the sized-bounds probe's rounds 1 to 7 on the scratch floor F1 (F-497), 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), boot 2026-12-12 02:08:46, JDK 25.0.5, at `nice -n 19`, loads 0.7 to 4.2; the quick checks' lines the floor's; the desugaring read in the code. Detail: `perf-probes/sized-bounds/REPORT.md`, "What the sizes prove, and how a compiler would prove it" and "The numbers"; the ways, `reviews/array-design-decisions-2026-12-12.md`, fork 8.

History blocks of the range:

- Written by the gather: 2026-12-18 21:53Z · rewritten · by climb batch 42 gather: citations re-mapped through git diff -U0 cc98657cc4 HEAD -- compiler/PreTypeCheckDesugarer.java, by rung A's hunk (the alias expansion before the assignment desugaring), found again by its words

Report sections that the entry cites: [S61] `perf-probes/sized-bounds/REPORT.md`, "What the sizes prove, and how a compiler would prove it".

## F-521, changed

- Size: at the base 2534 characters; at the landing 2214 characters; now 2214 characters, over 600.
- Section now: "Execution model".

At the base:

- F-521 **The compiled path writes its class files at class-file version 50 with stack-map tables, and seven of the one library's number classes load only through the verifier fallback that the JVM allows at version 50 alone.** The version is the one constant `JVM_BYTECODE_VERSION` (`runtimeSystem/InstantiatingClassloader.java:78`, `Opcodes.V1_6`), which the code generator and the class loader read; their writers compute the frames with ASM's `COMPUTE_FRAMES`. The classes `fortress.FortressLibrary$ZZ`, `$ZZ32`, `$RR64`, `$ZZ64`, `$NN64`, `fortress.FortressBuiltin$NN32` and `$RR32` fail the JVM's type-checking verifier, because some of their frames record `java/lang/Object` at a join where the real type is needed (R-1477). So the constant cannot be raised for every class until they are fixed, also for a later step that needs version 51 or above, such as `invokedynamic`: raised to 51, `ZZ32` fails to load with `VerifyError: Bad return type` (R-1477). A class outside the seven can rise alone: a program's `CC64`, its three superclasses and its component class, raised to 72.65535, passed the type checker (F-532). A raise past 71 also needs the loader's ASM replaced (R-1483). The same seven fall back on JDK 28 EA, with and without `--enable-preview`. JDK 25 has no option that turns the fallback off: `java -XX:-FailOverToOldVerifier -version` answers "Unrecognized VM option 'FailOverToOldVerifier'"; so the oracle at version 50 is the verification log's "Fail over" lines (`-Xlog:verification=info`). No program fails today. Limits: one program, `CC64MandelbrotStored`, on the one library; the 559 stamped classes that it loaded passed the type checker; other programs' stamped classes and the compiler's prelude were not logged. Evidence: observed in one run at `e188e9ab72` on JDK 25.0.5.1, the class files counted (894 stamped, the 1,575 of `FortressLibrary`'s jar and the 64 of the program's, all version 50.0) and the JVM's verification log read, then a scratch run with two classes raised to 51; the cause read in the code (`compiler/codegen/ManglingClassWriter.java:39-55`); the seven again in runs at `2114edecbe` on JDK 25.0.5.1 and JDK 28 EA `28-ea+28-2339`; the option's refusal by a command run on JDK 25.0.5.1. Detail: `reviews/valhalla-state-2026-12-14.md`, "5. What the tree's class files are today (measured)"; the JDK 28 runs, `perf-probes/valhalla-ea/REPORT.md`, "4.1 The classes as compiled, and the verifier"; the option, `reviews/verifier-class-version-dossier-2026-12-14.md`, "3.2 The mechanics".

Now:

- F-521 **The compiled path wrote its class files at class-file version 50 until climb batch 42's rung F, and seven of the one library's number classes loaded only through the verifier fallback; it now writes version 69, with frames that a registry computes without loading a class, and no class falls back.** The version is the one constant `JVM_BYTECODE_VERSION` (`runtimeSystem/InstantiatingClassloader.java:78`, `Opcodes.V25`), which the code generator and the class loader read; their writers compute the frames with ASM's `COMPUTE_FRAMES`, each join answered by the registry (F-554). At version 50 the classes `fortress.FortressLibrary$ZZ`, `$ZZ32`, `$RR64`, `$ZZ64`, `$NN64`, `fortress.FortressBuiltin$NN32` and `$RR32` failed the JVM's type-checking verifier, because some of their frames recorded `java/lang/Object` at a join where the real type is needed (R-1477, fixed); raised to 51 without the fix, `ZZ32` failed to load with `VerifyError: Bad return type`. The same seven fell back on JDK 28 EA, with and without `--enable-preview`. A raise past 71 also needs the loader's ASM replaced (R-1483). JDK 25 has no option that turns the fallback off: `java -XX:-FailOverToOldVerifier -version` answers "Unrecognized VM option 'FailOverToOldVerifier'"; at 69 there is no fallback, and a frame that the verifier refuses is a `VerifyError` at load. Evidence: the base's state observed in one run at `e188e9ab72` on JDK 25.0.5.1, the class files counted (894 stamped, the 1,575 of `FortressLibrary`'s jar and the 64 of the program's, all version 50.0) and the JVM's verification log read; the seven again in runs at `2114edecbe` on JDK 25.0.5.1 and JDK 28 EA `28-ea+28-2339`; the option's refusal by a command run on JDK 25.0.5.1; version 69 without a fallback by `StackMapJoinJUTest` and the finish-up's runs (F-554). Detail: `reviews/valhalla-state-2026-12-14.md`, "5. What the tree's class files are today (measured)"; the JDK 28 runs, `perf-probes/valhalla-ea/REPORT.md`, "4.1 The classes as compiled, and the verifier"; the option, `reviews/verifier-class-version-dossier-2026-12-14.md`, "3.2 The mechanics"; the raise, `compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-18 21:37Z · rewritten · from `explorations/compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why" · by climb batch 42 gather: rung F record.md, Sentences that the change makes false: F-521 (cites [S11])

Report sections that the entry cites: [S62] `reviews/valhalla-state-2026-12-14.md`, "5. What the tree's class files are today (measured)"; [S63] `perf-probes/valhalla-ea/REPORT.md`, "4.1 The classes as compiled, and the verifier"; [S64] `reviews/verifier-class-version-dossier-2026-12-14.md`, "3.2 The mechanics"; [S11] `compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why".

## F-523, changed

- Size: at the base 1882 characters; at the landing 1882 characters; now 1882 characters, over 600.
- Section now: "The specification and the repository's lineage".

At the base:

- F-523 **The specification's "a program must not read values that were never written" has stood unchanged from the 1.0 alpha of 2006-09-19 through the Working Draft of 2011, while its arrays chapter makes the initialisation of an element before its first read the programmer's duty.** The sentence is in the memory model's principles, whose subject is a program that breaks the memory model, and goes on "When a program fails, it must fail gracefully by throwing an exception" (`Specification/basic/memory-model.tex:41-43`). The arrays chapter says "The programmer must also assure that an element is initialized before it is first read", with the footnote "The present implementation signals a fatal error in case of duplicate initialization, or if an uninitialized element is read" (`advanced/parallelism-locality/arrays-distributed.tex:71`): it calls the raise the implementation of its day and requires no check; `init`'s comment in `Library/FortressLibrary.fsi:1561-1565` repeats it. These arrays texts first appear in 1.0 of 2008-03-31. The specification gives no type a default or zero value. Today's raise on both paths is an error that no `catch` takes; whether such a read raises at all is the curator's to decide (R-1478). The choice a later worker would get wrong: dating the sentence by the repository's LaTeX, whose first commit (`0f49d86983`, 2009-11-06) is an import, or reading the specification as requiring a check of every read. Evidence: read, in the `pdftotext -layout` text of `Specification-history/fortress.1.0alpha.pdf` (lines 7017-7019), `fortress.1.0beta.pdf` (7462-7464) and `Specification-1.0-frozen/fortress.1.0.pdf` (4685-4687; the arrays texts at 5337-5344 and 6324-6326), and in `Specification-1.0-frozen/basic/memory-model.tex:42`; the authors of the chapters are not recorded. Detail: `reviews/uninit-read-peers-2026-12-14.md`, sections 3 and 7.

Now:

- F-523 **The specification's "a program must not read values that were never written" has stood unchanged from the 1.0 alpha of 2006-09-19 through the Working Draft of 2011, while its arrays chapter makes the initialisation of an element before its first read the programmer's duty.** The sentence is in the memory model's principles, whose subject is a program that breaks the memory model, and goes on "When a program fails, it must fail gracefully by throwing an exception" (`Specification/basic/memory-model.tex:41-43`). The arrays chapter says "The programmer must also assure that an element is initialized before it is first read", with the footnote "The present implementation signals a fatal error in case of duplicate initialization, or if an uninitialized element is read" (`advanced/parallelism-locality/arrays-distributed.tex:71`): it calls the raise the implementation of its day and requires no check; `init`'s comment in `Library/FortressLibrary.fsi:1573-1577` repeats it. These arrays texts first appear in 1.0 of 2008-03-31. The specification gives no type a default or zero value. Today's raise on both paths is an error that no `catch` takes; whether such a read raises at all is the curator's to decide (R-1478). The choice a later worker would get wrong: dating the sentence by the repository's LaTeX, whose first commit (`0f49d86983`, 2009-11-06) is an import, or reading the specification as requiring a check of every read. Evidence: read, in the `pdftotext -layout` text of `Specification-history/fortress.1.0alpha.pdf` (lines 7017-7019), `fortress.1.0beta.pdf` (7462-7464) and `Specification-1.0-frozen/fortress.1.0.pdf` (4685-4687; the arrays texts at 5337-5344 and 6324-6326), and in `Specification-1.0-frozen/basic/memory-model.tex:42`; the authors of the chapters are not recorded. Detail: `reviews/uninit-read-peers-2026-12-14.md`, sections 3 and 7.

History blocks of the range:

- Written by the gather: 2026-12-18 21:53Z · rewritten · by climb batch 42 gather: citations re-mapped through git diff -U0 cc98657cc4 HEAD -- Library/FortressLibrary.fsi, by rungs A's and C's hunks above

## F-525, changed

- Size: at the base 1456 characters; at the landing 1281 characters; now 1281 characters, over 600.
- Section now: "Execution model".

At the base:

- F-525 **The native wrappers are written at class-file version 69, not 50: `FortressMethodAdapter.visit` passes the helper class's own version through.** `FortressMethodAdapter.visit` (`compiler/nativeInterface/FortressMethodAdapter.java:234-239`) hands the input's `version` to the writer, so a wrapper in `nativewrapper_cache/` takes the version of the JDK that compiled its helper class, not `JVM_BYTECODE_VERSION`, the version 50 of the code generator and the class loader (F-521). So the compiled system already runs mixed class-file versions: version 50 is not a uniform property of the compiled output, and R-1477's fix cannot take one version for every class file: the wrappers already load under the type-checking verifier that version 50 lets the other classes escape. Limits: the wrappers' frames are the ones that ASM computes for them; of the one library's 17 wrappers in one stored run, 9 were verified by the type-checking verifier and none fell back; the others were not logged as loaded. Evidence: measured in one trial at `6c7b36080f` on the base build `b8fccfd90d` on JDK 25: the 16 wrappers of a cold prelude folder, the 17 of the one library's folder and the 19 of the base build's `nativewrapper_cache` are all version 69, and the JVM's verification log of `CC64MandelbrotStored` read; the pass-through read in the code. Detail: `reviews/compiler-architecture-review-2026-12-14.md`, "1.6 How a native binding becomes code: 5 places".

Now:

- F-525 **The native wrappers are written at class-file version 69, not 50: `FortressMethodAdapter.visit` passes the helper class's own version through.** `FortressMethodAdapter.visit` (`compiler/nativeInterface/FortressMethodAdapter.java:234-239`) hands the input's `version` to the writer, so a wrapper in `nativewrapper_cache/` takes the version of the JDK that compiled its helper class, not `JVM_BYTECODE_VERSION`, now 69, the version of the code generator and the class loader (F-521); on JDK 25 the wrappers are at 69 too, and a helper compiled by another JDK gives its wrapper that JDK's version. Limits: the wrappers' frames are the ones that ASM computes for them; of the one library's 17 wrappers in one stored run, 9 were verified by the type-checking verifier and none fell back; the others were not logged as loaded. Evidence: measured in one trial at `6c7b36080f` on the base build `b8fccfd90d` on JDK 25: the 16 wrappers of a cold prelude folder, the 17 of the one library's folder and the 19 of the base build's `nativewrapper_cache` are all version 69, and the JVM's verification log of `CC64MandelbrotStored` read; the pass-through read in the code. Detail: `reviews/compiler-architecture-review-2026-12-14.md`, "1.6 How a native binding becomes code: 5 places".

History blocks of the range:

- Written by the gather: 2026-12-18 21:37Z · rewritten · from `explorations/compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why" · by climb batch 42 gather: rung F record.md, Sentences that the change makes false: F-525 (cites [S11])

Report sections that the entry cites: [S65] `reviews/compiler-architecture-review-2026-12-14.md`, "1.6 How a native binding becomes code: 5 places".

## F-532, changed

- Size: at the base 2011 characters; at the landing 2201 characters; now 2201 characters, over 600.
- Section now: "Execution model".

At the base:

- F-532 **A program's own value object's compiled class becomes a JDK 28 preview value class by four changes, with its three superclasses made abstract value classes: so converted, `CC64MandelbrotStored`'s `CC64` runs the program to `PASS` on JDK 28 EA.** The four: version 72.65535, pinned to JDK 28; `ACC_SUPER` cleared, a bit that version reads as `ACC_IDENTITY`; `ACC_STRICT_INIT` (0x0800) on each instance field; and the field writes moved before the `super()` call, where the code generator writes them after. The superclasses `FortressBuiltin$Object$DefaultTraitMethods` (generated, version 50), `AnyType$Any$DefaultTraitMethods` and `FValue` (javac, version 69) take version 72.65535 with `ACC_SUPER` cleared; identity subclasses of them stay legal, and the three alone under the program's unconverted classes run it to `PASS`. Left out one at a time: the strict flag gives `ClassFormatError: Illegal field modifiers`, the write order `VerifyError: All strict fields must be initialized before super()`, an identity superclass `IncompatibleClassChangeError: ... has an identity type as supertype`; the version and the flag are what make the class a value class, and were not left out alone. The class-file API recomputed every frame; the converted classes passed the type checker at 72.65535, where no fallback exists. So rung C6 (`representation-design/00-rungs.md`) that writes a value object's fields before `super()` leaves a later conversion to flags and version (legal at version 50: inferred, no run). Limits: one class, by a scratch rewrite (`perf-probes/valhalla-ea/e2/ToValue.java`), not by the code generator; the stamped classes left at 50; put first on the class path, since in a component jar the loader refuses it (R-1483); `FORTRESS_THREADS=1`. Evidence: observed at `2114edecbe` on JDK 28 EA `28-ea+28-2339` with `--enable-preview`: the run's `PASS`, the three errors, the verification log. Detail: `perf-probes/valhalla-ea/REPORT.md`, "4.2 The conversion, and what each change is for".

Now:

- F-532 **A program's own value object's compiled class becomes a JDK 28 preview value class by four changes, with its three superclasses made abstract value classes: so converted, `CC64MandelbrotStored`'s `CC64` runs the program to `PASS` on JDK 28 EA.** The four: version 72.65535, pinned to JDK 28; `ACC_SUPER` cleared, a bit that version reads as `ACC_IDENTITY`; `ACC_STRICT_INIT` (0x0800) on each instance field; and the field writes moved before the `super()` call, where the code generator writes them after. The superclasses `FortressBuiltin$Object$DefaultTraitMethods` (generated, version 50 then, 69 since climb batch 42's rung F), `AnyType$Any$DefaultTraitMethods` and `FValue` (javac, version 69) take version 72.65535 with `ACC_SUPER` cleared; identity subclasses of them stay legal, and the three alone under the program's unconverted classes run it to `PASS`. Left out one at a time: the strict flag gives `ClassFormatError: Illegal field modifiers`, the write order `VerifyError: All strict fields must be initialized before super()`, an identity superclass `IncompatibleClassChangeError: ... has an identity type as supertype`; the version and the flag are what make the class a value class, and were not left out alone. The class-file API recomputed every frame; the converted classes passed the type checker at 72.65535, where no fallback exists. So rung C6 (`representation-design/00-rungs.md`) that writes a value object's fields before `super()` leaves a later conversion to flags and version (legal at the version written: inferred, no run). Limits: one class, by a scratch rewrite (`perf-probes/valhalla-ea/e2/ToValue.java`), not by the code generator; the stamped classes left at 50, the version of the measurement; the generated and stamped classes are now written at 69, so a conversion changes the version from 69 (F-521); put first on the class path, since in a component jar the loader refuses it (R-1483); `FORTRESS_THREADS=1`. Evidence: observed at `2114edecbe` on JDK 28 EA `28-ea+28-2339` with `--enable-preview`: the run's `PASS`, the three errors, the verification log. Detail: `perf-probes/valhalla-ea/REPORT.md`, "4.2 The conversion, and what each change is for".

History blocks of the range:

- Written by the gather: 2026-12-18 21:37Z · rewritten · from `explorations/compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why" · by climb batch 42 gather: rung F record.md, Sentences that the change makes false: F-532 (cites [S11])

Report sections that the entry cites: [S66] `perf-probes/valhalla-ea/REPORT.md`, "4.2 The conversion, and what each change is for".

## F-536, changed

- Size: at the base 2018 characters; at the landing 2127 characters; now 2127 characters, over 600.
- Section now: "Execution model".

At the base:

- F-536 **Recording the class under construction in `ManglingClassWriter.getCommonSuperClass` removes the seven verifier fall-backs, and the one library's classes then load at class-file version 51.** A 78-line scratch patch records the class under construction at `visit` (name, access, superclass, interfaces) and applies ASM's join rule by name where that class is one side of a join; every other class is still loaded, as ASM does. With it and the version constant `V1_6` raised to `V1_7`, `testOneLibrary` passes 243 of 243, where at 51 without it 83 fail with `VerifyError: Bad return type` in `FortressLibrary$ZZ`, and `testQuick`'s three tracks pass, so the compiler's prelude loads at 51 too; the fall-backs go from 7 in `CC64MandelbrotStored` and 4 in `CC64Mandelbrot` to 0. Exactly 8 compiled classes change: the seven number classes of F-521 and `FlatString$FlatString`. With the fix `CC64MandelbrotStored` stamps 887 classes, not F-354's 894, and the 887 are byte-identical to the unpatched run's: the old verifier loaded the other seven as it merged types (inferred from their names, not traced), so a byte oracle after the fix counts 887. Limits: today's resolver answers a join by loading and falls back to `Object` for 455 of 510 compile queries and 1,360 of 3,973 run queries of the one-library suite (no component jar on the compile's class path, stamped names, and at run a second copy of each library class in the system loader); the patch keeps all of that, and the suite still passes at 51. It is R-1477's repair, measured and not landed. Not run at 51: `testSystem`, the misc track, `testSpecData`, the gate's atomic runs and microGPT; no run above 51. Evidence: observed in the probe's runs at `7462ce4ef5`, whose implementation is `b8fccfd90d`'s, on JDK 25.0.5.1, with the scratch patches `perf-probes/frames-probe/a-current-class.patch` and `a-raise-51.patch`; the change names no library code and gives every program the same effect. Detail: `perf-probes/frames-probe/REPORT.md`, section 3.

Now:

- F-536 **Recording the class under construction in `ManglingClassWriter.getCommonSuperClass` removes the seven verifier fall-backs, and the one library's classes then load at class-file version 51.** A 78-line scratch patch records the class under construction at `visit` (name, access, superclass, interfaces) and applies ASM's join rule by name where that class is one side of a join; every other class is still loaded, as ASM does. With it and the version constant `V1_6` raised to `V1_7`, `testOneLibrary` passes 243 of 243, where at 51 without it 83 fail with `VerifyError: Bad return type` in `FortressLibrary$ZZ`, and `testQuick`'s three tracks pass, so the compiler's prelude loads at 51 too; the fall-backs go from 7 in `CC64MandelbrotStored` and 4 in `CC64Mandelbrot` to 0. Exactly 8 compiled classes change: the seven number classes of F-521 and `FlatString$FlatString`. With the fix `CC64MandelbrotStored` stamps 887 classes, not F-354's 894, and the 887 are byte-identical to the unpatched run's: the old verifier loaded the other seven as it merged types (inferred from their names, not traced), so a byte oracle after the fix counts 887. Limits: today's resolver answers a join by loading and falls back to `Object` for 455 of 510 compile queries and 1,360 of 3,973 run queries of the one-library suite (no component jar on the compile's class path, stamped names, and at run a second copy of each library class in the system loader); the scratch patch kept all of that, and the suite still passed at 51. Its repair landed inside the registry of P-200, which loads nothing (F-554); the 455 of 510 and 1,360 of 3,973 fall-backs to `Object` are the base's. Not run at 51: `testSystem`, the misc track, `testSpecData`, the gate's atomic runs and microGPT; no run above 51. Evidence: observed in the probe's runs at `7462ce4ef5`, whose implementation is `b8fccfd90d`'s, on JDK 25.0.5.1, with the scratch patches `perf-probes/frames-probe/a-current-class.patch` and `a-raise-51.patch`; the change names no library code and gives every program the same effect. Detail: `perf-probes/frames-probe/REPORT.md`, section 3.

History blocks of the range:

- Written by the gather: 2026-12-18 21:37Z · rewritten · from `explorations/compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why" · by climb batch 42 gather: rung F record.md, Sentences that the change makes false: F-536 (cites [S11])

## F-537, changed

- Size: at the base 1666 characters; at the landing 1628 characters; now 1628 characters, over 600.
- Section now: "Execution model".

At the base:

- F-537 **A frames registry that loads nothing answers every run query of the one-library suite, and at compile all but 27 of 474 once each jar's frames are computed again as it closes.** The prototype reads, in order: the class under construction; every class that a writer in the JVM has begun; class headers from the bytecode-cache jars and the class path; and the loader's stamped names, worked out from their templates through `Instantiater`'s header alone, with fixed rules for tuples, arrows and unions. The 27 left: 15 forward references to components compiled later in a cold build order, 6 inside templates, whose frames the loader recomputes as it stamps them, and 6 tuple RTTI names that one more fixed rule would answer. Where an interface's supertypes cannot all be read it answers `Object`, which the verifier accepts wherever an interface is wanted. The one-library suite passes 243 of 243 at class-file version 51 in this mode. Costs: a second pass over every class of each jar; a registry that lives for the whole JVM and can go stale in a long-running one; the cold-order cycles; and more classes stamped at verification, 918 against 887 for `CC64MandelbrotStored`, since precise frames make the verifier load them. A scratch prototype, not landed; it is needed only by a writer that must load nothing, such as the loader pass if that pass ever computes frames, and whether the frames model may load classes is the curator's to decide (`perf-probes/frames-probe/REPORT.md`, "Questions for the curator"). Evidence: observed in the probe's runs at `7462ce4ef5`, whose implementation is `b8fccfd90d`'s, on JDK 25.0.5.1. Detail: the report, section 4.

Now:

- F-537 **A frames registry that loads nothing answers every run query of the one-library suite, and at compile all but 27 of 474 once each jar's frames are computed again as it closes.** The prototype reads, in order: the class under construction; every class that a writer in the JVM has begun; class headers from the bytecode-cache jars and the class path; and the loader's stamped names, worked out from their templates through `Instantiater`'s header alone, with fixed rules for tuples, arrows and unions. The 27 left: 15 forward references to components compiled later in a cold build order, 6 inside templates, whose frames the loader recomputes as it stamps them, and 6 tuple RTTI names that one more fixed rule would answer. Where an interface's supertypes cannot all be read it answers `Object`, which the verifier accepts wherever an interface is wanted. The one-library suite passed 243 of 243 at class-file version 51 in this mode, and the landed registry passes it at 69. Costs: a second pass over every class of each jar; a registry that lives for the whole JVM and can go stale in a long-running one; the cold-order cycles; and more classes stamped at verification, 918 against 887 for `CC64MandelbrotStored`, since precise frames make the verifier load them. Landed as the compiled path's only answer to a join (P-200; F-554), without the prototype's fixed rules for tuples, arrows and unions, so a join with such a loader-made class not yet written answers `Object`. Evidence: observed in the probe's runs at `7462ce4ef5`, whose implementation is `b8fccfd90d`'s, on JDK 25.0.5.1. Detail: the report, section 4.

History blocks of the range:

- Written by the gather: 2026-12-18 21:37Z · rewritten · from `explorations/compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why" · by climb batch 42 gather: rung F record.md, Sentences that the change makes false: F-537 (cites [S11])

## F-539, changed

- Size: at the base 1291 characters; at the landing 1325 characters; now 1325 characters, over 600.
- Section now: "Execution model".

At the base:

- F-539 **With the frames fix of F-536, every class that the compiled path writes loads and runs at class-file version 69 once the numeral places' fields are not `final`.** At 69 with the fields `final`, the compiler, othercompiler, library and onelibrary tracks fail 539, 111, 35 and 83 tests, 0 of the gate's 72 atomic runs pass and 0 of microGPT's 3 quick checks; with them not `final`, no test fails, 72 of 72 and 3 of 3 pass, and no "Fail over" line is in 938 JVMs' verification logs. So a failure of a raise above 52 is the numeral places' `IllegalAccessError` (R-1531), not a frame failure (R-1477, whose repair is F-536's patch, not landed). Limits: `testFast`'s five tracks (2,119, 263, 86, 243 and 512 tests), the atomic runs and the quick checks on the one library, at `059a990bb5` on JDK 25.0.5.1; `testSystem` and `testSpecData` (walk) ran at 69 before the numeral change only; the gate's step 7, the interpreter's suite on the compiled path, not run. The change names no library code and gives every program the same effect. Evidence: observed in the probe's runs with the scratch patch `perf-probes/frames-probe/raise-69/raise-69.patch`. Detail: `perf-probes/frames-probe/raise-69/REPORT.md`, "3. Round 1: the frames fix and 69" and "5. Round 2: the numeral places not final".

Now:

- F-539 **With the frames fix of F-536, every class that the compiled path writes loads and runs at class-file version 69 with the numeral places' `final` fields written in `<clinit>` alone (way (ii)).** At 69 with the fields `final`, the compiler, othercompiler, library and onelibrary tracks fail 539, 111, 35 and 83 tests, 0 of the gate's 72 atomic runs pass and 0 of microGPT's 3 quick checks; with them not `final`, no test fails, 72 of 72 and 3 of 3 pass, and no "Fail over" line is in 938 JVMs' verification logs. So a failure of a raise above 52 is the numeral places' `IllegalAccessError` (R-1531), not a frame failure (R-1477, whose repair landed with the registry, F-554). Limits: `testFast`'s five tracks (2,119, 263, 86, 243 and 512 tests), the atomic runs and the quick checks on the one library, at `059a990bb5` on JDK 25.0.5.1; `testSystem` and `testSpecData` (walk) ran at 69 before the numeral change only; the gate's step 7, the interpreter's suite on the compiled path, not run. The change names no library code and gives every program the same effect. Evidence: observed in the probe's runs with the scratch patch `perf-probes/frames-probe/raise-69/raise-69.patch`. Detail: `perf-probes/frames-probe/raise-69/REPORT.md`, "3. Round 1: the frames fix and 69" and "5. Round 2: the numeral places not final".

History blocks of the range:

- Written by the gather: 2026-12-18 21:37Z · rewritten · from `explorations/compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why" · by climb batch 42 gather: rung F record.md, Sentences that the change makes false: F-539 (cites [S11])

Report sections that the entry cites: [S67] `perf-probes/frames-probe/raise-69/REPORT.md`, "3. Round 1: the frames fix and 69".

## F-540, changed

- Size: at the base 603 characters; at the landing 651 characters; now 651 characters, over 600.
- Section now: "Execution model".

At the base:

- F-540 **From class-file version 53 the JVM refuses a write of a `static final` field outside `<clinit>`, which the code generator's numeral places make, and at 51 and 52 the same classes load.** So a raise to 53 or above takes `ACC_FINAL` off each field that a method other than `<clinit>` fills (R-1531). Limits: measured on two compiled tests at 51, 52 and 53 and two library tests at 53, and on the whole suites at 69. Evidence: observed in the probe's runs at `059a990bb5` on JDK 25.0.5.1. Detail: `perf-probes/frames-probe/raise-69/REPORT.md`, "4. The version boundary: 51 and 52 pass, 53 fails".

Now:

- F-540 **From class-file version 53 the JVM refuses a write of a `static final` field outside `<clinit>`, which the code generator's numeral places make, and at 51 and 52 the same classes load.** So at 69 each numeral place's `final` field is written in `<clinit>` alone, its value made into a private field by the place's method (R-1531, closed; F-554). Limits: measured on two compiled tests at 51, 52 and 53 and two library tests at 53, and on the whole suites at 69. Evidence: observed in the probe's runs at `059a990bb5` on JDK 25.0.5.1. Detail: `perf-probes/frames-probe/raise-69/REPORT.md`, "4. The version boundary: 51 and 52 pass, 53 fails".

History blocks of the range:

- Written by the gather: 2026-12-18 21:37Z · rewritten · from `explorations/compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why" · by climb batch 42 gather: rung F record.md, Sentences that the change makes false: F-540 (cites [S11])

Report sections that the entry cites: [S68] `perf-probes/frames-probe/raise-69/REPORT.md`, "4. The version boundary: 51 and 52 pass, 53 fails".

## F-547, changed

- Size: at the base 1226 characters; at the landing 2149 characters; now 2149 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-547 **Of a `where` clause's size and boolean constraints, both paths check only a numeral coercion's comparisons over its own four numbers.** The compiled path reads no other: `object W[\nat b\](x: ZZ32) where { b < 5 }` compiles and runs, and the size-conditions probe's `Word[\9\]` under such a bound compiles and runs too. Walk stops at load on a size condition in a trait's or object's header (R-1522), and the ASCII `<=` and `>=` do not parse there on either path (R-1521). So a size condition written in the library today documents and checks nothing. Limits: that neither path reads a function's or a method's own size condition is read in the code (`KindEnv.scala:149-163`, `TypeWellFormedChecker.scala:377-396` and `Functionals.scala:2005-2060` read `WhereExtends` only; `FGenericFunction.java:137`), and no run shows it. Evidence: runs of `explorations/coordinator/process-engineering/week-review-2026-12-18/probes/SizeCondTypeWalk.fss` at `059a990bb5` on both paths, and the size-conditions probe's runs of its base programs; the rest read in the code. Detail: `reviews/size-conditions-design-2026-12-18.md`, "2. What the tree checks today"; `compile-ladder/plan-43/probes/size-conditions/REPORT.md`, "Results".

Now:

- F-547 **Each size condition and equation of a `where` clause is computed exactly wherever its sizes are numerals, by one evaluator that the compiled checker and walk share (`nodes_util/SizeConditions.java`), and the class loader refuses an instance whose size is outside its kind or whose type's condition fails.** The checker decides at a call whose static arguments it infers, at a type's use and at every coercion; a condition open at a call or a coercion is met only where a clause around it states it alike, and at a type's use it is left to the instance. Walk decides at each instance and forms no member whose condition fails there, nor counts it among its name's overloads. The class loader reads a type's conditions from their postfix spelling in the template's translation data and decides each through the functions that the shared evaluator calls, `Naming.sizeOp` and `Naming.sizeCompare`; its refusal is a `java.lang.Error`. The ASCII `<=` and `>=` parse in a `where` clause, and a size's exponent may be any bracketed size. Limits: a call whose static arguments are written is not decided by the checker (R-1539); a constraint on a `bool` parameter is decided by neither path (R-1538); the overloading check reads no condition (the design's Step 4); under walk a call of an inherited functional method that is unformed at its instance fails as no overload matching. Tests: `tests/SizeConditionsWalk`, `SizeConditionComparisonsWalk`, `SizeConditionTypeLoadsWalk`, `SizeConditionMemberUnformedWalk`, `SizeConditionFunctionalMethodUnformedWalk` and the walk refusals beside them; `compiler_tests/SizeConditionsCompiled`, `SizeLoaderConditionCompiled`, `NatArithBeyondRun`, the `XXXSizeCondition*RefusedCompiled` files. Detail: `compile-ladder/rung-size-conditions-step-one/REPORT.md`, "1. What changed and why", "9. Programs run, old code against new" and "14. The drift check's places"; `compile-ladder/plan-43/probes/size-conditions/REPORT.md`, "What was built"; the member left out of its overload set and the one comparison function, `compile-ladder/rung-size-conditions-step-one/SKEPTIC.md`, "5. Findings and what the skeptic did".

History blocks of the range:

- Written by the gather: 2026-12-18 21:35Z · rewritten · from `explorations/compile-ladder/rung-size-conditions-step-one/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-size-conditions-step-one/SKEPTIC.md`, "5. Findings and what the skeptic did" · by climb batch 42 gather: rung Z record.md, The FACTS entry (replaces F-547) (cites [S4], [S69])

Report sections that the entry cites: [S4] `compile-ladder/rung-size-conditions-step-one/REPORT.md`, "1. What changed and why"; [S70] `compile-ladder/plan-43/probes/size-conditions/REPORT.md`, "What was built"; [S69] `compile-ladder/rung-size-conditions-step-one/SKEPTIC.md`, "5. Findings and what the skeptic did".

## F-548, added

- Size: at the base none; at the landing 1188 characters; now 1188 characters, over 600.
- Section now: "Execution model".

Now:

- F-548 **The compiled run time's caches of generic instances check each hit against the static arguments that its instance was made for.** On the compiled path, both libraries: a generic method's finder reads its table by a 64-bit hash of the static arguments' text, and a dispatch method's generic arm and an opened-size call read theirs by a sum of serial numbers; a generic dotted method's finder and its dispatch method's generic arm read one table, so a key's chain can hold both kinds. Under each key a table keeps a chain of `BAlongTree.Instance`, each with the text or the serial numbers that it was made for, and a hit compares them, passing over the other kind (`RTHelpers.cachedGenericMethodClosure`, `sameSerialNumbers`). Code that writes or reads such a table keeps `Instance` entries, or the cast at the hit fails. Tests: `ProjectFortress/one_library_tests/GenericInstanceCacheCollisions`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/GenericInstanceTableJUTest.java`. Detail: `compile-ladder/rung-runtime-instance-caches-checked/REPORT.md`, "What changed and why"; the shared table's hit, `compile-ladder/rung-runtime-instance-caches-checked/SKEPTIC.md`, "The fix".

History blocks of the range:

- Written by the gather: 2026-12-18 21:29Z · added · from `explorations/compile-ladder/rung-runtime-instance-caches-checked/REPORT.md`, "What changed and why" · from `explorations/compile-ladder/rung-runtime-instance-caches-checked/SKEPTIC.md`, "The fix" · by climb batch 42 gather: rung H record.md, The FACTS entry, folded (cites [S71], [S72])

Report sections that the entry cites: [S71] `compile-ladder/rung-runtime-instance-caches-checked/REPORT.md`, "What changed and why"; [S72] `compile-ladder/rung-runtime-instance-caches-checked/SKEPTIC.md`, "The fix".

## F-549, added

- Size: at the base none; at the landing 2159 characters; now 2159 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-549 **Type aliases expand once, in the pre-type-checking desugaring that both paths run, so no later phase meets an alias in a component.** `compiler/TypeAliasExpander.java`, run from `PreTypeCheckDesugarer` for an api and for a component, expands each top-level alias, with or without static parameters (type, `nat`, `int`, `opr`), at every use; a component's alias declarations are dropped there and an api's kept, expanded, which its importers bind and expand. It refuses a recursive alias, 'Recursive type alias: R', two overloads that differ only by an alias as one declaration twice, an alias that stands for no trait type where only a trait type may stand (an extends, excludes or comprises clause, a bound, a catch clause), 'Type alias InExtends stands for (ZZ32, ZZ32), which is not a trait type.', and an alias that shares its name with another type declaration of its component or api, 'Type Twice is already declared.'. The disambiguator, which runs before the expansion, reads an alias in an extends clause through the expander's one instantiation, `TypeAliasExpander.instance`, to gather inherited methods (`STypesUtil.uberInheritedMethods`). Limits: an alias in a `where` clause is undefined, 'U is undefined.' (R-1537); an alias with a `bool` parameter expands, and the compiled path then stops where it stops without it (R-763, R-764). The choice a later worker would get wrong: looking for alias handling in the checker or the code generator, where none is reached: the checker's normalisation keeps one arm for an alias, `walkTraitTypeInner`'s (`scala_src/types/TypeAnalyzer.scala:714-719`), which no run shows reached. Tests: `tests/TypeAliasExpansion`, `TypeAliasImported`, `TypeAliasRecursiveRefused`, `TypeAliasOverloadRefused`, `TypeAliasNotTraitRefused`, `TypeAliasDeclaredTwiceRefused`, `TypeAliasApiDeclaredTwiceRefused`. Detail: `compile-ladder/plan-42/probes/type-aliases/REPORT.md`, "The patch, finished"; `compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why"; the extends clause, the non-trait alias and the name declared twice, `compile-ladder/rung-front-type-aliases/SKEPTIC.md`, "Findings and fixes".

History blocks of the range:

- Written by the gather: 2026-12-18 21:31Z · added · from `explorations/compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why" · from `explorations/compile-ladder/rung-front-type-aliases/SKEPTIC.md`, "Findings and fixes" · by climb batch 42 gather: rung A record.md, FACTS, first entry, with the skeptic fixes (cites [S6], [S73])
- Written by the merged-diff review: 2026-12-18 22:44Z · rewritten · from `explorations/compile-ladder/rung-front-type-aliases/REPORT.md`, "Defects" · by climb batch 42 merged-diff review: the checker keeps one unreached alias arm, TypeAnalyzer.walkTraitTypeInner's, so 'none to change' was false (cites [S74])

Report sections that the entry cites: [S75] `compile-ladder/plan-42/probes/type-aliases/REPORT.md`, "The patch, finished"; [S6] `compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why"; [S73] `compile-ladder/rung-front-type-aliases/SKEPTIC.md`, "Findings and fixes".

## F-550, added

- Size: at the base none; at the landing 1168 characters; now 1168 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-550 **A component that exports an api declares each of the api's type aliases again, the same, or both paths refuse it, in the desugaring before the checker.** The messages are the export check's: 'does not define all declarations ... Missing declarations: {type Count = ZZ64 at ...}' and 'are not matched ... Unmatched declarations: {(type Idx = ZZ32 at ..., due to a different declaration of the type alias)}' (`ExportChecker.checkTypeAliases`, called from `TypeAliasExpander`). Limits: the two declarations are compared with their aliases expanded, where the specification compares their text, so a component's `type A = B` with `type B = ZZ32` satisfies an api's `type A = ZZ32` (R-1536); walk checks nothing else of an api (R-841). The choice a later worker would get wrong: the refusal is an error before the checker, so it is in neither the checker's export stage nor the count stage's export column, where a library alias that differs would show as `#stopped`. Tests: `tests/ExportTypeAliasMissing`, `tests/ExportTypeAliasDiffers`, `one_library_tests/ExportTypeAliasSame`. Detail: `compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-18 21:31Z · added · from `explorations/compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why" · by climb batch 42 gather: rung A record.md, FACTS, second entry (cites [S6])

Report sections that the entry cites: [S6] `compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why".

## F-551, added

- Size: at the base none; at the landing 456 characters; now 456 characters.
- Section now: "Landed semantics".

Now:

- F-551 **The one library spells each number type also as a double-struck alias, `ℤ32`, `ℤ64`, `ℤ`, `ℕ32`, `ℕ64`, `ℚ`, `ℝ32` and `ℝ64`, in `FortressLibrary`'s api and component.** The compiler's prelude declares none, so a compiled program that writes one needs `FORTRESS_LIBRARY=one`. It builds P-197, the double-struck spellings. Test: `tests/DoubleStruckNumberAliases`. Detail: `compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-18 21:31Z · added · from `explorations/compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why" · by climb batch 42 gather: rung A record.md, FACTS, third entry (cites [S6])

Report sections that the entry cites: [S6] `compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why".

## F-552, added

- Size: at the base none; at the landing 592 characters; now 592 characters.
- Section now: "The checker and the one library".

Now:

- F-552 **The checker's trait table looks a trait up by name across every type constructor of the unit and of every api, and skips one that is no trait or object, an api's type alias among them.** `TraitTable.findDeclared` (`scala_src/typechecker/TraitTable.scala`); without the skip an api that keeps an alias stops the checker with 'ClassCastException: class com.sun.fortress.nodes.TypeAlias cannot be cast to class com.sun.fortress.nodes.TraitObjectDecl'. Test: `one_library_tests/ExportTypeAliasSame`. Detail: `compile-ladder/plan-42/probes/type-aliases/REPORT.md`, "The patch, finished".

History blocks of the range:

- Written by the gather: 2026-12-18 21:31Z · added · from `explorations/compile-ladder/plan-42/probes/type-aliases/REPORT.md`, "The patch, finished" · by climb batch 42 gather: rung A record.md, FACTS, fourth entry (cites [S75])

Report sections that the entry cites: [S75] `compile-ladder/plan-42/probes/type-aliases/REPORT.md`, "The patch, finished".

## F-553, added

- Size: at the base none; at the landing 3241 characters; now 3241 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-553 **The compiled checker judges a getter read and a setter assignment as the dotted calls that they are, by the one entry that judges every dotted call, and the code generator calls the declaration that it chose.** A field read `x.v` is a call of the receiver's getters `v` with the argument `()`, and an assignment `x.v := e` a call of its setters with `e` (`scala_src/typechecker/impls/Functionals.scala`, `checkDottedCall`, called from `Misc.scala`'s field read, `Operators.scala`'s assignment and `checkMethodInvocation`): the candidates that apply are compared as at every dotted call, a tie is refused ('Ambiguous getter read T.v', 'setter assignment T.v'), a receiver's type assumption that selects an abstract declaration is refused, a setter's among them, where the base's checker accepted the setter's and its code generator stopped, and the chosen arrow is recorded on the field access (`FieldRef`'s `overloadingType`, `astgen/Fortress.ast`), which `DesugaringVisitor` copies into the method call that it makes and the code generator reads, also for the owner among an intersection's conjuncts. The overloading check reads getters and setters as dotted methods, each kind a set of its own, so the Meet Rule refuses two getters or two setters of one name that a type inherits from sibling traits with none at their meet ('Invalid overloading of side in object BothShape'); the one library declares `holds` at `Maybe` and `UniqueItem` and `isEmpty` at `FullRange`, `FullRange2D`, `FullRange3D` and the eight 2D and 3D open, extent, left and right range objects for it, each with the body that walk runs. Limits: R-1071 (a getter or a method of the listed type on `self` in a trait with a `comprises` clause, refused); R-1535 (a dotted call or a setter assignment through two bounds whose declarations differ in parameter type at unrelated receivers, accepted); walk loads two inherited getters with no meet and runs the first of the extends clause (R-735). A call that carries no arrow is typed by its argument's static type (`CodeGen.forMethodInvocation`); by reading, no getter's or setter's call reaches that branch, since compound assignments are rewritten before the checker (`compiler/PreTypeCheckDesugarer.java`), and no run shows another call that does. What a later worker would get wrong without it: a getter's or setter's defect is fixed in the dotted call's machinery, which holds every rule; no getter picker and no second owner pick in the code generator remain. Tests: `compiler_tests/XXXTwoBoundsMemberAmbiguousChecker`, `SetterTwoBoundsOneApplies`, `XXXGetterSetterMeetRuleInherited`, `GetterReadMostSpecific`, `CompoundAssignFieldIntersection`, `XXXAsIfAbstractDeclarationRefused` (its setter case); `tests/SetterTwoBoundsOneAppliesWalk`, `GetterReadMostSpecificWalk`, `CompoundAssignFieldIntersectionWalk`. Evidence: the probe's runs on this code state, `compile-ladder/plan-42/probes/getter-method-checking/PROTOTYPE.md`, "The finish". Detail: `compile-ladder/rung-checker-dotted-member-path/REPORT.md`, "1. What changed and why"; the setter's abstract assumption, `compile-ladder/rung-checker-dotted-member-path/SKEPTIC.md`, "8. The ledger, the sibling sites, the fix and the correction (checks 8 and 9)".

History blocks of the range:

- Written by the gather: 2026-12-18 21:33Z · added · from `explorations/compile-ladder/rung-checker-dotted-member-path/REPORT.md`, "1. What changed and why" · by climb batch 42 gather: rung C record.md, FACTS.md, the new entry (cites [S32])

Report sections that the entry cites: [S76] `compile-ladder/plan-42/probes/getter-method-checking/PROTOTYPE.md`, "The finish"; [S32] `compile-ladder/rung-checker-dotted-member-path/REPORT.md`, "1. What changed and why"; [S77] `compile-ladder/rung-checker-dotted-member-path/SKEPTIC.md`, "8. The ledger, the sibling sites, the fix and the correction (checks 8 and 9)".

## F-554, added

- Size: at the base none; at the landing 2658 characters; now 2658 characters, over 600.
- Section now: "Execution model".

Now:

- F-554 **The compiled path writes every class at class-file version 69, and computes each stack-map frame from a registry of class headers that loads no class; no class falls back to the old verifier.** The version is the one constant `JVM_BYTECODE_VERSION = Opcodes.V25` (`runtimeSystem/InstantiatingClassloader.java:78`), which the code generator's and the loader's writers read; the one answer to a join is `FortressClassWriter.getCommonSuperClass` (`compiler/codegen/ManglingClassWriter.java:269-288`): ASM's rule over headers read from the class under construction, every class that a writer of the JVM has begun, the class's file (the jar being written, the bytecode cache's jar of its component, the class path), or, for a stamped name, its template's header put through the loader's `Instantiater`; a name that none holds answers `java/lang/Object`. At compile, each class of a jar is held until the jar closes and its frames computed again then. Each numeral place keeps its `static final` field, written in `<clinit>` alone; the place's method makes the value into a private field `numeral$early$k` (`compiler/codegen/CodeGen.java:9752-9793`, `emitNumeralCoercionSites`), so a place is one value, made once (P-176). Limits: a join with an arrow, tuple or union class that the loader makes and that no writer has begun answers `Object` (the probe's fixed rules for them are not in the code); `testSystem`, `testSpecData` and the CC64 stress programs were not run on it, so the stamped counts of F-354 and F-537 are not measured on this code; the native wrappers take the version of the class they wrap, 69 on JDK 25. The choice a later worker would get wrong: a new writer of the compiled path that computes frames must be a `ManglingClassWriter` or a `CodeGenClassWriter`, never a plain ASM `ClassWriter` with `COMPUTE_FRAMES`, whose answer loads both classes; a value that a method other than `<clinit>` fills cannot go in a `static final` field. Evidence: `StackMapJoinJUTest` (red on the base, green on the patch); on the patch's code, `testFast`'s five tracks with 0 failures, 72 of 72 atomic runs, step 7's 408 of 408, microGPT's 3 compiled quick checks, 0 "Fail over" lines in 1,787 JVMs' verifier logs, and two cold compiles of the one library's fourteen jars (3,321 entries) and of the prelude's five (583) equal; observed at `059a990bb5` plus the patch, whose implementation is `cc98657cc4`'s, on JDK 25.0.5.1. The change names no library code and gives every program the same effect. Detail: `perf-probes/frames-probe/REPORT.md`, "The patch, finished"; `compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-18 21:36Z · added · from `explorations/compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why" · from `explorations/perf-probes/frames-probe/REPORT.md`, "The patch, finished" · by climb batch 42 gather: rung F record.md, FACTS.md, the entry the rung earns; its numeral place cited at the merged tree (cites [S11], [S78])

Report sections that the entry cites: [S78] `perf-probes/frames-probe/REPORT.md`, "The patch, finished"; [S11] `compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why".

## F-555, added

- Size: at the base none; at the landing 1826 characters; now 1826 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-555 **The compiled overloading check reads a dotted method whose one parameter has a type variable's type, beside a dotted method of two or more parameters, with the other's parameters as one tuple.** `OverloadingChecker.atOneParameter` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:880`, called at `:741`) groups them for specificity, the Meet Rule, exclusion and coverage, since a dotted call's argument is one tuple (`Specification/basic/overloading.tex:137-138`) and a declaration with static parameters is read over every instance (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"). So `m(x: T)` in `object Q[\T\]` beside `m(a: ZZ32, b: ZZ32)` or `m(p: (ZZ32, ZZ32))` is refused, 'Invalid overloading of m in object Q', where `T`'s bound admits the pair, accepted where it excludes it, and a method's own type parameter there makes the other declaration the more specific. The Return Type Rule reads the pair as written (`:774-775`): read at the grouped pair it refuses the dotted form of R-1048's valid pair, so the refusal it owes a tuple instance waits (R-1544). Limits: varargs declarations are read at their expansions instead; a method of no parameters is not grouped (R-1439, R-1543); the Meet Rule's third declarations are read as written. A later worker would otherwise read the count of parameters as excluding a pair whose type parameter can hold the other's arguments. Test: `compiler_tests/XXXTypeParameterBesideTupleDomain.test`, with the guard `object Ident`. Detail: `compile-ladder/rung-checker-type-parameter-beside-tuple/REPORT.md`, "What changed and why"; the Return Type Rule read as written, the skeptic's fix, `compile-ladder/rung-checker-type-parameter-beside-tuple/SKEPTIC.md`, "The Return Type Rule at the grouped pair".

History blocks of the range:

- Written by the gather: 2026-12-18 21:39Z · added · from `explorations/compile-ladder/rung-checker-type-parameter-beside-tuple/REPORT.md`, "What changed and why" · from `explorations/compile-ladder/rung-checker-type-parameter-beside-tuple/SKEPTIC.md`, "The Return Type Rule at the grouped pair" · by climb batch 42 gather: rung D record.md, FACTS, the new entry, cited at the merged tree (cites [S48], [S79])

Report sections that the entry cites: [S45] `Specification/advanced/overloading.tex`, "Declarations with Static Parameters"; [S48] `compile-ladder/rung-checker-type-parameter-beside-tuple/REPORT.md`, "What changed and why"; [S79] `compile-ladder/rung-checker-type-parameter-beside-tuple/SKEPTIC.md`, "The Return Type Rule at the grouped pair".

## F-556, added

- Size: at the base none; at the landing 2820 characters; now 2820 characters, over 600.
- Section now: "Execution model".

Now:

- F-556 **A coercion that the desugarer lifts is a top-level function named `coerce✎T`, the word `coerce`, the desugarer's mark U+270E and its type's name, which no program can spell.** The prefix is `NamingCzar.LIFTED_COERCION_PREFIX`, `COERCION_NAME + Naming.GENERATED` (`compiler/NamingCzar.java:114`; the mark, `runtimeSystem/Naming.java:215`, which the desugarer's temporaries also carry, `nodes_util/DesugarerUtil.java:131-133`); `NodeUtil.isLiftedCoercion` takes a function for a lifted coercion by that prefix alone (`nodes_util/NodeUtil.java:1546-1550`), and the code generator (`compiler/codegen/CodeGen.java`, `numeralCoercionSiteDesc`, `isNumeralCoercionCall`, `numeralCoercionMethods`), the checker (`scala_src/typechecker/CoercionOracle.scala`, `numberUses`) and walk (`interpreter/evaluator/values/Coercions.java`) read the constant, and the compiled overloading check, which checks only the names that `IdentifierUtil.validId` admits, takes a name with the prefix as a checked name too (`scala_src/typechecker/OverloadingChecker.scala`, `isDeclaredName`), so a type's coercions are still checked as an overloading on both paths: `object K` with `coerce(s: S)` and `coerce(t: T)`, `S` and `T` unrelated, is refused, 'Invalid overloading of coerce✎K in component ...'. No identifier holds U+270E (`parser/Identifier.rats:42-44` over `parser/Unicode.rats`; `Specification/basic/lexical-structure.tex`, word characters), so a program's own function named `coerce_X` is a plain function on walk and on both compiled libraries, and converts nothing: before the change walk also took `coerce_Box(s: String): Box[\ZZ32\]`, whose return type is a generic instance, for a coercion into `Box` (`interpreter/evaluator/values/Coercions.java` finds coercions by the prefix in the environment's names) and bound `"hello"` at a `Box[\ZZ32\]` place, where the compiled checker refused it. The compiled method of a lifted coercion and the fold's method carry the mark too: `coerce✎ZZ(FZZ32)`, `coerce✎ZZ№natural(FZZ, FZZ, FZZ)` in the prelude's jar. A tree whose caches were filled before the change holds the old names until its build changes the stamp and empties them. Test: `tests/OwnFunctionNamedLikeCoercionWalk` (walk; compiled through the gate's step 7 once it joins), `tests/OwnFunctionNamedLikeCoercionIsNoCoercionWalk` (a refusal at load keyed on walk's words and the checker's; compiled through step 7 once it joins), `compiler/desugarer/NumeralCoercionFoldJUTest` (reads the constant), `compiler_tests/XXXCoercionTieUncovered` (the coercions' overloading refused on the compiled path). Detail: `compile-ladder/rung-lifted-coercion-name/REPORT.md`, "1. What changed and why"; the overloading check's reader and walk's silent form, `compile-ladder/rung-lifted-coercion-name/SKEPTIC.md`, "Fixes and corrections".

History blocks of the range:

- Written by the gather: 2026-12-18 21:39Z · added · from `explorations/compile-ladder/rung-lifted-coercion-name/REPORT.md`, "1. What changed and why" · by climb batch 42 gather: rung L record.md, FACTS.md, the new entry, cited at the merged tree (cites [S12])
- Written by the gather: 2026-12-18 21:40Z · rewritten · from `explorations/compile-ladder/rung-lifted-coercion-name/SKEPTIC.md`, "Fixes and corrections" · by climb batch 42 gather: the detail of the skeptic fixes, isDeclaredName and the silent form (cites [S80])

Report sections that the entry cites: [S12] `compile-ladder/rung-lifted-coercion-name/REPORT.md`, "1. What changed and why"; [S80] `compile-ladder/rung-lifted-coercion-name/SKEPTIC.md`, "Fixes and corrections".

## F-557, added

- Size: at the base none; at the landing 1614 characters; now 1614 characters, over 600.
- Section now: "Execution model".

Now:

- F-557 **Compiled, a component's task class is named `<component>$task@<N>`, a name that no type of the component can take.** `NamingCzar.gensymTaskName` puts `@`, which no identifier holds, between `$task` and the task's number in the component (`compiler/NamingCzar.java:1007-1009`); a type's class is `<component>$<name>` (`makeInnerClassName`, `:1046-1048`), so an object `task0` and the first task class are `X$task0` and `X$task@0`. A function expression's class carries `@` in the same way (`$fn@`, `:1025`). A compiled task trace and a jar's entries name a task class `…$task@0`, and the class loader finds and expands the task classes, generic ones among them, by rules that `@` does not touch. The choice a later worker would get wrong: a new generated class name of a component holds a character that no identifier holds; a reader of task class names matches `$task@`, as `compiler_tests/RuntimeOwnOperationsCompiled.test` does. Limits: the unused `gensymArrowClassName(String)` (`$implementation<N>`, `:1011-1014`) holds none (read in the code); outside the tree, the perf probes' JFR breakdown scripts count a task's frames by `\$task\d+` (`perf-probes/unboxing-sliceH/jfr-breakdown.py:64`, `:150`, `sites.py:70`, and the older copies beside them), which the new name does not match, so a profile of a tree with this change that reuses one matches `\$task@?\d+` there. Test: `one_library_tests/ObjectNamedLikeTaskClass`. Detail: `compile-ladder/rung-compiled-task-class-names/REPORT.md`, "1. What changed and why", "2. The test, failing and passing" and "3. The readers of task class names, checked".

History blocks of the range:

- Written by the gather: 2026-12-18 21:40Z · added · from `explorations/compile-ladder/rung-compiled-task-class-names/REPORT.md`, "1. What changed and why" · by climb batch 42 gather: rung T record.md, FACTS.md, the new entry, cited at the merged tree (cites [S15])

Report sections that the entry cites: [S15] `compile-ladder/rung-compiled-task-class-names/REPORT.md`, "1. What changed and why".

## F-558, added

- Size: at the base none; at the landing 1100 characters; now 1100 characters, over 600.
- Section now: "Execution model".

Now:

- F-558 **A compiled program starts at its component class's static `main` of descriptor `()V`, the springboard that the code generator writes, which calls `run`; a program's own top-level `main()` is a plain function.** The springboard is written only into a component that exports `Executable` (`compiler/codegen/CodeGen.java:643-646`, `:707-765`), so `fortress run` of any other component stops with `java.lang.NoSuchMethodException: X.main()V`, also where the component declares its own `main()`, which the base ran. `MainWrapper.main` finds it by name, no parameters, `void` result and `static` (`runtimeSystem/MainWrapper.java:55-63`), after the program's classes are initialized (F-348). A program's `main()` compiles to `static FVoid main()` beside it; no compiled Fortress function has a `void` result, so the descriptor singles the springboard out, and a lookup by name and parameters alone does not. Test: `one_library_tests/OwnMainBesideRun`. Detail: `compile-ladder/rung-compiled-entry-point/REPORT.md`, "1. What changed and why" and "2. The test, failing on the base and passing after".

History blocks of the range:

- Written by the gather: 2026-12-18 21:41Z · added · from `explorations/compile-ladder/rung-compiled-entry-point/REPORT.md`, "1. What changed and why" · by climb batch 42 gather: rung E record.md, FACTS.md, the new entry, with the skeptic limit (cites [S81])

Report sections that the entry cites: [S81] `compile-ladder/rung-compiled-entry-point/REPORT.md`, "1. What changed and why".

## F-559, added

- Size: at the base none; at the landing 1243 characters; now 1243 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-559 **Walk's load check stops at its first refusal: the first declared name whose overload set breaks a rule, and within one name's set a pair of walk's own order, not the order of declaration.** Walk, at load, the refusal programs of `ProjectFortress/tests/`. Limits: measured on top-level functions of several names in one component, and on one operator's set holding a top-level operator and three `opr`-parameter instances; not tried: dotted methods' sets, sets across components, sets checked at an instance against sets checked at load. The choice a later worker gets wrong without it: in a refusal family (one program, several refused pairs), the pair that walk's key names is the first declared name's, so two pairs of one name hold walk to whichever walk's order finds, whatever the file's order; such a family's pairs take names of their own. Evidence: `tests/NoDuplicatesShapesRefused.test`, keyed on `v`, the first declared, red if walk refused another first, and a copy with `w` first refused at `w`; `tests/OprParamOverloadRefused.test`, keyed on O2, refused so in four orders of the cases, at `cc98657cc4`'s code. Detail: `compile-ladder/rung-tests-dispatch-edge-suite/REPORT.md`, "3. What the runs showed beyond the cases".

History blocks of the range:

- Written by the gather: 2026-12-18 21:42Z · added · from `explorations/compile-ladder/rung-tests-dispatch-edge-suite/REPORT.md`, "3. What the runs showed beyond the cases" · by climb batch 42 gather: rung U record.md, For FACTS (cites [S82])

Report sections that the entry cites: [S82] `compile-ladder/rung-tests-dispatch-edge-suite/REPORT.md`, "3. What the runs showed beyond the cases".

## P-102, changed

- Size: at the base 704 characters; at the landing 1114 characters; now 1114 characters, over 600.
- Section now: "The suites and the gate".

At the base:

- P-102 **Test first, the test kept.** Every edit of source code in the original tree starts from a failing test. The worker adds the test to the test suite, sees it fail, makes the fix, and sees it pass. The test then stays in the suite for good. An edit of the specification or of documentation is not source code and needs no test. The gate's three test runs, `ant testFast`, `ant testSystem` and `ant testSpecData` (P-124), must pass when the work lands; they need not pass after every edit. The test and the fix may land in one commit. Why: the rule replaces one-off validation scripts, which no later build runs. The `fortress-repo` skill's `references/tests-writing.md` says how to write the test.

Now:

- P-102 **Test first, a pragmatic practice.** Work on source code in the original tree starts from its goal. Where a Fortress program can observe the goal, the test that observes it comes first: the worker writes it into the suite or finds it there, says how it will fail, sees it fail that way, then makes the change and sees it pass; the test stays in the suite. Where no program can observe the goal, no test is made up for it, and the worker says what shows the goal met. Sense decides where the practice applies, not the rule's letter. An edit of the specification or of documentation is not source code and needs no test. The test and the fix may land in one commit. The gate's three test runs, `ant testFast`, `ant testSystem` and `ant testSpecData` (P-124), must pass when the work lands; they need not pass after every edit. Why: the work is test driven: the suite grows with each change and every later build checks it, as no one-off validation script does; test first is a pragmatic practice, not a dogmatic religion. The `fortress-repo` skill's `references/tests-writing.md` says how to write the test.

History blocks of the range:

- Written by curator: 2026-12-18 15:12Z · rewritten · from `explorations/reviews/p102-test-first-2026-12-18.md`, "Formulation 2: Test first, a pragmatic practice" · by curator: his answer 'Option 2' of 2026-12-18 about 15:1x UTC in chat to the coordinator's ask of formulations 1 to 3 (formulation 2 in the review's exact words), after he rejected the held-list study's draft at about 11:4x UTC: 'The purpose was TDD. You start with the goal, observable test when needed. But there are cases where it doesn't apply ... you apply common sense' (cites [S83])

# The cited sections

Each cut at 2500 bytes. Print one whole with the query under its heading, from the worktree.

## [S1] explorations/compile-ladder/rung-library-scalar-float/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-scalar-float/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-library-scalar-float/REPORT.md:15-23, 2134 bytes.

~~~~
## 1. What changed and why

**R-1343, `strToFloat`'s exponent** (`Library/FortressLibrary.fss:4905-4922`). The base summed the code points of every character but a sign and the point, so `E`, `-` and the exponent's digits were read as digits, with no error: `strToFloat("4.760494799422893E-5")` was 4.760494799422895. The function now splits the string at the first `E`, else the first `e`, into a mantissa and an exponent read by `strToInt` (which reads `+` and `-` as the sign); it sums the mantissa's digits into an exact `ZZ` as before, and divides by `10^(|frac| - ex)` or multiplies by `10^ex` into one exact `QQ` quotient before its one `.asRR64`. A string without `E` or `e` takes the old path unchanged.

**R-1355, fork L1's refusal** (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala:489-527`, `:529-556`). Section 3.

**R-1342, the sized scalar extension** (`Library/FortressLibrary.fsi:2867-2890`, `Library/FortressLibrary.fss:3313-3343`). `+`, `-`, `MIN` and `MAX` between a `Matrix[\T,n,m\]` and a `T`, either way round, eight declarations in the api's scalar extension block, its comment rewritten, and eight bodies in the component after `Matrix`'s scalar `DOT` and juxtaposition, each `cast[\Matrix[\T,n,m\]\](me.map[\T\](fn (e: T): T => e + other))` and alike, the form of `Matrix`'s own `+`, `-` and `scale` (`Library/FortressLibrary.fss:3132-3137`). `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, `Matrix`'s own bound, with `StandardMin[\T\]` or `StandardMax[\T\]` added for `MIN` and `MAX`. The eight at a `Vector[\T,n\]` are left out: section 4. The block's note on `-` (`Library/FortressLibrary.fsi:2875-2877`) now says that `-` is the only operator whose two orders differ, as the block holds sixteen.

**R-1263, `String`'s `||`** (`Library/FortressLibrary.fsi:2658-2660`). The api's trait `String` declares `opr ||(self, b:(Any,Any,Any,Any)):String` and the five- and six-element forms, the component's three (`Library/FortressLibrary.fss:4727-4732`). `FlatString`, compiled against the api, now implements them, and the compiled `println(a: Any)`'s `"" a` finds them.
~~~~

## [S2] explorations/compile-ladder/rung-library-grain-knob/REPORT.md, "1. What changed and why"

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

## [S3] REPORT.md, "11. Defects and their homes"

`facts-extract.sh 'doc:REPORT.md#11. Defects and their homes'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 329 bytes, about 200 tokens.
Asked for, and where it is:
  doc:REPORT.md#11. Defects and their homes                  NOT FOUND: no such file: REPORT.md
Not found (1): doc:REPORT.md#11. Defects and their homes -> no such file: REPORT.md

facts-extract: e

## [S4] explorations/compile-ladder/rung-size-conditions-step-one/REPORT.md, "1. What changed and why"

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

## [S5] explorations/compile-ladder/rung-checker-four-rows/REPORT.md, "9. Decisions, each with the ways not taken"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-four-rows/REPORT.md#9. Decisions, each with the ways not taken'`

explorations/compile-ladder/rung-checker-four-rows/REPORT.md:161-174, 3561 bytes, cut at 2500.

~~~~
## 9. Decisions, each with the ways not taken

1. **R-737: the api declaration whose parameter types are the function's, compared by `ExportChecker.equalTypes`.** Not taken: the parameter count alone, which cannot tell `OmittedReturnTypeFromApi`'s `pick(r: Red)` from `pick(b: Blue)`; a deterministic order, such as by source position, which would still pick the wrong declaration; the analyzer's equivalence, which does not exist when `ApiTypeExtractor` runs (`StaticChecker.java:196-213`); `equalFnHeaders`, which also compares the return type the function leaves out.
2. **R-737: the method branch repaired too**, the two other sites of the defect in `isExported`, with its own test (`OmittedMethodReturnTypeFromApi`, red on the base). Not taken: functions only, leaving the methods to a new row. The brief's site is `isExported` for a `FnDecl`, `:68-132`, which holds all three.
3. **R-737: where several api declarations fit a declaration that leaves out parameter types, none is taken.** Not taken: the first, which is the identity-hash order again; one chosen by count. No decision covers it. The specification's "corresponding" names one declaration, and taking none is the reading that adds no choice.
4. **R-739: every functional method in the top-level set, with the precedent's `implemented` filter; constructors and other bodiless functions still left out.** Not taken: dropping `onlyConcrete`, which would add constructors, which the team kept out; no filter, which refused the one library's `QQ` (section 1); the precedent's subtyping test of the declaring traits, which crashed on generic traits (section 1); sharing `toFunctionalMethodArrows`, which takes provider triples the top-level set does not have. The ancestors are compared by index identity, since a trait's name may be written qualified or not.
5. **R-738: the trait or object's own index tested.** There is no other way: the line is the team's, with the wrong variable.
6. **R-681: an operation on static parameters and numerals, never one with a variable in it.** Not taken: any operation, which would need a solver of arithmetic, and the revival has none (Appendix I, "When two sizes are the same", "with no solver of arithmetic", `changes.tex:3592`); widening only the unifier or only `reduce`, so that one would refuse what the other binds.
7. **R-767 recorded with two `XXX` tests (home 2), not repaired.** Its repair is a solver of operations on sizes, outside the four rows and the brief's files. Not taken: home 3
~~~~

## [S6] explorations/compile-ladder/rung-front-type-aliases/REPORT.md, "What changed and why"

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

## [S7] explorations/aliases-units-report.md, "Q1.3 Probes"

`facts-extract.sh 'doc:explorations/aliases-units-report.md#Q1.3 Probes'`

explorations/aliases-units-report.md:85-121, 1906 bytes.

~~~~
## Q1.3 Probes (verbatim)

**`p1_alias_basic.fss`** — spec's own first example:
```
type IntList = List[\ZZ64\]
sum2(xs: IntList): ZZ64 = SUM [ x <- xs ] x
```
```
** bug! Not yet implemented: TypeAlias at …/p1_alias_basic.fss:10.1
	at com.sun.fortress.Shell.walk(Shell.java:1166)
```
`fortress parse` on the same file → `Ok`. **(I)**

**`p2_alias_minimal.fss`** (`type Idx = ZZ32`, no imports) — all three paths:
- walk → `** bug! Not yet implemented: TypeAlias at …:8.1`
- `typecheck` → same + `File p2_alias_minimal.fss has 1 error.`
- `compile` → same

**`p3_alias_param.fss`** (`type Pair[\T\] = List[\T\]`, spec `:610`) → same bug at `:10.1`. **(I)**

**`p7_alias_api.fsi/.fss`** — alias in an API (spec `basic/components/apis.tex:29`) → `** bug! Not yet implemented: TypeAlias at …/p7_alias_api.fsi:6.1`. **(I)** — `IndexBuilder.buildCompilationUnitIndex` is shared by components and apis (`isApi` flag); no api escape hatch.

**`p4_alias_where.fss` / `p5_alias_where_used.fss`** — the `where`-clause alias (spec `basic/declarations.tex:237`, grammar `concrete-syntax.tex:513`). p4, alias declared but unused: `f[\T\](x: T): ZZ32 where { type U = T } = 1` → **`f = 1`** (accepted). p5, alias used as a type: `f[\T\](x: U): U where { type U = T } = x` →
```
…/p5_alias_where_used.fss:10:11:
    U is undefined.
…/p5_alias_where_used.fss:10:15:
    U is undefined.
```
**(I)** — accepted and silently discarded. Same shape as expressiveness-review finding 2's `p16_covar.fss`.

**`p6_alias_in_object.fss`** — alias inside an object body →
```
null…/p6_alias_in_object.fss:10:7:
    Syntax Error
```
**(D) design limit, not a gap.** The spec's grammar puts `TypeAlias` only in `Decl`/`AbsDecl` (`concrete-syntax.tex:182,194`) and `WhereConstraint` (`:513`) — never in a trait/object member list. `Declaration.rats:41-50` agrees exactly. Nothing was missed.
~~~~

## [S8] rung-array-store/REPORT.md, "Decisions"

`facts-extract.sh 'doc:rung-array-store/REPORT.md#Decisions'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 362 bytes, about 300 tokens.
Asked for, and where it is:
  doc:rung-array-store/REPORT.md#Decisions                   NOT FOUND: no such file: rung-array-store/REPORT.md
Not found (1): doc:rung-array-store/REPORT.md#Decisions -> no such file: rung-array-

## [S9] explorations/compile-ladder/rung-array-store/REPORT.md, "What changed and why"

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

## [S10] explorations/perf-probes/unboxed-store/REPORT.md, "2. The ways"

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

## [S11] explorations/compile-ladder/rung-compiled-frames-registry-69/REPORT.md, "What changed and why"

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

## [S12] explorations/compile-ladder/rung-lifted-coercion-name/REPORT.md, "1. What changed and why"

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

## [S13] explorations/compile-ladder/rung-static-numerals/REPORT.md, "1. What changed and why"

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

## [S14] explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md, "R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md#R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)'`

explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md:58-60, 1179 bytes.

~~~~
### R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)

`for_RewriteFnApp` left such a place to `emitNumeralCoercionCall` at each evaluation. Now `genericNumeralPlace` (`CodeGen.java:9132`) gives the class that the place's code is in a static field `numeral$place$k` and a `public static synchronized` method `numeral$place$init$k` that fills it once with the coercion's call (or a program type's own minus on it, `negatedGenericNumeral`, `:9114`), and the place reads the field, calling the method where it is empty. The class loader makes that class for each instance, its template's names rewritten, so each instance has its field. `CodeGenClassWriter` keeps the name and access of the class that it writes (`className()`, `isInterface()`, `:73-79`); a place in an interface keeps the call at each evaluation (none met). The field is filled at the first evaluation, not in a static initializer, because the classes that hold such places (an object's, a generic function's closure class, a trait's default methods, a generic method's class) write their initializers elsewhere; the synchronized method makes it one value under four threads.
~~~~

## [S15] explorations/compile-ladder/rung-compiled-task-class-names/REPORT.md, "1. What changed and why"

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

## [S16] explorations/compile-ladder/fix-deterministic-compile/NAMES.md, "3. Before and after"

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

## [S17] explorations/compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md, "3. Is it correct?"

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

## [S18] explorations/compile-ladder/fix-deterministic-compile/TASKS.md, "3. Before and after"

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

## [S19] explorations/compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md, "3. Is it correct?"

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

## [S20] explorations/compile-ladder/fix-deterministic-compile/REPORT.md, "6. Before and after (step 3)"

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

## [S21] explorations/compile-ladder/fix-deterministic-compile/SKEPTIC.md, "3. Correctness"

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

## [S22] explorations/compile-ladder/fix-deterministic-compile/CHECKER.md, "5. Before and after"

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

## [S23] explorations/compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md, "4. Correctness"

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

## [S24] explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md, "4. R-996's measure, before and after"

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

## [S25] explorations/compile-ladder/plan-31/probes/probe-y.md, "6. A finding beside the question: the prelude's jars change with any change of the compiler"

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

## [S26] explorations/reviews/batch-39c-review.md, "R-996 at the curator's word, judged"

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

## [S27] explorations/compile-ladder/rung-compiled-generic-functional/SKEPTIC.md, "Findings"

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

## [S28] explorations/reviews/compiler-architecture-review-2026-12-14.md, "3.3 The result"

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

## [S29] explorations/java-baseline/REPORT.md, "6. Fork/join: the baseline in the shape of the library and the compiled runtime"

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

## [S30] explorations/compile-ladder/rung-label-exit/REPORT.md, "What changed and why"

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

## [S31] explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md, "What changed and why"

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

## [S32] explorations/compile-ladder/rung-checker-dotted-member-path/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-dotted-member-path/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-checker-dotted-member-path/REPORT.md:12-23, 3938 bytes, cut at 2500.

~~~~
## 1. What changed and why

The commit `4f8c720f2a` applies `explorations/compile-ladder/plan-42/probes/getter-method-checking/prototype.patch` whole, as the probe finished it at `54b9224944` (its `PROTOTYPE.md`, "The finish"). Nothing of it was edited.

- **The checker** judges a field read as a dotted call of the field's getters with the argument `()` (`impls/Misc.scala:376-381`), and an assignment to a field as a dotted call of its setters with the right-hand side as the argument (`impls/Operators.scala:497-504`), through one entry, `checkDottedCall` (`impls/Functionals.scala:2198-2229`), which `checkMethodInvocation` also takes (`:2232`). The entry gathers the candidates of the kind asked (`getCandidatesForMethod`'s `kind`, `:2000-2011`; `DottedKind`, `:53-57`), judges them with the argument (`typedApplicationOfArg`), refuses a tie ('Ambiguous getter read T.v', 'setter assignment T.v', `:1506-1508`), and checks a type assumption at the receiver (`isAbstractMethod` reads a getter's or setter's declaration, `:114-117`). `declaredOf` lifts any `Method`'s trait parameters (`:1064-1072`). The overloading check reads getters and setters as dotted methods (`OverloadingChecker.scala:211-216`), each kind its own set (`:635-641`).
- **Deleted:** `Common.scala`'s `smaller`, `getGetterType`, `getSetterType` (the pickers by `min` over the self types); `Misc.scala`'s `abstractGetter`; `OverloadingChecker.scala`'s `getterArrow`; `CodeGen.java`'s `setterParamType`, `takesArgumentOf`, `intersectionMethodOwner`'s branch for a call without an arrow, and the `domain` parameter of `intersectionMethodOwner` and `typeVariableMethodOwner`.
- **The recorded choice:** `FieldRef` gains `Option<Type> overloadingType` (`ProjectFortress/astgen/Fortress.ast:803`), filled with the chosen getter's or setter's arrow; `DesugaringVisitor` copies it into the `MethodInvocation` that it makes (`DesugaringVisitor.java:417-421`, `:497-504`) through a new `ExprFactory.makeMethodInvocation` (`ExprFactory.java:188-199`). The code generator's owner among an intersection's conjuncts is the trait that the arrow names (`CodeGen.java:9062-9091`). The generated node classes are as the patch holds them: the build regenerated them from `Fortress.ast` and `git status --short` printed nothing after it.
- **The error's words:** `ApplicationError.scala:52-57` names a getter read and an assignment to a field.
- **The one library** declares `abstract getter holds(): Boolean` in `Maybe` and `UniqueItem` (`Libr
~~~~

## [S33] explorations/compile-ladder/rung-intersection-receiver/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-intersection-receiver/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-intersection-receiver/REPORT.md:11-24, 2823 bytes, cut at 2500.

~~~~
## 1. What changed and why

`CodeGen.forMethodInvocation` took the receiver's static type, narrowed an intersection to its lowest conjunct where the conjuncts nest (`sanitizePossibleStupidIntersectionType`, `CodeGen.java:7420` on the base), and otherwise kept the intersection and cast it to `NamedType` (`:7323`) or, for a generic method, to `TraitType` (`:7270`, and again in `emitFindGenericMethodClosure`, `:7497`). The checker types a call whose argument stands between two closed traits by the intersection of its candidates' return types (P-60), and a `typecase` binder whose arm's type neither lies below nor above the selector's type by the intersection of the two, so every method call on such a value crashed the compile.

The edit, all in `CodeGen.java` (`git diff 1609258002b0 -- ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, 73 lines added, none removed):

- `forMethodInvocation` (`:7215-7221`): where the sanitized receiver type is still an `IntersectionType`, it is replaced by its owner, `intersectionMethodOwner`, and that trait is kept as `receiverCast`.
- After the receiver is evaluated, in the generic branch (`:7297`) and the plain branch (`:7323`), `castReceiver(receiverCast)` casts it to the owner. Everything after reads the owner as the receiver's type: the opcode and the class of `methodCall`, the closure's receiver type of a generic method, the tuple boxing test.
- `intersectionMethodOwner` (`:7461-7504`): the trait-type conjuncts, nested intersections opened (`traitConjuncts`, `:7506-7513`), the same conjuncts the checker searches (`traitTypesCallable`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Common.scala:90-104`). A conjunct qualifies if it declares or inherits a method of the call's name (`methodsNamed`), and, where the call's arrow carries a `MethodInfo`, one whose declaring trait is the trait that the arrow names (`sameTraitName`, `:7524-7529`); where it carries none, as a getter's call, one that takes the call's argument by its number of parameters (`takesArgumentOf`, `:7515-7522`, the skeptic's fix `e9718fa115`, SKEPTIC.md). Of the qualifying conjuncts, the one below all the others; else the first.
- `castReceiver` (`:7531-7535`): `generalizedCastTo` to the class that `methodCall` names (`NamingCzar.jvmTypeDesc(owner, thisApi(), false)`, as at `:629`), a `CHECKCAST` for a trait or object.

The checker is not touched: its typing stays (P-60, fork I1).

Commits on `wip/rung-intersection-recei
~~~~

## [S34] explorations/compile-ladder/rung-compiled-missing-methods/REPORT.md, "8. Decisions"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-missing-methods/REPORT.md#8. Decisions'`

explorations/compile-ladder/rung-compiled-missing-methods/REPORT.md:107-118, 3771 bytes, cut at 2500.

~~~~
## 8. Decisions

1. **R-1053's domain is read in the code generator, from the receiver type's methods.** Ways not taken: give the call its arrow in `DesugaringVisitor.mangleLhs`, from the field reference's checked type (`DesugaringVisitor.java:395-418`), a phase that walk runs too (`Desugarer.java:135-138`), outside the section's files, and a whole-suite run for both paths; rewrite the assignment in the checker (not this rung's area). Evidence: the call reaches `forMethodInvocation` without an arrow (`CodeGen.java:7491-7503`).
2. **The setter is found by its shape:** the one method of the name with no static parameters of its own, one parameter and the return type `()`; with none or several of differing types, the call keeps today's domain. Way not taken: only a `FieldSetterMethod` of the index; an explicit `setter` declaration and the desugarer's `FnDecl` for a field both have that shape, and the specification forbids a setter's name to overlap an ordinary method's (`traits.tex:573`). Only calls without the checker's arrow are touched, which a dotted call written in the source never is.
3. **R-815: the overload method is written (fork M2's first way), by splitting the set with its subsets as the two other sites do.** Way not taken: the call made through the trait, naming the top-level dispatch method `num` at the trait's signature from the call site; it fails where the call names the object's arrow, `(R)`, which the checker's tie gives in some compiles (section 1), and it depends on how the top-level set's subsets are named.
4. **A call at an arrow other than the principal member's gets a method at its own signature that passes its arguments on.** Ways not taken: change the call site to name the principal member's signature (the rewrite's declarations are visited after the calls, so the call site has no set to read); write the whole dispatch again at the call's signature by overriding `OverloadSet.getSignature` (its casts go to the principal's range); make the checker break the tie one way (the checker, R-1112 and R-935). Evidence: `FunctionalMethodComprisedObject`'s direct compile named `(R)`, the `FmA` probe `(Q)`, and the one library's `Ratio` `(QQ)` in one compile and `(Ratio)` in another.
5. **A rewritten set of one name is written once.** The name lists the declarations' own names, so two rewrite nodes of one name, made for calls at two arrows, would write the same methods twice, a duplicate method that fails the class's load. Way not taken: no guar
~~~~

## [S35] explorations/compile-ladder/rung-compiled-missing-methods/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-missing-methods/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-compiled-missing-methods/REPORT.md:13-26, 3609 bytes, cut at 2500.

~~~~
## 1. What changed and why

**R-1053.** The desugarer turns `c.t := v` into the dotted call `c.t(v)` with no arrow (`compiler/desugarer/DesugaringVisitor.java:395-418`), and `CodeGen.forMethodInvocation` then takes the argument's static type as the call's domain (the team's own note at `CodeGen.java:7498-7503`: "some method applications (particularly those introduced during getter desugaring) don't have an OverloadingType"). The object's class declares the setter at the field's type, so where the value's type is strictly below it the call names a method the class lacks. Now a call without the checker's arrow, on a trait or object type, with an argument, takes as its domain the parameter type of the receiver type's one method of that name that has no static parameters of its own, one parameter and the return type `()`, at the receiver's instance (`setterParamType`, `CodeGen.java:7728-7759`, used at `:7521-7527`). The argument then goes through `evalArg`, whose one-argument branch casts a value of self's type below its trait (`castToTypeBelow`, `:8223`), so `s.r := self` in `trait Q comprises { R }` passes `self` cast to `R`.

**R-815, and R-390 with it.** Where the checker leaves a call several declarations, as at the tie between a trait's functional method and that of an object that the trait's `comprises` clause lists, the overload rewrite names an overload method of those declarations, `num{...}` (`compiler/OverloadRewriteVisitor.java:112-133`), and the code generator writes it in `for_RewriteFnOverloadDecl`. That method split the set with `os.split(false)`, which never sets the set's principal member (`OverloadSet.java:419-428`), and since the team's `2fb7488717` (2012-05-09) `generateAnOverloadDefinitionInner` writes nothing without one (`OverloadSet.java:2156-2157`). So no such method was written in any component, and every call that named one died. Now the set is split with its subsets, as the two other sites do (`CodeGen.java:8707`); a name is written once, since it lists the declarations (`:8691-8694`, `:8719-8721`); and where the call's arrow is not the principal member's, a method at the call's signature passes its arguments to the set's method (`forwardToPrincipal`, `:8723-8755`). The checker breaks the tie by the overloadings' order, so `num(R)` names the method at `(R)` in one compile and at `(Q)` in another: the test program's direct compile named `FunctionalMethodComprisedObject.\=num{...}(FunctionalMethodComprisedObject$R)`, a probe of the 
~~~~

## [S36] explorations/compile-ladder/rung-walk-load-check-overloads/REPORT.md, "1. What changed and why"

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

## [S37] explorations/compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md, "Fixes, corrections and rows"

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

## [S40] explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md, "2. The mechanism, in small programs"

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

## [S41] explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md, "Programs run old against new"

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

## [S42] explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md:27-39, 6902 bytes, cut at 2500.

~~~~
## What changed and why

**R-1171, the read at the pair's elements.** The read `m[i,j]` names `_{_}(FZZ32, FZZ32)` on the receiver's class, the compiled convention for a parameter of a declared tuple type (F-378). `Array2` fixes `ReadableArray`'s index at `(ZZ32,ZZ32)` by its `extends` clause, so `ReadableArray`'s `opr[i:I]` is the boxed `_{_}(Tuple⟦FZZ32,FZZ32⟧)` there, and the class loader writes the method at the elements only in a class that it instantiates at a tuple, never in an interface (`Instantiater.visitMethod`, `runtimeSystem/Instantiater.java:119-165`). The base's interface `Array2⟦T,b0,s0,b1,s1⟧` holds no `_{_}(FZZ32, FZZ32)` (javap of the base's `fortress.FortressLibrary.jar`), and its dispatch method `_{_}(Any)` calls one in its pair arm. `tupleElementsMethods` (`CodeGen.java:1421`) gives, for each dotted method without static parameters of its own, of one parameter whose declared type is no tuple type and whose instance in the trait or object is a tuple, where no declaration of the name that the type has takes the tuple's elements (so `Array2`'s own `offset(t1:(ZZ32,ZZ32))` keeps its own method), a method at the elements that makes the tuple (`makeTupleOfSpecifiedType`) and calls the boxed method on `self`: abstract in the trait's interface (`forTraitDecl`, `:6644`), with a body in each class that does not reach the declaration through its first supertrait (`dumpMethodChaining`, `:1130`), so `Matrix`'s class, which extends `AnyMatrix`'s, writes it, and `__DefaultMatrix` and a program's `PView` inherit it. Every method is a bridge of `CodeGenClassWriter` (a class's own method of the name and descriptor wins).

**R-1363, the plain narrowing bridge.** `ReadableArray1` extends `{ Indexed1, Rank1, ReadableArray }`, so `Array1`'s class extends `Indexed1`'s and reaches neither `ReadableArray`'s class, which holds `Indexed _{_}(TrivialOpenRange)`, nor `Array`'s, which holds `ReadableArray _{_}(TrivialOpenRange)`; `Array`'s `opr[r:Range[\I\]]:=` reads `a[#]` through `Indexed` (`Library/FortressLibrary.fss:2466-2470`). `laterSupertraitBridges` (`CodeGen.java:1335`) now writes a third kind beside the generic narrowing finder and the tuple-joining bridge: where the lowest declaration below `d` at `d`'s parameter types is not reached through the first supertrait and narrows `d`'s return type, a trait type of another name strictly below `d`'s (`narrowsReturnType`, `:1394`), the forwarder from `d`'s descriptor to it. With it, the test's run passe
~~~~

## [S43] explorations/compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md, "1. What changed and why, row by row"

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

## [S44] explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md, "Defects and their homes"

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

## [S45] Specification/advanced/overloading.tex, "Declarations with Static Parameters"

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

## [S46] explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type"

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

## [S47] explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md, "A whole array printed (R-1434)"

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

## [S48] explorations/compile-ladder/rung-checker-type-parameter-beside-tuple/REPORT.md, "What changed and why"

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

## [S49] explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md, "R-1382"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md#R-1382'`

explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md:25-29, 1623 bytes.

~~~~
### R-1382

`toMethodArrows` built a dotted arrow's domain as `(self, p1, ..., pn)` before the trait's static arguments were put in, so `Wide[\I\]`'s `m(x: I)` at `I = (ZZ32, ZZ32)` read `(Wide[\(ZZ32, ZZ32)\], (ZZ32, ZZ32))`, a pair, beside `Pairs`'s `m(a: ZZ32, b: ZZ32)` at `(Pairs, ZZ32, ZZ32)`, a triple; the two excluded each other by their lengths, and the Meet Rule was never read. A dotted call passes its arguments as one tuple, so the two take one parameter type, as `paramsWithoutSelf` already reads them for inheritance. Spread after the replacer, they meet at no declaration of the object and are refused; an object that declares `m(a: ZZ32, b: ZZ32)` at the meet is accepted.

`compiler_tests/BridgeTieByPlaceCompiled` became this refusal's test (fork C1): its twelve objects `Both1()` to `Both12()` all held the refused pair (`BridgeTieByPlaceCompiled.fss:26-37` at the base), so none could stay. The new program keeps `Wide`, `Pairs` and their marks, one object `Both` that the rule refuses, and one object `Met` that declares the meet and is accepted. The place order of a bridge's candidates (`CodeGen.PLACE_ORDER`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1359`) has no JUnit test: `grep -rln PLACE_ORDER ProjectFortress/src` prints `CodeGen.java` alone and no `*JUTest.java`; the section's "keeps its JUnit test, run 3's" names a test that run 3 set aside (`reviews/batch-39c-review.md`, "`compiler_tests/BridgeTieByPlaceCompiled`, judged against P-102, P-103 and P-180"). `CodeGen.java` is rung D's file in this run, so the test is not written here (For the curator, below).
~~~~

## [S50] explorations/compile-ladder/plan-41/probes/r1435/REPORT.md, "3. The cause, traced"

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

## [S51] explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md, "1. What changed and why"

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

## [S52] explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md, "2. Wall 1: R-1063"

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

## [S53] explorations/compile-ladder/rung-grammar-templates-compiled/SKEPTIC.md, "What I checked"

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

## [S54] explorations/perf-probes/unboxing-plan/PLAN.md, "5. The team's design: one design in two layers?"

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

## [S55] explorations/perf-probes/unboxing-sliceH/REPORT.md, "The mechanism: the team's optimizer first, then ASM"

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

## [S56] explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md:13-28, 5689 bytes, cut at 2500.

~~~~
## 1. What changed and why

Three rows, each with its test first and its own commit, then a fourth commit for R-470's message.

**R-1436, one substitution (`9c88d1a970`).** `isDynamicallyApplicable` (`scala_src/useful/STypesUtil.scala:1341`) instantiated an overloading's own static parameters at the call's own static arguments and then its type's lifted parameters at the receiver's, by name, in two passes, so an own argument named like a lifted parameter (`e := r` beside `Bx`'s `r`) was replaced again, the instantiated domain no longer lay above the call's, the call kept no overloading, and the code generator named a template of the calling component that no jar holds. It now makes one call, `staticInstantiationLiftedAndUnlifted` (`:730`), which pairs each list with its own parameters as `staticInstantiation` does and replaces both in one pass; the replacement is factored out of `staticInstantiation` as `replaceStaticParams` (`:747`). This is the probe's patch, applied unchanged (fork C1). Test: `compiler_tests/GenericObjectFunctionalMethodCompiled` gains `glueAt` and `productAt`, each call's static argument `e` named `r`, asserting 3 and 13; I dropped the probe's second comment line, so that the file keeps one comment line.

**R-1458, the method's own parameters renamed apart (`ef349c1fe0`).** `inferLiftedStaticParams` (`:1259`) solves the receiver's static arguments and `inferStaticParamsHelper` (`:1126`) puts them, in its step 7, into the method's arrow, which still binds the method's own static parameters; a receiver's argument named like one of them (`p := e` for `glue[\nat e\]` called in `glueAt[\nat e, nat m\]`) was captured, and the checker refused the call, '[\nat e\](Bx[\p,r\], Bx[\r,e\])->Bx[\p,e\] is not applicable to an argument of type (Bx[\e,m\], Bx[\m,4\])'. `inferStaticParamsHelper` now takes `renameApart` (default false); where it is set, a parameter left uninferred whose name a solved argument mentions is renamed to a fresh name first, at its binder and at each occurrence (`renameStaticParamsApart`, `:1216`, as `instantiateMethodApart` renames a dotted method's own parameters, `:2227`). `inferLiftedStaticParams` sets it (`:1283`). Test: `compiler_tests/GenericFunctionalMethodReceiverArgOwnName` (compile, link, run), the probe's `XXX` program under a plain name; walk runs it, 'PASS', rc 0.

**R-470, a written static argument against its bounds (`f4be6a26b6`, `8d32d70a88`).** The `FunctionalRef` case of the checker (`scala_src/typechecker/
~~~~

## [S57] explorations/compile-ladder/rung-checker-static-name-capture/SKEPTIC.md, "3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)"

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

## [S58] explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md:13-24, 4616 bytes, cut at 2500.

~~~~
## What changed and why

Every group of parallel parts on the compiled path (the arms of `do … also do … end`, which carry the one library's split of a parallel range and its matrix product, the elements of a forked tuple, and the arguments that `ParallelismAnalyzer` marks) goes through `CodeGen.genParallelExprs`. Before, for each arm after the first it emitted at the group's start `new <task>(free variables)`, then `forkIfProfitable`, and at the arm's join `joinOrRun` and `getfield result`; the question whether to fork was asked only of a made task, so at one thread every such task was made, run in line by `joinOrRun` and dropped.

Now (`CodeGen.java:2592-2726`, `genParallelExprs`), for an arm that may run in line (`mayRunInLine`, `:2577`: it holds no `try`, `label` block, `atomic` block or expression, whose handler would go on with an operand stack that the earlier arms' results are on, R-322), the group's start asks `BaseTask.armInLine()` (`BaseTask.java:171`: in the pool, a `FortressTaskRunner`, and `!unsafeWorthSpawning()`, exactly where `forkIfProfitable` would neither fork nor hand the task to the pool). Where it answers yes, the group takes the arm's place in the pedigree there, `BaseTask.childGamma()` (`:230`, the current task's `makeNewChild()`, what the task's constructor takes), keeps it in two `int` locals, and makes no task (its local holds `null`). At the arm's join a `null` task runs the arm in line (`runArmInLine`, `CodeGen.java:2542`): `BaseTask.enterArmInLine` (`:238`) makes the worker's reusable stand-in for that depth (`BaseTask.ArmInLine`, `:184`; `FortressTaskRunner.pushArmInLine`, `FortressTaskRunner.java:74-92`) the current task with what `BaseTask(BaseTask)` gives a task (parent, transaction, depth, next magic number, the gamma taken at the start), and `leaveArmInLine` (`:249`) makes the parent current again by any way out, a catch-all handler rethrowing. Where `armInLine()` answers no, the code is the team's: the task is made and offered to `forkIfProfitable`. `joinForkedArms`, the group's abrupt path, skips a `null` task. This is the probe's final `b-arm-in-line.patch`, applied unchanged first (`git apply`, clean) and read against the section.

Two additions:

1. **One numeral place for an arm compiled twice (P-176).** The arm's code is compiled twice, in its task class and in line (and a later arm nested inside another later arm once more for each copy of the enclosing arm, each time with a new task class: `SKEPTIC.md`, fin
~~~~

## [S59] explorations/compile-ladder/rung-compiled-arms-in-line/SKEPTIC.md, "Finding 1: a later arm nested in a later arm gets a new task class and copy for each copy of its enclosing arm"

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

## [S60] explorations/perf-probes/sized-bounds/REPORT.md, "Where `offset` runs"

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

## [S61] explorations/perf-probes/sized-bounds/REPORT.md, "What the sizes prove, and how a compiler would prove it"

`facts-extract.sh 'doc:explorations/perf-probes/sized-bounds/REPORT.md#What the sizes prove, and how a compiler would prove it'`

explorations/perf-probes/sized-bounds/REPORT.md:56-72, 3437 bytes, cut at 2500.

~~~~
### What the sizes prove, and how a compiler would prove it

Read at each site (not built):

| class | the index | example | C5's calls | C4's calls |
|---|---|---|---|---|
| A, a range written with the size | bound by `for i ← 0#n`, the array a `Vector⟦T,n⟧` or `Matrix⟦T,r,c⟧` with `n`, `r`, `c` the same sizes in written form (P-55) | `for j ← 0#c do out[i,j] := y[j]` (`ArrayAlgebra.fss:91`, `:96`) | 7 % | 0 |
| B, a tabulator's index | the parameter of a function given to `tabulatedVector⟦T,n⟧`, `tabulatedMatrix⟦T,r,c⟧`, `tabulate` or `ivmap` | `tabulatedVector⟦RR64,n⟧(fn i ⇒ a[i] / b[i])` (`ArrayAlgebra.fss:20`, `FlatArrays.fss:24`) | 48 % (21 of the 48 need A as well: `m[i,l]` at `:61`) | 77 % |
| C, arithmetic on indices | a sum, product, quotient or remainder of indices and sizes; a counter | `b.m[(i ÷ r) c + l, j]` (`ArrayAlgebra.fss:61`), `out[off + i nc + j]` (`FlatArrays.fss:173`) | 29 % | 11 % |
| D, an index read from data, or a parameter | | `k[i]` in `Select.get` (`ArrayAlgebra.fss:41`), `m[i,j]` in `row(m, i)` (`:87`), `m[i,j]` of an unsized `Array⟦RR64,(ZZ32,ZZ32)⟧` (`FlatArrays.fss:173`) | 16 % | 12 % |

- **The proof belongs in the checker.** Only there are the array's static type and the sizes' written forms known. A `for` loop reaches the checker already desugared to `exp.loop(fn x ⇒ body)` (`compiler/desugarer/PreTypeCheckDesugaringVisitor.java:366`, the comment at `PreDisambiguationDesugaringVisitor.java:425-431`), so classes A and B are one rule there: a function literal given to an operation that applies it only to the indices of a range it names (`(lo#n).loop`, the tabulators) has a parameter known to lie in `lo#n`. The checker types the subscript at `scala_src/typechecker/impls/Functionals.scala:2209`, with the receiver's type in hand: where the receiver is a `ReadableArray1⟦T,b0,s0⟧` or `Array2⟦T,b0,s0,b1,s1⟧` and each subscript is such a parameter with `lo = b` and `n = s` in written form, it marks the node.
- **The emission belongs in the subscript's desugarer**, after the checker (`compiler/desugarer/AssignmentAndSubscriptDesugarer.scala:75`): a marked subscript becomes `a.get(i - b0)` or `a.put(…)` in place of the call of `opr[]`. The code generator sees no subscript (`compiler/codegen/CodeGen.java:7088`, "Should not be a subscriptExpr here in codegen!").
- **The loader's pass cannot prove it**: in the expanded bytecode the index is an `FZZ32` argument of a closure's `apply`, and not
~~~~

## [S62] explorations/reviews/valhalla-state-2026-12-14.md, "5. What the tree's class files are today (measured)"

`facts-extract.sh 'doc:explorations/reviews/valhalla-state-2026-12-14.md#5. What the tree's class files are today (measured)'`

explorations/reviews/valhalla-state-2026-12-14.md:247-324, 5710 bytes, cut at 2500.

~~~~
## 5. What the tree's class files are today (measured)

### 5.1 Version 50.0 everywhere, with stack-map tables

The setup lines of `fortress-repo/references/build-and-caches.md`, then a compiled run of the stored stress program. The loader's stamped classes were saved by the `fortress.bytecodes.expanded.directory` property (`runtimeSystem/InstantiatingClassloader.java:83-88`, read through `repository/ProjectProperties.java:219`):

    $ cd explorations/cc64-stress
    $ JAVA_FLAGS="... -Dfortress.bytecodes.expanded.directory=$X -Xlog:verification=info:file=$X/verif.log" \
        FORTRESS_LIBRARY=one ../../bin/fortress run CC64MandelbrotStored
    totals 19046 19046 19046; sum of z.re -470.30029335429936
    PASS

A count of the class files' version and stack-map tables (a 10-line Python reader, `zipfile` over each jar):

    expanded.jar (stamped by the loader in this run):        classes 894  versions {(50, 0): 894}  with StackMapTable 232
    caches-one/.../fortress.FortressLibrary.jar (codegen):   classes 1575 versions {(50, 0): 1575} with StackMapTable 456
    caches-one/.../CC64MandelbrotStored.jar (codegen):       classes 64   versions {(50, 0): 64}   with StackMapTable 5

- The jars were compiled on 2026-12-12 and 2026-12-13. The class writer last changed on 2026-11-10 (`git log` of `ManglingClassWriter.java`).
- The tables are written by ASM's `COMPUTE_FRAMES`, which every writer of the loader and the code generator uses (`InstantiatingClassloader.java:479` and others; `CodeGen.java:490` and others).

### 5.2 Seven classes fail the type checker and fall back; at version 51 one fails to load

The verifier's log of the same run:

    $ grep -c 'Verifying class' verif.log ; grep 'Verifying class' verif.log | grep -c '⟦'
    1078
    559                                   # stamped classes: all 559 "with new format", none failed over
    $ grep 'Fail over' verif.log
    ... Fail over class verification to old verifier for: fortress.FortressLibrary$ZZ
    ... Fail over class verification to old verifier for: fortress.FortressLibrary$ZZ32
    ... Fail over class verification to old verifier for: fortress.FortressLibrary$RR64
    ... Fail over class verification to old verifier for: fortress.FortressLibrary$ZZ64
    ... Fail over class verification to old verifier for: fortress.FortressBuiltin$NN32
    ... Fail over class verification to old verifier for: fortress.FortressLibrary$NN64
    ... Fail over class verification to old verifier for: fortress.Fo
~~~~

## [S63] explorations/perf-probes/valhalla-ea/REPORT.md, "4.1 The classes as compiled, and the verifier"

`facts-extract.sh 'doc:explorations/perf-probes/valhalla-ea/REPORT.md#4.1 The classes as compiled, and the verifier'`

explorations/perf-probes/valhalla-ea/REPORT.md:176-197, 2001 bytes.

~~~~
### 4.1 The classes as compiled, and the verifier

Setup lines of `build-and-caches.md` (JDK 25), then from `cc64-stress/`:

    $ JAVA_FLAGS="… -Dfortress.bytecodes.expanded.directory=$X -Xlog:verification=info:file=$X/verif.log" FORTRESS_LIBRARY=one ../../bin/fortress run CC64MandelbrotStored
    totals 19046 19046 19046; sum of z.re -470.30029335429936
    PASS
    $ grep 'Fail over' verif.log | sed 's/.*for: //'
    fortress.FortressLibrary$ZZ  …$ZZ32  …$RR64  …$ZZ64  fortress.FortressBuiltin$NN32  fortress.FortressLibrary$NN64  fortress.FortressBuiltin$RR32

- These are R-1477's seven, reproduced. The same run with `JAVA_HOME` at JDK 28, with and without `--enable-preview`, printed `PASS` and the same seven.
- **`CC64`'s own class is not affected.** `Verifying class CC64MandelbrotStored$CC64 with new format`, with no fail-over line for it, nor for its superclasses `fortress.FortressBuiltin$Object$DefaultTraitMethods`, `fortress.AnyType$Any$DefaultTraitMethods` and `com.sun.fortress.compiler.runtimeValues.FValue`, nor for the component class `CC64MandelbrotStored`.
- **The unconverted program runs on JDK 28 with `--enable-preview`.** There the JDK's wrappers are value classes, and nothing in the runtime minded.
- Compiled `CC64` (`javap -p -v`):
  - `public final class CC64MandelbrotStored$CC64 extends fortress.FortressBuiltin$Object$DefaultTraitMethods`, version 50.0, flags `0x0031 ACC_PUBLIC, ACC_FINAL, ACC_SUPER`;
  - fields `public final FRR64 %re`, `%im`;
  - its constructor calls `super()` first, then writes each field as `aload_1 aload_0 swap putfield`;
  - no method has a `StackMapTable`.
- **The superclass chain is three classes, not one:**
  - `FortressBuiltin$Object$DefaultTraitMethods`: code generator, version 50, `0x0401`, no fields;
  - `AnyType$Any$DefaultTraitMethods`: javac, from `ProjectFortress/src/fortress/AnyType.java:37`, version 69, `0x0421`;
  - `FValue`: javac, `compiler/runtimeValues/FValue.java`, version 69, `0x0421`, no fields.
~~~~

## [S64] explorations/reviews/verifier-class-version-dossier-2026-12-14.md, "3.2 The mechanics"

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

## [S65] explorations/reviews/compiler-architecture-review-2026-12-14.md, "1.6 How a native binding becomes code: 5 places"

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

## [S66] explorations/perf-probes/valhalla-ea/REPORT.md, "4.2 The conversion, and what each change is for"

`facts-extract.sh 'doc:explorations/perf-probes/valhalla-ea/REPORT.md#4.2 The conversion, and what each change is for'`

explorations/perf-probes/valhalla-ea/REPORT.md:199-244, 5079 bytes, cut at 2500.

~~~~
### 4.2 The conversion, and what each change is for

`e2/ToValue.java` makes the conversion with JDK 28's `java.lang.classfile`, with `StackMapsOption.GENERATE_STACK_MAPS` and a hierarchy resolver that parses the caches' jars and `ProjectFortress/build`. It printed:

    final CC64MandelbrotStored$CC64 (was 50.0, flags 0x31, super fortress/FortressBuiltin$Object$DefaultTraitMethods)
      change: class flags 0x31 -> 0x11 (ACC_SUPER, now read as ACC_IDENTITY, cleared)
      change: version 50.0 -> 72.65535
      change: field \%re …FRR64; flags 0x11 -> 0x811 (ACC_STRICT_INIT)
      change: field \%im …FRR64; flags 0x11 -> 0x811 (ACC_STRICT_INIT)
      change: <init>(FRR64,FRR64)V: field writes moved before the super <init> call (2 labels and line/variable entries dropped; frames recomputed)
    abstract fortress/FortressBuiltin$Object$DefaultTraitMethods (was 50.0, flags 0x401 …): version 50.0 -> 72.65535
    abstract fortress/AnyType$Any$DefaultTraitMethods (was 69.0, flags 0x421 …): 0x421 -> 0x401; version 69.0 -> 72.65535
    abstract com/sun/fortress/compiler/runtimeValues/FValue (was 69.0, flags 0x421 …): 0x421 -> 0x401; version 69.0 -> 72.65535
      class-file API verify: no errors   (each)

**The list a later integration must emit** (E3 of the review), for a value object `V` of the program:

1. **`V`'s class at version 72.65535.** It is pinned to JDK 28 (JVMS 28 §4.1).
2. **`V`'s `ACC_SUPER` clear.** At 72.65535 that bit is `ACC_IDENTITY`. `ACC_FINAL` is already set by the code generator.
3. **`ACC_STRICT_INIT` (0x0800) on each instance field.** The code generator already makes them `final`.
   - Left out: `java.lang.ClassFormatError: Illegal field modifiers (value class fields must be either non-static final and strict, or static) in class CC64MandelbrotStored$CC64: 0x11`.
4. **The field writes before `super()`.** The code generator writes them after. Straight-line code needs no `early_larval_frame`.
   - Left out (byte-patched by `e2/patch-flags.py`): `java.lang.VerifyError: All strict fields must be initialized before super(): 2 field(s) in CC64MandelbrotStored$CC64 … Reason: Invalid use of strict instance fields`.
   - The class-file API itself refuses to write that class: `IllegalArgumentException: Unset fields mismatch at bytecode offset 1 of method <init>`.
5. **Every superclass up to `Object` an abstract value class:** version 72.65535 and `ACC_SUPER` clear. These are `FortressBuiltin$Object$DefaultTraitMethods`, generated, and 
~~~~

## [S67] explorations/perf-probes/frames-probe/raise-69/REPORT.md, "3. Round 1: the frames fix and 69"

`facts-extract.sh 'doc:explorations/perf-probes/frames-probe/raise-69/REPORT.md#3. Round 1: the frames fix and 69'`

explorations/perf-probes/frames-probe/raise-69/REPORT.md:59-86, 3320 bytes, cut at 2500.

~~~~
## 3. Round 1: the frames fix and 69

    $ ant testFast       BUILD FAILED, Total time: 9 minutes 12 seconds
      compiler 2119 tests, 539 failures; othercompiler 263, 111; library 86, 35; onelibrary 243, 83; misc 512, 0
    $ ant testSystem     BUILD SUCCESSFUL; system-0..3: 263, 258, 264, 263 tests, 0 failures
    $ ant testSpecData   BUILD SUCCESSFUL; 130 tests, 0 failures
    atomic runs:         72 of 72 "NO-PASS rc=1"
    mg-compiled.sh:      all 3: passed=0 of 3; each "wall: run: Exception in thread "main" java.lang.IllegalAccessError: ..."

Each of the 768 failing tests holds one `IllegalAccessError` line, and no failing test holds another cause (`grep -c IllegalAccessError` over the compiler track's results: 539, its failure count). The fields named, over every result and output of round 1:

      751 fortress.CompilerBuiltin.\=numeral\%coercion\%0      (the prelude: every program compiled on it)
       88 fortress.FortressLibrary.\=numeral\%coercion\%0      (the one library: its 82 run tests, microGPT)
        7 the programs' own places: GrammarApiTemplatesUse, LiteralDefaultCompiled, NumeralCoercionBodyCompiled,
          NumeralCoercionGenericTypeCompiled, RadixPointLeadingZerosCompiled, XXXNumeralCoercionNumberAtCallCompiled,
          XXXNumeralCoercionNumberInfinityImported

The stack (`library_tests/Pattern1`, run step):

    Exception in thread "main" java.lang.IllegalAccessError: Update to static final field fortress.CompilerBuiltin.\=numeral\%coercion\%0
      attempted from a different method (\=numeral\%init\%0) than the initializer method <clinit>
        at fortress.CompilerBuiltin.\=numeral\%init\%0(CompilerBuiltin.fss:566)
        at fortress.CompilerBuiltin.<clinit>(CompilerBuiltin.fss)
        at com.sun.fortress.runtimeSystem.FortressExecutable$1.compute(FortressExecutable.java:118)

**Why** (read in source). A numeral's place is one value (P-176), computed once and kept in a static field of the component's class. `emitNumeralSiteInitializers` (`compiler/codegen/CodeGen.java:9820-9847`) declares the field `ACC_PUBLIC + ACC_STATIC + ACC_FINAL` and writes a method `=numeral%init%k` that fills it where it is still null (`PUTSTATIC` at `:9839`) and returns it. `<clinit>` calls each place's method in turn (`emitNumeralCoercionSites`, `:9808-9813`), and any read that code run there makes before the place's turn calls the same method (`readPlace`, `:9663-9671`; the comment at `:9684-9685`). So the `PUTSTATIC` of a final field sits in
~~~~

## [S68] explorations/perf-probes/frames-probe/raise-69/REPORT.md, "4. The version boundary: 51 and 52 pass, 53 fails"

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

## [S69] explorations/compile-ladder/rung-size-conditions-step-one/SKEPTIC.md, "5. Findings and what the skeptic did"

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

## [S70] explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md, "What was built"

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

## [S71] explorations/compile-ladder/rung-runtime-instance-caches-checked/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-runtime-instance-caches-checked/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-runtime-instance-caches-checked/REPORT.md:11-20, 2569 bytes, cut at 2500.

~~~~
## What changed and why

Two caches of generic instances in the compiled run time returned the entry for a key without checking it.

1. A generic method's instances. Each call pushes a 64-bit hash of its static arguments' text and the text (`CodeGen.emitFindGenericMethodClosure`, `compiler/codegen/CodeGen.java:9248-9251` now, `:9246` at the base); the method's finder (`generateGenericMethodClosureFinder`) read its table by the hash and returned any entry. Now the finder calls `RTHelpers.cachedGenericMethodClosure(table, hash, text)` (`runtimeSystem/RTHelpers.java:130-135`), which walks the instances kept under the key and returns the one whose `madeFor` is the call's text, by identity first (`i.madeFor == sig`), then `String.equals`; else `null`, and the finder goes on, as on a miss, to `findGenericMethodClosure`, which passes the text to `loadClosureClass` (`:101`, `:120`).
2. A dispatch method's generic arm, and an opened-size call. `RTHelpers.loadClosureClass(BAlongTree, String, RTTI[])` keys an instance by a sum of serial numbers times a constant for each place and returned any entry under the sum. Now its hit walks the instances under the key and returns the one whose serial numbers are the call's (`:187-191`, `sameSerialNumbers` at `:208-213`); a miss passes the serial numbers to `loadClosureClass` (`:201-204`). A generic dotted method's table is read by its finder (item 1) and by its dispatch method's generic arm alike (`compiler/OverloadSet.java:2884-2903` name the finder's field), so a key's chain can hold an instance made for a text beside one made for serial numbers; the arm's hit passes over an entry made for a text (`:190`, the skeptic's fix `29136281e1`).
3. The slower path, `loadClosureClass(long, BAlongTree, String, Object)` (`:147-178`): it loads the class wanted, then under the table's lock looks again for an instance made for the same (`Objects.deepEquals`, which compares two texts or two arrays of serial numbers), and where none is there, makes the instance and keeps it at the head of the key's chain (`t.put(l, new BAlongTree.Instance(madeFor, o, first))`). An instance made for other static arguments under the same key stays in the chain, so each colliding instance is made once and found again on the fast path.
4. The entry: `BAlongTree.Instance` (`runtimeSystem/BAlongTree.java:213-229`), with `madeFor`, `instance` and `next`, all final, so a reader without the lock sees a whole chain through the tree's volatile root.

The tables, their
~~~~

## [S72] explorations/compile-ladder/rung-runtime-instance-caches-checked/SKEPTIC.md, "The fix"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-runtime-instance-caches-checked/SKEPTIC.md#The fix'`

explorations/compile-ladder/rung-runtime-instance-caches-checked/SKEPTIC.md:48-74, 4485 bytes, cut at 2500.

~~~~
## The fix

**Finding.** A generic dotted method's instance table is one static field of its object or springboard class, read both by the method's finder, which keys an instance by `hashStringLong` of the text and keeps it made for the text, and by the method's dispatch method's generic arm, which keys one by a sum of serial numbers and keeps it made for the numbers: `OverloadSet.java:2884-2887` names the arm's table `Naming.cacheTableName(genericMethodName(...))` and `:2895-2903` its owner the declaring object or springboard, as `CodeGen.java:3852-3867` names the finder's (p4's `javap` above). At `735cd58eae` the arm's hit cast every entry under its key, `sameSerialNumbers((long[]) i.madeFor, params)`, so an entry made for a text under the same 64-bit key stops the call with a `ClassCastException`, where the section asks that "on a mismatch [the cache] makes or finds the instance wanted" (`explorations/coordinator/CLIMB-BATCH-42.md:850`). The finder's check and the locked look compare by `equals` and `Objects.deepEquals`, safe for both kinds. No Fortress program reaches the collision at a cost a test can pay (it needs a text whose 64-bit hash equals a sum of serial numbers), so the test is a unit test of `RTHelpers` that puts both kinds under one key.

**Test**, `ProjectFortress/src/com/sun/fortress/runtimeSystem/GenericInstanceTableJUTest.java`, on the worker's head, its line echoed first:

    echo "Expected failure: on the worker's head (3fd56b8e6d) the build passes and GenericInstanceTableJUTest's testBothKindsUnderOneKey errors with 'java.lang.ClassCastException: class java.lang.String cannot be cast to class [J' in RTHelpers.loadClosureClass, the generic arm's hit casting the entry made for the text; Tests run: 1, Failures: 0, Errors: 1, and BUILD FAILED"
    ant testOnly -DtestPattern=GenericInstanceTableJUTest
        [junit] Tests run: 1, Failures: 0, Errors: 1, Skipped: 0, Time elapsed: 0.013 sec
        [junit] java.lang.ClassCastException: class java.lang.String cannot be cast to class [J (java.lang.String and [J are in module java.base of loader 'bootstrap')
        [junit] 	at com.sun.fortress.runtimeSystem.RTHelpers.loadClosureClass(RTHelpers.java:189)
    BUILD FAILED

**Change**: the arm's hit passes over an entry not made for serial numbers, `i.madeFor instanceof long[] && sameSerialNumbers(...)` (`RTHelpers.java:190`). Ways listed: the type test in the hit (taken: one `instanceof` on the path that already casts); `sameSerialNumbers` ta
~~~~

## [S73] explorations/compile-ladder/rung-front-type-aliases/SKEPTIC.md, "Findings and fixes"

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

## [S74] explorations/compile-ladder/rung-front-type-aliases/REPORT.md, "Defects"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-front-type-aliases/REPORT.md#Defects'`

explorations/compile-ladder/rung-front-type-aliases/REPORT.md:126-133, 1582 bytes.

~~~~
## Defects

- R-18, both paths stop at an alias: fixed by the patch (home 1), its tests `ProjectFortress/tests/TypeAliasExpansion.fss`, `TypeAliasImported.fss`, `TypeAliasRecursiveRefused.fss`, `TypeAliasOverloadRefused.fss`, `ExportTypeAliasMissing.fss`, `ExportTypeAliasDiffers.fss`, `DoubleStruckNumberAliases.fss` and `ProjectFortress/one_library_tests/ExportTypeAliasSame.test`.
- The trait table's crash on an api that keeps an alias (no row; the probe's find): fixed by the patch (home 1), `one_library_tests/ExportTypeAliasSame.test`.
- The export comparison after expansion (R-1536): home 3, a ledger row whose reproducer is the probe program; a gated test that asserts today's acceptance would be a second case of the export family beside `ExportTypeAliasDiffers`, which rung A2 would turn into a refusal, so the row and its program hold it until A2 fixes it, test first (fork X21; the brief's step 3 (c) asks the program and the row, not a test).
- The `where`-clause alias (row W (R-1537), the finish-up's draft): home 3, the row with the probe program `AliasWhere.fss` as reproducer, which the finish-up ran on all three paths; no gated test, since its case waits for the rung that fixes it (fork X18).
- The `bool` alias's compiled crash: R-764's site, a case wider than its claim (the finish-up's note N): home 3, R-764's whole new line in `record.md`, since the note takes the row past its limits.
- `TypeAnalyzer.scala:714-719`, a second alias expansion that the one pass leaves unreached: read in the code, no run shows it reached; no row (a clean-up, forCurator).
~~~~

## [S75] explorations/compile-ladder/plan-42/probes/type-aliases/REPORT.md, "The patch, finished"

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

## [S76] explorations/compile-ladder/plan-42/probes/getter-method-checking/PROTOTYPE.md, "The finish"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-42/probes/getter-method-checking/PROTOTYPE.md#The finish'`

explorations/compile-ladder/plan-42/probes/getter-method-checking/PROTOTYPE.md:299-354, 7404 bytes, cut at 2500.

~~~~
## The finish: the rung's tests, the open cases, the whole tracks

The coordinator's fourth follow-up asked to finish the patch, so that rung C only applies it. Built in the scratch worktree `/home/user/fortress-gmfinish`, seeded from `fortress-base42` (`059a990bb5`), on a local branch. `prototype.patch` now holds the code of the previous round unchanged, the tests below, and `XXX6at.test`'s respelled line: 54 files, 361 lines of them tests.

**Status: done.** Rung C applies `prototype.patch` to the base, builds, runs the library order, and lands it through the gate. Nothing of the patch is left to write. What the rung still owes is under "Left", below.

### The tests

Each was written before the patch was applied, and run through the harness on the base's code (`ONE_JVM=1 .../junit.sh`, `harness-one.sh`) in a run that ended before the first build of the patch.

| Test | Case | On the base | On the patch |
|---|---|---|---|
| `compiler_tests/XXXTwoBoundsMemberAmbiguousChecker` (renamed from `XXXGetterBoundOrderChecker`, as rung Q planned) | a getter read and a method call through `{ A, B }` and `{ B, A }`; keys 'has 4 errors' and 'Ambiguous getter read X.fld' | red: 'has 3 errors', 'Function body has type String' for `{ B, A }` only | green, 'Saw expected failure' |
| `compiler_tests/SetterTwoBoundsOneApplies` (link, run) | a setter assignment of a `Cat` and of a `Dog` through `{ A, B }` and `{ B, A }`, beside the dotted `s`; a setter assignment on an object receiver and on a trait receiver; each asserts which body ran | red at link: 'Could not assign an expression of type Animal to field T.v of type Dog.' (30:60) and 'Could not assign an expression of type Cat to field Both.v of type Dog.' (52:10-11); run 'Could not load' | green: link OK, run `PASS` |
| `compiler_tests/XXXGetterSetterMeetRuleInherited` | a trait inheriting two getters and two setters of `v` (`BothG`), and an object inheriting two getter bodies of `side` (`BothShape`); keys 'has 3 errors' and 'Invalid overloading of side in object BothShape' | red: it compiles, 'Saw wrong failure' | green, 'Saw expected failure' |
| `compiler_tests/GetterReadMostSpecific` (link, run), guard | a read through `{ A, Sub }` and `{ Sub, A }` where `Sub` redeclares the getter; a self-typed trait's redeclared getters read on `self` (`GmSelfTypedZero`'s shape) | green | green |
| `compiler_tests/CompoundAssignFieldIntersection` (link, run), guard | `x.n += 1` through `{ Named, Counter }`, and `c'.n += 10` on a `t
~~~~

## [S77] explorations/compile-ladder/rung-checker-dotted-member-path/SKEPTIC.md, "8. The ledger, the sibling sites, the fix and the correction (checks 8 and 9)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-dotted-member-path/SKEPTIC.md#8. The ledger, the sibling sites, the fix and the correction (checks 8 and 9)'`

explorations/compile-ladder/rung-checker-dotted-member-path/SKEPTIC.md:116-123, 2555 bytes, cut at 2500.

~~~~
## 8. The ledger, the sibling sites, the fix and the correction (checks 8 and 9)

- `ledger.py find --open --all` on `getter`, `setter`, `field assign`, `asif setter` and the deleted helpers' names prints no open row that the patch decides beyond the four it closes, R-1071, R-1494 (rung G), R-1535 and walk's rows (R-735, R-1304, R-1305, R-1360, R-1513), which are walk's load check or its run, not the compiled choice. R-1071's note fits (`ledger.py note 1071 ... --check`: 'the note (140 characters) fits').
- The sibling site on the other path is walk's: walk dispatches a read and an assignment at run time, so it has no static pick to repair, and it loads an inherited pair with no meet (R-735, as the worker says). No other site of a pick by an order remains in the checker (section 4).
- **Correction, `4448c744c3`:** `ProjectFortress/compiler_tests/AsIfAbstractDeclarationRefused.fss:27`, `:30-38`, and `XXXAsIfAbstractDeclarationRefused.test:1`, `:4`, `:5`: the setter's case, `(P asif V).lbl := "g"` with `V`'s setter abstract, in the family's test that already asserts a functional method's, a dotted method's and a getter's. Red on the base's code (`File AsIfAbstractDeclarationRefused.fss has 4 errors.`, 'Saw wrong failure. compile'), green on the head (`AsIfAbstractDeclarationRefused.fss:27:3-23: The type assumptions of this call select an abstract declaration of lbl, which has no body to run.`, `has 5 errors`, 'Saw expected failure'), the runs of section 3. Settled by the test's own rule, `type-annotation.tex`, "Type Assumption", which its comment cites (`AsIfAbstractDeclarationRefused.fss:1`), and by walk's identical refusal (P-180). A path outside the section's file list: a point to report, reversible.
- **Correction, `c76a815cc4`:** `record.md`'s FACTS entry names the setter's refusal and its test.
- REPORT.md's five provenance lines, opened with `sed -n`, say what they claim: `field-access.tex:25-27`, `traits.tex:424` and `:547-575`, `overloading.tex:417`, `Functionals.scala:2172` and `CodeGen.java:8780-8787` at the base, `OverloadingChecker.scala:635-641`; the historical files' first commit is the conversion's `5a68404fdf`, 2012-07-19 (three checked).
- The record's sentences: F-406's second sentence and F-386's getter clause are false on the head, and the worker's true words are right; F-81 and F-82 stay true. The skill: no sentence false; `compiler.md:158`'s 'has no getter called d' is still the head's word (`SkComprisesSelf`). No sentence of the speci
~~~~

## [S78] explorations/perf-probes/frames-probe/REPORT.md, "The patch, finished"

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

## [S79] explorations/compile-ladder/rung-checker-type-parameter-beside-tuple/SKEPTIC.md, "The Return Type Rule at the grouped pair"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-type-parameter-beside-tuple/SKEPTIC.md#The Return Type Rule at the grouped pair'`

explorations/compile-ladder/rung-checker-type-parameter-beside-tuple/SKEPTIC.md:42-70, 4923 bytes, cut at 2500.

~~~~
## The Return Type Rule at the grouped pair

**Finding.** At `95a97936e0` the pair loop hands the grouped arrows to `returnTypeCheck` too. The section's refusals come from `validOverloading` alone; the Return Type Rule at the grouped pair reaches only pairs that the grouped specificity orders, a method's own type parameter beside a tuple's elements, and there the checker's Return Type Rule refuses a valid pair whose domain is a tuple of object types (R-1048). Run with the worker's `OverloadingChecker.scala` compiled into a scratch folder ahead of the build (`java -cp "$CP" scala.tools.nsc.Main ... -d <wk>/classes <95a97936e0's file>`, then `java ... -cp "<wk>/classes:$CP" com.sun.fortress.Shell typecheck P`), against this fix's build and the old code:

| program | `95a97936e0` | `6659c41856` | base |
|---|---|---|---|
| `SkReturnTupleDotted` (below): `ident[\T\](x: T): T` beside `ident(a: Circle, b: Circle): (Circle, Circle)`, and beside `ident(p: (Circle, Circle))` | 'For ident, the return type of (O, (Circle, Circle))->(Circle, Circle) ... should be a subtype of the return type of [\T\](O, T)->T', 2 errors | rc 0 | rc 0 |
| `tests/GenericMethodBesideAbstract1.fss`, `2`, `3` (step 7, prelude) | 'For g, the return type of [\T\](U, (T, T))->T ... should be a subtype of the return type of [\T\](U, T)->T', 1 error each | rc 0 | rc 0 |
| `tests/genericMethod4.fss` (step 7) | 'For g, the return type of [\T, V\](U, (T, T))->T ...', 1 error | rc 0 | rc 0 |
| `tests/GenericMethodOverloadSetWalk.fss` (step 7) | 'For g, the return type of [\T, V\](Statics, (T, V))->V ...', 1 error | rc 0 | rc 0 |

The first is valid by the Return Type Rule: every instance of the generic that takes a `(Circle, Circle)` has `T` at or above it, so returns a supertype of the plain result (R-1048's reading, the design's A10). The step-7 programs are refused rightly by the rule (at `T = (X, X)` the generic answers the pair, the more specific declaration an `X`), but they are five programs of step 7's list whose verdict the rung would change, a reserved point that the worker did not run, by a rule that X16 does not state.

**Fix, `6659c41856`.** `returnTypeCheck(name, first, second, oracle)` and `(name, second, first, oracle)` again at `:781-782`; the grouped arrows stay with `validOverloading`. The test holds `object Ident`, the dotted form of R-1048's valid pair, as a guard beside `V`. Its failing run on the worker's head, before the edit:

    echo "Expected failure: on the worker's hea
~~~~

## [S80] explorations/compile-ladder/rung-lifted-coercion-name/SKEPTIC.md, "Fixes and corrections"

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

## [S81] explorations/compile-ladder/rung-compiled-entry-point/REPORT.md, "1. What changed and why"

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

## [S82] explorations/compile-ladder/rung-tests-dispatch-edge-suite/REPORT.md, "3. What the runs showed beyond the cases"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-tests-dispatch-edge-suite/REPORT.md#3. What the runs showed beyond the cases'`

explorations/compile-ladder/rung-tests-dispatch-edge-suite/REPORT.md:186-192, 1466 bytes.

~~~~
## 3. What the runs showed beyond the cases

**Walk stops at its first refusal, and which is first.** Across names, walk refuses the first declared name whose set breaks a rule: `NoDuplicatesShapesRefused.fss` with `v` first is refused at `v`; a copy with `w` declared first is refused at `w`, 'Overloading of w ... fails because their parameter lists have the same types'. Within one name's set, the order of declaration does not decide: the operator family's three cases, all on `OTIMES`, are refused at O2 in each of four orders of the cases (O1 O2 O3, O3 O1 O2, O2 O1 O3, O3 O2), and in three runs more of the first order at four threads. So a refusal family's pairs hold walk to the first declared name's pair only where the pairs have names of their own.

**V6's walk words.** Walk refuses a varargs declaration beside one of a pair parameter by the team's check for a pair with a varargs parameter, 'fails because of ambiguity in overlapping rest (...) parameters', in the family and in the design's own probe `DeVarargsBesideLoneTuple.fss`. The design's section 6 gives "refused, same types"; the answer, a refusal, is the same.

**O3 on `OTIMES`.** With `OTIMES` for the review's `+`, restriction 2's case alone passes the checker on both libraries and stops the code generator, as restriction 1's does (R-1512): the defect R-1548, below. On `+`, or beside a top-level operator of the name, R-1366's crash comes first, which the design's table gives for O3.
~~~~

## [S83] explorations/reviews/p102-test-first-2026-12-18.md, "Formulation 2: Test first, a pragmatic practice"

`facts-extract.sh 'doc:explorations/reviews/p102-test-first-2026-12-18.md#Formulation 2: Test first, a pragmatic practice'`

explorations/reviews/p102-test-first-2026-12-18.md:130-143, 2427 bytes.

~~~~
### Formulation 2: Test first, a pragmatic practice

> P-102 **Test first, a pragmatic practice.** Work on source code in the original tree starts from its goal. Where a Fortress program can observe the goal, the test that observes it comes first: the worker writes it into the suite or finds it there, says how it will fail, sees it fail that way, then makes the change and sees it pass; the test stays in the suite. Where no program can observe the goal, no test is made up for it, and the worker says what shows the goal met. Sense decides where the practice applies, not the rule's letter. An edit of the specification or of documentation is not source code and needs no test. The test and the fix may land in one commit. The gate's three test runs, `ant testFast`, `ant testSystem` and `ant testSpecData` (P-124), must pass when the work lands; they need not pass after every edit. Why: the work is test driven: the suite grows with each change and every later build checks it, as no one-off validation script does; test first is a pragmatic practice, not a dogmatic religion. The `fortress-repo` skill's `references/tests-writing.md` says how to write the test.

How a worker reads it:

- **R-1484.** No program can observe the goal, so no test is made up. The worker says what shows the goal met: the compiles that agree across hash settings, and the byte comparison of later refactorings.
- **K1.** Its goal, every program as before, is observed by tests that already pass: the suites and the byte comparison. Those tests cannot fail first, so "sees it fail" has nothing to grip. The worker must judge that and say what shows the goal met. The text gives no words for this case and rests on "Sense decides".
- **S.** The test that observes its goal is found in the suite: R-1473's expected failure, which fails now and passes after the rename. No new test is written.
- **M1 and M2.** As for K1: the moved tests observe the goal and already pass, and sense decides that no failure comes first.
- **An ordinary defect fix, and a feature.** The test is written, seen failing as the worker said, then the change, then the pass, and the test is kept.
- **Left to judgement:** all that formulation 1 leaves, and two more points about which the text says nothing:
  - what to do when the tests that observe the goal already pass, which is every refactoring and every move;
  - whether what a change touches has a test at all.
~~~~
