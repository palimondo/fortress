<!-- C5, a concise canonical Fortress microGPT drafted at the curator's ask on 2026-12-08, in three variants (flat, split weights, hybrid), each in a short form and a running form: the model text, the measurements against C4 and the probe, the quick checks under walk, the checker's count, and the gaps that the shortest form meets, sorted by the text that each costs. The final report of the Opus worker, saved word for word by the coordinator. -->

# C5 draft: report

**In short.** I wrote C5 in three variants: flat, split and hybrid. Each exists in two forms. The short form is the shortest text that the language should allow. The running form is what walk runs and what the compiled checker accepts against the one library.

- **Quick checks under walk:** every form passes against C4. The flat and hybrid variants match C4 at exactly 0.0 on the same inputs. The split variant reads its own weights, so it matches to within 1e-16.
- **Training run:** each running form's `run()` trains five steps under walk. Its losses match the goldens to the last digit.
- **Checker:** each running form has 0 error sites under F-58's count command. `fortress typecheck` also accepts each model and vocabulary, and planted errors are reported in every method body, so the bodies are read.
- **Walk forced no static argument.** It ran all three short forms as written. Three static arguments in each running form are the checker's doing (R-1339), not walk's.
- **Ledger:** five new rows, R-1339 to R-1343.
- **Where it is:** branch `c5-draft-2026-12-08`, commit `5d54f68271`, pushed. It was cut from main `33890d0767`, and main has since moved to `2469cae745`, so the row numbers may need renumbering at the merge. The worktree is removed. No file of the original tree was edited.

(The coordinator merged the branch into `main` at `ebf6e88ac0`; no row number collided.)

## Layout of `explorations/run-c5/`

- **Flat variant:** `short/` (short form) and `src/` (running form). `src/` also holds the quick check `MicroGptC5Quick.fss` and the `AdamC4` shim.
- **Split variant:** `split/short/` and `split/src/`. **Hybrid variant:** `hybrid/short/` and `hybrid/src/`.
- **Files of each form:** `MicroGptC5` (the model), `ArraysC5` (the vocabulary), `DataC5` (the data loading), each as `.fss` and `.fsi`.
- **Scripts:**
  - `quick.sh <tree> [<C5 folder>] [<check folder>]` runs a quick check under walk beside C4's files.
  - `check.sh <tree> <C5 folder>` runs F-58's count command and then `sites.py`.
- **`probes/`:** the reproducers of the new rows, plus two cases that did not reproduce R-1340.

## The model text (flat, running form: `explorations/run-c5/src/MicroGptC5.fss`, after the header comment and imports)

```
(epsilon, lr0, beta1, beta2, epsilon_A, nSteps) = (10.0^(-5), 0.01, 0.85, 0.99, 10.0^(-8), 1000)
(corpusPath, weightsDir) = ("../../apl/reference/dzaima/docs.txt", "../../apl/reference/dzaima/w")

rmsn[\nat s\](x: Vector[\RR64,s\]) = x / SQRT (epsilon + (x DOT x) / |x|)
sm[\nat s\](z: Vector[\RR64,s\]) = do e = exp(z - (BIG MAX z)); e / (∑ e) end
rmsn_b[\nat s\](dy: Vector[\RR64,s\], x: Vector[\RR64,s\]) = do
    r = SQRT (epsilon + (x DOT x) / |x|); y = x / r
    (dy - y ((y DOT dy) / |y|)) / r
  end
sm_b[\nat s\](p: Vector[\RR64,s\], dy: Vector[\RR64,s\]) = p × (dy - (p DOT dy))

object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]()
    corpus: Corpus[\blockSize\] = loadCorpus[\blockSize\](corpusPath, vocabSize - 1)
    mask: Matrix[\RR64,blockSize,blockSize\] = mat[\blockSize,blockSize\](fn (i, j) => if j > i then -(10.0^10) else 0.0 end)
    params() = load[\2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd\](weightsDir,
        "wte", "wpe", "lm_head", "attn_wq", "attn_wk", "attn_wv", "attn_wo", "mlp_fc1", "mlp_fc2")
    step[\nat nb, nat np\](p: Vector[\RR64,np\], b: Vector[\ZZ32,nb\]) = do
        ids = corpus.tokens(b, 0); tg = corpus.tokens(b, 1); vm = corpus.valid(b); nv = ∑ vm; pos = corpus.positions(b)
        wte = view[\vocabSize,nEmbd\](p); wpe = after[\blockSize,nEmbd\](wte); lm = after[\vocabSize,nEmbd\](wpe)
        wq = after[\nEmbd,nEmbd\](lm); wk = after[\nEmbd,nEmbd\](wq); wv = after[\nEmbd,nEmbd\](wk); wo = after[\nEmbd,nEmbd\](wv)
        f1 = after[\4 nEmbd,nEmbd\](wo); f2 = after[\nEmbd,4 nEmbd\](f1)
        h(m: Matrix[\RR64,nb blockSize,nEmbd\]) = heads[\nb nHead,blockSize,headDim\](m)
        u(t: Array3[\RR64,0,nb nHead,0,blockSize,0,headDim\]) = unheads[\nb blockSize,nEmbd\](t)
        x = gather(wte, ids) + gather(wpe, pos); xp = rows(rmsn, x); x1 = rows(rmsn, xp)
        (q, k, v) = (x1 wq^T, x1 wk^T, x1 wv^T); (qh, kh, vh) = (h(q), h(k), h(v))
        a = rows(sm[\blockSize\], mask + (qh kh^T) / SQRT (1.0 headDim)); hc = u(a vh)
        x2 = xp + hc wo^T; x3 = rows(rmsn, x2); m0 = x3 f1^T; mr = 0.0 MAX m0; x4 = x2 + mr f2^T
        pr = rows(sm[\vocabSize\], x4 lm^T); loss = -(vm DOT log(pick(pr, tg))) / nv
        dL = diag(vm / nv) (pr - onehot(tg, N[\vocabSize\])); gLM = dL^T x4; dX4 = dL lm
        gF2 = dX4^T mr; dM0 = (dX4 f2) × (m0 > 0.0); gF1 = dM0^T x3; dX3 = dM0 f1
        dX2 = dX4 + rows(rmsn_b, dX3, x2); gWO = dX2^T hc; dh = h(dX2 wo)
        dVh = a^T dh; dS = rows(sm_b[\blockSize\], a, dh vh^T) / SQRT (1.0 headDim)
        dQh = dS kh; dKh = dS^T qh; (dQ, dK, dV) = (u(dQh), u(dKh), u(dVh))
        (gWQ, gWK, gWV) = (dQ^T x1, dK^T x1, dV^T x1); dX1 = dQ wq + dK wk + dV wv
        dXp = dX2 + rows(rmsn_b, dX1, xp); dX = rows(rmsn_b, dXp, x)
        gWTE = (onehot(ids, N[\vocabSize\]))^T dX; gWPE = (onehot(pos, N[\blockSize\]))^T dX
        (loss, flat[\np\](gWTE, gWPE, gLM, gWQ, gWK, gWV, gWO, gF1, gF2))
      end
    train[\nat np\](p0: Vector[\RR64,np\]) = do
        println "microgpt C5 | params " np " | corpus " |corpus| " x " (blockSize + 1) " | batch 1, 5 steps"
        (p, m, v): Vector[\RR64,np\]... := (p0, 0.0 p0, 0.0 p0)
        for s <- seq(0#5) do
            t0 = nanoTime()
            (l, g) = step(p, tabulatedVector[\ZZ32,1\](fn i => (s + i) MOD |corpus|))
            (p, m, v) := adam(p, m, v, g, s + 1, learningRate(s))
            println "step " (s + 1) " loss " l "  (" ((nanoTime() - t0) DIV 1000000) " ms)"
        end
      end
end
adam[\nat np\](p: Vector[\RR64,np\], m: Vector[\RR64,np\], v: Vector[\RR64,np\], g: Vector[\RR64,np\], t: ZZ32, lr: RR64) = do
    m' = beta1 m + (1 - beta1) g
    v' = beta2 v + (1 - beta2) (g × g)
    p' = p - (lr (m' / (1 - beta1^t))) / (SQRT (v' / (1 - beta2^t)) + epsilon_A)
    (p', m', v')
  end
learningRate(s: ZZ32) = lr0 (1 - (1.0 s) / nSteps)
run() = do gpt = Gpt[\16, 16, 4, 4, 27\](); gpt.train(gpt.params()) end
```

**The short form** (`short/MicroGptC5.fss`) differs in three places:
- the fields are untyped: `corpus = …` and `mask = …`;
- the head functions are `h(m) = heads[\nb nHead,blockSize,headDim\](m); u(t) = unheads[\nb blockSize,nEmbd\](t)`;
- the row lifts are `rows(sm, …)` and `rows(sm_b, …)`, with no written size.

**Model lines changed against C4:**
- `bosId` is gone: it is `vocabSize - 1`, as in Karpathy's tokenizer.
- The layout table `matName`/`matShape`/`matCount`/`matOffset`/`nParams`/`view(p, i)` gives way to the `view`/`after` chain.
- `h` and `u` are typed by size.
- The batch is a static size.
- Every operator of the forward and backward lines is kept.

## Split variant (`split/src/MicroGptC5.fss`)

The step's forward and backward lines are identical to the flat variant's. What differs:

```
object Param[\nat r, nat c\](var w: Matrix[\RR64,r,c\]) extends Matrix[\RR64,r,c\]
    var (m, v): Matrix[\RR64,r,c\]... = (0.0 w, 0.0 w)
    get(ij: (ZZ32,ZZ32)) = w.get(ij)
    put(ij: (ZZ32,ZZ32), x: RR64) = w.put(ij, x)
    init0(ij: (ZZ32,ZZ32), x: RR64) = w.init0(ij, x)
    replica[\U\]() = array2[\U,r,c\]()
    adam(g: Matrix[\RR64,r,c\], n: ZZ32, lr: RR64) = do
        m := beta1 m + (1 - beta1) g
        v := beta2 v + (1 - beta2) (g × g)
        w := w - (lr (m / (1 - beta1^n))) / (SQRT (v / (1 - beta2^n)) + epsilon_A)
      end
end
param[\nat r, nat c\](name: String) = Param(load[\r,c\](weightsDir "/" name ".txt"))
trait Update  abstract adam(t: ZZ32, lr: RR64): () end
object Grad[\nat r, nat c\](p: Param[\r,c\], g: Matrix[\RR64,r,c\]) extends Update
    adam(t: ZZ32, lr: RR64) = p.adam(g, t, lr)
end
  -- in Gpt (short form): wte = param[\vocabSize,nEmbd\]("wte"); wpe = param[\blockSize,nEmbd\]("wpe"); … f2 = param[\nEmbd,4 nEmbd\]("mlp_fc2")
  -- running form: wte: Param[\vocabSize,nEmbd\] = param[\vocabSize,nEmbd\]("wte"); … (R-837)
  -- step ends: (loss, <|Grad(wte, gWTE), Grad(wpe, gWPE), Grad(lm, gLM), Grad(wq, gWQ), Grad(wk, gWK), Grad(wv, gWV), Grad(wo, gWO), Grad(f1, gF1), Grad(f2, gF2)|>)
  -- train(): (l, gs) = step(…); for g <- gs do g.adam(s + 1, learningRate(s)) end
run() = Gpt[\16, 16, 4, 4, 27\]().train()
```

- **Adam and the loader, the forms tried:**
  - **Built:** weights that update themselves. That machinery costs about 870 characters: `Param` about 560, `Update` and `Grad` about 230, `param` 80. In exchange there is no view, no `flat`, no top-level `adam` and no typed Adam state.
  - **Estimated only, not built:**
    - Adam generic in shape, called once per weight: 27 state variables, which need about 1,000 characters, because a mutable local must declare its type (`variables.tex`, `LocalVarDecl`).
    - A weights object with a field-by-field algebra: about 2,000 characters.
    - A 9-tuple of gradients: nine matrix types written in the api twice, about 600 characters.
  - **Loader:** one file per matrix, `load[\r,c\](path)`.
- **`t` became `n` inside `Param`:** the method `t()` that `Param` inherits from `Matrix` collides with a parameter named `t` (R-147).

## Hybrid variant (`hybrid/src/MicroGptC5.fss`)

Again the step lines are as in the flat variant. What differs:

```
object Adam[\nat s\](p: Vector[\RR64,s\])
    (m, v): Vector[\RR64,s\]... = (0.0 p, 0.0 p)          -- short form: (m, v) = (0.0 p, 0.0 p)
    update(g: Vector[\RR64,s\], t: ZZ32, lr: RR64) = do
        m[:] := beta1 m + (1 - beta1) g
        v[:] := beta2 v + (1 - beta2) (g × g)
        p[:] := p - (lr (m / (1 - beta1^t))) / (SQRT (v / (1 - beta2^t)) + epsilon_A)
      end
end
  -- in Gpt (short form): p = load[\2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd\](weightsDir, "wte", …, "mlp_fc2"); opt = Adam(p)
  --   wte = view[\vocabSize,nEmbd\](p); wpe = after[\blockSize,nEmbd\](wte); … f2 = after[\nEmbd,4 nEmbd\](f1)   (bound once, as fields)
  -- running form: each of those 11 fields typed (p: Vector[\RR64,<sum>\], opt: Adam[\<sum>\], wte: PView[\vocabSize,nEmbd\], …)
  -- step[\nat nb\](b: …) ends: (loss, flat(p, gWTE, …, gF2))
  -- train(): (l, g) = step(…); opt.update(g, s + 1, learningRate(s))
run() = Gpt[\16, 16, 4, 4, 27\]().train()
```

- Adam's moments live in their own small object, not as fields of `Gpt`. The spec forbids a local to shadow a field (`basic/declarations.tex:533`; both paths refuse it), and the step's local `v` and `h`'s parameter `m` would collide with fields of those names.

## Measurements

"Code" means comments and blank lines removed. Each cell is lines/characters.

| form | model .fss | model .fsi | vocab .fss | vocab .fsi | data .fss | data .fsi | model+vocab .fss | all six files |
|---|---|---|---|---|---|---|---|---|
| C4, whole | 93/5632 | 26/1055 | 190/11906 | 57/3838 | 125/4788 | 21/865 | 17538 | 28084 |
| probe `MicroGptViews`, whole | 118/7962 | 29/1216 | 202/13032 | 74/5223 | 144/5696 | 26/1311 | 20994 | 34440 |
| flat short, whole | 81/4743 | 16/884 | 103/6175 | 56/3355 | 45/2188 | 15/705 | 10918 | 18050 |
| flat running, whole | 82/4930 | 16/884 | 103/6193 | 56/3355 | 45/2226 | 15/705 | 11123 | 18293 |
| split short, whole | 95/5194 | 17/613 | 85/5547 | 50/3214 | 45/2153 | 15/686 | 10741 | 17407 |
| split running, whole | 98/5601 | 17/613 | 85/5547 | 50/3214 | 45/2173 | 15/686 | 11148 | 17834 |
| hybrid short, whole | 85/4757 | 12/570 | 104/6225 | 56/3393 | 45/2212 | 15/729 | 10982 | 17886 |
| hybrid running, whole | 89/5324 | 12/570 | 104/6243 | 56/3393 | 45/2250 | 15/729 | 11567 | 18509 |
| **code:** C4 | 4368 | 469 | 9227 | 2907 | 3404 | 699 | 13595 | 21074 |
| code: probe `MicroGptStatic` / `MicroGptViews` | 5416 / 5951 | 769 / 768 | 10194 | 3495 | 4042 | 815 | 15610 / 16145 | 24731 / 25265 |
| code: flat short / running | 3874 / 4061 | 516 | 4712 / 4730 | 2748 | 1554 / 1592 | 459 | 8586 / 8791 | 13863 / 14106 |
| code: split short / running | 4210 / 4617 | 292 | 4305 | 2684 | 1536 / 1556 | 451 | 8515 / 8922 | 13478 / 13905 |
| code: hybrid short / running | **3714** / 4281 | 269 | 4733 / 4751 | 2769 | 1554 / 1592 | 459 | **8447** / 9032 | 13498 / 14121 |

**Which variant is shortest:**
- **Short forms:** the hybrid is shortest in model and in model plus vocabulary (8,447 characters of code, against flat 8,586 and split 8,515). The split variant is shortest over all six files (13,478), because its apis are smallest.
- **Running forms:** the hybrid is the longest of the three. R-837 makes it write the types of 11 fields, the layout sum among them twice, which costs 437 characters. In model plus vocabulary the flat variant is shortest (8,791); over all six files the split variant is (13,905).
- **Where the hybrid's text goes:** the nine typed view fields and the two fields that spell the sum.
- **If R-837 were fixed,** the hybrid would be the shortest running model: its short form is the running form plus these field types.

## Quick checks under walk (`quick.sh`, `FORTRESS_THREADS=1`; tolerances 1e-12, the same as C4's own quick check; loader 1e-15)

- **Flat, both forms: 14 of 14.** On C4's weights, as C5's input type:
  - loss step 1: 3.365966947584851, difference 0.0 against C4;
  - gradient: 0.0; zero entries: 464;
  - Adam's p, m and v: 0.0;
  - step 2: loss 3.4242727838717717 and gradient, both 0.0.
  - Loader against C4's parse: 5.55e-17. C5 reads a number with the library's correctly rounded `strToFloat`, so it can differ from C4's parser in the last bit.
  - C5 on its own weights against the goldens: at most 4.4e-16.
- **Split, both forms: 14 of 14.** It runs on its own weights. Against C4: losses 0.0, gradients at most 5.6e-17, Adam state at most 8.3e-17.
- **Hybrid, both forms: 12 of 12.** The store is first set to C4's weights, then every value matches at 0.0.
- **The full training run:** each variant's `run()` gives step losses 3.365966947584851, 3.4242727838717717, 3.177802125458052, 3.0663556842241975 and 3.2208830897506235. The goldens agree to the last digit or one ulp.

## The checker

- **Running forms:** F-58's count command (`check.sh`) gives 0 sites in vocabulary, data and model for all three. `FORTRESS_LIBRARY=one fortress typecheck` accepts each model and vocabulary. It cannot reach `DataC5`: it stops at R-1172 in `File`'s api.
- **Planted errors:** 9 in the flat copy, 6 in the split and 5 in the hybrid. Every one was reported at its line, with sized types such as `Array3[\RR64,0,nb nHead,0,blockSize,0,headDim\]`.
- **Short forms by the count:**
  - hybrid: 7 sites (the two varargs gaps, R-1340, and `train`);
  - split: 4;
  - flat: 6 on its first count, run before I repaired an error of my own in its vocabulary's api.
- **Warning about the count command:** it reported a short form's model nearly clean while leaving `Gpt` unchecked, because an untyped field stops the object (R-837). Only `fortress typecheck` shows the refusal: 'Must provide type for initializer'.

## Static arguments that walk forced

None. Walk ran all three short forms as written. In the short forms, every static argument stands where no argument fixes it:
- `Gpt[\16,16,4,4,27\]`, `loadCorpus[\blockSize\]`, `mat[\…\]`, `load[\…\]`;
- the shapes in the view chain, `heads[\…\]` and `unheads[\…\]`;
- the witnesses `N[\vocabSize\]` and `N[\blockSize\]`;
- `flat[\np\]` and `tabulatedVector[\ZZ32,1\]`.

The running forms write three more, `rows(sm[\blockSize\], …)`, `rows(sm[\vocabSize\], …)` and `rows(sm_b[\blockSize\], …)`. The checker forces these (R-1339); walk does not need them.

## The gaps, sorted by the text they cost (summed over the variants where each occurs)

1. **R-1342, new (library): the library's arrays lose their size, and it lacks the element-by-element algebra the model uses.**
   - Short form: the model's operators with no vocabulary behind them.
   - Refusal (checker): 'Right-hand side has type Array[\RR64,ZZ32\], but declared type is Vector[\RR64,3\]'.
   - Longer form: the vocabulary's per-rank `each`, `/`, `×`, `+`, `-`, `SQRT`, `exp`, `log`, `>` and `MAX`.
   - Cost: 1,187 (.fss) + 915 (.fsi) in flat and hybrid, 1,628 + 1,219 in split; about 7,050 in all.
   - Variants: all three.
2. **R-1181 and R-13 (both paths): an import alias binds nothing.** This costs the quick checks only, not the model.
   - Short form: `import MicroGptC5.{ adam => adam5 }`.
   - Refusal (walk): 'undefined variable [adam5{…}]'.
   - Longer form: the `AdamC4` shim, 716 characters, one copy per variant; 2,148 in all.
   - Variants: all three.
3. **R-837 (checker): an object's field needs a type, 'Must provide type for initializer'.**
   - Cost: flat 57, split 277, hybrid 437; 771 in all.
   - Variants: all three.
4. **R-1343, new (library, on walk and compiled): `strToFloat` takes an exponent's characters for digits.**
   - `strToFloat("4.760494799422893E-5")` gives 4.760494799422895.
   - Longer form: the loader's `num` splits the exponent off itself, about 180 characters.
   - Variants: all three.
5. **R-405 (checker): an untyped parameter of a local function, 'Missing parameter type for m'.**
   - Short form: `h(m) = …; u(t) = …`.
   - Longer form: both parameters typed, 91 characters each.
   - Variants: all three; 273 in all.
6. **R-1339, new (specification rule, checker): a generic function passed as an argument gets no static arguments when the other argument is a generic call.**
   - Short form: `rows(sm, x4 lm^T)`.
   - Refusal: 'Could not check call to function rows … not applicable to (Vector[\RR64,s\]->Vector[\RR64,s\], …)'.
   - Longer form: `rows(sm[\vocabSize\], …)`, 39 characters per variant.
   - Variants: all three; 117 in all.
7. **R-1341, new (checker): an exported varargs function that leaves out its return type matches no api declaration.**
   - When it is generic, its varargs parameter is also reported 'not found' in its body.
   - Longer form: `: Vector[\RR64,s\]` on `load` and `flat`, 36 per variant.
   - Variants: flat and hybrid; 72 in all.
8. **A rule of the language, not a defect: no shadowing** (`basic/declarations.tex:533`; R-147).
   - The hybrid needs a separate `Adam` object, about 67 characters.
   - In split, `t` became `n`, at no cost.
   - Variants: split and hybrid.
9. **R-1340, new (checker, cause not found): `DataC5`'s helper `lines(path)` is typed Any under the count.**
   - Longer form: `: List[\String\]`, 16 characters per variant.
   - The same helper checks in every isolated probe I wrote (`probes/C5ListFileReturn.fss`, `probes/C5LinesApi.fss`).
   - Variants: all three; 48 in all.
10. **R-1174 (checker): `tokm[d, 1 + j] :=` on an unsized array is refused.**
    - Longer form: `tokm.put((d, 1 + j), …)`, 4 characters per variant.
    - Variants: all three; 12 in all.
11. **R-1172 (library api): `File`'s api error stops `fortress typecheck` on `DataC5`.** It costs no text. Variants: all three.

## The three choices that most changed the flat model's length

1. **The `view`/`after` chain, with each shape written at its call.** It replaces C4's layout table, which is about 900 characters of C4's model. The alternatives were C4's index table, whose shapes are known only at run time, or the probe's static offsets `viewS[\r,c,off\]` or `viewAt(p, off, N[\r\], N[\c\])`.
2. **Types left to inference.** The bindings and the return types declare no type, and the hyperparameters are the static parameters of one generic object, written once at the call that makes it. The alternative was the probe's typed bindings and views: its model is 1,600 characters of code longer than C5's flat short form.
3. **A vocabulary of copies built by tabulation, and the library's number parser.** The copies (`mat`, `each`, `tabulatedArray3`, `stack`, a full `diag` matrix) replace C4's zero-copy view objects: the row, plane, heads and transpose views and `Diag`'s own product. `strToFloat` replaces C4's `parseFloat`. The vocabulary fell from 11,906 to 6,193 characters and the data from 4,788 to 2,226. The alternative was Hsu's views, "made when needed, never stored", and C4's own parser.

## Decisions

- One generic object `Gpt` with the five sizes, as in the probe. In the flat variant, Adam is a top-level function generic in `np`.
- The batch size is static (`nb`), inferred from the type of the batch's keys.
- `bosId` is derived as `vocabSize - 1`, as in Karpathy's tokenizer.
- `heads` and `unheads` take an unsized parameter, so a call writes only the result's sizes: Fortress takes no partial list of static arguments.
- The split variant's quick check runs on C5's own loaded weights; setting its `Param` fields to C4's would have needed them in the api. The hybrid's quick check sets the store to C4's weights.

No decision of the curator's covers these.

## For FACTS

**C5's three variants run and check at their sizes.** Each running form runs under walk with C4's values and checks with 0 sites under F-58's command and under `fortress typecheck` with `FORTRESS_LIBRARY=one`.
- **Values:** C4's within 1e-12. The flat and hybrid variants match at 0.0 on the same inputs; the split variant within 1e-16.
- **Sizes:** every array is sized, and the hyperparameters are written once.
- **Walk:** it needed no static argument beyond those that no argument fixes.
- **Limits:**
  - The corpus's document count stays a value.
  - Relations between sizes are checked at run time.
  - The compiled run is not tried: its walls are R-1172, R-1173 and R-1054.
- **Evidence:** at code equal to `690f0eaa69`, `quick.sh` and `check.sh`, plus planted errors. Measured once. No test checks it.

## Rules for the skills

- The count command reads an object with an untyped field as clean. Also run `FORTRESS_LIBRARY=one bin/fortress typecheck <component>.fss` (about 4 s), and plant an error to confirm the body is read.
- An import alias binds nothing, so a program that compares two components exporting the same names needs a shim component that renames one side.

## Questions for the curator (decisions not taken)

- Which variant goes forward. On the numbers above, the hybrid wins in short form, flat or split in running form.
- R-1339: should the inference rule instantiate the enclosing declaration from the types of the arguments that it types again? That would let `rows(sm, x4 lm^T)` check (an extension of P-51).
- Does dropping `bosId` as a hyperparameter stand?
