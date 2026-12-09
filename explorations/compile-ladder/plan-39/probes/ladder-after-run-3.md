<!-- The compiled ladder of plan-38 run again, unchanged, on 5591d372a1, the landing of climb batch 39's run 3 (rungs D, O, T and V), by its ladder.sh in a worktree seeded from run 3's base build, with each program's verdict at 2f1b01c2d1 and now, what moved and which rung's commit moved it, the walls in the order that they now stand with their ledger rows, and what stands in front of run 4's rungs E, C, H and A, run 4's "before", and of climb batch 40, whose planner takes its walls. -->

# The compiled ladder to microGPT, after climb batch 39's run 3, on `5591d372a1`

**The count.** 45 of the ladder's 53 rungs run compiled as written and print what walk prints, 45 at `2f1b01c2d1`; 51 of 53 do when a rung may take another spelling in its own program, 51 at `2f1b01c2d1`. Of the 32 operations of the model's vocabulary (`explorations/run-c4/src/FlatArrays.fsi`), 25 run compiled as written, 25 at `2f1b01c2d1`, and 31 as written or with their sizes written in their types, 31 at `2f1b01c2d1`. Of the ladder's 75 programs, 67 run, 67 at `2f1b01c2d1`.

**Against the bound.** The record's line "The ladder:" (`explorations/coordinator/CLIMB-BATCH-39.md:739`, section 2, "The measures") put run 3's bound where run 2 left the ladder: no rung of run 3 takes either remaining wall, no ladder program meets a row of run 3, and the ladder could show a change of run 3 only as a program that moves back. The run stays at the bound: no program moved, forward or back.

**What moved.** No verdict. All 75 programs have the verdict that they had at `2f1b01c2d1`. Walk prints the same bytes as the old code for all 75, run again on run 2's base build, and the checker's eight refusals have the same text. No new wall appeared. Below the verdicts, rung D's commit `1232ddc856` moved the compiled code of the two parsers: `W03Parse`'s jar calls `BaseTask.inATransaction()` at 14 places, against 32 at `2f1b01c2d1`, and `W03bParseNoRange`'s at 18, against 36, with the same output (section 4). Rungs O (`1821603602`), T (`b8b4a41d3b`) and V (`e3c1f54137`) moved nothing that the ladder shows.

**The first wall of the model.** It is still the model's own types under the checker (F-58, P-87, no row): `diag`, the batched product, the four `rows` and `flat` at unsized arrays, 7 programs. R-1172, `File` against `FileSupport`, stands second, at 1 program. The forward step, rung 53, runs compiled to its end and prints walk's four values, `loss = 2.0245645145698967` among them. No rung of run 4 takes either wall, and no ladder program meets a row of run 4 (section 5). Both walls stand in front of climb batch 40 (section 6).

## 1. How it was run

The tree was `/home/user/fortress-ladder39d`, on the branch `ladder-after-run-3-2026-12-10` at `5591d372a1`. It was seeded from run 3's base build, `/home/user/fortress-base39d` (`5591d372a1`), with `explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base39d /home/user/fortress-ladder39d ladder-after-run-3-2026-12-10 5591d372a1`, which printed 'seeded from /home/user/fortress-base39d (5591d372a1) in 5 s'. The script listed no library source that differs from the base build's commit, and gave no warning that the copied build is the base's. The base build's `default_repository/caches-one` held no jars, so the one library's fourteen components were compiled into the worktree's, from 23:19:11 UTC on 2026-12-09:

    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh onelib ProjectFortress/one_library_tests OneLibraryComponents.test

It printed 'OK (14 tests)' after 'Time: 189.221', and exited 0. `caches-one/bytecode_cache/` then held the fourteen jars, `fortress.FortressLibrary.jar` among them. Nothing ran in the base build `/home/user/fortress-base39d`, and nothing in the original tree was edited. After the runs, `git status --porcelain` in the worktree printed nothing.

The full run, after the skill's setup lines, in the worktree, from 23:22:30 UTC on 2026-12-09:

    nohup bash -c '( time explorations/compile-ladder/plan-38/probes/ladder.sh . ) > tmp/full.txt 2>&1; echo EXIT=$? >> tmp/full.txt' >/dev/null 2>&1 &

The script's last line, `EXIT=1`, is the status of its last test, as in the three notes before. Walk ran the last program, `W04Forward`, with exit 0, so the check `[ $wrc -ne 0 ]` failed. All 75 programs ran under walk with exit 0.

**The script.** `ladder.sh` is the text that runs 1 and 2 ran: `git diff 2f1b01c2d1 5591d372a1 -- explorations/compile-ladder/plan-38/probes` prints nothing. It links each program with `fortress link` (`1a06e1754e`). The ladder's programs did not change.

**What changed since `2f1b01c2d1`.** C4's model and vocabulary did not change: `git diff --stat 2f1b01c2d1 5591d372a1 -- explorations/run-c4/src` prints nothing. So the plan-38 note's counts of model lines hold here. The library changed in `Library/RangeInternals.fsi` and `.fss` (rung D, the ranges' own `every` and `atMost`, R-1280). The implementation changed in 24 files of `ProjectFortress/src` (`git diff --name-only 2f1b01c2d1 5591d372a1 -- ProjectFortress/src`, and `git show --stat` of each rung's commit):

- rung D (`1232ddc856`): `compiler/codegen/CodeGen.java`, `CodeGenClassWriter.java`, `CodeGenMethodVisitor.java`, `VarCodeGen.java` and the new `LocalTransactionCheckJUTest.java`, `compiler/runtimeValues/FZZ32.java` and `runtimeSystem/MethodInstantiater.java`;
- rung V (`e3c1f54137`): walk's `interpreter/evaluator/LHSEvaluator.java`, `types/LanguageTypes.java`, `values/DottedMethodApplication.java`, `values/OverloadedFunction.java` and `interpreter/glue/prim/ObjectPrims.java`;
- rung O (`1821603602`): the checker's `typechecker/OverloadingChecker.scala`, `typechecker/impls/Functionals.scala` and `types/TypeSchemaAnalyzer.scala`, `typechecker/ExclusionOracle.scala` deleted, with its imports in `compiler/StaticChecker.java` and `overloading/OverloadingJUTest.scala`;
- rung T (`b8b4a41d3b`): walk's `interpreter/env/ReferenceCell.java`, `evaluator/BaseEnv.java`, `evaluator/Evaluator.java`, the new `evaluator/UncapturedLocals.java`, `evaluator/tasks/BaseTask.java` and `evaluator/transactions/Transaction.java`.

**The "before", run again.** The files of run 2's ladder are gone with its worktree, `/home/user/fortress-ladder39c`, which `git worktree list` no longer shows. So walk's outputs and the checker's refusals at `2f1b01c2d1` were made again, on run 2's base build `/home/user/fortress-base39c` (`2f1b01c2d1`, `git status --porcelain` empty), through `old-fortress.sh` with private caches folders in this worktree's `tmp/` (section 7, decision 1). Each program ran from a copy of the ladder's folder under `tmp/`:

    explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39c <worktree>/tmp/old-caches P.fss                                   # walk, each of the 75
    FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39c <worktree>/tmp/old-caches-one compile P.fss   # the 8 that the checker refuses

All 75 old walk runs exited 0, and all 8 old compiles exited 255. `cmp` of each program's old walk output with the `<P>.walk.txt` that `ladder.sh` wrote found no difference in any of the 75. `diff` of each old compile's output with the `<P>.compile.txt` that `ladder.sh` wrote, after replacing each tree's path and each program folder's path with one word, printed nothing for any of the 8.

The machine had 4 CPUs (Intel Xeon Processor @ 2.30 GHz), OpenJDK 25.0.5.1 and `FORTRESS_THREADS=1`, with a load of 2.20 at the start. The full ladder took 18 min 52 s, against 17 min 15 s at `2f1b01c2d1`. This is not a measurement. The old walk runs went on beside the ladder from 23:22:54 to 23:29:20 UTC, the old compiles from 23:29:29 to 23:30:32 UTC, and other work on the machine ran beside it too.

## 2. The ladder, then and now

"Checker" is a refusal by the compiled checker. A rung number with `b` is the other spelling of that rung. The column "at `2f1b01c2d1`" is the "now" column of the run-2 note's section 2 (`plan-39/probes/ladder-after-run-2.md`). No verdict moved, so the column "moved by" of that note is left out (section 7, decision 3).

| rung | program | at `2f1b01c2d1` | now |
|---|---|---|---|
| 1 | `L01Hello` | runs | runs |
| 2 | `L02Arr` | runs | runs |
| 3 | `L03Dot` | runs | runs |
| 4 | `L04PrintNum` | runs | runs |
| 5 | `L05PrintJux` | runs | runs |
| 6 | `L06Hyper` | runs | runs |
| 7 | `L07Mat2` | runs | runs |
| 7b | `L07bMat2Put` | runs | runs |
| 8 | `L08VecDot` | runs | runs |
| 9 | `L09VecSum` | runs | runs |
| 10 | `L10SumArr` | runs | runs |
| 10b | `L10bSumClause` | runs | runs |
| 11 | `L11MaxArr` | runs | runs |
| 11b | `L11bMaxClause` | runs | runs |
| 12 | `L12Zip` | runs | runs |
| 13 | `L13Sizes` | runs | runs |
| 14 | `L14VecArith` | runs | runs |
| 15 | `L15MatVec` | runs | runs |
| 16 | `L16MatMul` | runs | runs |
| 17 | `L17MatT` | runs | runs |
| 18 | `V01Vec` | runs | runs |
| 18b | `V01bVecSized` | runs | runs |
| 19 | `V02Zeros` | runs | runs |
| 19b | `V02bZerosSized` | runs | runs |
| 20 | `V03Keys` | runs | runs |
| 20b | `V03bKeysSized` | runs | runs |
| 21 | `V04Mat` | runs | runs |
| 21b | `V04bMatSized` | runs | runs |
| 22 to 28 | `V05Times`, `V06DivArr`, `V07DivScalar`, `V08Greater`, `V09Sqrt`, `V10Exp`, `V11Log` | runs, each | runs, each |
| 29 | `V12Diag` | checker, F-58, no row | checker, F-58, no row |
| 29b | `V12bDiagSized` | runs | runs |
| 30 | `V13Transpose` | runs | runs |
| 31 | `V14Transpose3` | runs | runs |
| 32 | `V15TransposeOp` | runs | runs |
| 32b | `V15bTransposeOpApi` | runs | runs |
| 33 | `V16TransposeOp3` | runs | runs |
| 33b | `V16bTransposeOp3Api` | runs | runs |
| 34 | `V17View` | runs | runs |
| 34b | `V17bViewSized` | runs | runs |
| 35 | `V18Row` | runs | runs |
| 36 | `V19Row3` | runs | runs |
| 37 | `V20Heads` | runs | runs |
| 37b | `V20bHeadsSized` | runs | runs |
| 38 | `V21Unheads` | runs | runs |
| 38b | `V21bUnheadsSized` | runs | runs |
| 39 | `V22Plane` | runs | runs |
| 40 | `V23Batched` | checker, F-58, no row | checker, F-58, no row |
| 40b | `V23bBatchedSized` | runs | runs |
| 41 | `V24PlusPlanes` | runs | runs |
| 42 | `V25Rows` | checker, F-58, no row | checker, F-58, no row |
| 42b | `V25bRowsSized` | runs | runs |
| 43 | `V26Rows2` | checker, F-58, no row | checker, F-58, no row |
| 43b | `V26bRows2Sized` | runs | runs |
| 44 | `V27Rows3` | checker, F-58, no row | checker, F-58, no row |
| 44b | `V27bRows3Sized` | runs | runs |
| 45 | `V28Rows3x2` | checker, F-58, no row | checker, F-58, no row |
| 45b | `V28bRows3x2Sized` | runs | runs |
| 46 | `V29Gather` | runs | runs |
| 46b | `V29bGatherSized` | runs | runs |
| 47 | `V30Onehot` | runs | runs |
| 47b | `V30bOnehotSized` | runs | runs |
| 48 | `V31Pick` | runs | runs |
| 48b | `V31bPickSized` | runs | runs |
| 49 | `V32Flat` | checker, F-58, no row | checker, F-58, no row |
| 50 | `W01ParFor` | runs | runs |
| 51 | `W02FileRead` | checker, R-1172 | checker, R-1172 |
| 52 | `W03Parse` | runs | runs |
| 52b | `W03bParseNoRange` | runs | runs |
| 53 | `W04Forward` | runs | runs |

No program stopped at the class loader, so `ladder.sh` ran no second pass with the verifier off.

The 67 programs that run print what they printed at `2f1b01c2d1`: their walk output is the same bytes as the old code's, and each compiled run matches walk's (`same=yes`). The forward step and the parsers, from each program's `run.txt` that `ladder.sh` wrote, less the JVM's 'Picked up _JAVA_OPTIONS' line:

    W03Parse:           parseFloat(-1.25e2) = -125.0
                        parseFloat(0.0625) = 0.0625
                        parseRow: 3 numbers, out[3] = 30.0          (W03bParseNoRange alike)
    W04Forward:         x1[2,3] = 0.9370378860396469
                        a[1,2,0] = 0.2081695701414838
                        pr[0,1] = 0.1947481131408917
                        loss = 2.0245645145698967

Sources and commands:

- The verdicts now come from `ladder.sh`'s output on the full run of section 1. 67 lines read 'walk=0 compile=0 run=0 same=yes stage=passes'. The other 8 read 'walk=0 compile=255 run=- same=- stage=checker', for `V12Diag`, `V23Batched`, `V25Rows`, `V26Rows2`, `V27Rows3`, `V28Rows3x2`, `V32Flat` and `W02FileRead`. The verdicts at `2f1b01c2d1` come from the run-2 note, section 2.
- Walk's outputs and the checker's refusals were compared with the old code's, as section 1 says.

## 3. The walls, in the order that they stand

Each wall is listed at the rung that meets it first, with its row. Then come the programs that stop at it first, what this run shows behind it, and what of the model stands behind it. The model lines and operations are the plan-38 note's counts (its section 3), since the model and its vocabulary have not changed.

The first walls of the 75 programs: 67 run, 7 stop at the checker on the model's own types, and 1 at R-1172. Of the 53 rungs as written: 45 run, 7 stop at the checker on the model's own types, and 1 at R-1172. Of the 32 operations as written: 25 run, and 7 stop at the checker (`diag`, the batched product, the four `rows` and `flat`). As written or sized: 31 run, and `flat` alone stops at the checker, since the ladder has no sized spelling of it.

1. **The model's own types under the checker, F-58 and P-87, no row.** It is first met at rung 29, at the checker. Each refusal has the same text as at `2f1b01c2d1`, by the old code's compile (section 1). The first lines, with each program's folder written `DIR`:

        DIR/V12Diag.fss:25:9-92:     Function body has type Array2[\RR64,0,s,0,s2\], but declared return type is Matrix[\RR64,s,s2\].
        DIR/V23Batched.fss:30:23-34: Could not check call to function plane
        DIR/V25Rows.fss:29:22-31:    Could not check call to function row      (V26Rows2 alike)
        DIR/V27Rows3.fss:29:33-46:   Could not check call to function row3     (V28Rows3x2 alike)
        DIR/V32Flat.fss:24:20-25:    Array[\RR64,(ZZ32, ZZ32)\] has no getter called sizes

   The second line of each call's refusal names the cause, for example `V25Rows`: '[\nat r, nat c\](Matrix[\RR64,r,c\], ZZ32)->Array[\RR64,ZZ32\] is not applicable to an argument of type (Array[\RR64,(ZZ32, ZZ32)\], ZZ32).' These are F-58's sites in the vocabulary: an `Array2` body against a declared `Matrix`, a sized view not applicable to an unsized `Array`, and `sizes` on an unsized `Array`.
   - Programs: 7, which are rungs 29, 40, 42, 43, 44, 45 and 49.
   - Behind it: the sized spellings pass the checker and run to their end: the `b` programs of rungs 29, 40, 42, 43, 44 and 45. Rung 49 has no sized spelling in the ladder.
   - Model: the operations `diag`, the batched product, the four `rows` and `flat`. The plan-38 note gives no count of model lines for this wall.
2. **`File` against `FileSupport` under the checker, R-1172.** It is first met at rung 51, at the checker, with the same text as at `2f1b01c2d1`, the tree's path written `TREE`:

        For characters,
        the return type of FileReadStream->Generator[\Char\] @ TREE/Library/File.fsi:84:5-90:8 should be a subtype of the
            return type of FileSupport.ReadStream->Generator[\String\] @ TREE/Library/FileSupport.fsi:100:5-106:8

   No spelling passes it while the program imports `File`.
   - Programs: 1, which is rung 51.
   - Behind it: this run does not show it. Probe B of climb batch 40 found, on `690f0eaa69` with its prototype of the fix, that rung 51 then stopped at R-1173 (`explorations/compile-ladder/plan-40/probes/loaders/REPORT.md`, section 7), which rung S of run 2 fixed (`c27be39363`).
   - Model: the loaders, model lines 43 and 83, and all of `FlatData`.

Sources and commands:

- The rows' statuses at `5591d372a1`, read from `explorations/fortress-gap-ledger.md`: R-1172 is NEGATIVE-VERIFIED. R-1171 and R-1173, the walls that run 2 took, are FIXED.
- `explorations/coordinator/tools/facts-extract.sh 'F-58'` prints the fact behind wall 1: C4's error sites of its own under the compiled checker against the one library, 31 of them in `FlatArrays`.

## 4. What moved since the last run

- **Verdicts.** None moved. The counts stand where run 2 left them: 45 of 53 rungs as written, 51 with another spelling, 25 and 31 of the vocabulary's 32, 67 of 75 programs.
- **Rung D, below the verdicts.** D drops the transaction check at a mutable local that no closure, local function or task names (R-641, F-460). The run-2 note named the ladder's compiled mutable locals as the places of R-641's kind: `L03Dot.fss:11`, `W01ParFor.fss:7` and the parsers of rungs 52 and 52b (its section 5). Each of the four was compiled again on the old code, `FORTRESS_LIBRARY=one old-fortress.sh /home/user/fortress-base39c <worktree>/tmp/old-caches-one compile P.fss` (exit 0 each), and the calls of `inATransaction` were counted in `javap -c -p` of the classes of each jar, old against the jar that `ladder.sh` linked now:

        L03Dot            old 4   now 4
        W01ParFor         old 4   now 4
        W03Parse          old 32  now 14      (parseFloat 29 and 11; the two closures 3 and 3)
        W03bParseNoRange  old 36  now 18

  `L03Dot`'s `s` (`:11`) and `W01ParFor`'s `s` (`:7`) are written in a `for` body (`L03Dot.fss:12`, `W01ParFor.fss:8`), which compiles to a closure that names them (the classes `L03Dot$\=fn@12\!7-24` and `W01ParFor$\=fn@8\!7-21`), so they keep the check, as D's rule gives. In `W03Parse`'s `parseFloat`, the checks at the locals that no closure names are gone. The 11 that stay include those of `i`, which the closure of `AND:`'s second operand at `W03Parse.fss:12` reads (the class `W03Parse$\=fn@12\!26-31`, 2 checks in its `apply`), by reading the classes' names and counts, not traced further. All four print walk's lines, as at `2f1b01c2d1`.
- **Rung D's other changes.** No ladder program reads a size of 2^31 or more as a value (R-962), writes a numeral at a place of type `I` or `U` (R-957, the run-2 note's reading), calls a generic varargs function of numerals (R-1329), or calls `every` or `atMost` on a range of rank 2 or 3 (R-1280): the ladder's ranges are of rank 1, by grep of `#(`, `every` and `atMost`. D's order of a bridge's tie by place (R-996's bridge, fixed; the row stays open for the order of a class's methods and of a dispatch method's tests, which changes no method that a call reaches) holds on every compile now. The 67 programs that run ran on this worktree's compile of the one library, and no program died at a bridge.
- **Rung O.** The checker's eight refusals have the same text as at `2f1b01c2d1`. O's step 5 changed the kind of place that `W03Parse.fss:28-30` and `W03bParseNoRange.fss:33-35` write, `10.0^e10` for `e10` of type `ZZ32`; both run on both paths and print what they printed. O's own run of the two on `c9feb0d969` passed too (`compile-ladder/rung-checker-overloading-triage/REPORT.md:258-259`).
- **Rungs T and V.** Walk prints the same bytes as at `2f1b01c2d1` for all 75 programs. Walk loads all 75 under V's check of a top-level function more specific than a functional method (R-894), which answers the run-2 note's open question at its section 5: V's check refuses none of the ladder's top-level declarations beside library names. V's own run of its 14 programs of step 1 on `d0991fccc6` gave 'walk=0' for each (`compile-ladder/climb-batch-39c/RECORD.md`, "Points to report", "Rung V"). No ladder program asks a value's `ilk`, so V's names of `String` and `QQ` print nothing new. No ladder program writes `atomic` or `tryatomic`, so T's nested transactions do not reach it, and T's skipped bookkeeping at walk's uncaptured locals changes nothing printed.
- **The ledger's names.** No row of the ladder's walls changed its name since the run-2 note. No new wall appeared, and this run added no row.
- **The order now.** The model's own types (no row), then R-1172, as after run 2. Of PLAN's phase 4, step 2, R-1172 is among the step's other walls (`explorations/coordinator/PLAN.md:52` at `5591d372a1`), beside R-1279, R-1161 and R-995 (`:53`), whose R-1280 rung D closed. Step 3, phase 5, takes the model's own types (`PLAN.md:55`).

## 5. What stands in front of run 4's rungs

Run 4's rungs are E, C, H and A (`CLIMB-BATCH-39.md`, section 4, `:1221`, `:1249`, `:1280` and `:1309`). None of their rows is a wall of the ladder, and no wall of the ladder stands in front of any of them. So run 4's bound is where run 3 left the ladder: 45 of 53 rungs as written, 51 with another spelling, 25 and 31 of the vocabulary's 32, and 67 of 75 programs. These are bounds, not forecasts. The ladder can show a run-4 change only as a verdict that moves back: `ladder.sh` compares each compiled run's output with walk's, so a change of either path's output shows as `same=no`, a new refusal of the checker as `compile=255`, and a refusal at walk's load as `walk=` other than 0. Their "before" is this note's section 2.

- **E, the code generator's exits, finally clauses and tasks.** No ladder program writes `try`, `catch`, `finally`, `throw`, `label` or `exit`, or draws `drandom` (grep of `plan-38/probes/ladder/*.fss`), so none meets R-890, R-1041 or R-876. Item 501 and R-987 reach the compiled tasks: the ladder's parallel `for` loops run as tasks in 7 programs that run, `W01ParFor`, `W04Forward` and the `b` programs of rungs 40, 42, 43, 44 and 45, and rungs 9 to 11 run the library's reductions. A group's joins on a JVM error change no run that ends normally, and the analyzer's choice of which calls fork changes which work runs as a task, not what a race-free program prints. The ladder would show either as `same=no` or a failed run.
- **C, the checker's declarations.** No ladder program writes a `where` clause or a conditional extension, `asif`, a `typecase`, a numeral type such as `IntLiteral` as a parameter's type, or a number type's name as a value (grep; the word `where` appears only in comments). Each method of the ladder's objects writes its parameter types, by grep and reading. No size of 2^31 or more is written: no numeral of the ladder has more than seven digits. C changes what the checker refuses: its eight refusals now are the walls of section 3, and a ninth would show as `compile=255`.
- **H, walk's rules.** Each `if` of the ladder tests a `Boolean`, a comparison or a `Boolean` variable (`W03Parse.fss:14`, `:17`, `:25`, `:31`), and none binds with `<-` or tests a `Maybe` (R-746). No program writes `exit`, `label`, `catch` or `asif` (R-1040, R-1042, R-941's walk half), or uses a number type's name as a value (R-1082's walk half). Its objects write their methods' types (R-405's method half). Walk loads all 75 now, and a refusal at load would show as `walk=` other than 0.
- **A, the specification.** It edits no code; the ladder cannot show it.

## 6. What stands in front of climb batch 40

The ladder's walls, in the order that they stand, are both still in front: no landed rung of climb batch 39 takes either, and run 4's sections take neither (section 5).

1. **The model's own types under the checker (F-58, P-87, no row):** 7 programs, rungs 29, 40, 42, 43, 44, 45 and 49. It is phase 5's, step 3 (`PLAN.md:55`). By P-87 the model's text stays and the vocabulary is repaired around it; decision D, the sized array types of C4, is a diff for the curator (P-87). The sized spellings of six of the seven pass the checker and run compiled to their end; what the spellings as written would meet behind the checker, this run does not show. Rung 49, `flat`, has no sized spelling in the ladder.
2. **R-1172, `File` against `FileSupport` (NEGATIVE-VERIFIED):** 1 program, rung 51, and the model's loaders. Probe B of climb batch 40 sorted the two components' errors into seven causes, R-1172 the first, cleared by one rung in three library files with no edit of Java or Scala, and left a prototype, `explorations/compile-ladder/plan-40/probes/loaders/loaders.patch` (its report, "In one paragraph" and section 4). On `690f0eaa69` the prototype moved rung 51 to R-1173 (its section 7), FIXED since `c27be39363`. What stands behind R-1172 on this tree, this run does not show.

The record's list for the next batch (`CLIMB-BATCH-39.md:1620-1628`, "The walls that the next batch would take, in the ladder's order") stands so after this run: its item 1, what stood behind R-1054, R-1234 and R-1171 on the library's matrices, runs, rungs 16, 17 and 30 to 48, as written or sized, since run 2; its items 2 and 4 are walls 1 and 2 above; its item 3 is off the list; its item 5 is beside the ladder. Beside the ladder, probe A of climb batch 40 (`explorations/compile-ladder/plan-40/probes/rehearsal/REPORT.md`, section 7) names what C5's training step needs beyond batch 39's walls. Of the walls it met, R-1173, R-1278 with R-1364, and its draft D2, which is R-1363, are FIXED; R-448, R-1279 and R-1300 are open, and its draft D1 has no row (its section 8). The ladder meets none of those open rows.

## 7. Decisions, and for the record

- **Decision 1: the "before" made again.** The verdicts at `2f1b01c2d1` are the run-2 note's, not run again. Its comparison files were gone with its worktree, so this run made walk's outputs of all 75 programs, and the checker's refusals of the 8, on run 2's base build through `old-fortress.sh` (section 1), as the run-2 note did for run 1. The alternative was the run-2 note's quotes alone, its compiled outputs and the first lines of the refusals. V and T changed walk, and D the library's ranges, which walk runs too, and the quotes would miss a change outside the quoted lines. No decision of the curator covers the choice.
- **Decision 2: the old refusals by `compile`.** The old code's refusals were made by `fortress compile`, where `ladder.sh` runs `fortress link`, as in the run-2 note's decision 2. The refusal is the checker's, on the program's own text. The two texts were equal for all eight.
- **Decision 3: what moved each program.** This run is of the landed tree only. No verdict moved, so the column "moved by" of section 2 is left out, and that no rung moved a program rests on the 75 unchanged verdicts, the same walk bytes and the same refusals.
- **Decision 4: the transaction checks counted.** The ladder's verdicts cannot show R-641's change, so the four programs that the run-2 note named for it were compiled again on the old code and their checks counted in the bytecode (section 4). The old jars were made by `compile` and the new by `link`; both make the program's classes with the same code generator. The alternative was to leave R-641's reach unshown, as section 5 of the run-2 note left it. The ladder itself ran unchanged, as the brief asks; the count is apart from it.
- **Defects.** None new. Every failure is under an open row (R-1172) or at F-58's sites in the vocabulary. No row was added or changed.
- **For FACTS.** None. The count is this note's, which run 4's rungs take as their "before", by this run's brief. The record's section 4 preamble names the ladder's "before" for runs 1, 2 and 3 (`CLIMB-BATCH-39.md:873`), and not yet for run 4.
- **Commands.** The old code's runs of section 1, each in a copy of the ladder's folder under the worktree's `tmp/`, one program at a time. The count of section 4, for each jar unzipped into its own folder under `tmp/`: `find <folder> -name '*.class' -exec javap -c -p {} \; | grep -c inATransaction`, and per method by `awk` over the same output.
- **Questions for the curator.** None.

## 8. The worktree's caches

The worktree at `/home/user/fortress-ladder39d` (`5591d372a1`, `git status --porcelain` empty) holds these caches, each carrying the build's stamp, `694de7def0d5eec9af25684a18d4f08f62bda2c8`.

- **`default_repository/caches`.** The seeded copy of the base build's: the prelude's five jars. Walk's entries for its library and the ladder's programs make 92 entries in `interpreter_cache/`.
- **`default_repository/caches-one`.** The one library's fourteen jars, compiled by `OneLibraryComponents.test` in this worktree. Also the ladder's 67 linked programs and `LadderT.jar` beside them in `bytecode_cache/`, 82 jars in all, and 100 entries in `analyzed_cache/`.
- **`tmp/old-caches` and `tmp/old-caches-one`.** The private caches folders of the old code's runs, scratch.
