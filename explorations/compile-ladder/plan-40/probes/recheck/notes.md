<!-- The planner's probe of climb batch 40, 2026-12-09 to 10: probe A's walls checked on 5591d372a1 (run 3's landing), the Fable C5 compiled on the one library to its quick check past every wall by program hacks and probe B's library prototype, two new walls met (a while clause that binds crashes the checker; a generic object's own generic functional method dies compiled), and the three programs' checker sites counted by F-58's command. Nothing of it lands; the hacks are c5-program-hacks.patch beside this note. -->

# The planner's probe: the walls of microGPT's three programs on `5591d372a1`

## 1. How it was run

- **Tree.** `/home/user/fortress-probe40`, seeded detached by `explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base39d /home/user/fortress-probe40 - 5591d372a1` ('seeded from /home/user/fortress-base39d (5591d372a1) in 3 s'). The base build's `caches-one` held no jars, so the one library's fourteen were compiled in the probe tree first: `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh onelib ProjectFortress/one_library_tests OneLibraryComponents.test`, 'OK (14 tests)', `EXIT=0`. No Java or Scala was built. Probe B's prototype, `plan-40/probes/loaders/loaders.patch`, was applied to the tree with `git apply` after the R-1172 step below (it applies to `5591d372a1`: `File.fsi`, `FileSupport.fsi` and `.fss` did not change since `690f0eaa69`).
- **C5.** Laid out as `explorations/run-c5/fable/walk.sh` lays it out, in `tmp/c5c/w/src` (C5's `src/`, `lib/`, `check/`, with probe A's `programs/C5Step.fss`), from `main` at `e62bfbded2`. In that folder, with `FORTRESS_LIBRARY=one`: `bin/fortress compile` on `ArrayAlgebra`, `MicroGptData`, `MicroGpt`, `C5Step`; then `bin/fortress link C5Step.fss` and `bin/fortress run C5Step`. Each wall was passed by the smallest program hack, one at a time (`c5-program-hacks.patch`, C5's files against the scratch copy).
- **Walk's reference.** The same driver and C5's quick check, on unhacked C5 files in `tmp/c5walk/w/src`, through `explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39d <tree>/tmp/old-caches C5Step.fss` (and `MicroGptQuick.fss`).
- **The checker's sites.** F-58's command, `explorations/compile-ladder/plan-31/probes/model-closure/run.sh check <out> <dir> <tree>/Library/FortressLibrary.fss <targets>`, counted by `plan-39/probes/static-hyperparameters/sites.py <out>/run.txt`, for C4 (`explorations/run-c4/src`: `FlatArrays`, `FlatData`, `MicroGptFlat`, `MicroGptFlatQuick`), C5 (unhacked: `ArrayAlgebra`, `MicroGptData`, `MicroGpt`, `MicroGptQuick`) and the APL program (`explorations/apl/mg`: `FlatArrays2`, `FlatData2`, `AplMg`, `MicroGptApl`, `MicroGptAplQuick`), on the tree with probe B's prototype.
- **Machine.** 4 CPUs, OpenJDK 25, `FORTRESS_THREADS=1`, load 1.1 to 2.7. No time here is a measurement.

## 2. C5's walls, in the order met

1. **R-448, an overloaded function passed as a value.** `compile ArrayAlgebra.fss`: 'IndexOutOfBoundsException: Index 0 out of bounds for length 0' at `OverloadSet.join(OverloadSet.java:656)` ← `getRange(:788)` ← `getSignature(:688)` ← `CodeGen.resolveMethodAndSignature(CodeGen.java:2306)` ← `forFnRef(:5016)` ← `evalArg`, in `GenericMethodBodyMakerFnDecl.generateGenericMethodBody`. The site is `signum⟦nat r, nat c⟧(a) = each(signum, a)` (`lib/ArrayAlgebra.fss:27`). Hack: a lambda.
2. **R-1172, `File` against `FileSupport`.** `compile MicroGptData.fss`: the row's one error, 'For characters, the return type of FileReadStream->Generator[\Char\] @ .../Library/File.fsi:84:5-90:8 should be a subtype of the return type of FileSupport.ReadStream->Generator[\String\] @ .../Library/FileSupport.fsi:100:5-106:8'. Passed by probe B's prototype (the library), applied as it stands.
3. **New (draft D-1): a `while` clause that binds crashes the checker.** `compile MicroGptData.fss` on the prototype: 'java.util.NoSuchElementException: last of empty list' at `Misc.checkExprMisc(Misc.scala:544)`, the `SDo` case's `fs.last`. Reduced: `WhileBindCompiled.fss` (`while i <- w.indexOf(' ') do ... end`) crashes the same way; walk prints 'k 2 w ef'. `IfBindCompiled.fss` (`if i <- s.indexOf(' ') then ...`) compiles and runs, 'f 2 -1', as walk. Cause, read in the code: the desugaring writes `while __whileCond(e, fn v => b) do end` through `ExprFactory.makeWhile(Span, Expr)` (`nodes_util/ExprFactory.java:1573-1577`), whose body is `makeDo(sp, Collections.<Block>emptyList())`, a `do` of no block, with the team's comment 'Might not work; empty Do may be naughty.'; the checker's `SDo` case folds over `fs.last` (`scala_src/typechecker/impls/Misc.scala:533-546`). Its callers: `PreTypeCheckDesugaringVisitor.forWhile` (`:360`) and `PreDisambiguationDesugaringVisitor` (`:413`). R-463 holds the prelude's refusal of `__whileCond`, not this. F-58's driver reports it as a crash, not an error: '@@TC DECL-CRASH FnDecl .../MicroGptData.fss:20:1-30:4 java.util.NoSuchElementException ... last of empty list'. Hack: the loop rewritten with an `if` that binds.
4. **R-1352, a compiled list comprehension's unwrapping.** `run C5Step`: 'FortressException: class fortress.FortressLibrary$CastError' in `CovariantCollection`'s `upward`, from `CovariantCollection.fss:156`, from `MicroGptData.lines` (`⟨ l | l ← seq(FileReadStream(path).lines()) ⟩`, `MicroGptData.fss:13`), in `Gpt`'s constructor. Hack: the list built by `addRight` in a sequential loop (R-1173's growth is fixed: `ListGrow.fss` runs, below).
5. **New (draft D-2): a generic object's own generic functional method dies compiled.** `run C5Step`, after the loader (which printed 'loader: params 4192 sum 4.289341802239118 abs 269.73691981194645', walk's line): 'NoSuchMethodError: ArrayAlgebra$Blocks⟦4,16,16⟧ ArrayAlgebra⟦$juxtaposition⟦16⟧⟧$…Arrow⟦Tuple⟦ArrayAlgebra%Blocks⟦p,r,c⟧,ArrayAlgebra%Blocks⟦p,c,e⟧⟧,ArrayAlgebra%Blocks⟦p,r,e⟧⟧.the_function(ArrayAlgebra$Blocks⟦4,16,4⟧, ArrayAlgebra$Blocks⟦4,4,16⟧)', at `Blocks⟦nat p, nat r, nat c⟧`'s `opr juxtaposition⟦nat e⟧(self, b: Blocks⟦p,c,e⟧)` (`lib/ArrayAlgebra.fss:62`): the closure's class is named with the object's `p`, `r`, `c` unfilled and only `e` filled. Reduced: `GenObjGenOpr.fss` dies alike, 'NoSuchMethodError: ... GenObjGenOpr⟦$juxtaposition⟦4⟧⟧$…Bx⟦p,r⟧…'; `GenObjGenFn.fss`, the same method named `glue`, dies 'NoSuchFieldError: Class GenObjGenFn⟦$glue⟦4⟧⟧$…Bx⟦p,r⟧… does not have member field …Bx⟦2,3⟧…'; walk prints 'v 3' for both. R-564 holds a trait's generic functional method inherited by an object, with R-564's 'NoSuchFieldError'; R-594 and R-565 are its siblings. Hack: the product as a top-level operator.
6. **R-1279, a tuple named `ConcreteTuple` from its run-time type.** `run C5Step`, at the step's last line, `flat⟦s⟧(…)` over its varargs of matrices: 'ClassCastException: class …SimpleMappedIndexed⟦FZZ32,Array⟦FRR64,Tuple⟦FZZ32,FZZ32⟧⟧,FZZ32⟧ cannot be cast to class …MappedGenerator⟦FZZ32,Array⟦FRR64,ConcreteTuple…'. Reduced: `VarargsMatrices.fss` (`|ms|` of two matrices) dies 'PrimImmutableArray⟦Array⟦FRR64,Tuple⟦FZZ32,FZZ32⟧⟧,2⟧ cannot be cast to class …ReadableArray1⟦Array⟦FRR64,ConcreteTuple⟦FZZ32,FZZ32⟧⟧,0,2⟧'; `MatrixSeq.fss` (`seq(m)` of a matrix) dies '…SimpleMappedIndexed⟦Tuple⟦FZZ32,FZZ32⟧,FRR64,Tuple⟦FZZ32,FZZ32⟧⟧ cannot be cast to class …MappedGenerator⟦ConcreteTuple⟦FZZ32,FZZ32⟧,FRR64⟧'; walk prints 'n 2' and 's 9.0'. Hack: `flat` with nine matrix parameters, reading each by index loops.
7. **R-1300, behind R-1279 at `seq(m)`.** Not met here, since the hack of wall 6 reads by index loops. Probe A met it on `690f0eaa69` with R-1279 hacked in the tree: 'IllegalMonitorStateException' in `RangeInternals$CompactFullRange2D$RTTIc.lazyInit` at `seq(m)` of a matrix (`rehearsal/REPORT.md`, wall 8); its own `XXX` test, `compiler_tests/XXXTupleStaticArgDispatchCompiled.test`, is gated and expected to fail at `5591d372a1`.

Past wall 6, `C5Step` runs to its end, exit 0:

    loader: params 4192 sum 4.289341802239118 abs 269.73691981194645
    step 1 loss 3.365966947584851
    step 1 gradient sum -1.0199786713230348 abs 44.60259310986733 g[0] 0.0 g[4191] -0.002523065400316255
    Adam: theta sum 4.069264256348958 abs 270.53974334346765 m abs 6.6903889664801 v abs 0.04251130769099712
    step 2 loss 3.4242727838717717
    step 2 gradient sum -0.948002813184059 abs 41.39736306599763

Walk on the base's code, unhacked, prints the same six lines. C5's quick check, `check/MicroGptQuick.fss`, linked and run the same way, prints 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' with 'total 3 s', and walk's run prints the same lines but the times ('total 16 s'): `diff` of the two, with the `(N ms)` and `total` lines cut, prints nothing. The loader's sum differs from probe A's `4.289341802239116` because C5's loader changed since (its native `float`, `08dc7fcc78` and before), not between the paths.

## 3. Probe A's walls that no longer stand

- **R-1173 through `List`:** `ListGrow.fss` (probe A's) compiled and run prints '|xs| = 40 xs[39] = 39', as walk. Fixed by run 2's rung S.
- **R-1278's cast at a trait's static parameters (R-1364):** `SeqStrings.fss` (`seq` over a varargs of strings) prints 'names abc' compiled, as walk. Fixed by run 2's rung S.
- **D2 (R-1363), `v[:] := w`:** `WholeAssign.fss` prints 'v[0] 2.0' compiled, as walk. Fixed by run 2's rung S.
- **D1, a generic method redeclared under another name for its size:** not met. C5's `Select.mul⟦nat s⟧` and `Diag.mul⟦nat c⟧` still redeclare `Matrix`'s `mul[\nat s2\]` (`lib/ArrayAlgebra.fss:38`, `:44`), and the step's products `tok wte`, `pos wpe`, `diag(vm/nv) (p - tgt)` ran to walk's values. No row is owed.

## 4. The checker's sites (F-58's command)

| program | unit | sites | of which |
|---|---|---|---|
| C4 | `FlatArrays` | 31 | 23 the index bound (P-156), at `:25`-`:32`; `Diag`'s body `:42`; `plane` `:131`; `row` `:145`, `:151`; `row3` `:157`, `:163`; `gather`'s bound `:169` ('Matrix[\T,r,c\] The static argument T does not satisfy the corresponding bound MultiplicativeRing[\T\]'); `sizes` on an unsized array `:184` |
| C4 | `FlatData` | 2 | `parseRow` at an unsized array, `:63`, `:97` (R-1172's site gone with the prototype) |
| C4 | `MicroGptFlat` | 8 | `DOT` at unsized arrays `:22`, `:26`, `:29`; `view` `:40`; `gather` `:52` twice; a scalar beside an unsized array `:72` twice |
| C4 | `MicroGptFlatQuick` | 0 | |
| C5 | all four | 0 | and one crash, draft D-1, in `MicroGptData`'s `load` |
| APL | `FlatArrays2` | 41 | the index bound and `MultiplicativeRing`'s bound at generic declarations; `map` and `ivmap` bodies refused under those bounds; `Diag`'s body `:50`; `sizes` on unsized arrays `:84`, `:96`, `:107`, `:139`, `:174`, `:186`; `row` `:159`, `:167`; a product of unsized matrices `:117` |
| APL | `FlatData2` | 2 | `parseRow` at an unsized array, `:66`, `:100` |
| APL | `AplMg` | 4 | `MultiplicativeRing`'s bound `:12`; the index bound, three |
| APL | `AplMgSyntax.fsi` | 2 | the grammar's `outerLt` at unsized arrays, and a function expression whose parameter types it cannot determine, both at `:1` of the expansion |
| APL | `MicroGptApl` | 3 | `DOT` at unsized arrays `:41`, `:45`, `:48` |
| APL | `MicroGptAplQuick` | 0 | |

C4's total, 41, is F-58's 42 less R-1172's site in `FlatData`. Each count is a floor, as F-58 says: the checker reports nothing in a function after its first refused call. The APL program's grammar api no longer crashes the checker (F-58: it did on `832f7d0d91`).

## 5. For the record

- **Defects.** Drafts D-1 and D-2 (section 2), filed nowhere; their rows are in `plan-40/rows-to-file.md`. Notes for R-448 (met on `5591d372a1` in C5's `ArrayAlgebra`), R-1279 (`VarargsMatrices.fss`, `MatrixSeq.fss`), R-1352 (met by C5's `lines`) and R-564 (D-2's sibling), also there.
- **Decisions.** (1) Probe B's prototype applied whole for R-1172, its causes being known, in place of a program hack around `File`. (2) Program hacks only, no Java edit: so R-1300, behind R-1279, is not re-met. (3) D1 dropped: it does not reproduce on C5 as it stands.
- **Questions for the curator.** None of the probe's own.
