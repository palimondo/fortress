# Rung Z2, climb batch 42b: a size's fit to its kind and a size's postfix spelling each decided once, in Naming

- problem: run 1's post-batch review found a size's fit to its kind decided in three places and a size's postfix spelling walked twice (`explorations/reviews/batch-42-review.md:163-172`, section 7, sites 1 and 2)
- spec: `Specification/basic/trait-parameters.tex`, "Nat and Int Parameters": a `nat` parameter appears where a variable of type NN32 can, an `int` parameter where a ZZ32 can; the range is P-40's, as F-140 states it; `Specification/basic/trait-parameters.tex:82-104`
- precedent: `ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java:1272` and `:1289` (`sizeOp`, `sizeCompare`: one function each in Naming, which the checker, walk and the loader reach), followed for both new functions
- deviation: the loader lower-cases the first letter of the shared words, so that they continue its instance's name as before (`Naming.java:1337`); walk keeps its long's limit past which a size is beyond every kind (`interpreter/evaluator/EvalType.java:476`); none against the specification's spelling
- historical: `ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java:1`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala:1`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvalType.java:1`, all three in the team's last tree, `a874948ac`; the team's line `EvalType.java:282` at the base ('Negative nats are unNATural') is deleted

Branch `wip/rung-runtime-size-decisions-once`, base `2350a5d511`. One launch of this role worked the rung. Commits:

| commit | step | files |
|---|---|---|
| `60fef58125` | 1, the guard | `compiler_tests/IntArithBeyondRun.fss`, `.test` (+25) |
| `4acb4c400f` | 2, the fit once | `Naming.java` (+28 -11), `TypeWellFormedChecker.scala` (+13 -22), `EvalType.java` (+11 -10) |
| `afaf2a9446` | 3, the postfix spelling once | `Naming.java` (+76 -49) |
| `f1a4af6baf` | 4, the key respelled | `tests/NatPowerOutOfRangeWalk.test` (+1 -1) |

The source: +128 -92 over the three files (`git diff --numstat 2350a5d511 f1a4af6baf`). Step 3 adds more lines than it removes: the reader's result is a class of five documented fields (`Naming.java:1375-1394`), where the two walks it replaces kept parallel stacks and flags.

## 1. What changed and why

Run 1's rung Z added the class loader's check of a size against its kind beside the checker's and walk's, each with its own bounds and words, and a second stack walk over a size's postfix spelling beside `foldSize`'s. The curator's rule for a consolidation deletes every copy that it replaces and every piece it leaves without a caller (fork X27; the record's section 3, "The rulings on tests written first").

- **The fit.** `Naming.sizeOutOfKind(BigInteger v, String shown, boolean nat, boolean intKind)` (`Naming.java:1309-1317`) answers null where the size fits, else the refusal in the checker's three forms. A nat kind fits `0 <= v <= 4294967295` (`v.signum() >= 0 && v.bitLength() <= 32`), an int kind `-2147483648 <= v <= 2147483647` (`v.bitLength() <= 31`), both kinds or none either; `v` null, a size not computed, fits none. The bounds are no named constants any more: each is a bit length, as the loader's int test already was (`Naming.java:1319` at the base).
- **The postfix spelling.** `Naming.readPostfix(String[] ts, int end, Map<String,String> sizes)` (`Naming.java:1406-1427`) reads a size's postfix spelling into `PostfixSize` entries (`:1375-1394`): the value, the spelling with known names replaced and computed operations folded, the infix form the loader shows, and two flags, open and uncomputed. An operator is one that `sizeOp` computes (`isSizeOperator`, `:1365-1367`) and a comparison one that `sizeCompare` decides (`isSizeComparison`, `:1370-1372`), so the four operators' literals are in `sizeOp` alone. `foldSize` returns the one entry's spelling (`:1436-1441`); `refusedInstance` reads a condition's two sides and compares them (`:1339-1353`).
- **Walk's words** become the shared ones, and the one key that spelled walk's old words is respelled.

## 2. The goal, and what shows it met

The goal: one function decides a size's fit to its kind and words its refusal, and one reader reads a size's postfix spelling; every place calls them; every copy is deleted; no size is accepted or refused otherwise on any path, and only walk's words change. No Fortress program can observe a consolidation that changes no result, so no test came first (the curator's rulings of 2026-12-16; fork X3). What shows it met:

1. **The guard** (`compiler_tests/IntArithBeyondRun`, commit `60fef58125`, its own commit, first), the loader's int kind at its upper bound, passing on the base, on step 2's code and on step 3's (section 5).
2. **The gated tests that hold each path's fit at the kinds' bounds**, passing in the suites on the final code (section 6).
3. **Programs run old against new** (section 9): the checker's and the loader's output identical on the base and the change, walk's only its words.
4. **The count stage** on the base and the change, tables and `run.txt` equal (section 7).
5. **The search** for each copy (section 10): one fit, one reader, in Naming.

## 3. The two functions as made (a point to report)

`ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java`:

- `public static String sizeOutOfKind(java.math.BigInteger v, String shown, boolean nat, boolean intKind)`, `:1309-1317`.
- `private static ArrayList<PostfixSize> readPostfix(String[] ts, int end, Map<String, String> sizes)`, `:1406-1427`, with `private static final class PostfixSize` (`:1375-1394`), `isSizeOperator` (`:1365-1367`) and `isSizeComparison` (`:1370-1372`). Private: its two callers are in Naming.

Each caller before and after:

| caller | before (base `2350a5d511`) | after |
|---|---|---|
| `Naming.refusedInstance` (the loader, from `InstantiatingClassloader.readAndExpandGenericThing:475`) | its own fit with `NN32_MAX` (`:1299`, `:1317-1320`) and its own stack walk over each condition (`:1322-1357`) | `sizeOutOfKind` (`:1335-1337`); `readPostfix` for each condition's two sides (`:1339-1353`) |
| `Naming.foldSize` (callers: `InstantiationMap.java:394`, `NamingCzar.java:2127`, and compiled code through `CodeGen.computedSizeReference`'s `INVOKESTATIC`, `CodeGen.java:8055`) | its own stack walk (`:1378-1397`) | `readPostfix` (`:1436-1441`); its signature kept |
| `TypeWellFormedChecker.sizeOutOfRange` (the checker) | its own fit with `nn32Max`, `zz32Min`, `zz32Max` (`:168-170`, `:192-198`) and its own three forms of words (`:179-185`) | `Naming.sizeOutOfKind` (`:181-189`) |
| `TypeWellFormedChecker.sizesReadAsValues` (the checker) | `v.compareTo(zz32Max) > 0 && v.compareTo(nn32Max) <= 0` (`:238`) | a nat kind's fit and not an int kind's, by `Naming.sizeOutOfKind` (`:228-229`) |
| `EvalType.bindGenericParameters`, nat (walk) | `l < 0`: 'Negative nats are unNATural: l' (`:280-283`, the team's line); `l > 4294967295L`: walk's own words (`:284-286`) | `Naming.sizeOutOfKind(..., true, false)` (`:281-284`) |
| `EvalType.bindGenericParameters`, int (walk) | `l < Integer.MIN_VALUE \|\| l > Integer.MAX_VALUE`, walk's own words (`:297-299`) | `Naming.sizeOutOfKind(..., false, true)` (`:295-298`) |
| `EvalType.forIntArg`'s `forIntBase` (walk) | `v.bitLength() > 63`, walk's own "either" words (`:476-478`) | the same limit, `Naming.sizeOutOfKind(v, ..., false, false)`'s words (`:474-478`) |
| `EvalType.forIntArg`'s `forIntBinaryOp`, its overflow (walk) | walk's own "either" words, the operation shown (`:517-519`) | `Naming.sizeOutOfKind(null, errorMsg(n), false, false)` (`:517-520`) |

Deleted: `Naming.NN32_MAX` (`:1299`); `refusedInstance`'s stack walk with its own operator literals (`:1332`) and its unused `StringBuilder shown` (`:1325`); `foldSize`'s stack walk with its own operator literals (`:1384`); the checker's `nn32Max`, `zz32Min`, `zz32Max` and its `outOfRange` words (`:168-170`, `:179-185`); walk's literal bounds `4294967295L`, `Integer.MIN_VALUE` and `Integer.MAX_VALUE`, its own words in its three places and the team's 'Negative nats are unNATural' (`EvalType.java:280-299`, `:477`, `:518` at the base). Nothing is left without a caller: a grep of `ProjectFortress/src`, both test corpora and the libraries for `nn32Max`, `zz32M`, `unNATural` and the old words finds none, and for `NN32_MAX` only walk's `Numerals.java:248`, NN32's range as a number type for a numeral, another decision (section 10). Lines added and removed: +128 -92 in the source, +26 -1 in the tests.

Competing declarations: `grep -rlw NAME ProjectFortress/src/com/sun/fortress ProjectFortress/tests ProjectFortress/*_tests Library` for `sizeOutOfKind`, `readPostfix`, `PostfixSize`, `isSizeOperator`, `isSizeComparison` and `IntArithBeyondRun` finds each only in the files that declare or call it.

## 4. Each message before and after, on each path (a point to report)

The checker and the loader: unchanged, byte for byte (section 9: the checker's refusals of `CheckerIntBelow`, `XXXNatRangeChecker`, `XXXNatArithRangeChecker`; the loader's of `LoaderIntBelow`, the guard, `NatArithBeyondRun`, and the three condition probes). The loader's words keep their lower-case 'the' after the instance's name: `IntArithBeyondRun?$sz64?2147483648??...: the static argument 2147483648 is out of range for an int parameter, whose values are those of ZZ32, -2147483648 to 2147483647.`

Walk, each before → after (`run-probes.sh old` and `new`, section 9):

| case | before | after |
|---|---|---|
| nat below 0, `Box[\0 - 1\]` | `Negative nats are unNATural: -1` | `The static argument -1 is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295.` |
| nat above, `Box[\2^32\]` | `Static argument 4294967296 is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295` | `The static argument 4294967296 is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295.` |
| int above, `IBox[\2147483648\]` | `Static argument 2147483648 is out of range for an int parameter, whose values are those of ZZ32, -2147483648 to 2147483647` | `The static argument 2147483648 is out of range for an int parameter, whose values are those of ZZ32, -2147483648 to 2147483647.` |
| int below, `IBox[\0 - 2147483649\]` | `Static argument -2147483649 is out of range for an int parameter, ...` | `The static argument -2147483649 is out of range for an int parameter, whose values are those of ZZ32, -2147483648 to 2147483647.` |
| a literal beyond a long, `Box[\18446744073709551616\]` | `Static argument 18446744073709551616 is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295, and for an int parameter, whose values are those of ZZ32, -2147483648 to 2147483647` | `The static argument 18446744073709551616 is out of range for a nat parameter, whose values are those of NN32, and for an int parameter, whose values are those of ZZ32.` |
| an operation beyond a long, `Box[\2^64\]` | `Static argument 2^64 is out of range for a nat parameter, ... 0 to 4294967295, and for an int parameter, ... -2147483648 to 2147483647` | `The static argument 2^64 is out of range for a nat parameter, whose values are those of NN32, and for an int parameter, whose values are those of ZZ32.` |

The negative exponent's refusal, 'has the negative exponent -1', is walk's arithmetic, not a fit, and stays.

Each test key respelled, before → after: `ProjectFortress/tests/NatPowerOutOfRangeWalk.test:1`, `load_exception_contains=Static argument 4294967296 is out of range for a nat parameter` → `load_exception_contains=The static argument 4294967296 is out of range for a nat parameter` (commit `f1a4af6baf`; the revival's test, `3ba2d005ff`). No other key spells walk's old words: `grep -rln 'unNATural\|Static argument [0-9-]\|out of range for a nat\|out of range for an int'` over `ProjectFortress`, `Library`, `Specification`, `SpecData` and `.claude`, the source aside, finds `XXXNatRangeChecker.test`, `XXXNatArithRangeChecker.test` and `NatArithBeyondRun.test` (the checker's and the loader's words, unchanged), `NatPowerOverflowWalk.test` (`is out of range for a nat parameter`, which the new words hold) and the respelled key. The suites showed no other (section 6). No team test spells walk's words.

## 5. The guard, and the gated tests of each bound (a point to report)

`compiler_tests/IntArithBeyondRun.fss` and `.test`, modelled on `NatArithBeyondRun`: `next[\int i\](): ZZ64 = sz64[\i + 1\](IBox[\i + 1\](0))` at `next[\2147483647\]()` after `REACHED`. On the base, before any edit (`ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh guardbase ProjectFortress/compiler_tests IntArithBeyondRun.test`, tree `2350a5d511`):

    . run ProjectFortress/compiler_tests/IntArithBeyondRun (1008ms) REACHED
    java.lang.Error: java.lang.Error: IntArithBeyondRun?$sz64?2147483648??$?Arrow?IntArithBeyondRun$IBox?i?,com/sun/fortress/compiler/runtimeValues/FZZ64?: the static argument 2147483648 is out of range for an int parameter, whose values are th
    OK (3 tests)

On step 2's code (`junit.sh guardstep2 ... IntArithBeyondRun.test`, after the build and the library order): `OK (3 tests)`, the same refusal. On step 3's code (`junit.sh guardstep3 ... IntArithBeyondRun.test NatArithBeyondRun.test SizeLoaderConditionCompiled.test SizeConditionsCompiled.test SizeConditionComparisonsCompiled.test ExtendsClauseSizeArithCompiled.test NatArithClass.test NatArithSize.test NatRtBigSize.test`): `OK (25 tests)`. Step 4 changes no code. On the final tree the compiler track of `ant testQuick` ran it again (section 6).

The gated tests that hold each path's fit at the kinds' bounds, run on the final tree in the suites of section 6: walk, `tests/NatBigSizeWalk` (4294967295 accepted), `NatPowerOutOfRangeWalk`, `NatPowerOverflowWalk`, `XXXNatBeyondNN32Walk` (a nat refused above), `XXXIntBeyondZZ32Walk`, `XXXIntBelowZZ32Walk` (an int refused at 2147483648 and -2147483649), `XXXNatArithProductWalk`, `XXXNatArithSumWalk`; the checker, `compiler_tests/NatRtBigSize` (accepted), `XXXNatRangeChecker`, `XXXNatArithRangeChecker` (an int refused at 2147483648, a nat at 4294967296 and 2^5000); the loader, `NatRtBigSize`, `NatArithBeyondRun` (a nat refused at -1), the guard (an int refused at 2147483648); the conditions, `SizeLoaderConditionCompiled`, `SizeConditionsCompiled`, `SizeConditionComparisonsCompiled` and the walk `SizeCondition*` tests. The walk ones also ran alone first (`harness-one.sh tmp/.../h1` on sixteen files, `OK (12 tests)`). The two lower bounds that no gated test holds, the loader's int kind and the checker's int kind at -2147483649, are the skeptic's reserved point; I ran one program of each, old and new (section 9).

## 6. The suites

Each once, on the final code `f1a4af6baf` (`afaf2a9446`'s code with the respelled key), one at a time, the change being in the checker's Scala, walk and the runtime that the checker reads (`tests-running.md`, "When to run a whole suite"):

- `ant testQuick`: `BUILD SUCCESSFUL`, `Total time: 11 minutes 53 seconds`; `fast-compiler` `Tests run: 2149, Failures: 0, Errors: 0`, `fast-othercompiler` `Tests run: 263, Failures: 0, Errors: 0`, `fast-library` `Tests run: 86, Failures: 0, Errors: 0`.
- `ant testOneLibrary`: `BUILD SUCCESSFUL`, `Total time: 6 minutes 59 seconds`; `Tests run: 250, Failures: 0, Errors: 0`.
- `ant testSystem`: `BUILD SUCCESSFUL`, `Total time: 5 minutes 51 seconds`; shards 279, 264, 277 and 264 tests, 1,084 in all, 0 failures, 0 errors.

The demos: the change edits walk (`EvalType.java`), so the skill's demo driver ran once, after the last edit of code (`bash tmp/run-demos.sh tmp/demos`, saved from `rung-team-demos/REPORT.md`, "Commands worked out"): its last line, `demos: 52 run, 52 reached their end`, then `EXIT=0`.

Threads: the loader's refusal, which the class loader runs, ran at four threads in `junit.sh` and the suites, and at one in the probes of section 9 (`FORTRESS_THREADS=1` exported, `bin/fortress run` directly): `LoaderIntBelow`, the three `LoaderCondition*` programs, each the same as on the base. The new functions hold no state. The four-thread atomic runs (`gate.md`), since `refusedInstance` runs where the loader makes an instance's class: `tmp/rung-runtime-size-decisions-once/atomic.sh`, `gate.md`'s loop, printed 72 lines `# atomic <program> run<i> threads=4 PASS`, 24 programs three times each, and no other line.

## 7. The stages, and the checker's timing (a point to report)

Machine: 4 CPUs, `model name: Intel(R) Xeon(R) Processor @ 2.30GHz`, `cpu family: 6`, `model: 167`, `cpu MHz: 2300.000`, booted 2026-12-19 06:20:08, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1`; other agents of the batch ran beside it.

The checker's time (`compiler.md`, "The checker's time"), one session, the same command:

| run | tree | commit | load at start | real | user |
|---|---|---|---|---|---|
| base | `/home/user/fortress-base42b` | `2350a5d511` | 4.42 | 87.4 s | 141.8 s |
| change | this worktree | `f1a4af6baf` | 1.93 | 85.0 s | 137.3 s |

Commands: `time explorations/coordinator/tools/checker-count/run.sh $W/tmp/rung-runtime-size-decisions-once/count/base.txt $W/tmp/rung-runtime-size-decisions-once/count/base`, from the base build with `FORTRESS_HOME` the base build; and the brief's post-edit count, `time explorations/coordinator/tools/checker-count/run.sh tmp/rung-runtime-size-decisions-once/checker-count-postedit.txt tmp/rung-runtime-size-decisions-once/cc-post`, from this tree. The timing is a smoke test; no slowdown shows.

- The base and change tables: `diff count/base.txt checker-count-postedit.txt` prints nothing.
- Their `run.txt` files, each tree's path and scratch replaced by one word: `diff` prints nothing (34 lines each).
- The second pass: one JFR profile of the change's checker (`tmp/.../jfr-count.sh`: the count's java line with `-XX:StartFlightRecording=settings=profile`; a profiled run, not a timed one). 5,095 execution samples; none has `sizeOutOfKind` or `sizeOutOfRange` in its 64 top frames (`jfr print --events jdk.ExecutionSample --stack-depth 64 ... | grep -c 'sizeOutOfKind\|sizeOutOfRange'` prints 0). The profile's top frames (`jfr view hot-methods`): `Walker.walkCases7$` 9.28 %, `Walker.walkCases5` 4.87 %, `Walker.walkCases0` 3.69 %, `BoxesRunTime.equals2` 3.40 %, `Walker.walkCases4` 3.26 %, `Walker.walkCases6` 3.14 %, `Walker.walkCases2` 3.14 %, `ASTGenHelper$.scalaify` 3.08 %. The change's code shows no time, so the pass has no gain to take, and changed nothing: no `pass` run, and `change`'s results stand for it. No memo was added.

The stages against the last landed gate (`explorations/compile-ladder/climb-batch-42/gate/`, `a2c2e06c74`), both on `f1a4af6baf`, the final code; no change of code followed either start:

- The count: `diff explorations/compile-ladder/climb-batch-42/gate/checker-count.txt tmp/.../checker-count-postedit.txt` prints nothing: `#total 0`, `#locations 0`, `#crash none`, every api 0.
- The distance: `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42/gate/distance.txt tmp/.../distance-postedit.txt` prints `DISTANCE SAME   0`; `#total 0`, `#crash none`, `#seconds 139 FortressLibrary 86`. `dist-post/errors.tsv` holds its header alone, as does `explorations/compile-ladder/gate/distance-sites.tsv`: no site moved.

## 8. Where the fix belongs, and the precedent

`explorations/coordinator/map/modules-and-phases.md`, B.11 (the runtime: the loader's rewrites read the names and forms that `runtimeSystem/Naming.java` defines), the feature row of `nat` and `int` parameters in `map/spec-to-implementation.md:233` (walk's `IntNat`, the code generator's spelling in `NamingCzar`), and fork X27 put the one place in `runtimeSystem/Naming`, beside `sizeOp` and `sizeCompare`, which `nodes_util/SizeConditions.java` already calls for the checker and walk (`SizeConditions.java:45`, `:90`, `:246`) and `Formula.foldSize` for the checker (`Formula.scala:106`). The precedent is that pair: run 1's skeptic made the comparisons one in `e5b4228e84`, and its file holds no other copy of either. The class loader runs in every program's JVM, so the function sits where the loader can load it without the checker's classes, as `sizeOp` does.

The ways weighed, for the fit: one function returning the words or null (taken); a boolean `sizeFits` beside a words function, two entries where the brief asks one; the function in `NamingCzar`, the compile-time front, which the loader would reach for a decision that the run time makes (fork X27's way not taken); each place keeping its own words and sharing the bounds (fork X27's way not taken). For the kind: two booleans, as the checker already read its kinds (taken), since walk's literal and the checker's empty kind list both mean "either"; the loader's strings `XL_NAT` and `XL_INTNAT`, which the checker and walk do not hold. For the reader: one result class with the value, the spelling and the shown form, which each caller reads (taken); two readers sharing an operator test, which keeps two walks; the reader public, which no caller outside Naming needs.

## 9. Programs run, old code against new

`tmp/rung-runtime-size-decisions-once/run-probes.sh old|new OUT`: each program run under `timeout -k 5 120`, the old code through `explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base42b <tree>/tmp/rung-runtime-size-decisions-once/old-caches`, the new through this tree's `bin/fortress`, after step 3's build (the walk ones with step 3's code too: step 4 changes no code). The outputs, each line of a source path and the Java stack set aside, compared by `diff`:

- equal, old and new: `CheckerIntBelow` (the checker's int kind below: `IBox[\0-2147483649\]` refused, 'The static argument -2147483649 is out of range for an int parameter, whose values are those of ZZ32, -2147483648 to 2147483647.', `IBox[\0 - 2147483648\]` accepted, 'File CheckerIntBelow.fss has 1 error.'); `LoaderIntBelow` (the loader's int kind below: `prev[\0 - 2147483647\]()` prints -2147483648, `prev[\0 - 2147483648\]()` refused at -2147483649 with the int words, rc 1); `LoaderConditionShown`, `LoaderConditionOneSide`, `LoaderConditionUncomputed` (the loader's condition words, below); walk's `WalkIntBounds` (2147483647, -2147483648, 0 and 4294967295 accepted, PASS), `NatBigSizeWalk` (PASS) and `NatPowerNegativeExponentWalk` ('has the negative exponent -1').
- differing only in walk's words, as section 4 lists: `WalkNatBelow`, `WalkBeyondLong`, `NatPowerOutOfRangeWalk`, `NatPowerOverflowWalk`, `XXXIntBeyondZZ32Walk`, `XXXIntBelowZZ32Walk`, `XXXNatBeyondNN32Walk`; each refused on both at the same place.

The loader's condition words, the same old and new:

    LoaderConditionShown$Two?3,3? does not meet the where clause of its type: 3 + 1) < (3 + 1.
    LoaderConditionOneSide$One?3,3? does not meet the where clause of its type: (3 + 1) < 3.
    LoaderConditionUncomputed$Pow?2? does not meet the where clause of its type: (2^5000) > 0, which is not computed.

The first is a defect, kept by the consolidation and filed (NEW-Z2-1, section 17).

One more, `SizeIntermediateBeyondLong` (`Box[\2^63 - 2^63\]`), echoed 'Expected failure: walk refuses Box[\2^63 - 2^63\] at the overflow of 2^63 in a long, on the base and on the change; the compiled path computes 0, compiles and prints 0 then PASS', walk on the old and new code and the compiled path on the old:

    == old walk
    Static argument 2^63 is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295, and for an int parameter, whose values are those of ZZ32, -2147483648 to 2147483647
    == new walk
    The static argument 2^63 is out of range for a nat parameter, whose values are those of NN32, and for an int parameter, whose values are those of ZZ32.
    == old compile+run
    0
    PASS

A difference of the paths that the change neither makes nor mends: NEW-Z2-2 (section 17).

## 10. The drift check's places (a point to report)

The search, on the final tree: `grep -rn 'out of range for a nat\|out of range for an int\|unNATural\|whose values are those of'`, `grep -rn '4294967295\|NN32_MAX\|nn32Max\|0xFFFFFFFFL\|shiftLeft(32)'`, `grep -rn 'split(.*ENTER'` and `grep -rn 'equals("^")'`, each over `ProjectFortress/src` in `.java` and `.scala`:

- The fit's words: `Naming.java:1313-1316` alone. The checker's other size message, 'The static argument V, which f reads as a value, is out of range for ZZ32, -2147483648 to 2147483647.' (`TypeWellFormedChecker.scala:231-233`), refuses a value, not a size of a kind (F-140's second half); its bound now goes through the fit (`:228-229`), its words stay.
- The kinds' bounds: in `sizeOutOfKind` alone (`:1310-1311`). NN32's range as a number type, for a numeral's fit, stands in three other tables: walk's `interpreter/evaluator/values/Numerals.java:248` (`:617`, `:1176`), the checker's `scala_src/typechecker/CoercionOracle.scala:679-683` and the desugarer's `compiler/desugarer/CoercionDesugarer.scala:39-42`, each with ZZ32, ZZ64 and NN64. They decide a numeral's fit to a number type (P-76, P-172), another thing, which run 1's review did not list; a consolidation of them would edit three files outside this section, for the batch after.
- A walk over a size's postfix spelling: `Naming.readPostfix` alone; `split(ENTER` appears at its two callers (`Naming.java:1341`, `:1438`).
- An operator's spelling: the four in `sizeOp` (`:1273-1276`) and the loader's display of one in `readPostfix` (`:1416`). Two more places beside these decide the same things over syntax trees: `nodes_util/SizeConditions.java:175`, `show`, displays an operation as `readPostfix` does, so the loader's and the other paths' condition words are two displays (which NEW-Z2-1 shows apart); and walk's `interpreter/evaluator/EvalType.java:502-516`, `forIntBinaryOp`, computes a size's operations in a long with its own operator literals beside `sizeOp` (NEW-Z2-2). `SizeConditions.java` is outside this section ("Not:"), and moving walk's arithmetic onto `sizeOp` changes which sizes walk accepts (a fix, test first); both are for the batch after, with their rows. `NodeUtil.isExponentiation` (`nodes_util/NodeUtil.java:1119-1122`), `SyntaxChecker.java:271` and `FortressAstToConcrete.java:1806` read the power's spelling for the parser and the printer, and decide no size.

## 11. Open rows that cite a file edited, and why each stays (P-180; fork X3)

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE`:

- `Naming.java`: none.
- `TypeWellFormedChecker.scala`: R-776 (a call's ill-formed result type reported at the inner of two nested calls, `:50-56`) and R-1010 ('F is not in the kind env', `:310`): neither is a size's fit; both stay.
- `EvalType.java`: R-24 (`T^n` parameter types, `:594-601`), R-26 (dimensions and units, `:320`), R-1337 (a generic method's own size arithmetic in its declared type, `:444`), R-1367 (a dispatch over an `opr` static parameter, `:323-325`): none is a size's fit or its words; all stay.
- `tests/NatPowerOutOfRangeWalk.test`: none.

## 12. What the specification settles, and the sentences the change makes false

The range is settled (F-140, P-40; `trait-parameters.tex`, "Nat and Int Parameters"); the words are fork X27's default. `grep -rn 'unNATural\|out of range for a nat\|out of range for an int\|refusedInstance\|NN32_MAX\|sizeOutOfRange\|foldSize' Specification Documentation` prints nothing: no sentence of the specification names walk's words or the moved code. The Appendix I entries that the section names stay true: the class loader still checks a size against its kind and a type's conditions where it makes an instance's class, through the one function and the one reader (`Specification/appendices/changes.tex:4467-4469`, `:6801-6806`, `:7437-7440`). The rung closes no row, so no `~<row>` grep applies.

One sentence is false at the base already, and the change leaves it so: `Specification/basic/expressions/constant.tex:15-16`, "Of the static expressions in a size, the interpreter computes a sum, a difference, a product and a power exactly", where walk computes them in a long and refuses at its overflow (NEW-Z2-2). The words that make it true: "the interpreter computes a sum, a difference, a product and a power in a 64-bit integer, refusing a size whose operation passes its range, and refuses a power at a negative exponent". Its correction is the gather's or NEW-Z2-2's fix's.

## 13. Points to report reached

- The two functions as made: section 3.
- Each message before and after, on each path; each key respelled: section 4.
- The guard on the base and the final tree, its commit the first; the gated tests of the bounds; the suites: sections 5 and 6.
- The count's and the distance's tables against the last landed gate's: section 7.
- The checker's timing, the tables' and `run.txt` files' comparisons, the second pass: section 7.
- The drift check's places: section 10.
- Each open row that cites a file edited: section 11.
- Each sentence of FACTS, of the skill and of the specification made false: section 14.

None holds the push: every step is reversible and none acts against a decision on record.

## 14. Sentences of FACTS, the skill and the specification

- FACTS: F-140's "The compiled class loader refuses to make a class at a size outside its parameter's kind (`Naming.refusedInstance`; `compiler_tests/NatArithBeyondRun`)" and F-547's "it also refuses an instance whose size is outside its kind (F-140, the range of a size)" stay true; neither names walk's words or a copy. The fact the rung adds goes in record.md.
- The skill: `grep -rn 'unNATural\|NN32_MAX\|sizeOutOfRange\|refusedInstance\|foldSize\|out of range for a nat' .claude/skills` prints nothing; `compiler.md`, "The runtime", "It refuses, with a `java.lang.Error`, an instance whose size is outside its kind or whose type's size condition fails", stays true. None made false.
- The specification: none made false by the change (section 12).

## 15. Decisions

1. **One fit function that returns the refusal's words or null**, `sizeOutOfKind`, with the kind as two booleans. Ways not taken: a boolean fit and a words function apart; the kind as the loader's `XL_` strings; the function in `NamingCzar` (fork X27). Evidence: the checker read its kinds as two booleans already (`TypeWellFormedChecker.scala:177-178` at the base), and walk's two "either" places have no kind.
2. **The bounds as bit lengths**, no named constant: nat `signum() >= 0 && bitLength() <= 32`, int `bitLength() <= 31`, the loader's own int test at the base (`Naming.java:1319`). Way not taken: `NN32_MAX` and the ZZ32 bounds kept as Naming's constants, which the brief deletes.
3. **The loader keeps its words exactly**, by lower-casing the shared sentence's first letter after its instance's name (`Naming.java:1336-1337`). Ways not taken: the loader's message in the checker's capital ('X: The static argument ...'), a change of the loader's words that the section rules out ("only walk's wording changes"); the shared words in lower case, the checker's and walk's capitalising.
4. **Walk keeps its long's limit** at `forIntBase` (`bitLength() > 63`) and the overflow at `forIntBinaryOp`, now in the shared "either" words, a size not computed. Way not taken: the fit itself at `forIntBase`, which would refuse `Box[\5000000000 - 4000000000\]`, whose value fits and which both paths run (a probe, `SizeLiteralBeyondKindFolds`, `sz(Box[\5000000000 - 4000000000\](0))`, under walk and compiled on the change: `1000000000`, then `PASS`, on each): a changed result.
5. **`sizesReadAsValues` reads the one fit** (`TypeWellFormedChecker.scala:228-229`), so that the checker's constants go. Way not taken: `nn32Max` and `zz32Max` kept for it, a kind's bound left in the checker, which the drift check counts. Its own words, for a value, stay.
6. **The reader returns entries of value, spelling and shown form, and the loader keeps its display, its outer-parenthesis strip included** (`Naming.java:1349-1350`), so that every message is as before. Way not taken: the loader's display made `SizeConditions.show`'s, which mends NEW-Z2-1 and changes the loader's words where a side is an operation: a fix, test first, outside a consolidation.
7. **A condition that is not two sides and a comparison is passed over** (`Naming.java:1344`), as the old walk passed over one whose last token it could not read (it read it as an unknown name, so open). `NamingCzar.addSizeConditions` writes only that form (`NamingCzar.java:2191-2199`), so no program reaches the difference: the old walk also compared the top two of more than two sides, and refused a "condition" with no comparison where an operation was not computed, neither of which NamingCzar spells.
8. **An operand is a numeral before a name is looked up** in both readers' place; `foldSize` looked the name up first. A static parameter's name is never a numeral, so no spelling reads otherwise.
9. **Step 10's list of one program** (section 16): the one program whose key the change respells. Way not taken: every walk program with a size refusal key, whose compiled results the change does not move.

## 16. The interpreter's suite on the compiled path (step 10)

The change makes no compiled result differ, but it respells `tests/NatPowerOutOfRangeWalk.test`'s key into the words the checker already gives for `Box[\2^32\]`, so the program's compile refusal now meets its key. The list `tmp/rung-runtime-size-decisions-once/suite-list.tsv` holds it under each library; `explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-runtime-size-decisions-once/suite-list.tsv - tmp/rung-runtime-size-decisions-once/suite tmp/rung-runtime-size-decisions-once/suite-out`:

    LISTED	2	PASS 2	FAIL 0	LEAVES 0	GONE 0
    CANDIDATES	0	JOINS 0
    tests/NatPowerOutOfRangeWalk.fss	prelude	listed	PASS	refused at compile as its .test names
    tests/NatPowerOutOfRangeWalk.fss	one	listed	PASS	refused at compile as its .test names

So it joins `explorations/compile-ladder/gate/suite-compiled.tsv` under the one library (`5cf19a0efc`). No other program of `tests/` that the list does not hold can pass by this change: every compiled result is as before (section 9), and the one key respelled is this program's. `NatPowerOverflowWalk`, whose key the checker's words for `Box[\2^64\]` already held before the change, is no program that this change makes pass, and I did not try it.

## 17. Defects and their homes

- **NEW-Z2-1**, the loader's condition words garbled where both sides are operations ('3 + 1) < (3 + 1.'): home 3, a ledger row with its probe in the notes and no gated test, by fork X18's rule that a case a defect still breaks waits for the rung that fixes it; the specification is silent on the words. Its fix is the one display of a condition (section 10).
- **NEW-Z2-2**, walk refuses a size whose operation passes 2^63 on the way though its value fits, where the compiled path runs it: home 3 likewise, a ledger row with its probe, under fork X18; P-180 makes the difference a defect, and the fix, walk's operations through `sizeOp`, changes which sizes walk accepts, test first.

No other defect measured. Read in the code and not run: none.

## 18. Revival change

None: no rule of the language changes. Walk's words for a size outside its kind are now the checker's and the loader's; the sizes each path accepts and refuses are as before (record.md).
