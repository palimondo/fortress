# Rung I: the 8- and 16-bit integer types ZZ8, ZZ16, NN8 and NN16 (climb batch 42c)

- problem: R-1526, the four types declared nowhere, a program naming one refused on both paths, 'NN8 is undefined.' (explorations/fortress-gap-ledger.md:881)
- spec: Specification/basic/types-vals-vars.tex:600-604 (the fixed-size integers ZZ8, ZZ16, NN8, NN16 named beside ZZ32 and NN32)
- precedent: NN32's declaration and bindings, ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:123 and FortressBuiltin.fss:270, over nativeHelpers/simpleUnsignedIntArith.java:241-242 (its transfer helpers)
- deviation: no narrow, widen, signed, unsigned, big or partitionL on the four (review-queue item 677), and no coercion into RR32 or RR64 (fork X26), where NN32 has the low-bits names (FortressBuiltin.fss:385-393)
- deviation: =, < and the bitwise operators bind ZZ32's helpers (simpleIntArith.intEQ, intLT, intBitAnd, intBitOr, intBitXor), where NN32 binds unsigned ones of its own (FortressBuiltin.fss:303)
- deviation: the four types' operations share one computing class, nativeHelpers/SmallIntegers.java:1, where each NN32 helper computes in its own body
- historical: Library/FortressLibrary.fsi, Library/FortressLibrary.fss, Library/ReflectiveQuickCheck.fss, ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi, ProjectFortress/LibraryBuiltin/FortressBuiltin.fss, ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java, compiler/codegen/CodeGen.java, compiler/desugarer/CoercionDesugarer.scala, compiler/nativeInterface/FortressMethodAdapter.java, compiler/runtimeValues/FZZ.java, interpreter/evaluator/BuildEnvironments.java, runtimeSystem/Naming.java, scala_src/typechecker/CoercionOracle.scala (each under ProjectFortress/src/com/sun/fortress/ where no folder is given)

One launch worked this rung. Commits on wip/rung-library-small-integer-types, from the base 47ec9dd496:
b1dc90672b (step 1, the tests), db7276ebfc (step 2, the declarations), d56d11ec17 (the dispatch cache's cases),
535c6ef50d (NN16 as a value refused), 8bc31057fd (the reflective generator's table), a376210c7a (the refusal key and
step 7's list), and the report's commits.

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

Each wider integer type, ZZ and QQ coerces from each narrower new type (P-74's first sentence): ZZ16 from ZZ8 and NN8;
NN16 from NN8; ZZ32 and ZZ64 from all four; NN32 and NN64 from NN8 and NN16; ZZ and QQ from all four, 23 coercions.
None into RR32 or RR64 (fork X26; section 6). `AnyIntegral` comprises the four (FortressLibrary.fsi:476). The
double-struck aliases `ℤ8`, `ℤ16`, `ℕ8` and `ℕ16` stand beside the others (FortressLibrary.fsi:867, P-197).

Each place that names NN32 by its name took a row for each new type, and no new place:

- the library's typecases over the integer types: the counts and exponents of the shifts and powers
  (FortressBuiltin.fss `countNN32`, `exponentNN32`; FortressLibrary.fss `shiftCount32` :829, `shiftCount64` :844,
  `powerCount32` :861), RR64's and QQ's `^` over `AnyIntegral`, and the identities of SUM and PROD
  (`additiveIdentity` :3876, `multiplicativeIdentity` :3905); and ReflectiveQuickCheck's table of number types
  (Library/ReflectiveQuickCheck.fss:162), whose `genType` draws a type that `AnyIntegral` comprises;
- walk: the helper loader's carried types (interpreter/glue/StaticNativeApp.java:63, :311); the value classes
  `FZZ8`, `FZZ16`, `FNN8`, `FNN16` over `FSmallInteger` beside `FNN32` (interpreter/evaluator/values/); the glue
  classes `ZZ8` … `NN16` that make each type's native object beside `glue/prim/NN32.java`; the numerals' ranges,
  type lookup, conversion and library number types (interpreter/evaluator/values/Numerals.java:250, :542, :638,
  and its `NUMBER_TYPES` and `exactAt`); the number types that are objects (BuildEnvironments.java:594);
- the checker's and the desugarer's numeral ranges (scala_src/typechecker/CoercionOracle.scala:606, :682;
  compiler/desugarer/CoercionDesugarer.scala:43);
- the code generator: `forIntLiteralExpr` (CodeGen.java:5867-5881) and `NUMBER_CONVERSIONS` (CodeGen.java:9856),
  with `FZZ.numberAsZZ8` … (runtimeValues/FZZ.java:66), and `NumeralCoercionFold.REPRESENTATION` (:67);
- the compiled run time and its tables: the payload classes `runtimeValues/FZZ8.java` … beside `FNN32.java`; the
  internal names (NamingCzar.java:202), the one library's transfer readings (:507), descriptor rows (:626) and
  payload objects (:661); the run time's descriptor rows (runtimeSystem/Naming.java:367); the native wrappers'
  conversions (nativeInterface/FortressMethodAdapter.java:178); the rewriter's transfer helpers
  (BuiltinPrimitiveRewriter.java:179); the one library's class names (src-one/.../LibraryNames.java:34); the
  compiled SEQV (nativeHelpers/equalityRule.java:47).

Walk's dispatch cache keys a numeral by its default type and its fit to the unsigned type of its width
(Numerals.rangeKey). A declaration at an 8- or 16-bit type takes one numeral of a default and refuses another of the
same default (200 and 300 at NN8), so the key gains whether the numeral fits each of ZZ8, NN8, ZZ16 and NN16
(Numerals.smallRangeKey, :1220, read at :1141 and :1172); without it `b1(300)` after `b1(200)` ran the cached NN8
declaration (section 2).

## 2. The tests: failing on the base, passing after

Homes (fork X18): the new family program `ProjectFortress/tests/SmallIntegerTypes.fss` holds the four types' own
operations (numerals at the bounds, `+`, `-`, the products, `DIV`, `REM`, `MOD`, `/`, overflow, the comparisons,
shifts, powers, GCD, LCM, CHOOSE, the 23 coercions, the promotion of a call over two of them, `=` across types, the
identities of SUM and PROD, `asRR64`); the existing families take the rest: the checked getters and `bitsAs…` in
`IntegerConversionsWalk.fss` (166 getter cases and 8 bit cases, generated over the nine types' bounds and one past),
the saturating forms in `SaturatingOperatorsWalk.fss`, the wrapping forms in `WrapOperatorsRungD.fss`, the aliases in
`DoubleStruckNumberAliases.fss`, the dispatch cache in `NumeralDispatchCacheWalk.fss`, a number type's name used as a
value in the new `NumberTypeAsValueSmallRefusedWalk.fss` (one refusal a program, as its family's two programs are),
and the numerals one past each bound in the new refusal program `NumeralOutOfRangeSmallIntegers.fss` (form RF: walk's
first refusal, the checker's count of eight).

The failing run, on the base's code, before the edit was first built (the call echoed, then ran the harness):

    Expected failure: SmallIntegerTypes, IntegerConversionsWalk, SaturatingOperatorsWalk, WrapOperatorsRungD and DoubleStruckNumberAliases each red, refused at load with 'ZZ8 is undefined.' or the like for ZZ16, NN8, NN16 or an alias; NumeralOutOfRangeSmallIntegers red, its key unmatched by that refusal; FAILURES!!! with 6 failures

    explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/rung-library-small-integer-types/h1 <the six programs and the .test>
    tmp/rung-library-small-integer-types/h1/tests/SmallIntegerTypes.fss:29:9-10:
        ZZ8 is undefined.
    3) ...NumeralOutOfRangeSmallIntegers ... Refused at load, but did not satisfy load_exception_matches; expected
    FAILURES!!!
    Tests run: 6,  Failures: 6,  Errors: 0

After that run, one line of SmallIntegerTypes changed, the `else` arm of its `shown`, from `v.asString || " : another
type"` to a string, since the checker refuses `asString` on `Any` (R-1293) and the program is to compile; the arm
runs for no case.

The two later cases, on the old code through `old-fortress.sh` (worktrees.md, "Running the old code"), the run judged
as the harness judges it:

    Expected failure: under walk on the old code NumeralDispatchCacheWalk is refused at load, 'NN8 is undefined.' or 'ZZ16 is undefined.', no PASS printed
    .../oldcache/NumeralDispatchCacheWalk.fss:13:7-8:
        NN8 is undefined.
    rc=255

    Expected failure: under walk on the old code NumberTypeAsValueSmallRefusedWalk is refused at load with 'NN16 is undefined.', which its key 'NN16 is a type of many values, not a value' does not match: red
    .../oldtv/NumberTypeAsValueSmallRefusedWalk.fss:5:13-15:
        Variable NN16 is not defined.
    rc=255

The dispatch cache's key element, written in step 2 before its test, was shown needed by a build with it removed
(the two `smallRangeKey` lines of `Numerals.Keys` deleted for one build, then restored from a copy):

    Expected failure: with the key of the small ranges removed, NumeralDispatchCacheWalk red: b1(300) after b1(200) or s1(-40000) after s1(-30000) runs the cached small-type declaration, FAILURES!!! 1 failure
    Type mismatch returning 300:ZZ (type ZZ) at the declared return type NN8
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

The team's `tests/ReflectiveQuickCheckTest.fss` failed in the walk suite on db7276ebfc (`genType` drew one of the
four types below `AnyIntegral`, and no generator was found); its fix is the table's four rows (8bc31057fd).

The last runs after the last change of code (8bc31057fd) are the suites of section 9: the walk suite ran each of
these programs green (`SmallIntegerTypes OK`, `NumeralOutOfRangeSmallIntegers OK Saw expected refusal at load`,
`NumberTypeAsValueSmallRefusedWalk OK Saw expected refusal at load`, `ReflectiveQuickCheckTest OK`; 1,092 tests,
0 failures), and step 7's runner judged the new programs under the one library. The harness runs before them, on
the build of db7276ebfc's sources (the later commits edit tests and ReflectiveQuickCheck.fss only):

    harness-one.sh .../h3 SmallIntegerTypes IntegerConversionsWalk SaturatingOperatorsWalk WrapOperatorsRungD DoubleStruckNumberAliases NumeralOutOfRangeSmallIntegers(.fss, .test) NumeralDispatchCacheWalk
    OK (7 tests)
    harness-one.sh .../h4 NumberTypeAsValueSmallRefusedWalk(.fss, .test)
     OK Saw expected refusal at load
    OK (1 test)
    harness-one.sh .../h5 ReflectiveQuickCheckTest
     OK (time = 37389ms)
    OK (1 test)

Walk's refusal of the first out-of-range numeral, run directly:

    ../bin/fortress tests/NumeralOutOfRangeSmallIntegers.fss
    Type mismatch binding 128: ZZ32 (type ZZ32) to a (type ZZ8)

The compiled path, `FORTRESS_LIBRARY=one`, after `OneLibraryComponents.test` compiled the fourteen components with
the four types (`junit.sh one ProjectFortress/one_library_tests OneLibraryComponents.test`: `OK (14 tests)`):

    ../bin/fortress compile tests/SmallIntegerTypes.fss        rc=0
    ../bin/fortress run SmallIntegerTypes                      PASS
    ../bin/fortress compile tests/DoubleStruckNumberAliases.fss  rc=0; run: ℤ8 -64, ℤ16 -16384, ℕ8 127, ℕ16 32767
    ../bin/fortress compile tests/SaturatingOperatorsWalk.fss  rc=0; run rc=0, no output
    ../bin/fortress compile tests/NumeralOutOfRangeSmallIntegers.fss
        The numeral 128 is out of range for ZZ8, whose values are -128 to 127.
        ... (one line for each of the eight)
        File NumeralOutOfRangeSmallIntegers.fss has 8 errors.

`IntegerConversionsWalk` and `WrapOperatorsRungD` do not compile on the base for reasons of their own, R-1293
('Any has no getter called asString' in their `shown`'s `else` arm) and, for the second, R-1277 (three `ZZ64` and
`NN64` shifts by a numeral, 'Ambiguous coercion in call to operator LSHIFT', the same four errors on the base's code
with the base's file: `FORTRESS_LIBRARY=one old-fortress.sh ... typecheck WrapOperatorsRungD.fss`, 'File
WrapOperatorsRungD.fss has 4 errors.'). So the gate's step 7 cannot take them. A probe copy of each with those
lines written around (the `else` arm a string; `minL`, `bigL` and `bigUL` bound by numerals) compiles and prints PASS
under the one library: the getter and wrapping cases of the four types pass compiled.

## 3. Where the fix belongs, and the precedent

The map's feature table has no row for the small types; the places are the brief's list, each a table or branch that
names NN32 (section 1), and the library's own typecases that list the integer types. The precedent is NN32 in each of
them (FortressBuiltin.fsi:123; the transfer pair simpleUnsignedIntArith.java:241-242, read at
BuiltinPrimitiveRewriter.java:183-185 and NamingCzar.java:497-499 at the base). Counted at the base, NN32 is named by
its name in 31 Java and Scala files under ProjectFortress/src and src-one (a grep), of which the rung gave a row in
each that decides a type by name on the one library's paths; the ones left are listed in section 7.

## 4. What the specification settles

The four types are the specification's (types-vals-vars.tex:600-604). Their arithmetic is the integers' (P-73:
overflow raises; the dotted forms wrap and the boxed forms saturate, opr-overview.tex:172-175, :205-208). The
conversions among the integer types are P-74's (each wider type coerces from each narrower one) and P-161's (the
checked getters); P-165 gives `=` across two types exactly where a coercion carries one into the other. The
specification does not settle the coercions into RR32 and RR64 (the sources check, section 6).

## 5. Old code against new

- Each test above on the base's code, through the harness or old-fortress.sh (section 2).
- `WrapOperatorsRungD`'s compiled errors, the base's file with the old code (section 2): the same four errors.
- The checker count, base build against the change (section 8).

## 6. The eight float edges, not built (fork X26)

No coercion of the four types into RR32 or RR64, in either library or in a test's expectation; `asRR64` is the
written conversion (`dMax.asRR64 = 65535.0` in SmallIntegerTypes). The draft row NEW-I-1 (record.md) owes them,
beside R-575, CONTESTED, as `ledger.py check --rows` passed it but for its number:

    python3 explorations/coordinator/tools/ledger.py check --rows tmp/rung-library-small-integer-types/row-new-1.txt
    row ? (line 1): number: the # cell is not a number: NEW-I-1
    ledger.py check: ..., 1 rows, 1 fail the template; rows (or places) failing each rule: number 1

## 7. Decisions

1. **The four types in FortressBuiltin, beside NN32**, as the brief says. Ways not taken: FortressLibrary beside ZZ32,
   which would put them among `NATIVE_NUMBER_OBJECTS` (BuildEnvironments.java:460) and need walk's table of
   FortressLibrary's native objects; a program-level `Byte`-style object, which is no built-in number type.
2. **One helper class per type over one computing class** (`SmallIntegers`), each method one line over the type's
   range. Ways not taken: four classes each computing in its own bodies, as simpleUnsignedIntArith does (four copies of
   every algorithm); one class for all four, its methods prefixed by type (one class's 120 methods wrapped for every
   binding's import). Evidence: the computations differ only by the range (SmallIntegers.java).
3. **`=`, `<`, `BITAND`, `BITOR` and `BITXOR` bind ZZ32's helpers** (simpleIntArith.intEQ, intLT, intBitAnd,
   intBitOr, intBitXor; each class has its own `…ToString` for the text). Ways not taken: a
   copy of each in every class. Evidence: the canonical int makes the signed int's operation the type's for all four,
   which the tests check at 255 and 65535 (`cMax > cOne`, `BITNOT cZero` is 255).
4. **The getters out of a type into another new type bind the target's checked `…FromInt`**, so each conversion's
   check lives in the target's class. Way not taken: a pair of helpers per ordered pair of types.
5. **asRR64 declared on the four (P-165)**, though the brief's list names no `asRR64`: P-165 makes it the written
   conversion at every concrete number type, and the float edges' row reads it. Way not taken: none, which would
   leave the four types without any conversion into a float.
6. **No `partitionL`, `narrow`, `widen`, `signed`, `unsigned` or `big`** on the four (item 677), and `Integral` asks
   none of them.
7. **The prelude's foreign-type reading (NamingCzar.java:370-390) takes no row**: the compiler's prelude declares no
   ZZ8, so a row there would name `CompilerBuiltin.ZZ8`, which does not exist; the one library's twin (:507) takes
   them. Likewise the prelude's `LibraryNames` (src) takes none; the second set's (src-one) does.
8. **`interpreter/glue/prim/IntLiteral.java`'s `ToNN32` takes no row**: no library string binds an `IntLiteral` glue
   class (`grep -rn 'IntLiteral\$To\|IntLiteral.To' Library ProjectFortress/LibraryBuiltin ProjectFortress/src`: no
   binding), so a `ToZZ8` would be a class that nothing runs. Reported as a dead class (section 10).
9. **`NATIVE_NUMBER_OBJECTS` takes no row**: it lists FortressLibrary's objects whose values are native
   (BuildEnvironments.java:460-461); the four are FortressBuiltin's, a native component whose objects walk builds from
   the glue class of their name.
10. **`array1`, `array2`, the vector norm and their typecases take no row**: they give a `Vector` or a `Matrix` at
    the eight number types (FortressLibrary.fss:2989, :3035, :3418), and a vector of a new type needs `Vector`'s
    bound met and tested, beyond the brief's members; a plain array stands for now (the `else` arm). A settled fix
    for the batch after (forCurator).
11. **The dispatch cache's key gains the small ranges** (Numerals.smallRangeKey), the skill's rule for a change of
    how a numeral chooses (interpreter.md, "Where a fix of walk belongs"). Way not taken: no key element, under which
    a call's choice depended on an earlier call (section 2's broken build).
12. **The four types' rows in ReflectiveQuickCheck's table take `genZZ`**, as NN32 and NN64 do (Library/
    ReflectiveQuickCheck.fss:159-160). Way not taken: a generator of each type's own values in QuickCheck, a new
    declaration beyond the brief. The table's NN32 row gives a ZZ value for an NN32 type, a flaw the four rows share
    (section 10).
13. **The four types' `=` with QQ, ZZ and the wider types converts self or the argument by a typed local**, as NN32's
    `=` does (FortressBuiltin.fss:304-307), and the wider type's `=` with a new type converts the argument
    (`do c: ZZ32 = b; (self = c) end`), as ZZ64's `=(self, b: NN32)` does.

## 8. The stages and the checker's timing

Both stages ran on db7276ebfc's build (its sources unchanged by the restore of section 2; the later commits change
tests and Library/ReflectiveQuickCheck.fss, which neither stage reads: the count checks FortressLibrary and its apis,
the distance the fourteen components of OneLibraryComponents.test).

The count, against the last landed gate's table (explorations/compile-ladder/climb-batch-42b/gate/checker-count.txt):

    diff explorations/compile-ladder/climb-batch-42b/gate/checker-count.txt <the change's table>
    (no output)
    #total 0, #locations 0, #crash none

The distance, against climb-batch-42b/gate/distance.txt:

    explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42b/gate/distance.txt <the change's table>
    DISTANCE SAME   0
    #total 0 ... #seconds 280 FortressLibrary 165

No site moved: the per-site list explorations/compile-ladder/gate/distance-sites.tsv and the run's errors.tsv each
hold their header line alone. No ambiguity of P-74's rule shows in the library (both totals 0).

The checker's timing (compiler.md, "The checker's time"), one session, the base in the base build and the change in
this tree, the same command, `time explorations/coordinator/tools/checker-count/run.sh $W/tmp/count/$N.txt $W/tmp/count/$N`:

| run | commit | real | user | load at start |
|---|---|---|---|---|
| base | 47ec9dd496 | 92.9 s | 140.3 s | 3.16 3.80 2.86 |
| change | db7276ebfc | 131.1 s | 183.8 s | 4.35 4.11 3.07 |

Machine: nproc 4, Intel(R) Xeon(R) Processor @ 2.30GHz, cpu family 6, model 167, cpu MHz 2300.000, booted
2026-12-19 06:20:08, JDK 25.0.5.1, FORTRESS_THREADS=1; other agents of the batch ran on it. The tables are equal
(`diff base.txt change.txt`: no output), and the two run.txt files are equal with each tree's path replaced by `TREE`
(`cmp`: equal, 34 lines each). The change is 1.4 times the base in real time, under a higher load, with more of the
library to check (the four types' 257 api declarations, and the old types' new getters, coercions and `=`); a smoke test's difference within a factor
of two, reported and not analysed.

The second pass: a JFR profile of the change's count run (`JDK_JAVA_OPTIONS=-XX:StartFlightRecording=...,settings=profile`,
read with `jfr view hot-methods`) shows the generic tree walker and Scala's collections on top, none of the rung's
code:

    com.sun.fortress.scala_src.nodes.Walker.walkCases7$(Walker, Object)   858  11.03%
    com.sun.fortress.scala_src.nodes.Walker.walkCases4(Object)            320   4.11%
    com.sun.fortress.scala_src.nodes.Walker.walkCases5(Object)            303   3.90%
    com.sun.fortress.scala_src.nodes.Walker.walkCases2(Object)            273   3.51%
    scala.runtime.BoxesRunTime.equals2(Object, Object)                    271   3.48%

The rung's checker edits are two constant tables (CoercionOracle's names and ranges); the pass found no gain and
changed nothing, so `change`'s results stand for `pass`'s.

## 9. The suites

The change reaches the Java of walk, of the checker, of the code generator and of nativeHelpers, so the three suites
ran once each, one at a time, after the last edit of code (8bc31057fd; testSystem's first run, on db7276ebfc, found
ReflectiveQuickCheckTest red, section 2, and the second run followed the fix):

    ant testQuick         BUILD SUCCESSFUL, Total time: 8 minutes 30 seconds
                          Tests run: 105, Failures: 0 / Tests run: 69, Failures: 0 / Tests run: 1688, Failures: 0
    ant testOneLibrary    BUILD SUCCESSFUL, Total time: 20 minutes 55 seconds
                          Tests run: 892, Failures: 0, Errors: 0
    ant testSystem        BUILD SUCCESSFUL, Total time: 10 minutes 59 seconds
                          Tests run: 270 / 274 / 276 / 272, Failures: 0, Errors: 0 (1,092 in four shards)
    ant testSystem (db7276ebfc, before the generator's rows)
                          Tests run: 271, Failures: 1 ... ReflectiveQuickCheckTest FAILED

The interpreter's suite on the compiled path (step 10), for the programs that the change can make pass, each under
both libraries, and the change's listed programs under the one library:

    explorations/coordinator/tools/suite-compiled/run.sh <the list> - .../suite .../suite-out
    LISTED  9  PASS 7  FAIL 2  LEAVES 0  GONE 0
    tests/SmallIntegerTypes.fss                 one      PASS
    tests/SmallIntegerTypes.fss                 prelude  FAIL  compile exit 255: File SmallIntegerTypes.fss has 41 errors.
    tests/NumberTypeAsValueSmallRefusedWalk.fss one      PASS  refused at compile as its .test names
    tests/NumberTypeAsValueSmallRefusedWalk.fss prelude  FAIL  refused at compile, not as its .test names
    tests/NumeralOutOfRangeSmallIntegers.fss    one      PASS  refused at compile as its .test names
    tests/NumeralOutOfRangeSmallIntegers.fss    prelude  PASS  refused at compile as its .test names
    tests/SaturatingOperatorsWalk.fss, DoubleStruckNumberAliases.fss, NumeralDispatchCacheWalk.fss  one  PASS

The prelude declares none of the four types, so its two failures are its 'ZZ8 is undefined'. Its pass of
NumeralOutOfRangeSmallIntegers was a coincidence of the key, which named the checker's count alone ('has 8 errors'),
eight 'is undefined' refusals there: the key now names the checker's first words with the count,
`(?s).*(Type mismatch binding 128|The numeral 128 is out of range for ZZ8.*NumeralOutOfRangeSmallIntegers\.fss has
8 errors\.).*`, which walk's run above meets, and which the second judge run checks (below). The three new programs
join explorations/compile-ladder/gate/suite-compiled.tsv under the one library.

The second judge run, after the key changed (the walk suite above ran the new key: `NumeralOutOfRangeSmallIntegers
OK Saw expected refusal at load`):

    explorations/coordinator/tools/suite-compiled/run.sh <the program under both libraries> - .../suite2 .../suite-out2
    LISTED  2  PASS 1  FAIL 1  LEAVES 0  GONE 0
    tests/NumeralOutOfRangeSmallIntegers.fss  one      PASS  refused at compile as its .test names
    tests/NumeralOutOfRangeSmallIntegers.fss  prelude  FAIL  refused at compile, not as its .test names: load_exception_matches=...

The team demos under walk (tests-running.md, "Outside the gate"), after the last edit of code:

    bash tmp/run-demos.sh tmp/demos     (the driver of rung-team-demos/REPORT.md, "Commands worked out")
    demos: 52 run, 52 reached their end

## 10. Defects and their homes

- R-1526, the four types undefined: home 1, repaired; `tests/SmallIntegerTypes.fss` closes it.
- The eight float edges, owed while items 21 and 281 stand: home 3, the draft row NEW-I-1 (CONTESTED), reproducer
  SmallIntegerTypes' `asRR64` line, which writes the conversion.
- ReflectiveQuickCheckTest broken by `AnyIntegral`'s wider comprises in this change's own state: home 1, repaired in
  the rung (8bc31057fd), the team's test its check.
- Walk's dispatch cache key, which a numeral at an 8- or 16-bit declaration would have outrun: home 1, repaired with
  step 2, `NumeralDispatchCacheWalk` its test.
- `IntegerConversionsWalk` and `WrapOperatorsRungD` reach the compiled path only once R-1293 (and for the second
  R-1277) is fixed: existing rows, unchanged; a note for R-1293 in record.md.
- `interpreter/glue/prim/IntLiteral.java:266-299`, glue conversions that no library string binds: read in the code,
  no run shows it; dead code, a settled fix for a clean-up (forCurator).
- ReflectiveQuickCheck's table gives `genZZ` for NN32 and NN64 (Library/ReflectiveQuickCheck.fss:159-160) and now
  for the four: a property over such a type is called with a ZZ value; read in the code, no run shows it.

## 11. Sentences of the specification made false

Each says "five" integer types, or lists the integer types and their coercions without the four. Before, then the
words that make it true:

- Specification/basic-lib/basic-integers.tex:19-20, "\Library\ also declare four integer types of fixed size. The
  five integer types are these:" → "eight integer types of fixed size. The nine integer types are these:", with
  rows for ZZ16, ZZ8, NN16 and NN8 in the tabbing below.
- basic-integers.tex:23, ZZ "coerces from ZZ64, ZZ32, NN64, and NN32" → "… NN32, ZZ16, ZZ8, NN16 and NN8".
- basic-integers.tex:25, ZZ64 "coerces from ZZ32 and NN32" → "… ZZ32, NN32, ZZ16, ZZ8, NN16 and NN8".
- basic-integers.tex:29, NN64 "coerces from NN32" → "from NN32, NN16 and NN8"; and ZZ32's and NN32's rows (:27, :31)
  gain "(it coerces from ZZ16, ZZ8, NN16 and NN8)" and "(it coerces from NN16 and NN8)".
- basic-integers.tex:39-41, "each of the five integer types has the getters asZZ32, asZZ64, asNN32, asNN64 and asZZ"
  → "each of the nine integer types has the getters asZZ8, asZZ16, asNN8, asNN16, asZZ32, asZZ64, asNN32, asNN64 and
  asZZ".
- basic-integers.tex:46-49 and :64, the `bitsAs…` getters of the four 32- and 64-bit types → also bitsAsNN8 of ZZ8,
  bitsAsNN16 of ZZ16, bitsAsZZ8 of NN8 and bitsAsZZ16 of NN16.
- basic-integers.tex:65-71, "Each of the five methods is declared on every integer type to which it applies": stays
  true only as the brief reads it, the low-bits names not applying to the four until item 677 is answered; the
  sentence should say so.
- basic-integers.tex:78-80, "The operators LSHIFT and RSHIFT shift the bits of an integer of any of the five types
  by a count of any integer type" → "any of the nine types" (added by the skeptic: the four declare both shifts,
  ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:251-254).
- Specification/appendices/future.tex:270-272, "a Vector where the argument is one of the eight number types ZZ32,
  ZZ64, NN32, NN64, ZZ, QQ, RR32 and RR64, and a plain array where it is any other type": stays true of array1, which
  gives the four a plain array (decision 10), but the number types are twelve → "one of the eight number types
  ZZ32, …, RR64 (not ZZ8, ZZ16, NN8 or NN16)" (added by the skeptic).
- Specification/basic-lib/numbers.tex:27-29, "the integer types Z, Z64, Z32, N64, and N32" → with Z16, Z8, N16 and N8.
- numbers.tex:41, "QQ coerces from Z, Z64, Z32, N64, and N32" → with the four.
- numbers.tex:47, "Each of the five integer types coerces from NaturalNumeral too." → "nine".
- Specification/basic/expressions/literals.tex:181, "each of the eight number types … declares a coercion from
  NaturalNumeral" → "twelve"; and :206, "exact into the five integer types" → "nine".
- Specification/appendices/changes.tex:1646 (an Effect), "AnyIntegral lists the five integer types" → "nine"; and
  :5382, "the getters asZZ32, asZZ64, asNN32, asNN64 and asZZ of each of the five integer types" → with the four
  getters, nine types.

`grep -rn '~1526' Specification --include=*.tex` prints nothing: no sentence names the row.

## 12. Points to report reached

- Each test failing on the base with its expected failure echoed, and passing after, on each path (section 2).
- The four types as declared (FortressBuiltin.fsi:197, :262, :330, :398), their helpers (nativeHelpers/simpleByteArith,
  simpleShortArith, simpleUnsignedByteArith, simpleUnsignedShortArith, SmallIntegers), and each getter and coercion
  added by type (section 1); each table that names NN32 and its new rows (section 1); no helper fixed: none that a
  binding names answered wrongly at a bound.
- The draft row of the eight float edges beside R-575, as `ledger.py check --rows` passed it (section 6).
- The count's and the distance's tables after the change: equal to the gate's, no site moved, no ambiguity (section 8).
- The checker's timing, its tables and run.txt compared, and the second pass (section 8).
- The drift check's places (section 13).
- Each open row that cites an edited file, beyond the section's (section 14).
- Each sentence of the specification made false (section 11).
- Reserved points: no coercion ambiguity at a call of the tracks or the library (the stages' totals 0; the suites,
  section 9); no helper that the wrapper generator cannot bind (OneLibraryComponents compiled, `OK (14 tests)`); no
  binding that walk refuses at load (every test above loads); a program of the tracks whose result changed through a
  numeral: none in the suites (section 9).

## 13. The drift check's places

The decision sites that the diff widens, each an existing table or branch given rows, of the five kinds:

- a value's representation: the payload rows `{ "FortressBuiltin", "ZZ8", FZZ8, "I" }` … (NamingCzar.java:661), the
  descriptor rows (NamingCzar.java:626, runtimeSystem/Naming.java:367), the wrappers' conversions
  (FortressMethodAdapter.java:178), the payload classes `runtimeValues/F*8.java`, `F*16.java`, walk's
  `FSmallInteger.java` and the helpers' int signatures: each holds the value as an int within its range (fork X25);
- a naming-table entry: the internal names (NamingCzar.java:202), the one library's class names (LibraryNames.java:34);
- a dispatch arm or the declaration a call runs: walk's dispatch cache key (Numerals.java:1220), the compiled SEQV's
  arms (equalityRule.java:47), the library's typecases (section 1);
- the code a binding compiles to: the transfer helpers' names, composed in BuiltinPrimitiveRewriter.java:201-204 and
  read in NamingCzar.java:507-510 (BuiltinPrimitiveRewriter's table at :177-182, read at :201), the same pair of places that compose NN32's by literal (:183-185, :497-499).

Each new type's range (its bounds as numbers) is decided where NN32's is: SmallIntegers' callers (each helper class's
`MIN`, `MAX`), Numerals.java:250-255, CoercionOracle.scala:682-685, CoercionDesugarer.scala:43-46 and FZZ.java:66-69,
five places as NN32's five (simpleUnsignedIntArith, Numerals' `NN32_MAX`, CoercionOracle's and CoercionDesugarer's
"NN32" rows, `FZZ.numberAsNN32`). The mask of the unsigned types is decided in SmallIntegers.wrap alone.

## 14. Open rows citing the edited files, and why each stays

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` for each edited file lists 206
row citations, none of them this section's (P-180; fork X3: a rung fixes no row beyond its section's). Each concerns
another feature of the file, among them: FortressBuiltin.fss R-524 (NN32's compiled `^`), R-928, R-1559; the rewriter's
R-849, R-865, R-882, R-885 (a binding over NN32, NN64 or Char to a helper with two methods of one name gets no
transfer, which holds for the four types' transfer too, kept by each helper's name being unique), R-886; NamingCzar's
R-320, R-339, R-365, R-845, R-995, R-1495; CodeGen's 37 rows; CoercionOracle's R-1131; Numerals' R-1414, R-1451;
StaticNativeApp's R-846, R-864, R-877, R-896, R-928; equalityRule's R-112, R-1530; Naming's R-1563 and R-1564 (rung Z3's);
CoercionDesugarer's R-1083, R-1084; FortressMethodAdapter's R-368, R-1250; BuildEnvironments' nine walk rows; and the
two library apis' and components' rows. R-1293 gains a note (record.md).
