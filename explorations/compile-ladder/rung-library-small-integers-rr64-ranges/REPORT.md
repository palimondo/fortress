# Rung I2: the 8- and 16-bit types into RR64, the checked shift, the averages, the bounds, the floats' pairs and the four types' vectors (climb batch 42d)

- problem: R-1565, `z16 + r` for `z16: ZZ16`, `r: RR64` refused on both paths, 'Failed to find any matching overload, args = (-128: ZZ8,0.5:RR64)' (explorations/fortress-gap-ledger.md:333); and the prelude harvest's carried designs, items 663 to 666 (explorations/reviews/harvest-items-2026-12-20.md:135)
- spec: Specification/basic/conversions-coercions.tex:56 ("Principles of Coercion", the automatic conversion into RR64); Specification/basic-lib/basic-integers.tex:762 (`shift`, of which `<<<` is the fixed-width form)
- precedent: RR64's `coerce(x: ZZ32) = x.asRR64` and `opr =(self, b:ZZ32)`, Library/FortressLibrary.fss:388 and Library/FortressLibrary.fsi:325 at the base; ZZ32's `opr =(self, b:RR64)`, Library/FortressLibrary.fsi:635; LSHIFT's pair of declarations, Library/FortressLibrary.fss:993-995 at the base; Integral's bodies `MINNUM` and `odd`, Library/FortressLibrary.fss:781-783 at the base; the prelude's constants, Library/CompilerLibrary.fss:643-650, and pairs, ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:915-916; array1's rows, Library/FortressLibrary.fss:3005-3016 at the base
- deviation: ZZ64's and NN64's `<<<` at an AnyIntegral count go through `shiftCount32`, where their LSHIFT goes through `shiftCount64`, since the checked helpers `longShift` and `unsignedLongShift` take an int count (Library/FortressLibrary.fss:1158, :1291)
- deviation: the averages are one body each in Integral (Library/FortressLibrary.fss:797-798), where the prelude declares them on each of five types (ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:571-574)
- deviation: the four small types' checked shift computes in one new function, SmallIntegers.shift (ProjectFortress/src/com/sun/fortress/nativeHelpers/SmallIntegers.java:78), where each 32- and 64-bit helper computes in its own body (nativeHelpers/simpleIntArith.java:380)
- historical: Library/FortressLibrary.fsi, Library/FortressLibrary.fss, ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi, ProjectFortress/LibraryBuiltin/FortressBuiltin.fss, Specification/basic/conversions-coercions.tex, Specification/basic-lib/numbers.tex, Specification/basic-lib/basic-integers.tex, Specification/appendices/operators.tex, Specification/appendices/future.tex, Specification/appendices/changes.tex, ProjectFortress/tests/IntegerMaxNumMinNum.fss (the revival's), ProjectFortress/tests/ArrayFactoryNumberTypes.fss (the revival's); of the original 2012 tree: the four library files and the specification files

One launch worked this rung. Commits on wip/rung-library-small-integers-rr64-ranges, from the base e95e207f4e: 5342f1f41c (step 1, the tests), d39556f460 (step 2, R-1565), ee653af8f0 (step 3, `<<<`), b063d2e7a9 (step 3, the averages), a8bf2b05b0 (step 3, the constants), 644f13fcd6 (step 4, the floats' pairs), d81113740a (step 5, the vectors), e7ffb5d304 (step 6, the specification), and this report's commit.

## 1. What changed and why

**R-1565: the four types into RR64, = both ways** (d39556f460). P-74 as read anew on 2026-12-20: into a float, an exact conversion is a coercion into RR64 where it leaves one narrowest type, none into RR32. RR64 declares `coerce(x: ZZ8)`, `coerce(x: ZZ16)`, `coerce(x: NN8)` and `coerce(x: NN16)` beside `coerce(x: ZZ32)` (Library/FortressLibrary.fsi:296-301), each `= x.asRR64` as ZZ32's (Library/FortressLibrary.fss:388-392), and `opr =` at each of the four (Library/FortressLibrary.fsi:330-333, `do c: RR64 = b; (self = c) end` as at ZZ32); each of the four declares `opr =(self, b:RR64)` (ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:223, :294, :365, :436; .fss:443, :566, :688, :810; `do c: RR64 = self; (c = b) end`, as ZZ32's at Library/FortressLibrary.fss:941). No coercion into RR32 and none from NN32 into RR64 (section 13). The code generator's `NUMBER_CONVERSIONS` needs no row: the four coercions are library code, `x.asRR64`, not a numeral's conversion (the brief, read at its amendment); CodeGen.java is not edited.

**Item 663's carry: the checked shift `<<<`** (ee653af8f0). `abstract opr <<<(self,b:AnyIntegral):I` in Integral beside LSHIFT and RSHIFT (Library/FortressLibrary.fsi:526; body declaration .fss:833). On each of the nine types two declarations, as LSHIFT's pair: `opr <<<(self,b:ZZ32)` bound by `builtinPrimitive` to the type's checked helper, and `opr <<<(self,b:AnyIntegral) = self <<< count(b)` with the count function that the type's LSHIFT already calls:

| type | api | `ZZ32` count bound to | `AnyIntegral` count through |
|---|---|---|---|
| ZZ32 | FortressLibrary.fsi:698-699 | simpleIntArith.intShift | shiftCount32 |
| ZZ64 | FortressLibrary.fsi:789-790 | simpleLongArith.longShift | shiftCount32 |
| NN64 | FortressLibrary.fsi:610-611 | simpleUnsignedLongArith.unsignedLongShift | shiftCount32 |
| ZZ | FortressLibrary.fsi:875-876 | body `shift(self, b)` | body `shift(self, b)` |
| NN32 | FortressBuiltin.fsi:188-189 | simpleUnsignedIntArith.unsignedIntShift | countNN32 |
| ZZ8 | FortressBuiltin.fsi:262-263 | simpleByteArith.byteShift (new) | countNN32 |
| ZZ16 | FortressBuiltin.fsi:333-334 | simpleShortArith.shortShift (new) | countNN32 |
| NN8 | FortressBuiltin.fsi:404-405 | simpleUnsignedByteArith.unsignedByteShift (new) | countNN32 |
| NN16 | FortressBuiltin.fsi:475-476 | simpleUnsignedShortArith.unsignedShortShift (new) | countNN32 |

19 api lines, as the harvest counted (section 3.7). The four new helpers are one line each over the new `SmallIntegers.shift(a, b, lo, hi)` (nativeHelpers/SmallIntegers.java:78-83), which computes ⌊a·2^b⌋: a negative count shifts right (`a >> min(-b, 31)`, the floor), zero stays zero at any count, a count of 31 or more raises for a nonzero value, and otherwise `fit((long) a << b, lo, hi)` raises `IntegerOverflow` past the type's range, as `intShift` does at 32 bits (nativeHelpers/simpleIntArith.java:380-393). The four existing helpers keep their bodies: the 32- and 64-bit checked shifts were the team's (`4180a0dace`) and the prelude binds them. `shiftCount32`'s comment names its new callers (Library/FortressLibrary.fss, before `shiftCount32`). Each binding's helper name is the only method of its name and arity in its class, so the compiled rewrite adds the transfer helpers that the NN and small types need (the skill's compiler.md, "Natives").

**Item 664's carry: `floorAverage` and `ceilingAverage`** (b063d2e7a9). One body each in Integral, functional as the prelude's (Library/FortressLibrary.fsi:542-545, .fss:797-798): `(self BITAND other) + ((self BITXOR other) RSHIFT 1)` and `(self BITOR other) - ((self BITXOR other) RSHIFT 1)`, which lie between the two arguments and so never overflow; RSHIFT is arithmetic on the signed types and logical on the unsigned ones, so each is the floor and the ceiling of the mean at all nine types (the harvest, section 4.5, probe P1).

**Item 666's carry: the sixteen constants** (a8bf2b05b0). `ZZ8_MIN` to `NN64_MAX` after the double-struck aliases (Library/FortressLibrary.fsi:900-916, .fss:1463-1479), written as the prelude writes its eight (Library/CompilerLibrary.fss:643-650), hex with the minimum as `-7F…_16 - 1`; the getters `minimum` and `maximum` of ZZ32 and ZZ64 kept (the harvest, section 6.6).

**Item 665's carry: `MINNUMMAX` and `MINMAXNUM`** (644f13fcd6). On RR64 (Library/FortressLibrary.fsi:395-398, .fss:587-590) and RR32 (ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:121-124, .fss:230-233), each the prelude's body over `<=` and `isNaN` (ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:915-916): `MINNUMMAX` pairs MINNUM with MAX, a NaN last, and `MINMAXNUM` pairs MIN with MAXNUM, a NaN first, the two lattices that the floats' own comment names (FortressLibrary.fsi:390-392).

**I.worker.1: the four types' rows in array1, array2 and the norm** (d81113740a). array1's and array2's typecases gain an arm at each of ZZ8, ZZ16, NN8 and NN16, after RR64's (Library/FortressLibrary.fss:3060-3063, :3497-3500), and the vector norm a declaration at each, `SQRT squaredNorm(me).asRR64` as the integer types' (Library/FortressLibrary.fsi:1991-1994, .fss:3110-3113), so a vector of each is a Vector and its norm an RR64 (P-165, P-196).

**The specification** (e7ffb5d304), in the revision form, section 11 and the decision record beside this file.

## 2. The tests: failing on the base, passing after

Each goal is observable, so each test came first (P-203: each case in its family's file). Step 1's commit 5342f1f41c holds them; each was seen failing through the harness on the base's code, the worktree still at e95e207f4e with no library source edited:

| file | cases added | family |
|---|---|---|
| tests/SmallIntegerTypes.fss | R-1565: each of the four plus an RR64 is an RR64 (`aMin + r`, `bMin + r`, `r + cMax`, `dMax + r`); `SQRT` of an NN16 and of a ZZ16 an RR64; `dOne + 1.5` an RR64; `=` both ways at equal values at each of the four, false at an unequal one; and, as guards that pass on the base, `pick(bMin, dMax)` (ZZ16, NN16) and `dMax + zTwo` (NN16, ZZ32) each a ZZ32 | rung I's file of the four types; `z16 + n16` is already its `bMin + dMax` case |
| tests/SmallIntegerNotIntoRR32Refused.fss, .test | a ZZ16, a ZZ8, an NN8 and an NN16 at an RR32 binding, each refused; form RF, keyed on walk's first refusal or the checker's four errors | new: no refusal family of the number types' coercions of a value exists (the refusal files of tests/ are of numerals) |
| tests/NativeHelperShiftPowerWalk.fss | `checkedShifts`: `<<<` at the nine types, at the bounds (MIN and MAX at 0, 1 and -1 and at the width), one overflow raising at each fixed width, a count of another integer type, ZZ at 2^100 | the shifts' family |
| tests/IntegerConversionsWalk.fss | the sixteen constants, and `ZZ32_MIN` and `ZZ64_MAX` equal to the getters | the integer types' edges |
| tests/IntegerMaxNumMinNum.fss | `averages`: both averages at the bounds of each of the nine types, where the sum overflows; `floatPairs`: MINNUMMAX and MINMAXNUM at NaN on either side, at two numbers and at two NaNs, on RR64 and RR32 | MINNUM and MAXNUM, Integral's bodies beside which the averages are declared; the brief's first home for the pairs |
| tests/ArrayFactoryNumberTypes.fss | array1 and array2 at each of the four give a Vector and a Matrix; `array[\NN16\](3)` a Vector | array1's number types |
| tests/VectorNormElementTypesWalk.fss | the norm of a vector of each of the four is 5.0 | the norm at each element type |

The failing run (the expected failures echoed in the same call, before the command):

    echo "Expected failure: SmallIntegerTypes red, walk stops at ZZ8 + RR64 (aMin + r): 'Failed to find any matching overload'"
    echo "Expected failure: NativeHelperShiftPowerWalk red, refused at load: the operator <<< is not defined"
    echo "Expected failure: IntegerConversionsWalk red, refused at load: ZZ8_MIN is not defined"
    echo "Expected failure: IntegerMaxNumMinNum red, refused at load: floorAverage (and MINNUMMAX) not defined"
    echo "Expected failure: ArrayFactoryNumberTypes red, FAIL at 'array1 at ZZ8 gives a vector'"
    echo "Expected failure: VectorNormElementTypesWalk red, no matching overload of the norm at a Vector of ZZ8"
    echo "Expected: SmallIntegerNotIntoRR32Refused green on the base (a guard: walk refuses 'Type mismatch binding 3: ZZ16')"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/rung-library-small-integers-rr64-ranges/h1 \
        ProjectFortress/tests/SmallIntegerTypes.fss … SmallIntegerNotIntoRR32Refused.test

    # harness-one 2026-12-20T22:45:06Z; tree e95e207f4e; nproc=4; load 9.33 7.87 4.67; … cache empty
    FAIL: a Boolean: false =/= a Boolean: true; array1 at ZZ8 gives a vector
    Failed to find any matching overload, args = (-128: ZZ8,0.5:RR64), overload = {
        Variable ZZ8_MIN is not defined.
        Operator <<< is not defined.
        Variable floorAverage is not defined.
        Operator MINNUMMAX is not defined.
    Failed to find any matching overload, args = (__DefaultVector[\ZZ8,2\]), overload = {
     OK Saw expected refusal at load
    Tests run: 7,  Failures: 6,  Errors: 0

Each failed as echoed. Each step's tests were then run after its edit (logs step2-tests, step3a-tests, step3c-tests, step4-tests, step5-tests: `OK (2 tests)`, `OK (2 tests)`, `OK (1 test)`, `OK (1 test)`, `OK (2 tests)`). The passing run, the last after the last change of code (d81113740a; e7ffb5d304 adds only text), with the team's AverageTest beside them:

    explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/rung-library-small-integers-rr64-ranges/h4 \
        ProjectFortress/tests/SmallIntegerTypes.fss ProjectFortress/tests/NativeHelperShiftPowerWalk.fss \
        ProjectFortress/tests/IntegerConversionsWalk.fss ProjectFortress/tests/IntegerMaxNumMinNum.fss \
        ProjectFortress/tests/ArrayFactoryNumberTypes.fss ProjectFortress/tests/VectorNormElementTypesWalk.fss \
        ProjectFortress/tests/SmallIntegerNotIntoRR32Refused.fss ProjectFortress/tests/SmallIntegerNotIntoRR32Refused.test \
        ProjectFortress/library_tests/AverageTest.fss

    # harness-one 2026-12-20T23:30:45Z; tree e7ffb5d304; nproc=4; load 22.18 20.88 19.53; … cache empty
     OK Saw expected refusal at load
    OK (8 tests)

So the team's `library_tests/AverageTest.fss` runs as written under walk on the one library: its `floorAverage`, `ceilingAverage` and eight constants keep the team's meaning there, at its 32 fixed cases and 1,000 random pairs of four types.

The refusal file's two keys were read from each path on the base: walk, `bin/fortress tests/SmallIntegerNotIntoRR32Refused.fss` on the one-binding form, 'Type mismatch binding 3: ZZ16 (type ZZ16) to x (type RR32)'; the checker, `FORTRESS_LIBRARY=one bin/fortress compile` on the four-binding form, four lines 'Right-hand side has type ZZ16, but declared type is RR32.' (and ZZ8, NN8, NN16) and 'File SmallIntegerNotIntoRR32Refused.fss has 4 errors.' The file asserts the absence of an RR32 edge, a guard: it passes on the base and after, and turns red if a rung adds one.

## 3. Where the fix belongs, and the precedent

Every change is library code: a coercion, an `=`, an operator, a function, a constant, a typecase arm, each declared where its family is declared, and the native helpers that four new bindings name. The map's row for coercion declarations (explorations/coordinator/map/spec-to-implementation.md:288) names no special code for a library type's coercion: the checker's CoercionOracle and walk's coercion lookup read the declarations, so a coercion added to RR64 reaches both paths with no edit of either (the research's section 6: "Checker, walk, code generator: none"). The library's own way, by family:

- the coercions into RR64: `coerce(x: ZZ32) = x.asRR64` (FortressLibrary.fss:388 at the base), one of the two value coercions RR64 declared (ZZ32, RR32); the four follow it;
- `=` across two types: F-324's pattern, `do c: RR64 = b; (self = c) end` on the wider side and `do c: RR64 = self; (c = b) end` on the narrower, as RR64's and ZZ32's `=` are written (FortressLibrary.fss, RR64's `=` at ZZ32 and ZZ32's at RR64); 8 such lines added;
- `<<<`: LSHIFT's pair of declarations on each type, the helper bound at a ZZ32 count and a count of any type taken through the type's count function (FortressLibrary.fss:993-995 at the base, and its siblings at ZZ64, NN64, ZZ, NN32 and the four), 9 pairs, and Integral's abstract declaration beside LSHIFT's (FortressLibrary.fsi:512 at the base);
- the averages: Integral's own bodies, `MINNUM`, `MAXNUM`, `odd` and `even` (FortressLibrary.fss:781-784 at the base), functional, one body for all nine types, as the harvest's probe P1 wrote them;
- the constants: the library's top-level constants, as `Constants`' `pi` (Library/Constants.fss:15) and the prelude's eight (Library/CompilerLibrary.fss:643-650), in the default-imported FortressLibrary;
- the floats' pairs: RR64's and RR32's `MINMAX` and `MINNUM` beside them, the prelude's bodies;
- the vectors: array1's, array2's and the norm's eight rows at the base (FortressLibrary.fss:3005-3016, :3434-3445, :3053-3060), 12 rows added.

No precedent repaired the same defect in the same file: R-1565 is the first coercion into RR64 since ZZ32's. The prelude (ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss) is not edited (P-37: its designs are carried, its text left until the deletion).

Ways the language and the library offer, weighed per piece (the decisions, section 8): for R-1565, a coercion in RR64 (taken) or none with `x.asRR64` written (the state before, against P-74 read anew); for `<<<`, the glyph (taken, fork X36) or `shift` at the fixed widths (fork X36's way not taken); for the averages, one body in Integral (taken), nine bodies, or generic top-level functions (P1's form); for the constants, top-level constants (taken) or getters on each type (the six missing getters, left: section 8).

## 4. What the specification settles

- The coercions into RR64: P-74 read anew, the research's section 6, and `Specification/basic/conversions-coercions.tex`, "Principles of Coercion" (the automatic conversion of integer values to floating-point values, which the revival names type by type); the Working Draft's general sentence gives no type (the sources check of 2026-12-19, cited by fork X26). Nothing in the team's text gives an integer type a coercion into RR32.
- `<<<`: the specification's `shift` (`basic-integers.tex`, the entry of `shift`) gives ⌊x·2^k⌋, which the checked shift computes at a fixed width under P-73's raising rule; the operators appendix gives the glyph only as a chaining comparison (fork X36 decides the reading).
- The averages, the constants and the floats' pairs: the specification names none; each is the team's later design (the harvest, sections 4.3, 5.3 and 6.3), carried under P-37.
- The vectors: P-165's norm at each number type and P-196; the specification's "Array Expressions" makes an array of numbers a vector.

## 5. Old code against new

- Each test above on the base's code, through the harness, and after (section 2).
- tests/SmallIntegerNotIntoRR32Refused.fss on the base: walk 'Type mismatch binding 3: ZZ16 (type ZZ16) to x (type RR32)'; the checker with FORTRESS_LIBRARY=one, 4 errors; after: the same refusal through the harness, 'OK Saw expected refusal at load', and the checker's four errors (section 9).
- The count stage on the base build and on the change, in one session (section 6).

## 8. Decisions

1. **The four coercions as the research's section 6 gives them, and `=` by F-324's pattern.** Ways not taken: the eight float edges (W1) or none (W4), each against P-74 as read anew (fork X26, its ways); a coercion from NN32 too, P-75 withdrawn. Evidence: the research's section 6 and its Fable read's section 3.3.
2. **`NUMBER_CONVERSIONS` left alone.** The table converts a numeral coercion's number into its type; the four coercions are library code (`x.asRR64`) and convert no numeral, so it needs no row; CodeGen.java is K3's and C6's in this run. Way not taken: a row for each of the four, which no compiled run needs (the count and the compiled runs, sections 6 and 9).
3. **`<<<` under the glyph, with the operators appendix told (fork X36).** Way not taken: `shift` at the eight fixed widths. Evidence: the team's ShiftTest (50 lines) and IntSemanticsRungB (two) write the glyph; fork X36.
4. **Each type's `<<<` at an AnyIntegral count through the count function its LSHIFT already calls; ZZ64 and NN64 through `shiftCount32`, not `shiftCount64`.** Their checked helpers take an int count (`longShift(long, int)`, `unsignedLongShift(long, int)`, nativeHelpers/simpleLongArith.java:354, simpleUnsignedLongArith.java:226), and a count clamped to ±(2^31−1) is beyond every width, where the checked shift raises or gives the sign, as an unclamped count would; the harvest asks the count clamped into a ZZ32 (section 3.7). Ways not taken: `shiftCount64` and a ZZ64-count binding, which would need a new helper per 64-bit type; a count rule of the checked shift's own, which the drift check calls a finding.
5. **The small types' checked shift in one new function, `SmallIntegers.shift`, with one line per type.** Rung I's decision 2 (one computing class over the four ranges). Ways not taken: four copies of the algorithm; `intShift` with a range check after it, which would raise only at 32 bits for a count of 16 to 31 on a 16-bit value whose int shift loses no bit but leaves the range: `fit` after the long shift raises at the type's range, which `intShift` does not know.
6. **The averages as one body each in Integral.** The harvest's section 4.5 (probe P1) and 4.6. Ways not taken: a body per type, as the prelude; generic top-level functions, P1's form, which would not be Integral's methods and would not reserve the names as the prelude's do.
7. **The sixteen constants in FortressLibrary after the aliases, in the prelude's hex form; the getters `minimum` and `maximum` kept on ZZ32 and ZZ64, and none added on the six other types.** The harvest's section 6.6 leaves the six types' getters to the planner as optional, and the brief carries the constants with "the getters kept"; adding twelve getters would widen the step. Ways not taken: decimal values; a component of their own, which AverageTest would have to import.
8. **The pairs as the prelude's bodies, on RR64 and RR32.** The harvest's section 5.5. Way not taken: `(a MINNUM b, a MAX b)`, which gives the same pairs by the lattice's definition but is not the prelude's text.
9. **The four types' vector rows after RR64's arm**, as rung I put the four last in each typecase over the integer types (`shiftCount32`, `powerCount32`). Way not taken: rows in width order, which reorders the eight existing arms.
10. **The test homes** (section 2's table): R-1565 in SmallIntegerTypes; `<<<` in the shifts' family; the constants in IntegerConversionsWalk, the edges of each integer type; the averages and the pairs in IntegerMaxNumMinNum, the family of Integral's MINNUM and MAXNUM and the brief's first home for the pairs; the vectors in ArrayFactoryNumberTypes and VectorNormElementTypesWalk. The RR32 refusal in a new file: the refusal files of tests/ hold numerals, not values, and a refusal at load needs its own program. Ways not taken: the averages and constants in SmallIntegerTypes (the harvest's first suggestion), which is the four types' file, not the nine's; the pairs in the team's realArith.fss and testRR32.fss, which the revival does not extend.
11. **The specification's sentences on the four types in two new Appendix I entries placed after "Shifts and narrowing on the integer types"**, `revival-small-integers` and `revival-checked-shift`, apart from D4's place before "Passages not yet revised". Way not taken: one entry for both, which would mix the four types' text with the carried designs.
12. **`big`'s sentence and the five methods' sentence of basic-integers.tex say that the types of 8 and 16 bits declare none of the low-bits methods**, since review-queue item 677 is open (rung I's decision 6). Way not taken: leaving "any integer type", which the library contradicts.

No decision of the curator is read anew here; each choice is within P-74 as read on 2026-12-20, the harvest's carries, P-196, P-202 and fork X36.

