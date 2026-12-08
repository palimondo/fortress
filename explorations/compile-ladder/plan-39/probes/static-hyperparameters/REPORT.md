<!-- The hyperparameters as static parameters: C4's sizes in its types. A probe of 2026-12-08 for the coordinator, at the curator's ask, of the coordinator's proposed route: microGPT's hyperparameters as the nat static parameters of one generic object, every array of the step and Adam sized from them, on walk, under the compiled checker against the one library, and on the compiled path. The worker's report, saved by the coordinator, since the harness refused the worker's write of a report file. -->
<!-- Rows renumbered at the merge onto main, since main had filed other rows under the same numbers: the branch's rows 1332, 1333, 1334 and 1335 are here R-1335, R-1336, R-1337 and R-1338. -->

# The hyperparameters as static parameters: C4's sizes in its types

**In short.** The route works on walk and under the compiled checker, and partly on the compiled path.
- **Walk: yes.** A generic object `Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]`, made once as `gpt = Gpt[\16, 16, 4, 4, 27\]()`, runs C4's step and Adam with every array sized from those parameters. The loss, the gradient and the Adam state equal C4's exactly: difference 0.0, 17 of 17 checks, in both forms of the weight views.
- **Compiled checker: yes.** The model has 0 error sites against the one library, where C4 has 42. Errors planted at the end of `step`, `adam` and the training loop are all reported, so the checker read every body to its end. The vocabulary and loaders also reach 0, after four repairs that have nothing to do with sizes.
- **Compiled path: partly.** Vectors sized by the parameters or by arithmetic on them run, and so do a loader generic in its size and the nine weight views. The model and its vocabulary compile to jars, but the run stops at known walls: R-1172 in the loaders (`File`), then R-1173 at the corpus, whose document count is read from its file, then R-1054 at the first matrix the object builds (the mask). The route also hits one new compiled defect, R-1335 (section 2).

## 1. The ways to write it
Ways 1 to 4 ran on all three paths (programs `ShpVec`, `ShpFn`, `ShpTrait`, `ShpWitness`); each passes walk, the checker and a compiled run with vectors.
1. **A generic object** whose static parameters are the sizes, holding the step and Adam as methods; one instance at the numerals. **Chosen**, because only the object can also hold the corpus, the mask and the layout table beside the step.
2. **A generic function**, `check[\nat nEmbd,…\]()` called as `check[\16,16,4,4,27\]()`. The numerals must be written again at each call, and the corpus and mask cannot be fields.
3. **A generic trait with method bodies**, and `object Gpt extends GptT[\16,16,4,4,27\] end`.
4. **Witnesses** `N[\16\]` etc. passed as values at one call; this costs five extra parameters per function.
5. **Numerals written in every type**, as the ladder's `W04Forward` does; not written once.
6. **Values bridged by `reflect`** (decision D's way); this meets R-1173 on the compiled path.
7. **Specified but not built:** a `where`-clause size constraint (P-151 builds three other forms) and a type alias (`Specification/basic/declarations.tex:20`).

## 2. The mechanism, in small programs
The programs are in this folder, each asserting its values inside and printing PASS. `shp.sh` runs each one on walk, then compiles it with `FORTRESS_LIBRARY=one`, then runs it, with the verifier off after a load failure.

- **ShpVec:** vectors at `nEmbd`, `4 nEmbd`, `vocabSize`, `nHead headDim`; a size read back by a generic function (64); `1.0 headDim`; a sum over `0#nEmbd`; a loop over `0#(4 nEmbd)`. Walk PASS; checker accepts; compiled PASS.
- **ShpFn, ShpTrait, ShpWitness:** ShpVec's checks in forms 2, 3 and 4. Walk PASS; checker accepts; compiled PASS.
- **ShpMat:** `x3: Matrix[\RR64,blockSize,nEmbd\]`, `f1: Matrix[\RR64,4 nEmbd,nEmbd\]`, `m0 = x3 f1^T`, every entry checked against its sum. Walk PASS; checker accepts; compiled R-1054 at load; verifier off, R-1171 on `Matrix⟦FRR64,16,64⟧`.
- **ShpMatGet:** ShpMat read by `get((i,j))`. Walk PASS; checker accepts; compiled R-1054; verifier off, PASS.
- **ShpMatBad:** `x3 f1`, inner sizes `nEmbd` against `4 nEmbd`. Walk refuses at run time; the checker refuses it, "Could not check call to operator juxtaposition".
- **ShpData:** 4192 numbers made unsized by `array[\RR64\](n)`, moved into `Vector[\RR64,2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd\]` by copy, by `cast` and by `typecase`; sized matrices leave as one unsized flat vector. Walk PASS; checker accepts; compiled R-1173, `NoClassDefFoundError: n#86$RTTIc`.
- **ShpDataSized:** data entering through a loader generic in its size, `loadN[\2 vocabSize nEmbd + …\](count, f)`, which checks the count it reads. Walk PASS; checker accepts; compiled PASS.
- **ShpViews:** the nine weight views over one sized flat vector, at value and at static offsets, updated whole and viewed again. Walk PASS; checker accepts; compiled PASS.
- **ShpCaptureV / W / NoNum:** a local `v: Vector[\RR64,b\]` beside a loop over `0#a` that holds a numeral; the same named `w`; the same with no numeral. Walk PASS; checker accepts; compiled R-1335 / PASS / PASS.
- **ShpMethodSize / Own:** a generic method returning `Vector[\ZZ32,m k\]`; the same returning `Vector[\ZZ32,m\]`. Walk R-1337 / PASS; checker accepts; compiled PASS.

Every computed size has its value at run time on all paths: `4 nEmbd` is 64 as `|f|`, as a static argument read back, and in class names such as `Matrix⟦FRR64,16,64⟧` and `Gpt⟦16,16,4,4,27⟧`. The checker compares shapes by their written form (P-55). A copy of ShpDataSized with one expected value changed fails on both paths (`FAIL: …`, exit 1), so the asserts do check.

Causes of the failures:
- **R-1054, R-1171, R-1173** are the ladder's walls, met where the ladder meets them.
- **Adam's `beta1 m`** goes through `Vector`'s `scale` (`Library/FortressLibrary.fss:2809`), which dies compiled with `NoSuchMethodError … Vector⟦FRR64,4192⟧.\=map…`. This is R-643's kind; not added to R-643, whose notes are full.
- **R-1335 (new, compiled code generator).** A closure in a generic body captures a local named `n`, `m`, `r` or `v` without reading it; these are the names of a numeral coercion's static parameters (R-983). When that local's type names a size the closure does not otherwise name, the closure's class gets a different constructor from the one its call site uses: `NoSuchMethodError … ShpCaptureV$\=fn@9\!9-18?3?.<init>(…FRR64,3?, …FRR64,5?)`. In `compiler/codegen/CodeGen.java`, `forFnExpr` names the class by the sizes the body names, and `getFreeVars` adds a captured local's type only when it is a bare type variable. C4's step has a local `v` and Adam takes `m` and `v`; whether they meet this is not measured, because the run stops earlier.
- **R-1337 (new, walk).** When walk makes a generic object, it evaluates each generic method's declared type before the method's own static parameters are bound, so `m k` stops with `IntExpr m evaluated to m (instead of IntNat)` (`interpreter/evaluator/EvalType.java:444`). This blocks the natural `corpus.tokens(b, 0): Vector[\ZZ32,nb blk\]`, so the copy writes `corpus.tokens[\nb blockSize\](b, 0)` instead, as decision D did.
- **R-1336 (new, compiled checker),** met while writing the copy. Inside an object, a call without a receiver to the name of one of its dotted methods runs the top-level function of that name, which the method shadows by `Specification/basic/declarations.tex`, "Reach and Scope of Declarations" (`ShpShadow`). Walk calls the method instead. To avoid it, the vocabulary's view is named `viewAt`.
- **R-1338 (new, walk).** A call with too few arguments ends in `InterpreterBug … number of parameters (4) does not match … (2)` (`ShpPlainArity`). The checker refuses the same call properly.
- **R-757 (known).** `fortress typecheck` followed by `fortress compile` wrote no jar and exited 0, so `shp.sh` removes the program's analysis before each compile.

## 3. C4's step in this route
**The copy (`c4s/`).** It has `FlatArraysS` (decision D's sized signatures with no `reflect`), `FlatDataS` (adds `loadParamsN[\nat s\]` and corpus keys at a static size), `MicroGptStatic` and its api, and `MicroGptStaticQuick`. Every size comes from `Gpt`'s parameters, from a method's own size inferred from an argument (`step[\nat nb, nat np\]`), or from a witness made at those sizes, such as `N[\nb nHead\]`.

**Walk.** `c4s/walk.sh <tree> MicroGptStaticQuick` runs C4 and the copy in one walk run on the same inputs (committed weights, documents 0 and 1, one Adam step) and compares them:

    copy: batch 1 step 1 loss 3.365966947584851 vs C4's 3.365966947584851: diff 0.0 PASS
    copy: step 0 batch 1: max |gradient - C4's| over 4192: diff 0.0 PASS
    copy: step 0 batch 1: max |P after Adam - C4's| over 4192: diff 0.0 PASS
    copy: batch 1 step 2 loss 3.4242727838717717 vs C4's 3.4242727838717717: diff 0.0 PASS
    VERDICT: 17 PASS, 0 FAIL of 17 -- ALL PASS

The 17 also cover the loader, the corpus, the 464 zero gradient entries, `m` and `v` after Adam, and the step-2 gradient, all 0.0 against C4. Against the goldens they show the same differences as C4's own quick check: 1.11e-16, 2.78e-16 and 4.44e-16.

**Compiled checker,** by F-58's command `plan-31/probes/model-closure/run.sh check`, sites counted by `sites.py` (vocabulary, loaders, model):
- C4: 31, 3, 8 (quick 0): F-58's 42, unchanged on this code.
- The copy, as first written: 4, 3, 0.
- The copy, after four repairs: 0, 0, 0 (both forms and both quick checks 0).

C4's 42 by cause: 23 are the index bound (P-156); 15 are arrays without sizes; the other 4 are `Diag`'s body, `gather`'s bound, `flat`'s `sizes` and the corpus's two-index write. The copy's first 7 were not about the route: `gather`'s bound against `Matrix`'s (3 sites), `flat`'s `sizes` on an unsized array, `parseRow` twice on unsized arrays, and the `tokm[d, 1+j] :=` write. The four repairs: `gather`'s bound written as `Matrix`'s, `flat` reads `a.bounds.upper`, `parseRow` takes an unsized array, and the corpus is written with `put`. Both walk checks ran again after the repairs: 17 of 17. In a planted copy, the checker reports `Matrix[\RR64,blockSize,nEmbd\]` for `gWPE`, `Vector[\RR64,np\]` for `p'` and `Vector[\RR64,2 vocabSize nEmbd+…\]` for `g`. Decision D's tuple-binding defect is gone (R-474 is FIXED).

**Compiled path.** `FlatArraysS`, `MicroGptStatic` and `MicroGptViews` compile to jars. `FlatDataS` is refused at R-1172, so a run dies with `NoClassDefFoundError: FlatDataS`. A scratch copy (not committed) whose loaders read no file ran until the mask, which stopped at R-1054 (`Array2⟦FRR64,0,16,0,16⟧$DefaultTraitMethods.\=_\{_\}(Any) @37: aload_2`). With the verifier off, the same line then stopped at `AbstractMethodError … __DefaultMatrix⟦FRR64,16,16⟧ … toIndex(Tuple⟦FZZ32,FZZ32⟧)` from the library's `assign(f)` at `Library/FortressLibrary.fss:2582`. That is R-1234's kind; a note was added to R-1234.

## 4. The curator's addition: the nine weights as named, typed views
`MicroGptViews` replaces C4's line 48 with nine bindings, such as
`wte: Matrix[\RR64,vocabSize,nEmbd\] = viewS[\vocabSize,nEmbd,0\](p)` and
`f2: Matrix[\RR64,nEmbd,4 nEmbd\] = viewS[\nEmbd,4 nEmbd,2 vocabSize nEmbd + blockSize nEmbd + 8 nEmbd nEmbd\](p)`.
`viewS[\r,c,off\]` is a view whose offset is a static parameter. Adam still updates the flat `p` whole.
- **Checker:** accepts it, with 0 errors; the planted errors are reported.
- **Walk:** runs it with C4's values. `MicroGptViewsQuick` gives 17 of 17 at 0.0 against C4. `c4s/ShpViewsC4` compares the nine views element by element with C4's `view(p, i)`: max difference 0.0 on the committed weights and again 0.0 after Adam.
- **Compiled:** `MicroGptViews` compiles, and its run stops where `MicroGptStatic`'s does. ShpViews, which uses value and static offsets and a whole-vector update, passes compiled. Past the loaders, the views themselves are not the wall; the library's matrices (R-1054) and `scale` (R-643's kind) are.
- **Cost:** each shape is written twice per line, because walk takes no static argument from the declared type. The layout is also written twice: as values in `matShape` and as static offsets. With offsets as values (`viewAt(p, matOffset(i), N[\r\], N[\c\])`) the table is written once.

## 5. The model lines that change (C4 line numbers; diffs in `c4s/*.diff`, whitespace ignored)
- **17:** the tuple becomes `bosId = 26`, the header `object Gpt[\nat nEmbd, …\]()`, and `gpt = Gpt[\16, 16, 4, 4, 27\]()`.
- **22, 23, 25, 29:** the four vector functions become `rmsn[\nat s\](x: Vector[\RR64,s\]): Vector[\RR64,s\]` and alike; bodies unchanged.
- **24:** the mask becomes a field, `mask: Matrix[\RR64,blockSize,blockSize\] = mat(N[\blockSize\], N[\blockSize\], fn …)`.
- **35–39 and 43:** move into the object with their text unchanged.
- **40:** `view[\nat r, nat c\](p, i): Matrix[\RR64,r,c\] = viewAt(p, matOffset(i), N[\r\], N[\c\])`.
- **46:** `step[\nat nb, nat np\](p: Vector[\RR64,np\], b: Vector[\ZZ32,nb\]): (RR64, Vector[\RR64,np\])`.
- **47:** `corpus.tokens[\nb blockSize\](b, 0)` and alike.
- **48:** `view[\vocabSize,nEmbd\](p, 0)` … `view[\nEmbd,4 nEmbd\](p, 8)`.
- **49, 50:** `h` and `u` typed at their shapes, with `heads(m, N[\nb nHead\], N[\blockSize\], N[\headDim\])` and `unheads(t, N[\nb blockSize\], N[\nEmbd\])`.
- **52, 54–56, 60, 61, 64:** `rows(rmsn[\nEmbd\], …)`, `sm[\blockSize\]`, `sm[\vocabSize\]`, `rmsn_b[\nEmbd\]`, `sm_b[\blockSize\]`.
- **58, 65:** `onehot(tg, N[\vocabSize\])` and `onehot(pos, N[\blockSize\])`.
- **66:** `flat[\np\](…)`.
- **70, 71:** Adam becomes the method `adam[\nat np\]` over `Vector[\RR64,np\]`; its update lines are unchanged.
- **80–92:** the training loop becomes `train[\nat bsz\]()` with `run(): () = gpt.train[\1\]()`; `p`, `m` and `v` are declared `Vector[\RR64,2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd\]` from `params()` and `zerosOf(p)`; the batch is `keysN[\bsz\](…)`.

No operator is replaced by a call (P-87). The api declares `gpt: Gpt[\16, 16, 4, 4, 27\]`, so the numerals are written a second time there.

## 6. What stays a value
- **Each view's shape chosen by `matShape(i)`.** A static type cannot depend on a run-time index. The shape has to be written at each view; `matShape` stays a value table, checked against the written shapes only by a run.
- **The corpus's document count, read from its file.** `tokm` stays an unsized `Array[\ZZ32,(ZZ32,ZZ32)\]`. On the compiled path this needs R-1173 fixed, or an array type with one run-time dimension.
- **Relations between sizes:** `nEmbd = nHead headDim`, the head split's `nb nHead` against `nb blockSize`, `flat`'s total, and the loader's count. The checker compares written forms and has no solver (R-767; a solver is the curator's to decide per F-146), so these are checked at run time in `heads`, `unheads`, `flat` and `loadParamsN`.
- **The batch:** its size is static here (`bsz = 1`); its document ids are values; a batch size that varies at run time brings R-1173 back.
- **Not sizes:** `bosId`, `epsilon`, `lr0`, `beta1`, `beta2`, `epsilon_A` and `nSteps`. The offsets can be values or static.

## 7. How it was run
- **Tree:** worktree seeded from fortress-base39 on branch `probe-static-hp-2026-12-08` at main `11e15efb27`; its code equals `690f0eaa69` (the `git diff` over `Library`, `ProjectFortress`, `build.xml` and `bin` is empty). No build ran. Programs, scripts, diffs and ledger changes committed as `14d36a443f` on that branch.
- **Machine:** 4 CPUs, Intel Xeon @ 2.10 GHz, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1`. No timings are reported.
- **Commands:** `shp.sh <tree> <P>...` runs the small programs. `c4s/walk.sh <tree> MicroGptStaticQuick`, `MicroGptViewsQuick` and `ShpViewsC4` run the copy on walk; the script lays out `tmp/c4s/w/src` as `run-c4/src` is. The checker count is `run.sh check <out> <dir> <tree>/Library/FortressLibrary.fss <targets>`, then `sites.py <out>/run.txt`.

## 8. Defects
- **R-1335:** closure capture in a generic body, compiled; `ShpCaptureV.fss`.
- **R-1336:** naked call shadowing, compiled checker; `ShpShadow.fss`.
- **R-1337:** walk, method size arithmetic at object creation; `ShpMethodSize.fss`.
- **R-1338:** walk, InterpreterBug on too few arguments; `ShpPlainArity.fss`.
- Each new row needs an `XXX` test that the next change in the original tree writes.
- **R-983** is rewritten to say that in a generic body its capture can end the run (R-1335).
- **R-1234** has a note for `toIndex`.
- **R-643's kind at `Vector`'s `scale`** (line 2809) is not filed, because R-643's notes are full.
- **R-757** was met.

## 9. Decisions
- The generic object form (no decision of the curator's covers this).
- The batch size made static.
- The size of `p` inferred at `step` (`np`) and written once, in `params()` and in the training loop.
- Decision D's witnesses for sizes that no argument carries.
- The vocabulary's view named `viewAt` (because of R-1336 and walk's shadowing).
- Four repairs in the copy's vocabulary and loaders that are not about sizes; C4's own files are untouched.

## 10. Points to report
- The model-line diff (section 5).
- The compiled walls in order: R-1172, R-1173, R-1054, then R-1234's kind with the verifier off. The small programs also meet R-1054, R-1171, R-1173, R-643's kind and the new R-1335.

## 11. For FACTS
1. **On walk and under the compiled checker against the one library, C4's step and Adam run and check with every array sized from the nat static parameters of one generic object instantiated at C4's numerals.** Walk gives the same loss, gradient and Adam state as C4, to 0.0. The checker finds 0 sites; planted errors are reported. Limits: the vocabulary is decision D's sized one; the corpus keys take their size at the call (R-1337); size relations are checked at run time; the compiled run stops at R-1172, R-1173 and R-1054 before the step. Evidence: `c4s/MicroGptStaticQuick` and `MicroGptViewsQuick` under `walk.sh`, and the count command.
2. **C4's sites under F-58's command on `690f0eaa69` code are still 42** (31, 3, 8, 0), the same sites as on `c0c35b4f9e`. Measured once.
3. **On the compiled path, vectors sized by a generic object's static parameters or arithmetic on them run, and so do a size-generic loader and views below `Matrix` over one flat vector; matrices built by the library stop at R-1054.** Evidence: `ShpVec`, `ShpDataSized`, `ShpViews`.

## 12. Rules for the skills
- Compile before any typecheck of the same file, or remove `caches-one/analyzed_cache/<P>-*.tfs` first (R-757).
- In a generic body on the compiled path, name no local `n`, `m`, `r` or `v` (R-1335).
- Inside an object, give no dotted method the name of a top-level function that the object's bodies call (R-1336).

## 13. Questions for the curator
- **Which form of the weights,** if this route is taken: `MicroGptStatic` writes each view's shape at its call; `MicroGptViews` names nine typed views at static offsets, with the layout written twice.
- **Whether the batch size becomes static.**
- **Whether size relations stay checked at run time,** or a solver of size arithmetic is wanted (R-767).

## 14. Sentences of the specification made false
None.
