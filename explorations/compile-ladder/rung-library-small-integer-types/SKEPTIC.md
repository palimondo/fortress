# Rung I's skeptic: the 8- and 16-bit integer types (climb batch 42c)

Two launches of the skeptic worked this rung. Head judged: `e29c6ae097` (the worker's last commit). The first launch
checked the rung, made and pushed the six commits of section 7, ran `ant testQuick` and `ant testOneLibrary` on their
build, and was stopped while `ant testSystem` ran (its log ends at 1,004 lines, no verdict); it committed no SKEPTIC.md.
The second launch read the first's transcript and files, verified each committed fix against its diff (the helpers
it calls, `simpleIntArith.java:86-94`, `simpleLongArith.java:403-424`, `simpleUnsignedLongArith.java:252-259`, and
the four `…FromBigInteger` helpers at `simpleByteArith.java:23` and siblings), ran `ant testSystem` again on the
same build, ran the program SkSame of section 6, and finished this file. The worker's one transcript and its logs
were read; nothing of the worker's was run again but the count stage, which the brief gives the skeptic.

**Verdict: approved.** The change is right: the four types are declared as `NN32` is, every operation a
`builtinPrimitive` binding of a helper that takes and answers an `int` within the type's range, on both paths, with
the 23 exact coercions, `=` across each pair that a coercion joins, the checked and `bitsAs…` getters, the numerals
and the aliases, and none of the eight float edges (fork X26), which the draft row NEW-I-1 owes. The skeptic's
commits are three trims (copies of helpers that already exist, a second place deciding the four ranges, and a
misplaced comment), two test corrections (a citation the cited section does not state, and a goal of the change no
test reached) and one correction of the report and record. None is contested.

## 1. The count, the distance and the checker's time

The diff changes the checker's Scala (`CoercionOracle.scala`), so the count stage ran here, the base in the base build
and the worker's head in this tree, one session, the same command (`compiler.md`, "The checker's time"):

    export W=<tree> N=skbase|skchange
    time explorations/coordinator/tools/checker-count/run.sh $W/tmp/.../skeptic/count/$N.txt $W/tmp/.../skeptic/count/$N

| run | commit | real | user | load at start |
|---|---|---|---|---|
| base | 47ec9dd496 | 105.4 s | 160.3 s | 1.46 2.99 3.70 |
| change | e29c6ae097 | 171.7 s | 233.1 s | 2.50 3.04 3.65 |

Machine: nproc 4, `model name : Intel(R) Xeon(R) Processor @ 2.10GHz`, `cpu family : 6`, `model : 207`,
`cpu MHz : 2100.000`, booted 2026-12-19 23:45:30, JDK 25.0.5.1, FORTRESS_THREADS=1; another machine than the
worker's (model 167, booted 2026-12-19 06:20:08), so only each session's ratio compares: 1.63 here, 1.41 in the
worker's run (92.9 s against 131.1 s), the same order. Within the smoke test's factor of two; reported, not analysed.

- The tables are equal, and each equals the worker's: `diff skbase.txt skchange.txt`, `diff skbase.txt
  tmp/count/base.txt` and `diff skchange.txt tmp/count/change.txt` print nothing; `#total 0`, `#locations 0`,
  `#crash none`, every api 0.
- The two `run.txt` files are equal with each tree's path and scratch folder replaced (`cmp`: equal, 34 lines each),
  and equal to the worker's change run so replaced.
- The worker's count table equals the last landed gate's (`diff
  explorations/compile-ladder/climb-batch-42b/gate/checker-count.txt tmp/count/change.txt`: no output), and its
  distance table compares `DISTANCE SAME 0` against the gate's (`explorations/coordinator/tools/distance/compare.sh`
  run here on the two files). Both stages ran on db7276ebfc's build, before the worker's last change (8bc31057fd,
  `Library/ReflectiveQuickCheck.fss`, which neither stage reads); REPORT.md section 8 names it. The tables in the
  report are those of the worker's head; no stage ran after the skeptic's trims (the gate's tables are the record).

## 2. The test first

A Fortress program observes the goal (a program that names one of the four types is refused on the base). The
transcript shows the order:

- 21:37:15 to 21:38:29, the tests written (heredocs and edits by Bash); no source of the library or of the Java was
  edited yet (`git status` in the failing call lists only the seven test files).
- 21:38:41 (call `P4CT67`), the command echoed `Expected failure: SmallIntegerTypes, IntegerConversionsWalk,
  SaturatingOperatorsWalk, WrapOperatorsRungD and DoubleStruckNumberAliases each red, refused at load with 'ZZ8 is
  undefined.' ...; FAILURES!!! with 6 failures` before `harness-one.sh ... h1 <the six programs and the .test>`; its
  log ended at 21:38:48 (`Tests run: 6,  Failures: 6,  Errors: 0`, `SmallIntegerTypes.fss:29:9-10: ZZ8 is
  undefined.`), header `tree 47ec9dd496`.
- 21:41:17, the first edit of the library (`7KRmaD`); 21:45:30, the first build (`9TJ7ds`).
- The passing run after the last change of code (8bc31057fd, 22:21): `ant testSystem` chained at 22:21:02, run
  22:50 to 23:01 after the refusal key's last edit (22:42:34): `SmallIntegerTypes OK (time = 3923ms)`,
  `NumeralOutOfRangeSmallIntegers OK Saw expected refusal at load`, `NumberTypeAsValueSmallRefusedWalk OK Saw
  expected refusal at load`, the five family files OK, four shards `Failures: 0`.

The two later cases (NumeralDispatchCacheWalk's, NumberTypeAsValueSmallRefusedWalk) were seen failing on the old code
through `old-fortress.sh` with their echoed lines, and the cache key shown needed by a build with it removed
(REPORT.md section 2): the order holds.

## 3. The diff, line by line

Read against section 2 of the record, P-196, P-74 as the coordinator's ruling applies it, P-73, P-161, P-165,
P-173, P-58, P-38 and forks X25, X26 and X30:

- The four objects (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:197`, `:262`, `:330`, `:398`) carry every
  member that `NN32` carries (`FortressBuiltin.fsi:123-196`) but the low-bits names and `partitionL` (item 677) and
  `bitsAsZZ32`, in its place the getter of the other sign at their own width. `Integral` asks no member they lack:
  every walk test loads, and the count is 0.
- The coercions are the 19 integer edges of the inventory's trap 4 and the four into `QQ`; none into `RR32` or
  `RR64` (fork X26): `grep -n "coerce(x: \(ZZ8\|ZZ16\|NN8\|NN16\))"` finds them only on `ZZ16`, `NN16`, `ZZ32`,
  `ZZ64`, `NN32`, `NN64`, `ZZ` and `QQ`. `=` is declared on each side of each such pair (P-165).
- The bindings to ZZ32's `intEQ`, `intLT`, `intBitAnd`, `intBitOr`, `intBitXor` (decision 3) are right for a canonical
  `int`, as F-308 records for `NN32` bound to `intLT`; the tests pin `255 > 1` and `BITNOT 0 = 255` at `NN8`.
- The helpers compute each operation on the `int` in a `long` and fit, wrap or saturate it to the type's range; read
  against `simpleIntArith`'s shifts (`:369-377`), `DIV`, `REM`, `MOD`, `GCD`, `LCM` and `CHOOSE`, every case agrees
  with ZZ32's helper narrowed to the type, and with the specification's shifts (`basic-integers.tex:78-93`).
- Walk's tables, the checker's and the desugarer's ranges, the code generator's two tables (fork X30), the payload
  and descriptor rows and the transfer readings are each a row beside NN32's; walk's dispatch cache key gains the
  fits to the four ranges (`Numerals.java:1220`), which a numeral needs where a declaration at one of the types
  takes one numeral of a default and not another.

What could be smaller, trimmed (section 7): `SmallIntegers` copied three existing helpers, and `FZZ` decided the
four ranges a second time.

## 4. Where it belongs, and the precedent

The precedent is `NN32`, followed in each place that names it (REPORT.md section 7 lists the places with no row, each
read here: the prelude's foreign reading and `LibraryNames` declare nothing at the four; `IntLiteral`'s glue classes
are bound by no library string, `grep -rn 'IntLiteral\$To\|IntLiteral.To' Library ProjectFortress/LibraryBuiltin`
prints nothing; `NATIVE_NUMBER_OBJECTS` is FortressLibrary's). Of the 22 files under `src` and `src-one` that name
`NN32` as a word at the base (`git grep -lw NN32 47ec9dd496`), the 10 the rung leaves without a row are NN32's own
payload, value and glue classes and `simpleUnsignedIntArith`, two unit tests, three comments
(`Functionals.scala:1761`, `glue/prim/ZZ32.java:28`, `glue/prim/NN64.java:24`) and `IntLiteral`; of the 9 more that
hold it inside a longer name, walk's `getNN32` accessors and the prelude's `LibraryNames` comment need none. Devices the rung made where
the library has one (check 4): `SmallIntegers`' Euclid loop beside `simpleUnsignedLongArith.unsignedLongGcd`
(`simpleUnsignedLongArith.java:252`), its negative-exponent cases beside `simpleLongArith.longPower`
(`simpleLongArith.java:403-409`), its `REM` and `MOD` beside `simpleIntArith.intRem` and `intMod`
(`simpleIntArith.java:86-94`): trimmed.

## 5. The tests

Each case read against the specification and the decisions: overflow raises (P-73), the dotted forms wrap and the
boxed forms saturate (`opr-overview.tex`, "fixed-size integers", `:172-175`, `:205-208`), the shifts keep the low bits
(`basic-integers.tex:78-93`), `MOD` takes the divisor's sign as ZZ32's does, a `ZZ8` and an `NN8` are not `=` (P-165:
no coercion carries one into the other), a mixed call runs at the narrowest common type (P-74). The checker judges
the same: SmallIntegerTypes compiles and prints PASS under the one library (the worker's step 7 run, and here on the
trimmed build), and the refusal programs are refused at compile as their keys name.

Two findings, corrected (section 7):

- IntegerConversionsWalk's 174 new messages cited `basic-integers.tex, section "Integers"`, whose getters paragraph
  names the five types' getters only (`basic-integers.tex:39-49`); the cited section does not say what they say.
- No test reached the code generator's `NUMBER_CONVERSIONS` rows or `FZZ`'s conversions of the four types, which
  convert a numeral coercion's number where the coercion's body puts it at a parameter of the type: a goal of the
  change that a program observes and no test observed.

## 6. Programs of the skeptic's, the differential

Under `tmp/rung-library-small-integer-types/skeptic/p/`, each under walk and compiled with `FORTRESS_LIBRARY=one`,
the new code from this tree, the old from the base build through `old-fortress.sh` (its one library compiled into a
private folder, `old-fortress.sh ... junit $B/ProjectFortress/one_library_tests/OneLibraryComponents.test`, `OK (14
tests)`); every run `timeout -k 5 120`.

- SkOk (mixed comparisons and calls, `odd`, `even`, `DIVREM`, `DIVMOD`, `DIVIDES`, `floor`, `round`, a generic
  over `Integral`, the promotion of `sameType[\T\]`, `RR64` and `QQ` powers at an `NN8` or `ZZ8` exponent, `SUM`,
  `BIG MAX`, a fold at `ZZ8`, shifts by a negative count): walk and compiled print the same 19 lines, e.g.

      01 true false
      14 -1 : ZZ16 200 : NN16 -300 : ZZ32
      18 144 : NN8 144 : NN8 -4 : ZZ8 -4 : ZZ8

  and the same at FORTRESS_THREADS=1 and 4 on each path (`cmp`). Line 20, `println("20 " shown(c8 MINMAX c3))`,
  differs: walk `20 other`, compiled `3200 : NN8`; the old code compiled prints `3200 : NN32` for the same line over
  `NN32` (SkTupleOld): R-1166, a pair passed to a parameter of type `Any` as two JVM arguments, of the base.
- SkPick against SkPickOld: `pick(5) pick(300) pick(70000) pick(-1)` over `NN8`, `NN16`, `Any` prints `NN8 NN16 Any
  Any` on both paths, as the old code over `NN32`, `NN64`, `Any` prints `NN32 NN64 Any Any`: the numeral rule of
  P-46 reaches the new types as it reaches the old.
- SkFold against SkFoldOld: `e8: ZZ8 = 100 + 28` is refused, walk 'RHS expression type ZZ32 is not assignable to LHS
  type ZZ8', the checker 'The numeral 128 is out of range for ZZ8'; the old code refuses `e: NN32 = 4294967000 + 296`
  under walk the same way.
- SkLeft against SkLeftOld, a defect of the base that the new types reach (NEW-I-2):

      FORTRESS_LIBRARY=one old-fortress.sh $B $C compile SkLeftOld.fss && ... run SkLeftOld
      l1 5000000200 : ZZ64
      l3 705032904 : NN32
      l4 7766279631452242920 : NN64
      old-fortress.sh $B $C SkLeftOld.fss              (walk)
      l3 5000000200 : ZZ64
      l4 100000000000000001000 : ZZ

  `5000000000 + u` for `u: NN32` runs `NN32`'s `+` with the numeral wrapped; on the right, `u + 5000000000`, both
  paths run `ZZ64`'s. On the head, `300 + c8` raises `IntegerOverflow` compiled (the helper sees 300) where walk
  prints `500 : ZZ32`, and `100000 - d16` raises where walk prints `99000 : ZZ32` (SkNum).
- SkPow and SkCoerce, the trims' checks (section 7).
- SkSame (the second launch's, `p2/`), over the old types alone: numerals at the library's shifts, `BITNOT`,
  `BITAND`, `round`, `|5|`, `MAX`, `MIN`, `+`, `^`, `DIV`, `REM`, `=`, `SUM` and `PROD`, mixed `ZZ32`, `ZZ64`,
  `NN32` and `NN64` operands, a promoting generic and a pick over `NN32`, `ZZ64` and `Any`, where a numeral could
  now reach a new type's declaration (`200 LSHIFT 1` would wrap at `NN8`) or a new coercion make a call ambiguous
  (the reserved points). Walk, old code and new: the same eleven lines (`diff`), e.g.

      01 20 : ZZ32 400 : ZZ32 80000 : ZZ32
      02 -1 : ZZ32 1 : ZZ32 -1 : ZZ32
      07 NN32 NN32 ZZ64 NN32

  Compiled under the one library, the old and the new checker refuse it with the same three errors (`diff`: none),
  `floor(5)` 'Ambiguous coercion ... none is more specific than every other: QQ->ZZ; RR32->RR32.', `odd(5)` and
  `even(200)` not applicable: R-579, of the base, whose list the four types do not join. Its twin SkSameC without
  those three calls compiles and prints the same eleven lines on the old code and the new (`diff`: none), and the same
  at FORTRESS_THREADS=4 (`cmp`). Its `round(200)` is `200 : ZZ` compiled and `200 : ZZ32` under walk, on the old code
  as on the new: R-579's cause (`Integral`'s declarations are no candidates of a call with a numeral, so `QQ`'s
  `round` runs), unchanged by the rung.
- Walk, old code against new, on the 108 programs of `ProjectFortress/compiler_tests/` whose names hold numeral,
  unsigned, NN32, NN64, coerc, integer, narrow, widen, overflow, wrap or satur (the mechanisms of the rung's walk
  edits: the numerals' cache key, the natives' carried types, the number types as objects): 108 of 108 print the
  same, each tree's path replaced, 62 exit 0 on both, 46 fail the same way on both.

## 7. The skeptic's commits

- `64d8cb252d`, correction: REPORT.md section 11 gains `basic-integers.tex:78-80` (the shifts "of an integer of any
  of the five types", which the four declare) and `future.tex:270-272` (array1's "eight number types"); record.md's
  FACTS list gains F-308 (six transfer helpers, now fourteen) and F-340 (a folded constant at a typed place); the
  draft row NEW-I-2 and its finding.
- `d2b58654fb`, trim: `SmallIntegers` computes `GCD` and `LCM` by `simpleUnsignedLongArith.unsignedLongGcd`, a power
  by `simpleLongArith.longPower` alone (which gives the negative-exponent cases), and the four classes' `REM` and
  `MOD` call `simpleIntArith.intRem` and `intMod`; 37 lines out, 10 in. What shows it right, no program telling the
  forms apart: SkPow (negative powers at the bases 1, -1, 0 and 2, `REM` and `MOD` with negative operands and zero
  divisors, `GCD` and `LCM` with zeros and at `MIN`) prints the same before and after, on both paths (`cmp`), e.g.
  `w2 DivisionByZero IntegerOverflow IntegerOverflow`, `w5 3 : NN8 18 : NN8 9 : NN8 0 : NN8 1 : ZZ8
  IntegerOverflow`; and the rung's tests.
- `e34ec7a1ed`, trim: `FZZ.numberAsZZ8` and its siblings call their type's checked conversion from a `BigInteger`
  (`simpleByteArith.byteFromBigInteger` …), the place that holds each range, in place of `numberAsInt`'s own
  literals, as `numberAsRR64` calls `simpleDoubleArith`. SkCoerce, whose compiled coercions call
  `FZZ.numberAsNN8` and `numberAsZZ16` (`javap -c`: `invokevirtual ... FZZ.numberAsNN8:()I`), prints `c1 200 : NN8
  32767 : ZZ16` before and after, on both paths.
- `e3548d25a2`, trim: the rewriter's doc comment of `transfer` back above `transfer` (the rung's map sat between
  them), and the class comment's count of the transfer helpers, six, made fourteen. Comments only.
- `46f87414a0`, correction (test): the citation dropped from IntegerConversionsWalk's 174 new messages; seen green on
  the head (below).
- `b59910d28a`, correction (test): `Octet(b: NN8)` and `Half(h: ZZ16)`, each with a numeral coercion that puts `v`
  at its parameter, into NumeralCoercionBodyWalk, the family of `v` at a `ZZ32` or `RR64` parameter, which is on the
  gate's step 7 list under the one library. Seen failing on the base's code:

      Expected failure: under walk on the old code NumeralCoercionBodyWalk is refused at load, 'NN8 is undefined.'
      and 'ZZ16 is undefined.', rc=255, no PASS printed: red
      .../oldbody/NumeralCoercionBodyWalk.fss:35:23-24:
          NN8 is undefined.
      rc=255

  and passing on the head, through the harness and compiled under the one library (`compile rc=0`, `PASS`).

All built once (`ant compileAll`: `BUILD SUCCESSFUL`, 44 s), then the rung's walk tests and the family through the
harness on the trimmed build:

    harness-one.sh .../skeptic/hs SmallIntegerTypes IntegerConversionsWalk SaturatingOperatorsWalk WrapOperatorsRungD
        DoubleStruckNumberAliases NumeralOutOfRangeSmallIntegers(.fss, .test) NumeralDispatchCacheWalk
        NumberTypeAsValueSmallRefusedWalk(.fss, .test) NumeralCoercionBodyWalk
    OK (9 tests)

and SmallIntegerTypes and NumeralCoercionBodyWalk compiled and run under the one library: `PASS` each.

The suites that the trims reach, once, after the last change of code (`b59910d28a`; the build `ant compileAll`
of 06:05 UTC, after every edit, unchanged since), one at a time, as `tests-running.md`, "When to run a whole suite",
asks of a class under `nativeHelpers/`:

    ant testQuick       Tests run: 105, Failures: 0 / Tests run: 69, Failures: 0 / Tests run: 1688, Failures: 0
                        BUILD SUCCESSFUL, Total time: 9 minutes 35 seconds
    ant testOneLibrary  Tests run: 892, Failures: 0, Errors: 0
                        BUILD SUCCESSFUL, Total time: 19 minutes 37 seconds
    ant testSystem      Tests run: 270, 272, 274, 276 (1,092), Failures: 0, Errors: 0 in each shard
                        BUILD SUCCESSFUL, Total time: 9 minutes 59 seconds

The first launch's `ant testSystem` was stopped with the session; the second launch ran it again, whole, on the same
build. It ran `SmallIntegerTypes  OK`, `NumeralCoercionBodyWalk  OK`, `IntegerConversionsWalk  OK`,
`NumeralOutOfRangeSmallIntegers  OK Saw expected refusal at load` and `ReflectiveQuickCheckTest  OK`.

## 8. Defects and their homes

- R-1526: home 1, the rung's tests.
- The eight float edges: home 3, draft row NEW-I-1 (CONTESTED), checked here by `ledger.py check --rows`: only the
  number cell fails. Its notes name the reading its answer turns on (which of P-74's two sentences gives way) and
  read the Import Statements sentence against it.
- NEW-I-2, a numeral left of an integer operator converted into a type that cannot hold it, compiled against the one
  library: a defect of the base, reached by the four types; home 3 by fork X18, the row carrying its probe (a gated
  expected failure would be a second file beside the family home); NEGATIVE-VERIFIED, since a numeral converts
  exactly or is refused (`literals.tex`, "Literals") and both paths run the wider operator for the numeral on the
  right. `ledger.py find --open` on "numeral operand range", "numeral receiver", "numeral left operand" finds no row
  that holds it; R-1449 (a radix-point numeral rounding to infinity at an `RR64` operand, accepted) is its sibling.
- R-1166, seen at SkOk's line 20 and SkTupleOld, of the base: its row stands.
- The worker's walk cache defect and ReflectiveQuickCheck's table: home 1, as REPORT.md section 10 says.

## 9. The report

The five provenance lines open at what they claim (`fortress-gap-ledger.md:881`, `types-vals-vars.tex:600-604`,
`FortressBuiltin.fsi:123`, `.fss:270`, `simpleUnsignedIntArith.java:241-242`, `FortressBuiltin.fss:385-393`, `:303`).
The sentences made false: two were missing and are added (section 7). The whole suites after the worker's last code:
`ant testQuick` (105, 69, 1688 tests, 0 failures), `ant testOneLibrary` (892, 0), `ant testSystem` (four shards, 0),
logs read. FACTS and skill sentences: two were missing and are added. Where this account differs from the worker's:
REPORT.md decision 2 calls one helper class per type over `SmallIntegers` the way that avoids copies; three of its
computations were copies of existing helpers, now gone.

## 10. Competing declarations

`grep -rnwE "(object|trait|type)\s+(ZZ8|ZZ16|NN8|NN16)"` over `ProjectFortress` and `Library` finds only the four
objects of FortressBuiltin; no test corpus declares one of the names, nor the aliases; under `src` and `src-one` each
occurrence is a row of the rung's.

## 11. A loud failure made quiet

None by the rung: a value outside a type's range raises `IntegerOverflow` in the helpers, and `=` between a `ZZ8` and
an `NN8` is `false` by P-165, as between a `ZZ32` and an `NN32`. NEW-I-2 makes the base's quiet wrap at `NN32` and
`NN64` a loud `IntegerOverflow` at the four types.

## 12. The curator's three criteria

- Speed. Walk's dispatch cache key computes, for each numeral argument of a cached call, four range tests and one
  tuple (`Numerals.java:1220`), a constant cost that correctness needs: without it a cached `NN8` declaration ran for
  300 (REPORT.md section 2). The checker's count takes 1.63 times the base here (1.41 in the worker's run), with the
  library's four new objects and their overloads to check; within the smoke test's factor. No search grows worse
  than linearly in the code read: the rows are table entries and `if` chains of constant length.
- Smallest. With the trims, yes: one helper class a type, one shared class of the computations no existing helper
  does, one row a table.
- Correct. Yes, by the tests, the programs above and the suites.

## The drift check

Each decision site the diff adds or widens, of the five kinds, and the search for each thing it decides:

- A value's representation or a boxing: the payload rows (`NamingCzar.java:661-664`, each "I"), the descriptor rows
  (`NamingCzar.java:626-629`, `runtimeSystem/Naming.java:367-370`), the wrappers' conversions
  (`FortressMethodAdapter.java:178-181`), the payload classes `runtimeValues/FZZ8.java` …, the representation of the
  fold (`NumeralCoercionFold.java:67-70`), the numeral emitter (`CodeGen.java:5869-5881`) and `NUMBER_CONVERSIONS`
  (`CodeGen.java:9856-9859`), walk's `FSmallInteger` and `StaticNativeApp.java:63`, `:311-314`: each a row in a table
  that holds NN32's, fork X25's `int`. The range of each type, searched for its bounds (`-128`, `127`, `255`,
  `-32768`, `32767`, `65535`) under `ProjectFortress/src`: the helpers' `MIN` and `MAX`
  (`simpleByteArith.java:12` and siblings, the one run-time place, with `SmallIntegers.fit`, `wrap` and `saturate`,
  `:30-43`), walk's `Numerals.java:250-255`, the checker's `CoercionOracle.scala:682-685`, the desugarer's
  `CoercionDesugarer.scala:43-46`, as NN32's range is held in each of those layers; and `FZZ`'s own literals, a
  second run-time place, moved to the helpers by the trim `e34ec7a1ed`. The four layers' tables are the
  representation table's to join (rung C1, P-196); a move would edit NN32's rows too, beyond the section: reported,
  for the batch after.
- A naming-table entry: `NamingCzar.java:202-205`, `LibraryNames.java:34` (src-one). Each beside NN32's.
- A dispatch arm or the declaration that a call runs: walk's cache key (`Numerals.java:1220`), whose bounds are the
  class's own constants that `inRange` reads (`:633-636`), one class; the compiled `SEQV` arms
  (`equalityRule.java:47-50`); the library's typecases (REPORT.md section 1).
- A rewrite of the class loader: none.
- The code that a `builtinPrimitive` binding compiles to: `BuiltinPrimitiveRewriter.java:176-206`
  (`SMALL_INTEGER_HELPERS` and the composed names) and `NamingCzar.java:507-510`, which reads the same composed names
  at the declared type: the transfer helpers' names are decided in two places, the rewriter composing and the front
  matching, as NN32's literals are (`BuiltinPrimitiveRewriter.java:192-200`, `NamingCzar.java:497-506`). Rung K5
  reads those readings from the table's rows (the inventory, trap 7); a move now would edit NN32's, NN64's and
  Char's lines, beyond the section: reported, for the batch after.
- No place decides the mask of a type other than those NN32 has; the mask of `NN8` and `NN16` is
  `SmallIntegers.wrap` over the helper's range, one place. Every binding of the four compiles as NN32's do, through
  `transfer`. No coercion into `RR32` or `RR64`, in either library or a test's expectation: `grep` of
  `coerce(x: \(ZZ8\|ZZ16\|NN8\|NN16\))` on `RR32` and `RR64` finds none; the tests write `asRR64`.

## Points to report and items left open

Every point of the section's list that the rung reaches is REPORT.md's (sections 1, 2, 8, 11, 13 and 14) with the
corrections above; none holds the push: no step taken cannot be undone or acts against a decision on record. Beside
them:

- Paths beyond the section's list of files, each a place that names `NN32` by its name and so owed a row by step 2:
  `Library/ReflectiveQuickCheck.fss:161-164` (the reflective generator's table, whose missing rows failed
  ReflectiveQuickCheckTest), `ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/LibraryNames.java:34`,
  `compiler/nativeInterface/FortressMethodAdapter.java:178-181`, `runtimeSystem/Naming.java:367-370`,
  `nativeHelpers/equalityRule.java:47-50`; and `explorations/compile-ladder/gate/suite-compiled.tsv` (three programs
  on step 7's list). The skeptic's case went into an existing family outside the rung's own tests,
  `ProjectFortress/tests/NumeralCoercionBodyWalk.fss` (fork X18).
- Settled fixes for the batch after, from the drift check: the four types' ranges held in four layers as `NN32`'s
  are (`simpleByteArith.java:12` and siblings, `Numerals.java:250-255`, `CoercionOracle.scala:682-685`,
  `CoercionDesugarer.scala:43-46`), for the representation table (rung C1, P-196); the transfer helpers' names
  composed in `BuiltinPrimitiveRewriter.java:176-206` and matched in `NamingCzar.java:497-510`, as `NN32`'s are, for
  rung K5. Each move edits `NN32`'s rows, beyond this section.
- The worker's four settled fixes (array1, array2 and the norm at the four types; `IntLiteral`'s unbound glue; the
  sentences made false; IntegerConversionsWalk and WrapOperatorsRungD on step 7's list after R-1293 and R-1277)
  stand as the worker gives them. No fork or ask is new: the eight float edges are review-queue items 21 and 281's,
  owed by NEW-I-1.

## Verdict

Approved: the rung is right with the skeptic's commits, none contested.
