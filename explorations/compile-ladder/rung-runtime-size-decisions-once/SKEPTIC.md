# Rung Z2, climb batch 42b: the skeptic's check

Head judged: `8e55667c76` (the worker's last commit). One launch of the skeptic's role worked the rung; no earlier `SKEPTIC.md` was on the branch. Verdict: **approved**, with two settled corrections, none contested.

## 1. What I read

- The branch: `REPORT.md` and `record.md` on it (`git cat-file -e HEAD:...` printed "on the branch" for both); seven commits after the base `2350a5d511`, the guard first (`60fef58125`, the two files of `compiler_tests/IntArithBeyondRun` alone), then step 2 (`4acb4c400f`), step 3 (`afaf2a9446`), step 4 (`f1a4af6baf`), the step-7 list line (`5cf19a0efc`) and the report.
- The worker's transcript: every source edit falls between 10:23:34 and 10:28:42 UTC (step 3's `Naming.java` by a script at 10:28:42); the build of step 3 started at 10:28:51 and wrote `Naming.class` at 10:29:33; the guard ran on the base at 10:19:29, before any edit; the suites started at 10:32:56, after step 4's commit; the count stage at 10:58:29 (base) and 11:00:08 (change) and the distance at 11:03:23, all after the last change of code. The worktree's classes are newer than their sources (`Naming.class` 10:29:33, `Naming.java` 10:28:42).
- The diff `git diff 2350a5d511...HEAD -- ProjectFortress/`, line by line, against the section, F-140, F-547, fork X27 and the base's code.

## 2. The count stage, run by me (check 1)

The diff changes the checker's Scala, so I ran the count stage on the base build and on the worker's head in one session (`compiler.md`, "The checker's time", for a reviewer): `time explorations/coordinator/tools/checker-count/run.sh $S/count/base.txt $S/count/base` from `/home/user/fortress-base42b` with `FORTRESS_HOME` the base build, then the same with `change` from this worktree at `8e55667c76` (the code of `f1a4af6baf`). Machine: 4 CPUs, `model name: Intel(R) Xeon(R) Processor @ 2.30GHz`, `cpu family: 6`, `model: 167`, `cpu MHz: 2300.000`, booted 2026-12-19 06:20:08, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1`, load at start 1.56 and 2.64, other agents of the batch beside it.

| run | real | user |
|---|---|---|
| base | 104.0 s | 157.5 s |
| change | 113.3 s | 172.3 s |

The worker's pair was 87.4 s and 85.0 s; mine are of the same size, and the two pairs order the trees oppositely: no slowdown of several times, the smoke test's question. The results:

    diff base.txt change.txt                      -> (nothing)   tables-equal
    diff change.txt <worker's checker-count-postedit.txt> -> (nothing)
    diff base.txt <worker's count/base.txt>        -> (nothing)
    diff run.txt (base) run.txt (change), each tree path and scratch replaced by one word -> (nothing), 34 lines each

`#total 0`, `#locations 0`, `#crash none`. My tables and `run.txt` equal the worker's before its second pass (it changed no code in that pass). The worker's tables against the last landed gate: `diff explorations/compile-ladder/climb-batch-42/gate/checker-count.txt <post-edit table>` prints nothing, and `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42/gate/distance.txt <post-edit distance>` prints `DISTANCE SAME   0`. The report's tables are those of the worker's head; no stage ran after my commits, which change no class (section 9).

## 3. The goal, and the test first (check 2)

No Fortress program can observe the goal, one place for the fit and one for the postfix spelling: every size that is accepted or refused before is accepted or refused after. The one thing a program can observe, walk's words, is the section's step 4, ordered after the change by fork X27 and the curator's rulings of 2026-12-16 (a consolidation takes no test first). So no test was owed first, and none is a defect. What shows the goal met holds: the guard passed on the base before any edit (the worker's run at 10:19:29: `. run ProjectFortress/compiler_tests/IntArithBeyondRun (1008ms) REACHED`, `...: the static argument 2147483648 is out of range for an int parameter, whose values are th`, `OK (3 tests)`) and on steps 2 and 3; the gated tests of the bounds ran in the suites on `f1a4af6baf` (`ant testQuick`, `ant testOneLibrary`, `ant testSystem`, each `BUILD SUCCESSFUL`, `EXIT=0`, no failing count in their logs); my own programs (section 6) find no size accepted or refused otherwise.

## 4. The diff, against the section and the base (check 3)

- **`Naming.sizeOutOfKind`** (`runtimeSystem/Naming.java:1309-1317`). The base's three fits agree with it at every value: a nat `0 <= v <= 4294967295` is `signum() >= 0 && bitLength() <= 32` for a `BigInteger`; an int `-2147483648 <= v <= 2147483647` is `bitLength() <= 31` (the base loader's own int test, `Naming.java:1319` at `2350a5d511`); the checker's "both kinds or none" was `fitsNat || fitsInt` at the base (`TypeWellFormedChecker.scala:194-196` at `2350a5d511`), as now. `v` null fits none, as the checker's `outOfRange` was always `Some` for an uncomputed size. The three forms of words are the checker's, character for character.
- **`refusedInstance`** (`:1326-1355`): the loader's words are as before, its 'the' lower-cased after the instance's name (`:1337`); a kind is tested once per parameter, as before.
- **`readPostfix`** (`:1406-1427`) against the two stack walks it replaces. An operator is a token on which `sizeOp(t, 1, 1)` is not null with two entries on the stack: `+`, `-`, ` ` and `^` (`^` at 1, 1 answers 1), the base's four literals; the base's `i > 0` test is implied by the stack's two entries. A comparison is a token on which `sizeCompare(t, 0, 0)` is not null, the base's test. An operand is known where it is a numeral or a name that `sizes` maps to a numeral, the base's two tests in either order (a static parameter's name is never a numeral). `open` and `uncomputed` propagate through each operation as the base's two global flags did, open first. The spelling, the shown form and the outer-parenthesis strip are the base's. The one reading that differs, a condition whose spelling is not two sides and a comparison, is passed over (`:1344`); `NamingCzar.addSizeConditions` writes only that form (`compiler/NamingCzar.java:2197-2198`), so no program reaches it (section 8).
- **`foldSize`** (`:1436-1441`): its signature is kept, which `CodeGen.computedSizeReference` calls from compiled code (`compiler/codegen/CodeGen.java:8055`).
- **The checker** (`TypeWellFormedChecker.scala:173-190`, `:224-233`): `sizeOutOfRange` calls the fit once where the base folded twice; `sizesReadAsValues` keeps `2^31 <= v <= 2^32 - 1` as "a nat's value and no int's".
- **Walk** (`interpreter/evaluator/EvalType.java:281-284`, `:295-298`, `:474-478`, `:517-520`): each refusal is still an `error`, at the same node; only its words change. `forIntBase` keeps walk's long limit, `bitLength() > 63`, which is no kind's bound.
- Nothing is left without a caller: `isSizeNumeral`, `sizeOp`, `sizeCompare` and `ArrayList` are still read; a grep of `ProjectFortress/src` for `NN32_MAX`, `nn32Max`, `zz32M` and `unNATural` finds only walk's numeral table `interpreter/evaluator/values/Numerals.java:248`, another decision (section 10).

The change is as small as its goal: two functions, a five-field result class whose fields the three callers read, and calls. I found nothing to trim.

## 5. Where it belongs, and the guard (checks 4 and 5)

The two functions sit beside `sizeOp` and `sizeCompare` in `runtimeSystem/Naming`, which the checker and walk already reach through `nodes_util/SizeConditions.java` and the loader directly: fork X27's place, and the precedent run 1's skeptic set in `e5b4228e84`. The class loader loads `Naming` without the checker's classes.

The guard, `compiler_tests/IntArithBeyondRun.fss` and `.test`: one comment line, named by its topic beside `NatArithBeyondRun`, whose form it follows; it reaches the loader's int fit at 2147483648 (the instance `IntArithBeyondRun?$sz64?2147483648...` is refused with the int words), which no other gated test reaches. The compiled checker accepts it (its `compile` case passes), so no `typecheck` run adds anything. It passed on the base and on the head's code.

## 6. My programs, old code against new (check 6)

Each under `timeout -k 5 120`, the old code by `explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base42b <worktree>/tmp/old-caches`, the new by this worktree's `bin/fortress` with a private caches folder; walk, and `compile` then `run` on the prelude; outputs compared after removing Java stack lines. Thirteen programs of mine:

| program | what it holds | compiled, old and new | walk, old to new |
|---|---|---|---|
| `SkLoaderIntLow` | the loader's int kind at its lower bound, `sz[\0 - n\]` at n = 2147483648, then 2147483649 (reserved point) | equal: `-2147483648`, `REACHED`, then `...?$sz?-2147483649??...: the static argument -2147483649 is out of range for an int parameter, whose values are those of ZZ32, -2147483648 to 2147483647.`, rc 1 | `Static argument -2147483649 ... 2147483647` to `The static argument -2147483649 ... 2147483647.` |
| `SkCheckerIntLow` | the checker's int kind at -2147483649 (reserved point), with `(0 - 2)^31`, `(0 - 2)^31 - 1`, `2^31 - 1`, `2^32 - 1`, `0 - 1 + 1`, `(0 - 1) 1` | equal: `File SkCheckerIntLow.fss has 6 errors.`, refusing `IBox[\0-2147483649\]` and `IBox[\0-2^31-1\]` with the int words and `NBox[\0-1 1\]` with the nat words, accepting the rest | the int words, respelled only |
| `SkCondOk` | conditions with a product, a power, a negative numeral, two names, at sizes computed in a generic | equal: `PASS` | `PASS`, equal |
| `SkCondPowFail` | a power's condition failing at the loader | equal: `SkCondPowFail$R?7? does not meet the where clause of its type: ((2^7) - 1) < 100.` | equal: `R[\7\] does not meet the where clause of R: (2^7) - 1 < 100.` |
| `SkCondIntFail` | an int condition with a negative side | equal: `... T?3? does not meet the where clause of its type: (3 - 3) = -1.` | equal |
| `SkCondNamesFail` | a condition of two names | equal: `... U?3,3? does not meet the where clause of its type: 3 < 3.` | equal |
| `SkFoldClass` | `foldSize` naming a class: `Vec[\k + 1\]`, `Vec[\k k - 1\]`, `Vec[\k^2 - 6\]`, `Vec[\k - (k - 3)\]` against `Vec[\3\]` in a `typecase` | equal: `three` four times, `other`, `PASS` | equal |
| `SkWalkBounds` | walk at 0, 4294967295 computed, -2147483648 computed two ways, 2147483647 | refused at compile on both (`assert` at `ZZ64` is not in the prelude) | `PASS`, equal |
| `SkWalkNatDown` | a nat computed to -1 | equal, the nat words at -1 | `Negative nats are unNATural: -1` to `The static argument -1 is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295.` |
| `SkWalkIntViaNat` | an int computed from a nat to -2147483649 | equal to `SkLoaderIntLow` | the int words, respelled only |
| `SkWalkLongTop` | a nat literal 9223372036854775807, a long's top | (walk only) | the nat words, respelled only |
| `SkWalkLongOver` | an int literal past a long | (walk only) | the either words: `... and for an int parameter, whose values are those of ZZ32, -2147483648 to 2147483647` to `... whose values are those of ZZ32.` |
| `SkWalkMulOver` | `NBox[\k k k\]` at k = 3000000 | equal: `...: the static argument 27000000000000000000 is out of range for a nat parameter, ...` | `Static argument k k k is out of range ...` to `The static argument k k k is out of range for a nat parameter, whose values are those of NN32, and for an int parameter, whose values are those of ZZ32.` |

Walk's change also reaches the compiled tests, so I ran under walk, old and new, the 76 programs of `ProjectFortress/compiler_tests/` whose names name sizes (`Nat*`, `XXXNat*`, `Size*`, `IntArith*`, `ExtendsClauseSize*`, `XXXReturnTypeRuleSize*`, `XXXSized*`, `ExclusionSized*`, the `Native*` files aside): 70 print the same, exit code included; four differ only in walk's words (`IntArithBeyondRun`, `NatArithBeyondRun`, `XXXNatArithRangeChecker`, `XXXNatRangeChecker`), and two only in the tree's path in a message (`NatExportChecker`, `SizeAsValueOverflowCompiled`). No program accepts or refuses a size otherwise on either path.

Threads: the diff adds no shared state (the result class's fields are final, its lists local), and the loader's refusal runs where it makes a class; I ran `SkCondOk`, `SkFoldClass`, `SkLoaderIntLow` and `SkCondPowFail` compiled on the new code at `FORTRESS_THREADS=4` as well: the same output as at 1.

Walk and the compiled path disagree in two of these, each in words, not results, and each already filed: `SkWalkMulOver` shows `k k k` under walk where the loader shows the value, since walk cannot compute the size in its long (NEW-Z2-2; its fix computes the value and so names it); `SkCondIntFail`'s loader shows `(3 - 3) = -1.` where walk shows `3 - 3 = 0 - 1.`, the two displays NEW-Z2-1 names (the right side is folded when the code generator spells it, `NamingCzar.java:2127`). The specification is silent on the words.

## 7. The defects' homes and the ledger (checks 7 and 8)

NEW-Z2-1 and NEW-Z2-2 are homed as ledger rows with their probes in the notes, under fork X18's rule that a case a defect still breaks waits for the rung that fixes it; each is old, the same on the base, and the change neither makes nor mends it. Their cited lines read as the notes say (`Naming.java:1350` the strip; `:1357` at `2350a5d511`; `EvalType.java:502-519` walk's long arithmetic). `ledger.py find --open` on `out of range`, `unNATural`, `foldSize`, `refusedInstance`, `where clause of its type`, `size condition`, `nat parameter`, `int parameter`, `2^63` and `size refused walk` prints no row that holds either case. `ledger.py find --open --all --cites` for the four files the rung edits prints R-776 and R-1010 (`TypeWellFormedChecker.scala`) and R-24, R-26, R-1337 and R-1367 (`EvalType.java`), none a size's fit or its words; they stay, as REPORT.md section 11 says. My programs measured no other defect.

## 8. The failure-mode question (check 11)

The change turns no loud failure into a quiet value on any program: every refusal stays an error at its place. One reading is quieter than the base's: a size condition whose spelling is not two sides and a comparison is passed over (`Naming.java:1344`), where the base's walk refused such a spelling if an operation in it was not computed. The code generator writes no such spelling (`NamingCzar.java:2197-2198`), so no program reaches either reading.

## 9. Fixes

1. **`6a17d18439`, a correction of the rung's own comment** (`Naming.java:1305-1307`). It said that a size not computed fits no kind because "an operation that sizeOp does not compute is at least 2^4097"; `sizeOp` also leaves uncomputed a power at a negative exponent (its own comment, `Naming.java:1266-1270`), and walk passes null for an operation beyond its long (`EvalType.java:517-520`). Now: "A size not computed (v null: a power that sizeOp leaves uncomputed, or walk's operation beyond a long) fits no kind." Settled by `sizeOp`'s comment and code (`:1272-1282`). No program observes a comment; what shows the fix right: `javac -g -encoding UTF-8 -source 25 -target 25` of `Naming.java` alone, on the build's class path, before and after the edit, each `cmp` against `ProjectFortress/build/com/sun/fortress/runtimeSystem/` printing `same Naming.class`, `same Naming$PostfixSize.class`, `same Naming$XlationData.class`, `same Naming$XlationData$1.class`: the class files are byte for byte the worker's build, so no code state changed and no suite or stage is owed. The same imprecision in the checker's comment (`TypeWellFormedChecker.scala:168-171`, "a power beyond Naming.sizeOp's exponent, is at least 2^4097") is the base's words, which the rung kept; I left it.
2. **`726deb930c`, a correction of two citations** in REPORT.md and record.md: `PostfixSize` is `Naming.java:1375-1394` and `readPostfix` `:1406-1427` (each cited one line past its closing brace).

Neither is contested: each is settled by the code it describes.

## 10. The drift check

The sites the diff adds or widens, both of the kind "a rewrite that the class loader makes": `Naming.sizeOutOfKind`, the fit of a size to its kind with its words, and `Naming.readPostfix`, the one reader of a size's postfix spelling. For each I searched `ProjectFortress/src` (`.java`, `.scala`) for the thing it decides: the bounds (`4294967295`, `2147483647`, `NN32_MAX`, `nn32Max`, `zz32M`, `Integer.MIN_VALUE`, `Int.MinValue`, `bitLength() <= 31`, `> 31`, `signum`), the words (`out of range for a nat`, `out of range for an int`, `Static argument`, `static argument`, `unNATural`), the postfix spelling (`ENTER`, `split(ENTER`), the operator literals, and the readers of a size's kind (`isNatParam`, `isIntParam`, `KindNat`, `KindInt`, `XL_NAT`, `XL_INTNAT`).

- The kinds' bounds and the refusal's words: `Naming.java:1310-1316` alone. The readers of a kind elsewhere (`scala_src/types/TypeSchemaAnalyzer.scala:637`, `scala_src/types/TypeAnalyzer.scala:921`, `scala_src/overloading/OverloadingOracle.scala:100`, `nodes_util/SizeConditions.java:158`) decide no fit.
- The postfix spelling: read by `readPostfix` alone (`split(ENTER` at its two callers, `Naming.java:1341`, `:1438`); `NamingCzar.java:2088`, `:2095`, `:2127`, `:2197-2198` write it, and decide no fit.
- **A finding the report does not list, for the batch after: whether a size read as a value fits ZZ32 is decided in three places.** The checker's `sizesReadAsValues` now asks the one fit (`TypeWellFormedChecker.scala:228-229`, an int kind's values being ZZ32's); the class loader decides the same by its own `bi.bitLength() <= 31` where it stamps a size read as a value (`runtimeSystem/MethodInstantiater.java:241`), and `FZZ32.makeSize` by `b.bitLength() > 31` where it raises `IntegerOverflow` (`compiler/runtimeValues/FZZ32.java:36`). `MethodInstantiater.java` is K1's file in this run and `FZZ32.java` is outside the section, so the rung is not widened to them: a consolidation for the batch after, both calling the one fit.
- The others the report names, also for the batch after: the loader's display of a condition beside `SizeConditions.show` (`nodes_util/SizeConditions.java:175`; NEW-Z2-1), walk's own long arithmetic of a size with its operator literals beside `sizeOp` (`EvalType.java:502-516`; NEW-Z2-2), and the number types' ranges for a numeral's fit in three tables (`interpreter/evaluator/values/Numerals.java:248`, `scala_src/typechecker/CoercionOracle.scala:679-683`, `compiler/desugarer/CoercionDesugarer.scala:39-42`), a numeral's fit to a number type and not a size's to its kind.

## 11. The report and the record (checks 9 and 10)

The five provenance lines, each opened: `explorations/reviews/batch-42-review.md:163-172` is section 7; `Specification/basic/trait-parameters.tex:82-104` is "Nat and Int Parameters", a nat where an NN32 variable can appear and an int where a ZZ32 can; `Naming.java:1272` and `:1289` are `sizeOp` and `sizeCompare`; `Naming.java:1337` is the lower-cased 'the', `EvalType.java:476` the long's limit; the three files are in `a874948ac`, and `EvalType.java:282` at the base is the team's 'Negative nats are unNATural'. The line counts (`git diff --numstat 2350a5d511 f1a4af6baf`: 11/10, 104/60, 13/22; tests 17, 8, 1/1) match "+128 -92" and "+26 -1". The suites' verdicts, commands and commit are the head's code. No sentence of the specification names walk's words or the moved code (`grep -rn 'unNATural\|Static argument\|out of range for a nat\|out of range for an int' Specification Documentation SpecData` prints nothing); Appendix I's entries on the loader's check stay true. No key of a team test spells walk's old words: the grep of every test folder finds the revival's keys alone, the one respelled. F-140 and F-547 stay true as they read: the loader still refuses through `refusedInstance` and decides conditions through `sizeOp` and `sizeCompare`. The rows' cells meet the template; their status and silent citation follow the ledger's practice for a message (83 open rows are `NEGATIVE-VERIFIED` with a `silent` citation). Revival change: none, as record.md says. Competing declarations: `grep -rlw` over `ProjectFortress/src/com/sun/fortress`, both test corpora, `Library` and `ProjectFortress/LibraryBuiltin` finds `sizeOutOfKind`, `readPostfix`, `PostfixSize`, `isSizeOperator`, `isSizeComparison` and `IntArithBeyondRun` only where declared and called.

## 12. The curator's three criteria (check 12)

- **Could it slow the compiler or the run time needlessly?** No search is added: each reader is one pass over the spelling's tokens, as before, and the fit is two comparisons of a bit length. The reader builds each operation's shown form also for `foldSize`, which spells and does not show; a few short strings for each operation of a size, where `foldSize`'s compiled caller (`CodeGen.computedSizeReference`) already builds a `HashMap` per call, and the loader builds the class's name. The checker's time: section 2, the same within the noise; the worker's JFR profile found none of its 5,095 samples in the moved code.
- **Is it the smallest change that does the job?** Yes: two functions and their calls; each copy is deleted, `NN32_MAX`, the checker's three constants and words, walk's bounds and words, and both stack walks; the result class's five fields each have a reader.
- **Is it correct?** Yes: the fits agree with the base's at every value (section 4), and the 13 programs of mine and the 76 compiled tests under walk find no size accepted or refused otherwise on any path, only walk's words changed (section 6).

## 13. Verdict

Approved. The rung does what its section asks, deletes every copy it replaces, changes no program's result on any path, and changes walk's words to the checker's. My two commits correct a comment of the rung's and two citations; neither changes a class file, and neither is contested.
