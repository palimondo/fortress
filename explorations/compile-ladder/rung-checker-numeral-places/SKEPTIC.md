# Rung N, climb batch 39b: the skeptic's check

Verdict: **approved**. The rung builds the audit's checker mechanism as its section asks, and its ten rows close by their tests. Two defects of the change are fixed, each test first (a division by a zero numeral bound as an infinity, and an `atomic` expression's numeral out of range not refused), one trim is made, and the record is corrected. No fix is contested. One launch of this role worked the rung.

Heads: the worker left `7b625fd127` (code `59d9b7f1e2`); after the skeptic, the commit of this file, which follows `4f2e8f58eb`. The skeptic's commits: `ec72a130e1` (fix 1), `9b3313e1dd` (trim), `1865a4c1fc` (fix 2), `4f2e8f58eb` (corrections: tests of deferred defects, REPORT.md and record.md), and this file.

Machine for every run below: 4 CPUs, Intel Xeon @ 2.30GHz, OpenJDK 25, `FORTRESS_THREADS=1` unless named, other rungs' agents running beside it; every run under `nice -n 19`.

## 1. The count stage

The rung changes the compiled checker's Scala, so I ran the count stage on the base build and on the worker's head in one session, as `compiler.md`, "The checker's time", gives a reviewer (the worker made no code change in its second pass, so its `change` run is the one to equal).

    cd /home/user/fortress-base39b ; ... N=base ; time explorations/coordinator/tools/checker-count/run.sh $W/count/$N.txt $W/count/$N
        real	1m25.144s
    cd /home/user/fortress-checker-numeral-places ; ... N=head ; (same)
        real	1m30.172s
    diff base.txt head.txt                       -> nothing; #total 0, #locations 0, #crash none
    diff base.norm head.norm                     -> nothing (run.txt, each tree's path replaced by TREE, 34 lines)
    diff head.txt, the worker's change table      -> nothing
    diff head.norm, the worker's change run.txt   -> nothing

My times, 85.1 s and 90.2 s, are the worker's, 79.1 s (base) and 78.4 s (`change`) to 90.8 s (final), in order of size. The worker's count and distance stages on `59d9b7f1e2` started at 09:11:56 and 09:13:34 (transcript calls `ePGYHW`, `8QapGb`), after its last code edit at 09:10:40 (`X3Ue43`); the tables the report declares are those of its head. I ran no stage after my fixes: the gate's tables on the merged tree are the record.

## 2. Test first, in the worker's transcript

- Step 1 to 4's one-library tests: `Expected failure:` lines for each echoed in call `VLiRnj` (08:13:24), before `junit.sh base1`, on the seeded worktree's base build (its first build is 08:16:01, `tdGmja`); the run printed 'Right-hand side has type Array1[\ZZ32,0,3\], but declared type is Array1[\RR64,0,3\].', 'FAIL: q: QQ = -0.5 is -1/2', `Tests run: 13,  Failures: 11`. `OneLibraryNumeralTypecaseLabel` failed another way than its line stated: the code generator's 'Error trying to close method scope' where the line named a static error or a failed assertion. Its cause was found before the edit (call `spk6Q8`, 08:14:02: the typecase cells alone stop the same way, the numerals at their own types reaching the code generator, R-340's shape) and the report states it; the next run's command (`6LgaW7`) echoed no new line. A cause found, so not a defect; noted.
- `NumeralTypecaseSelector` and `XXXRadixNumeralInfinityRefused`: lines echoed in `tGGisW` (08:14:09), run `base2` failed as stated ('The typecase clause, ZZ32, is unreachable.'; 'Saw failure, but did not satisfy compile_err_contains').
- `PatternMatchingc` (`PaTiT9`, 08:24:55), R-340's three promoted tests (`oDGezp`, 08:46:33), on the old code through `old-fortress.sh`, each with its line, failing as stated.
- `NestedLabelExitNonLastRefused`: line echoed in `JYpwrU` (09:10:31), red on `0a47473db0` with 'java.util.NoSuchElementException: None.get', before the fix of 09:10:40.
- Passing: `ant testQuick` and `ant testOneLibrary` on `59d9b7f1e2`, finished 09:27 and 09:31, after the last code edit. The report's lines match the logs.

## 3. The diff

Read line by line against the section, P-173, P-174, P-46, P-172 and the audit's two sections. The leaf (`Misc.numeralAt`), the array literal's element type, `try`/`atomic`/`tryatomic`, the selector's default, the comprehension's instance, `numeralMeeting` with `resultLeaves`, the `if` winner's range filter, `infiniteDefaults` and `foldedQuotientAt` do what REPORT.md says. Where I differ:

- `foldedQuotientAt` converted any `n / d` of numerals at a float type, a division by zero too (finding 1, fixed).
- The rung's step 5 added a `typecase` and a `label` to `outOfRangeAt`, not the `atomic` and `tryatomic` expressions its step 2 passes the expected type to (finding 2, fixed).
- `CoercionOracle.scala`: `signedConstant` and `exactFloat` were inserted between `numberTarget`'s doc comment and its definition (trim).
- Decision 3 leaves the meeting rule without a fallback for a typed value of a type unrelated to the numeral's default. The section's step 3 asks for "the narrowest type that holds every numeral and every typed value"; my program shows a valid program refused there (finding 3, recorded: NEW-N-2). The worker's account of its decision is unchanged.
- Decision 6's form converts a folded quotient only where both operands are exact in the float type and only at a place checked against its type; my programs show both limits as refusals (finding 4, recorded: NEW-N-3).

## 4. My programs, old against new

My programs are scratch, not committed; each ran under `timeout -k 5 120`. The rung's build: `FORTRESS_LIBRARY=one FORTRESS_CACHES=<a copy of the head's ProjectFortress/test-caches/fast-onelibrary> bin/fortress compile P.fss`, then `bin/fortress run P` (the prelude: a copy of `fast-compiler`, no `FORTRESS_LIBRARY`). The old code: `old-fortress.sh /home/user/fortress-base39b <private caches> compile P.fss`, with `FORTRESS_LIBRARY=one` compile only, since no old jars of the one library exist, and under the prelude compile and `run P`. Walk: `old-fortress.sh /home/user/fortress-base39b <private caches> P.fss`, the base's walk, which the rung does not change.

| program | construct | rung's build | old code | walk |
|---|---|---|---|---|
| `SkQuotZero` | `a: RR64 = 1/0` | compiled, prints 'a Infinity' (finding 1) | 'Right-hand side has type QQ, but declared type is RR64.' | 'RHS expression type Ratio is not assignable to LHS type RR64' |
| `SkQuotZero32` | `b: RR32 = 1/0.0` | prints 'b Infinity' (finding 1) | 'Right-hand side has type RR64, but declared type is RR32.' | refused at run time |
| `SkQuot` | `RR32 = 7/2`, `RR64 = -7/2`, `1/3`, `6/4`, `RR32 = 1/3` | '3.5', '-3.5', '0.3333333333333333', '1.5', '0.33333334' | five refusals 'has type QQ' | |
| `SkQuotArg`, `SkQuotBig` | `f(7/2)`, `RR64 = 9007199254740993/2` | refused (finding 4) | | refused |
| `SkArr`, `SkArrBad`, `SkArrNeg` | literals at `RR64[2,2]`, `QQ[3]` with `-0.5`, `ZZ64[2]`, `NN32[2]` | accepted (typecheck; `-0.5` by compile, to R-1245's wall) | refused | |
| `SkSel` | selectors `3000000000`, `2.5`, `-3`, `7/2`; `RR64 = try 1`, `atomic 1`, `QQ = atomic do 0.5 end` | 'ZZ64', 'RR64', 'ZZ32', 'QQ', 'RR64 1.0', 'RR64 1.0', 'QQ 1/2' | refused, 'unreachable' | same values |
| `SkMeet`, `SkMeetT` | joins and generics | `w1` ZZ64, `w2` RR64, `g4 = pickb(r32, 2.5)` RR32, `<\| k64, 1 \|>` `List[\ZZ64\]` | `<\| k64, 1 \|>` `List[\OR(ZZ64,NaturalNumeral[\1,10,1\])\]` | `w1`, `w2` ZZ32, `g4` RR64, list element ZZ32: walk's rows (R-1296, R-1317, R-1319, R-1320), rung W's |
| `SkMixed`, `SkMixSel` | `if c then k32 else 2.5 end`, `if c then "s" else 1 end` | typed `OR(RadixPointNumeral[\2,1,10,25\],ZZ32)`, `OR(NaturalNumeral[\1,10,1\],String)`; as selectors 'The typecase clause, ZZ32, is unreachable.' (finding 3) | the same | 's1 ZZ32', 's2 RR64' |
| `SkNegQ` | negated numerals at `QQ`: argument, return, `var`, field, tuple binding, `-0`, `if`; `ZZ32 = -2147483648`, `ZZ`, `RR32` | '-1/2', '-3', '-1/4', '-1', '-3/4', '-1 -1/2', '0', '-1/2', '-2147483648', '-12345678901234567890', '-1.5' | compiles | the same values |
| `SkInf`, `SkInfOp` | a 309-digit `.0` numeral at `QQ`: binding, argument, operand, generic | accepted, values right; at an operator's numeral parameter both codes refuse the static argument 'Ill-formed' | | |
| `SkComp`, `SkCompT`, `SkSet` | comprehensions at `List[\ZZ64\]`, `List[\RR64\]` of `j: ZZ32`, `Set[\ZZ64\]` | accepted; the typed body `j` converts at `RR64` (walk's '1.0'); the list's run dies at R-1352 | refused | |
| `SkOwn` | a program's numeral type `Tally` from a `typecase`, a `label`, a `try`, an `atomic`, an `if` of negated numerals (prelude) | '3', '5', '7', '9', '-2' | 'Error trying to close method scope' (R-340) | the same values |
| `SkLbl` | nested labels with numeral exits | 'a ZZ32 4', 'b QQ -1/2', 'c ZZ64 1' | R-340's crash | `c` ZZ32: rung W's |
| `SkRange`, `SkAtomRange` | out of range in result positions | `NN32 = atomic -1` and `atomic 4294967296` compiled and died with `VerifyError` (finding 2) | the same | |
| `PMc` | `Compiled7.PatternMatching.c.fss`, a gated team program | typecheck accepts | 'The typecase clause, Pattern at ...:30.10, is unreachable.' | |

`SkSel`, `SkNegQ` (a `var`, a field, `atomic`) ran at `FORTRESS_THREADS=1` and `=4` with the same output. The two reserved points: a program of the gated tracks the checker now accepts, `PMc` above; a declaration of the library that a numeral now reaches at another type, `opr <|[\E\] xs: E... |>` (`Library/List.fsi:114`) at `E = ZZ64` for `<| k64, 1 |>`, where the old code instantiated it at `OR(ZZ64,NaturalNumeral[\1,10,1\])` (`SkMeetT`).

## 5. Findings and fixes

1. **Defect of the change: a division by a zero numeral at a declared float type bound an infinity.** `foldedQuotientAt` (`STypeChecker.scala`) took `1/0` at `RR64` and `1/0.0` at `RR32` as folded quotients; the fold leaves a division by zero as written, with no exact value (F-339, "Both paths fold ...": "it leaves ... a division by zero", `explorations/coordinator/FACTS.md:271`), and the section converts "a quotient of two numerals that the fold leaves" from "its exact value" (`explorations/coordinator/CLIMB-BATCH-39.md:987`). Settled by those two sentences. Fix `ec72a130e1`: the denominator must not be zero. Test `one_library_tests/OneLibraryDivisionByZeroAtFloatRefused` (`XXXOneLibraryDivisionByZeroAtFloatRefused.test`). On the worker's head, after `echo "Expected failure: XXXOneLibraryDivisionByZeroAtFloatRefused: on the worker's head the compile passes ..."`, `FORTRESS_LIBRARY=one ONE_JVM=1 junit.sh skhead ProjectFortress/one_library_tests XXXOneLibraryDivisionByZeroAtFloatRefused.test`:

        Saw failure, but did not satisfy compile_err_WImatches; expected
        1) ProjectFortress/one_library_tests/OneLibraryDivisionByZeroAtFloatRefused(...)AssertionFailedError: Saw wrong failure. compile
        Tests run: 1,  Failures: 1,  Errors: 0

    After the fix, `junit.sh skfix ...`: 'Right-hand side has type QQ, but declared type is RR64.', 'Right-hand side has type RR64, but declared type is RR32.', ' Saw expected failure'.
2. **Defect of the change: a numeral out of range in an `atomic` or `tryatomic` expression at a typed place was not refused.** The rung's step 5 range-checks a `typecase`'s and a `label`'s results (`outOfRangeAt`); its step 2 passes the expected type into `atomic` and `tryatomic` too, a sibling site in the same function. `viaAtomic(): NN32 = atomic 4294967296` compiled and its run died: 'java.lang.VerifyError: Inconsistent stackmap frames at branch target 3' (`SkAtomRange`, the same at the base). Settled by P-173 ("a numeral outside the type's range is refused statically", `explorations/coordinator/POSITIONS.md:107`) and `Specification/basic/expressions/literals.tex:226`. Fix `1865a4c1fc`: `outOfRangeAt` reads their bodies. Test: `compiler_tests/NumeralJoinBeyondRange` gains `viaAtomic` (line 36) and its key. On the build of `9b3313e1dd` (the worker's head and fix 1, which leaves this path), after `echo "Expected failure: XXXNumeralJoinBeyondRange ... not line 36 ..."`, `ONE_JVM=1 junit.sh skatom1 ProjectFortress/compiler_tests XXXNumeralJoinBeyondRange.test`: 'File NumeralJoinBeyondRange.fss has 9 errors.', 'Saw failure, but did not satisfy compile_err_WImatches', `Tests run: 1,  Failures: 1`. After: 'NumeralJoinBeyondRange.fss:36:28-36: The numeral 4294967296 is out of range for NN32, whose values are 0 to 4294967295.', 'File NumeralJoinBeyondRange.fss has 10 errors.', ' Saw expected failure', `OK (1 test)`.
3. **Deferred, recorded: the meeting rule leaves a numeral's own type beside an unrelated typed value** (pre-existing, also at the base). `if c then "s" else 1 end` is `OR(NaturalNumeral[\1,10,1\],String)`, so `typecase (if pick(false) then "s" else 1 end) of ZZ32 => ...` is refused, 'The typecase clause, ZZ32, is unreachable.', where walk takes the `ZZ32` clause and P-173 gives the numeral its default. Home 2: `compiler_tests/TypecaseSelectorNumeralBesideValue` with `XXXTypecaseSelectorNumeralBesideValue.test`, ' Saw expected failure' (`junit.sh skxxx2`, and in `ant testQuick`); row NEW-N-2 in record.md.
4. **Deferred, recorded: a folded quotient at a float type as an argument, or with an operand wider than the type's precision, is refused.** `f(7/2)` for `f(x: RR64)`: 'RR64->RR64 is not applicable to an argument of type QQ.'; `9007199254740993/2` at `RR64`: 'Function body has type QQ, but declared return type is RR64.' The section converts such a quotient from its exact value at a declared float type, and a parameter type fixes a type (`literals.tex:219-221`). Home 2: `one_library_tests/OneLibraryFoldedQuotientBeyondBinding` with `XXXOneLibraryFoldedQuotientBeyondBinding.test`, ' Saw expected failure' (`junit.sh skxxx1`, and in `ant testOneLibrary`); row NEW-N-3. Its repair needs a correctly rounded quotient beyond 53 bits and the argument path, more than a repair here.
5. **Trim** `9b3313e1dd`: `numberTarget`'s doc comment back above `numberTarget` (`CoercionOracle.scala`).
6. **Corrections** (`4f2e8f58eb`): REPORT.md's and record.md's citations moved to their members' lines (`Functionals.scala:1614` was a blank line, `joinInto` is at `:1616`; `resultLeaves` `:1586`, not `:1584`; `joinInto`'s `typecase` and `label` `:1657`, `:1663`; `preDefault` `:1750` and its groups `:1777`, `:1791`; and the lines my commits moved: `signedConstant` `:621`, `exactFloat` `:631`, `outOfRangeAt`'s `typecase` `:707`, `infiniteDefaults` `:754`, `foldedQuotientAt` `:579`). REPORT.md's account of `tests/typecaseTest.fss`: it loses one refusal, line 45's `ZZ32` clause of `typecase 5 of`, not lines 23 and 24, which stay refused with spans ending in `CompilerBuiltin.fsi`: `fortress compile typecaseTest.fss` under the prelude prints, on the old code, 'typecaseTest.fss:44:11-Compiler internal generated.:0:0:', 'typecaseTest.fss:45:13-Compiler internal generated.:0:0:' and 'File typecaseTest.fss has 8 errors.', and on the rung's build 'typecaseTest.fss:23:7-.../LibraryBuiltin/CompilerBuiltin.fsi:401:16:', 'typecaseTest.fss:24:7-...', 'typecaseTest.fss:44:11-.../CompilerBuiltin.fsi:210:16:', no line 45, and 'File typecaseTest.fss has 7 errors.' The two defects the report gave as "read in the code, no run shows it" now name their runs and homes. record.md's FACTS hand-over gains F-37's and F-373's R-340 sentences, which the promoted tests make false, and the two new rows.

Each fix changes the checker's Scala: `ant testQuick` and `ant testOneLibrary` ran after the last fix (section 7).

## 6. Homes, siblings and names

Every defect the report names has a home (its section "Defects and their homes", corrected). My programs' further departures are walk's, rung W's rows R-1296, R-1317, R-1319 and R-1320 (`SkMeet`, `SkLbl`). The open rows citing the files the rung and I edit are the report's list; my edits add no file. `ledger.py find --open` on "union numeral", "join numeral", "numeral typecase selector" and "quotient" prints no row that holds NEW-N-2's or NEW-N-3's case: R-1316 is walk's binding after the worker's new line, R-1152 is the library's `QQ` to `RR64`. The six row lines of record.md pass `ledger.py check --rows` (each `NEW-N` with a number in its place). No name that the rung or I add has a second declaration in `ProjectFortress/src/com/sun/fortress/` or the test folders.

## 7. Suites after my last fix

On the code of `1865a4c1fc`, after the last edit:

    ant testQuick       BUILD SUCCESSFUL, Total time: 9 minutes 42 seconds
        Tests run: 2027, Failures: 0 (compiler); 86, 0 (library); 263, 0 (othercompiler)
    ant testOneLibrary  BUILD SUCCESSFUL, Total time: 4 minutes 4 seconds
        Tests run: 129, Failures: 0, Errors: 0

(After fix 1 and the trim, before fix 2, the same pair passed: 2027, 86, 263 and 129, each with 0 failures.)

## 8. Points to report the rung reaches

The worker's list, with these additions: the tests promoted (seven, by old and new name in REPORT.md); the team tests respelled, `XXX5r.test:16,18` and `XXXPatternMatchingc.test` to `PatternMatchingc.test`; `Compiled7.PatternMatching.c.fss` now accepted (`PMc`); `tests/typecaseTest.fss` loses line 45's refusal and `tests/newlineTest.fss` line 19's first; `opr <|[\E\]` now instantiated at the typed value's type beside a numeral; the specification's sentence `Specification/appendices/changes.tex:5696-5699`, row~963's clause; `impls/Decls.scala:88`, a file beyond those named. My fixes add two refusals that the base already gave (finding 1) and one the base lacked (finding 2), and four test files in the section's folders.

## 9. Left for the gather

`.claude/skills/fortress-repo/references/compiler.md`, "Traps of the compiled path", states three things this rung makes false: a numeral as a `typecase`'s selector keeps its own type (R-963); a `label` block that ends in a numeral, where an exit gives it a `ZZ32`, stops the code generator (R-340, now `LabelNumeralValueCompiled`); a radix-point numeral at a place that fixes no type that rounds to an infinity gives `Infinity` on the compiled path (R-980, now refused).

## 10. Remarks, no change

- `XXXNestedLabelExitNonLastRefused.test` pins 'Non-last expression in a block has type NaturalNumeral[\1,10,7\]', the type the checker gives a numeral at a place of type `()`; a later default there changes the message.
- `x: NN32[2] = [4294967296 0]` is refused with 'Right-hand side has type Array1[\OR(NaturalNumeral[\10,10,4294967296\],NN32),0,2\] ...', not with the numeral's range message (`SkArrBad`); the base refused it as `Array1[\ZZ64,0,2\]`.
