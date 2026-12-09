<!-- C5 with Fable, 2026-12-08: the report of a Fable worker that studied Fortress's specification, library and the team's own numeric programs for the principles of a canonical form, and wrote on C5 a shorter microGPT in two forms on a library candidate: the principles with their sources, the model text, the measurements against C4 and C5, the checks, the gaps sorted by the text they cost, the draft rows, the departures from decisions on record, and the questions for the curator. -->

# C5 with Fable: report

**Changed after this report** (`fast-2026-12-08.md`, the same day): the heads are block-diagonal matrices, so the attention does C4's work; the quick check, `check/MicroGptQuick.fss`, is 7 checks in the shape of C4's, and the 14 checks beside C4 are `check/MicroGptAgainstC4.fss`. The sizes, the text of the attention and the check that this report gives are those of `7a1128872f`.

**In short.**

- **What is here.** One microGPT, in `explorations/run-c5/fable/`, in two forms. The short form (`short/`) is the text that the language should allow. The running form (`src/`) is what walk runs and the compiled checker accepts against the one library. Both stand on one library candidate, `lib/ArrayAlgebra`.
- **Size.** The model is 2,811 characters of code in the short form and 2,969 in the running form. C5's shortest models are 3,714 (hybrid, short) and 4,061 (flat, running); C4's is 4,368. All six files are 10,887 and 11,167 characters, against C5's 13,478 and 13,905 and C4's 21,074.
- **Values.** The running form passes the quick check against C4 under walk, 14 of 14: both losses differ from C4's by 0.0, the gradients by at most 5.6e-17, Adam's state by at most 8.4e-17. Its five training losses are C5's, digit for digit.
- **Checker.** The running form has 0 error sites under F-58's count command, in the candidate, the data and the model. `fortress typecheck` with `FORTRESS_LIBRARY=one` accepts the candidate and the model, and reports planted errors at their lines.
- **What changed in the text of the mathematics.** The heads are rows, so rank 3 is gone. An embedding is a product by a selection, `tok wte + pos wpe`. The element-by-element product is `⊙`, since the specification gives `×` to the cross product. The sizes are single letters, written once. Adam updates its vectors where they are.
- **The largest gaps** between the two forms: the vector type `RR64^s` (188 characters, R-24 and draft row D1), an untyped parameter of a local function (42, R-405), an exported varargs function's return type (16, R-1341).
- **Where it is.** Branch `c5-fable-2026-12-08`, cut from `origin/main` `3517ee6950`, in a worktree seeded from `/home/user/fortress-base39`. No file of the original tree is edited.

## 1. The principles

Each principle has its source, and what it gives the model. "Probe" names a run of mine on both paths at code equal to `690f0eaa69`.

1. **The text of a program is Unicode mathematics, and ASCII is a way to type it.**
   - Source: "Fortress programs are subject to ASCII conversion ... IDEs that support Unicode may apply ASCII conversion immediately, saving programs as converted Unicode character sequences" (`Specification/appendices/ascii-to-unicode.tex:35-40`); "identifiers ... are not restricted to ASCII" (`preliminaries/intro/nutshell.tex:61`).
   - The parser reads both spellings: `⟦ ⟧` for `[\ \]` (`parser/Symbol.rats:233`, `:240`), `←` (`:200`), `≤` (`:217`), `∧` (`:224`), `·` (`:227`), `⇒` (`:237`), `√` for `SQRT` (`parser/Literal.rats:406`). `ProjectFortress/tests/operatorSynonym.fss` asserts that the two spellings are one operator. The revival's library already writes `⇒` (`Library/FortressLibrary.fss:4892`).
   - Probe: walk and the checker accept `⟦nat s⟧`, the names `ε`, `η0`, `β1` and `θ`, and `·`, `√`, `∑`, `⊙`, `÷`, `≤`, `∧`, `←`, `⇒`.
   - Limits, measured: `ℝ64` 'is undefined' (the conversion of the word `RR64` is not built); `β₁` is a syntax error (a subscript digit is no identifier character); the transpose stays `^T`, the parser's own token (`Symbol.rats:105`).
   - In the model: every static bracket, every operator and the hyperparameters' names.

2. **Juxtaposition is the product, and it applies a function.**
   - Source: `basic/operators/juxtameaning.tex:20-25`; "multiplication is represented through juxtaposition" (`preliminaries/overview.tex:460`); "Multiplication of a vector or matrix by a scalar is done with juxtaposition, as is multiplication of a vector by a matrix" (`basic/operators/opr-overview.tex:143-144`).
   - The team wrote it so: `q = A p` and `l l.t()` (`ProjectFortress/demos/conjGrad.fss:89`, `:38`), `println(l u)` (`demos/lutx.fss:104`).
   - In the model: `x1 wq^T`, `dQ wq + dK wk + dV wv`, `log pick(p, tgt)`, `signum mr`, and the sizes `2 V d + n d + 12 d d`.

3. **An operator stands where the mathematics has one, and it is declared as the library declares its own.**
   - Source: the transpose `^T`, the dot product `·`, a vector or matrix divided by a scalar `/`, the size `|x|` and the norm `‖x‖` (`opr-overview.tex:52-57`, `:89-91`, `:143-147`); the eight forms of an operator declaration (`advanced/operator-definitions.tex`).
   - `×` between vectors is the cross product (`opr-overview.tex:145`). So the element-by-element product takes the sign that the literature gives it, `⊙`. C4 and C5 write `×`, as APL does.
   - How the library declares one: a functional method where both operands have the trait's type, `opr +(self, v: Vector[\T,s0\])` (`Library/FortressLibrary.fss:2804`); a top-level generic function that calls a dotted method where the types are mixed, `opr juxtaposition(me: Matrix..., other: Matrix...) = me.mul[\p\](other)` (`:3282-3284`). The dispatch paper gives the reason: functional methods were introduced for `Vector` and `Matrix` (`Papers/Dispatch/body.tick:495-562`).
   - In the model: `⊙`, `^T`, `/`, `·`, `√`; in the candidate, each declared in one of those two ways.

4. **Precedence follows tradition and whitespace; where tradition gives none, parentheses.**
   - Source: `basic/operators/precedence.tex:53-75`, `:118`, `:181-186`. Juxtaposition binds tighter than a loose `/`; a circled operator does not mix with a plain one.
   - Three rules cost the model text, each shown by a probe: a reduction is no operand, so `z - (BIG MAX z)` and `e / (∑ e)` (without the parentheses, 'Syntax Error'); a tight `/` takes no prefix operator after it, so `(q k^T) / √c` ('Misuse of /'); a call is not subscripted, so `t = f(x); t[i]` (`juxtameaning.tex:158-160`; walk 'the argument should not be immediately followed by a non-expression element').
   - In the model: `dX4 f2 ⊙ signum mr` needs no parentheses, where C4 wrote `(dX4 f2) × (m0 > 0.0)`.

5. **A size is a static parameter: in the types, written once at a call, inferred everywhere after.**
   - Source: "A call ... need not write its static arguments, and most calls do not"; a `nat` parameter that a parameter's type mentions "is fixed by the argument at that position" (`basic/inference.tex:17-18`, `:66-74`). The library's `Vector[\T,s0\]` and `Matrix[\T,s0,s1\]` (`Library/FortressLibrary.fsi:1784`, `:1903`).
   - Sizes are computed in static arguments and read as values: `array1[\RR64, (imax jmax kmax) + (2 jmax imax)\]()` (`demos/BiCGSTAB.fss:127`), `opr |self| : ZZ32 = s0 s1` (`FortressLibrary.fss:2942`).
   - The team wrote the sizes at one call: `mkMatrix[\16\]()` (`conjGrad.fss:105`), `testrun[\16,16,16\]()` (`demos/BiCGSTAB2.fss:62`).
   - In the model: `Gpt⟦16,16,4,4,27⟧()` is the only place that writes a number for a size. No line of the forward or the backward pass names a size. `(x·x)/s` and `√c` read a size as a value.

6. **A type is written where it says something.**
   - Source: "types are not specified for all fields, nor for all method parameters and return values. Instead, wherever possible, type inference is used" (`nutshell.tex:76-83`). "As in mathematical notation, a vector of length n with element type T is written T^n" (`overview.tex:943-945`); `T[n,m]` and `T^(n⨯m)` (`basic/expressions/aggregate.tex:134-137`, `:155-170`). The team wrote `RR64[n,n]` (`conjGrad.fss:16`, `lutx.fss:108`), and left parameter types out altogether (`demos/npbft.fss:60`, `BiCGSTAB.fss:200`).
   - In the model: parameters carry sized types, as the curator asked; bindings, fields and return types carry none in the short form.

7. **A tuple binds several values at once, and its parts are evaluated in parallel.**
   - Source: `overview.tex:611-620`; loops are parallel by default (`overview.tex:639`), and `seq` asks for order.
   - In the model: `(q, k, v) = (h(x1 wq^T), h(x1 wk^T), h(x1 wv^T))`; `for t ← seq(1:5)`.

8. **A reduction or a comprehension is the notation for a sum, a maximum, a collection.**
   - Source: `∑ a` is `∑[x ← a] x`, and "every aggregate expression is a generator" (`basic/expressions/reductions.tex:112-116`, `:150-154`); `basic/expressions/comprehensions.tex`.
   - In the model and the data: `∑ vm`, `BIG MAX z`, `⟨ l | l ← seq(...) ⟩`.

9. **A new kind of matrix is an object below `Matrix` that gives its elements and, where it has one, its own product.**
   - Source: the team's `Lower` and `Upper` (`lutx.fss:32-56`); the library's `TransposedMatrix` (`FortressLibrary.fss:3221`); the library's product calls `me.mul`, so a subtype's `mul` runs (`:3282-3284`). P-88 keeps the diagonal so.
   - In the candidate: `Diag`, `Select` and `Window`.

10. **Subscripting belongs to the type that is subscripted.**
    - Source: `advanced/subscripting.tex`, "Subscripting Operator Method Declarations".
    - In the data: `docs[b]` is the batch of the documents `b`.

11. **A function has one name at every type it applies to.**
    - Source: "Calls to overloaded functions are resolved based on the runtime types of the arguments" (`overview.tex:560-563`). The library's `exp` is of a number (`FortressLibrary.fsi:376`).
    - In the candidate: `exp`, `log`, `√` and `signum` of a vector or a matrix beside those of a number.

12. **State is updated where it is, with `:=`.**
    - Source: `A[j,k] /= A[k,k]` and `A[i,j] -= A[i,k] A[k,j]` (`lutx.fss:79`, `:82`); `z += alpha p` (`conjGrad.fss:91`); `x := x + alp p + c3 e` (`BiCGSTAB2.fss:233`).
    - In the model: Adam's three lines.

13. **Text is juxtaposed too.**
    - Source: the String rule of `juxtameaning.tex`; `println "Calculating FT..."` (`npbft.fss:127`).
    - In the model: `println "step " t " loss " loss`.

## 2. Layout of `explorations/run-c5/fable/`

- `lib/ArrayAlgebra.fss`, `.fsi`: the library candidate (P-27), one form.
- `src/`: the running form, `MicroGpt` (the model) and `MicroGptData` (the loader and the corpus), each `.fss` and `.fsi`.
- `short/`: the short form of the same four files.
- `check/MicroGptQuick.fss`: the quick check against C4 and the goldens, C5's check with this form's names.
- `walk.sh <tree> <form folder> [<program>]`: lays the candidate, a form, the check, C4's files and C5's `AdamC4` shim side by side and runs `MicroGptQuick` or `MicroGpt` under walk.
- `check.sh <tree> <form folder>`: F-58's count command over the candidate, the data and the model, then the distinct sites.
- `expand.py <short folder> <out folder>`: writes out the two notations of the short form that walk refuses, so that walk runs the rest as it stands.
- `count.py FILE...`: lines and characters, whole and of code. It gives C5's and C4's published numbers exactly.
- `probes/`: one program for each gap that the ledger does not hold, or holds by reading only.

## 3. The model text (running form: `src/MicroGpt.fss`, after the header and the imports)

```
(ε, η0, β1, β2, εA, steps) = (10.0^(-5), 0.01, 0.85, 0.99, 10.0^(-8), 1000.0)
(corpusPath, weightsDir) = ("../../apl/reference/dzaima/docs.txt", "../../apl/reference/dzaima/w")

(* the norm of a row and the softmax; then the adjoint of each, dy ↦ Jᵀ dy, at the input x or the output p *)
rmsn⟦nat s⟧(x: Vector⟦RR64,s⟧) = x / √(ε + (x·x)/s)
sm⟦nat s⟧(z: Vector⟦RR64,s⟧) = do e = exp(z - (BIG MAX z)); e / (∑ e) end
rmsn'⟦nat s⟧(dy: Vector⟦RR64,s⟧, x: Vector⟦RR64,s⟧) = do r = √(ε + (x·x)/s); y = x/r; (dy - y ((y·dy)/s))/r end
sm'⟦nat s⟧(dy: Vector⟦RR64,s⟧, p: Vector⟦RR64,s⟧) = p ⊙ (dy - p·dy)

object Gpt⟦nat d, nat n, nat H, nat c, nat V⟧()
    docs: Corpus⟦n,V⟧ = corpus⟦n,V⟧(corpusPath)
    (* the weights: one vector, the nine matrices row by row in this order *)
    θ0() = load⟦2 V d + n d + 12 d d⟧(weightsDir, "wte", "wpe", "lm_head", "attn_wq", "attn_wk", "attn_wv", "attn_wo", "mlp_fc1", "mlp_fc2")

    (* the loss of the documents b at the weights θ, and its gradient, laid out as θ is *)
    step⟦nat B, nat s⟧(θ: Vector⟦RR64,s⟧, b: Vector⟦ZZ32,B⟧) = do
        (* a row per document and position: tok, pos and tgt select its token, its position and its next token *)
        (tok, pos, tgt, vm) = docs[b]; nv = ∑ vm
        wte = window⟦V,d⟧(θ); wpe = wte.next⟦n,d⟧(); lm = wpe.next⟦V,d⟧()
        wq = lm.next⟦d,d⟧(); wk = wq.next⟦d,d⟧(); wv = wk.next⟦d,d⟧(); wo = wv.next⟦d,d⟧()
        f1 = wo.next⟦4 d,d⟧(); f2 = f1.next⟦d,4 d⟧()
        (* the heads: a row of d is H rows of c, and back; a row attends to the
           rows of its own head and document, itself and the earlier ones *)
        h(m: Matrix⟦RR64,B n,d⟧) = reshape⟦B n H,c⟧(m); u(m: Matrix⟦RR64,B n H,c⟧) = reshape⟦B n,d⟧(m)
        mask = tabulatedMatrix⟦RR64,B n H,B n H⟧(fn (i, j) ⇒
            if (j ≤ i) ∧ ((i - j) MOD H = 0) ∧ (i ÷ (n H) = j ÷ (n H)) then 0.0 else -(10.0^10) end)
        (* forward *)
        x = tok wte + pos wpe; xp = rows(rmsn, x); x1 = rows(rmsn, xp)
        (q, k, v) = (h(x1 wq^T), h(x1 wk^T), h(x1 wv^T))
        a = rows(sm, mask + (q k^T) / √c); hc = u(a v)
        x2 = xp + hc wo^T; x3 = rows(rmsn, x2); m0 = x3 f1^T; mr = 0 MAX m0; x4 = x2 + mr f2^T
        p = rows(sm⟦V⟧, x4 lm^T); loss = -(vm · log pick(p, tgt))/nv
        (* backward: a line for each forward line, from the last to the first *)
        dL = diag(vm/nv) (p - tgt); gLM = dL^T x4; dX4 = dL lm
        gF2 = dX4^T mr; dM0 = dX4 f2 ⊙ signum mr; gF1 = dM0^T x3; dX3 = dM0 f1
        dX2 = dX4 + rows(rmsn', dX3, x2); gWO = dX2^T hc; dh = h(dX2 wo)
        dS = rows(sm', dh v^T, a) / √c; (dQ, dK, dV) = (u(dS k), u(dS^T q), u(a^T dh))
        (gWQ, gWK, gWV) = (dQ^T x1, dK^T x1, dV^T x1); dX1 = dQ wq + dK wk + dV wv
        dXp = dX2 + rows(rmsn', dX1, xp); dX = rows(rmsn', dXp, x)
        (loss, flat⟦s⟧(tok^T dX, pos^T dX, gLM, gWQ, gWK, gWV, gWO, gF1, gF2))
      end

    train() = do
        θ = θ0(); (m, v) = (0 θ, 0 θ)
        println "microgpt | params " |θ| " | corpus " |docs| " x " (n + 1) " | batch 1, 5 steps"
        for t ← seq(1:5) do
            (loss, g) = step(θ, vector⟦ZZ32,1⟧((t - 1) MOD |docs|))
            adam(θ, m, v, g, t)
            println "step " t " loss " loss
        end
      end
end

(* Adam's step t, from 1: the moments m and v, then the weights θ, each updated where it is *)
adam⟦nat s⟧(θ: Vector⟦RR64,s⟧, m: Vector⟦RR64,s⟧, v: Vector⟦RR64,s⟧, g: Vector⟦RR64,s⟧, t: ZZ32) = do
    m[:] := β1 m + (1 - β1) g; v[:] := β2 v + (1 - β2) (g ⊙ g)
    θ[:] := θ - η(t) (m/(1 - β1^t)) / (√(v/(1 - β2^t)) + εA)
  end
η(t: ZZ32) = η0 (1 - (t - 1)/steps)

run() = Gpt⟦16,16,4,4,27⟧().train()
```

The sizes: `d` the width of a row, `n` the positions of a document, `H` the heads and `c` the width of each, `V` the tokens, `B` the documents of a batch, `s` the number of weights.

### How the short form differs (`short/`)

Seven differences, each a gap of section 6:

| the short form writes | the running form writes | where |
|---|---|---|
| `x: RR64^s`, `b: ZZ32^B`, `RR64^(2 V d + n d + 12 d d)` | `Vector⟦RR64,s⟧`, `Vector⟦ZZ32,B⟧`, `Vector⟦RR64,2 V d + n d + 12 d d⟧` | 12 types in the model, 8 in its api, 1 in the data, 3 in its api |
| `docs = corpus⟦n,V⟧(corpusPath)` | `docs: Corpus⟦n,V⟧ = corpus⟦n,V⟧(corpusPath)` | `Gpt`'s field |
| `h(m) = reshape⟦B n H,c⟧(m); u(m) = reshape⟦B n,d⟧(m)` | `h(m: Matrix⟦RR64,B n,d⟧) = ...; u(m: Matrix⟦RR64,B n H,c⟧) = ...` | `step` |
| `p = rows(sm, x4 lm^T)` | `p = rows(sm⟦V⟧, x4 lm^T)` | `step` |
| `θ[:] -= η(t) (m/(1 - β1^t)) / (...)` | `θ[:] := θ - η(t) (m/(1 - β1^t)) / (...)` | `adam` |
| `load⟦nat s⟧(dir: String, names: String...) = do` | `...: Vector⟦RR64,s⟧ = do` | the data |
| `lines(path: String) = ⟨ ... ⟩` | `lines(path: String): List⟦String⟧ = ⟨ ... ⟩` | the data |

Walk refuses the first and the fifth. `expand.py` writes those two out and nothing else, and walk runs the result: the same 14 of 14 and the same five losses. `fortress parse` answers `Ok` for each of the four short files.

### What changed against C4 and C5, line by line

- **The heads are rows.** C4 and C5 split a matrix of `B n` by `d` into `B H` planes of `n` by `c`, and need a rank-3 product, transpose, sum, quotient and two row lifts. Here `h` reshapes it to `B n H` rows of `c`: row `(document, position, head)`. Attention is then one product of matrices, `q k^T`, and the mask keeps a row to its own head (`(i - j) MOD H = 0`), its own document (`i ÷ (n H) = j ÷ (n H)`) and the past (`j ≤ i`). Every masked entry is exactly 0 after the softmax, so the values are the planes' values. The whole rank-3 vocabulary goes: ten declarations, 1,696 characters of C5's `ArraysC5.fss` and 908 of its api, for one `reshape`; and so does the type `Array3[\RR64,0,nb nHead,0,blockSize,0,headDim\]` in the model. The cost in run time is in section 7.
- **An embedding is a product by a selection.** `tok`, `pos` and `tgt` are `Select` matrices: row `i` is row `k[i]` of the identity. Forward, `x = tok wte + pos wpe`; backward, `tok^T dX` and `pos^T dX`; the loss's gradient, `p - tgt`. C4 and C5 write `gather(wte, ids)`, `onehot(ids, N[\vocabSize\])` and `onehot(tg, ...)`, with a size witness at each `onehot`. A `Select` has its own product, the gather, as the diagonal has its own (P-88).
- **`⊙` for the element-by-element product**, where C4 and C5 write `×` (principle 3).
- **`signum mr` for the derivative of the rectifier**, where C4 and C5 write `(m0 > 0.0)`, a comparison that answers an array of 0 and 1. That is APL's comparison, not Fortress's, whose `>` answers a `Boolean`. `mr` is `0 MAX m0`, so its sign is 1 where `m0 > 0` and 0 elsewhere.
- **The sizes are single letters**, `d`, `n`, `H`, `c`, `V`, as the library names its own (`nat n, nat m, nat p`). C5 keeps Karpathy's names, `nEmbd` to `vocabSize`; here they would stand 67 times.
- **The layout is a chain of windows**, `wte = window⟦V,d⟧(θ); wpe = wte.next⟦n,d⟧()`. C5's `view`/`after` chain needs a second trait, `Cut`, for the predecessor of any shape; `next` is a method of the window, so the trait goes.
- **Adam updates `m`, `v` and `θ` where they are**, and computes its own learning rate from `t`. C4's and C5's flat Adam returns three new vectors, and the loop declares `(p, m, v): Vector[\RR64,np\]... :=` to hold them.
- **`docs[b]` gives the batch**: the three selections and the validity. C5 calls `corpus.tokens(b, 0)`, `corpus.tokens(b, 1)`, `corpus.valid(b)` and `corpus.positions(b)`.
- **The two adjoints take their arguments in one order**, `rmsn'(dy, x)` and `sm'(dy, p)`. C4's are `rmsn_b(dy, x)` and `sm_b(p, dy)`.
- **The loop prints no time.** Walk's speed is no judgement (P-29).

## 4. Measurements

"Code" means comments and blank lines removed; a Unicode character counts as one. Each cell of the first block is lines/characters. `count.py` gives every number, C4's and C5's among them, and its numbers for C4 and C5 are those of C5's report. "Vocabulary" is C4's `FlatArrays`, C5's `ArraysC5` and this form's library candidate, `ArrayAlgebra`.

| form | model .fss | model .fsi | vocabulary .fss | vocabulary .fsi | data .fss | data .fsi | model + vocabulary .fss | all six files |
|---|---|---|---|---|---|---|---|---|
| Fable short, whole | 76/4182 | 13/644 | 84/5114 | 61/3623 | 46/2128 | 17/728 | 9296 | 16419 |
| Fable running, whole | 76/4340 | 13/706 | 84/5114 | 61/3623 | 46/2166 | 17/750 | 9454 | 16699 |
| **code:** C4 | 4368 | 469 | 9227 | 2907 | 3404 | 699 | 13595 | 21074 |
| code: C5 flat, short / running | 3874 / 4061 | 516 | 4712 / 4730 | 2748 | 1554 / 1592 | 459 | 8586 / 8791 | 13863 / 14106 |
| code: C5 split, short / running | 4210 / 4617 | 292 | 4305 | 2684 | 1536 / 1556 | 451 | 8515 / 8922 | 13478 / 13905 |
| code: C5 hybrid, short / running | 3714 / 4281 | 269 | 4733 / 4751 | 2769 | 1554 / 1592 | 459 | 8447 / 9032 | 13498 / 14121 |
| **code: Fable, short / running** | **2811 / 2969** | 237 / 299 | 4044 | 2146 | 1325 / 1363 | 324 / 346 | **6855 / 7013** | **10887 / 11167** |

- **The model.** The short form is 24% shorter than C5's shortest short model (3,714) and 36% shorter than C4's. The running form is 27% shorter than C5's shortest running model (4,061).
- **All six files.** 19% and 20% below C5's shortest (13,478 and 13,905), and 48% and 47% below C4.
- **The two forms are 280 characters apart**: 158 in the model, 62 in its api, 38 in the data, 22 in its api. C5's forms are 243 (flat), 427 (split) and 623 (hybrid) apart.
- **The candidate by part**, `.fss` + `.fsi`: what the specification names (the matrix of a function, `^T`, `/` by a scalar) 424 + 334; element by element 1,201 + 829; matrices that are read and not stored (`ReadOnly`, `Diag`, `Select`, `Window`) 1,343 + 543; rearrangement (`reshape`, `flat`) 436 + 128; the row lift 597 + 295.

## 5. The checks

Under walk with `FORTRESS_THREADS=1` unless a line says otherwise, each from an empty private cache, at the code of this branch on a build of `690f0eaa69`. The tolerances are C4's own, 1e-12, and 1e-15 for the loader, as C5's check has them.

- **Quick check, running form** (`walk.sh <tree> src`): 14 of 14.

      step 1 loss 3.365966947584851 vs C4's 3.365966947584851: diff 0.0 PASS
      step 1: max |gradient - C4's| over 4192: diff 2.7755575615628914E-17 PASS
      step 1: zero gradient entries - 464: diff 0.0 PASS
      Adam: max |θ - C4's p| over 4192: diff 8.326672684688674E-17 PASS
      step 2: max |gradient - C4's| over 4192: diff 5.551115123125783E-17 PASS

  The gradient is no longer C4's bit for bit, as C5's flat variant's is: the masked entries add exact zeros to each sum, and the sums associate differently. Against the goldens the differences are C5's own: gradient 1.1e-16, weights after Adam 1.9e-16, second loss 4.4e-16.
- **Quick check at four threads**, once (`FORTRESS_THREADS=4 walk.sh <tree> src`): 14 of 14, the same differences. One passing run does not prove that there is no race.
- **Five training steps, running form** (`walk.sh <tree> src MicroGpt`): 3.365966947584851, 3.4242727838717717, 3.177802125458052, 3.0663556842241975, 3.2208830897506235. These are the five losses of C5's report, to the last digit.
- **The short form** (`expand.py short <out>`, then `walk.sh <tree> <out>` twice): the same 14 of 14 and the same five losses. `fortress parse` answers `Ok` for each short file as written.
- **F-58's count command, running form** (`check.sh <tree> src`): `ArrayAlgebra` 0, `MicroGptData` 0, `MicroGpt` 0, total 0 sites.
- **`FORTRESS_LIBRARY=one bin/fortress typecheck`**: accepts `ArrayAlgebra.fss` and `MicroGpt.fss`. It cannot reach `MicroGptData.fss`: it stops in `File`'s api (R-1172), as for C5.
- **Planted errors.** The bodies are read:
  - In the model, eight planted errors, each alone, are each reported at its line: `sm'` (22:53), the forward lines (42:13, 45:88), the backward lines (48:58, 50:66), the result (30:64 and 54:10), `train` (62:13), `adam` (71:17). Planted together, the checker reports one for each body: `sm'`, `step`, `train`, `adam`, and `run` after `train`.
  - A ninth, `x / √(ε + x/s)` in `rmsn`, is refused with the message of draft row D2 and no line of the model.
  - In the candidate, `d[i] m[i]` in `Diag`'s product is reported at 39:100.
  - In the data, under the count: five planted errors. Planted together, four are reported at their lines, in `num` (16:78), `load` (24:48), `token` (36:57) and `corpus` (45:38). The fifth, a selection of the wrong width in the batch, is reported when planted alone: 'Function body has type (... Select[\B n,V\] ...), but declared return type is (... Select[\B n,n\] ...)' (40:39).
- **The count on the short form** (expanded): 4 sites. Three are in the data (R-1341 twice, R-1340). One is in the model, 'The return type for train could not be inferred': the count leaves `Gpt` unchecked after the untyped field, as C5's report warns (R-837). `fortress typecheck` gives the model's refusals one at a time: R-837, then R-405, then R-1339.

## 6. The gaps, sorted by the text they cost

### Between the short form and the running form

1. **R-24, and draft row D1: the vector type `T^n`.** 188 characters: 96 in the model, 62 in its api, 8 in the data, 22 in its api.
   - Short form: `rmsn⟦nat s⟧(x: RR64^s)`, `step⟦nat B, nat s⟧(θ: RR64^s, b: ZZ32^B)`.
   - Refusal, checker: 'Desugaring MatrixType at .../FableVectorType.fss:10.14 to TraitType is not yet supported.' The checker accepts the matrix type, `RR64^(r⨯c)`, as `Matrix[\RR64,r,c\]` (`probes/FableMatrixType.fss`, rc 0). Only the vector's is not built.
   - Refusal, walk: 'Unification error ... Cannot unify __DefaultVector[\RR64,3\] ... with MatrixType', for both shapes.
   - Longer form: `Vector⟦RR64,s⟧`.
2. **R-405: an untyped parameter of a local function.** 42 characters.
   - Short form: `h(m) = reshape⟦B n H,c⟧(m); u(m) = reshape⟦B n,d⟧(m)`.
   - Refusal, checker: 'Missing parameter type for m' (38:11). Walk runs it.
   - Longer form: `m: Matrix⟦RR64,B n,d⟧` and `m: Matrix⟦RR64,B n H,c⟧`.
3. **R-1341: an exported varargs function that leaves out its return type.** 16 characters.
   - Short form: `load⟦nat s⟧(dir: String, names: String...) = do`.
   - Refusal, checker (the count): 'Component MicroGptData exports API MicroGptData but does not define all declarations ... Missing declarations: {load...}', and "Variable 'names' not found." (21:17). Walk runs it.
   - Longer form: `: Vector⟦RR64,s⟧`.
4. **R-1340: the helper `lines` without its return type.** 14 characters.
   - Short form: `lines(path: String) = ⟨ l | l ← seq(FileReadStream(path).lines()) ⟩`.
   - Refusal, checker (the count): 'Could not check call to function Corpus ... is not applicable to an argument of type List.List[\Any\]' (45:38). Walk runs it.
   - Longer form: `: List⟦String⟧`.
   - The row says "cause not found". This message shows the comprehension typed `List[\Any\]`: its element type takes its bound where no expected type narrows it (P-48). I did not isolate it further.
5. **R-837: an object's field without a type.** 13 characters.
   - Short form: `docs = corpus⟦n,V⟧(corpusPath)`.
   - Refusal, checker: 'Must provide type for initializer List(docs)' (25:5). Walk runs it.
   - Longer form: `docs: Corpus⟦n,V⟧ = ...`. C5's hybrid pays 437 characters here; this form has one field.
6. **R-54: an update through the whole-array subscript.** 4 characters.
   - Short form: `θ[:] -= η(t) (m/(1 - β1^t)) / (√(v/(1 - β2^t)) + εA)`.
   - Refusal, walk: 'Failed to find any matching overload, args = (__SimpleSubArray1[\RR64,0,4192,0,4192\],__DefaultVector[\RR64,4192\])'. `θ[:]` is an `Array1`, a view that is no `Vector`.
   - Refusal, checker: with a plain right-hand side, 'Could not check call to operator - ... (Array1[\RR64,0,s\], Vector[\RR64,s\])' (`probes/FableWholeUpdate.fss`); with this one, the message of draft row D2.
   - Longer form: `θ[:] := θ - ...`.
7. **R-1339: a generic function passed beside an argument that is a generic call.** 3 characters.
   - Short form: `p = rows(sm, x4 lm^T)`.
   - Refusal, checker: 'Could not check call to function rows ... is not applicable to an argument of type (Vector[\RR64,s\]->Vector[\RR64,s\], Matrix[\RR64,B n,V\])' (46:13). Walk runs it.
   - Longer form: `rows(sm⟦V⟧, x4 lm^T)`. C5 pays it at three lifts. Here it is one: `rows(sm, mask + (q k^T) / √c)` checks as written.

### In both forms: text that a fuller library would hold

8. **R-1342, and what the specification names and the library lacks.** 2,788 characters of the candidate: `tabulatedMatrix`, `^T` and `/` by a scalar (424 + 334), and the element-by-element algebra at sized types (1,201 + 829). The library has `tabulatedVector` and no `tabulatedMatrix`; the specification names `^T` and `/` (`opr-overview.tex:89-91`, `:147`), and the library declares neither.
9. **R-798: no read-only matrix trait.** `ReadOnly`, 306 characters with its api's line, which `Diag`, `Select` and `Window` share.
10. **R-54, R-298: a row of a matrix is no `Vector`.** `row`, and the copies in and out of `rows`: 892 characters for the row lift.
11. **R-1343: `strToFloat` reads no exponent.** `num` splits the exponent off itself, as C5's does, about 130 characters.
12. **R-1172: `File`'s api stops `fortress typecheck` on the data.** No text.
13. **R-1181, R-13: an import alias binds nothing.** The quick check uses C5's `AdamC4` shim. Not the model's text.

### Rules of the language that cost text, and are no gaps

- A reduction is no operand: `z - (BIG MAX z)`, `e / (∑ e)`. 4 characters.
- A tight `/` takes no prefix operator after it: `(q k^T) / √c`. 4 spaces.
- No name is shadowed (`basic/declarations.tex:533`): the head's width is `c`, since `k` is the keys' matrix. No cost.

## 7. Where a form trades run-time cost

Speed is no criterion now (P-29). These are the places:

1. **Attention over `B n H` rows.** `q k^T`, `a v`, `dh v^T`, `dS k`, `dS^T q` and `a^T dh` each do `B H` times the multiplications of the `B H` planes' products, and each softmax row is `B H` times as long. At the model's sizes and one document that is 4 times; it grows with the square of the batch.
2. **The mask is built at each step**, `(B n H)²` calls of its function.
3. **`reshape` copies**, eight times a step. A view would read through.
4. **`rows` copies each row in and each result out.** The library's own row, `m[i,:]`, is a view but no `Vector` (R-54).
5. **`tok^T dX` and `pos^T dX` are the library's product through a transposed view**, `V (B n) d` multiplications where adding `B n` rows would do. `tok wte` and `pos wpe` take rows, at no such cost.
6. **A `Window` computes an offset at each read.** It copies nothing.
7. **Every element-by-element operator builds a new array**, as C4's and C5's do.

## 8. Draft rows

Three gaps that the ledger does not hold. Each reproducer ran on both paths at code equal to `690f0eaa69`. None is filed.

| # | claim | status | class | spec citation | reproducer | found by | notes / workaround |
|---|---|---|---|---|---|---|---|
| D1 | the compiled checker refuses the specification's vector type `T^n` as a declared type, 'Desugaring MatrixType ... to TraitType is not yet supported.', where it reads the matrix type `T^(r⨯c)` as `Matrix[\T,r,c\]` | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/expressions/aggregate.tex`, "Array Expressions" | explorations/run-c5/fable/probes/FableVectorType.fss | run-c5 Fable draft | siblings: R-24, R-1077. `compiler/typechecker/TypeNormalizer.java`, `forMatrixTypeOnly`, builds a `TraitType` for two dimensions only. `FORTRESS_LIBRARY=one bin/fortress typecheck`: `FableVectorType` refused at 10.14; `FableMatrixType`, beside it, accepted. Walk refuses both at the call (R-24). The overview: "a vector of length n with element type T is written T^n". Workaround: `Vector[\T,n\]`, 188 characters in C5's Fable form. |
| D2 | the compiled checker reports a refused call inside a generic function as 'I is not in the kind env [s -> KindBinding(s,nat s)]', at a line of `FortressLibrary.fsi` and at no line of the program, and then reports no other error of the component | NEGATIVE-BOUNDED | implementation gap (checker) | silent | explorations/run-c5/fable/probes/FableKindEnv.fss | run-c5 Fable draft | siblings: R-1046, R-822. The probe's `θ[:] -= m / (√v + 1.0)` is refused by R-54; its message is 'FortressLibrary.fsi:2492:10-24: I is not in the kind env ...'. With `θ[:] -= 2.0 g` the checker names the site (`FableWholeUpdate.fss`). Seen too with `T` at `:294:14-16`, and with `I` at `:1784:7-11` for a planted `x / √(ε + x/s)`. Common to the three: the refused call's argument is a call of an overloaded generic operator of the probe's library whose own argument is another. Mechanism not traced. Workaround: replace the statement to read the other errors. |
| D3 | the specification's text puts a subscripting operator method's static parameters "between opr and the left bracket", but its grammar, the parser and the library put them after the left bracket: `opr⟦nat B⟧[b: T]` is a bare `Syntax Error`, and `opr [⟦nat B⟧ b: T]` parses and runs | NEGATIVE-VERIFIED | implementation gap (specification) | `advanced/subscripting.tex`, "Subscripting Operator Method Declarations" | explorations/run-c5/fable/probes/FableSubscriptStatic.fss | run-c5 Fable draft | siblings: R-166. The text: `Specification/advanced/subscripting.tex:21-22`, and `:57-58` for subscripted assignment. The grammar: `advanced/operator-definitions.tex`, `OpMdHeaderFront`, static parameters after the left encloser, as `parser/Parameter.rats`, `OpHeaderFront`, reads them and `Library/FortressLibrary.fsi` writes `opr \|\|[\nat k\] me: ...\|\|`. Walk: 'Syntax Error' at 13:8 of the probe; without that line the probe's assertion holds. `bin/fortress parse` answers rc 1 and no place. |

## 9. Departures from decisions on record

- **P-87.** This draft changes model lines, as its brief asks. One operator of the model became a function call: `(m0 > 0.0)` is now `signum mr`. That is a choice of notation, and no check asked for it. `×` became `⊙`.
- **P-88, its first half.** The candidate declares `+` and `-` between a `Vector` and a number, and `MAX` between a number and a `Matrix`, at sized types, beside the library's scalar-extension block. C5 does the same: the library's block answers the unsized `Array[\T,I\]` (R-1342). The second half is kept: `Diag` has its own `mul` and is never a full matrix.
- **P-9.** C4 is the form into which the APL program's lines expand. With the heads as rows and the selections, this draft's lines are no longer C4's line for line.
- **P-84.** Kept: every array of the model has its sizes in its type. Three parameters of the candidate are unsized, as C5's are: a `Window`'s base, and the arguments of `reshape` and `flat`. Their results are sized.
- **P-29.** Kept: no timing of walk is taken or recorded here.

## 10. Decisions

Each is a choice among alternatives. No decision of the curator covers any of them, except where one is named.

1. **The heads are rows under one mask.** Alternative: C4's and C5's rank-3 planes. Chosen because every line stays a product of two matrices, which the library has, and ten rank-3 declarations go. Evidence: the quick check's values. It trades run-time cost (section 7, item 1). P-88 speaks of the diagonal only.
2. **Selections with their own product.** Alternative: C4's and C5's `gather` and `onehot` functions. Chosen because `x = tok wte + pos wpe` is the formula, the size witnesses go, and it is the team's own idiom (`lutx.fss`, `Lower`) and P-88's.
3. **`⊙` for the product of elements, `/` for the quotient of two vectors' elements.** Alternatives: `×` for the product, as C4 and C5; `⊘` for the quotient. `×` is the cross product in the specification. `/` between two vectors has no other meaning there, and Adam's own formula writes it; `⊘` would need parentheses in that formula, since a circled operator does not mix with a plain one (`precedence.tex:118`).
4. **`signum mr`**, not a comparison that answers 0 and 1 (principle 3).
5. **The loss keeps `pick`.** Alternative: the sum of all elements of the targets `⊙` the logarithms, which needs no `pick` and multiplies 0 by the logarithm of every other probability; a probability that underflows to 0 would make that a NaN.
6. **One vector of weights with windows, a pure `step`, Adam in place.** Alternatives: C5's split and hybrid variants, and its pure flat Adam. Chosen because `step` and `adam` infer the number of weights from their argument, so the sum of the layout is written once; the object has one field to type (R-837); and Adam's `m` and `v` stay out of the scope of the step's `v`, which the rule against shadowing would refuse.
7. **Single letters for the sizes** (section 3).
8. **The batch size stays a static parameter**, `B`, as in C5.
9. **The candidate declares what the model uses, at the ranks it uses**, generic in the element type where the library's own sibling is (`tabulatedMatrix`, `^T`, `⊙`), at `RR64` elsewhere. A version for `Library/` would complete each operator at both ranks.
10. **The corpus keeps its documents as strings** and computes a token when asked. Alternative: C5's padded token matrix, filled at load.
11. **The short form holds two notations that walk refuses** (the types, and `-=` through `[:]`). Alternative: a short form that walk runs as written, as C5's are. Chosen because the specification states both; `expand.py` shows that walk runs the rest.
12. **The two adjoints take `dy` first.**
13. **The loop prints no time** (P-29).

## 11. For the record

**Defects.**

- D1, D2 and D3, measured, in section 8. Each has its probe.
- `bin/fortress parse` of a file with a syntax error prints no message and no place: rc 1, and the one line 'Turn on "-debug interpreter" for Java-level stack trace.' Measured on `probes/FableSubscriptStatic.fss`; walk prints the place. No row holds it; R-191 and R-166 are near.

**Sentences of the specification made false.** None: no file of the specification is edited. D3 is a sentence that its own grammar contradicts.

**For FACTS.**

- **The Fable form of C5 runs under walk with C4's values and checks at its sizes.** The running form (`explorations/run-c5/fable/src`, on `lib/ArrayAlgebra`) passes the quick check against C4, 14 of 14, losses at 0.0 and gradients within 5.6e-17; trains five steps with C5's losses; has 0 sites under F-58's count command; and `fortress typecheck` with `FORTRESS_LIBRARY=one` accepts its model and the candidate. Limits: batch 1 only was run; the compiled run is not tried; one thread, and one run at four. A later worker would otherwise assume that microGPT needs rank-3 arrays: it does not. Evidence: `walk.sh` and `check.sh` of that folder, and planted errors; measured once at this branch on a build of `690f0eaa69`. No test checks it. Detail: sections 3 to 5.
- **microGPT's attention over `B H` planes of `n` rows equals one attention over `B n H` rows under a mask that keeps a row to its own head, its own document and the past.** The losses are equal to the last bit and the gradients within 5.6e-17 on documents 0 and 1. Limit: batch 1. Evidence: the quick check above. Detail: section 3, "What changed".
- **The compiled checker reads `T^(r⨯c)` as `Matrix[\T,r,c\]` and refuses `T^n`; walk refuses both at the call.** Rows R-24 and draft D1. Evidence: `probes/FableMatrixType.fss` and `FableVectorType.fss`.
- **Both paths read the Unicode spellings of the static brackets and the operators, and Greek identifiers.** `⟦ ⟧`, `·`, `√`, `∑`, `⊙`, `÷`, `≤`, `∧`, `←`, `⇒`, and names such as `θ` and `β1`. Limits: `ℝ64` is undefined; a subscript digit is no identifier character; the transpose is `^T`. Without this, a worker writes `[\ \]` and `DOT` and counts 2 to 4 characters more at each. Evidence: this form's files run and check.
- **A subscripting operator method's static parameters follow the left bracket**, `opr [⟦nat B⟧ b: T]` (draft D3).
- **Three rules that a line of mathematics meets.** A reduction is no operand without parentheses; a tight `/` takes no prefix operator after it ('Misuse of /'); a call is not subscripted (`f(x)[i]`: walk 'the argument should not be immediately followed by a non-expression element', the checker 'Item at this location must be an expression, not an operator'). Evidence: probes of this run, read in the error text; sources in principle 4.

**Commands.**

- `explorations/run-c5/fable/count.py FILE...`: lines and characters, whole and of code.
- `explorations/run-c5/fable/walk.sh <tree> <form folder> [MicroGptQuick|MicroGpt]` and `check.sh <tree> <form folder>`: the checks of section 5.
- `explorations/run-c5/fable/expand.py short <out>`: the short form with the two notations that walk refuses written out.
- To check a component that imports others with `fortress typecheck`: copy them into one folder, and run `FORTRESS_LIBRARY=one bin/fortress typecheck X.fss` there.

**Rules for the skills.**

- `fortress typecheck` reports one error for each body, the first. Plant errors one at a time to see each.
- Where the checker prints 'X is not in the kind env' at a line of the library, the error is in the program, and it hides the others (D2). Replace statements until it names a site.
- `fortress parse` gives no place for a syntax error. Run the file under walk to read it.
- In an array literal, whitespace separates elements: `[t + 4]` is three elements, and walk then says 'Missing value: +'. Write `vector⟦ZZ32,1⟧(t + 4)`.

## 12. Questions for the curator (decisions not taken)

1. **Do the heads stay rows?** The form is plain matrix algebra and drops rank 3, and it does `B H` times the work in attention. The alternative keeps C4's planes and their vocabulary.
2. **Does `⊙` replace `×` for the product of elements**, in C4 and the APL program too, since the specification gives `×` to the cross product?
3. **Does the candidate go toward `Library/` (P-27), and which parts?** The plainest are `tabulatedMatrix`, `^T` and `/` by a scalar, which the specification names. `ReadOnly` answers R-798 in the vocabulary, where P-88 wants a library trait.
4. **Is `T^n` to be built on both paths (R-24, D1)?** It is now the largest gap between the two forms, 188 of 280 characters, and the checker already reads the matrix's form.
5. **Do the single letters stand**, or do Karpathy's names come back? In the model and its api they would cost 380 characters.
6. **R-1339**, C5's question, stands: should the rule instantiate the enclosing declaration from the arguments that it types again?
