<!-- The compiled ladder of plan-38 run again, unchanged, on ed7fe1a9a3, the landing of climb batch 39's run 1 (rungs G, P, L and K), by its ladder.sh in a worktree seeded from run 1's base build, with each program's verdict at 690f0eaa69 and now, what moved and which rung's commit moved it, the walls in the order that they now stand with their ledger rows, and what stands in front of run 2's rungs S, N, W and B: run 2's "before". -->

# The compiled ladder to microGPT, after climb batch 39's run 1, on `ed7fe1a9a3`

**The count.** 27 of the ladder's 53 rungs run compiled as written and print what walk prints, 11 at `690f0eaa69`; 34 of 53 do when a rung may take another spelling in its own program, 17 at `690f0eaa69`. Of the 32 operations of the model's vocabulary (`explorations/run-c4/src/FlatArrays.fsi`), 11 run compiled as written, 0 at `690f0eaa69`, and 17 as written or with their sizes written in their types, 3 at `690f0eaa69`. Of the ladder's 75 programs, 38 run, 18 at `690f0eaa69`.

**Against the forecast.** The record's line "The ladder:" (`explorations/coordinator/CLIMB-BATCH-39.md:708`, section 2, "The measures") bounded run 1 at 25 rungs. The run brings 27: the 14 rungs that the line named, and rungs 15 (`L15MatVec`, the library's `m v`) and 39 (`V22Plane`). Their walls were R-1054 and, behind it, R-1234. Both rows are run 1's, since rung G took R-1234 into run 1 (the record's "One change from the brief's grouping"), but the line counted the programs behind R-1234 under run 2.

**What moved.** 42 of the 75 programs moved, all forward, none back. Every program whose first wall at `690f0eaa69` was R-1054 (32 programs), R-1169 (2), R-643 (1) or R-1170 (7) is past it. 20 of the 42 run. 22 stop at a wall behind: 18 at R-1171 and 4 at R-1173, rows that were already open. Each move is the work of rung G's commit `6798813cd3` (R-1169, R-643, R-1170 and R-1234), of rung P's `85e55f6722` (R-1054), or of both. Rungs L (`87057ad27f`) and K (`412121e44a`) moved no program: the checker's eight refusals have the same text as at `690f0eaa69`. No new wall appeared.

**The first wall of the model.** It is now R-1171, the read `m[i,j]` at a pair's two elements, on the library's `Matrix` and `Array2` and on a program's own object below `Matrix`. 19 of the 75 programs stop there first. The forward step, rung 53, now gets past making its weights and dies there, at its first `gather`. For the milestone, a matrix loads, `m[i,j] :=` writes it, and its sizes run (rungs 7b, 13). The library's `m v` runs (rung 15). `m n` and `m.t()` run too, but the program's read of their result dies at R-1171 (rungs 16 and 17). R-1173 stands second, at 10 programs. Both rows are run 2's rung S's.

## 1. How it was run

The tree was `/home/user/fortress-ladder39`, on the branch `ladder-after-run-1-2026-12-09` at `ed7fe1a9a3`. It was seeded from run 1's base build, `/home/user/fortress-base39b` (`ed7fe1a9a3`, `git status --porcelain` empty), with `explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base39b /home/user/fortress-ladder39 ladder-after-run-1-2026-12-09 ed7fe1a9a3`. The script listed no library source that differs from the base build's commit, and gave no warning that the copied build is the base's. The base build's `default_repository/caches-one` held no jars, so the one library's fourteen components were compiled into the worktree's:

    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh onelib ProjectFortress/one_library_tests OneLibraryComponents.test

It printed 'OK (14 tests)' and exited 0. `caches-one/bytecode_cache/` then held the fourteen jars, `fortress.FortressLibrary.jar` among them. Nothing ran in the base build, and nothing in the original tree was edited. After the run, `git status --porcelain` in the worktree printed nothing.

The full run, after the skill's setup lines, in the worktree, from 06:03:32 UTC on 2026-12-09:

    nohup bash -c '( time explorations/compile-ladder/plan-38/probes/ladder.sh . ) > tmp/full.txt 2>&1; echo EXIT=$? >> tmp/full.txt' >/dev/null 2>&1 &

The script's last line, `EXIT=1`, is the status of its last test, as in the plan-39 note. Walk ran the last program, `W04Forward`, so the check `[ $wrc -ne 0 ]` failed. All 75 programs ran under walk with exit 0. Each printed what it printed at `690f0eaa69`, byte for byte, by `cmp` of each `<P>.walk.txt` with the plan-39 run's in `/home/user/fortress-base39/tmp/ladder/`. `W04Forward` printed its four values, such as `loss = 2.0245645145698967`.

**The script.** At `ed7fe1a9a3`, `ladder.sh` links each program with `fortress link`. The plan-39 note's run compiled each program with `fortress compile`. Commit `1a06e1754e` changed that one line at 16:49 UTC on 2026-12-08, after that note's run, so that the component behind an imported api gets its jar (`plan-39/probes/owed-rows/REPORT.md`, section 1). This run used the script as it stands on the landed tree: the record names it (`CLIMB-BATCH-39.md`, section 2, "The go"), and rungs G and P ran it. The ladder's programs did not change. The change reaches only the two programs that import the ladder's api `LadderT`, `V15bTransposeOpApi` and `V16bTransposeOp3Api` (section 6, decision 1).

**What changed since `690f0eaa69`.** C4's model and vocabulary did not change, since `git diff --stat 690f0eaa69 ed7fe1a9a3 -- explorations/run-c4/src` prints nothing. So the plan-38 note's counts of model lines hold here. The library changed in `Library/FortressLibrary.fsi` and `.fss` (rung L). The implementation changed in 8 files of `ProjectFortress/src`: `CodeGen.java` (rung G), `OverloadSet.java` (rung P), `TypeSchemaAnalyzer.scala` (rung L), and `ApiTypeExtractor.scala`, `ExportChecker.scala`, `Thunker.scala`, `impls/Decls.scala` and `impls/Functionals.scala` (rung K) (`git show --stat` of each rung's commit).

The machine had 4 CPUs (Intel Xeon Processor @ 2.30 GHz), OpenJDK 25.0.5.1 and `FORTRESS_THREADS=1`, with a load of 2.05 at the start. The full ladder took 15 min 15 s, against 11 min 49 s at `690f0eaa69`. This is not a measurement. More programs now link and run to their end (38 against 18), and nobody checked that no other work ran beside this one: a record-landing workflow was writing `main`.

## 2. The ladder, then and now

"Load" is a class that fails to load with the verifier on. "Run" is a failure at run time. "Off" is the same program run again with the verifier off, which `ladder.sh` does only after a load failure. A rung number with `b` is the other spelling of that rung. The column "at `690f0eaa69`" is the "now" column of the plan-39 note's section 2.

In the column "moved by", G is rung G's commit `6798813cd3` and P is rung P's `85e55f6722`. "P and G" marks a program that stood at R-1054 with a wall of G's behind it, R-1234 or R-1170. P's own branch run shows each such program at that wall behind (`rung-compiled-pair-dispatch/REPORT.md`, "The ladder"). G's branch run shows rungs 22 to 28 past R-1170 and stopped at R-1054 on their rank-2 lines (`rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new"). This run shows them past both.

| rung | program | at `690f0eaa69` | now | moved by |
|---|---|---|---|---|
| 1 | `L01Hello` | runs | runs | |
| 2 | `L02Arr` | runs | runs | |
| 3 | `L03Dot` | runs | runs | |
| 4 | `L04PrintNum` | runs | runs | |
| 5 | `L05PrintJux` | runs | runs | |
| 6 | `L06Hyper` | runs | runs | |
| 7 | `L07Mat2` | load, R-1054; off, R-1234 | run, R-1171 | P and G |
| 7b | `L07bMat2Put` | runs | runs | |
| 8 | `L08VecDot` | runs | runs | |
| 9 | `L09VecSum` | runs | runs | |
| 10 | `L10SumArr` | run, R-1169 | **runs** | G |
| 10b | `L10bSumClause` | runs | runs | |
| 11 | `L11MaxArr` | run, R-1169 | **runs** | G |
| 11b | `L11bMaxClause` | runs | runs | |
| 12 | `L12Zip` | runs | runs | |
| 13 | `L13Sizes` | load, R-1054; off, runs | **runs** | P |
| 14 | `L14VecArith` | run, R-643 | **runs** | G |
| 15 | `L15MatVec` | load, R-1054; off, R-1234 | **runs** | P and G |
| 16 | `L16MatMul` | load, R-1054; off, R-1234 | run, R-1171 | P and G |
| 17 | `L17MatT` | load, R-1054; off, R-1234 | run, R-1171 | P and G |
| 18 | `V01Vec` | load, R-1173 | load, R-1173 | |
| 18b | `V01bVecSized` | runs | runs | |
| 19 | `V02Zeros` | load, R-1173 | load, R-1173 | |
| 19b | `V02bZerosSized` | runs | runs | |
| 20 | `V03Keys` | load, R-1173 | load, R-1173 | |
| 20b | `V03bKeysSized` | runs | runs | |
| 21 | `V04Mat` | load, R-1173 | load, R-1173 | |
| 21b | `V04bMatSized` | load, R-1054; off, R-1171 | run, R-1171 | P |
| 22 to 28 | `V05Times`, `V06DivArr`, `V07DivScalar`, `V08Greater`, `V09Sqrt`, `V10Exp`, `V11Log` | run, R-1170, each | **runs**, each | G, and P for each one's rank-2 line |
| 29 | `V12Diag` | checker, F-58, no row | checker, F-58, no row | |
| 29b | `V12bDiagSized` | load, R-1054; off, R-1234 | run, R-1171 | P and G |
| 30 | `V13Transpose` | load, R-1054; off, R-1234 | run, R-1171 | P and G |
| 31 | `V14Transpose3` | load, R-1054; off, runs | **runs** | P |
| 32 | `V15TransposeOp` | load, R-1054; off, R-1234 | run, R-1171 | P and G |
| 32b | `V15bTransposeOpApi` | load, R-1054; off, R-1234 | run, R-1171 | P and G |
| 33 | `V16TransposeOp3` | load, R-1054; off, runs | **runs** | P |
| 33b | `V16bTransposeOp3Api` | load, R-1054; off, R-537's kind | **runs** | P; the script's `link`, `1a06e1754e`, for the wall behind |
| 34 | `V17View` | load, R-1173 | load, R-1173 | |
| 34b | `V17bViewSized` | run, R-1171 | run, R-1171 | |
| 35 | `V18Row` | load, R-1054; off, R-1234 | run, R-1171 | P and G |
| 36 | `V19Row3` | load, R-1054; off, runs | **runs** | P |
| 37 | `V20Heads` | load, R-1054; off, R-1234 | load, R-1173 | P and G |
| 37b | `V20bHeadsSized` | load, R-1054; off, R-1234 | **runs** | P and G |
| 38 | `V21Unheads` | load, R-1054; off, R-1173 | load, R-1173 | P |
| 38b | `V21bUnheadsSized` | load, R-1054; off, R-1171 | run, R-1171 | P |
| 39 | `V22Plane` | load, R-1054; off, R-1234 | **runs** | P and G |
| 40 | `V23Batched` | checker, F-58, no row | checker, F-58, no row | |
| 40b | `V23bBatchedSized` | load, R-1054; off, R-1171 | run, R-1171 | P |
| 41 | `V24PlusPlanes` | load, R-1054; off, R-1234 | run, R-1171 | P and G |
| 42 | `V25Rows` | checker, F-58, no row | checker, F-58, no row | |
| 42b | `V25bRowsSized` | load, R-1054; off, R-1234 | run, R-1171 | P and G |
| 43 | `V26Rows2` | checker, F-58, no row | checker, F-58, no row | |
| 43b | `V26bRows2Sized` | load, R-1054; off, R-1234 | run, R-1171 | P and G |
| 44 | `V27Rows3` | checker, F-58, no row | checker, F-58, no row | |
| 44b | `V27bRows3Sized` | load, R-1054; off, R-1170 | **runs** | P and G |
| 45 | `V28Rows3x2` | checker, F-58, no row | checker, F-58, no row | |
| 45b | `V28bRows3x2Sized` | load, R-1054; off, R-1170 | **runs** | P and G |
| 46 | `V29Gather` | load, R-1054; off, R-1234 | load, R-1173 | P and G |
| 46b | `V29bGatherSized` | load, R-1054; off, R-1234 | run, R-1171 | P and G |
| 47 | `V30Onehot` | load, R-1173 | load, R-1173 | |
| 47b | `V30bOnehotSized` | load, R-1054; off, R-1171 | run, R-1171 | P |
| 48 | `V31Pick` | load, R-1054; off, R-1234 | load, R-1173 | P and G |
| 48b | `V31bPickSized` | load, R-1054; off, R-1234 | run, R-1171 | P and G |
| 49 | `V32Flat` | checker, F-58, no row | checker, F-58, no row | |
| 50 | `W01ParFor` | runs | runs | |
| 51 | `W02FileRead` | checker, R-1172 | checker, R-1172 | |
| 52 | `W03Parse` | runs | runs | |
| 52b | `W03bParseNoRange` | runs | runs | |
| 53 | `W04Forward` | load, R-1054; off, R-1171 | run, R-1171 | P |

Each program that stops at R-1173 stops at it again with the verifier off. No program ran with the verifier off and passed.

The 20 programs that now run print walk's lines compiled (`tmp/ladder/<P>.run.txt` of the worktree):

    L10SumArr:         SUM a = 8.0
    L11MaxArr:         BIG MAX a = 3.0
    L13Sizes:          |v| = 4, v[2] = 1.0
                       m.sizes = 3 4, |m| = 12
    L14VecArith:       (a+b)[3] = 5.0, (a-b)[3] = 1.0, (0.5 a)[3] = 1.5
    L15MatVec:         (m v)[2] = 14.0
    V05Times:          rank 1: 16.0
                       rank 2: 169.0
    V09Sqrt:           rank 1: 2.0
                       rank 2: 3.605551275463989
    V14Transpose3:     transpose(t)[1,3,2] = 123.0
    V16TransposeOp3:   (t^T)[1,3,2] = 123.0     (V16bTransposeOp3Api alike)
    V19Row3:           row3(t, 1, 2)[3] = 123.0
    V20bHeadsSized:    heads(m, 2, 2, 2)[1,0,1] = 3.0
    V22Plane:          plane(t, 1)[2,3] = 123.0
    V27bRows3Sized:    rows(f, t)[1,2,3] = 246.0
    V28bRows3x2Sized:  rows(g, t, t)[1,2,3] = 246.0

`V06DivArr`, `V07DivScalar`, `V08Greater`, `V10Exp` and `V11Log` print a rank-1 and a rank-2 line each, as `V05Times` does.

Sources and commands:

- The verdicts now come from `ladder.sh`'s output on the full run above, in `tmp/full.txt` and `tmp/ladder/verdicts.txt` of the worktree. The verdicts at `690f0eaa69` come from the plan-39 note, section 2.
- The checker's refusals were compared with the plan-39 run's: `diff` of each `<P>.compile.txt` for the eight programs that stop at the checker, after replacing each tree's path with one word, printed nothing.

## 3. The walls, in the order that they stand

Each wall is listed at the rung that meets it first, with its row. Then come the programs that stop at it first, what this run shows behind it, and what of the model stands behind it. The model lines and operations are the plan-38 note's counts (its section 3), since the model and its vocabulary have not changed.

The first walls of the 75 programs: 38 run, 19 stop at R-1171, 10 at R-1173, 7 at the checker on the model's own types, and 1 at R-1172. Of the 53 rungs as written: 27 run, 8 stop at R-1171, 10 at R-1173, 7 at the checker on the model's own types, and 1 at R-1172. Of the 32 operations as written: 11 run (the seven elementwise operators, `Transposed3`, the rank-3 `^T`, `row3` and `plane`), 4 stop at R-1171 (`transpose`, the matrix `^T`, `row` and the planes' `+`), 10 at R-1173 (`vec`, `zeros`, `keys`, `mat`, `view`, `heads`, `unheads`, `gather`, `onehot` and `pick`), and 7 at the checker (`diag`, the batched product, the four `rows` and `flat`).

1. **The read `m[i,j]` at a pair's two elements, R-1171.** It is first met at rung 7, at the run, after the program's writes `m[i,j] :=` ran: 'NoSuchMethodError: ...FortressLibrary$Array2⟦FRR64,0,3,0,4⟧.\=_\{_\}(FZZ32, FZZ32)', at the read `m[1,2]` (`L07Mat2.fss:7`). On the library's `Matrix` it names `Matrix⟦FRR64,r,c⟧`, and on a program's own object below `Matrix` it names that object's class: `PView⟦12,2,3⟧` at rung 34b and `UnheadsView⟦4,2,2,4,4⟧` at rung 38b. Rungs 16 and 17 die at the read of the product `m n` and of `m.t()`, after the library computed them (`L16MatMul.fss:10`, `L17MatT.fss:8`). The forward step dies in `gather`'s read `m[ks[i], j]` of a 5-by-4 weight (`W04Forward.fss:96`, inside `Matrix.tabulate` at `Library/FortressLibrary.fss:3129`), after the line that makes its weights (`:104`). A program passes the wall with `get`, as rung 7b does.
   - Programs: the first wall of 19, which are rungs 7, 16, 17, 30, 32, 35, 41 and 53, and the `b` programs of rungs 21, 29, 32, 34, 38, 40, 42, 43, 46, 47 and 48. Of these, 18 stood at R-1054 at `690f0eaa69`, and one, rung 34b, stood here already.
   - Behind it: this run shows nothing. The wall is a failure at the run, and `ladder.sh` runs a second pass with the verifier off only after a load failure.
   - Model: the plan-38 note counted the lines behind this wall together with those behind R-1054: 19 model lines (24, 40, 48 to 50, 52 to 56 and 58 to 66) and every view of the vocabulary. R-1054 no longer stands in front of any of them. This run does not say which of the 19 stand behind R-1171 alone.
2. **A size that `reflect` makes at run time, R-1173.** It is first met at rung 18, at the class loader: 'NoClassDefFoundError: n#89$RTTIc' in `vec` (`V01Vec.fss:19`), from the one library's `array[\E\](n)`. Rungs 19, 20 and 48 print `n#89` too, and rungs 21, 46 and 47 print `n#90`. Rungs 34, 37 and 38 print `n#1`, as at `heads(m, 2, 2, 2)` (`V20Heads.fss:36`). A program passes it by writing its sizes in its types (rungs 18b, 19b, 20b and 37b run).
   - Programs: the first wall of 10, which are rungs 18, 19, 20, 21, 34, 37, 38, 46, 47 and 48. Four of them stood at R-1054 at `690f0eaa69`. With the verifier off, the plan-39 note saw rung 38 stop here, and rungs 37, 46 and 48 stop at R-1234, so for those three R-1173 is the wall seen behind R-1234 now.
   - Behind it: with the verifier off, each of the 10 stops here again.
   - Model: 15 operations, and 16 model lines, which are 24, 40, 43, 47, 48, 49, 50, 52, 56, 58, 65, 66, 83, 84, 85 and 88.
3. **The model's own types under the checker, F-58 and P-87, no row.** It is first met at rung 29, at the checker. Each refusal has the same text as at `690f0eaa69`, quoted in the plan-39 note's section 3. These are F-58's sites in the vocabulary.
   - Programs: 7, which are rungs 29, 40, 42, 43, 44, 45 and 49.
   - Behind it: the sized spellings pass the checker. Those of rungs 29, 40, 42 and 43 stop at R-1171, and those of rungs 44 and 45 run.
   - Model: the operations `diag`, the batched product, the four `rows` and `flat`.
4. **`File` against `FileSupport` under the checker, R-1172.** It is first met at rung 51, at the checker, with the same text as at `690f0eaa69`. No spelling passes it while the program imports `File`.
   - Programs: 1, which is rung 51.
   - Model: the loaders, model lines 43 and 83, and all of `FlatData`.

Gone from the ladder since `690f0eaa69`: R-1054, R-1234, R-1169, R-643 and R-1170, and R-537's kind, which only rung 33b met with the verifier off.

Sources and commands:

- The rows' statuses at `ed7fe1a9a3`, read from `explorations/fortress-gap-ledger.md`: R-1171, R-1173 and R-1172 are NEGATIVE-VERIFIED; R-1054, R-1234, R-1169, R-643 and R-1170 are FIXED. R-537 is NEGATIVE-VERIFIED, but the ladder no longer meets its kind.
- `explorations/coordinator/tools/facts-extract.sh 'R-1171' 'R-1173' 'R-1172'` prints the three open rows. R-1171's notes already name `L07Mat2`'s read at `Array2⟦FRR64,0,3,0,4⟧` and the library's matrices past R-1054. `facts-extract.sh 'ledger-find:RTTIc'` finds no row but R-1173 that holds the ladder's 'n#k$RTTIc' failures.

## 4. What moved since the last run

- **Gone, as the record expected for run 1.**
  - R-1169: rungs 10 and 11 run (G).
  - R-643: rung 14 runs (G).
  - R-1170: rungs 22 to 28 run (G). Each also had R-1054 behind R-1170, at its rank-2 line, which P took.
  - R-1054: every one of its 32 programs is past it (P). Of these, 10 run: rungs 13, 15, 31, 33, 36 and 39, and the `b` programs of rungs 33, 37, 44 and 45. 18 stop at R-1171 and 4 at R-1173.
- **Gone beyond the record's bound for run 1.** R-1234 was the first wall of none, but stood behind R-1054 at 19 programs (G). Of those, `L15MatVec`, `V22Plane` and `V20bHeadsSized` run, 13 stop at R-1171, and `V20Heads`, `V29Gather` and `V31Pick` stop at R-1173.
- **The script's change.** R-537's kind behind R-1054 at rung 33b is gone because `ladder.sh` links since `1a06e1754e`, and P took R-1054 in front of it. On P's branch the same script ran rung 33b to its end (P's REPORT.md, "The ladder").
- **Counts.** Rungs that run as written went from 11 to 27 of 53, and with another spelling from 17 to 34. The vocabulary's operations went from 0 to 11 of 32 as written, and from 3 to 17 as written or sized: `vec`, `zeros`, `keys`, `heads` and the two rank-3 `rows` run sized. The programs that run went from 18 to 38 of 75.
- **Unchanged.** 33 programs stand where they stood at `690f0eaa69`: the 18 that ran, the 6 at R-1173 (rungs 18 to 21, 34 and 47), rung 34b at R-1171, the 7 at the checker, and rung 51 at R-1172.
- **Rungs L and K.** No program's verdict needs their changes, and none moved back. The checker's refusals of the eight programs are the same text, and walk's outputs are the same bytes.
- **The walls' messages.** R-1173's opened size name is `n#89` or `n#90` (it was `n#86` or `n#87`), and `n#1` in the views. R-1171's message has the form that it had at rung 34b.
- **The ledger's names.** No row changed its name since the plan-39 note. No new wall appeared, and this run added no row.
- **The order now.** R-1171, R-1173, the model's own types (no row) and R-1172. PLAN's phase 4, step 2 takes R-1171 and R-1173 as its target, both of them run 2's rung S's, and R-1172 among the step's other walls. Step 3 takes the model's own types (`explorations/coordinator/PLAN.md:44-57`).
- **The bounds for run 2.** Suppose nothing stands behind R-1171 and R-1173, which F-443 warns against assuming. Then rungs that run as written can reach 45 of 53: the 27, and the 8 rungs of R-1171 and the 10 of R-1173. With another spelling they can reach 51 of 53, all but rung 49 (`flat`, at the checker with no sized spelling) and rung 51 (R-1172). The vocabulary can reach 25 of 32 as written and 31 with sizes. These are bounds, not forecasts.

## 5. What stands in front of run 2's rungs

Run 2's rungs are S, N, W and B (`CLIMB-BATCH-39.md`, section 4). Only S's rows are walls of the ladder.

- **S, step 1, R-1171.** Nothing stands in front of it. It is the first wall of its 19 programs, with the verifier on, so the step needs no second run with the verifier off to see them. S's ladder list names `L07Mat2`, `L15MatVec`, `L16MatMul`, `L17MatT`, `V17bViewSized`, and the programs whose wall was R-1234 or R-1171 in the plan-39 note, 25 programs in all. Of those 25, 19 stop at R-1171 now. `L15MatVec`, `V22Plane` and `V20bHeadsSized` run already. `V20Heads`, `V29Gather` and `V31Pick` stop first at R-1173, step 2's row. Step 1's list is the 19 of section 3, wall 1. What stands behind R-1171, this run does not show.
- **S, step 2, R-1173.** Nothing stands in front of it. It is the first wall of 10 programs: the 7 that S's list names (`V01Vec`, `V02Zeros`, `V03Keys`, `V04Mat`, `V17View`, `V30Onehot` and `V21Unheads`), and three that R-1054 and R-1234 hid at `690f0eaa69`: `V20Heads`, `V29Gather` and `V31Pick`. With the verifier off, each stops at it again. Its matrix and rank-3 cases need the matrices to load and be written, as the record says, and they do now (rungs 7b, 13, 15 and 36).
- **S, steps 3 and 4, R-1335 with R-983, and R-1333.** No ladder program reaches these rows. Their tests are their probes' programs, outside the ladder. The review routes probe A's draft D2, a whole-array assignment `v[:] := e`, to step 1 (`reviews/batch-39-review.md`, "The steps due before run 2's launch", step 4). No ladder program writes `[:]` (grep of `plan-38/probes/ladder/*.fss`), so the ladder cannot show it.
- **N, the checker's numerals at their places.** No ladder program stops at any of N's rows. The checker refuses 7 programs, each at the model's own types (F-58), not at a numeral, with the same text as at `690f0eaa69`. The ladder holds numerals in an `if` whose type its context gives, the kind of place that N's and W's mechanisms change: `V08Greater.fss:19`, `V30Onehot.fss:21` and `W03Parse.fss:9`. `V08Greater` and `W03Parse` run on both paths now, so a change of their verdict at run 2's ladder would come from N or W.
- **W, walk's numerals at their places.** Nothing of the ladder stands in front of it, and no ladder program meets its rows. All 75 programs run under walk with exit 0 and print what they printed at `690f0eaa69`, byte for byte. `ladder.sh` compares each compiled run's output with walk's, so a change of walk's output would show at run 2's ladder as `same=no`.
- **B, the shared phases and the library's three.** No ladder program meets its rows. No program writes a tuple assignment `(a, b) := e` (R-1318), or calls `addLeft`, `addRight`, `CastError` or `char` (grep of `plan-38/probes/ladder/*.fss`). `ladder.sh` links, which folds numerals already, so R-1330's `typecheck` fold does not reach it.

## 6. Decisions, and for the record

- **Decision 1: the script as it stands.** This run used `ladder.sh` at `ed7fe1a9a3`, which links. The alternative was the plan-39 note's own text, which compiles: a copy with its old line, or `git show d47293ff7c:explorations/compile-ladder/plan-38/probes/ladder.sh`. The record names the script by its path, and rungs G and P ran this text. The owed-rows probe found that the old line's failure at rung 33b was the procedure, not a gap (`plan-39/probes/owed-rows/REPORT.md`, section 1). Only rungs 32b and 33b import an api of the ladder, and both are reported here with that caveat. No decision of the curator covers the choice.
- **Decision 2: what moved each program.** This run is of the landed tree only. No tree with G alone or P alone was built for it. Each "moved by" of section 2 rests on the row that the program's wall at `690f0eaa69` names, and on the rungs' own branch runs of the ladder, which are cited there.
- **Decision 3: the "before".** The verdicts at `690f0eaa69` are the plan-39 note's, not run again. Walk's outputs and the checker's refusals were compared with that run's files, which the base build at `/home/user/fortress-base39` keeps.
- **Defects.** None new. Every failure is under an open row (R-1171, R-1173 and R-1172) or at F-58's sites in the vocabulary. No row was added or changed.
- **For FACTS.** None. The count is this note's, which run 2's rungs take as their "before" (`CLIMB-BATCH-39.md`, section 4, preamble).
- **Questions for the curator.** None.

## 7. The worktree's caches

The worktree at `/home/user/fortress-ladder39` (`ed7fe1a9a3`, `git status --porcelain` empty) holds these caches, each carrying the build's stamp, `bc9200d9afc6681bccc28f2ee70b867cf5ee6a80`.

- **`default_repository/caches`.** The seeded copy of the base build's: the prelude's five jars. Walk's entries for its library and the ladder's programs make 92 entries in `interpreter_cache/`.
- **`default_repository/caches-one`.** The one library's fourteen jars, compiled by `OneLibraryComponents.test` in this worktree. Also the ladder's 67 linked programs and `LadderT.jar` beside them in `bytecode_cache/`, 82 jars in all, and 100 entries in `analyzed_cache/`.
