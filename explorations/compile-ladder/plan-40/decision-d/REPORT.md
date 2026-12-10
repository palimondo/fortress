<!-- Decision D's diff, 2026-12-10: C4 (the flat microGPT), its vocabulary FlatArrays and its loader FlatData rewritten onto the library's sized Vector, Matrix and Array3 types in the direction of C5, with every size a static parameter of one generic object Gpt; the walk check, the compiled checker's sites, the compiled run, the vocabulary's operations sorted by P-27, the APL program's part, and the text sizes. Nothing in explorations/run-c4/src is changed: the model lines go to the curator as these diffs first (P-87). -->

# Decision D's diff: C4 on the library's sized arrays

## In short

- **The form.** The five sizes are the `nat` static parameters of `object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]()`, written once, in `run(): () = Gpt[\16, 16, 4, 4, 27\]().train[\1\]()`. The corpus, the mask, the step and the training loop are its members; Adam stays a top-level pure function, generic in the parameter count. Every binding takes its type from its call; the forward and backward lines are C4's, but for three widths written as witnesses and the size of the flat gradient.
- **Walk.** The quick check gives C4's values: 7 of 7, the same differences as C4's own run beside it. The five training steps give C4's five losses, digit for digit.
- **Compiled checker against the one library** (F-58's command): C4 has 2 sites and 3 declarations stopped at a refused `+` or `-` (R-1346); the sized form has **0 sites and 0 stopped**. Planted errors in `rmsn_b`, `step`, `train` and `adam` are each reported, a shape mismatch in `step` among them.
- **Compiled run** (`FORTRESS_LIBRARY=one`, `fortress link`, `fortress run`): the program links; the quick check passes the loader and the corpus checks and stops in the step's first batched product, `FlatArrays.fss:123`, at R-1300 (shown as R-1426's `IllegalMonitorStateException`): a whole-range assignment `m[:] := e` to a matrix. With that one vocabulary line written as `assign`, not part of the diff, the compiled quick check passes **7 of 7** and the compiled training gives C4's five losses.
- **Text** (code, comments and blank lines removed): the model 4,368 to 4,122 characters (whole file 5,632 to 5,601); the probe's sized form was 5,416 and 5,951 (whole 7,355 and 7,962). The vocabulary 12,012 + 4,060 to 8,602 + 2,680. All seven files 27,626 to 22,751.
- **The APL program** cannot follow without a change outside its vocabulary and its own lines: its L14 binds nine views of five shapes from one function, `vw¨⍳9`, and its L28 writes `flat` with no static argument; and behind R-1428 the checker reads none of its step and Adam whatever their sizes. The change is described and estimated in its section; no diff is written.

## 1. Where and how

- Tree: worktree `/home/user/fortress-decision-d`, branch `decision-d-2026-12-10`, seeded from climb batch 40's run 1 base build `/home/user/fortress-base40b` at `eaf3b4ebc5`; no build ran. Machine: 4 CPUs, Intel Xeon @ 2.30 GHz, OpenJDK 25, `FORTRESS_THREADS=1`. No timing is reported.
- This folder: the seven rewritten files (`FlatArrays.fsi`, `FlatArrays.fss`, `FlatData.fsi`, `FlatData.fss`, `MicroGptFlat.fsi`, `MicroGptFlat.fss`, `MicroGptFlatQuick.fss`), each with its diff against `eaf3b4ebc5` (`<file>.diff`, written by `git diff eaf3b4ebc5 -- explorations/run-c4/src/<file>` with the file in place, then restored); `run.sh`, which lays the seven files out as `run-c4/src` is and runs every check below; `probes/`, two small programs for the defects of section 9.
- `run.sh <tree> [walk] [check] [compiled]` was run once from this folder at the end and gave every result below again.
- The full check, `MicroGptFlatCheck.fss`, is not adapted: its `checkFd` takes batches of two sizes, so it becomes a generic top-level function, and its `p0.copy()` is an `Array1`, no `Vector` (R-54's kind), so its perturbed weights become `1.0 p0`. Not done, not run.

## 2. The model lines, with each change's reason

The whole diff is `MicroGptFlat.fss.diff`; it moves the step under the object, so most of its lines differ only by indent. Below, the same diff with whitespace ignored (`git diff --no-index -w`), then the reasons by number.

```diff
-   The model only: hyperparameters, the layout table, the four vector
+   The model only: hyperparameters, the layout's names, the four vector
 import FlatData.{...}
+import NatReflect.{...}                                                                    (1)
 import System.{...}
-(nEmbd, blockSize, nHead, headDim, vocabSize, bosId) = (16, 16, 4, 4, 27, 26)
+(* the sizes nEmbd, blockSize, nHead, headDim and vocabSize are Gpt's static parameters, written once in run *)
+bosId = 26                                                                                 (2)
-rmsn(x: Array[\RR64,ZZ32\]): Array[\RR64,ZZ32\] = x / SQRT (epsilon + (x DOT x) / |x|)
-sm(z: Array[\RR64,ZZ32\]): Array[\RR64,ZZ32\] = do e = exp(z - (BIG MAX z)); e / (∑ e) end
-mask: Array[\RR64,(ZZ32,ZZ32)\] = mat(blockSize, blockSize, fn (i: ZZ32, j: ZZ32): RR64 => if j > i then -(10.0^10) else 0.0 end)
-rmsn_b(dy: Array[\RR64,ZZ32\], x: Array[\RR64,ZZ32\]): Array[\RR64,ZZ32\] = do
+rmsn[\nat s\](x: Vector[\RR64,s\]) = x / SQRT (epsilon + (x DOT x) / |x|)                 (3)
+sm[\nat s\](z: Vector[\RR64,s\]) = do e = exp(z - (BIG MAX z)); e / (∑ e) end
+rmsn_b[\nat s\](dy: Vector[\RR64,s\], x: Vector[\RR64,s\]) = do
-sm_b(p: Array[\RR64,ZZ32\], dy: Array[\RR64,ZZ32\]): Array[\RR64,ZZ32\] = p × (dy - (p DOT dy))
+sm_b[\nat s\](p: Vector[\RR64,s\], dy: Vector[\RR64,s\]) = p × (dy - (p DOT dy))
-matShape(i: ZZ32): (ZZ32, ZZ32) =
-    if (i = 0) OR (i = 2) then (vocabSize, nEmbd) elif i = 7 then (4 nEmbd, nEmbd) elif i = 8 then (nEmbd, 4 nEmbd) else (nEmbd, nEmbd) end
-matCount(i: ZZ32): ZZ32 = do (r, c) = matShape(i); r c end
-matOffset(i: ZZ32): ZZ32 = ∑[j <- 0#i] matCount(j)
-nParams(): ZZ32 = matOffset(9)
-view(p: Array[\RR64,ZZ32\], i: ZZ32): Array[\RR64,(ZZ32,ZZ32)\] = do (r, c) = matShape(i); view(p, matOffset(i), r, c) end   (4)
+object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]()           (2)
-corpus: Corpus = loadCorpus(corpusPath, blockSize, bosId)
+    corpus = loadCorpus[\blockSize\](corpusPath, bosId)                                    (5)
+    mask = tabulatedMatrix[\RR64,blockSize,blockSize\](fn (i: ZZ32, j: ZZ32): RR64 => if j > i then -(10.0^10) else 0.0 end)   (6)
-step(p: Array[\RR64,ZZ32\], b: Array[\ZZ32,ZZ32\]): (RR64, Array[\RR64,ZZ32\]) = do
+    step[\nat nb, nat np\](p: Vector[\RR64,np\], b: Vector[\ZZ32,nb\]) = do                (7)
         ids = corpus.tokens(b, 0); tg = corpus.tokens(b, 1); vm = corpus.valid(b); nv = ∑ vm; pos = corpus.positions(b)
-    (wte, wpe, lm, wq, wk, wv, wo, f1, f2) = (view(p, 0), view(p, 1), view(p, 2), view(p, 3), view(p, 4), view(p, 5), view(p, 6), view(p, 7), view(p, 8))
-    h(m: Array[\RR64,(ZZ32,ZZ32)\]): Array[\RR64,(ZZ32,ZZ32,ZZ32)\] = heads(m, blockSize, nHead, headDim)
-    u(t: Array[\RR64,(ZZ32,ZZ32,ZZ32)\]): Array[\RR64,(ZZ32,ZZ32)\] = unheads(t, nHead)
+        wte = view[\vocabSize,nEmbd\](p); wpe = wte.next[\blockSize,nEmbd\](); lm = wpe.next[\vocabSize,nEmbd\]()      (4)
+        wq = lm.next[\nEmbd,nEmbd\](); wk = wq.next[\nEmbd,nEmbd\](); wv = wk.next[\nEmbd,nEmbd\](); wo = wv.next[\nEmbd,nEmbd\]()
+        f1 = wo.next[\4 nEmbd,nEmbd\](); f2 = f1.next[\nEmbd,4 nEmbd\]()
+        h = heads[\nb nHead,blockSize,headDim\]; u = unheads[\nb blockSize,nEmbd\]          (8)
         ... the eight forward lines and the first backward line: unchanged but for (9)
-    dL = diag(vm / nv) (pr - onehot(tg, vocabSize)); gLM = dL^T x4; dX4 = dL lm
+        dL = diag(vm / nv) (pr - onehot(tg, N[\vocabSize\])); gLM = dL^T x4; dX4 = dL lm   (9)
         ... six backward lines unchanged
-    gWTE = (onehot(ids, vocabSize))^T dX; gWPE = (onehot(pos, blockSize))^T dX
-    (loss, flat(gWTE, gWPE, gLM, gWQ, gWK, gWV, gWO, gF1, gF2))
+        gWTE = (onehot(ids, N[\vocabSize\]))^T dX; gWPE = (onehot(pos, N[\blockSize\]))^T dX   (9)
+        (loss, flat[\np\](gWTE, gWPE, gLM, gWQ, gWK, gWV, gWO, gF1, gF2))                  (10)
+    train[\nat bsz\]() = do                                                                (11)
+        p0 = loadParams[\2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd\](weightsDir, matName, 9)
+        println "microgpt flat | params " |p0| " | corpus " corpus.size() " x " (blockSize + 1) " | batch 1, 5 steps"
+        (p, m, v): Vector[\RR64,2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd\]... := (p0, 0 p0, 0 p0)   (12)
+        for s <- seq(0#5) do
+            t0 = nanoTime()
+            (l, g) = step(p, tabulatedVector[\ZZ32,bsz\](fn (i: ZZ32): ZZ32 => (s bsz + i) MOD corpus.size()))   (13)
+            (p, m, v) := adam(p, m, v, g, s + 1, learningRate(s))
+            println "step " (s + 1) " loss " l "  (" ((nanoTime() - t0) DIV 1000000) " ms)"
+        end
+      end
+end
-adam(p: Array[\RR64,ZZ32\], m: Array[\RR64,ZZ32\], v: Array[\RR64,ZZ32\], g: Array[\RR64,ZZ32\], t: ZZ32, lr: RR64):
-    (Array[\RR64,ZZ32\], Array[\RR64,ZZ32\], Array[\RR64,ZZ32\]) = do
+adam[\nat np\](p: Vector[\RR64,np\], m: Vector[\RR64,np\], v: Vector[\RR64,np\], g: Vector[\RR64,np\], t: ZZ32, lr: RR64) = do   (3)
         ... Adam's four lines unchanged
-run(): () = do
-    println "microgpt flat | params " nParams() ...
-    bsz = 1
-    p: Array[\RR64,ZZ32\] := loadParams(weightsDir, matName, 9, nParams())
-    m: Array[\RR64,ZZ32\] := zeros(nParams())
-    v: Array[\RR64,ZZ32\] := zeros(nParams())
-    ... the loop, now in train (11)
+run(): () = Gpt[\16, 16, 4, 4, 27\]().train[\1\]()                                         (2)
```

1. `N[\n\]`, the library's witness of a size (`ProjectFortress/LibraryBuiltin/NatReflect.fsi`), for the three `onehot` widths (9).
2. **The sizes become static parameters.** A size in a type is a static expression, and a variable bound to a numeral is not one (`explorations/coordinator/array-discussion-2026-12-08.md`, item 1), so the tuple's five sizes become `Gpt`'s `nat` parameters, written once at the call in `run`, as the static-hyperparameters probe chose (F-450) and C5 writes (`explorations/run-c5/fable/src/MicroGpt.fss:24`, `:75`). `bosId` is no size and stays a value. Everything that reads a size moves into `Gpt`: the corpus, the mask, the step and the training loop.
3. **The vector functions and Adam become generic in their length**, at `Vector[\RR64,s\]`, so that the library's sized `DOT`, `+`, `-` and number products apply; their bodies are unchanged. The return types are left out: each is its body's type, and `adam`'s and `step`'s are the api's (`MicroGptFlat.fsi`). Leaving them out also keeps clear of R-1337 under walk (no declared type with size arithmetic in a generic object's method).
4. **The views are a chain**, C5's device (`explorations/run-c5/fable/lib/ArrayAlgebra.fss:122-126`): `view[\r,c\](p)` is the r by c matrix at the start of `p`, and `w.next[\r',c'\]()` the matrix that starts where `w` stops. Each shape is written once, at its binding, and the binding takes the view's type from the call. The layout table `matShape`, `matCount`, `matOffset`, `nParams` and the indexed `view(p, i)` go: a static type cannot depend on `matShape(i)`'s run-time index, so with the table each shape would be written twice, as the probe found (its section 6). The order of the nine matrices in the flat vector, C4's layout, is the order of the chain. `matName` stays, for the loader's file names.
5. The corpus is `Corpus[\blk\]`, its block width a static parameter, so that its keys have the static size `nb blk` and C4's line `ids = corpus.tokens(b, 0); ...` stands unchanged (section 4, FlatData).
6. The mask is the library's form for the matrix of a function, `tabulatedMatrix` (a vocabulary declaration until the library has it, section 6), at its size.
7. `step` is generic in the batch `nb` and the parameter count `np`, both fixed by its arguments' types.
8. **`h` and `u` are bindings of the vocabulary's `heads` and `unheads` at the sizes of their results**, `nb nHead` planes of `blockSize` by `headDim` and back. No argument carries those sizes (and `nb nHead` cannot be inferred from `nb blockSize`, R-767), so the call writes them. As bindings they need no parameter type, which a local function would (R-405); `heads` and `unheads` take any array of their rank and check the element count at run time, as C5's `blocks` does.
9. **A witness for each `onehot` width.** No argument of `onehot(tg, vocabSize)` fixes the static width of its result; walk takes no static argument from an expected type (R-705), and `pr - onehot(...)` gives none, so the width comes as `N[\vocabSize\]`, the library's device, four characters more than the value.
10. `flat` makes a vector of the size of `p`, which nothing in the call fixes (the sum of the nine shapes is not inferred, R-767), so the call writes `np`, `step`'s own parameter.
11. The training loop is `Gpt`'s method `train`, generic in the batch size, which `tabulatedVector[\ZZ32,bsz\]` needs as a static argument (the probe's decision, its section 9). The size of `p` is written once at the loader's call.
12. **The mutable state written with its sized type**, as R-177 asks: `var (p, m, v) = (p0, 0 p0, 0 p0)` is the short form, refused on both paths, 'The type of p is required.' (`probes/VarUntyped.fss`, section 9). The zero vectors are `0 p0`, the library's number times a vector, as C5's `(0 θ, 0 θ)`.
13. The batch is the library's `tabulatedVector`, for the vocabulary's `keys` (section 6).

The other lines of the step, the eight forward and seven backward ones, and Adam's four, are C4's text: every `+`, `-` and product in them is now the library's sized one or a sized vocabulary operator, which rung M's finding said only sized types allow (`explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The finding that shapes step 4").

## 3. The vocabulary and the loader

- `FlatArrays.fsi`, `.fss` (`.diff` beside): every declaration at sized types, one per rank that the model uses; the constructors `vec`, `zeros`, `keys` gone (the library has them, section 6), `mat` renamed `tabulatedMatrix` at the library's header; the transposes as `^T` only; `view(p, off, nr, nc)` and `viewN` replaced by `PView[\r,c\]` with `next` and `view[\r,c\](p)`; `heads[\a,b,c\](m)` and `unheads[\r,c\](t)` take their result's sizes from the call, their argument unsized, with a run-time check of the element count; `row`, `row3`, `plane` no longer exported. **Rung M's 14 declarations at unsized types are removed**: `DOT`, the six number-by-array juxtapositions, `view` at an unsized vector and `gather` at unsized arrays, with `VectorView`, `MatrixView`, `dotN`, `viewU` and `gatherN`; the library's sized `DOT` and number products serve the sized model. `NatReflect`'s `reflect` is no longer used.
- `FlatData.fsi`, `.fss`: `loadParams[\nat s\](dir, name, count): Vector[\RR64,s\]` reads its size from its call and checks the count; `Corpus[\nat blk\]` with `tokens`, `positions` and `valid` generic in the batch `nb`, answering `Vector[\ZZ32,nb blk\]` and `Vector[\RR64,nb blk\]` (the component writes no return type, the api's applies; written in the component, by R-1337's report it would stop walk where the corpus is made, not run here); `loadCorpus[\nat blk\]`. Arrays whose size is read at run time stay the library's unsized `Array[\E,ZZ32\]`: the corpus matrix and its lengths (the document count), a file's lines, a line's numbers, `readVector`'s `n` numbers. Two loader lines changed without a size, which P-87 lets a worker make and report: `parseRow` takes an unsized `Array[\RR64,ZZ32\]` (C4's 2 sites; `plan-40/model-diff.md`, section 1, gives the same line), and `numbersOf` discards `parseRow`'s count with `ignore(...)`, since the checker, once past the first, reports 'Non-last expression in a block has type ZZ32, but it must have () type.' (`FlatData.fss:64:5`, the first draft's run, section 4). FlatData no longer imports FlatArrays.
- `MicroGptFlat.fsi`: `matName`; `object Gpt[\...\]()` with `corpus: Corpus[\blockSize\]`, `step[\nat nb, nat np\]` and `train[\nat bsz\]`; `adam[\nat np\]` at `Vector[\RR64,np\]`; `learningRate`. The layout table and `nParams` go.
- `MicroGptFlatQuick.fss` (a check, no model line): makes `gpt = Gpt[\16, 16, 4, 4, 27\]()`, loads `loadParams[\4192\]`, calls `gpt.step` with `tabulatedVector[\ZZ32,1\]`, `adam` with `0 p0`, and reads `gpt.corpus`. Six lines.

## 4. The checks

**Walk** (`run.sh <tree> walk`: each program from an empty private cache, from a folder laid out as `run-c4/src`). The sized quick check, and C4's own beside it on the same tree:

    sized:  batch 1 step 1 loss 3.365966947584851 vs 3.365966947584851 (...): diff 0.0 PASS
            step 0 batch 1: max |gradient - golden| over 4192: diff 1.1102230246251565E-16 PASS
            step 0 batch 1: max |P after Adam - golden| over 4192: diff 2.7755575615628914E-16 PASS
            batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (...): diff 4.440892098500626E-16 PASS
            VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS
    C4:     the same seven lines, the same differences (1.11e-16, 2.78e-16, 4.44e-16), VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS

The five training steps, `MicroGptFlat.fss` itself (`train`), sized and C4 (`explorations/run-c4/src`), each under walk: both print 3.365966947584851, 3.4242727838717717, 3.177802125458052, 3.0663556842241975, 3.2208830897506235.

**The compiled checker against the one library** (F-58's command, `explorations/compile-ladder/plan-31/probes/model-closure/run.sh check <out> <src> <tree>/Library/FortressLibrary.fss FlatArrays.fss FlatData.fss MicroGptFlat.fss MicroGptFlatQuick.fss`, counted by `explorations/compile-ladder/plan-39/probes/static-hyperparameters/sites.py`, `DECL-CRASH` lines counted by grep; `run.sh <tree> check`):

| | FlatArrays | FlatData | MicroGptFlat | MicroGptFlatQuick | stopped (R-1346) |
|---|---|---|---|---|---|
| C4 at `eaf3b4ebc5` | 0 | 2 | 0 | 0 | 3: `rmsn_b`, `step`, `adam` |
| sized, first draft | 0 | 1 | 0 | 0 | 0 |
| sized, this folder | **0** | **0** | **0** | **0** | **0** |

C4's two sites: `FlatData.fss:63:11` and `:97:70`, 'Could not check call to function parseRow ... is not applicable to an argument of type (String, Array[\RR64,ZZ32\], ZZ32).'; its three stopped declarations are rung M's refused `+` and `-` between unsized arrays (F-58). The first draft's site: `FlatData.fss:64:5`, 'Non-last expression in a block has type ZZ32, but it must have () type.', behind C4's first site.

Planted errors, each copy checked by the same command or by `FORTRESS_LIBRARY=one bin/fortress typecheck MicroGptFlat.fss` from a fresh copy of `caches-one`:
- `bad = x1 f1` at the end of `step`, alone: 'Could not check call to operator juxtaposition ... (Matrix[\RR64,nb blockSize,nEmbd\], FlatArrays.PView[\4 nEmbd,nEmbd\])' (`MicroGptFlat.fss:64:15`): the checker reads the step to its end and compares the inner sizes.
- `bad: ZZ32 = l` in `train`: reported (`:76:25`). `bad: ZZ32 = r` in `rmsn_b` and `bad: ZZ32 = t / 2` in `adam`: both reported (`:28:17`, `:88:17`).
- `bad: ZZ32 = (x, xp, x1, q, qh, a, hc, x2, pr)` before the step's last line prints the locals' types: `Matrix[\RR64,nb blockSize,nEmbd\]` for `x`, `xp`, `x1`, `q`, `hc`, `x2`; `Array3[\RR64,0,nb nHead,0,blockSize,0,headDim\]` for `qh`; `Array3[\RR64,0,nb nHead,0,blockSize,0,blockSize\]` for `a`; `Matrix[\RR64,nb blockSize,vocabSize\]` for `pr`.
- One interaction: planted together, the error in `rmsn_b` is reported and the one in `step` is not; alone, the one in `step` is. `rmsn_b` writes no return type, and the checker reports nothing more in a caller of a function whose body it refused. So a planted error is a test of one declaration only when it is planted alone or in a declaration that calls no refused one (section 11).

**The compiled run** (`FORTRESS_LIBRARY=one`, a private copy of `default_repository/caches-one`, then `fortress link MicroGptFlatQuick.fss` and `fortress run MicroGptFlatQuick` from the laid-out folder; `run.sh <tree> compiled`). `fortress compile` alone compiles the named component only, and the run then dies, 'NoClassDefFoundError: System'; `link` compiles the program's components and the library's `System`, `File` and `FileSupport`. The link exits 0. The run:

    MicroGptFlat quick checks (Run C4, two steps) | threads 1 | tolerances: loss 1.0E-12 grad 1.0E-12
    loader: max |P - P0| over 4192: diff 0.0 PASS
    corpus: max |row - golden| over documents 0..15: diff 0.0 PASS
    java.lang.IllegalMonitorStateException
      at RangeInternals$CompactFullRange2D$RTTIc.lazyInit(...)
      at FlatArrays$\=fn@123\!9-18?4,16,4,16?.apply(.../FlatArrays.fss:123)

So the loaders, the corpus, the keys, the views, `gather`, the row lift over `rmsn`, the library's matrix products and `heads` run compiled; the run stops in the batched product `qh kh^T`, at `for p <- 0#a do (plane(out, p))[:] := (plane(x, p)) (plane(y, p)) end`. With `-Xlog:exceptions=info` the first exception is R-1300's, 'StringIndexOutOfBoundsException: Range [0, -1) out of bounds for length 7' in `InstantiatingClassloader.instantiateTupleRTTI`, which R-1426 turns into `IllegalMonitorStateException`. The cause is the whole-range assignment to a matrix: `probes/WholeAssign2D.fss`, `m[:] := n` for two library matrices, dies the same way compiled and prints PASS under walk. `MicroGptFlat` (training) stops at the same line.

Beyond the stop, measured and not part of the diff: with that one line written `ignore((plane(out, p)).assign((plane(x, p)) (plane(y, p))))`, the compiled quick check prints `VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS`, with walk's differences (1.11e-16, 2.78e-16, 4.44e-16), and the compiled `MicroGptFlat` prints C4's five losses, 3.365966947584851 to 3.2208830897506235. So R-1300 at a matrix's `[:] :=` is the only wall between the sized C4 and a compiled run of its quick check and its training. The line is left as C4 writes it: the defect is the compiled path's, and P-180 and the skill's rule put its repair there, not in the program.

## 5. Runs behind the numbers

The runs above were made in scratch folders that are not committed. `run.sh` from this folder, run once at the end, gave the same: walk 7 of 7 and C4's five losses; F-58's command `total 0`, `crashes 0`; the compiled stop at `FlatArrays.fss:123`. The planted copies and the `assign` variant are one-line edits of this folder's files, each named with its result in section 4.

## 6. The vocabulary's operations (P-27)

Each operation of the sized vocabulary, and each that it dropped: stays (the program's own domain or C4's layout), goes (the library has it), or belongs in the library, with the library's pattern.

| operation | verdict | why, and the library's pattern |
|---|---|---|
| `vec`, `zeros`, `keys` | goes | the library's `tabulatedVector[\T,s0\](f)` and `vector[\T,s0\]()` (`Library/FortressLibrary.fsi:1819-1821`) at a static size, `array[\E\](n)` with `fill` or `tabulate` (`:1645`) at a run-time one |
| `mat`, now `tabulatedMatrix` | belongs in the library | the library has `tabulatedVector` (`:1821`) and `tabulatedArray2` (`:1926`), no `tabulatedMatrix`; its header beside `matrix` (`:1931`): `tabulatedMatrix[\T extends { Number, MultiplicativeRing[\T\] }, nat s0, nat s1\](f:(ZZ32,ZZ32)->T):Matrix[\T,s0,s1\]`; declared here at that header so that the move changes no model line |
| `×` at `Vector` and `Matrix` | belongs in the library | the library has the elementwise product as `pmul` on `Vector` (`:1793`), on `Matrix` (`:1912`) and at the top level (`:1824`), and no operator; the pattern is a top-level generic operator over the sized types that calls the method, as the matrix product calls `me.mul` (`Library/FortressLibrary.fss:3282`); the specification gives `×` between vectors to the cross product (C5's report, principle 3), so the library's sign would differ and the vocabulary keeps C4's `×` |
| `/` of two vectors | belongs in the library | the elementwise quotient beside `pmul`, per rank as `pmul` is |
| `/` of a vector, of an `Array3`, by a number | belongs in the library | the specification names a vector or a matrix divided by a scalar; the pattern is the scalar-extension block (`Library/FortressLibrary.fsi:2869-2893`), whose `Matrix` forms answer the sized type |
| `>` of a matrix and a number, as 0 and 1 | stays | APL's comparison; Fortress's `>` answers a `Boolean` |
| `SQRT`, `exp`, `log` of a `Vector` | belongs in the library | one name at every type (the library's are of a number); a sized result built as `tabulatedVector`, since `map` answers an `Array1`, no `Vector` (`:1778`) |
| `Diag`, `diag` | belongs in the library | a matrix below `Matrix` with its own `mul`, as P-88 keeps it; the pattern is `TransposedMatrix` (`Library/FortressLibrary.fss:3223`), and R-798's read-only trait |
| `^T` of a `Matrix` | belongs in the library | the specification's transpose; the library has `t()` (`Library/FortressLibrary.fsi:1916`) and no operator; generic in the element type |
| `^T` of an `Array3` (`Transposed3`), the batched product, a matrix plus an `Array3`, `rows` over an `Array3` | stay | rank 3 as a stack of planes is C4's layout of the heads (`Array3` excludes `AnyAdditiveGroup` for this use, `:1973-1980`) |
| `PView`, `view`, `next` | stay | C4's layout: one flat vector, nine views (Hsu's tactic) |
| `heads`, `unheads` (`HeadsView`, `UnheadsView`) | stay | C4's split of an activation into heads |
| `rows` over a `Matrix`, monadic and dyadic; `RowView` | belong in the library | the row lift is general (C5's candidate holds it); a library row `m[i,:]` is no `Vector` (R-54), so `RowView` with it |
| `gather` | belongs in the library | rows of a matrix at a key vector: the subscripting family of `Array2`, whose `opr[r:Range[\(ZZ32,ZZ32)\]]` (`:1875`) takes a set of indices |
| `onehot`, `pick` | stay | the loss and its gradient |
| `flat` | stays | the gradient laid out as C4's flat vector |
| rung M's 14 declarations at unsized types | go | the library's sized `DOT` (`:1827`) and number products (`:1833-1843`, `:1953-1963`) serve sized arrays; nothing in the sized model is unsized |

## 7. The APL program

`explorations/apl/mg/MicroGptApl.fss` writes C4's step as APL text inside `apl⦇ ... ⦈`, which `AplMgSyntax.fsi` expands into C4's lines over `FlatArrays2` and the glue `AplMg`. Read rule by rule, what it needs to follow the sized C4:

**Its hyperparameters (its own lines).** `(Ne, Blk, Nh, Hd, Vs, Bos) = (16, 16, 4, 4, 27, 26)` becomes a generic object, as in C4, holding the corpus, `Tokm`, `Len`, the mask `Mk` and `step`. The APL text reads `Blk` and `Vs` where the expansion needs a size as a type: `⍳Blk` is `iota(Blk)`, `tg∘.=⍳Vs` is `onehot(tg, Vs)`, `pos∘.=⍳Blk` is `onehot(pos, Blk)`, `N⍴⍳Blk` is `cycle(N, iota(Blk))`. The grammar writes each name as a free identifier that resolves at the use site (`AplMgSyntax.fsi`, "THE CLOSED NAME SET"), so the program can bind `Blk` and `Vs` to witnesses, `Blk = N[\blk\]`, with its static parameters named apart; `Hd` stays a value (`Hd*0.5` is `SQRT (1.0 (Hd))`). Risk, not probed: the block's own name `N` (`N←B×Blk`) beside NatReflect's type `N`.

**Its vocabulary (FlatArrays2, AplMg).** The sized forms of C4's set (section 3), and in the glue: `tally` answering a witness of the batch's size; a witness product for `B×Blk`; `iota` and `cycle` of a witness; `ravel` answering `Vector[\T, r c\]`; `cols`, `outerGt`, `outerLt`, `outerGe` sized from their arguments; `gatherV` over the unsized `Len` with sized keys; the integer plus a sized `Vector` (`1+⍳Blk`); and a number plus a `Vector`, for Adam's `Epsa+(...)*0.5`, which the library has with the number on the right only (`Vector`'s `+(self, other: T)`, `Library/FortressLibrary.fsi:1790`; P-27: the library). `R←Tokm[b;]` needs a static column count from an array whose row count is read from the file: a vocabulary type of rows with `Blk+1` static columns over the unsized corpus matrix, and a program line that makes `Tokm` one. Rung M's unsized declarations go (FlatArrays2's `DOT`, six juxtapositions and `VectorView`; AplMg's unsized `outerLt`).

**What the vocabulary and the program's lines cannot do.**
- **L14**, `wte wpe lm wq wk wv wo f1 f2←vw¨⍳9`, expands to nine calls of one host function at 0 to 8 (`AplMgSyntax.fsi:137`). A function has one result type, and the nine views have five shapes; a numeral argument cannot select a static shape, since a numeral type is valid only as the parameter type of a coercion or an operator (P-174, P-176). Either the APL text changes (the nine views bound in host code before the block, as `h` and `u` are host adapters, or `wte ... f2←vw` with `vw` a host tuple of the nine sized views, which adds `vw` to the grammar's name set: one line) or the rule changes.
- **L28**, `gr←⊃,/,¨gWTE ...`, expands to `flat((a), ..., (j))` (`AplMgSyntax.fsi:120-121`) with no static argument, where a sized `flat` needs `flat[\np\]`, `step`'s own size. The template would write `<[ flat[\np\]((a), ...) ]>`; whether a template's static argument may name a static parameter of its use site is not probed (the repository's one template with a static argument names a type, `emptyList[\Attribute\]()` in `ProjectFortress/syntax_abstraction_tests/Xml.fsi:60`). Without the grammar, only a cast of the unsized result to `Vector[\RR64,np\]` in host code, rung M's `VectorView` kind, which the curator judged to pull away.
- **The checker.** Each binding statement expands to a function expression applied where it stands (`AplMgSyntax.fsi:73-115`), which the checker cannot type (R-1428); it reads nothing of `step` and `adam` behind it, sized or not (F-58). A template cannot expand to a binding (the grammar's header), so the repair is the checker's, R-1428, not the grammar's. Until then the APL program's sizes are checked only at run time, by walk.

**Estimate.** Grammar: two rules, L14's (or one line of the name set with L14's APL text changed) and L28's template, 2 to 4 lines, after a probe that a template's static argument reaches the use site's static parameter. Vocabulary: FlatArrays2's 39 declarations re-signed as C4's (section 3), and about 12 glue declarations in AplMg. Program: about 25 host lines (the object, the witnesses, `Tokm` with static columns, the sized adapters `h` and `u`, Adam generic in `np`, `run`), and L14's APL text if its rule stays. The checker's R-1428 for any of it to be checked. No diff is written: the change reaches the grammar.

## 8. Text sizes

Characters, a Unicode sign counting one, by `explorations/run-c5/fable/count.py`: "code" leaves out comments and the lines that are then blank.

| file | C4 whole | C4 code | sized whole | sized code |
|---|---|---|---|---|
| `MicroGptFlat.fss` (the model) | 5,632 | 4,368 | 5,601 | **4,122** |
| `MicroGptFlat.fsi` | 1,055 | 469 | 1,230 | 522 |
| `FlatArrays.fss` (the vocabulary) | 15,138 | 12,012 | 11,360 | **8,602** |
| `FlatArrays.fsi` | 5,137 | 4,060 | 3,926 | **2,680** |
| `FlatData.fss` (the loader) | 4,788 | 3,404 | 4,813 | 3,443 |
| `FlatData.fsi` | 865 | 699 | 876 | 712 |
| `MicroGptFlatQuick.fss` (the check) | 3,602 | 2,614 | 3,658 | 2,670 |
| all seven | 36,217 | 27,626 | 31,464 | 22,751 |

For comparison, the model in the static-hyperparameters probe, `c4s/MicroGptStatic.fss` and `c4s/MicroGptViews.fss`: whole 7,355 and 7,962, code 5,416 and 5,951; C5, `explorations/run-c5/fable/src/MicroGpt.fss`: 4,344 and 2,919. The sized model is 6% shorter than C4's in code and 24% shorter than the probe's shorter form.

## 9. The gaps and rules that cost text

| text | short form | longer form written | cost | cause |
|---|---|---|---|---|
| the mutable state in `train` | `var (p, m, v) = (p0, 0 p0, 0 p0)` | `(p, m, v): Vector[\RR64,2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd\]... := (p0, 0 p0, 0 p0)` | 69 | R-177, a gap of the parser: 'The type of p is required.' on both paths, reproduced here on `var (p, m) = (1, 2)` (`probes/VarUntyped.fss`, walk and `FORTRESS_LIBRARY=one bin/fortress typecheck`) |
| the size of `p`, written in `train` twice | once | twice | (in the row above) | R-177; a type alias would name it once, R-18 |
| `onehot`'s width | `onehot(tg, vocabSize)` | `onehot(tg, N[\vocabSize\])`, three times, and the import of `NatReflect` | 36 | the language: a static parameter that no argument fixes is written at the call or carried by a witness; walk takes none from an expected type (R-705), and `pr - onehot(...)` gives none |
| `flat`'s size | `flat(gWTE, ...)` | `flat[\np\](gWTE, ...)` | 6 | R-767 (no size is inferred from a sum of sizes) and R-705 |
| `h` and `u` | `h = heads[\...\]; u = unheads[\...\]` | the same | 0 | R-405 refuses the local functions' untyped parameters; written as local functions with sized parameter types, the first draft's form, they are 103 characters longer (4,225 characters of code); the bindings avoid R-405 |
| return types of the generic methods of `Gpt` and `Corpus` | none | none | 0 | by R-1337's report (not run here), `Vector[\ZZ32,nb blk\]` written in the component would stop walk where the corpus is made; the api gives the type |

Not taken, measured: the sizes as single letters, as C5 writes them (`d`, `n`, `H`, `c`, `V`), would make the model's code 3,846 characters, 276 fewer; C4's names are kept, so that the diff changes only what sizes force.

## 10. Decisions

- **The views as a chain** (`view`, `next`), not C4's indexed `view(p, i)` with the probe's static shapes beside the table: the table would write each shape twice, which the curator's rule of 2026-12-08 forbids; the chain keeps C4's flat vector and its order. Alternative: `view[\vocabSize,nEmbd\](p, 0)` over `matShape`/`matOffset`, 5 lines longer.
- **Adam stays pure**, C4's `(p, m, v) -> (p', m', v')`, as the brief keeps C4's algorithm; C5's in-place Adam would drop the typed mutable tuple (R-177's line) but change C4's Adam and its api.
- **The batch size a static parameter of `train`**, as the probe chose; a batch read at run time would bring back an unsized key vector.
- **`h` and `u` as bindings of generic functions at static arguments**, not local functions with typed parameters: 103 characters fewer and no R-405; the argument's shape is then checked only at run time, by the element count in `heads` and `unheads`. Checked by walk 7 of 7, by the checker with 0 sites, and compiled to the same stop.
- **`tabulatedMatrix` under the library's name and header**, not C4's `mat`: 17 characters more in the model, no model change when the library takes it.
- **C4's names and spelling kept** (`nEmbd`, `[\ \]`, `×`, `SQRT`), so that the diff is the sizes; C5's letters and signs not taken.
- **The loaders' two non-size lines repaired** (`parseRow`'s unsized parameter, `numbersOf`'s `ignore`), by P-87's rule for loader lines.
- **The batched product's `[:] :=` left as C4 writes it**, the compiled stop reported, its `assign` form only measured.

## 11. Defects

- **R-1300, a new site: a whole-range assignment to a matrix**, `m[:] := n` for library matrices, compiled under the one library, dies in `CompactFullRange2D`'s RTTI (`probes/WholeAssign2D.fss`: compiled `IllegalMonitorStateException`, walk `PASS`). It is the first error of R-1300's kind (`instantiateTupleRTTI`, 'Range [0, -1) out of bounds for length 7'), behind R-1426; R-1300's notes name `seq(m)` of a matrix, not `[:] :=`. It is the one wall of the sized C4's compiled run (section 4). Hand-over for R-1300's notes; no row written.
- **New, no row: the library's `matrix[\T,s0,s1\](v)` dies compiled**, 'NoSuchMethodError: ... FRR64.zero()' at `Library/FortressLibrary.fss:3275` (its body reads `v.zero` on the type parameter), under the one library; walk prints PASS (`probes/MatrixOfValue.fss`). Off the model's path. Draft row: "compiled under the one library, `matrix[\RR64,2,2\](3.0)` dies, 'NoSuchMethodError: ... FRR64.zero()', from `v.zero` read on the factory's type parameter (`Library/FortressLibrary.fss:3275`); walk builds 3 times the identity"; class implementation gap (codegen); reproducer `explorations/compile-ladder/plan-40/decision-d/probes/MatrixOfValue.fss`.
- **R-177** reproduced on a tuple, `var (p, m) = (1, 2)`, on both paths; **R-1337**, **R-405**, **R-705**, **R-767** shape the text (section 9); **R-1428** blocks the APL program's check.

## 12. Points to report

- The model-line diff, `MicroGptFlat.fss.diff` (section 2), for the curator before anything is built (P-87).
- The loaders' two non-size lines (section 3), made and reported.
- The compiled path runs the sized C4's quick check and training with C4's values once R-1300 is out of the way at one vocabulary line (section 4).

## 13. For FACTS

1. **C4 rewritten on the library's sized types, its sizes the static parameters of one object `Gpt` written once at `run`, its views a chain, gives C4's values under walk and has no error site under the compiled checker against the one library.** Walk: the quick check 7 of 7, with C4's own differences (1.11e-16, 2.78e-16, 4.44e-16), and the five training losses of C4, digit for digit. The checker (F-58's command): 0 sites, 0 stopped declarations, against C4's 2 and 3 on `eaf3b4ebc5`; planted errors in `rmsn_b`, `step` (a size mismatch), `train` and `adam` reported. Limits: the arrays sized at run time stay unsized (the corpus matrix, a file's lines, a line's numbers); the size relations (`nEmbd = nHead headDim`, `flat`'s total, the loader's count) are checked at run time (R-767); the full check `MicroGptFlatCheck` is not adapted. The choice a later worker would get wrong: rung M's unsized declarations are not needed and are removed. Evidence: `explorations/compile-ladder/plan-40/decision-d/run.sh <tree> walk check`, observed on code equal to `eaf3b4ebc5`; no test. Detail: this report, section 4.
2. **Compiled under the one library, the sized C4 links and runs until its first batched product, where `m[:] := e` on a matrix stops at R-1300; with that line written as `assign`, its quick check passes 7 of 7 and its training gives C4's five losses.** `fortress link` is needed (`compile` builds the named component only). Limits: one run each; the `assign` line is not in the diff. Evidence: `run.sh <tree> compiled`, and the variant described in section 4. Detail: section 4.
3. **An error in a function that writes no return type hides every error of the declarations that call it** under the compiled checker: `rmsn_b` and `step` planted together report only `rmsn_b`'s. Inferred from two runs, not traced in the checker. Detail: section 4.

## 14. Commands

- `explorations/compile-ladder/plan-40/decision-d/run.sh <tree> [walk] [check] [compiled]`: this folder's checks (section 1).
- A compiled run of a program of several components under the one library: `FORTRESS_LIBRARY=one FORTRESS_CACHES=<copy of caches-one> bin/fortress link P.fss`, then `bin/fortress run P`, from the program's folder; `compile` alone leaves the program's other components and the library's `System` uncompiled ('NoClassDefFoundError: System').
- The first exception behind an `IllegalMonitorStateException` of a compiled run: `JAVA_FLAGS="... -Xlog:exceptions=info" bin/fortress run P`.

## 15. Rules for the skills

- When planting errors to show that the checker reads a body, plant each one alone, or in a declaration that calls no other planted one: an error in a callee without a declared return type hides the caller's (section 4).
- To run a compiled program that imports the library's `System` or `File` under the one library, use `fortress link`, not `fortress compile`.

## 16. Questions for the curator (decisions not taken)

- **The diff itself** (P-87): apply, change, or hold until after the switch-over as P-87 says.
- **The views:** the chain `view` / `next` (this diff), or C4's `view(p, i)` with each shape written at the call beside the table (the probe's `MicroGptStatic`).
- **`h` and `u`:** bindings of `heads` and `unheads` at their static arguments (this diff, shape checked at run time), or local functions with sized parameter types (103 characters more, the argument's shape checked by the checker).
- **The sizes' names:** C4's (kept) or C5's letters (276 characters fewer).
- **The APL program:** its L14 and L28 need the grammar or a change of their APL text (section 7); which, and whether R-1428 comes first.
