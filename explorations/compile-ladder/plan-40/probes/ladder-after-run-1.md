<!-- The compiled ladder of plan-38 run again, unchanged, on eaf3b4ebc5, the landing of climb batch 40's run 1 (rungs F, R, Y and M), by its ladder.sh in a worktree seeded from run 1's base build, with each program's verdict at f7f7f7edc4 and now, what moved and which rung's commit moved it, the walls in the order that they now stand with their ledger rows, whether rung M's forms of C4's vocabulary would clear the seven programs of the model's own types, and what stands in front of climb batch 40's run 2 (rungs D, C, N and W). -->

# The compiled ladder to microGPT, after climb batch 40's run 1, on `eaf3b4ebc5`

**The count.** 46 of the ladder's 53 rungs run compiled as written and print what walk prints, 45 at `f7f7f7edc4`; 52 of 53 do when a rung may take another spelling in its own program, 51 at `f7f7f7edc4`. Of the 32 operations of the model's vocabulary, as the ladder's programs write them, 25 run compiled as written, 25 at `f7f7f7edc4`, and 31 as written or with their sizes written in their types, 31 at `f7f7f7edc4`. Of the ladder's 75 programs, 68 run, 67 at `f7f7f7edc4`.

**Against the bound.** The record's line "The ladder:" (`explorations/coordinator/CLIMB-BATCH-40.md:407`, section 2, "The measures") put run 1's bound at rung 51, the file reader, past R-1172, so 46 of 53 and 68 of 75, with the seven programs of the model's own types not moved. The run reaches the bound exactly: rung 51 runs, and no other program moved, forward or back.

**What moved.** One verdict. Rung 51, `W02FileRead`, refused by the checker at R-1172 at `f7f7f7edc4`, now compiles, links and runs, and prints walk's two lines, 'first two lines: emma, olivia; length 6' and 'readLines: 3 lines, the last ava'. Rung Y's commit `8b04e74170` moved it: it fixed R-1172, now `FIXED` in the ledger with its test `one_library_tests/OneLibraryFileRead` (section 4). The other 74 programs keep their verdicts. Walk prints the same bytes as the old code for all 75, and the checker's seven refusals have the same text. No new wall appeared. Rungs F (`e0d4ff0e5e`), R (`3a681df653`) and M (`d093e0bbef`) moved nothing that the ladder shows.

**The wall that stands.** One wall is left, at the checker: the vocabulary's operations as the ladder's seven programs copy them, `diag`, the batched product, the four `rows` and `flat`, no row. These programs copy C4's vocabulary as it stood before rung M. Rung M respelled these operations in C4's own files, and F-58 now counts no site in `FlatArrays`. The ladder's copies keep the old text, so the seven refusals stand, as the record expected. R-1172, the second wall at `f7f7f7edc4`, is gone. The forward step, rung 53, runs to its end and prints walk's four values, `loss = 2.0245645145698967` among them.

**The addition: rung M's forms against the seven.** Each of the seven refusals is a site inside the vocabulary's own operation. Rung M's form of that operation clears it: the checker's sites in C4's `FlatArrays` that rung M's step 3 respelled (`c55b562091`, landed in `d093e0bbef`). None is one of the five sites that rung M leaves to decision D's sized types: those five are model lines with `+`, `-` or `×` between two arrays without sizes. One scratch copy per kind, each a ladder program with rung M's lines in place of its own, passed the checker in all four kinds run. Three of them then ran compiled with walk's lines: rows of a matrix, rows of a rank-3 array, and `flat`. The batched product linked and then died at R-1300, the first row of run 2's rung D. The fifth kind, `Diag`'s product, is the ladder's own `V12bDiagSized`, which runs. `V26Rows2` and `V28Rows3x2` are answered by reading (section 5).

## 1. How it was run

The tree was `/home/user/fortress-ladder40b`, on the branch `ladder-after-batch-40-run-1-2026-12-10` at `eaf3b4ebc5`. It was seeded from run 1's base build, `/home/user/fortress-base40b` (`eaf3b4ebc5`, `git status --porcelain` empty), with this command:

    explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base40b /home/user/fortress-ladder40b ladder-after-batch-40-run-1-2026-12-10 eaf3b4ebc5

It printed 'seeded from /home/user/fortress-base40b (eaf3b4ebc5) in 5 s'. It listed no library source that differs from the base build's commit, and gave no warning that the copied build is the base's.

The base build's `default_repository/caches-one/bytecode_cache` already held the one library's fourteen jars, `fortress.FortressLibrary.jar` among them (written 16:51 UTC), with the build's stamp, `e560e163582e0ecbc61ca87645cc13239c92f85f`. The seeded copy held them too, so no `OneLibraryComponents.test` ran here. Nothing ran in `/home/user/fortress-base40b`, and nothing in the original tree was edited. After the runs, `git status --porcelain` in the worktree printed nothing.

The full run, after the skill's setup lines, in the worktree, from 16:53:48 UTC on 2026-12-10:

    nohup bash -c '( time explorations/compile-ladder/plan-38/probes/ladder.sh . ) > tmp/full.txt 2>&1; echo EXIT=$? >> tmp/full.txt' >/dev/null 2>&1 &

The script's last line, `EXIT=1`, is the status of its last test, as in the five notes before. Walk ran the last program, `W04Forward`, with exit 0, so the check `[ $wrc -ne 0 ]` failed. All 75 programs ran under walk with exit 0.

**The script.** `ladder.sh` is the text that runs 1 to 4 of climb batch 39 ran: `git diff f7f7f7edc4 eaf3b4ebc5 -- explorations/compile-ladder/plan-38/probes` prints nothing. The ladder's programs did not change.

**What changed since `f7f7f7edc4`.** The model's lines did not change. C4's vocabulary changed (`git diff --stat f7f7f7edc4 eaf3b4ebc5 -- explorations/run-c4/src`: `FlatArrays.fsi` and `FlatArrays.fss`, 82 lines in and 32 out, rung M), and so did the APL program's and C5's. No ladder program imports any of them: the ladder imports `File`, `LadderT`, `List` and `NatReflect` only. The library and the implementation changed in 14 files (`git diff --name-only f7f7f7edc4 eaf3b4ebc5 -- ProjectFortress/src Library ProjectFortress/LibraryBuiltin`; each file's commit found by `git log --format=%h f7f7f7edc4..eaf3b4ebc5 -- <file>`):

- rung F (`e0d4ff0e5e`): `compiler/OverloadSet.java`, `compiler/codegen/CodeGen.java` and the new `ClosureTableOrderJUTest.java` beside it;
- rung Y (`8b04e74170`): `Library/File.fsi`, `Library/FileSupport.fsi`, `Library/FileSupport.fss`, `Library/FortressLibrary.fsi`, `Library/FortressLibrary.fss` and `Library/CovariantCollection.fss`;
- rung R (`3a681df653`): `compiler/runtimeValues/ArrowRTTI.java`, `TupleRTTI.java`, `runtimeSystem/Instantiater.java` and `nativeHelpers/stringOps.java`;
- rung M (`d093e0bbef`): `nodes_util/ExprFactory.java`, which both paths' desugarings call.

The rest of `git diff --name-only f7f7f7edc4 eaf3b4ebc5` is the rungs' tests under `ProjectFortress/tests`, `compiler_tests` and `one_library_tests`, Appendix I and the specification's PDF, the revival page under `docs/`, and the record and the skills under `explorations/` and `.claude/`. Among the record's commits are the closes `f428b23f37`, the gather's record `3457e78d24`, the review's corrections `6c796d830f` and the gate's tables `eaf3b4ebc5`. None of these files is a ladder program or a file that one reads.

**The "before", run again.** The files of run 4's ladder are gone with its worktree, `/home/user/fortress-ladder40`, which `git worktree list` no longer shows. So walk's outputs and the checker's refusals at `f7f7f7edc4` were made again on run 4's base build, `/home/user/fortress-base40` (`f7f7f7edc4`, `git status --porcelain` empty before and after). They ran through `old-fortress.sh` with private caches folders in this worktree's `tmp/` (section 7, decision 1), in a copy of the ladder's folder, `ladder-names.txt` with it, one program at a time:

    explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base40 <worktree>/tmp/old-caches P.fss                                   # walk, each of the 75
    FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base40 <worktree>/tmp/old-caches-one compile P.fss   # the 8 that the checker refused at f7f7f7edc4

All 75 old walk runs exited 0, and all 8 old compiles exited 255. `cmp` of each program's old walk output with the `<P>.walk.txt` that `ladder.sh` wrote found no difference in any of the 75. Each tree's path and each program folder's path were replaced with one word, and `diff` then compared each old compile's output with the `<P>.compile.txt` that `ladder.sh` wrote. It printed nothing for the seven that the checker still refuses. For `W02FileRead`, the old output is R-1172's refusal, as the run-4 note quotes it (its section 3, wall 2), and the new one is a clean link.

The machine had 4 CPUs (Intel Xeon Processor @ 2.30 GHz), OpenJDK 25.0.5.1 and `FORTRESS_THREADS=1`, with a load of 0.68 at the start. The full ladder took 16 min 26 s, against 28 min 3 s at `f7f7f7edc4`. This is not a measurement. The old walk runs ran beside the ladder from 16:55:33 to 17:00:56 UTC, and the old compiles to 17:02:00 UTC. The addition's scratch copies (section 5) ran after the ladder, from 17:10:44 to 17:11:41 UTC.

## 2. The ladder, then and now

"Checker" is a refusal by the compiled checker. A rung number with `b` is the other spelling of that rung. The column "at `f7f7f7edc4`" is the "now" column of the run-4 note's section 2 (`plan-39/probes/ladder-after-run-4.md`). In the column "moved by", Y is rung Y's commit `8b04e74170` (section 7, decision 3).

| rung | program | at `f7f7f7edc4` | now | moved by |
|---|---|---|---|---|
| 1 | `L01Hello` | runs | runs | |
| 2 | `L02Arr` | runs | runs | |
| 3 | `L03Dot` | runs | runs | |
| 4 | `L04PrintNum` | runs | runs | |
| 5 | `L05PrintJux` | runs | runs | |
| 6 | `L06Hyper` | runs | runs | |
| 7 | `L07Mat2` | runs | runs | |
| 7b | `L07bMat2Put` | runs | runs | |
| 8 | `L08VecDot` | runs | runs | |
| 9 | `L09VecSum` | runs | runs | |
| 10 | `L10SumArr` | runs | runs | |
| 10b | `L10bSumClause` | runs | runs | |
| 11 | `L11MaxArr` | runs | runs | |
| 11b | `L11bMaxClause` | runs | runs | |
| 12 | `L12Zip` | runs | runs | |
| 13 | `L13Sizes` | runs | runs | |
| 14 | `L14VecArith` | runs | runs | |
| 15 | `L15MatVec` | runs | runs | |
| 16 | `L16MatMul` | runs | runs | |
| 17 | `L17MatT` | runs | runs | |
| 18 | `V01Vec` | runs | runs | |
| 18b | `V01bVecSized` | runs | runs | |
| 19 | `V02Zeros` | runs | runs | |
| 19b | `V02bZerosSized` | runs | runs | |
| 20 | `V03Keys` | runs | runs | |
| 20b | `V03bKeysSized` | runs | runs | |
| 21 | `V04Mat` | runs | runs | |
| 21b | `V04bMatSized` | runs | runs | |
| 22 to 28 | `V05Times`, `V06DivArr`, `V07DivScalar`, `V08Greater`, `V09Sqrt`, `V10Exp`, `V11Log` | runs, each | runs, each | |
| 29 | `V12Diag` | checker, no row | checker, no row | |
| 29b | `V12bDiagSized` | runs | runs | |
| 30 | `V13Transpose` | runs | runs | |
| 31 | `V14Transpose3` | runs | runs | |
| 32 | `V15TransposeOp` | runs | runs | |
| 32b | `V15bTransposeOpApi` | runs | runs | |
| 33 | `V16TransposeOp3` | runs | runs | |
| 33b | `V16bTransposeOp3Api` | runs | runs | |
| 34 | `V17View` | runs | runs | |
| 34b | `V17bViewSized` | runs | runs | |
| 35 | `V18Row` | runs | runs | |
| 36 | `V19Row3` | runs | runs | |
| 37 | `V20Heads` | runs | runs | |
| 37b | `V20bHeadsSized` | runs | runs | |
| 38 | `V21Unheads` | runs | runs | |
| 38b | `V21bUnheadsSized` | runs | runs | |
| 39 | `V22Plane` | runs | runs | |
| 40 | `V23Batched` | checker, no row | checker, no row | |
| 40b | `V23bBatchedSized` | runs | runs | |
| 41 | `V24PlusPlanes` | runs | runs | |
| 42 | `V25Rows` | checker, no row | checker, no row | |
| 42b | `V25bRowsSized` | runs | runs | |
| 43 | `V26Rows2` | checker, no row | checker, no row | |
| 43b | `V26bRows2Sized` | runs | runs | |
| 44 | `V27Rows3` | checker, no row | checker, no row | |
| 44b | `V27bRows3Sized` | runs | runs | |
| 45 | `V28Rows3x2` | checker, no row | checker, no row | |
| 45b | `V28bRows3x2Sized` | runs | runs | |
| 46 | `V29Gather` | runs | runs | |
| 46b | `V29bGatherSized` | runs | runs | |
| 47 | `V30Onehot` | runs | runs | |
| 47b | `V30bOnehotSized` | runs | runs | |
| 48 | `V31Pick` | runs | runs | |
| 48b | `V31bPickSized` | runs | runs | |
| 49 | `V32Flat` | checker, no row | checker, no row | |
| 50 | `W01ParFor` | runs | runs | |
| 51 | `W02FileRead` | checker, R-1172 | runs | Y |
| 52 | `W03Parse` | runs | runs | |
| 52b | `W03bParseNoRange` | runs | runs | |
| 53 | `W04Forward` | runs | runs | |

The run-4 note wrote the seven checker verdicts "checker, F-58, no row". F-58 now counts no site of C4's own vocabulary (section 3), so the verdicts read "checker, no row" here: the same verdicts, with the record's citation brought up to date.

No program stopped at the class loader, so `ladder.sh` ran no second pass with the verifier off.

The 68 programs that run print what walk prints, and each compiled run matches walk's (`same=yes`). For the 67 that ran at `f7f7f7edc4`, walk's output is the same bytes as the old code's. The file reader, the forward step and the parsers print these lines (from each program's `run.txt` that `ladder.sh` wrote, less the JVM's 'Picked up _JAVA_OPTIONS' line):

    W02FileRead:        first two lines: emma, olivia; length 6
                        readLines: 3 lines, the last ava
    W03Parse:           parseFloat(-1.25e2) = -125.0
                        parseFloat(0.0625) = 0.0625
                        parseRow: 3 numbers, out[3] = 30.0          (W03bParseNoRange alike)
    W04Forward:         x1[2,3] = 0.9370378860396469
                        a[1,2,0] = 0.2081695701414838
                        pr[0,1] = 0.1947481131408917
                        loss = 2.0245645145698967

Sources and commands:

- The verdicts now come from `ladder.sh`'s output on the full run of section 1. 68 lines read 'walk=0 compile=0 run=0 same=yes stage=passes'. The other 7 read 'walk=0 compile=255 run=- same=- stage=checker': `V12Diag`, `V23Batched`, `V25Rows`, `V26Rows2`, `V27Rows3`, `V28Rows3x2` and `V32Flat`. The verdicts at `f7f7f7edc4` come from the run-4 note, section 2.
- Walk's outputs and the checker's refusals were compared with the old code's, as section 1 says.

## 3. The walls, in the order that they stand

The first walls of the 75 programs: 68 run, and 7 stop at the checker on the vocabulary's operations as the ladder copies them. Of the 53 rungs as written: 46 run, and 7 stop at that wall. Of the 32 operations as written: 25 run, and 7 stop at the checker (`diag`, the batched product, the four `rows` and `flat`). As written or sized: 31 run, and `flat` alone stops at the checker, since the ladder has no sized spelling of it.

1. **The vocabulary's operations as the ladder copies them, under the checker, no row.** The wall is first met at rung 29, at the checker. Each refusal has the same text as at `f7f7f7edc4`, by the old code's compile (section 1). The first lines, with each program's folder written `DIR`:

        DIR/V12Diag.fss:25:9-92:     Function body has type Array2[\RR64,0,s,0,s2\], but declared return type is Matrix[\RR64,s,s2\].
        DIR/V23Batched.fss:30:23-34: Could not check call to function plane
        DIR/V25Rows.fss:29:22-31:    Could not check call to function row      (V26Rows2 alike)
        DIR/V27Rows3.fss:29:33-46:   Could not check call to function row3     (V28Rows3x2 alike)
        DIR/V32Flat.fss:24:20-25:    Array[\RR64,(ZZ32, ZZ32)\] has no getter called sizes

   The second line of each call's refusal names the cause. For `V25Rows` it reads '[\nat r, nat c\](Matrix[\RR64,r,c\], ZZ32)->Array[\RR64,ZZ32\] is not applicable to an argument of type (Array[\RR64,(ZZ32, ZZ32)\], ZZ32).' The causes are three: an `Array2` body against a declared `Matrix`, a sized view not applicable to the unsized `Array` that the operation itself made, and `sizes` read on an unsized `Array`.

   These were F-58's sites in C4's vocabulary, which each ladder program copies (each program's first line: "(FlatArrays.fss:…), as written"). Rung M's step 3, "the vocabularies' own sites" (`c55b562091`, landed in `d093e0bbef`), respelled them in `explorations/run-c4/src/FlatArrays.fss`. Since then F-58 counts `FlatArrays` 0. Its title now reads 'their vocabularies have no site of their own', and its sites are the models' `+`, `-` and `×` between arrays without sizes, and the loaders' `parseRow`. So this wall is no longer C4's. It is the ladder's own text, which copies the vocabulary as it was before rung M. No change to the implementation can move it, since the checker's refusals stand on the programs' own text (rung M's report, "Decisions", item 2, takes them as the vocabulary's own sites).
   - Programs: 7, which are rungs 29, 40, 42, 43, 44, 45 and 49.
   - Behind it: the sized spellings pass the checker and run to their end, the `b` programs of rungs 29, 40, 42, 43, 44 and 45. Rung 49 has no sized spelling in the ladder. With rung M's forms in place of the ladder's own lines, the scratch copies of section 5 show what stands behind: nothing for `rows` of a matrix, `rows` of a rank-3 array and `flat`, and R-1300 for the batched product. `flat` runs compiled to its end, so R-1279, which the run-4 note named behind rung 49 by reading, no longer stands there: rung R fixed it (`3a681df653`, R-1279 `FIXED`).
   - Model: none of the model's lines. C4's own operations of this wall pass the checker since rung M (F-58). The model's checker wall is now the five model lines of section 5 and the loaders' `parseRow`, and no ladder program writes them.

R-1172, `File` against `FileSupport`, stood second at `f7f7f7edc4`, at rung 51. It is gone: rung 51 runs.

Sources and commands:

- The rows' statuses at `eaf3b4ebc5`, from `explorations/coordinator/tools/facts-extract.sh 'R-1172'`: R-1172 is `FIXED`, 'fixed `8b04e7417`', its reproducer `ProjectFortress/one_library_tests/OneLibraryFileRead.test` (`explorations/fortress-gap-ledger.md:1129`). R-1279 is closed by rung R's commit (`explorations/compile-ladder/climb-batch-40/RECORD.md`, "Rows closed").
- `explorations/coordinator/tools/facts-extract.sh 'F-58'` prints the fact of C4's sites under the checker now: `FlatArrays` 0, counted on `2bf480581b`, the same on `c6e938ed7d`.

## 4. What moved since the last run

- **Verdicts.** One moved: rung 51, `W02FileRead`, from the checker's refusal at R-1172 to running. The counts go from 45 to 46 of 53 rungs as written, from 51 to 52 with another spelling, and from 67 to 68 of 75 programs. The vocabulary's counts, 25 and 31 of 32, do not move, since rung 51 is not one of its operations.
- **Rung Y moved rung 51.** At `f7f7f7edc4` the checker refused the program at its import of `File`: `File`'s `characters()` gave `Generator[\Char\]` where `FileSupport`'s gave `Generator[\String\]` (`Library/FileSupport.fsi:100` at `f7f7f7edc4`). Rung Y's commit, probe B's patch (`compile-ladder/rung-library-loaders-comprehension/REPORT.md`, section 2), gives `FileSupport` the type of `File`'s. It removes `File`'s own redeclarations: `FileReadStream` now declares no member (`Library/File.fsi:22`), and the program's `readLine()` and `close()` are `ReadStream`'s and `Closeable`'s methods (`Library/FileSupport.fsi:45`, `:19`). It also respells `FileSupport`'s getters that were called with `()` as getters (`git diff f7f7f7edc4 eaf3b4ebc5 -- Library/FileSupport.fss`: `r.eof()` to `r.eof`, and so on). `git log --format=%h f7f7f7edc4..eaf3b4ebc5 -- Library/File.fsi Library/FileSupport.fsi Library/FileSupport.fss` prints only `8b04e74170`. `link` now compiles `File` and `FileSupport` with the program: `File.jar` and `FileSupport.jar` are in this worktree's `caches-one/bytecode_cache`, written at 17:09 UTC by rung 51's link.
- **Rung F.** No ladder program passes an overloaded function as a value (R-448, R-1420, R-1421, R-1422), declares a generic functional method (R-1402, R-564, R-565, R-594), or holds a closure table whose order changes what runs. `W04Forward` passes `rmsn` and `sm`, each declared once (`W04Forward.fss:13-14`, `:112`, `:115`, `:117-118`), and runs as before. F's closure-table order (R-996) changes the order of bytes in a component's class. By F's reading it changes no method that runs, and the 68 programs ran on the one library's jars that the base build compiled on F's code.
- **Rung R.** R-1279's form is rung 49's, behind the checker. The scratch copy of `V32Flat` with rung M's line runs it compiled to its end (section 5), which it could not before R's fix. No program reads `ilk` (R-1388), makes an `array` at a tuple element type (R-1371), or makes a dotted call at a pair's elements on a generic trait (R-1368).
- **Rung Y's other rows.** No ladder program writes a comprehension (R-1352; `L12Zip`'s `<|[\ZZ32\] 1, 2, 3 |>` is the list's varargs operator), reads `reverse` (R-1383), adds a number to a `Vector` (R-1342), or makes a matrix at a number type of its own (R-1356) (grep of `plan-38/probes/ladder/*.fss`).
- **Rung M.** Its node factory's change reaches only a `while` clause that binds (R-1401). No `while` of the ladder binds: the seven loops each test a comparison (`W02FileRead.fss:9`, `W03Parse.fss:12`, `:37`, `:41`, `W03bParseNoRange.fss:17`, `:42`, `:46`). Its vocabularies are imported by no ladder program. Walk's bytes of all 75 programs are unchanged.
- **The ledger's names.** R-1172 is `FIXED`. No new wall appeared, and this run added no row.
- **The order now.** One wall: the vocabulary's operations as the ladder copies them. PLAN's phase 4, step 2, named R-1172 among the step's other walls, as climb batch 40's rung Y (`explorations/coordinator/PLAN.md:56` at `eaf3b4ebc5`). That line is now met for the ladder. Step 3 (`PLAN.md:59`) names "the model's own types under the checker", which rung M started. For the ladder that wall is now its own copies (section 3), and for C4 it is the five model lines and `parseRow` (F-58).

## 5. The seven programs and rung M's forms

The question, from the brief: would the declarations that rung M gave C4's vocabulary clear each program's checker refusal, if copied into the program's own copy of the operation? Or is its site one of the five that rung M reports only decision D's sized types clear?

**The five.** Rung M's report lists them in "Reserved points: sites that only a model line clears". Each is a model line with an operator between two arrays without sizes:

- `explorations/run-c4/src/MicroGptFlat.fss:27`, `dy - y (...)`, a `-`;
- `MicroGptFlat.fss:52`, `gather(wte, ids) + gather(wpe, pos)`, a `+`;
- `MicroGptFlat.fss:72`, `beta1 m + (1 - beta1) g`, a `+`;
- `explorations/apl/mg/MicroGptApl.fss:46`, a `-`;
- `MicroGptApl.fss:48`, `p × (dy - (p DOT dy))`, an elementwise `×`.

Behind them stand the products of two matrices or two rank-3 arrays without sizes. Rung M made no declaration for any of these, since each breaks the Meet Rule beside `AdditiveGroup`'s or `MultiplicativeRing`'s operator (F-478; the report's "Decisions", item 7). The brief's list also names "a number times an array". Rung M did declare a number times an array at unsized types, generic in the element type, at each rank (`FlatArrays.fss` and `.fsi` at `eaf3b4ebc5`; F-479), and the report's list of what was not made names `×` between two arrays instead. This section reads the five by the report.

**The answer.** None of the seven sites is one of the five, or of their kind. Each site is a call or a getter inside the vocabulary's own operation, not an operator between two arrays in a model line. Rung M's step 3 respelled each operation inside itself: a result at the function's own static sizes, sizes read from `bounds`, and `Diag`'s product tabulated (the report's "Decisions", item 2). Its step 4 and its skeptic's fix added declarations at unsized types: `DOT`, a number times an array, `view` and `gather` (`2bf480581b`, `c6e938ed7d`). These reach none of the seven sites, and none of the seven programs calls them.

| rung | program | its refusal | rung M's form (`explorations/run-c4/src/FlatArrays.fss` at `eaf3b4ebc5`) | one of the five? | the copy with M's form |
|---|---|---|---|---|---|
| 29 | `V12Diag` | `:25`, `Diag`'s `mul` answers `ivmap`'s `Array2` where it declares a `Matrix` | the product tabulated at its own sizes, `matrix[\RR64,s,s2\]().tabulate(fn (i: ZZ32, j: ZZ32): RR64 => d[i] other[i,j])` (`:42`) | no | the ladder's own `V12bDiagSized` is that copy: runs, `(diag(v) m)[1,2] = 39.0` |
| 40 | `V23Batched` | `:30`, `plane(out, p)` where `out` is an unsized rank-3 `Array` | `plane` answers `Matrix[\RR64,b,c\]` (`:117`); the two arrays share their plane count and inner size, `y: Array3[\RR64,0,a,0,c,0,e\]`; `out = array3[\RR64,a,b,e\]()`; each plane written by `[:] :=` (`:127-133`) | no | passes the checker and links; the run dies at R-1300 |
| 42 | `V25Rows` | `:29`, `row(out, i)` where `out` is an unsized `Array` | `out = matrix[\RR64,r,c\]()`; each row written by `(row(out, i))[:] := f(row(m, i))` (`:142-147`) | no | runs, `rows(f, m)[1,2] = 26.0` |
| 43 | `V26Rows2` | `:29`, as rung 42 | the dyadic form, the same two lines (`:148-153`) | no | not run: by reading, as rung 42 |
| 44 | `V27Rows3` | `:29`, `row3(out, p, i)` where `out` is an unsized `Array` | `out = array3[\RR64,a,b,c\]()`; each row written by `[:] :=` (`:154-159`) | no | runs, `rows(f, t)[1,2,3] = 246.0` |
| 45 | `V28Rows3x2` | `:29`, as rung 44 | the dyadic form, the same two lines (`:160-165`) | no | not run: by reading, as rung 44 |
| 49 | `V32Flat` | `:24`, `m.sizes` on an unsized `Array[\RR64,(ZZ32,ZZ32)\]` | `(r1, c1) = m.bounds.upper` and `(nr, nc) = (r1 + 1, c1 + 1)` (`:184-185`) | no | runs, `|flat(m, n)| = 10, [7] = 1.0` |

`V23Batched` comes nearest to the five. Its body also multiplies two planes, `(plane(x, p)) (plane(y, p))`. As the ladder writes `plane`, its result is an unsized `Array[\RR64,(ZZ32,ZZ32)\]`. So behind the refusal at `plane(out, p)` stands a product of two matrices without sizes, which is of the five's kind. Rung M's form gives `plane` its sized `Matrix` inside the operation, so the product becomes the library's sized one, and neither a model line nor an unsized product is needed.

**The copies.** Each is the ladder's program with the operation's lines replaced by rung M's, and nothing else changed. `diff` of each copy against the ladder's file shows only the lines in the table:

- `V23Batched`: `:25`, `:26`, `:29` and `:30`;
- `V25Rows`: `:28` and `:29`;
- `V27Rows3`: `:28` and `:29`;
- `V32Flat`: `:24`, which becomes two lines.

`V12bDiagSized` differs from `V12Diag` only in its component name, its comment line and its line 25, which is rung M's line 42 word for word (`diff V12Diag.fss V12bDiagSized.fss`). The copies sat in `<worktree>/tmp/addition/` and ran with private caches folders, copies of this worktree's `caches` and `caches-one` made after the ladder ended, so the worktree's caches stayed as the ladder left them (section 7, decision 4). For each copy `P`, from that folder:

    FORTRESS_CACHES=<worktree>/tmp/scratch-caches bin/fortress P.fss                                   # walk
    FORTRESS_LIBRARY=one FORTRESS_CACHES=<worktree>/tmp/scratch-caches-one bin/fortress link P.fss     # the checker, the code generator, the link
    FORTRESS_LIBRARY=one FORTRESS_CACHES=<worktree>/tmp/scratch-caches-one bin/fortress run P          # the run, compared with walk's output by cmp

    V23Batched walk=0 walk-as-ladder=yes compile=0 run=1 same=no
    V25Rows walk=0 walk-as-ladder=yes compile=0 run=0 same=yes
    V27Rows3 walk=0 walk-as-ladder=yes compile=0 run=0 same=yes
    V32Flat walk=0 walk-as-ladder=yes compile=0 run=0 same=yes

"walk-as-ladder" compares each copy's walk output with the ladder program's own (`cmp`). Rung M's forms compute the same values under walk as the ladder's lines, `V23Batched` too: '(x y)[1,2,1] = 248.0'.

**What stands behind the batched product: R-1300.** Compiled, the copy of `V23Batched` dies as it writes the first plane:

    java.lang.IllegalMonitorStateException
    Caused by: java.lang.IllegalMonitorStateException
        at RangeInternals$CompactFullRange2D$RTTIc.lazyInit(.../Library/RangeInternals.fss)
        at RangeInternals$CompactFullRange2D$RTTIc.\=fortress\|FortressLibrary\%Range__1(.../Library/RangeInternals.fss)
        at fortress.FortressLibrary$\=Array?...FRR64,Tuple?...FZZ32,...FZZ32??$DefaultTraitMethods.\=_\{_\}\!=(.../Library/FortressLibrary.fss:2471)
        at fortress.FortressLibrary$\=MutableIndexed?...$DefaultTraitMethods.\=_\{_\}\!=(.../Library/FortressLibrary.fss:2373)
        at V23Batched$\=fn@30\!9-19?2,3,4,2?.apply(.../tmp/addition/V23Batched.fss:30)

The path, read from the trace and the library:

- `(plane(out, p))[:] := …` (`:30` of the copy) is `MutableIndexed`'s whole-range assignment, `self[self.bounds] := v` (`Library/FortressLibrary.fss:2373`).
- That calls `Array`'s ranged assignment, whose `if a0.bounds = s0.bounds then` (`:2471`) dispatches `=` on two ranges of pairs.
- The dispatch reads the static argument of `CompactFullRange2D`, which extends `Range` at a tuple, and the object's RTTI dies in its `lazyInit`.

This is R-1300's claim, "a generic dispatch that reads the static argument of an object extending a generic trait at a tuple … dies in the object's RTTI, 'IllegalMonitorStateException' in its `lazyInit`". Its notes name `CompactFullRange2D` at `seq(m)`, and this is the same object reached by another call. R-1426's handler hides the first error, so this run does not show it. R-1300 is the first row of run 2's rung D (`CLIMB-BATCH-40.md:621`, step 1). The rows of a matrix and of a rank-3 array do not meet it. By reading, and not traced, this is because `row` and `row3` answer one-index views, whose whole-range assignment goes through a range of `ZZ32`.

**For C4, by reading, not run.** C4's own batched product is rung M's form above (`FlatArrays.fss:127-133`), so C4 compiled, once past its checker, would meet R-1300 there too, unless run 2's D fixes it first. Its `rows` and `flat` are the forms that ran here.

## 6. What stands in front of run 2's rungs

Run 2, climb batch 40b, takes rungs D, C, N and W (`explorations/coordinator/CLIMB-BATCH-40.md`, section 4, `:621`, `:655`, `:684`, `:715`) on run 1's landed tree. The record's line "The ladder:" (`:407`) gives no bound for run 2 beyond run 1's.

By this run, no rung of run 2 can move a program forward. The seven refusals stand on the ladder's own text (section 3), and no rung changes a ladder program. So run 2's bound is where run 1 leaves the ladder: 46 of 53 rungs as written, 52 with another spelling, 68 of 75 programs, and 25 and 31 of the vocabulary's 32. These are bounds, not forecasts.

A change of either path elsewhere can show only as a verdict that moves back. `ladder.sh` compares each compiled run's output with walk's, so a change of either path's output shows as `same=no`, a new refusal of the checker as `compile=255`, and a refusal at walk's load as `walk=` other than 0. Their "before" is this note's section 2.

- **D, the code generator's lazy initialisation, bridges, dispatch arms and byte orders (R-1300, R-1357, R-1353, R-1369, R-1212, R-1389, R-1354, R-996's two traced orders, R-1417's sentence).**
  - R-1300 stands behind rung M's form of the batched product (section 5), but no ladder program as written reaches it. `V23Batched` stops at the checker first, and the 68 that run reach no dispatch that dies. D's fix of the `lazyInit` writer reaches every RTTI class, so a change in it would show in the 68.
  - No program reads a `String` through `Indexed` (R-1357). The parsers read `s[i]` and `|s|` on a `String` parameter (`W03Parse.fss:4`).
  - The ladder's one overloaded pair of generic declarations, `LadderT`'s two `transpose` and two `^T` (`LadderT.fss:4`, `:11`, `:12-13`), takes a `Matrix` and an `Array3`, with static parameters that are sizes without bounds. It links and runs (R-1353, R-1212, R-1389).
  - The three programs that open a size, `V17View`, `V20Heads` and `V21Unheads`, return the opening call's value at once (R-1369).
  - The ladder's objects declare `get`, `put`, `init0`, `replica[\U\]` and `Diag`'s `mul[\nat s2\]`, each the trait's own name. `V12bDiagSized` reaches `Diag`'s `mul` compiled and runs (R-1354).
  - R-996's two orders change the bytes of bridges and of a generic function class's local slots, by D's reading no method that runs. R-1417 is a sentence of the specification.
- **C, the checker's overloading and export forms, and the disambiguator's field scope (R-1382, R-1391, R-1395's checker half, R-1366, R-1264, R-1404, R-1405).**
  - No object of the ladder declares a method at a tuple beside one at its elements (R-1382), extends a self-typed trait (R-1391), writes a `where` clause (R-1395) or an `opr` static parameter (R-1366). The grep of `plan-38/probes/ladder/*.fss *.fsi` for `where`, `asif` and `typecase` finds none outside comments.
  - `LadderT`'s component adds to its api only the object `Transposed3`, which overloads no exported member (R-1264).
  - No ladder object declares a field of its own, only its value parameters (an `awk` over the objects' bodies finds no field line), so R-1404 and R-1405 do not reach it. The disambiguator's change, which walk runs too, would show as `walk=` other than 0.
  - One pair to watch: `V05Times` and `W04Forward` declare C4's `×[\I extends Index\](a: Array[\RR64,I\], b: Array[\RR64,I\])` (`V05Times.fss:19`, `W04Forward.fss:6`). F-478 names that pair beside `MultiplicativeRing`'s `TIMES` as breaking the Meet Rule. The checker accepts it across the library by R-918 and walk by R-1427, neither of them a row of run 2. If C's change of the overloading check reached it, it would show as `compile=255` on both.
- **N, the checker's numerals at their meeting (R-1373, R-1381, R-1380, R-1374, R-1375, R-1378, R-1379, R-1362, R-1370, R-1372, R-1396, R-1390, R-1415, R-1416, R-1411).**
  - The ladder's untyped `if`s join a numeral with a value of its default's type, as `if i = j then d[i] else 0.0 end` at `RR64` (`V12Diag.fss:20`), or two numerals of one default (`W03Parse.fss:9`).
  - It writes no pair of numerals of two defaults, no generic identity of a numeral, no folded quotient as an argument, no `RR32`, no `truncate`, no `typecase` and no `asif` (R-1411).
  - It writes no array literal (R-1378, R-1415, R-1416; `L12Zip`'s list is the varargs operator), and no name declared both generic in a size and plain.
  - N changes what the checker accepts and refuses, so a change would show as `compile=255` or `same=no`.
- **W, walk's overloading, getters and numerals (R-1385, R-1386, R-1367, R-1392, R-1393, R-1394, R-1360, R-1361, R-1376, R-1399, R-1384, R-1400, R-1395's walk half, R-1412, R-1413).**
  - The ladder's calls with `()` of a member are methods, not getters: `readLine()` and `close()` (`Library/FileSupport.fsi:45`, `:19`) and `t()`. Since rung Y, `FileSupport` itself calls its getters without `()`, so R-1360's refusal reaches no line that rung 51 runs through.
  - The ladder's top-level declarations that share a name with a functional method of the library are generic: `exp` and `log` at an array beside `Number`'s, `V24PlusPlanes`'s `+` at a `Matrix` and an `Array3`, and the `×` pair above. Walk loads all 75 today. W's changes of the pair check (R-1385, R-1386, R-1367, R-1392 to R-1394) would show a refusal at load as `walk=` other than 0. That includes the `×` pair of `V05Times` and `W04Forward`, which is R-1427's sibling of R-1385 and which C4's own vocabulary holds (`FlatArrays.fss:25`), so microGPT's walk check would show it too.
  - No object's `extends` clause computes a size (R-1361), and no numeral of the ladder rounds to an infinity (R-1376), is a folded quotient at a float parameter (R-1399) or joins a quotient (R-1400), or is alone the body of a function expression (R-1384).
  - The ladder writes no array literal (R-1412, R-1413).

**After climb batch 40.** The record's list of the walls that the next batch would take (`CLIMB-BATCH-40.md`, section 8, "The walls that the next batch would take") holds for the ladder with one change. Its item 2, the model's own types, is now for the ladder its own copies of the pre-M vocabulary. Rung M's forms would take six of them past the checker and to their end, and the seventh to R-1300 (section 5). Whether the ladder takes rung M's forms is a question for the curator (section 7). Its item 4, R-1161 and R-995, stays beside the ladder, which meets neither.

## 7. Decisions, and for the record

- **Decision 1: the "before" made again.** The verdicts at `f7f7f7edc4` are the run-4 note's, not run again. Its comparison files were gone with its worktree, so this run made walk's outputs of all 75 programs, and the checker's refusals of the 8, on run 4's base build through `old-fortress.sh` (section 1), as the run-4 note did for run 3. The alternative was the run-4 note's quotes alone. Rung Y changed the interpreter's library and rung M a phase that walk runs, and the quotes would miss a change outside the quoted lines. No decision of the curator covers the choice.
- **Decision 2: the old refusals by `compile`.** The old code's refusals were made by `fortress compile`, where `ladder.sh` runs `fortress link`, as in the notes before. The refusal is the checker's, on the program's own text. The texts were equal for the seven still refused.
- **Decision 3: what moved rung 51.** This run is of the landed tree only, and no tree with rung Y alone was built for it. That Y moved rung 51 rests on three things:
  - the program's wall at `f7f7f7edc4`, R-1172, whose refusal cites `Library/FileSupport.fsi:100`, a file that only Y's commit changes;
  - R-1172's close by Y's commit;
  - Y's test `one_library_tests/OneLibraryFileRead`, which makes the program's calls, `FileReadStream`, `readLine()` and `close()`, line by line, compiled on Y's branch alone (`compile-ladder/rung-library-loaders-comprehension/REPORT.md`, section 2, '. run ProjectFortress/one_library_tests/OneLibraryFileRead (1433ms) PASS') and on the merged tree (`climb-batch-40/RECORD.md`, '. run ProjectFortress/one_library_tests/OneLibraryFileRead (1795ms) PASS').

  That F, R and M moved no program rests on the 74 unchanged verdicts, the same walk bytes and the same refusals.
- **Decision 4: the addition's kinds and copies.** A kind is one of rung M's repairs: `Diag`'s product, `plane` with the batched product, the rows of a matrix, the rows of a rank-3 array, and `flat`. One copy was made per kind, of the monadic program where a kind has two. `Diag`'s kind needed none, since the ladder's `V12bDiagSized` is that copy line for line. Each copy was linked and run, not only checked, so that what stands behind the checker shows. The copies ran in private caches folders, so the worktree's `caches-one` holds the ladder's jars only. The dyadic programs `V26Rows2` and `V28Rows3x2` are answered by reading: rung M's dyadic forms are the same two lines as the monadic ones. The brief allows one copy per kind. No ladder program in the tree was edited.
- **Decision 5: the five read by rung M's report.** The brief's list of the five names "a number times an array" beside `+` and `-`. Rung M's report names an elementwise `×` between two arrays, and it declared a number times an array at unsized types. Section 5 reads the five from the report's table, and the answer for the seven is the same either way, since none of their sites is an operator between two arrays.
- **Defects.** None new. Every failure is under an open row (R-1300, with R-1426 hiding its first error) or is the ladder's own text. One case is new to R-1300, met here at a place that its notes do not name: compiled on the one library, a whole-range assignment to a matrix, `(plane(out, p))[:] := m`, dies at `CompactFullRange2D`'s RTTI through `Array`'s ranged assignment (`Library/FortressLibrary.fss:2471`, `a0.bounds = s0.bounds`). The scratch copy of `V23Batched` in section 5 shows it, and walk runs the same copy. No row was added or changed: the brief asks for this note only, and R-1300 is run 2's D's.
- **For FACTS.**
  - The ladder's count is this note's, which climb batch 40's run 2 takes as the ladder's "before".
  - The fact: compiled on the one library at `eaf3b4ebc5`, rung M's forms of `rows` over a matrix and over a rank-3 array and of `flat` (`explorations/run-c4/src/FlatArrays.fss:142-147`, `:154-159`, `:184-185`) pass the checker and run with walk's values when copied into the ladder's programs. Its form of the batched product (`:127-133`) passes the checker and dies at R-1300, at the whole-range assignment of a plane.
  - Its limits: the four copies of section 5 only. `V26Rows2` and `V28Rows3x2` and C4 itself are by reading and not run.
  - The choice it guards: a fix of R-1300 whose test is `seq(m)` alone might not reach the ranged assignment's `=` of two ranges of pairs.
  - Evidence: the commands and outputs of section 5, on `eaf3b4ebc5`, on the machine of section 1. Detail: section 5.
- **Commands.**
  - The old code's runs of section 1: two loops over the programs, each `old-fortress.sh` call made in a copy of the ladder's folder under the worktree's `tmp/`.
  - The copies of section 5: each made by a script that replaced the program's lines with the lines of `FlatArrays.fss` at `eaf3b4ebc5`, then run by the three commands quoted there, with `FORTRESS_CACHES` set to copies of the worktree's `default_repository/caches` and `caches-one`, made after the ladder ended. A copy of `caches-one` serves `fortress link` and `fortress run` of a program whose name a ladder program also has, without writing into the ladder's caches.
- **Questions for the curator.** One decision not taken:
  - The question: should the ladder's seven programs follow C4's vocabulary as rung M left it?
  - The sources:
    - Each program's first line says it copies `FlatArrays.fss` "as written".
    - The ladder's note says each rung is one program "written as it stands in the model or in its vocabulary" (`compile-ladder/plan-38/probes/ladder.md`, section 1, of the plan-38 probe).
    - The record's line says "no rung changes a ladder program" (`CLIMB-BATCH-40.md:407`, 10 December).
    - This run's brief says "edit no ladder program in the tree".
    - Rung M's report takes the seven sites as the vocabulary's own (its "Decisions", item 2).
  - The ways:
    - (a) Keep the seven as written. They stay refused for good, since no change to the tree can move them, and the ladder's vocabulary counts measure the vocabulary as it was before rung M.
    - (b) Respell the seven in place with rung M's forms. By section 5, six would then run, four by a run and two by reading, and `V23Batched` would stop at R-1300 until run 2's D. The counts "as written" would then measure C4's vocabulary as it stands.
    - (c) Add rung M's forms as further spellings beside the seven, which keeps the old programs and shows the new forms.
  - Way (a) keeps the current behaviour.

## 8. The worktree's caches

The worktree at `/home/user/fortress-ladder40b` (`eaf3b4ebc5`, `git status --porcelain` empty before this note) holds these caches, each carrying the build's stamp, `e560e163582e0ecbc61ca87645cc13239c92f85f`.

- **`default_repository/caches`.** The seeded copy of the base build's: the prelude's five jars. Walk's entries for its library and the ladder's programs make 92 entries in `interpreter_cache/`.
- **`default_repository/caches-one`.** The one library's fourteen jars, the seeded copy of the base build's. Beside them in `bytecode_cache/` are the ladder's 68 linked programs, `LadderT.jar`, and `File.jar` and `FileSupport.jar`, which rung 51's link wrote: 85 jars in all, and 105 entries in `analyzed_cache/`.
- **`tmp/old-caches` and `tmp/old-caches-one`.** The private caches folders of the old code's runs, scratch. `tmp/scratch-caches` and `tmp/scratch-caches-one` are those of section 5's copies, scratch.
