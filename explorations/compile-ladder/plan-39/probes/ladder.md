<!-- The compiled ladder of plan-38 run again, unchanged, on main's 690f0eaa69, the landing of climb batch 38c, by its ladder.sh on climb batch 39's base build, with each program's verdict at f9aca7fa2d and now, the walls in the order that they now stand with their ledger rows, programs and model lines, and what moved since the last run: climb batch 39's target list. -->

# The compiled ladder to microGPT, again, on `690f0eaa69`

**The count.** 11 of the ladder's 53 rungs run compiled as written and print what walk prints, 8 at `f9aca7fa2d`; 17 of 53 do when a rung may take another spelling in its own program, 15 at `f9aca7fa2d`. Of the 32 operations of the model's vocabulary (`explorations/run-c4/src/FlatArrays.fsi`), 0 run compiled as written and 3 with their sizes written in their types, `vec`, `zeros` and `keys`, as at `f9aca7fa2d`.

**What moved.** Three rungs now run as written, and nothing else moved. Rung 4, `println` of a number, is past R-1098, which climb batch 38c's rung D fixed (`aa0f065bd9`). Rung 12, a reduction over two zipped lists, is past R-1137, and rung 52, the loader's parser, is past R-1149's kind; climb batch 38's rung G fixed both rows (`d6d3485be`). The run confirms the record's expectation: R-1098's wall is gone, and so are the walls of R-1137 and R-1149's kind that PLAN's phase 4, step 2 expected gone. No program moved back. Every other program stops at the wall where it stopped at `f9aca7fa2d`, with the verifier on and with it off.

**The first wall of the model.** As before, it is R-1054's form in the library's own `Array2` and `Array3`. Every matrix and every rank-3 array fails verification as its class loads. 32 of the 75 programs stop there first, and 19 of the model's lines stand behind it. For the milestone of PLAN's phase 4, step 2, the library's `DOT` over two vectors runs compiled (rung 8). No matrix program runs as written: rungs 7, 15, 16 and 17 stop at R-1054 and, with the verifier off, at R-1234.

## 1. How it was run

The tree was a base build of `main` at `690f0eaa69`, made for this run at `/home/user/fortress-base39`. It is also climb batch 39's base build. It was made as the `fortress-repo` skill gives it. First `git worktree add --detach` at `690f0eaa69`, then `ant compileAll`, which started both caches folders again, empty. Then the library order, five compiles that each exited 0. Then the walk run of `ProjectFortress/tests/BooleanOps.fss`. Then the one library's fourteen components were compiled into `default_repository/caches-one`, with `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh onelib ProjectFortress/one_library_tests OneLibraryComponents.test`, which printed 'OK (14 tests)'. All fourteen jars were written on the first try. No compile exited 0 without its jar, the form of R-757. Nothing in the original tree was edited, and `git status --porcelain` in the base build printed nothing after the run.

The ladder's programs and `ladder.sh` are those of `explorations/compile-ladder/plan-38/probes/`, with no change. The model and its vocabulary have not changed since `f9aca7fa2d`, except two comment lines of `FlatData.fss`, so the plan-38 note's counts of model lines hold here. The library changed in `FortressLibrary.fsi`, `PureList.fsi` and `QuickCheck`, and the implementation in 30 files of `ProjectFortress/src` (`git diff --stat f9aca7fa2d 690f0eaa69`).

The machine had 4 CPUs (Intel Xeon Processor @ 2.30 GHz), OpenJDK 25.0.5.1 and `FORTRESS_THREADS=1`, with a load of 1.25 at the start. The full ladder took 11 min 49 s, against 15 min 9 s at `f9aca7fa2d` on a 2.10 GHz machine. This is not a measurement: the two runs were on different machines, and nobody checked that no other work ran beside this one.

The full run, after the skill's setup lines, in the base build:

    nohup bash -c '( time explorations/compile-ladder/plan-38/probes/ladder.sh . ) > tmp/full.txt 2>&1; echo EXIT=$? >> tmp/full.txt' >/dev/null 2>&1 &

The script's last line, `EXIT=1`, is the status of its last test: the walk check `[ $wrc -ne 0 ]` failed on the last program, `W04Forward`, because walk ran it. All 75 programs ran under walk with exit 0, and `W04Forward` printed the same four values as at `f9aca7fa2d`, such as `loss = 2.0245645145698967`.

## 2. The ladder, then and now

The rows are named as the ledger names them now. Two rows changed since the plan-38 note was written:

- The note's R-307, for a size that `reflect` makes at run time, is now R-1173. R-307's row says "a call that opens one is R-1173", and R-1173 quotes 'NoClassDefFoundError: n#75$RTTIc'.
- The note's R-1171 is now two rows. R-1171 holds the read `w[i,j]`, 'NoSuchMethodError ... \=_\{_\}(FZZ32, FZZ32)'. R-1234 holds the write `m[i,j] :=`, 'AbstractMethodError ... offset(Tuple⟦FZZ32,FZZ32⟧)'. Each verifier-off failure below is put under the row whose message it prints.

"Load" is a class that fails to load with the verifier on. "Run" is a failure at run time. "Off" is the same program run again with the verifier off. A rung number with `b` is the other spelling of that rung.

| rung | program | at `f9aca7fa2d` | now |
|---|---|---|---|
| 1 | `L01Hello` | runs | runs |
| 2 | `L02Arr` | runs | runs |
| 3 | `L03Dot` | runs | runs |
| 4 | `L04PrintNum` | run, R-1098 | **runs** |
| 5 | `L05PrintJux` | runs | runs |
| 6 | `L06Hyper` | runs | runs |
| 7 | `L07Mat2` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 7b | `L07bMat2Put` | runs | runs |
| 8 | `L08VecDot` | runs | runs |
| 9 | `L09VecSum` | runs | runs |
| 10 | `L10SumArr` | run, R-1169 | run, R-1169 |
| 10b | `L10bSumClause` | runs | runs |
| 11 | `L11MaxArr` | run, R-1169 | run, R-1169 |
| 11b | `L11bMaxClause` | runs | runs |
| 12 | `L12Zip` | load, R-1137; off, runs | **runs** |
| 13 | `L13Sizes` | load, R-1054; off, runs | load, R-1054; off, runs |
| 14 | `L14VecArith` | run, R-643 | run, R-643 |
| 15 | `L15MatVec` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 16 | `L16MatMul` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 17 | `L17MatT` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 18 | `V01Vec` | load, R-1173 | load, R-1173 |
| 18b | `V01bVecSized` | runs | runs |
| 19 | `V02Zeros` | load, R-1173 | load, R-1173 |
| 19b | `V02bZerosSized` | runs | runs |
| 20 | `V03Keys` | load, R-1173 | load, R-1173 |
| 20b | `V03bKeysSized` | runs | runs |
| 21 | `V04Mat` | load, R-1173 | load, R-1173 |
| 21b | `V04bMatSized` | load, R-1054; off, R-1171 | load, R-1054; off, R-1171 |
| 22 to 28 | `V05Times`, `V06DivArr`, `V07DivScalar`, `V08Greater`, `V09Sqrt`, `V10Exp`, `V11Log` | run, R-1170, each | run, R-1170, each |
| 29 | `V12Diag` | checker, F-58, no row | checker, F-58, no row |
| 29b | `V12bDiagSized` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 30 | `V13Transpose` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 31 | `V14Transpose3` | load, R-1054; off, runs | load, R-1054; off, runs |
| 32 | `V15TransposeOp` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 32b | `V15bTransposeOpApi` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 33 | `V16TransposeOp3` | load, R-1054; off, runs | load, R-1054; off, runs |
| 33b | `V16bTransposeOp3Api` | load, R-1054; off, R-537's kind | load, R-1054; off, R-537's kind |
| 34 | `V17View` | load, R-1173 | load, R-1173 |
| 34b | `V17bViewSized` | run, R-1171 | run, R-1171 |
| 35 | `V18Row` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 36 | `V19Row3` | load, R-1054; off, runs | load, R-1054; off, runs |
| 37 | `V20Heads` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 37b | `V20bHeadsSized` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 38 | `V21Unheads` | load, R-1054; off, R-1173 | load, R-1054; off, R-1173 |
| 38b | `V21bUnheadsSized` | load, R-1054; off, R-1171 | load, R-1054; off, R-1171 |
| 39 | `V22Plane` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 40 | `V23Batched` | checker, F-58, no row | checker, F-58, no row |
| 40b | `V23bBatchedSized` | load, R-1054; off, R-1171 | load, R-1054; off, R-1171 |
| 41 | `V24PlusPlanes` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 42 | `V25Rows` | checker, F-58, no row | checker, F-58, no row |
| 42b | `V25bRowsSized` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 43 | `V26Rows2` | checker, F-58, no row | checker, F-58, no row |
| 43b | `V26bRows2Sized` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 44 | `V27Rows3` | checker, F-58, no row | checker, F-58, no row |
| 44b | `V27bRows3Sized` | load, R-1054; off, R-1170 | load, R-1054; off, R-1170 |
| 45 | `V28Rows3x2` | checker, F-58, no row | checker, F-58, no row |
| 45b | `V28bRows3x2Sized` | load, R-1054; off, R-1170 | load, R-1054; off, R-1170 |
| 46 | `V29Gather` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 46b | `V29bGatherSized` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 47 | `V30Onehot` | load, R-1173 | load, R-1173 |
| 47b | `V30bOnehotSized` | load, R-1054; off, R-1171 | load, R-1054; off, R-1171 |
| 48 | `V31Pick` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 48b | `V31bPickSized` | load, R-1054; off, R-1234 | load, R-1054; off, R-1234 |
| 49 | `V32Flat` | checker, F-58, no row | checker, F-58, no row |
| 50 | `W01ParFor` | runs | runs |
| 51 | `W02FileRead` | checker, R-1172 | checker, R-1172 |
| 52 | `W03Parse` | run, R-1149's kind | **runs** |
| 52b | `W03bParseNoRange` | runs | runs |
| 53 | `W04Forward` | load, R-1054; off, R-1171 | load, R-1054; off, R-1171 |

The 75 programs are the 53 rungs and the 22 programs of `ladder/` whose name has a `b`. The plan-38 note counts 24 other spellings. `ladder.sh` runs the 75 programs of `ladder/` that export `Executable`.

The three programs that moved print walk's lines compiled (`tmp/ladder/<P>.run.txt` of the base build):

    L04PrintNum:  42
                  2.5
    L12Zip:       zip sum = 32
    W03Parse:     parseFloat(-1.25e2) = -125.0
                  parseFloat(0.0625) = 0.0625
                  parseRow: 3 numbers, out[3] = 30.0

Sources and commands:

- The verdicts now: `ladder.sh`'s output on the full run above, `tmp/full.txt` of the base build. The verdicts at `f9aca7fa2d` come from the plan-38 note, section 2.
- The verifier-off rows come from the first `Caused by:` line of each `<P>.off.txt`. A message that names `offset` is put under R-1234. One that names `\=_\{_\}(FZZ32, FZZ32)` on a matrix or a view is put under R-1171.

## 3. The walls, in the order that they stand

Each wall is listed at the rung that meets it first, with the verifier on or off, and its row. Then come the programs that stop at it first, with the verifier on, and the programs that meet it with the verifier off behind R-1054. Last comes what of the model stands behind it. The model lines and operations are the plan-38 note's counts (its section 3), since the model and its vocabulary have not changed. A model line counts under each wall that one of its operations meets.

The first walls of the 75 programs: 18 run, 32 stop at R-1054, 2 at R-1169, 1 at R-643, 6 at R-1173, 1 at R-1171, 7 at R-1170, 7 at the checker on the model's own types, and 1 at R-1172. Of the 53 rungs as written: 11 run, 18 stop at R-1054, 2 at R-1169, 1 at R-643, 6 at R-1173, 7 at R-1170, 7 at the checker on the model's own types, and 1 at R-1172.

1. **A matrix or rank-3 array fails to load, R-1054's form in the library's `Array2` and `Array3`.** It is first met at rung 7, at the class loader: 'VerifyError: Bad local variable type ... Array2⟦FRR64,0,3,0,4⟧$DefaultTraitMethods.\=_\{_\}(Any) @37: aload_2'. It was @41 at `f9aca7fa2d`, and `Array3`'s is now @32 where it was @14. R-1054 holds the form. Its row names, as one-library sites, only `RangeInternals`' `FullRange2D` and `FullRange3D`, because the plan-38 note's note for `Array2` and `Array3` did not fit (its section 4).
   - Programs: the first wall of 32, which are rungs 7, 13, 15, 16, 17, 30, 31, 32, 33, 35, 36, 37, 38, 39, 41, 46, 48 and 53, and the `b` programs of rungs 21, 29, 32, 33, 37, 38, 40, 42, 43, 44, 45, 46, 47 and 48. With the verifier off, 4 of them run: rungs 13, 31, 33 and 36.
   - Model: 22 of the 32 operations and 19 model lines, which are 24, 40, 48 to 50, 52 to 56 and 58 to 66.
2. **The write `m[i,j] :=` reaches `offset` of a pair, which `__DefaultMatrix` lacks, R-1234.** It is first met at rung 7 with the verifier off, at the run: 'AbstractMethodError: Receiver class ...__DefaultMatrix⟦FRR64,3,4⟧ does not define or inherit ... offset(Tuple⟦FZZ32,FZZ32⟧)'. Rung 39 meets it on the program's `PlaneView`.
   - Programs: 19 behind R-1054, which are rungs 7, 15, 16, 17, 30, 32, 35, 37, 39, 41, 46 and 48, and the `b` programs of rungs 29, 32, 37, 42, 43, 46 and 48.
   - Model: the plan-38 note counted this wall and the next as one wall, behind the same lines as R-1054 and every view of the vocabulary. This run does not split those lines between the two rows.
3. **A nullary big operator as another call's argument, R-1169.** It is first met at rung 10, at the run: 'IncompatibleClassChangeError: Class ...FVoid does not implement the requested interface \=Arrow⟦Tuple⟦...BigOperator...'. A program passes it with the clause form (rungs 10b and 11b).
   - Programs: 2, which are rungs 10 and 11.
   - Model: lines 23 and 47.
4. **A `Vector`'s `+` and `-`, R-643.** It is first met at rung 14, at the run: 'NoSuchMethodError: ...Vector⟦FRR64,4⟧.\=ivmap...', at `Library/FortressLibrary.fss:2805`.
   - Programs: 1, which is rung 14.
   - Model: lines 27, 72, 73 and 74, and every `+` or `-` of two arrays in `step` behind R-1054.
5. **A size that `reflect` makes at run time, R-1173.** The plan-38 note named it R-307. It is first met at rung 18, at the class loader: 'NoClassDefFoundError: n#86$RTTIc' in the one library's `array[\E\](n)`, where it was `n#75`. Rungs 21 and 47 print `n#87`, and rungs 34 and 38 print `n#1`. A program passes it by writing its sizes in its types (rungs 18b, 19b and 20b).
   - Programs: the first wall of 6, which are rungs 18, 19, 20, 21, 34 and 47. With the verifier off, each of them stops at it again. It is also behind R-1054 in rung 38.
   - Model: 15 operations, and 16 model lines, which are 24, 40, 43, 47, 48, 49, 50, 52, 56, 58, 65, 66, 83, 84, 85 and 88.
6. **The read `w[i,j]` on an object below `Matrix`, R-1171.** It is first met at rung 21b with the verifier off: 'NoSuchMethodError: ...Matrix⟦FRR64,2,3⟧.\=_\{_\}(FZZ32, FZZ32)'. With the verifier on, it is first met at rung 34b, on the program's `PView⟦12,2,3⟧`. A program passes it with `get`.
   - Programs: the first wall of 1, which is rung 34b. Behind R-1054 it stops 5 more: the `b` programs of rungs 21, 38, 40 and 47, and rung 53, the forward step.
   - Model: as for R-1234 above.
7. **An array's generic `map` or `ivmap` called through `Array[\E,I\]`, R-1170.** It is first met at rung 22, at the run: 'AbstractMethodError: Receiver class ...__DefaultVector⟦FRR64,4⟧ does not define or inherit ... \=ivmap' (`map` in rungs 24 to 28).
   - Programs: the first wall of 7, which are rungs 22 to 28. Behind R-1054 it stops 2 more: the `b` programs of rungs 44 and 45, on `Row3View`'s `map` and `ivmap`.
   - Model: 7 operations, and 12 model lines, which are 22, 23, 26, 27, 29, 54, 55, 56, 59, 72, 73 and 74.
8. **The model's own types under the checker, F-58 and P-87, no row.** It is first met at rung 29, at the checker. No ledger row holds these refusals. They are F-58's sites in the vocabulary, and the sized `b` spellings pass the checker. The first lines of each are below.
   - Programs: 7, which are rungs 29, 40, 42, 43, 44, 45 and 49.
   - Model: the operations `diag`, the batched product, the four `rows` and `flat`. The plan-38 note gives no count of model lines for this wall.
9. **Two generic `^T` of one name imported from an api, R-537's kind.** It is met only at rung 33b with the verifier off, behind R-1054: 'Unable to read serialized data for LadderT⚙$postfix ^T...Arrow⟦...Array3⟦FRR64,0,a,0,b,0,c⟧,...Array3⟦FRR64,0,a,0,c,0,b⟧⟧, recommend you delete the Fortress bytecode cache and relink'. R-537 holds the message for two generic declarations of one name whose parameters have different bounds. This pair differs in its parameter types, a `Matrix` and an `Array3`, and in its number of static parameters. The plan-38 note's note for R-537 did not fit (its section 4), so no row names this pair.
   - Programs: 1 behind R-1054, which is rung 33b.
   - Model: the model's own pair at `FlatArrays.fsi:31-32`. The plan-38 note gives no count of model lines for it.
10. **`File` against `FileSupport` under the checker, R-1172.** It is first met at rung 51, at the checker. No spelling passes it while the program imports `File`.
    - Programs: 1, which is rung 51.
    - Model: the loaders, model lines 43 and 83, and all of `FlatData`. R-1149's kind no longer stands behind it: rung 52 runs.

The first lines of the checker's refusals of wall 8, from `<P>.compile.txt` of the base build:

    V12Diag.fss:25:9-92:     Function body has type Array2[\RR64,0,s,0,s2\], but declared return type is Matrix[\RR64,s,s2\].
    V23Batched.fss:30:23-34: Could not check call to function plane
                             - [\nat a, nat b, nat c\](Array3[\RR64,0,a,0,b,0,c\], ZZ32)->Array[\RR64,(ZZ32, ZZ32)\] is not applicable to an argument of type (Array[\RR64,(ZZ32, ZZ32, ZZ32)\], ZZ32).
    V25Rows.fss:29:22-31:    Could not check call to function row      (V26Rows2 alike)
                             - [\nat r, nat c\](Matrix[\RR64,r,c\], ZZ32)->Array[\RR64,ZZ32\] is not applicable to an argument of type (Array[\RR64,(ZZ32, ZZ32)\], ZZ32).
    V27Rows3.fss:29:33-46:   Could not check call to function row3     (V28Rows3x2 alike)
    V32Flat.fss:24:20-25:    Array[\RR64,(ZZ32, ZZ32)\] has no getter called sizes

And of wall 10:

    W02FileRead: For characters,
    the return type of FileReadStream->Generator[\Char\] @ Library/File.fsi:84:5-90:8 should be a subtype of the
        return type of FileSupport.ReadStream->Generator[\String\] @ Library/FileSupport.fsi:100:5-106:8

The forward step, rung 53, passes the checker and the code generator at sized types, as before. It stops at R-1054 in `Matrix.tabulate` (`Library/FortressLibrary.fss:3129`) while it makes its first weight. With the verifier off, it stops at R-1171's read on `Matrix⟦FRR64,5,4⟧`.

Sources and commands:

- The rows: `explorations/coordinator/tools/facts-extract.sh 'R-N'` for R-1054, R-1234, R-1169, R-643, R-1173, R-1171, R-1170, R-537 and R-1172, each NEGATIVE-VERIFIED at `690f0eaa69`. R-1098, R-1137 and R-1149 are FIXED.
- `facts-extract.sh 'ledger-find:WORDS'` for 'aload_2', 'DefaultTraitMethods', 'Array2', 'Array3', 'RTTIc' and 'offset pair' found no row other than those above that holds the failures of walls 1, 2, 5 and 6.

## 4. What moved since the last run

- **Gone, as the record expected.**
  - R-1098, wall 1 of the plan-38 note: rung 4 runs (climb batch 38c, rung D, `aa0f065bd9`).
  - R-1137, its wall 5: rung 12 runs (climb batch 38, rung G, `d6d3485be`).
  - R-1149's kind, its wall 11: rung 52 runs (the same commit). The `#` range subscript of a string, `s[j # (n - j)]`, now runs compiled.
- **Counts.** Rungs that run as written went from 8 to 11 of 53. With another spelling, they went from 15 to 17 of 53. The vocabulary's operations are unchanged, at 0 of 32 as written and 3 sized.
- **Unchanged.** Each of the other 72 programs stops at the same first wall as at `f9aca7fa2d`, and at the same wall with the verifier off.
- **The walls' messages.** Only offsets and generated names differ. R-1054's offset is @37 in `Array2` (it was @41) and @32 in `Array3` (it was @14). The opened size name of R-1173 is `n#86` or `n#87` (it was `n#75`).
- **The ledger's names.** The plan-38 note's R-307 is R-1173 now, and its R-1171 is now R-1171 and R-1234. No new wall appeared, and no row was added by this run.
- **The order now.** R-1054, R-1234, R-1169, R-643, R-1173, R-1171, R-1170, the model's own types (no row), R-537's kind and R-1172. Of these, PLAN's phase 4, step 2 takes R-1054, R-1234 and R-1171, R-1169, R-643, R-1170 and R-1172. Step 3 takes R-1173, the model's own types and R-537's kind.

## 5. The base build's caches

The base build at `/home/user/fortress-base39` (`690f0eaa69`, `git status --porcelain` empty) holds these caches. Both caches folders carry the build's stamp, `b4fddafe9714370c72426efb3a641224c45b8cb1`.

- **`default_repository/caches`.** The prelude's five jars from the library order: `fortress.AnyType.jar`, `fortress.CompilerBuiltin.jar`, `fortress.CompilerLibrary.jar`, `fortress.CompilerAlgebra.jar` and `CompilerSystem.jar`. Walk's entries for its library and `BooleanOps`. Walk's entries for the ladder's programs, copied to the base build's `tmp/ladder`: 76 of the 92 entries of `interpreter_cache/` and 77 of the 111 of `interpreter_parsed_cache/`.
- **`default_repository/caches-one`.** The one library's fourteen jars, compiled by `OneLibraryComponents.test`. Also the ladder's compiled programs, from `tmp/ladder`: 67 program jars beside the fourteen in `bytecode_cache/`, and 68 of the 99 entries of `analyzed_cache/`.
