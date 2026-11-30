<!-- A ladder of 53 microGPT-shaped programs, from one printed line to one forward step of the model's kernels, each run under walk and then compiled under FORTRESS_LIBRARY=one and run on main's head f9aca7fa2d with no change to the tree, with each wall in the order met, its ledger row, and the spellings that pass it; rerun it after each batch with ladder.sh beside this note. -->

# The compiled ladder to microGPT, on `f9aca7fa2d`

**The count.** 8 of the ladder's 53 rungs run compiled as written and print what walk prints; 15 of 53 do when a rung may take another spelling in its own program. Of the 32 operations of the model's vocabulary (`explorations/run-c4/src/FlatArrays.fsi`), 0 run compiled as written and 3 with their sizes written in their types: `vec`, `zeros` and `keys`.

**What this probe adds to the record.** Of the 53 rungs, 5 are held by gated tests, 5 were run by earlier probes on older code, and 43 are run here for the first time; the 24 other spellings are all run here for the first time. The held rungs ran too, since the driver ran them before the coordinator's addition to the brief arrived, and each gave its test's verdict.

**The first wall of the model.** Every matrix and every rank-3 array stops as its class loads, at row 1054's form in the library's own `Array2` and `Array3`. A program can spell its own subscripts past it with `get` and `put`, but not the library's matrix algebra, which subscripts inside. 19 of the model's lines stand behind it.

## 1. How it was run

The tree was a worktree seeded from the main tree at `f9aca7fa2d`, the landing of climb batch 37b plus `a2fdc0b4be`. Its one-library jars were those of the base, with `NativeArray` compiled again after `a2fdc0b4be`'s edit. The first compile of `NativeArray` exited 0 and wrote no jar, row 757's form, and the second one, after a `touch` of the source, wrote the jar. Nothing in the original tree was edited. The machine had 4 CPUs (Intel Xeon @ 2.10 GHz), OpenJDK 25 and `FORTRESS_THREADS=1`, and no other work ran beside the probe. The full ladder took 15 min 9 s.

For each program, `ladder.sh` does four things:

- It runs the program under walk, which gives the expected output.
- It compiles the program under `FORTRESS_LIBRARY=one`. A compile that exits non-zero is put at the checker, or at the code generator when its output names a Java exception or "Can't compile".
- It runs the program with the JVM's verifier on, and compares the output with walk's.
- When a class fails to load, it runs the program again with the verifier off (`-XX:+UnlockDiagnosticVMOptions -XX:-BytecodeVerificationRemote`) and reports what stands behind the load wall. That run is a flag of the JVM, not a change to the tree, and no verdict below counts it as passing.

Each rung of the ladder is one program, written as it stands in the model or in its vocabulary. A program whose name has a `b` after its number takes another spelling of the rung above it, which goes past that rung's first wall. The inputs of the vocabulary's programs come from the sized factories `vector`, `matrix` and `array3`. The vocabulary's generics take the index bound `I extends Index` (PLAN item 61). `LadderT.fsi` and `LadderT.fss` declare `^T` in an api, as `FlatArrays.fsi` does. `ladder-names.txt` is the file that the file-read rung reads.

Sources and commands:

- `ladder.sh <tree> [Program ...]`, run after the setup lines of the `fortress-repo` skill. It needs the one library's fourteen jars in `<tree>/default_repository/caches-one`. With no program named, it runs every program of `ladder/` that exports `Executable`. It prints one verdict line for each program, and writes its scratch to `<tree>/tmp/ladder`.
- The full run: `nohup bash -c '( time explorations/compile-ladder/plan-38/probes/ladder.sh . ) > tmp/full.txt 2>&1; echo EXIT=$? >> tmp/full.txt' &`. Rungs V15 and V16 were run again after their programs were respelled `(m)^T`, since `f()^T` is a static error by the specification (row 144).
- The defects' small programs are in `defects/`.

## 2. The ladder

Each line gives the rung, its program, what the rung does, the verdict under walk, and the verdict compiled: the stage at which it stops, or "runs" when it prints walk's lines. The kind of each rung is "held" (held by a gated test, with the test named), "earlier" (run by an earlier probe, with what changed since) or "new" (run here for the first time).

### The library's rungs

1. `L01Hello`. One `println` of a string. Walk runs it. Compiled, it runs. Held: `OneLibraryRunHello`, which passed at climb batch 37b's gate.
2. `L02Arr`. An `Array1` of `ZZ32` written in a `seq` loop and one element read. Walk runs it. Compiled, it runs. Held: `OneLibraryArr`.
3. `L03Dot`. A dot product of two `Array1` of `RR64` in the program's own loop. Walk runs it. Compiled, it runs. Held: `OneLibraryDot`. The rehearsals' `Dot.fss` calls `asFloat`, which the one library no longer declares, so it now stops under walk too; `L03Dot` writes `i.asRR64`.
4. `L04PrintNum`. `println` of a `ZZ32` and of an `RR64`. Walk runs it. Compiled, it stops at the run with 'NoSuchMethodError: ... FortressLibrary.println(fortress.FortressLibrary$Number)', row 1098. Held: `XXXOneLibraryRunHalf` and `XXXOneLibraryRunVarargs`.
5. `L05PrintJux`. `println` of strings juxtaposed with numbers, the form of `MicroGptFlat.fss:81` and `:90`. Walk runs it. Compiled, it runs. New.
6. `L06Hyper`. The model's hyperparameter lines 17 and 18, top-level tuple bindings with numeral powers, and line 77's `lr0 (1 - (1.0 s) / nSteps)`. Walk runs it. Compiled, it runs. New.
7. `L07Mat2`. A matrix from `array2[\RR64,3,4\]()`, written and read by `m[i,j]`. Walk runs it. Compiled, it stops at the load of a class with 'VerifyError: Bad local variable type ... Array2⟦FRR64,0,3,0,4⟧$DefaultTraitMethods.\=_\{_\}(Any) @41: aload_2', row 1054. With the verifier off, the write stops with 'AbstractMethodError ... __DefaultMatrix⟦FRR64,3,4⟧ ... offset(Tuple⟦FZZ32,FZZ32⟧)', row 1171. Earlier: the rehearsal's `MatVec` stopped at its W15 on `832f7d0d91`. Row 992 has been fixed since, and the wall in front of it is now row 1054's form.
   - `L07bMat2Put` writes `m.put((i,j), x)` and reads `m.get((i,j))`. Compiled, it runs. New.
8. `L08VecDot`. The library's `DOT` on two `Vector[\RR64,4\]`. Walk runs it. Compiled, it runs. Earlier: the rehearsal's `DotLib` stopped at its W16. Row 732 has been fixed since.
9. `L09VecSum`. `SUM[\RR64\][i <- 0#4] a[i] b[i]` over two vectors. Walk runs it. Compiled, it runs. New for vectors. `OneLibraryRangeReduction` holds the reduction over a range of `ZZ32`.
10. `L10SumArr`. `SUM a` over an array as its generator, the form of `MicroGptFlat.fss:23` and `:47`. Walk runs it. Compiled, it stops at the run with 'IncompatibleClassChangeError: Class ...FVoid does not implement the requested interface \=Arrow⟦Tuple⟦...BigOperator...', row 1169. New.
    - `L10bSumClause` writes `SUM[x <- a] x`. Compiled, it runs. New.
11. `L11MaxArr`. `BIG MAX a`, the form of `MicroGptFlat.fss:23`. Walk runs it. Compiled, it stops at the run, row 1169, with the same message. New.
    - `L11bMaxClause` writes `BIG MAX[x <- a] x`. Compiled, it runs. New.
12. `L12Zip`. `SUM` over `xs.zip[\ZZ32\](ys)` of two lists. Walk runs it. Compiled, it stops at the load of a class with 'VerifyError: Bad type on operand stack ... FortressLibrary⚙$\=fn@4067...', row 1137. With the verifier off, it runs. Held: `XXXOneLibraryRunConditionalReduction`.
13. `L13Sizes`. A `Vector[\RR64,4\]` and a `Matrix[\RR64,3,4\]`, with `|v|`, `v[2]`, `m.sizes` and `|m|`. Walk runs it. Compiled, it stops at the load of a class at `m.sizes`, row 1054. With the verifier off, it runs. New.
14. `L14VecArith`. A vector's `+` and `-`, and `0.5 a`. Walk runs it. Compiled, it stops at the run with 'NoSuchMethodError: ... Vector⟦FRR64,4⟧.\=ivmap...', row 643. Earlier: `SkOneVecOps` of climb batch 36's rung C skeptic (`compile-ladder/rung-one-library-run-walls/SKEPTIC.md`) met the same, and three batches have landed since.
15. `L15MatVec`. The library's `m v`. Walk runs it. Compiled, it stops at the load of a class, row 1054, and with the verifier off at row 1171. Earlier: the rehearsal's `MatVecLib` met W15, as rung 7 did.
16. `L16MatMul`. The library's `m n`. Walk runs it. Compiled, it stops as rung 15 does. Earlier: as rung 15.
17. `L17MatT`. The library's `m.t()`. Walk runs it. Compiled, it stops as rung 15 does. New.

### The vocabulary's rungs

Each of these is one operation of `FlatArrays.fss`, as written.

18. `V01Vec`, `vec`. Walk runs it. Compiled, it stops at the load of a class with 'NoClassDefFoundError: n#75$RTTIc' in `array[\RR64\](n)`, which passes `reflect(n)` (`Library/FortressLibrary.fss:2499`), row 307. New.
    - `V01bVecSized` writes `vector[\RR64,n\]().tabulate(f)` with `n` a static parameter. Compiled, it runs. New.
19. `V02Zeros`, `zeros`. Walk runs it. Compiled, it stops at row 307. New.
    - `V02bZerosSized` runs compiled. New.
20. `V03Keys`, `keys`. Walk runs it. Compiled, it stops at row 307. New.
    - `V03bKeysSized` runs compiled. New.
21. `V04Mat`, `mat`. Walk runs it. Compiled, it stops at row 307. New.
    - `V04bMatSized` stops at row 1054 in the library's `Matrix.tabulate` (`Library/FortressLibrary.fss:3129`). With the verifier off it stops at row 1171's read, 'NoSuchMethodError ... Matrix⟦FRR64,2,3⟧.\=_\{_\}(FZZ32, FZZ32)'. New.
22. `V05Times` to 28. `V11Log`: `×`, `/` of two arrays, `/` by a scalar, `>`, `SQRT`, `exp` and `log`. Each runs under walk. Compiled, each stops at the run, at the rank-1 line, with 'AbstractMethodError: Receiver class ...__DefaultVector⟦FRR64,4⟧ does not define or inherit ... \=ivmap' (or `map`) at `Array`'s schema, row 1170. New.
29. `V12Diag`, `Diag` and `diag(v) m`. Walk runs it. The checker refuses it: 'Function body has type Array2[\RR64,0,s,0,s2\], but declared return type is Matrix[\RR64,s,s2\]', at `ivmap` in `mul`. This is one of the model's own sites under the checker (F-58). New.
    - `V12bDiagSized` builds `mul`'s result with the sized factory's `tabulate`. Compiled, it stops at row 1054, and with the verifier off at row 1171. New.
30. `V13Transpose`, `transpose` of a matrix. Walk runs it. Compiled, it stops at row 1054, and with the verifier off at row 1171. New.
31. `V14Transpose3`, `Transposed3` over a rank-3 array. Walk runs it. Compiled, it stops at the load of `Array3`'s class, row 1054 (@14). With the verifier off, it runs. New.
32. `V15TransposeOp`, `(m)^T` declared in the program. Walk runs it. Compiled, it stops at row 1054, and with the verifier off at row 1171. New.
    - `V15bTransposeOpApi` imports `^T` from an api, as the model does. Compiled, it stops at the same place. New.
33. `V16TransposeOp3`, `(t)^T` of a rank-3 array. Walk runs it. Compiled, it stops at row 1054. With the verifier off, it runs. New.
    - `V16bTransposeOp3Api` imports the two `^T` from an api. Compiled, it stops at row 1054. With the verifier off, it stops at 'Unable to read serialized data for LadderT⚙$postfix ^T...', row 537's kind: two generic declarations of one name. New.
34. `V17View`, `view` through `reflect`. Walk runs it. Compiled, it stops at row 307, 'NoClassDefFoundError: n#1$RTTIc'. New.
    - `V17bViewSized` uses `PView[\12,2,3\]` itself. Compiled, it stops at the run with 'NoSuchMethodError: ... PView⟦12,2,3⟧.\=_\{_\}(FZZ32, FZZ32)' at `w[1,2]`, row 1171, with the verifier on. New.
35. `V18Row`, `row` and `RowView`. Walk runs it. Compiled, it stops at row 1054, on its input matrix, and with the verifier off at row 1171. New.
36. `V19Row3`, `row3` and `Row3View`. Walk runs it. Compiled, it stops at row 1054. With the verifier off, it runs. New.
37. `V20Heads`, `heads` through `reflect`. Walk runs it. Compiled, it stops at row 1054, on its input matrix, before `reflect`. With the verifier off, it stops at row 1171. New.
    - `V20bHeadsSized` stops at the same places. New.
38. `V21Unheads`, `unheads` through `reflect`. Walk runs it. Compiled, it stops at row 1054, and with the verifier off at row 307. New.
    - `V21bUnheadsSized` stops at row 1054, and with the verifier off at row 1171's read on `UnheadsView`. New.
39. `V22Plane`, `plane` and `PlaneView`. Walk runs it. Compiled, it stops at row 1054. With the verifier off, it stops at 'AbstractMethodError ... PlaneView⟦2,3,4⟧ ... offset', row 1171. New.
40. `V23Batched`, the batched product of two rank-3 arrays. Walk runs it. The checker refuses it: 'Could not check call to function plane', on an unsized `Array[\RR64,(ZZ32, ZZ32, ZZ32)\]`. This is the model's static types (F-58, P-87). New.
    - `V23bBatchedSized` writes it at sized types, element by element. Compiled, it stops at row 1054, and with the verifier off at row 1171's read on `Matrix`. New.
41. `V24PlusPlanes`, a matrix added to every plane. Walk runs it. Compiled, it stops at row 1054, and with the verifier off at row 1171. New.
42. `V25Rows` to 45. `V28Rows3x2`: the four `rows`. Each runs under walk. The checker refuses each: 'Could not check call to function row' (or `row3`), on the unsized result of `array[\RR64\](n, d)`. These are the model's static types (F-58). New.
    - The `b` spellings, sized, write the results element by element, since the checker also refuses `assign` of an array on an `Array`. Compiled, each stops at row 1054. With the verifier off, the rank-2 forms stop at row 1171, and the rank-3 forms stop at row 1170 on `Row3View`'s `map` and `ivmap`. New.
46. `V29Gather`, `gather` with the bound `{ Number, MultiplicativeRing[\T\] }`. Walk runs it. Compiled, it stops at row 1054, on its input, and with the verifier off at row 1171. New.
    - `V29bGatherSized` stops at the same places. New.
47. `V30Onehot`, `onehot`. Walk runs it. Compiled, it stops at row 307. New.
    - `V30bOnehotSized` stops at row 1054, and with the verifier off at row 1171. New.
48. `V31Pick`, `pick`. Walk runs it. Compiled, it stops at row 1054, on its input, and with the verifier off at row 1171. New.
    - `V31bPickSized` stops at the same places. New.
49. `V32Flat`, `flat`, with varargs. Walk runs it. The checker refuses it: 'Array[\RR64,(ZZ32, ZZ32)\] has no getter called sizes'. This is the model's static types (F-58). New.

### The top rungs

50. `W01ParFor`. A parallel `for` that writes an array, then a `seq` read. Walk runs it. Compiled, it runs. New.
51. `W02FileRead`. `FileReadStream`, `readLine` and `close`, then the loader's `readLines` as written. Walk runs it. The checker refuses it at the library's `File` against `FileSupport`, 'the return type of File.FileReadStream->Generator[\Char\] ... should be a subtype of the return type of FileSupport.ReadStream->Generator[\String\]', row 1172. No spelling passes it while the program imports `File`. New.
52. `W03Parse`. The loader's `parseFloat` and `parseRow`, as written. Walk runs it. Compiled, it stops at the run with 'AbstractMethodError: Receiver class RangeInternals$CompactFullParScalarRange does not define ... left()', at `s[j # (n - j)]`, row 1149's kind. New.
    - `W03bParseNoRange` builds the substrings character by character. Compiled, it runs. New.
53. `W04Forward`. One forward step of the model's kernels, lines 52 to 56, at small sizes, written at sized types where the checker needs it. It uses one document of 3 positions, 4 columns, 2 heads of 2, a vocabulary of 5 and an MLP of 8. Walk prints `x1[2,3] = 0.9370378860396469`, `a[1,2,0] = 0.2081695701414838`, `pr[0,1] = 0.1947481131408917` and `loss = 2.0245645145698967`. Compiled, it passes the checker and the code generator, and stops at row 1054 in `Matrix.tabulate` while it makes its first weight. With the verifier off, it stops at row 1171's read on `Matrix`. New.

Sources and commands:

- Every message above is quoted from `ladder.sh`'s output on the full run and on the rerun of rungs 32 and 33 at `f9aca7fa2d`.
- The gated tests and their verdicts: `ProjectFortress/one_library_tests/*.test`, and `explorations/compile-ladder/climb-batch-37b/gate/summary.txt:60`, 'fast-onelibrary/OneLibraryJUTest 68 0 0 0'.
- The earlier probes: `compile-ladder/plan-31/probes/switch-rehearsal.md`, section 4, and `compile-ladder/rung-one-library-run-walls/SKEPTIC.md`, its table of programs. `compile-ladder/plan-34/probes/rehearsal.md` ran `Hello`, `Arr` and `Dot`, which the gated tests now hold. The programs of `plan-35/probes/fixes-35.md` and `plan-36/probes/fixes-36.md` are other defects' tests, not rungs of this ladder.

## 3. The walls, in the order met

Each wall is given with the rung that first meets it, its stage, its row, whether a program can pass it by another spelling, and what of the model stands behind it. Model lines are lines of `explorations/run-c4/src/MicroGptFlat.fss`. A line counts under each wall that one of its operations meets, so a line can count more than once.

1. **`println` of a number, row 1098.** Rung 4, at the run. A program can pass it by juxtaposition, `println "" n`, which runs (rung 5). The model's lines print only by juxtaposition, so no model line stands behind it.
2. **A matrix or rank-3 array fails to load, row 1054's form in the library.** Rung 7, at the class loader. `Array2`'s and `Array3`'s templates hold a dispatch method for `opr[ ]` over one value whose arm for the pair (or triple) loads a second local. So the class of default methods of every instance fails verification as it loads (javap of `Array2⟦⟧$DefaultTraitMethods`, `\=_\{_\}(Any)` @36 to @45). Row 1054 holds the form, and names in the one library only `RangeInternals`' `FullRange2D` and `FullRange3D`. A program can pass it only for its own subscripts, with `get` and `put` (rung 7b). The library's `tabulate`, `t()`, the products, `sizes` and `fill` meet it inside. Behind it: 22 of the 32 operations (`mat`, `diag`, the four transposes, the six views, the batched product, the planes' `+`, the four `rows`, `gather`, `onehot`, `pick` and `flat`) and 19 model lines (24, 40, 48 to 50, 52 to 56 and 58 to 66).
3. **The written subscript and `offset` of a pair are missing on an object below `Matrix`, row 1171, new.** Rung 7 with the verifier off, and rung 34b with it on, at the run. The read of `w[i,j]` calls the subscript at the pair's two elements on the object's class, which has no such method. The write reaches `offset` at the boxed pair, which `__DefaultMatrix` lacks: the rehearsal's W15, behind row 1054 now. A program passes it with `get` and `put`. Behind it stand the same lines as wall 2, and every view of the vocabulary.
4. **A nullary big operator as another call's argument leaves a unit value on the stack, row 1169, new.** Rung 10, at the run. This is the library's `SUM g` and `BIG MAX g` over a generator. A program passes it by the clause form, `SUM[x <- a] x` (rungs 10b and 11b). It is the same against the prelude (`defects/NullaryBigOprArgument.fss`). Behind it: model lines 23 and 47, `∑ e`, `BIG MAX z` and `∑ vm`.
5. **A closure over a zip of lists fails verification, row 1137.** Rung 12, at the class loader. With the verifier off, the rung runs. No model line zips lists.
6. **A `Vector`'s `+` and `-`, row 643.** Rung 14, at the run. No spelling in a program passes it except the program's own loop. Behind it: model lines 27, 72, 73 and 74, and every `+` or `-` of two arrays in `step` behind wall 2.
7. **A size made at run time by `reflect`, row 307.** Rung 18, at the class loader. 'NoClassDefFoundError: n#75$RTTIc' comes from the one library's own `array[\E\](n)`. A program passes it by writing its sizes in its types (rungs 18b to 20b run). That is decision D's direction for the model (P-87). Behind it: `vec`, `zeros`, `keys`, `mat`, `view`, `heads`, `unheads`, `onehot`, `pick`, `gather`, `flat`, the four `rows` and the batched product, 15 operations. Also behind it: model lines 24, 40, 43, 47, 48, 49, 50, 52, 56, 58, 65, 66, 83, 84, 85 and 88, 16 lines.
8. **An array's generic `map` or `ivmap` called through `Array[\E,I\]` has no body on the object, row 1170, new.** Rung 22, at the run. Every one of the seven elementwise operators of the vocabulary dies on it, at rank 1. So does a plain function over `Array[\RR64,ZZ32\]` (`defects/ArrayMapThroughArrayType.fss`). Through a `Vector`-typed receiver, `map` dies at row 1138 instead. A program passes it only with its own loops. Behind it: 7 operations, and the functions that `rows` lifts. Model lines 22, 23, 26, 27, 29, 54, 55, 56, 59, 72, 73 and 74, 12 lines.
9. **The model's own types under the checker, F-58, P-87, no row.** Rungs 29, 40, 42 to 45 and 49, at the checker. These are `ivmap`'s `Array2` returned as a `Matrix`, unsized arrays passed to sized views, `assign` of an array on an `Array`, and `sizes` on an unsized array. Sized spellings pass the checker (the `b` rungs and rung 53) and then meet wall 2. These are F-58's sites in the vocabulary, decision D's matter.
10. **`File` against `FileSupport` under the checker, row 1172, new.** Rung 51, at the checker. `FileSupport.fsi:100` declares `characters(): Generator[\String\]`. No spelling passes it while the program imports `File`. Behind it: the loaders, model lines 43 and 83, and all of `FlatData`.
11. **A string subscripted by a `#` range, row 1149's kind.** Rung 52, at the run. `CompactFullParScalarRange` answers `left()` at `Just` only, as row 1149's `LeftScalarRange` does. A program passes it by building substrings character by character (rung 52b). Behind it: `FlatData`'s `parseFloat` and `parseRow`, through model lines 43 and 83.
12. **Behind wall 2 with the verifier off, two generic `^T` imported from an api, row 537's kind.** Rung 33b. 'Unable to read serialized data for LadderT⚙$postfix ^T...'. This is the model's own pair at `FlatArrays.fsi:31-32`. It was seen only with the verifier off.

The forward step, rung 53, passes the checker and the code generator at sized types and stops at wall 2 while it makes its first weight. With the verifier off, it stops at wall 3.

Sources and commands:

- The new rows: `explorations/fortress-gap-ledger.md`, rows 1169 to 1172, added with `ledger.py add` in this commit.
- Rows 1054, 1149, 307 and 537 have no room for a note: `ledger.py note N TEXT --check` reports their notes or the row full. Section 4 hands their notes over.
- The bytecode of walls 2 and 4: `javap -p -c` of `fortress/FortressLibrary$Array2⟦⟧$DefaultTraitMethods.class` and of the class `FortressLibrary⚙$BIG +⟦⟧✉$\=✚Arrow⟦fortress|FortressLibrary%Generator⟦T⟧,T⟧.class`. Both were taken from `default_repository/caches-one/bytecode_cache/fortress.FortressLibrary.jar` and read with Python's `zipfile`.

## 4. For the ledger

These notes did not fit their rows:

- **Row 1054.** The one library's `Array2` and `Array3` have the form at `opr[ ]`, so every matrix and rank-3 array dies as its template class loads (wall 2).
- **Row 1149.** A `#` range, as `s[j # k]` in `FlatData.fss`, dies alike at `CompactFullParScalarRange`'s `left()` (wall 11).
- **Row 307.** The one library's `array[\E\](n)` (`Library/FortressLibrary.fss:2499`) dies compiled, 'NoClassDefFoundError: n#75$RTTIc' (wall 7).
- **Row 537.** `FlatArrays`' two `^T`, imported from an api, die so with the verifier off (wall 12).

Sources and commands:

- Walls 2, 7, 11 and 12 in section 3, and their rungs in section 2.
