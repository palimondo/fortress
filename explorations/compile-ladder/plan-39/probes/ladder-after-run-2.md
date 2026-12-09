<!-- The compiled ladder of plan-38 run again, unchanged, on 2f1b01c2d1, the landing of climb batch 39's run 2 (rungs S, N, W and B), by its ladder.sh in a worktree seeded from run 2's base build, with each program's verdict at ed7fe1a9a3 and now, what moved and which rung's commit moved it, the walls in the order that they now stand with their ledger rows, and what stands in front of run 3's rungs D, O, T and V: run 3's "before". -->

# The compiled ladder to microGPT, after climb batch 39's run 2, on `2f1b01c2d1`

**The count.** 45 of the ladder's 53 rungs run compiled as written and print what walk prints, 27 at `ed7fe1a9a3`; 51 of 53 do when a rung may take another spelling in its own program, 34 at `ed7fe1a9a3`. Of the 32 operations of the model's vocabulary (`explorations/run-c4/src/FlatArrays.fsi`), 25 run compiled as written, 11 at `ed7fe1a9a3`, and 31 as written or with their sizes written in their types, 17 at `ed7fe1a9a3`. Of the ladder's 75 programs, 67 run, 38 at `ed7fe1a9a3`.

**Against the forecast.** The record's line "The ladder:" (`explorations/coordinator/CLIMB-BATCH-39.md:716`, section 2, "The measures") bounded run 2 at 45 rungs as written and 51 with another spelling: the 8 rungs whose first wall was R-1171 and the 10 whose first wall was R-1173. The run reaches both bounds: no wall stood behind either, where F-443 warns that one can.

**What moved.** 29 of the 75 programs moved, all forward, none back. They are the 19 whose first wall at `ed7fe1a9a3` was R-1171 and the 10 whose first wall was R-1173. All 29 now run to their end with walk's output. Each move is the work of rung S's commit `c27be39363`. Rungs N (`ea661910b2`), W (`0bd4e6a5ba`) and B (`c156002034`) moved no program. Walk prints the same bytes as at `ed7fe1a9a3` for all 75 programs, and the checker's eight refusals have the same text. No new wall appeared.

**The first wall of the model.** It is now the model's own types under the checker (F-58, P-87, no row): `diag`, the batched product, the four `rows` and `flat` at unsized arrays. 7 of the 75 programs stop there first. R-1172, `File` against `FileSupport`, stands second, at 1 program. Every operation of the vocabulary but `flat` runs with its sizes written in its types. The forward step, rung 53, now runs compiled to its end and prints walk's four values, `loss = 2.0245645145698967` among them. For the milestone, a matrix is now read: the products `m n` and `m.t()` run (rungs 16 and 17), the next ladder programs that the record named (`CLIMB-BATCH-39.md:717`). No rung of run 3 takes either remaining wall.

## 1. How it was run

The tree was `/home/user/fortress-ladder39c`, on the branch `ladder-after-run-2-2026-12-09` at `2f1b01c2d1`. It was seeded from run 2's base build, `/home/user/fortress-base39c` (`2f1b01c2d1`), with `explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base39c /home/user/fortress-ladder39c ladder-after-run-2-2026-12-09 2f1b01c2d1`. The script listed no library source that differs from the base build's commit, and gave no warning that the copied build is the base's. The base build's `default_repository/caches-one` held no jars, so the one library's fourteen components were compiled into the worktree's, from 15:36 UTC:

    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh onelib ProjectFortress/one_library_tests OneLibraryComponents.test

It printed 'OK (14 tests)' after 'Time: 192.318', and exited 0. `caches-one/bytecode_cache/` then held the fourteen jars, `fortress.FortressLibrary.jar` among them. Nothing ran in the base build `/home/user/fortress-base39c`, and nothing in the original tree was edited. After the runs, `git status --porcelain` in the worktree printed nothing.

The full run, after the skill's setup lines, in the worktree, from 15:39:22 UTC on 2026-12-09:

    nohup bash -c '( time explorations/compile-ladder/plan-38/probes/ladder.sh . ) > tmp/full.txt 2>&1; echo EXIT=$? >> tmp/full.txt' >/dev/null 2>&1 &

The script's last line, `EXIT=1`, is the status of its last test, as in the two notes before. Walk ran the last program, `W04Forward`, with exit 0, so the check `[ $wrc -ne 0 ]` failed. All 75 programs ran under walk with exit 0.

**The script.** `ladder.sh` is the text that run 1's ladder ran: `git diff ed7fe1a9a3 2f1b01c2d1 -- explorations/compile-ladder/plan-38/probes` prints nothing. It links each program with `fortress link` (`1a06e1754e`), as the run-1 note's section 1 explains. The ladder's programs did not change.

**What changed since `ed7fe1a9a3`.** C4's model and vocabulary did not change: `git diff --stat ed7fe1a9a3 2f1b01c2d1 -- explorations/run-c4/src` prints nothing. So the plan-38 note's counts of model lines hold here. The library changed in `Library/FortressLibrary.fsi` and `.fss` and `Library/List.fsi` and `.fss` (rung B). The implementation changed in 27 files of `ProjectFortress/src` (`git diff --name-only ed7fe1a9a3 2f1b01c2d1 -- ProjectFortress/src`, and `git show --stat` of each rung's commit):

- rung S: `compiler/OverloadSet.java`, `compiler/codegen/CodeGen.java`, `compiler/codegen/FreeVariables.java` and `runtimeSystem/MethodInstantiater.java`;
- rung N: the checker's `CoercionOracle.scala`, `STypeChecker.scala`, `impls/Decls.scala`, `impls/Functionals.scala` and `impls/Misc.scala`;
- rung B: `compiler/desugarer/AssignmentAndSubscriptDesugarer.scala`, `compiler/desugarer/IntegerLiteralFoldingVisitor.java`, `compiler/phases/PhaseOrder.java` and `nativeHelpers/simpleChar.java`;
- rung W: 14 files of walk under `interpreter/`, among them `Evaluator.java`, `EvaluatorBase.java`, `LHSEvaluator.java`, `values/Numerals.java` and `values/OverloadedFunction.java`.

**The "before", run again.** The files of run 1's ladder are gone with its worktree, `/home/user/fortress-ladder39`, which `git worktree list` no longer shows. So walk's outputs and the checker's refusals at `ed7fe1a9a3` were made again, on run 1's base build `/home/user/fortress-base39b` (`ed7fe1a9a3`, `git status --porcelain` empty), through `old-fortress.sh` with private caches folders in this worktree's `tmp/` (section 6, decision 1). Each program ran from a copy of the ladder's folder under `tmp/`:

    explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39b <worktree>/tmp/old-caches P.fss                                   # walk, each of the 75
    FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39b <worktree>/tmp/old-caches-one compile P.fss   # the 8 that the checker refuses

All 75 old walk runs exited 0, and all 8 old compiles exited 255. `cmp` of each program's old walk output with the `<P>.walk.txt` that `ladder.sh` wrote found no difference in any of the 75. `diff` of each old compile's output with the `<P>.compile.txt` that `ladder.sh` wrote, after replacing each tree's path with one word, printed nothing for any of the 8.

The machine had 4 CPUs (Intel Xeon Processor @ 2.30 GHz), OpenJDK 25.0.5.1 and `FORTRESS_THREADS=1`, with a load of 1.03 at the start. The full ladder took 17 min 15 s, against 15 min 15 s at `ed7fe1a9a3`. This is not a measurement. More programs now link and run to their end (67 against 38), and the old walk run went on beside the ladder from 15:40 to 15:45 UTC. The old compiles ran after the ladder ended.

## 2. The ladder, then and now

"Load" is a class that fails to load with the verifier on. "Run" is a failure at run time. A rung number with `b` is the other spelling of that rung. The column "at `ed7fe1a9a3`" is the "now" column of the run-1 note's section 2 (`plan-39/probes/ladder-after-run-1.md`).

In the column "moved by", S is rung S's commit `c27be39363`, landed from S's branch, whose final code was `ac5c0f3140`. S's own run of the same 29 programs on `ac5c0f3140` printed 'walk=0 compile=0 run=0 same=yes stage=passes' for each (`compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "The ladder"). On S's earlier `43093e1cdd`, 28 passed, and `V20Heads` died at 'NoClassDefFoundError: n#1$RTTIc' until `ac5c0f3140` lifted the limit of six parameters (same section).

| rung | program | at `ed7fe1a9a3` | now | moved by |
|---|---|---|---|---|
| 1 | `L01Hello` | runs | runs | |
| 2 | `L02Arr` | runs | runs | |
| 3 | `L03Dot` | runs | runs | |
| 4 | `L04PrintNum` | runs | runs | |
| 5 | `L05PrintJux` | runs | runs | |
| 6 | `L06Hyper` | runs | runs | |
| 7 | `L07Mat2` | run, R-1171 | **runs** | S |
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
| 16 | `L16MatMul` | run, R-1171 | **runs** | S |
| 17 | `L17MatT` | run, R-1171 | **runs** | S |
| 18 | `V01Vec` | load, R-1173 | **runs** | S |
| 18b | `V01bVecSized` | runs | runs | |
| 19 | `V02Zeros` | load, R-1173 | **runs** | S |
| 19b | `V02bZerosSized` | runs | runs | |
| 20 | `V03Keys` | load, R-1173 | **runs** | S |
| 20b | `V03bKeysSized` | runs | runs | |
| 21 | `V04Mat` | load, R-1173 | **runs** | S |
| 21b | `V04bMatSized` | run, R-1171 | **runs** | S |
| 22 to 28 | `V05Times`, `V06DivArr`, `V07DivScalar`, `V08Greater`, `V09Sqrt`, `V10Exp`, `V11Log` | runs, each | runs, each | |
| 29 | `V12Diag` | checker, F-58, no row | checker, F-58, no row | |
| 29b | `V12bDiagSized` | run, R-1171 | **runs** | S |
| 30 | `V13Transpose` | run, R-1171 | **runs** | S |
| 31 | `V14Transpose3` | runs | runs | |
| 32 | `V15TransposeOp` | run, R-1171 | **runs** | S |
| 32b | `V15bTransposeOpApi` | run, R-1171 | **runs** | S |
| 33 | `V16TransposeOp3` | runs | runs | |
| 33b | `V16bTransposeOp3Api` | runs | runs | |
| 34 | `V17View` | load, R-1173 | **runs** | S |
| 34b | `V17bViewSized` | run, R-1171 | **runs** | S |
| 35 | `V18Row` | run, R-1171 | **runs** | S |
| 36 | `V19Row3` | runs | runs | |
| 37 | `V20Heads` | load, R-1173 | **runs** | S (`ac5c0f3140`'s part of it) |
| 37b | `V20bHeadsSized` | runs | runs | |
| 38 | `V21Unheads` | load, R-1173 | **runs** | S |
| 38b | `V21bUnheadsSized` | run, R-1171 | **runs** | S |
| 39 | `V22Plane` | runs | runs | |
| 40 | `V23Batched` | checker, F-58, no row | checker, F-58, no row | |
| 40b | `V23bBatchedSized` | run, R-1171 | **runs** | S |
| 41 | `V24PlusPlanes` | run, R-1171 | **runs** | S |
| 42 | `V25Rows` | checker, F-58, no row | checker, F-58, no row | |
| 42b | `V25bRowsSized` | run, R-1171 | **runs** | S |
| 43 | `V26Rows2` | checker, F-58, no row | checker, F-58, no row | |
| 43b | `V26bRows2Sized` | run, R-1171 | **runs** | S |
| 44 | `V27Rows3` | checker, F-58, no row | checker, F-58, no row | |
| 44b | `V27bRows3Sized` | runs | runs | |
| 45 | `V28Rows3x2` | checker, F-58, no row | checker, F-58, no row | |
| 45b | `V28bRows3x2Sized` | runs | runs | |
| 46 | `V29Gather` | load, R-1173 | **runs** | S |
| 46b | `V29bGatherSized` | run, R-1171 | **runs** | S |
| 47 | `V30Onehot` | load, R-1173 | **runs** | S |
| 47b | `V30bOnehotSized` | run, R-1171 | **runs** | S |
| 48 | `V31Pick` | load, R-1173 | **runs** | S |
| 48b | `V31bPickSized` | run, R-1171 | **runs** | S |
| 49 | `V32Flat` | checker, F-58, no row | checker, F-58, no row | |
| 50 | `W01ParFor` | runs | runs | |
| 51 | `W02FileRead` | checker, R-1172 | checker, R-1172 | |
| 52 | `W03Parse` | runs | runs | |
| 52b | `W03bParseNoRange` | runs | runs | |
| 53 | `W04Forward` | run, R-1171 | **runs** | S |

No program stopped at the class loader, so `ladder.sh` ran no second pass with the verifier off.

The 29 programs that now run print walk's lines compiled (each program's `run.txt` that `ladder.sh` wrote, less the JVM's 'Picked up _JAVA_OPTIONS' line):

    L07Mat2:            m[1,2] = 12.0
                        m[2,3] = 23.0
    L16MatMul:          (m n)[2,1] = 12.0
    L17MatT:            m.t()[3,1] = 13.0
    V01Vec:             vec(4, f)[3] = 1.5
    V02Zeros:           |zeros(5)| = 5, [4] = 0.0
    V03Keys:            keys(4, f)[3] = 1
    V04Mat:             mat(2, 3, f)[1,2] = 12.0      (V04bMatSized alike)
    V12bDiagSized:      (diag(v) m)[1,2] = 39.0
    V13Transpose:       transpose(m)[2,1] = 13.0
    V15TransposeOp:     (m^T)[2,1] = 13.0             (V15bTransposeOpApi alike)
    V17View:            view(p, 2, 2, 3)[1,2] = 7.0   (V17bViewSized alike)
    V18Row:             row(m, 1)[2] = 13.0
                        m[1,0] after r[0] := 7.0 = 7.0
    V20Heads:           heads(m, 2, 2, 2)[1,0,1] = 3.0
    V21Unheads:         unheads(t, 2)[0,3] = 101.0    (V21bUnheadsSized alike)
    V23bBatchedSized:   (x y)[1,2,1] = 248.0
    V24PlusPlanes:      (m + t)[1,2,3] = 123.5
    V25bRowsSized:      rows(f, m)[1,2] = 26.0
    V26bRows2Sized:     rows(g, m, m)[1,2] = 26.0
    V29Gather:          gather(m, ks)[2,1] = 12.0     (V29bGatherSized alike)
    V30Onehot:          onehot(ks, 4)[2,1] = 1.0, [2,0] = 0.0   (V30bOnehotSized alike)
    V31Pick:            pick(m, ks)[1] = 12.0         (V31bPickSized alike)
    W04Forward:         x1[2,3] = 0.9370378860396469
                        a[1,2,0] = 0.2081695701414838
                        pr[0,1] = 0.1947481131408917
                        loss = 2.0245645145698967

The 38 programs that ran at `ed7fe1a9a3` print what they printed then: their walk output is the same bytes as the old code's, and each compiled run matches walk's (`same=yes`).

Sources and commands:

- The verdicts now come from `ladder.sh`'s output on the full run of section 1. 67 lines read 'walk=0 compile=0 run=0 same=yes stage=passes'. The other 8 read 'walk=0 compile=255 run=- same=- stage=checker', for `V12Diag`, `V23Batched`, `V25Rows`, `V26Rows2`, `V27Rows3`, `V28Rows3x2`, `V32Flat` and `W02FileRead`. The verdicts at `ed7fe1a9a3` come from the run-1 note, section 2.
- Walk's outputs and the checker's refusals were compared with the old code's, as section 1 says.

## 3. The walls, in the order that they stand

Each wall is listed at the rung that meets it first, with its row. Then come the programs that stop at it first, what this run shows behind it, and what of the model stands behind it. The model lines and operations are the plan-38 note's counts (its section 3), since the model and its vocabulary have not changed.

The first walls of the 75 programs: 67 run, 7 stop at the checker on the model's own types, and 1 at R-1172. Of the 53 rungs as written: 45 run, 7 stop at the checker on the model's own types, and 1 at R-1172. Of the 32 operations as written: 25 run, and 7 stop at the checker (`diag`, the batched product, the four `rows` and `flat`). As written or sized: 31 run, and `flat` alone stops at the checker, since the ladder has no sized spelling of it.

1. **The model's own types under the checker, F-58 and P-87, no row.** It is first met at rung 29, at the checker. Each refusal has the same text as at `ed7fe1a9a3`, by the old code's compile (section 1). The first lines are the plan-39 note's, section 3:

        V12Diag.fss:25:9-92:     Function body has type Array2[\RR64,0,s,0,s2\], but declared return type is Matrix[\RR64,s,s2\].
        V23Batched.fss:30:23-34: Could not check call to function plane
        V25Rows.fss:29:22-31:    Could not check call to function row      (V26Rows2 alike)
        V27Rows3.fss:29:33-46:   Could not check call to function row3     (V28Rows3x2 alike)
        V32Flat.fss:24:20-25:    Array[\RR64,(ZZ32, ZZ32)\] has no getter called sizes

   These are F-58's sites in the vocabulary: an `Array2` body against a declared `Matrix`, a sized view not applicable to an unsized `Array`, and `sizes` on an unsized `Array`.
   - Programs: 7, which are rungs 29, 40, 42, 43, 44, 45 and 49.
   - Behind it: the sized spellings pass the checker, and now all six run to their end: the `b` programs of rungs 29, 40, 42, 43, 44 and 45. Rung 49 has no sized spelling in the ladder.
   - Model: the operations `diag`, the batched product, the four `rows` and `flat`. The plan-38 note gives no count of model lines for this wall.
2. **`File` against `FileSupport` under the checker, R-1172.** It is first met at rung 51, at the checker, with the same text as at `ed7fe1a9a3`:

        For characters,
        the return type of FileReadStream->Generator[\Char\] @ Library/File.fsi:84:5-90:8 should be a subtype of the
            return type of FileSupport.ReadStream->Generator[\String\] @ Library/FileSupport.fsi:100:5-106:8

   No spelling passes it while the program imports `File`.
   - Programs: 1, which is rung 51.
   - Model: the loaders, model lines 43 and 83, and all of `FlatData`.

Gone from the ladder since `ed7fe1a9a3`: R-1171 and R-1173.

Sources and commands:

- The rows' statuses at `2f1b01c2d1`, read from `explorations/fortress-gap-ledger.md`: R-1171 and R-1173 are FIXED, by `c27be39363`, closed in `c7ec795d3c`. R-1172 is NEGATIVE-VERIFIED.
- `explorations/coordinator/tools/facts-extract.sh 'F-58'` prints the fact behind wall 1: C4's error sites of its own under the compiled checker against the one library, 31 of them in `FlatArrays`.

## 4. What moved since the last run

- **Gone, as the record expected for run 2.**
  - R-1171: its 19 programs run (S). They are rungs 7, 16, 17, 30, 32, 35, 41 and 53, and the `b` programs of rungs 21, 29, 32, 34, 38, 40, 42, 43, 46, 47 and 48.
  - R-1173: its 10 programs run (S). They are rungs 18, 19, 20, 21, 34, 37, 38, 46, 47 and 48.
  - Behind them: nothing. No program that stood at either wall stops at a wall behind it.
- **Counts.** Rungs that run as written went from 27 to 45 of 53, and with another spelling from 34 to 51. The vocabulary's operations went from 11 to 25 of 32 as written, and from 17 to 31 as written or sized. The programs that run went from 38 to 67 of 75.
- **Unchanged.** 46 programs stand where they stood at `ed7fe1a9a3`: the 38 that ran, the 7 at the checker, and rung 51 at R-1172.
- **Rungs N, W and B.** No program's verdict needs their changes, and none moved back. Walk's outputs are the same bytes as the old code's for all 75 programs, and the checker's eight refusals are the same text. The places that the run-1 note named as N's and W's kind, numerals in an `if` whose type its context gives (`V08Greater.fss:19`, `V30Onehot.fss:21` and `W03Parse.fss:9`), print the same on both paths. No ladder program writes a tuple assignment or calls `addLeft`, `addRight`, `CastError` or `char`, B's library and phase changes (the run-1 note, section 5).
- **The ledger's names.** No row changed its name since the run-1 note. No new wall appeared, and this run added no row.
- **The order now.** The model's own types (no row), then R-1172. The target of PLAN's phase 4, step 2, R-1171 and R-1173, is FIXED. R-1172 is among the step's other walls (`explorations/coordinator/PLAN.md:53-55` at `2f1b01c2d1`). Step 3, phase 5, takes the model's own types (`PLAN.md:58`).
- **The bounds for run 3.** No rung of run 3 takes either remaining wall. By the record's section 4, D edits the code generator and the run time, O the checker's overloading, and T and V walk; none edits the vocabulary or `Library/FileSupport.fsi`. So run 3 can leave the ladder at 45 of 53 as written, 51 with another spelling, 25 and 31 of the vocabulary's 32, and 67 of 75 programs, or move a program back. These are bounds, not forecasts.

## 5. What stands in front of run 3's rungs

Run 3's rungs are D, O, T and V (`CLIMB-BATCH-39.md`, section 4). None of their rows is a wall of the ladder, and no wall of the ladder stands in front of any of them. The ladder can show a run-3 change only as a verdict that moves back: `ladder.sh` compares each compiled run's output with walk's, so a change of either path's output shows as `same=no`, and a refusal at walk's load as `walk=` other than 0.

- **D, the code generator's transaction check, a numeral's one value and a size read as a value.** No ladder program meets its rows. None reads a size of 2^31 or more as a value (R-962). The one varargs declaration takes arrays, not numerals (`V32Flat.fss:20`, R-1329's kind), and it stops at the checker. The ladder's own generic declarations are the `I extends Index` operators and the views' `replica[\U\]` (by grep), and none writes a numeral at a place of type `I` or `U` (R-957, by reading). R-641's change, the check dropped at a mutable local that nothing captures, concerns the compiled mutable locals of `L03Dot.fss:11`, `W01ParFor.fss:7` and the parsers of rungs 52 and 52b. It changes which accesses carry a check, not what they print.
  - **R-996, which the curator's word of 15:07:33 UTC sends to run 3, and the run-2 review gives to D** (`explorations/coordinator/BOOT.md:15` and `explorations/reviews/batch-39b-review.md:204`, on `main` at `b9bc773766`, after this tree's commit). The record's section 4 does not hold it yet. The 67 programs that run ran on one compile of the one library, this worktree's. No program died at a bridge, and S's run of its 29 programs on S's own compile passed too. Two compiles do not show that no ladder program reaches a tie that the identity-hash order decides. A program that runs on one compile and dies on another would be R-996's kind. Run 3's ladder will run on a new compile.
- **O, the checker's overloading.** No ladder program meets its rows. The checker's seven refusals at F-58's sites refuse types (wall 1's text), not an overloaded call, and the eighth is R-1172's. No ladder program writes a `where` clause (R-871): the word appears only in the programs' header comments. The ladder holds the kind of place that O's step 5 (review-queue item 455) changes, a numeral beside an operand of a declared type at `^`: `10.0^e10`, for `e10` of type `ZZ32`, at `W03Parse.fss:28-30` and `W03bParseNoRange.fss:33-35`. Both programs run on both paths now. `10.0^(-5)` (`L06Hyper.fss:5`, `W04Forward.fss:12`) is numerals alone, which the fold takes.
- **T, walk's transactions.** No ladder program writes `atomic` or `tryatomic` (grep of `plan-38/probes/ladder/*.fss`), so none meets R-985 or R-952. T's skipped bookkeeping reaches walk's mutable locals, the same locals as D's. Under walk they print the same bytes at `ed7fe1a9a3` and now.
- **V, walk's overloading checks and the names of its native objects.** No ladder program meets its rows or items. None writes a rank-3 literal (`;;`, item 539), asks a value's `ilk` (items 466 and 469), or declares a subscript or subscripted assignment of its own (item 579, `opr [` absent by grep). Its pair writes `m[i,j] :=` go to the library's matrices and run under walk. R-894's check at load meets the ladder's top-level declarations beside library names: the operators `×`, `/`, `>` and `SQRT`, and the functions `exp` and `log` (rungs 22 to 28 and 53); the planes' `+` (rung 41); `^T` (rungs 32 and 33, and `LadderT`); and `juxtaposition` (rung 40). Whether V's check refuses any of them, this run does not show. Walk loads all 75 programs now.

## 6. Decisions, and for the record

- **Decision 1: the "before" made again.** The verdicts at `ed7fe1a9a3` are the run-1 note's, not run again. Its comparison files were gone with its worktree, so this run made walk's outputs of all 75 programs, and the checker's refusals of the 8, on run 1's base build through `old-fortress.sh` (section 1). The alternative was the run-1 note's quotes alone, its 20 compiled outputs and the first lines of the refusals. W changed walk's numerals and N the checker's, and the quotes would miss a change outside the quoted lines. No decision of the curator covers the choice.
- **Decision 2: the old refusals by `compile`.** The old code's refusals were made by `fortress compile`, where `ladder.sh` runs `fortress link`. The refusal is the checker's, on the program's own text, and each of the eight new `compile.txt` files holds that refusal alone, after the JVM's 'Picked up _JAVA_OPTIONS' line. The two texts were equal for all eight.
- **Decision 3: what moved each program.** This run is of the landed tree only. No tree with S alone was built for it. Each "moved by" of section 2 rests on the row that the program's wall at `ed7fe1a9a3` names, both of them S's, and on S's own run of the same 29 programs, cited there. That N, W and B moved no program rests on the 46 unchanged verdicts, the same walk bytes and the same refusals.
- **Defects.** None new. Every failure is under an open row (R-1172) or at F-58's sites in the vocabulary. No row was added or changed.
- **For FACTS.** None. The count is this note's, which run 3's rungs take as their "before", by this run's brief. The record's section 4 preamble names the ladder's run on the landing before for runs 1 and 2 (`CLIMB-BATCH-39.md:839`), and not yet for run 3.
- **Commands.** The old code's runs of section 1, each in a copy of the ladder's folder under the worktree's `tmp/`, one program at a time.
- **Questions for the curator.** None.

## 7. The worktree's caches

The worktree at `/home/user/fortress-ladder39c` (`2f1b01c2d1`, `git status --porcelain` empty) holds these caches, each carrying the build's stamp, `71a87969a610994c4e2e7699ecc63831b285cb61`.

- **`default_repository/caches`.** The seeded copy of the base build's: the prelude's five jars. Walk's entries for its library and the ladder's programs make 92 entries in `interpreter_cache/`.
- **`default_repository/caches-one`.** The one library's fourteen jars, compiled by `OneLibraryComponents.test` in this worktree. Also the ladder's 67 linked programs and `LadderT.jar` beside them in `bytecode_cache/`, 82 jars in all, and 100 entries in `analyzed_cache/`.
- **`tmp/old-caches` and `tmp/old-caches-one`.** The private caches folders of the old code's runs, scratch.
