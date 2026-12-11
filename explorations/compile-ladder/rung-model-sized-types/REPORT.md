<!-- Climb batch 40b, rung Z (rung-model-sized-types): decision D's two diffs applied to C4 and the APL program, every hunk as written; the full checks, C5's check beside C4 and its shim adapted; the three quick checks, the two full checks and C5's check under walk, and F-58's command over both programs before and after. -->

# Rung Z: decision D's sized types for C4 and the APL program

- problem: F-58's command on the base stops C4 at its model's `+` and `-` between arrays without sizes (3 declarations stopped, 2 sites) and the APL program at its `-` and `×` (2 stopped, 3 sites): `explorations/run-c4/src/MicroGptFlat.fss:27` at `0f595ad34f`
- spec: `Specification/basic/trait-parameters.tex:82-147`, "Nat and Int Parameters" (a size is a `nat` static parameter used in parameter and return types, as `makeVector`'s `s0`)
- precedent: decision D's two diffs as written (`explorations/compile-ladder/plan-40/decision-d/MicroGptFlatQuick.fss.diff:1`, `.../decision-d/apl/MicroGptAplQuick.fss.diff:1`) for the checks; C5's `object Gpt` (`explorations/run-c5/fable/src/MicroGpt.fsi:6`); the shim's renaming of C4's members (`explorations/run-c5/src/AdamC4.fss:6-7` at `0f595ad34f`)
- deviation: the full checks' `checkFd` takes `gpt` and `p0` as parameters (`explorations/run-c4/src/MicroGptFlatCheck.fss:29`), and its `eps` moved into it; `singles` is the library's `vector[\RR64,4\](0.0)` (`:86`); the shim makes one C4 `Gpt` as a top-level `gpt4` (`explorations/run-c5/src/AdamC4.fss:6`): none of these is in a diff, which adapt the quick checks only
- historical: none

## What changed and why

Decision D is the curator's (P-87): the model programs carry sized array types, on the library's sized operations, in place of the vocabularies' declarations at unsized types. Its two diffs were applied as they stand at the base, and the checks that import the changed components and that the diffs leave were adapted as the diffs adapt the quick checks, with no asserted value changed. Commits, all on `wip/rung-model-sized-types`:

| commit | files | what |
|---|---|---|
| `79ef82965b` | C4's seven: `explorations/run-c4/src/FlatArrays.fsi`, `.fss`, `FlatData.fsi`, `.fss`, `MicroGptFlat.fsi`, `.fss`, `MicroGptFlatQuick.fss` | `git apply explorations/compile-ladder/plan-40/decision-d/*.diff` |
| `aee4080ce4` | the APL program's ten: `explorations/apl/mg/MicroGptApl.fss`, `.fsi`, `MicroGptAplQuick.fss`, `AplMgSyntax.fsi`, `AplMg.fss`, `.fsi`, `FlatArrays2.fss`, `.fsi`, `FlatData2.fss`, `.fsi` | `git apply explorations/compile-ladder/plan-40/decision-d/apl/*.diff` |
| `bfe0c5ab57` | `explorations/run-c4/src/MicroGptFlatCheck.fss` | C4's full check adapted |
| `569c286c9a` | `explorations/apl/mg/MicroGptAplCheck.fss` | the APL program's full check adapted |
| `cbcf11f28c` | `explorations/run-c5/fable/check/MicroGptAgainstC4.fss`, `explorations/run-c5/src/AdamC4.fsi`, `.fss` | C5's check beside C4 and its shim adapted |

### The two diffs

From the tree's root at the base, `git apply --check` exited 0 for C4's seven `.diff` files, for the APL program's ten, and for the seventeen together; `git apply` then applied each set, and `cmp` found every applied file equal byte for byte to the folder's copy beside its diff (`explorations/compile-ladder/plan-40/decision-d/<file>`, `.../apl/<file>`). No hunk failed. No commit had touched the seventeen files since `eaf3b4ebc5` (`git log eaf3b4ebc5..0f595ad34f -- explorations/run-c4/src explorations/apl/mg explorations/run-c5` printed nothing).

The lines each diff changes are the `.diff` files themselves; by file, lines added and removed (`git diff --numstat 0f595ad34f HEAD`):

| file | + | - | kind |
|---|---|---|---|
| `run-c4/src/MicroGptFlat.fss` | 53 | 54 | model (C4's reasons, line by line: `plan-40/decision-d/REPORT.md`, section 2) |
| `run-c4/src/MicroGptFlat.fsi` | 13 | 13 | model api |
| `run-c4/src/FlatArrays.fss`, `.fsi` | 73, 43 | 122, 54 | vocabulary (section 3 there) |
| `run-c4/src/FlatData.fss`, `.fsi` | 20, 7 | 21, 8 | loader |
| `run-c4/src/MicroGptFlatQuick.fss` | 7 | 6 | quick check |
| `apl/mg/MicroGptApl.fss`, `.fsi` | 64, 15 | 65, 15 | program, host lines only (`plan-40/decision-d/apl/REPORT.md`, section 2) |
| `apl/mg/AplMgSyntax.fsi` | 11 | 7 | grammar: the L14 template `(f)()` and the L28 template `flat[\np\](...)`, with their comments (section 3 there) |
| `apl/mg/AplMg.fss`, `.fsi` | 26, 38 | 28, 38 | glue (section 3 there) |
| `apl/mg/FlatArrays2.fss`, `.fsi` | 120, 50 | 159, 142 | vocabulary, C4's sized one under its name with `transpose` |
| `apl/mg/FlatData2.fss`, `.fsi` | 23, 10 | 24, 11 | loader |
| `apl/mg/MicroGptAplQuick.fss` | 7 | 6 | quick check |

The APL text is unchanged: the five spans between `apl⦇` and `⦈` of `MicroGptApl.fss`, the four code blocks (`Mk` at `:53`, the step at `:78`, Adam at `:117`, `learningRate` at `:122`) and the header comment's, are equal to the base's, compared span by span by a regular expression over both files. The glue's component writes its `opr juxtaposition` with no declared return type, `explorations/apl/mg/AplMg.fss:11`, its api with one (`AplMg.fsi:16`), as the diff gives it (R-1433).

### The loaders' two lines that no size forces (P-87: the worker's, reported how and why)

The same two lines in each loader, as the diffs give them (C4's report, section 3):

| loader | before (`0f595ad34f`) | after |
|---|---|---|
| `explorations/run-c4/src/FlatData.fss:44`; `explorations/apl/mg/FlatData2.fss:47` | `parseRow[\nat s\](line: String, out: Vector[\RR64,s\], off: ZZ32): ZZ32 = do` | `parseRow(line: String, out: Array[\RR64,ZZ32\], off: ZZ32): ZZ32 = do` |
| `FlatData.fss:62-64`; `FlatData2.fss:65-67` (`numbersOf`) | `cnt = parseRow(line, zeros(\|line\|), 0)`, `out = zeros(cnt)`, `parseRow(line, out, 0)` | `cnt = parseRow(line, array[\RR64\](\|line\|), 0)`, `out = array[\RR64\](cnt)`, `ignore(parseRow(line, out, 0))` |

How and why. `parseRow` fills an array from a line and is called with arrays whose length is read at run time: `numbersOf`'s two (the line's length, then the count), which no static size describes, and `loadParams`'s sized `Vector[\RR64,s\]`. Its parameter is therefore the unsized `Array[\RR64,ZZ32\]` that both are; sized, it refused `numbersOf`'s arrays, C4's two sites at the base (`FlatData.fss:63:11` and `:97:70` there, and the APL program's at `FlatData2.fss:66:11`, `:100:70`, below). In `numbersOf` the second `parseRow` answers a count that the block does not use, and the checker, once past the first site, refuses it: 'Non-last expression in a block has type ZZ32, but it must have () type.' (C4's report, section 3); the library's `ignore(_: Any): ()` (`Library/FortressLibrary.fsi:30`) discards it. `zeros` went with the vocabulary's constructors, so the arrays are the library's `array[\RR64\](n)`.

### The checks that import the changed components

`git grep -n -E 'import +(FlatArrays2?|FlatData2?|AplMg|MicroGptFlat|MicroGptApl)\b'` names every importer. Adapted, as the two diffs adapt the quick checks:

**C4's full check, `explorations/run-c4/src/MicroGptFlatCheck.fss`** (and the APL program's, `explorations/apl/mg/MicroGptAplCheck.fss`, line for line the same but for its header, its path `../reference/dzaima/w` and its names; `diff` of the two past the header comment shows only the component's name, its three imports, its title line, the path and the name in its `fail` line, as on the base). Before (`0f595ad34f`) and after:

| before | after |
|---|---|
| `p0 = loadParams("../../apl/reference/dzaima/w", matName, 9, nParams())` | `gpt = Gpt[\16, 16, 4, 4, 27\]()`, `p0 = loadParams[\4192\]("../../apl/reference/dzaima/w", matName, 9)` |
| `corpus.token(d, j)`, `corpus.length(d)` (two lines) | `gpt.corpus.token(d, j)`, `gpt.corpus.length(d)` |
| `p: Array[\RR64,ZZ32\] := p0`; `m`, `v` `:= zeros(nParams())`; `g0 = zeros(nParams())` | `p: Vector[\RR64,4192\] := p0`; `m`, `v: Vector[\RR64,4192\] := 0 p0`; `g0 = 0 p0` |
| `b = keys(1, fn (i: ZZ32): ZZ32 => s)`; `(l, g) = step(p, b)` | `b = tabulatedVector[\ZZ32,1\](fn (i: ZZ32): ZZ32 => s)`; `(l, g) = gpt.step(p, b)` |
| `SUM[\ZZ32\][i <- 0#nParams()]` | `SUM[\ZZ32\][i <- 0#\|g0\|]` |
| `step(p0, keys(4, ...))`, `step(p0, keys(1, ...))` | `gpt.step(p0, tabulatedVector[\ZZ32,4\](...))`, `gpt.step(p0, tabulatedVector[\ZZ32,1\](...))` |
| `singles = zeros(4)` | `singles = vector[\RR64,4\](0.0)` |
| local `checkFd(tag, path, bk: Array[\ZZ32,ZZ32\], g)` with `eps` beside it, perturbed weights `p0.copy()`, `step(pp, bk)` | top-level `checkFd[\nat nb\](gpt: Gpt[\16, 16, 4, 4, 27\], p0: Vector[\RR64,4192\], tag, path, bk: Vector[\ZZ32,nb\], g)` with `eps = 10.0^(-6)` in its body, perturbed weights `1.0 p0`, `gpt.step(pp, bk)` |
| `checkFd("fd doc 0", ..., keys(1, ...), g0)`, `checkFd("fd batch 4", ..., keys(4, ...), g4)` | `checkFd(gpt, p0, "fd doc 0", ..., tabulatedVector[\ZZ32,1\](...), g0)`, the same with `tabulatedVector[\ZZ32,4\]` |

Why each: `nParams`, `keys` and `zeros` are gone with the layout table and the vocabulary's constructors; the step and the corpus are `Gpt`'s members; `adam` takes `Vector[\RR64,np\]`, so the mutable state is sized; `checkFd` takes batches of one and of four documents, so it is generic in the batch's size, and top-level, as the brief and C4's report (section 1) give it, so it is given `gpt` and `p0`, which it read from `run`'s scope; `p0.copy()` is an `Array1`, no `Vector` (R-54's kind), so the perturbed weights are `1.0 p0`, the library's number times a vector, which makes a new vector (C4's report, section 1). Every report's name, tolerance, golden and compared value is unchanged.

**C5's check beside C4, `explorations/run-c5/fable/check/MicroGptAgainstC4.fss`, and its shim `explorations/run-c5/src/AdamC4.fsi`, `.fss`.** C4's step is now a method of C4's `object Gpt`, and C5's `MicroGpt` exports an `object Gpt` too, which the check imports; an import alias binds nothing (R-1181), so the shim, which already gives C4's `adam` and `learningRate` names of their own, gives the step one:

| file | before | after |
|---|---|---|
| `AdamC4.fsi` | `adam4(p: Array[\RR64,ZZ32\], ...): (Array[\RR64,ZZ32\], ...)` | `step4[\nat nb, nat np\](p: Vector[\RR64,np\], b: Vector[\ZZ32,nb\]): (RR64, Vector[\RR64,np\])`; `adam4[\nat np\](p: Vector[\RR64,np\], ...): (Vector[\RR64,np\], ...)`; header comment names the step |
| `AdamC4.fss` | `import MicroGptFlat.{ adam, learningRate }`; `adam4(p, m, v, g, t, lr) = adam(p, m, v, g, t, lr)` | `import MicroGptFlat.{ Gpt, adam, learningRate }`; `gpt4 = Gpt[\16, 16, 4, 4, 27\]()`; `step4[\nat nb, nat np\](...) = gpt4.step(p, b)`; `adam4[\nat np\](...) = adam(p, m, v, g, t, lr)` with typed parameters |
| `MicroGptAgainstC4.fss:15-17` | `import MicroGptFlat.{ step, matName, nParams }`, `import FlatArrays.{ keys, zeros }`, `import AdamC4.{ adam4, learningRate4 }` | `import MicroGptFlat.{ matName }`, `import AdamC4.{ step4, adam4, learningRate4 }` |
| `:44` | `loadParams("../../apl/reference/dzaima/w", matName, 9, nParams())` | `loadParams[\4192\]("../../apl/reference/dzaima/w", matName, 9)` |
| `:51`, `:65` | `step(p0, keys(1, fn ... => 0))`, `step(p1, keys(1, fn ... => 1))` | `step4(p0, tabulatedVector[\ZZ32,1\](fn ... => 0))`, `step4(p1, tabulatedVector[\ZZ32,1\](fn ... => 1))` |
| `:58` | `adam4(p0, zeros(nParams()), zeros(nParams()), g0, 1, learningRate4(0))` | `adam4(p0, 0 p0, 0 p0, g0, 1, learningRate4(0))` |

Left unchanged, and no longer loading against the sized files (each names a member that the diffs remove), as the record of earlier runs: `explorations/apl/mg/diag_fwd.fss` (`nParams`, `view(p, i)`, `keys`, the unsized `loadCorpus`), `mismatch_probe.fss` and `vocab_probe.fss` (`vec`, `keys`, `zeros`, the unsized `view`); C5's earlier forms' `MicroGptC5Quick.fss` under `explorations/run-c5/src/`, `hybrid/src/` and `split/src/` (`step`, `nParams`, `keys`, `zeros` of C4), which `explorations/run-c5/quick.sh` lays out with C4's files, and `hybrid/src/AdamC4.fss`, `split/src/AdamC4.fss`, their own copies of the shim; and the probes under `explorations/compile-ladder/` that import C4's or the APL program's components (`plan-39/probes/static-hyperparameters/c4s/*Quick.fss`, `ShpViewsC4.fss`, `rung-model-vocabularies-checker/probes/skeptic/Sk*.fss`, `probes/vocab-*/Ov*.fss`). Read, not run. Also importing the names `FlatArrays` and `FlatData` and left: `explorations/apl/microgpt/` (an earlier APL program, run from its own folder, where no `FlatArrays` is on the source path), and `explorations/run-c/src/`, `explorations/run-c3/src/`, which hold their own copies. The pages `docs/microgpt/*.html` quote C4's earlier lines; they are not programs and are not changed.

## The runs, before and after

The before of every check is what the record gives for the base's code (POSITIONS.md, "No re-measuring what the record holds."), each report's "In short" and section 4 and this rung's brief: the quick checks 7 of 7 with today's values, the full checks 40 of 40, C5's check 14 of 14. Only F-58's command ran on the base, as the brief's step 1 asks. Machine for every run: 4 CPUs, `Intel(R) Xeon(R) Processor @ 2.30GHz`, 2300.000 MHz, family 6, model 173, boot 2026-12-10T20:52Z, OpenJDK 25, `FORTRESS_THREADS=1`, each run under `nice -n 19` beside another rung's agent.

**The three quick checks under walk**, on `cbcf11f28c` (`explorations/coordinator/tools/mg-run.sh /home/user/fortress-model-sized-types/tmp/mg z`):

    rc=0 secs=36 MicroGptFlatQuick total=19 step2=4934ms threads=1 load=1.53 jvms-beside=2 | Intel(R) Xeon(R) Processor @ 2.30GHz ...
    rc=0 secs=45 MicroGptAplQuick total=21 step2=4960ms threads=1 load=3.54 jvms-beside=1 | ...
    rc=0 secs=22 MicroGptQuick total=14 step2=4306ms threads=1 load=4.11 jvms-beside=0 | ...
    all 3: secs=103 passed=3 of 3 | under P-30's two minutes

Each `VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS`, with today's values: step 1's loss 3.365966947584851, diff 0.0; the gradient 1.1102230246251565E-16; after Adam 2.7755575615628914E-16 (C5's 1.942890293094024E-16); step 2's loss 3.4242727838717717, diff 4.440892098500626E-16.

**The full checks under walk**, on `cbcf11f28c` (`explorations/coordinator/tools/mg-run.sh /home/user/fortress-model-sized-types/tmp/mg-full z full`):

    rc=0 secs=613 MicroGptFlatCheck total=599 step2=5904ms threads=1 load=1.77 jvms-beside=2 | ...
    VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS
    rc=0 secs=623 MicroGptAplCheck total=603 step2=5591ms threads=1 load=1.82 jvms-beside=0 | ...
    VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS
    rc=0 secs=30 MicroGptQuick total=16 step2=4609ms threads=1 load=7.85 jvms-beside=4 | ...
    all 3: secs=1267 passed=3 of 3

(The full mode runs C5's quick check third, as C5 has no fuller check: 7 of 7 again.)

The five training losses of batch 1, the same in both full checks: 3.365966947584851, 3.4242727838717717, 3.177802125458052, 3.0663556842241975, 3.2208830897506235; batch 4's loss 3.28664155669517, diff 0.0; the worst finite difference 4.1643561038764987E-10 (document 0) and 6.09268295537202E-10 (batch 4), under 1e-8, in both.

**C5's check beside C4 under walk**, on `cbcf11f28c` (`bash explorations/run-c5/fable/walk.sh /home/user/fortress-model-sized-types explorations/run-c5/fable/src MicroGptAgainstC4`, output `tmp/c5f/src/MicroGptAgainstC4.txt`):

    step 1 loss 3.365966947584851 vs C4's 3.365966947584851 (4750 ms): diff 0.0 PASS
    Adam: max |θ - C4's p| over 4192: diff 0.0 PASS
    step 2: max |gradient - C4's| over 4192: diff 0.0 PASS
    VERDICT: 14 PASS, 0 FAIL of 14 -- ALL PASS
    rc=0 secs=52

**F-58's command** (`bash explorations/compile-ladder/rung-model-vocabularies-checker/probes/f58.sh <label> c4 apl` from the tree's root), before on `0f595ad34f` (the tree unchanged), after on `cbcf11f28c`. Distinct sites by file, and declarations stopped (`DECL-CRASH`, R-1346):

| program, file | before | after |
|---|---|---|
| C4 `FlatArrays` | 0 | 0 |
| C4 `FlatData` | 2: `:63:11`, `:97:70`, 'Could not check call to function parseRow - [\nat s\](String, Vector[\RR64,s\], ZZ32)->ZZ32 is not applicable to an argument of type (String, Array[\RR64,ZZ32\], ZZ32).' | 0 |
| C4 `MicroGptFlat` | 0; stopped `rmsn_b` (`:25-28`), `step` (`:46-67`), `adam` (`:70-76`) | 0; none stopped |
| C4 `MicroGptFlatQuick` | 0 | 0 |
| APL `FlatArrays2`, `AplMg`, `MicroGptAplQuick` | 0 | 0 |
| APL `FlatData2` | 2: `:66:11`, `:100:70`, the same `parseRow` message | 0 |
| APL `AplMgSyntax.fsi` | 1: `:1:2`, 'Could not determine all parameter types of function expression.', in `step` (`MicroGptApl.fss:78-98`) and `adam` (`:104-106`) | 1: `:1:2`, the same message, in the object `Gpt` (`MicroGptApl.fss:49-110`, which holds the step) and `adam` (`:116-117`) |
| APL `MicroGptApl` | 0; stopped `rmsn_b` (`:44-47`), `sm_b` (`:48-52`) | 0; none stopped |
| total | C4 2 sites, 3 stopped; APL 3 sites, 2 stopped | C4 **0 sites, 0 stopped**; APL **1 site, 0 stopped** |

    == c4 ... crashes 3 / FlatData.fss 2 / total 2              (before)
    == apl ... crashes 2 / FlatData2.fss 2 / AplMgSyntax.fsi 1 / total 3
    == c4 ... crashes 0 / total 0                              (after)
    == apl ... crashes 0 / AplMgSyntax.fsi 1 / total 1

The before equals F-58's counts; the after equals the two folders' (C4 0 and 0; the APL program 1, R-1428's at `AplMgSyntax.fsi:1:2` in the step and Adam, and 0). Each count is a floor: the checker reads no more of a declaration after its first refusal, so behind R-1428 nothing of the APL program's step and Adam is checked; rung N's fix of R-1428 is checked on the prototype's files in its own rung, and the count on the merged tree is the coordinator's.

## R-1427's wait

By grep of every `opr` declaration of the vocabularies and the glue after the diffs (`explorations/run-c4/src/FlatArrays.fsi`, `.fss`, `explorations/apl/mg/FlatArrays2.fsi`, `.fss`, `AplMg.fsi`, `.fss`): none takes a parameter of an array type without sizes. The operators between two arrays are at `Vector`, `Matrix` and `Array3` (`FlatArrays.fsi:15-21`, `:43-44`; `FlatArrays2.fsi:19-25`, `:49-50`), which exclude `AnyMultiplicativeRing` (F-478); the glue's are between two witnesses `N[\a\]`, `N[\b\]` (`AplMg.fsi:16`) and a number plus a `Vector` (`:47`). So neither C4's vocabulary nor `FlatArrays2` declares an operator between two arrays without sizes beside the library's, and a repair of R-1427 or of R-918 no longer meets C4's `×`. The diffs removed these declarations between two arrays without sizes, at `0f595ad34f`: C4's `opr ×[\I extends Index\](a: Array[\RR64,I\], b: Array[\RR64,I\])` (`explorations/run-c4/src/FlatArrays.fss:25`, R-1427's own case beside `TIMES`), `opr /` at the same types (`:26`) and `opr DOT[\T ...\](a: Array[\T,ZZ32\], b: Array[\T,ZZ32\])` (`:210`); and `FlatArrays2`'s `opr DOT` at the same types (`explorations/apl/mg/FlatArrays2.fss:214`). With them went rung M's number-by-array juxtapositions (six in each vocabulary), the glue's `opr +[\I extends Index\](s: ZZ32, a: Array[\ZZ32,I\])` and its unsized `iota` and `outerLt`. No row is fixed here; R-1427 and R-918 get their new lines (record.md).

## What the specification settles

The sizes as `nat` static parameters in parameter and return types are the specification's form (`Specification/basic/trait-parameters.tex:82-147`, "Nat and Int Parameters", its `makeVector` example). The choice of the sized form is the curator's decision D (P-87); the checks follow the diffs. Nothing else in this rung is a question of the specification.

## Old against new

Only F-58's command ran on both codes, the base's (the tree before the first commit) and the rung's: its two tables are above. No program of the original tree changed, so no program of the original tree ran old against new.

## The stages and the suites

None ran: every path the rung changes is under `explorations/` (`git diff --name-only 0f595ad34f`: the 22 files in the table above, and this folder), which neither the count stage nor the distance stage reads. No test of the original tree changed and no suite applies. The interpreter's suite on the compiled path is not reached: no change is on the compiled path.

STAGE_BLIND, the files edited: `explorations/run-c4/src/FlatArrays.fsi`, `FlatArrays.fss`, `FlatData.fsi`, `FlatData.fss`, `MicroGptFlat.fsi`, `MicroGptFlat.fss`, `MicroGptFlatQuick.fss`, `MicroGptFlatCheck.fss`; `explorations/apl/mg/MicroGptApl.fss`, `MicroGptApl.fsi`, `MicroGptAplQuick.fss`, `MicroGptAplCheck.fss`, `AplMgSyntax.fsi`, `AplMg.fss`, `AplMg.fsi`, `FlatArrays2.fss`, `FlatArrays2.fsi`, `FlatData2.fss`, `FlatData2.fsi`; `explorations/run-c5/fable/check/MicroGptAgainstC4.fss`, `explorations/run-c5/src/AdamC4.fsi`, `AdamC4.fss`; and `explorations/compile-ladder/rung-model-sized-types/REPORT.md`, `record.md`. No file beyond the diffs and the five checks named by the brief.

## Sentences of the specification made false

None: no sentence of the specification names microGPT's programs (`grep -rn -i 'microgpt\|FlatArrays\|FlatData\|run-c4' Specification --include=*.tex` prints nothing). The rung closes no row, so no `~<row>` grep applies.

## Points to report

1. **Each file of the two diffs applied** (reserved point: each hunk that did not apply): all seventeen applied as written, no hunk refused; each equals the folder's copy (`cmp`); commits `79ef82965b`, `aee4080ce4`.
2. **Each model, vocabulary, glue, grammar and loader line changed**: as the `.diff` files give them, by file in the table of "The two diffs"; the loaders' `parseRow` and `numbersOf` lines with how and why, above, for the curator (P-87).
3. **Each line of the two full checks, of C5's check and of its shim changed**: the tables above; verdicts after against the base's: C4's full check 40 of 40 (40 of 40 on the base), the APL program's 40 of 40 (40 of 40), C5's check 14 of 14 (14 of 14).
4. **F-58's command before and after**: the table above; after, C4 0 sites and 0 stopped, the APL program 1 site (R-1428's) and 0 stopped, the folders' counts.
5. **The three quick checks under walk**: 7 of 7 each, 36, 45 and 22 s.
6. **R-1427's wait**: lifted; the declarations that the diffs removed are listed above.
7. **The importers left unchanged**, with why: above.
8. **The files edited, for STAGE_BLIND**: above; none beyond the diffs and the named checks.

None of the reserved points was reached: every hunk applied; no model line changed beyond the diffs; no asserted value changed; every quick check passed 7 of 7 and every full check 40 of 40; no checker site that the folders do not expect.

## Decisions

- **`checkFd` as a top-level function generic in the batch's size, given `gpt` and `p0` as parameters.** The brief and C4's report (section 1) name the top-level generic form. Ways not taken: a local `checkFd` with `bk: Array[\ZZ32,ZZ32\]`, which leaves the call `gpt.step(pp, bk)` at an unsized batch, against decision D's sized types; a local generic `checkFd[\nat nb\]` inside `run`, which the grammar allows (`Specification/basic/functions.tex:583-603`, "Local Function Declarations", the top-level header's form) and which would keep `gpt`, `p0` and `eps` in its scope, a smaller change than the brief's form, not tried; `gpt` and `p0` as top-level variables of the check, which would load the weights and the corpus when the component is loaded, before the check's header line. Evidence: C4's full check 40 of 40.
- **`eps = 10.0^(-6)` moved into `checkFd`'s body**, its one reader; way not taken: a top-level `eps` beside `tolFd`, a new top-level name. The value is the same.
- **`singles = vector[\RR64,4\](0.0)`**, the library's sized zero vector (`Library/FortressLibrary.fss:2876-2877`, `vector[\T,s0\]().fill(v)`); ways not taken: `array[\RR64\](4).fill(0.0)`, the old `zeros`' body, unsized; `0 b4`, a vector of the goldens' shape by accident.
- **Adam's state and `g0` from `0 p0`**, as the quick-check diffs write Adam's zeros; way not taken: `vector[\RR64,4192\](0.0)`, a second spelling of the same size.
- **C5's check reaches C4's step through the shim, as `step4` over one `Gpt` made at the shim's load**, as the shim already renames C4's `adam` (R-1181: an import alias binds nothing, and C5's `MicroGpt` exports a `Gpt`). Ways not taken: `Gpt[\16, 16, 4, 4, 27\]().step(p, b)` at each call, which loads C4's corpus at every step; an import of C4's `Gpt` into the check, which C5's `Gpt` there forbids. The shim's `adam4` and `step4` write their static parameters and parameter types in the component, as the diffs write C4's generic declarations, where the old `adam4` took its parameter types from the api. Evidence: C5's check 14 of 14, C4's step and Adam equal to C5's at diff 0.0.
- **The keys as `tabulatedVector[\ZZ32,n\](fn (i: ZZ32): ZZ32 => ...)` in every adapted check**, the diffs' spelling, not C5's check's own `doc(i)` helper, so that each C4 call reads as the quick-check diff writes it.

## Defects

None measured. The runs here show no defect that the record does not hold: R-1428 (the APL program's one site), R-1433 (the glue's return type, avoided as the diff writes it), R-1063 (the APL program's compiled link) and R-1300 (C4's compiled run) are the folders' and stand; no compiled run was made here.

## For FACTS

1. **C4 and the APL program carry decision D's sized array types: under walk their quick and full checks pass with today's values, and under the compiled checker against the one library C4 has no error site and the APL program one, R-1428's, with no declaration stopped.** Walk: the quick checks 7 of 7 each, the full checks 40 of 40 each, C5's check beside C4 14 of 14 at diff 0.0. The checker (F-58's command): C4 0 sites and 0 stopped, the APL program 1 site at `AplMgSyntax.fsi:1:2` in `Gpt` and `adam`, against 2 and 3, and 3 and 2, before. Limits: behind R-1428 nothing of the APL program's step and Adam is checked; the arrays whose size is read at run time stay unsized (the loaders' lines, the corpus matrix); no compiled run was made (the folders give R-1300 for C4's quick check and R-1063 for the APL program's link). The choice a later worker would get wrong: the vocabularies' declarations at unsized types are gone and are not needed. Evidence: `mg-run.sh`, `mg-run.sh ... full`, `walk.sh ... MicroGptAgainstC4` and `f58.sh` on `cbcf11f28c`, on the machine above; no test. Detail: this report, "The runs, before and after".

## Commands

- C5's check beside C4: `bash explorations/run-c5/fable/walk.sh <tree> explorations/run-c5/fable/src MicroGptAgainstC4`, from the tree's root (the brief's).

## Rules for the skills

- None new. (One call of `ledger.py note ... --check`, which writes nothing, was refused by the automatic permission check; the brief forbids running `note` at all, and the row lines here were linted by `ledger.py check --rows` instead.)

## Questions for the curator

None: each step followed decision D (P-87) and the diffs; no fork or ask remains.

Revival change: none. Every change is in microGPT's programs and their checks under `explorations/`; no rule, library declaration, walk behaviour or checker behaviour of the language changes.
