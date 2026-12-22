# Rung I2: the 8- and 16-bit types into RR64, the checked shift, the averages, the bounds, the floats' pairs and the four types' vectors (climb batch 42d)

- problem: R-1565, `z16 + r` for `z16: ZZ16`, `r: RR64` refused on both paths, 'Failed to find any matching overload, args = (-128: ZZ8,0.5:RR64)' (explorations/fortress-gap-ledger.md:333); and the prelude harvest's carried designs, items 663 to 666 (explorations/reviews/harvest-items-2026-12-20.md:135)
- spec: Specification/basic/conversions-coercions.tex:56 ("Principles of Coercion", the automatic conversion into RR64); Specification/basic-lib/basic-integers.tex:762 (`shift`, of which `<<<` is the fixed-width form)
- precedent: RR64's `coerce(x: ZZ32) = x.asRR64` and `opr =(self, b:ZZ32)`, Library/FortressLibrary.fss:388 and Library/FortressLibrary.fsi:325 at the base; ZZ32's `opr =(self, b:RR64)`, Library/FortressLibrary.fsi:635; LSHIFT's pair of declarations, Library/FortressLibrary.fss:993-995 at the base; Integral's bodies `MINNUM` and `odd`, Library/FortressLibrary.fss:781-783 at the base; the prelude's constants, Library/CompilerLibrary.fss:643-650, and pairs, ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:915-916; array1's rows, Library/FortressLibrary.fss:3005-3016 at the base
- deviation: ZZ64's and NN64's `<<<` at an AnyIntegral count go through `shiftCount32`, where their LSHIFT goes through `shiftCount64`, since the checked helpers `longShift` and `unsignedLongShift` take an int count (Library/FortressLibrary.fss:1158, :1291)
- deviation: the averages are one body each in Integral (Library/FortressLibrary.fss:797-798), where the prelude declares them on each of five types (ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:571-574)
- deviation: the four small types' checked shift computes in one new function, SmallIntegers.shift (ProjectFortress/src/com/sun/fortress/nativeHelpers/SmallIntegers.java:78), where each 32- and 64-bit helper computes in its own body (nativeHelpers/simpleIntArith.java:380)
- historical: Library/FortressLibrary.fsi, Library/FortressLibrary.fss, ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi, ProjectFortress/LibraryBuiltin/FortressBuiltin.fss, Specification/basic/conversions-coercions.tex, Specification/basic-lib/numbers.tex, Specification/basic-lib/basic-integers.tex, Specification/appendices/operators.tex, Specification/appendices/future.tex, Specification/appendices/changes.tex, ProjectFortress/tests/IntegerMaxNumMinNum.fss (the revival's), ProjectFortress/tests/ArrayFactoryNumberTypes.fss (the revival's); of the original 2012 tree: the four library files and the specification files

Two launches worked this rung. Commits on wip/rung-library-small-integers-rr64-ranges, from the base e95e207f4e: 5342f1f41c (step 1, the tests), d39556f460 (step 2, R-1565), ee653af8f0 (step 3, `<<<`), b063d2e7a9 (step 3, the averages), a8bf2b05b0 (step 3, the constants), 644f13fcd6 (step 4, the floats' pairs), d81113740a (step 5, the vectors), e7ffb5d304 (step 6, the specification), 97e7d92a28 (a first draft of this report and record.md), and the second launch's commit of the gate's list, this report and record.md. The first launch made every commit to 97e7d92a28 and ran the tests, the count stage on the base build and on the change, and the specification's build; its session was stopped at about 00:55 UTC on 2026-12-21 and the machine restarted, with sections 10 to 13 of this report uncommitted, the distance stage twice killed at the memory limit (rc=137, at a load of about 20, eight agents at once), the compiled suite's one library killed so too, `ant testOneLibrary` cut off by the restart, and the demo driver not started. The second launch took over at 97e7d92a28, read the first one's logs and transcript (the failing run's expected failures echoed in the call that ran it, 22:45:06Z, before any library source was edited), changed no code, ran those four again on the final code, and wrote sections 6, 7, 9 and 14; the count stage's runs, whose logs were whole, it did not run again.

**The skeptic's commits after 2e96b6f9b0** (SKEPTIC.md): 80eeaba81f, the floats' pairs as MINNUM with MAX and MIN with MAXNUM; 9724318cba, the averages declared on each integer type; e38bd60860, a test's comment lines; df9dae16cd, sentences of the specification; and the corrections of this report and record.md. This report's line numbers are those of 2e96b6f9b0, and its stage tables (section 6) those of d81113740a.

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

**Item 664's carry: `floorAverage` and `ceilingAverage`** (b063d2e7a9). One body each in Integral, functional as the prelude's (Library/FortressLibrary.fsi:542-545, .fss:797-798), and since the skeptic's 9724318cba a declaration on each of the nine types too, without which a call over two integer types, or with a numeral first, is refused or runs at another type: `(self BITAND other) + ((self BITXOR other) RSHIFT 1)` and `(self BITOR other) - ((self BITXOR other) RSHIFT 1)`, which lie between the two arguments and so never overflow; RSHIFT is arithmetic on the signed types and logical on the unsigned ones, so each is the floor and the ceiling of the mean at all nine types (the harvest, section 4.5, probe P1).

**Item 666's carry: the sixteen constants** (a8bf2b05b0). `ZZ8_MIN` to `NN64_MAX` after the double-struck aliases (Library/FortressLibrary.fsi:900-916, .fss:1463-1479), written as the prelude writes its eight (Library/CompilerLibrary.fss:643-650), hex with the minimum as `-7F…_16 - 1`; the getters `minimum` and `maximum` of ZZ32 and ZZ64 kept (the harvest, section 6.6).

**Item 665's carry: `MINNUMMAX` and `MINMAXNUM`** (644f13fcd6). On RR64 (Library/FortressLibrary.fsi:395-398, .fss:587-590) and RR32 (ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:121-124, .fss:230-233), at 2e96b6f9b0 each the prelude's body over `<=` and `isNaN` (ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:915-916), which leaves 0.0 before -0.0, and since the skeptic's 80eeaba81f `(self MINNUM b, self MAX b)` and `(self MIN b, self MAXNUM b)`: `MINNUMMAX` pairs MINNUM with MAX, a NaN last, and `MINMAXNUM` pairs MIN with MAXNUM, a NaN first, the two lattices that the floats' own comment names (FortressLibrary.fsi:390-392).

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
- The team's `library_tests/AverageTest.fss` on the one library: under walk through the harness (section 2), and compiled (section 9); on the base it names `floorAverage`, `ceilingAverage` and `ZZ32_MIN`, which the one library did not declare.
- The base's compiled checker on `tests/SmallIntegerTypes.fss` with its new cases (`FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base42d <tree>/tmp/…/old-caches-one compile tests/SmallIntegerTypes.fss`) did not finish within the brief's 120 s limit from an empty caches folder (rc=124), and was not run again; the walk failure of section 2 is the test's failing run, and R-1565 names walk.

## 6. The stages and the checker's timing

Both stages ran on the code of d81113740a, the last commit of code; e7ffb5d304 and the commits after it change only text under `Specification/` and `explorations/` (and the gate's list), so no change of code followed either stage's start.

**The count, with the checker's timing** (compiler.md, "The checker's time", step 2). The first launch ran `explorations/coordinator/tools/checker-count/run.sh` under `time`, on the base build in a call set up for it (`/home/user/fortress-base42d`, e95e207f4e) and on the change in a call set up for this tree, in one session:

    cd <tree-or-base-build> && export W=<this tree> N=base|change ; mkdir -p $W/tmp/count
    time explorations/coordinator/tools/checker-count/run.sh $W/tmp/count/$N.txt $W/tmp/count/$N

| run | commit | started (UTC, 2026-12-20) | load at start | real | user | table |
|---|---|---|---|---|---|---|
| base, first try | e95e207f4e | 22:46 | 12.6 | 389 s, then killed at the memory limit (rc=137) | | none |
| base | e95e207f4e | 23:18 | 16.6 | 452 s (`real 7m32.174s`) | 267 s (`user 4m27.133s`) | `#total 0`, `#locations 0`, `#crash none` |
| change | d81113740a | 23:08 | 25.0 | 591 s (`real 9m50.930s`) | 296 s (`user 4m55.595s`) | `#total 0`, `#locations 0`, `#crash none` |

- The two tables are equal: `diff tmp/count/base2.txt tmp/count/change.txt` prints nothing. The change's table also equals the last gate's: `diff explorations/compile-ladder/climb-batch-42c/gate/checker-count.txt tmp/count/change.txt` prints nothing; every one of the fourteen apis and the component FortressLibrary has 0 errors.
- The two `run.txt` files are equal after each run's tree path is replaced by `TREE`: `diff` of the two normalized files prints nothing, 34 lines each.
- So the checker accepts every declaration and binding the rung adds, and the four coercions make no call of FortressLibrary or of its apis ambiguous (the checker reports an ambiguous call in the type check, before the overloading check).
- The timing: the change took 1.31 times the base's real time and 1.11 times its user time, the two runs ten minutes apart under loads of 16 to 25 from eight agents at once; no slowdown of several times. Seen, not analysed (compiler.md).
- The second pass: none. This rung changes no code of the checker; compiler.md's steps 3 to 5 make a changed checker faster and have nothing here to act on, and the brief asks of this rung the checker's smoke timing "and nothing more". `change`'s results stand where `pass`'s would.

**The distance**, run by the second launch on the final code (head 97e7d92a28, code d81113740a), with the brief's command, started 02:02:28 UTC on 2026-12-21 at load 0.26, beside `ant testOneLibrary` and the demo driver:

    #total	0
    #crash	none
    #seconds	540	FortressLibrary 318
    #shadow	every shadow edit matched the tracked sources

`explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42c/gate/distance.txt <this table>` prints `DISTANCE SAME   0`. `dist-post/errors.tsv` holds its header only, as does `explorations/compile-ladder/gate/distance-sites.tsv`: no site moved. The first launch's two tries (23:25 and 23:45 on 2026-12-20) ended rc=137 at the memory limit with no table.

## 7. The whole suites and the demos

- `ant testOneLibrary`, which tests-running.md asks after an edit of one of the fourteen components that `OneLibraryComponents.test` compiles (FortressBuiltin and FortressLibrary here), once on the final code (head 97e7d92a28, code d81113740a), started 02:02:32 UTC on 2026-12-21:

      [junit] Tests run: 892, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 2,487.702 sec
      BUILD SUCCESSFUL
      Total time: 41 minutes 46 seconds

  Its `OneLibraryComponents.test` compiled FortressBuiltin and FortressLibrary with the new declarations and bindings (`compile …/LibraryBuiltin/FortressBuiltin  OK`). The first launch's run of 00:02 was cut off by the machine's restart and is not counted.
- `ant testQuick` and `ant testSystem`: not run. The brief asks a whole suite for an edit of the Java or Scala of the checker, of walk or of a phase that both paths share; the rung's Java adds four public methods and one function to native helper classes (`nativeHelpers/SmallIntegers.java:78-83`, one line in each of `simpleByteArith`, `simpleShortArith`, `simpleUnsignedByteArith`, `simpleUnsignedShortArith`), changes no existing method, and only the four new `<<<` bindings call them (`grep -rn 'byteShift\|shortShift\|unsignedByteShift\|unsignedShortShift' ProjectFortress/src Library ProjectFortress/LibraryBuiltin`: `FortressBuiltin.fss:514`, `:637`, `:759`, `:881` and the declarations). The rung's own tests run them on both paths: under walk (section 2) and compiled on the one library (section 9). An edit of either library otherwise asks only the rung's own tests (tests-running.md, "When to run a whole suite").
- The demos (tests-running.md, "Outside the gate": the change edits the interpreter's library and native helper classes it binds), `bash tmp/run-demos.sh tmp/…/demos` once on the final code: `demos: 52 run, 51 reached their end`. The one that stopped is `Generator2Demo`, 'IntegerOverflow' at `Library/FortressLibrary.fss:4027`, ProdReduction's `join`, after the Array's tails lines: R-986, the demo's random data overflowing `PROD`, its workaround a run again. Run again alone, with the driver's 600 s limit (`cd ProjectFortress/demos && time timeout -k 15 600 ../../bin/fortress Generator2Demo.fss < /dev/null`), it reached its end: exit 0, no "fail" in its output, `real 8m20.250s`. So the 52 demos reach their end on the change, as F-283 states.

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

## 9. The compiled path

The interpreter's suite on the compiled path (brief, step 10). The list, under `tmp/…/suite-list2.tsv`: the two listed programs that the rung extends, `tests/SmallIntegerTypes.fss` and `tests/VectorNormElementTypesWalk.fss`, under the one library as the gate's list holds them, and the five programs of `ProjectFortress/tests/` that the list does not hold and that the change can make pass, each under both libraries. `explorations/coordinator/tools/suite-compiled/run.sh <list> - tmp/…/suite tmp/…/suite-out`, once on the final code (head 97e7d92a28, code d81113740a), its one library built by `OneLibraryComponents.test` in its own caches; `suite-out/verdicts.tsv`:

| program | library | verdict | reason |
|---|---|---|---|
| tests/SmallIntegerTypes.fss | one | PASS | listed; its R-1565 cases run compiled |
| tests/VectorNormElementTypesWalk.fss | one | PASS | listed; the norm at the four types runs compiled |
| tests/SmallIntegerNotIntoRR32Refused.fss | one | PASS | refused at compile as its .test names (the checker's four errors) |
| tests/SmallIntegerNotIntoRR32Refused.fss | prelude | FAIL | 'ZZ16 is undefined.': the prelude declares none of the four types |
| tests/NativeHelperShiftPowerWalk.fss | one | FAIL | 5 errors, each on a line older than the rung: `:32`, the `else => v.asString` arm (R-1293); `:105`, `:114`, `:171`, `:172`, an 'Ambiguous coercion in call to operator LSHIFT' or `RSHIFT` between ZZ64's or NN64's and ZZ's at a numeral count (R-1277) |
| tests/IntegerConversionsWalk.fss | one | FAIL | 1 error, `:16`, the `else => v.asString` arm (R-1293) |
| tests/IntegerMaxNumMinNum.fss | one | FAIL | 1 error, `:20`, the same arm (R-1293) |
| tests/ArrayFactoryNumberTypes.fss | one | FAIL | 1 error, `:40`, `b DOT b` of two `Array1[\ZZ32,0,2\]`, the factory's declared type, which no `DOT` takes (a line of 2026-10-14; NEW-I2-1) |
| the last four | prelude | FAIL | 17, 30, 15 and 33 errors; each failed under the prelude before the rung too (`programs.tsv:584`, `:450`, `:452`, `:98`) |

The lines of each error, by `git blame`: `NativeHelperShiftPowerWalk.fss` 0122a399ad1 (2026-11-07), `IntegerConversionsWalk.fss` 45868b11371, `IntegerMaxNumMinNum.fss` 9d2e4c85631, `ArrayFactoryNumberTypes.fss` a0f839ad7e2; the checker reports every type error of a file in its first stage, so none of the rung's new cases holds a type error on the one library. Each of the four failed so before the rung, at its type check (`explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv:99`, `:451`, `:453`, `:585`). The two listed programs that the rung extends pass, so the gate's step 7 keeps them; `tests/SmallIntegerNotIntoRR32Refused.fss` joins the gate's list under `one` (`explorations/compile-ladder/gate/suite-compiled.tsv`), in this commit. No listed program leaves the list.

The team's `library_tests/AverageTest.fss` compiled and run on the one library, against a copy of the onelibrary track's caches that `ant testOneLibrary` filled (`FORTRESS_LIBRARY=one FORTRESS_CACHES=<copy> ../bin/fortress compile library_tests/AverageTest.fss`, then `run AverageTest`): `compile rc=0`, `run rc=0`, its output `PASS`. So the carried names keep the team's meaning on both paths of the one library. `library_tests/Integer.test`, which runs it under the prelude with ShiftTest and ShiftTest2, is unchanged (the brief).

## 10. Defects and their homes

- R-1565, the four types' coercions into RR64 missing: home 1, repaired, its assertions in `tests/SmallIntegerTypes.fss` (seen failing on the base, 'Failed to find any matching overload, args = (-128: ZZ8,0.5:RR64)'). The gather closes the row with that test.
- The carried designs' absence (`<<<`, the averages, the constants, the pairs) and the four types' plain-array vectors: home 1, each repaired with its plain test (section 2). Neither had a row: the harvest's items and rung I's settled fix I.worker.1 held them.
- Seen in the runs of sections 7 and 9, each older than the rung and not of its section (P-180; fork X3):
  - `Generator2Demo`'s stop, 'IntegerOverflow' at `PROD`'s join on its random data, in the demo driver's run and not in the run again: R-986 holds it (home 3, a row with no reproducer, since no gated test can pass while it shows); no note, since the row already records stops at a suffix.
  - The compiled checker's errors on four of the rung's family files under the one library: the `else => v.asString` arm, R-1293; `LSHIFT` and `RSHIFT` of a ZZ64 or an NN64 by a numeral, 'Ambiguous coercion' between the type's operator and ZZ's, R-1277 (its claim's own case, `widen(1) LSHIFT 40`, at another receiver); and `b DOT b` over `array1`'s result at `tests/ArrayFactoryNumberTypes.fss:40`, ill-typed under the static rules as R-1276's `two DOT two` is, held by no row: a new row, NEW-I2-1 (record.md), home 3 with the test itself as its reproducer, as R-1276's is.
- No other defect was measured. Read in the code, no run shows it: `shiftCount32` (Library/FortressLibrary.fss, before ZZ32) and `countNN32` (ProjectFortress/LibraryBuiltin/FortressBuiltin.fss, before NN32) are one count rule written twice, a typecase of nine arms each; the rung adds callers to both (section 12).

## 11. Sentences of the specification made false

Edited by the rung, before and after (decision-record.md, section 2): `Specification/basic/conversions-coercions.tex:64-68` and its box `:81-82`; `Specification/basic-lib/numbers.tex:27-29`, `:41`, `:43`, `:47`; `Specification/basic-lib/basic-integers.tex:19-31`, `:39-41`, `:46-49`, `:59` (`big` of "any integer type"), `:65-71`, `:78-80`; `Specification/appendices/future.tex:270-274`; Appendix I's "Integers in floating-point expressions" (`changes.tex:1154-1178` at the base); new: the entries of `<<<`, the averages and the constants after `shift` in basic-integers.tex, the box after the less-than operators in `appendices/operators.tex`, and the Appendix I entries `revival-small-integers` and `revival-checked-shift` after "Shifts and narrowing on the integer types". `basic-integers.tex:64` stays true and unchanged: it speaks of `signed` and `unsigned`, which the four do not declare. `numbers.tex:45` and `:58-62` stay true (RR32 from the numerals only; the explicit conversions into RR64 from ZZ, ZZ64, NN64, NN32 and QQ).

Made false by this rung or by rung I and corrected by the skeptic (df9dae16cd): `Specification/basic/expressions/literals.tex:181` and `:206`, with a box; in `Specification/appendices/changes.tex` the norm's and the factory's sentences (`:3105`, `:3202`), the Effects of `revival-shifts` (`:1889`), of `revival-int-conversions` (`:5574`) and of `revival-asfloat` ("at all eight types", "fourteen coercions between number types", "eleven coercions from the two numeral types", which the lists below miss: twelve, forty-one and fifteen); and this rung's own "which converts only by a getter" of the 8- and 16-bit types, which coerce too (`basic-integers.tex:90`). Left as they are: the sentences below that state what an earlier revision changed (`changes.tex:588-590`, `:811`, `:917`, `:4155`, `:5530-5533`, `:6044`, a quotation, and `numbers.tex:257`), since the entries `revival-int-float` and `revival-small-integers` state what joined after it, as `:585`'s "seven number types" already stands beside `revival-rr32`.

As the worker listed them, made false by this rung:
- `Specification/appendices/changes.tex:590`, the Change of `revival-numbers`: "\EXP{\mathbb{R}64} from \EXP{\mathbb{Z}32} and from integer numerals" → "from \EXP{\mathbb{Z}32}, \EXP{\mathbb{Z}16}, \EXP{\mathbb{Z}8}, \EXP{\mathbb{N}16} and \EXP{\mathbb{N}8} and from integer numerals".
- `changes.tex:3105`, the Change of `revival-asfloat`: "the vector norm at each of the eight number types" → "twelve".
- `changes.tex:3202`, the factory's box in the entry on overloading with static parameters: "one of the eight number types" → "twelve".
- `changes.tex:5530-5533` and `:5579`, the Change and the Effect of `revival-int-conversions`: "of each of the five integer types", "of the four fixed-size types" → nine and eight, with the getters `asZZ8`, `asZZ16`, `asNN8`, `asNN16` and the four new `bitsAs…` getters (rung I's section 11 named `:5382` before Appendix I grew).

Made false by rung I and still false, outside the brief's list (the gather corrects them): `Specification/basic/expressions/literals.tex:181` ("each of the eight number types" → "twelve") and `:206` ("exact into the five integer types" → "nine"); `changes.tex:588-590` ("ℤ from the four fixed-size types; ℚ from the five integer types" → eight, nine); `changes.tex:811`, `:917`, `:4155`, `:6044` (five and four); `changes.tex:1889`, the Effect of `revival-shifts`, "the interpreter on all five types" → nine; `numbers.tex:257`, the box on ℚ, "The coercions from the five integer types are new" → nine. `numbers.tex:74` and the box `revival-asfloat` there ("each of the eight number types") state the decisions of their dates and stay true as history.

`grep -rn '~1565' Specification --include=*.tex` prints nothing: no sentence names the row.

## 12. The drift check's places

The decision sites that the diff adds or widens, of the five kinds:

- a dispatch arm, or the declaration that a call runs: RR64's four coercions and eight `=` declarations (a coercion is chosen by the checker's CoercionOracle and walk's coercion lookup, which read declarations: no site of the implementation is added); `<<<`'s 19 declarations; Integral's two averages; the four rows in each of array1's and array2's typecases and the four norm declarations. Each is a row of an existing family, in the place where the family is declared.
- the code that a `builtinPrimitive` binding is compiled to: the nine `<<<` bindings, four of them on the team's checked helpers and four on the new ones; each is rewritten by the same general rewrite as LSHIFT's (`compiler/BuiltinPrimitiveRewriter.java`), with the transfer helpers of NN32, NN64 and the four small types read from the existing table; no binding is special-cased. The compiled path compiles them: `OneLibraryComponents.test` compiles FortressBuiltin and FortressLibrary (section 9), and the count checks FortressLibrary's bindings against their Java signatures (section 6).
- a value's representation, a mangled name, a rewrite of the class loader: none.

The searches, for each thing these sites decide:
- a shift's count rule: the checked shift at an AnyIntegral count goes through `shiftCount32` (Library/FortressLibrary.fss) or `countNN32` (ProjectFortress/LibraryBuiltin/FortressBuiltin.fss), the functions that LSHIFT and RSHIFT already call; no width has a count rule of its own. The two functions are one rule written twice, nine identical arms (`grep -n 'c:ZZ64 => narrow((c MAX (-2147483647)) MIN 2147483647)'` finds both); the copy is older than the rung (NN32's in FortressBuiltin, whose types FortressLibrary uses, beside FortressLibrary's private one). A finding whose move edits a declaration outside the section: one count function exported from FortressBuiltin and called by FortressLibrary, for the batch after (forCurator, a settled fix).
- the checked shift's arithmetic: `intShift`, `longShift`, `unsignedIntShift`, `unsignedLongShift` (the team's, one per width) and `SmallIntegers.shift` (the four small widths); each width's range is its helper class's `MIN` and `MAX`, as rung I's helpers read them; walk and the checker decide nothing of it.
- a coercion into RR32, or from NN32 into RR64: none in either library (`awk '/^value object RR32/,/^end/' FortressBuiltin.fsi | grep coerce`: the two numeral coercions only; RR64's coercions: ZZ32, the four, RR32 and the numerals) and none in a test's expectation (`tests/SmallIntegerNotIntoRR32Refused.fss` asserts the refusal).
- `<<`, `>>` or `IntegerDomainError` in the one library: none (`grep -n 'opr <<(\|opr >>(\|opr >>>(\|IntegerDomainError' Library/*.fs? ProjectFortress/LibraryBuiltin/FortressBuiltin.fs?` prints nothing outside the compiler's files).
- the averages' and the constants' names: declared once each (`grep -rlw` over both test corpora, the library, the src tree and the model program's sources: only the prelude, AverageTest, the rung's tests, and Java constants of the same spelling in `interpreter/evaluator/values/Numerals.java`, which are no Fortress names).

## 13. Open rows citing the edited files, and why each stays

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` for each edited file: FortressLibrary.fsi 53, .fss 64, FortressBuiltin.fsi 9, .fss 9, the five helper classes 0, conversions-coercions.tex 19, numbers.tex 5, basic-integers.tex 15, operators.tex 5, future.tex 0, changes.tex 6, SmallIntegerTypes.fss 1 (R-1565, this rung's), IntegerMaxNumMinNum.fss 1 (R-1293, the `else => v.asString` arm of seventeen programs, kept as written), the other test files 0. None but R-1565 is this section's (P-180; fork X3: a rung fixes no row beyond its section's); each concerns another feature of the file, among them R-524 (NN32's compiled `^`), R-1559 and R-1600 (V's `Comparison` and `asDebugString`), R-928 (a program's `JavaBufferedWriter`), R-1540 (FortressBuiltin's compiled classes). R-453 (the prelude's range generators split at `lo+hi`) and R-381 and R-383 (the prelude's shifts) close with the prelude's deletion; R-453 gains a note (record.md).

## 14. Points to report

Each is reversible and none holds the push: no step was taken that cannot be undone or that acts against a decision on record.

1. **Each test, failing on the base and passing after, on each path; AverageTest on the one library.** Section 2 (walk: the base run of 22:45:06Z on e95e207f4e, `Tests run: 7,  Failures: 6`, the expected failures echoed in the same call; the last run on the final code, `OK (8 tests)` with AverageTest) and section 9 (compiled on the one library: SmallIntegerTypes, VectorNormElementTypesWalk and the RR32 refusal PASS; the four programs that failed compiled before the rung still fail on lines older than it; AverageTest compiled `PASS`). Not seen: the base's compiled checker on SmallIntegerTypes's new cases (section 5).
2. **Each declaration as made.** Section 1, by file and member: RR64's four coercions (`Library/FortressLibrary.fsi:296-301`, `.fss:388-392`) and eight `=` (`.fsi:330-333`; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:223`, `:294`, `:365`, `:436`); `<<<` in Integral (`FortressLibrary.fsi:526`) and on the nine types (its table), with the helpers it binds, four new (`nativeHelpers/SmallIntegers.java:78-83`, bound at `FortressBuiltin.fss:514`, `:637`, `:759`, `:881`) and four of the team's; the averages (`FortressLibrary.fsi:542-545`, `.fss:797-798`); the sixteen constants (`.fsi:900-916`, `.fss:1463-1479`); the floats' pairs (`.fsi:395-398`, `.fss:587-590`; `FortressBuiltin.fsi:121-124`); the rows of array1 (`.fss:3060-3063`), array2 (`.fss:3497-3500`) and the norm (`.fsi:1991-1994`, `.fss:3110-3113`).
3. **Each sentence of the specification as revised, with its Appendix I entries, and those the change makes false.** Section 11 and `decision-record.md` beside this file.
4. **The count's and the distance's tables; each ambiguity that the four coercions make.** Section 6: both `#total 0`, equal to the last gate's; no ambiguity, in the library (the count and the distance) or in the one library's track (`ant testOneLibrary`, 892 tests, 0 failures, section 7). The compiled errors of section 9 at `LSHIFT` and `RSHIFT` are ambiguities between ZZ64's or NN64's operator and ZZ's at a numeral count, on lines older than the rung, and involve no float.
5. **The checker's timing.** Section 6: base 452 s, change 591 s (user 267 s and 296 s), tables equal, `run.txt` files equal, no second pass (no checker code changed).
6. **The drift check's places.** Section 12.
7. **Each open row that cites a file the rung edited, beyond its section's, and why it stays.** Section 13.

## 15. Items left open

- Settled fix, for the batch after: one count function for a shift's count of any integer type. `shiftCount32` (`Library/FortressLibrary.fss:845`) and `countNN32` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:238`) are one rule written twice, nine identical arms (`:848` and `:241`); the rung adds callers to both and edits neither, since merging them moves a declaration between the two components, outside this section. Settled by the skill's consolidation rule (one place, its copies deleted).
- Settled fix, for the gather: the sentences of section 11 that this rung or rung I makes false outside the brief's list (`Specification/appendices/changes.tex:590`, `:3105`, `:3202`, `:5530-5533`, `:5579`; `Specification/basic/expressions/literals.tex:181`, `:206`; and the others named there), each with the words that make it true.

No fork and no ask: P-74 as read anew, the harvest's carries and fork X36 settle every choice the rung made.
