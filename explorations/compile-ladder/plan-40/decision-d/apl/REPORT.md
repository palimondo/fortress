<!-- Decision D's diff for the APL program, 2026-12-10: explorations/apl/mg/MicroGptApl.fss on the library's sized arrays, its APL text unchanged, its grammar AplMgSyntax, its glue AplMg and its vocabulary FlatArrays2 carrying the sizes, so that it expands into the sized C4 of explorations/compile-ladder/plan-40/decision-d/; the walk check, the compiled checker's sites, the compiled run, and the text sizes. A prototype for climb batch 40's run 2, beside C4's diff; nothing in explorations/apl/mg is changed. -->

# Decision D for the APL program

## In short

- **The APL text is unchanged.** The five APL blocks of `MicroGptApl.fss` are byte for byte today's, L14 and L28 included; the mask's host line `Mk = apl⦇ ... ⦈` moves into the object, its APL text as it is. The grammar, the glue and the vocabulary carry the sizes.
- **The expansion's target is the sized C4** (`../MicroGptFlat.fss` beside this folder): the same object `Gpt[\nat Ne, nat blk, nat Nh, nat Hd, nat vs\]`, the same chain of views, `h` and `u`, `flat[\np\]`, `train` and `adam`. The vocabulary `FlatArrays2` is C4's sized `FlatArrays` under its own name, with the two transposes as functions; `FlatData2` is C4's sized `FlatData` renamed. Rung M's unsized declarations are gone.
- **The grammar changes two templates.** L14's `vw¨⍳9` expands to one call of the host adapter, `(vw)()`, which gives the nine views as a tuple, each at its shape; L28's `⊃,/,¨…` expands to `flat[\np\](…)`, naming the host step's size as the templates already name host functions.
- **Walk.** The quick check 7 of 7 with today's values; the five training steps give today's five losses.
- **The compiled checker** (F-58's command): today 3 sites and 2 stopped declarations; sized, **1 site and 0 stopped**: R-1428 at `AplMgSyntax.fsi:1:2`, in the step and in Adam. With the expansion written out by hand, bindings as bindings, **0 sites and 0 stopped**, and planted errors in the step and Adam are reported. So R-1428's fix is all that stands before the rest, if it types an applied function expression's parameter as a binding is typed.
- **The compiled run** stops at link, as today, at R-1063 (the grammar's api crashes the checker). The hand-written expansion, without the grammar, links and runs to C4's stop, R-1300 at the batched product, and with that line as `assign` passes the quick check 7 of 7 and gives the five losses.
- **Text** (code): the program 4,189 to 3,825 characters; the vocabulary 11,619 + 3,915 to 8,795 + 2,842; all ten files 44,508 to 40,512.
- **To apply:** from the root of a tree at `eaf3b4ebc5`, `git apply explorations/compile-ladder/plan-40/decision-d/apl/*.diff` (checked with `git apply --check`); independent of C4's diffs, which apply the same way from `decision-d/`.

## 1. Where and how

- Tree: worktree `/home/user/fortress-decision-d-apl`, branch `decision-d-apl-2026-12-10`, seeded from `/home/user/fortress-base40b` at `eaf3b4ebc5`; no build ran. Machine as for C4: 4 CPUs, Intel Xeon @ 2.30 GHz, OpenJDK 25, `FORTRESS_THREADS=1`. No timing is reported.
- This folder: the ten changed files of `explorations/apl/mg/` (`MicroGptApl.fss`, `.fsi`, `AplMgSyntax.fsi`, `AplMg.fss`, `.fsi`, `FlatArrays2.fss`, `.fsi`, `FlatData2.fss`, `.fsi`, `MicroGptAplQuick.fss`), each with its `git diff eaf3b4ebc5` (`<file>.diff`); `run.sh <tree> [walk] [check] [compiled] [expanded]`, which lays them over the tree's `explorations/apl/mg` and runs every check below; `probes/`: `expanded/MicroGptApl.fss` (section 4) and four programs for the walk defect of section 6. `AplMgSyntax.fss`, `DESIGN.md` and the full check `MicroGptAplCheck.fss` are not changed; the full check is not adapted, as C4's is not (`../REPORT.md`, section 1).

## 2. The program's lines

The diff is `MicroGptApl.fss.diff`. Every line inside `apl⦇ … ⦈` is today's (compared block by block: the five blocks are equal). The host lines change as C4's do (`../REPORT.md`, section 2), and in four ways of the APL program's own:

1. **The sizes are `Gpt`'s static parameters**, `Gpt[\nat Ne, nat blk, nat Nh, nat Hd, nat vs\]`, written once in `run(): () = Gpt[\16, 16, 4, 4, 27\]().train[\1\]()`. `Bos` stays a value. The step, the mask `Mk`, the corpus and its arrays `Tokm` and `Len`, and the training loop move into the object; Adam stays a top-level function, generic in `np`.
2. **The two sizes that the APL text reads as sizes are witnesses**, `(Blk, Vs) = (witness[\blk\](), witness[\vs\]())`, fields of `Gpt`: the text's `⍳Blk`, `∘.=⍳Vs` and `∘.=⍳Blk` expand to `iota(Blk)`, `onehot(tg, Vs)` and `onehot(pos, Blk)`, which take a witness `N[\n\]` and answer the sized vector or matrix. The grammar writes each name as a free identifier that resolves at the use site (`AplMgSyntax.fsi`, "THE CLOSED NAME SET"), so binding the names is the program's part and no rule changes. `Hd` stays the static parameter itself, since the text reads it as a number (`Hd*0.5` expands to `SQRT (1.0 (Hd))`). The witnesses come from the glue's `witness[\n\]()`, not from `N[\n\]` written here: the program cannot import `NatReflect`, because L13's APL text binds the name `N` (`N←B×Blk`), and with the import the program is refused, 'Variable N is already declared.' (`MicroGptApl.fss:79:17`, the first draft's walk run).
3. **The corpus matrix has static columns**: `Tokm = Rows[\blk + 1\](corpus.tokm)`. Its documents are read from the file at run time, so it cannot be a `Matrix`; `Rows[\c\]` (the glue) holds it with its column count in its type, so that `Tokm[b;]` (`gather`) answers `Matrix[\ZZ32,nb,blk + 1\]`. No `reflect` is needed: the document count never reaches a type.
4. **The adapters.** `vw` is a local function of no parameters that gives the nine views as one tuple, C4's chain inside it (`wte = view[\vs,Ne\](P); wpe = wte.next[\blk,Ne\](); …; (wte, wpe, lm, wq, wk, wv, wo, f1, f2)`); `h` and `u` are C4's bindings, `h = heads[\nb Nh,blk,Hd\]; u = unheads[\nb blk,Ne\]`. The program's own `^T` declarations go: `FlatArrays2` declares them now, and the expansion writes `transpose`, as before.

## 3. The grammar and the glue

**The grammar** (`AplMgSyntax.fsi.diff`), two templates and their comments; for each, the grammar was chosen over the APL text, which stays, as the curator ruled.

| line | APL text (unchanged) | template before | template after | why |
|---|---|---|---|---|
| L14 | `wte wpe lm wq wk wv wo f1 f2←vw¨⍳9` | `((f)(0), (f)(1), …, (f)(8))` | `(f)()` | the nine views have five shapes; a function of an index answers one type, and a numeral cannot select a static shape (a numeral type is valid only as the parameter type of a coercion or an operator, P-174, P-176); so the host adapter gives the nine at once, each at its shape, and "vw each of ⍳9" becomes "the nine views of vw" |
| L28 | `gr←⊃,/,¨gWTE gWPE gLM gWQ gWK gWV gWO gF1 gF2` | `flat((a), …, (j))` | `flat[\np\]((a), …, (j))` | no argument fixes the flat gradient's size (R-767), and walk takes none from an expected type (R-705); the template names the host step's static parameter `np`, as the templates already name the host's functions (`rmsn`, `vw`, `h`, `u`) and values (`Tokm`, `Blk`); under walk the static argument resolves at the use site (the walk checks, section 4) |

Where the expansion's target departs from C4's text, and why: C4 writes the chain of views inline in its step; the APL program writes it inside the adapter `vw`, because its L14 binds the nine names in APL text. The rest of the expansion is C4's calls, at C4's sized declarations.

**The glue** (`AplMg.fsi`, `.fss`), each declaration sized from its arguments' types:

| declaration | the APL it serves | P-27 |
|---|---|---|
| `witness[\nat n\](): N[\n\]` | the size names `Blk`, `Vs` | stays: the notation's own |
| `tally[\nat s\](v: Vector[\ZZ32,s\]): N[\s\]` | `B←≢b`, the witness of the batch | stays |
| `opr juxtaposition[\nat a, nat b\](x: N[\a\], y: N[\b\]): N[\a b\]` | `N←B×Blk` | stays; the component writes no return type (section 6) |
| `iota[\nat n\](_: N[\n\]): Vector[\ZZ32,n\]` | `⍳Blk` | stays |
| `cycle[\nat n, nat s\](_: N[\n\], v: Vector[\ZZ32,s\]): Vector[\ZZ32,n\]` | `pos←N⍴⍳Blk` | stays |
| `ravel[\T, nat r, nat c\](m: Matrix[\T,r,c\]): Vector[\T,r c\]` | `,R[;⍳Blk]`, `,Len[b]∘.>⍳Blk` | belongs in the library: a matrix's elements as a vector |
| `cols[\nat r, nat c, nat k\](m: Matrix[\ZZ32,r,c\], ks: Vector[\ZZ32,k\]): Matrix[\ZZ32,r,k\]` | `R[;⍳Blk]` | belongs in the library, with C4's `gather`: subscripting by an index vector (`Array2`'s subscript family) |
| `object Rows[\nat c\](base: Array[\ZZ32,(ZZ32,ZZ32)\])`, `gather[\nat c, nat k\](m: Rows[\c\], ks: Vector[\ZZ32,k\]): Matrix[\ZZ32,k,c\]` | `Tokm[b;]` | stays: an array whose row count is read at run time and whose column count is static; the library has none (P-85's third question is near: what a factory at a run-time size returns) |
| `gatherV[\nat k\](v: Array[\ZZ32,ZZ32\], ks: Vector[\ZZ32,k\]): Vector[\ZZ32,k\]` | `Len[b]` | belongs in the library, with `gather` |
| `outerGt`, `outerGe`, `outerLt`, at `Matrix[\RR64,s,k\]` | `∘.>`, the mask's `~∘.≥` | stay: APL's outer comparison as 0 and 1 |
| `opr +[\T, nat n\](y: T, x: Vector[\T,n\]): Vector[\T,n\]` | `1+⍳Blk` (L13), `Epsa+…` (L29) | belongs in the library: it has a vector plus a number, `Vector`'s `+(self, other: T)` (`Library/FortressLibrary.fsi:1790`), and with the number on the left only the unsized scalar extension (`:2876`) |
| `pow(b: RR64, e: ZZ32): RR64` | `*` with an integer exponent | stays, unchanged |

Gone from the glue: the unsized `iota(n)`, `outerLt` at unsized keys and `outerLtN` (rung M's). Gone from `FlatArrays2`: its unsized constructors and algebra, the `DOT`, six juxtapositions and `VectorView` that rung M added, and its own sized forms that differed from C4's; it is C4's file under another name, with `transpose` (`FlatArrays2.fss.diff`).

## 4. The checks

**Walk** (`run.sh <tree> walk`; each program from an empty private cache, from a folder laid out as `explorations/apl/mg` is). The sized quick check, and today's beside it on the same tree:

    sized:  batch 1 step 1 loss 3.365966947584851 vs 3.365966947584851 (...): diff 0.0 PASS
            step 0 batch 1: max |gradient - golden| over 4192: diff 1.1102230246251565E-16 PASS
            step 0 batch 1: max |P after Adam - golden| over 4192: diff 2.7755575615628914E-16 PASS
            batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (...): diff 4.440892098500626E-16 PASS
            VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS
    today:  the same seven lines and differences, VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS

The training, `MicroGptApl.fss` itself, sized and today: both print 3.365966947584851, 3.4242727838717717, 3.177802125458052, 3.0663556842241975, 3.2208830897506235.

**The compiled checker against the one library** (F-58's command over `FlatArrays2`, `FlatData2`, `AplMg`, `AplMgSyntax`, `MicroGptApl`, `MicroGptAplQuick`; `run.sh <tree> check`):

| | FlatArrays2 | FlatData2 | AplMg | AplMgSyntax.fsi | MicroGptApl | stopped (R-1346) |
|---|---|---|---|---|---|---|
| today, `eaf3b4ebc5` | 0 | 2 (`parseRow`) | 0 | 1 (R-1428) | 0 | 2: `rmsn_b`, `sm_b` |
| sized | 0 | 0 | 0 | **1 (R-1428)** | 0 | **0** |
| sized, the expansion by hand | 0 | 0 | 0 | (not imported) | **0** | **0** |

What the checker reads of the sized program: the hyperparameter bindings, `rmsn`, `sm`, `rmsn_b` and `sm_b` (two of them stopped today), `matName`, `learningRate` (whose body is APL text), and `run`, each with no error. R-1428's one site, 'Could not determine all parameter types of function expression.' at `AplMgSyntax.fsi:1:2`, is reported in the object `Gpt` (in `step`, whose APL block binds by applied function expressions) and in `adam`; the checker reads no more of either declaration. The mask `Mk`, APL text with no binding, is inside `Gpt`, behind the same stop.

**Whether R-1428's fix is all that stands.** `probes/expanded/MicroGptApl.fss` is the program with each APL block written out by hand as the templates expand it, each binding statement `x←e ⋄ rest` written as the binding `x = e` where the grammar writes `(fn x => (rest))((e))`, and the grammar's import dropped. Under walk it gives the same 7 of 7. Under the checker it has 0 sites and 0 stopped (`run.sh <tree> expanded`); planted in it, `bad = (X1) (f1)` at the end of the step is refused, 'Could not check call to operator juxtaposition … (Matrix[\RR64,nb blk,Ne\], FlatArrays2.PView[\4 Ne,Ne\])', and `bad: ZZ32 = t / 2` in Adam is reported. So once R-1428 types the parameter of a function expression applied where it stands from its argument, as a binding takes its type from its right-hand side, the sized APL program has no site; that the fix of climb batch 40's run 2, rung N, types it so is its brief's to say, not measured here.

**The compiled run** (`run.sh <tree> compiled`: `FORTRESS_LIBRARY=one`, `fortress link MicroGptAplQuick.fss`, a private copy of `caches-one`): the link stops, as it does today, at R-1063: 'IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null', from `TypeWellFormedChecker.check` under `StaticChecker.checkApis`, on the grammar's api, whose templates bind `Id` gaps as function parameters. Today's program stops the same way at the same place. Behind it, the hand-written expansion, without the grammar (`run.sh <tree> expanded`), links, passes the loader and corpus checks, and stops at C4's wall, R-1300 at the batched product's `(plane(out, p))[:] := …` (`FlatArrays2.fss:128`, through R-1426's `IllegalMonitorStateException`). With that one line as `assign`, measured and not in the diff: the compiled quick check 7 of 7 with walk's differences, and the compiled training C4's five losses.

So the APL program's sized form stands behind three rows: R-1428 (the checker, the step and Adam), R-1063 (the compiled checker on the grammar's api) and R-1300 (the code generator, the batched product), the last shared with C4.

## 5. Text sizes

Characters by `explorations/run-c5/fable/count.py` ("code" without comments and the lines then blank):

| file | today whole | today code | sized whole | sized code |
|---|---|---|---|---|
| `MicroGptApl.fss` (the program) | 7,591 | 4,189 | 7,319 | **3,825** |
| `MicroGptApl.fsi` | 1,158 | 469 | 1,302 | 493 |
| `FlatArrays2.fss` (the vocabulary) | 14,619 | 11,619 | 11,771 | **8,795** |
| `FlatArrays2.fsi` | 11,459 | 3,915 | 4,385 | **2,842** |
| `AplMg.fss` (the glue) | 2,115 | 1,885 | 2,081 | 1,895 |
| `AplMg.fsi` | 2,998 | 907 | 2,942 | 1,093 |
| `AplMgSyntax.fsi` (the grammar) | 26,374 | 14,810 | 26,664 | 14,749 |
| `FlatData2.fss` | 4,975 | 3,407 | 4,978 | 3,445 |
| `FlatData2.fsi` | 1,051 | 701 | 1,040 | 713 |
| `MicroGptAplQuick.fss` | 3,726 | 2,606 | 3,782 | 2,662 |
| all ten | 76,066 | 44,508 | 66,264 | 40,512 |

The program's code is 9% shorter; its APL text is the same, and the host lines shrink by the layout table and the unsized types.

## 6. Defects

- **New, walk: a generic operator with size arithmetic in its declared return type stops every call of its name.** `opr juxtaposition[\nat a, nat b\](x: N[\a\], y: N[\b\]): N[\a b\] = N[\a b\]` makes `x y` stop, 'IntExpr a evaluated to a (instead of IntNat)' at the return type (`probes/WitOpr.fss`), and an unrelated `2.0 s` too (`probes/WitOprOther.fss`); the same as a function, `prodW[\nat a, nat b\](…)`, prints PASS (`probes/WitFn.fss`), and the operator without its declared return type prints PASS (`probes/WitOprNoRet.fss`). A sibling of R-1337 (a generic method's declared type with arithmetic on its own sizes). Draft row: "under walk, a top-level generic `opr juxtaposition` whose declared return type writes arithmetic on its static parameters, as `N[\a b\]`, stops every juxtaposition of the program, also one it does not apply to: 'IntExpr a evaluated to a (instead of IntNat)'; a function of the same header runs"; implementation gap (walk); reproducer `explorations/compile-ladder/plan-40/decision-d/apl/probes/WitOprOther.fss`; compiled path not run. The glue's component writes no return type for it; the api gives it.
- **R-1428** keeps the checker out of the step and Adam; **R-1063** stops the compiled link on the grammar's api, today and sized; **R-1300** stops the compiled step, as for C4.
- No defect: L13's APL name `N` and NatReflect's type `N` cannot both be in scope in the program ('Variable N is already declared.'), which the glue's `witness` avoids.

## 7. Decisions

- **Witnesses for `Blk` and `Vs` bound by the program** (fields of `Gpt`), not grammar rules that write static arguments for each name: the name set stays as it is, and the binding is a host line.
- **`(vw)()` for L14**, the adapter giving the nine views, not nine calls of one function, which no type allows; and not a change of L14's APL text.
- **`flat[\np\]` in L28's template**, naming the host step's static parameter, as C4 writes it, not a `flat` that takes the size from a template argument such as `P`: the expansion stays C4's line.
- **`Rows[\c\]` for the corpus matrix**, a static column count over the run-time rows, not `reflect` of the document count: no size read at run time reaches a type.
- **`FlatArrays2` is C4's sized vocabulary** under its name, so the two programs share one sized vocabulary but for two `transpose` functions; the program's `^T` declarations go.
- **`MicroGptAplQuick.fss`** changes as C4's quick check does: six lines.

## 8. Points to report

- The program's diff (`MicroGptApl.fss.diff`): host lines only; the APL text unchanged.
- The grammar's diff (`AplMgSyntax.fsi.diff`): two templates, L14 and L28.

## 9. For FACTS

1. **The APL program, its APL text unchanged, expands into the sized C4 when its grammar's L14 and L28 templates change and its glue and vocabulary are sized; under walk it gives today's values.** Walk: 7 of 7 with today's differences, and today's five losses. The compiled checker: 1 site, R-1428's, against today's 3 and 2 stopped; the expansion written out with bindings has 0 and is read to its end. Compiled: the link stops at R-1063 as today; the written-out expansion runs to R-1300. Limits: the full check is not adapted; R-1428's fix is assumed to type an applied function expression's parameter as a binding. Evidence: `explorations/compile-ladder/plan-40/decision-d/apl/run.sh <tree>`, on code equal to `eaf3b4ebc5`; no test. Detail: this report, section 4.
2. **Under walk, a generic `opr juxtaposition` written with size arithmetic in its declared return type stops every juxtaposition of the program** (section 6). Evidence: `probes/WitOpr.fss`, `WitOprOther.fss`, `WitFn.fss`, `WitOprNoRet.fss`, each run once under walk.

## 10. Rules for the skills

- In a program whose APL text binds a name, import no api that declares that name, a type included: the binding is refused, 'Variable N is already declared.'

## 11. Questions for the curator

- **L14's expansion:** `(vw)()`, the adapter giving the nine views at once (this diff), or a different rule.
- **Applying it:** with C4's diff in run 2, or after R-1428's fix, so that the checker sees the sized step at once.
