<!-- The compiled ladder of plan-38 run again, unchanged, on f7f7f7edc4, the landing of climb batch 39's run 4 (rungs E, C, H and A), by its ladder.sh in a worktree seeded from run 4's base build, with each program's verdict at 5591d372a1 and now, what moved and which rung's commit moved it, the walls in the order that they now stand with their ledger rows, and what stands in front of climb batch 40's rungs, its runs 1 and 2. -->

# The compiled ladder to microGPT, after climb batch 39's run 4, on `f7f7f7edc4`

**The count.** 45 of the ladder's 53 rungs run compiled as written and print what walk prints, 45 at `5591d372a1`; 51 of 53 do when a rung may take another spelling in its own program, 51 at `5591d372a1`. Of the 32 operations of the model's vocabulary (`explorations/run-c4/src/FlatArrays.fsi`), 25 run compiled as written, 25 at `5591d372a1`, and 31 as written or with their sizes written in their types, 31 at `5591d372a1`. Of the ladder's 75 programs, 67 run, 67 at `5591d372a1`.

**Against the bound.** The record's line "The ladder:" (`explorations/coordinator/CLIMB-BATCH-39.md:757`, section 2, "The measures") put run 4's bound where run 3 left the ladder: no row of run 4 is a wall of the ladder, no wall stands in front of a rung of run 4, and the ladder could show a change of run 4 only as a program that moves back. The run stays at the bound: no program moved, forward or back.

**What moved.** No verdict. All 75 programs have the verdict that they had at `5591d372a1`. Walk prints the same bytes as the old code for all 75, run again on run 3's base build, and the checker's eight refusals have the same text. No new wall appeared. Below the verdicts, rung E's commit `cf04c3bed4` moved which calls fork in the compiled code: R-987's fix, a function costly only where it loops or calls one that does, leaves 4 calls of `forkIfProfitable` in the 67 programs' jars, against 15 at `5591d372a1`; the count moved in five programs, `W04Forward`'s from 7 to 0, and each prints what it printed (section 4). Rungs C (`4068ffc2ad`), H (`7e658f5aff`) and A (`4fb4cbd293`) moved nothing that the ladder shows.

**The first wall of the model.** It is still the model's own types under the checker (F-58, P-87, no row): `diag`, the batched product, the four `rows` and `flat` at unsized arrays, 7 programs. R-1172, `File` against `FileSupport`, stands second, at 1 program. The forward step, rung 53, runs compiled to its end and prints walk's four values, `loss = 2.0245645145698967` among them. Climb batch 40's run 1 takes R-1172 (rung Y); no rung of its runs 1 and 2 takes the first wall for the ladder's programs, which hold their own copies of the vocabulary's operations (section 5).

## 1. How it was run

The tree was `/home/user/fortress-ladder40`, on the branch `ladder-after-run-4-2026-12-10` at `f7f7f7edc4`. It was seeded from run 4's base build, `/home/user/fortress-base40` (`f7f7f7edc4`, `git status --porcelain` empty), with `explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base40 /home/user/fortress-ladder40 ladder-after-run-4-2026-12-10 f7f7f7edc4`, which printed 'seeded from /home/user/fortress-base40 (f7f7f7edc4) in 6 s'. The script listed no library source that differs from the base build's commit, and gave no warning that the copied build is the base's. The base build's `default_repository/caches-one/bytecode_cache` already held the one library's fourteen jars, `fortress.FortressLibrary.jar` among them (written 08:25:31 UTC), with the build's stamp, `77bdab292e07b9b8c9741630d49e6e17dcf2daa5`; the seeded copy held them too, so no `OneLibraryComponents.test` ran here. Nothing ran in the base build `/home/user/fortress-base40`, and nothing in the original tree was edited. After the runs, `git status --porcelain` in the worktree printed nothing.

The full run, after the skill's setup lines, in the worktree, from 08:28:38 UTC on 2026-12-10:

    nohup bash -c '( time explorations/compile-ladder/plan-38/probes/ladder.sh . ) > tmp/full.txt 2>&1; echo EXIT=$? >> tmp/full.txt' >/dev/null 2>&1 &

The script's last line, `EXIT=1`, is the status of its last test, as in the four notes before. Walk ran the last program, `W04Forward`, with exit 0, so the check `[ $wrc -ne 0 ]` failed. All 75 programs ran under walk with exit 0.

**The script.** `ladder.sh` is the text that runs 1 to 3 ran: `git diff 5591d372a1 f7f7f7edc4 -- explorations/compile-ladder/plan-38/probes` prints nothing. It links each program with `fortress link` (`1a06e1754e`). The ladder's programs did not change.

**What changed since `5591d372a1`.** C4's model and vocabulary did not change: `git diff --stat 5591d372a1 f7f7f7edc4 -- explorations/run-c4/src` prints nothing. So the plan-38 note's counts of model lines hold here. The library did not change: `git diff --name-only 5591d372a1 f7f7f7edc4 -- Library ProjectFortress/LibraryBuiltin` prints nothing. The implementation changed in 19 files of `ProjectFortress/src` (`git diff --name-only 5591d372a1 f7f7f7edc4 -- ProjectFortress/src`, each file's commit by `git log --format=%h 5591d372a1..f7f7f7edc4 -- <file>`):

- rung E (`cf04c3bed4`): `compiler/OverloadSet.java`, `compiler/codegen/CodeGen.java`, `compiler/codegen/ParallelismAnalyzer.java`, the new `DispatchOrderJUTest.java`, `ForkByWorkJUTest.java` and `ForwarderOrderJUTest.java` beside them, `compiler/runtimeValues/LibraryNames.java`, `runtimeSystem/BaseTask.java` and `runtimeSystem/LabelExit.java`;
- rung C (`4068ffc2ad`): `compiler/disambiguator/TypeDisambiguator.java`, a phase that both paths run, and the checker's `scala_src/typechecker/ApiTypeExtractor.scala`, `TypeWellFormedChecker.scala`, `impls/Functionals.scala` and `impls/Misc.scala`;
- rung H (`7e658f5aff`): walk's `interpreter/evaluator/BuildEnvironments.java`, `BuildNativeEnvironment.java`, `Evaluator.java`, `values/Constructor.java` and `values/MethodClosure.java`;
- rung A (`4fb4cbd293`): the specification and its probes, no code.

The other commits since `5591d372a1` are the record's, and `358f9dbc87`, which respells the team demo `tennisRanking` (`ProjectFortress/demos/tennisRanking.fss`), outside the ladder.

**The "before", run again.** The files of run 3's ladder are gone with its worktree, `/home/user/fortress-ladder39d`, which `git worktree list` no longer shows. So walk's outputs and the checker's refusals at `5591d372a1` were made again, on run 3's base build `/home/user/fortress-base39d` (`5591d372a1`, `git status --porcelain` empty), through `old-fortress.sh` with private caches folders in this worktree's `tmp/` (section 6, decision 1). Each program ran from a copy of the ladder's folder under `tmp/`, one program at a time:

    explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39d <worktree>/tmp/old-caches P.fss                                   # walk, each of the 75
    FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39d <worktree>/tmp/old-caches-one compile P.fss   # the 8 that the checker refuses

All 8 old compiles exited 255. 74 old walk runs exited 0 at once; `W02FileRead` exited 1 with 'FileNotFoundException' at `Library/File.fss:19`, since the copy held the `.fss` and `.fsi` files and not `ladder-names.txt`, which `ladder.sh` copies with them. Run again with the file beside it, it exited 0 and printed 'first two lines: emma, olivia; length 6' and 'readLines: 3 lines, the last ava'. `cmp` of each program's old walk output with the `<P>.walk.txt` that `ladder.sh` wrote found no difference in any of the 75. `diff` of each old compile's output with the `<P>.compile.txt` that `ladder.sh` wrote, after replacing each tree's path and each program folder's path with one word, printed nothing for any of the 8.

The machine had 4 CPUs (Intel Xeon Processor @ 2.10 GHz), OpenJDK 25.0.5.1 and `FORTRESS_THREADS=1`, with a load of 0.91 at the start. The full ladder took 28 min 3 s, against 18 min 52 s at `5591d372a1`. This is not a measurement. The old walk runs went on beside the ladder from 08:28:59 to 08:36:38 UTC, the old compiles of the 8 to 08:37:58 UTC, and the old compiles of section 4's count from about 08:38 to 08:49:08 UTC.

## 2. The ladder, then and now

"Checker" is a refusal by the compiled checker. A rung number with `b` is the other spelling of that rung. The column "at `5591d372a1`" is the "now" column of the run-3 note's section 2 (`plan-39/probes/ladder-after-run-3.md`). No verdict moved, so the column "moved by" is left out (section 6, decision 3).

| rung | program | at `5591d372a1` | now |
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

The 67 programs that run print what they printed at `5591d372a1`: their walk output is the same bytes as the old code's, and each compiled run matches walk's (`same=yes`). The forward step and the parsers, from each program's `run.txt` that `ladder.sh` wrote, less the JVM's 'Picked up _JAVA_OPTIONS' line:

    W03Parse:           parseFloat(-1.25e2) = -125.0
                        parseFloat(0.0625) = 0.0625
                        parseRow: 3 numbers, out[3] = 30.0          (W03bParseNoRange alike)
    W04Forward:         x1[2,3] = 0.9370378860396469
                        a[1,2,0] = 0.2081695701414838
                        pr[0,1] = 0.1947481131408917
                        loss = 2.0245645145698967

Sources and commands:

- The verdicts now come from `ladder.sh`'s output on the full run of section 1. 67 lines read 'walk=0 compile=0 run=0 same=yes stage=passes'. The other 8 read 'walk=0 compile=255 run=- same=- stage=checker', for `V12Diag`, `V23Batched`, `V25Rows`, `V26Rows2`, `V27Rows3`, `V28Rows3x2`, `V32Flat` and `W02FileRead`. The verdicts at `5591d372a1` come from the run-3 note, section 2.
- Walk's outputs and the checker's refusals were compared with the old code's, as section 1 says.

## 3. The walls, in the order that they stand

Each wall is listed at the rung that meets it first, with its row. Then come the programs that stop at it first, what this run shows behind it, and what of the model stands behind it. The model lines and operations are the plan-38 note's counts (its section 3), since the model and its vocabulary have not changed.

The first walls of the 75 programs: 67 run, 7 stop at the checker on the model's own types, and 1 at R-1172. Of the 53 rungs as written: 45 run, 7 stop at the checker on the model's own types, and 1 at R-1172. Of the 32 operations as written: 25 run, and 7 stop at the checker (`diag`, the batched product, the four `rows` and `flat`). As written or sized: 31 run, and `flat` alone stops at the checker, since the ladder has no sized spelling of it.

1. **The model's own types under the checker, F-58 and P-87, no row.** It is first met at rung 29, at the checker. Each refusal has the same text as at `5591d372a1`, by the old code's compile (section 1). The first lines, with each program's folder written `DIR`:

        DIR/V12Diag.fss:25:9-92:     Function body has type Array2[\RR64,0,s,0,s2\], but declared return type is Matrix[\RR64,s,s2\].
        DIR/V23Batched.fss:30:23-34: Could not check call to function plane
        DIR/V25Rows.fss:29:22-31:    Could not check call to function row      (V26Rows2 alike)
        DIR/V27Rows3.fss:29:33-46:   Could not check call to function row3     (V28Rows3x2 alike)
        DIR/V32Flat.fss:24:20-25:    Array[\RR64,(ZZ32, ZZ32)\] has no getter called sizes

   The second line of each call's refusal names the cause, for example `V25Rows`: '[\nat r, nat c\](Matrix[\RR64,r,c\], ZZ32)->Array[\RR64,ZZ32\] is not applicable to an argument of type (Array[\RR64,(ZZ32, ZZ32)\], ZZ32).' These are F-58's sites in the vocabulary: an `Array2` body against a declared `Matrix`, a sized view not applicable to an unsized `Array`, and `sizes` on an unsized `Array`.
   - Programs: 7, which are rungs 29, 40, 42, 43, 44, 45 and 49.
   - Behind it: the sized spellings pass the checker and run to their end: the `b` programs of rungs 29, 40, 42, 43, 44 and 45. Rung 49 has no sized spelling in the ladder. Behind rung 49's checker wall, by reading and not by a run, stands the form of R-1279: `flat(ms: Array[\RR64,(ZZ32,ZZ32)\]...)` reads `|m|` for `m <- ms` and runs `seq(ms)` (`V32Flat.fss:20-24`), the varargs of matrices of the Fable C5's sixth wall (`CLIMB-BATCH-40.md`, "Where the model stands today", item 6).
   - Model: the operations `diag`, the batched product, the four `rows` and `flat`. The plan-38 note gives no count of model lines for this wall.
2. **`File` against `FileSupport` under the checker, R-1172.** It is first met at rung 51, at the checker, with the same text as at `5591d372a1`, the tree's path written `TREE`:

        For characters,
        the return type of FileReadStream->Generator[\Char\] @ TREE/Library/File.fsi:84:5-90:8 should be a subtype of the
            return type of FileSupport.ReadStream->Generator[\String\] @ TREE/Library/FileSupport.fsi:100:5-106:8

   No spelling passes it while the program imports `File`.
   - Programs: 1, which is rung 51.
   - Behind it: this run does not show it. Probe B of climb batch 40 found, on `690f0eaa69` with its prototype of the fix, that rung 51 then stopped at R-1173 (`explorations/compile-ladder/plan-40/probes/loaders/REPORT.md`, section 7), which rung S of run 2 fixed (`c27be39363`). The planner's probe of climb batch 40 applied the same prototype on `5591d372a1` and compiled the Fable C5's loader past it, to the checker's crash at a `while` clause that binds (R-1401), which no `while` of rung 51 writes (`plan-40/probes/recheck/notes.md`, section 2, items 2 and 3).
   - Model: the loaders, model lines 43 and 83, and all of `FlatData`.

Sources and commands:

- The rows' statuses at `f7f7f7edc4`, read with `explorations/coordinator/tools/facts-extract.sh 'R-1172'`: R-1172 is NEGATIVE-VERIFIED (`explorations/fortress-gap-ledger.md:1118`).
- `explorations/coordinator/tools/facts-extract.sh 'F-58'` prints the fact behind wall 1: C4's error sites of its own under the compiled checker against the one library, 31 of them in `FlatArrays`.

## 4. What moved since the last run

- **Verdicts.** None moved. The counts stand where run 2 left them: 45 of 53 rungs as written, 51 with another spelling, 25 and 31 of the vocabulary's 32, 67 of 75 programs.
- **Rung E, below the verdicts: R-987, which calls fork.** E's fix of R-987 (`ParallelismAnalyzer.forComponentDoFirst` and `for_RewriteFnAppOnly`; `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why", step 5) counts a function of the component as costly only where its body loops or calls one that does; the base counted every function declared above the call. Each of the 67 programs that run was compiled again on the old code, `FORTRESS_LIBRARY=one old-fortress.sh /home/user/fortress-base39d <worktree>/tmp/old-caches-one2 compile P.fss` (exit 0 each), and the calls of `forkIfProfitable` were counted in `javap -c -p` of every class of each jar, old against the jar that `ladder.sh` linked now (section 6, decisions 4 and 5). Five programs moved; the other 62 fork nowhere, old and now:

        program            classes old  now   forks old  now
        V12bDiagSized          17       16        1       0
        V23bBatchedSized       21       20        1       0
        V26bRows2Sized         21       20        3       2
        V28bRows3x2Sized       22       21        3       2
        W04Forward             82       75        7       0
        all 67                658      647       15       4

  `W04Forward`'s 7 and `V12bDiagSized`'s 1 were in `run()`; `W04Forward`'s `run()` builds its weights as tuples of calls of its own `w[\r,c\](seed)` (`W04Forward.fss:100`, `:104-106`), declared above it, whose body is the library's `tabulate`. Which call each fork stood at was read from the rule and the methods, not traced call by call. The classes that went are task classes. All five print walk's lines, as at `5591d372a1`. The calls of `inATransaction`, rung D's count, are 61 in the 67 jars, old and now.
- **Rung E's other changes.** No ladder program writes `try`, `catch`, `finally`, `throw`, `label` or `exit`, draws `drandom`, or writes `atomic` (grep of `plan-38/probes/ladder/*.fss`, the comment lines left out), so R-890, R-891, R-1041 and R-876 do not reach it. No object of the ladder declares a field of its own, only its value parameters (an `awk` over the objects' bodies), so R-1349 does not either. Item 501, the group's joins on a JVM error, changes no run that ends normally. R-996's order of a dispatch method's tests and of a trait's forwarders holds on every compile now; by E's reading it changes no method that a call reaches, and the 67 programs ran on the one library's jars that the base build compiled on E's code.
- **Rung C.** The checker's eight refusals have the same text as at `5591d372a1`. No ladder program writes a numeral type as a parameter's type, a number type's name as a value, `asif`, a `typecase`, an object expression, or a conditional extension (grep; `where` appears only in a comment, `W04Forward.fss:62`); each method of the ladder's objects writes its parameter types, and no size of 2^31 or more is written. C's change of the disambiguator, which walk runs too, changes no walk output of the 75.
- **Rung H.** Walk prints the same bytes as at `5591d372a1` for all 75 programs and loads all 75. Each `if` of the ladder tests a `Boolean` or a comparison, none a `Maybe` (R-746); no program writes `exit`, `label` or `catch` (R-1040, R-1042), an array literal (R-12; `L12Zip`'s `<|[\ZZ32\] 1, 2, 3 |>` is the list's varargs operator, `Library/List.fsi:112`), a number type as a value or `asif`.
- **Rung A.** It edits no code; the ladder cannot show it.
- **The ledger's names.** No row of the ladder's walls changed its name since the run-3 note. No new wall appeared, and this run added no row.
- **The order now.** The model's own types (no row), then R-1172, as after runs 2 and 3. Of PLAN's phase 4, step 2, R-1172 is among the step's other walls, now named as climb batch 40's rung Y (`explorations/coordinator/PLAN.md:58` at `f7f7f7edc4`). Step 3, phase 5, takes the model's own types, which climb batch 40's rung M starts on the model's vocabularies (`PLAN.md:61`).

## 5. What stands in front of climb batch 40's rungs

Climb batch 40 has two runs (`explorations/coordinator/CLIMB-BATCH-40.md`, section 2, "The two runs"): run 1, rungs F, R, Y and M (section 4, `:477`, `:504`, `:533`, `:564`), on run 4's landing; run 2, rungs D, C, N and W (`:595`, `:625`, `:653`, `:683`), on run 1's. Its record's line "The ladder:" (`:385`) gives run 1's bound: rung 51 past R-1172, so 46 of 53 and 68 of 75, with no program of the model's own types moved, since the seven hold their own copies of the vocabulary's operations and no rung changes a ladder program. This run confirms the line's ground on `f7f7f7edc4`: the walls are the two of section 3, in that order, and nothing new stands in front of them. With another spelling it would be 52 of 53; the vocabulary's counts, 25 and 31 of 32, have no operation of rung 51 and do not move. Run 2 takes neither wall, so its bound is where run 1 leaves the ladder. These are bounds, not forecasts: a fix of one wall can show another behind it (F-443). The ladder can show a change of either run elsewhere only as a verdict that moves back: `ladder.sh` compares each compiled run's output with walk's, so a change of either path's output shows as `same=no`, a new refusal of the checker as `compile=255`, and a refusal at walk's load as `walk=` other than 0. Their "before" is this note's section 2.

**Run 1.**

- **F, the code generator's function values and generic functional methods (R-448, R-1402, R-564, R-594, R-565).** No ladder program passes an overloaded function as a value. Only `W04Forward` passes declared functions, `rmsn` and `sm` to its `rowsM` and `rows3` (`W04Forward.fss:112`, `:115`, `:117-118`), each declared once (`:13-14`), and it runs; every other function argument is a function expression or a local bound to one, as `vec(4, fn (i: ZZ32): RR64 => 0.5 i.asRR64)` (`V01Vec.fss:21`) and `rows(f, mat23())` (`V25Rows.fss:34`). No object of the ladder declares a functional method: their methods are dotted, `get`, `put`, `init0`, `replica[\U\]` and `Diag`'s `mul[\nat s2\]` (`V12Diag.fss:20-25`), and none names `self`. So none meets F's rows, and F's change can show only as a verdict that moves back.
- **R, the run time's names (R-1279, R-1388, R-1354, R-1368, R-1371, R-1300 traced).** R-1279's form is rung 49's, behind the checker (section 3, wall 1), and R's fix cannot move rung 49 while the checker refuses it. No program reads `ilk` (R-1388), runs `seq` over a matrix's elements (R-1300; the ladder's `seq` is over ranges and over `V32Flat`'s varargs), or makes an `array` at a tuple element type (R-1371). The ladder's objects declare `get`, `put` and `init0` at one parameter of their own index type each, as the library's `Array2` does (`Library/FortressLibrary.fsi:1891-1892`), and their callers' `base.get(i, j)` (`V20Heads.fss:22`) runs compiled, so R-1368's pair of declarations is not written.
- **Y, the library's loaders, comprehension and own rows (R-1172, R-1352, R-1383, R-1342's `Vector` half, R-1356, R-1377, R-1397, R-1398).** Y takes wall 2. Its fix gives `FileSupport`'s `characters()` the type of `File`'s (`Library/FileSupport.fsi:100`) and its six other causes; rung 51 calls `readLine()` and `close()`, which `File` declares as methods (`Library/File.fsi:31`, `:36`), on two lines and then on the whole file, twice (`W02FileRead.fss:5-24`). What stands behind R-1172 on this tree, this run does not show (section 3). No ladder program writes a comprehension (R-1352): `L12Zip`'s two lists are the varargs operator, and its `SUM` is over a zipped generator (`L12Zip.fss:6-8`). None reads `reverse` (R-1383), adds a number to a `Vector` (R-1342) or makes a matrix at a number type of its own (R-1356). Y changes three library files that the one library's jars hold, so the ladder after run 1 runs on jars compiled again.
- **M, the model's programs under the checker (R-1401, PLAN item 61, F-58's sites).** No `while` of the ladder binds: the five loops test a comparison (`W02FileRead.fss:9`, `W03Parse.fss:12`, `:37`, `:41`, `W03bParseNoRange.fss:17`, `:42`, `:46`). M's repair of the vocabularies is in `explorations/run-c4/src/FlatArrays.fsi` and `.fss` and the APL program's, which no ladder program imports (the ladder imports `File`, `LadderT`, `List` and `NatReflect` only), so wall 1 stands for the ladder after M: the seven programs keep their own copies, as written, of the sites that M repairs in C4's files (`Diag`'s body, `plane`, `row`, `row3` and `sizes` on an unsized array: `CLIMB-BATCH-40.md`, M's step 3).

**Run 2.**

- **D, the code generator's lazy initialisation, bridges and dispatch arms (R-1300, R-1357, R-1353, R-1369, R-1212, R-1389).** No ladder object extends a generic trait at a tuple: the objects extend `Vector`, `Matrix` and `Array3` at `RR64` and sizes (R-1300). No program reads a `String` through `Indexed` (R-1357): the parsers read `s[i]` and `|s|` on a `String` parameter (`W03Parse.fss:4`). The ladder's one overloaded pair of generic declarations, `LadderT`'s two `transpose` and two `^T` (`LadderT.fss:4`, `:11`, `:12-13`), takes a `Matrix` and an `Array3`, its static parameters sizes without bounds, and links and runs (R-1353, R-1212, R-1389). The three programs that open a size, `V17View`, `V20Heads` and `V21Unheads`, return the opening call's value at once at an unsized `Array` type (`V17View.fss:28-29`, `V20Heads.fss:29-31`, `V21Unheads.fss:29-31`) and run, so R-1369's later use of such a value is not written.
- **C, the checker's overloading and export forms (R-1382, R-1391, R-1395's checker half, R-1366, R-1264).** No object of the ladder declares a method at a tuple beside one at its elements (R-1382; the declarations above), extends a self-typed trait (R-1391), writes a `where` clause (R-1395) or an `opr` static parameter (R-1366). `LadderT`'s component adds to its api only the object `Transposed3`, which overloads no exported member (R-1264; `LadderT.fsi`, `LadderT.fss:5-10`). C changes what the checker refuses: its eight refusals now are the walls of section 3, and a ninth would show as `compile=255`.
- **N, the checker's numerals at their meeting (R-1373, R-1381, R-1380, R-1374, R-1375, R-1378, R-1379, R-1362, R-1370, R-1372, R-1396, R-1390).** The ladder's untyped `if`s join a numeral with a value of its default's type, as `if i = j then d[i] else 0.0 end` at `RR64` (`V12Diag.fss:20`), or two numerals of one default (`W03Parse.fss:9`); it writes no pair of numerals of two defaults, no generic identity of a numeral, no folded quotient as an argument, no `RR32`, no array literal, no `truncate`, no `typecase`, and no name declared both generic in a size and plain: the ladder's overloaded names are `LadderT`'s, above, and `exp` and `log`, generic in an index type beside `Number`'s functional methods (below). N changes what the checker accepts and refuses: a change would show as `compile=255` or `same=no`.
- **W, walk's overloading, getters and numerals (R-1385, R-1386, R-1367, R-1392, R-1393, R-1394, R-1360, R-1361, R-1376, R-1399, R-1384, R-1400, R-1395's walk half).** The ladder's three calls with `()` of a member, `readLine()`, `close()` and `t()`, call methods, not getters (`Library/File.fsi:31`, `:36`; `Library/FortressLibrary.fsi:1893`, `:1914`), so R-1360's refusal does not reach a ladder line; it reaches `FileSupport`'s ten getters read with `()`, which run 1's Y respells, and rung 51 runs through them under walk. The ladder's top-level declarations that share a name with a functional method of the library are generic: `exp` and `log` at an array (`V10Exp.fss:19`, `V11Log.fss:19`, `W04Forward.fss:8-9`), beside `Number`'s `log(self)` and `exp(self)` (`Library/FortressLibrary.fsi:375-376`), and `V24PlusPlanes`'s `+` at a `Matrix` and an `Array3` (`V24PlusPlanes.fss:19`), beside `Matrix`'s `+` (`:1906`); its other top-level operators are generic too (`grep -n '^opr'`). Walk loads all 75 under run 3's check of a generic beside a functional method (R-894); W's changes of the pair check (R-1385, R-1386, R-1367, R-1392 to R-1394) would show a refusal at load as `walk=` other than 0. No object's `extends` clause computes a size (R-1361), and no numeral of the ladder rounds to an infinity (R-1376), is a folded quotient at a float parameter (R-1399) or joins a quotient (R-1400), or is alone the body of a function expression (R-1384; the bodies are `0.5 i.asRR64`, `2.0 e` and the like).

**After climb batch 40.** The record's list of the walls that the next batch would take (`CLIMB-BATCH-40.md:909-916`) holds for the ladder as it stands: wall 1, the model's own types, is its item 2 for the models and stays in front of the ladder's seven programs, which M's repair of C4's files does not reach; what stands behind R-1172 for rung 51 once Y lands is not known from this run; and the list's item 4, R-1161 and R-995, stays beside the ladder, which meets neither.

## 6. Decisions, and for the record

- **Decision 1: the "before" made again.** The verdicts at `5591d372a1` are the run-3 note's, not run again. Its comparison files were gone with its worktree, so this run made walk's outputs of all 75 programs, and the checker's refusals of the 8, on run 3's base build through `old-fortress.sh` (section 1), as the run-3 note did for run 2. The alternative was the run-3 note's quotes alone. C changed the disambiguator, which walk runs, and H walk itself, and the quotes would miss a change outside the quoted lines. No decision of the curator covers the choice.
- **Decision 2: the old refusals by `compile`.** The old code's refusals were made by `fortress compile`, where `ladder.sh` runs `fortress link`, as in the two notes before. The refusal is the checker's, on the program's own text. The two texts were equal for all eight.
- **Decision 3: what moved each program.** This run is of the landed tree only. No verdict moved, so the column "moved by" of section 2 is left out, and that no rung moved a program rests on the 75 unchanged verdicts, the same walk bytes and the same refusals.
- **Decision 4: the forks counted.** The ladder's verdicts cannot show R-987's change, which the run-3 note's section 5 named as reaching the ladder's compiled tasks, so the 67 programs that run were compiled again on the old code and their forks counted in the bytecode (section 4), as the run-3 note counted rung D's transaction checks. The old jars were made by `compile` and the new by `link`. To rule out the command as the cause, `W04Forward` and `V12bDiagSized` were also compiled by `compile` on this tree's code, into a private caches folder (`FORTRESS_CACHES=<worktree>/tmp/new-caches-one FORTRESS_LIBRARY=one bin/fortress compile P.fss`, exit 0 each): 75 classes and 0 forks, and 16 and 0, as their linked jars. The ladder itself ran unchanged, as the brief asks; the count is apart from it.
- **Decision 5: each class read from the jar under a short name.** `unzip` writes some of the ladder's classes where `javap` cannot open them: it reads the jar's backslashes as folders, three names were too long for the file system, and `javap` answers 'Error: class not found' for each file whose name holds a character outside ASCII, as each function type's `Arrow` class does (`⚙`, `⟦`), since the shell sets no locale (a copy of one class as `a⚙b.class` is refused so, and as `a|b%c.class` read). So each class was read from the jar by Python's `zipfile`, written under a short name in a scratch folder, and given to `javap -c -p`. The run-3 note's count of `inATransaction` (its section 4) was taken through `unzip` and missed those classes, on both sides of its comparison: read so, `W03Parse`'s jar calls it at 20 places at `5591d372a1` and now, not 14, and `W03bParseNoRange`'s at 33, not 18 (`W03Parse`'s six more are in the `Arrow` class of `parseRow`'s type); `L03Dot` and `W01ParFor` have 4 each, as it said. Its command, run again on this tree's jars of `W03Parse` and `W03bParseNoRange`, gives its 14 and 18. Its finding, that rung D dropped the checks at the locals that no closure names, stands for the classes that it read; the others were not counted at `2f1b01c2d1`.
- **Defects.** None new. Every failure is under an open row (R-1172) or at F-58's sites in the vocabulary. No row was added or changed.
- **For FACTS.** None. The count is this note's, which climb batch 40's run 1 takes as the ladder's "before" (`CLIMB-BATCH-40.md:385`).
- **Commands.** The old code's runs of section 1, each in a copy of the ladder's folder, with its `ladder-names.txt`, under the worktree's `tmp/`, one program at a time. The count of section 4: for each jar, every entry ending `.class` read by `zipfile.ZipFile(jar).read(name)`, written as `c0000.class`, `c0001.class` and so on into a scratch folder, then `javap -c -p <the files>` and the occurrences of `forkIfProfitable` and of `inATransaction` in its output counted.
- **Questions for the curator.** None.

## 7. The worktree's caches

The worktree at `/home/user/fortress-ladder40` (`f7f7f7edc4`, `git status --porcelain` empty before this note) holds these caches, each carrying the build's stamp, `77bdab292e07b9b8c9741630d49e6e17dcf2daa5`.

- **`default_repository/caches`.** The seeded copy of the base build's: the prelude's five jars. Walk's entries for its library and the ladder's programs make 92 entries in `interpreter_cache/`.
- **`default_repository/caches-one`.** The one library's fourteen jars, the seeded copy of the base build's. Also the ladder's 67 linked programs and `LadderT.jar` beside them in `bytecode_cache/`, 82 jars in all, and 100 entries in `analyzed_cache/`.
- **`tmp/old-caches`, `tmp/old-caches-one` and `tmp/old-caches-one2`.** The private caches folders of the old code's runs, scratch; `tmp/new-caches-one` that of decision 4's two compiles on this tree's code, scratch.
