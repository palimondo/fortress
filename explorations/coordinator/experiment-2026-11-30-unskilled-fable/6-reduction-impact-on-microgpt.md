# microGPT and `+=` in parallel loops

## Answer to the decision

**Fixing `+=` in parallel loops is off the critical path for microGPT, as long as the program and the library code it calls keep two habits:**

- they never accumulate into a shared variable or array element from inside a parallel loop;
- the library's matrix product keeps its summation axis sequential.

Both habits hold today. I checked them line by line, and the four-thread runs give the same numbers as one thread.

**What would change the answer:**

- **A faster matrix product.** The performance plan intends to give `mul` a grain or block size (plan item on "The library's own splits", review-queue item 523; F-356). If that work also splits the summation index `j` in parallel, as the team's own comment wishes ("If this were atomic, we could parallelize j-partition"), every partial sum would be a racing `+=`. The fix would then be on the path, as `atomic`, a reduction, or the specification's reduction variables.
- **Hand-written kernels in the model or in FlatArrays.** If the vocabulary is rewritten for the compiled path as explicit `for` loops with `s += …`, those loops must be `seq`, use `SUM`, or be guarded. P-29 holds C4's text fixed until it runs compiled, so the risk lies in the kernels, not in the model's lines.

## 1. Which programs are run and measured

- **Under walk**, two programs. These are the model program of P-9 and the skill:
  - the flat program, C4: `explorations/run-c4/src/MicroGptFlat.fss`, with `FlatArrays.fss` and `FlatData.fss`;
  - the APL program: `explorations/apl/mg/MicroGptApl.fss`, with `AplMg.fss`, `FlatArrays2.fss` and `FlatData2.fss`.
- **How they are run:**
  - their quick checks, `MicroGptFlatQuick.fss` and `MicroGptAplQuick.fss`, through `explorations/coordinator/tools/mg-run.sh`, at one thread by default;
  - their full checks, `MicroGptFlatCheck.fss` and `MicroGptAplCheck.fss`, with the `full` option of the same script.
- **Compiled:** nothing yet. C4 does not pass the compiled checker: F-58 counts 42 error sites, a floor. So microGPT has no compiled run or measurement today. The only compiled timing on record (F-358) is a dot loop in a `seq` loop, not microGPT.

## 2. Every update inside a `for` loop

The table covers the model's own updates; every other write in the files listed follows it.

**Legend:**
- *seq*: the loop is sequential as written.
- *disjoint*: each parallel iteration writes its own elements.
- *private*: the variable is local to one call.

| Where | Update | Loop | Lost result? |
|---|---|---|---|
| `MicroGptFlat.fss:89` | `(p, m, v) := adam(…)` | `seq(0#5)` (:86) | no, seq |
| `MicroGptApl.fss:123` | same | `seq(0#5)` (:120) | no, seq |
| `FlatArrays.fss:185-186` (`flat`) | `out[off + i nc + j] := …`; `off += nr nc` | inner parallel, outer `seq(ms)` | no: disjoint inside, seq outside |
| `FlatArrays.fss:131, 145, 151, 157, 163` (`rows`, rank-3 product) | `row(out,i).assign(…)`, `plane(out,p).assign(…)` | parallel `for` | no, disjoint rows and planes of a fresh `out` |
| `FlatArrays2.fss:117, 141-149, 159, 165-167, 184-188` | same patterns | same | no |
| `FlatData*.fss` (parsing and loading) | `i += 1`, `k += 1`, `off += parseRow(…)`, `out[i] := …` | `while`, or `seq(…)` loops | no, private or seq |
| `*Quick.fss:26`, `*Check.fss:24/26` | `passed += 1`, `failed += 1` (top-level) | called only from `run()` and `seq` loops | no, seq |
| `*Check.fss:69, 82-83, 88` | `singles[d] :=`, `pp[idx] :=`, `worst := worst MAX …` | `seq` | no |

**In `step` and `adam`:** these hold no assignment at all. Every sum, mean, maximum and dot product goes through a reduction:
- `∑`, `BIG MAX`, `DOT` (`Vector.dot` is `SUM[\T\]` over the index-value pairs, `Library/FortressLibrary.fss:2812-2813`);
- or a library operation: `map`, `ivmap`, `tabulate`, `fill`, `assign`. These write element `i` from iteration `i` (`FortressLibrary.fss:2578-2590` and the like).

**The matrix product, the one accumulation in the stack** (`FortressLibrary.fss:3140-3190`, `mma` and `mm`):
- `res.put((a,c), res.get(a,c) + pr)` is a read-modify-write.
- The row axis (`i`) and column axis (`k`) split in parallel with `do … also do`, so each output element belongs to one task.
- The summation axis (`j`) splits into two *sequential* statements.
- The team wrote why, on the line above the update: "If this were atomic, we could parallelize j-partition."

**Prior audit.** `explorations/c4-parallelism/audit.md` (2026-09-19, commit 16448f2d6) reached the same verdict for C4: no site in category (c), "a data race". Its line numbers are older than today's files. I re-read the current files above, and added the APL program, which that audit did not cover.

## 3. Why no race has been seen

**Main reason:** the program and its library never write `+=` to shared state in a parallel loop. The structure of the code accounts for this:
- **The loops that update scalars are sequential as written.** The training loop and every loader or driver loop are `seq(...)` or `while`.
- **Sums go through reductions.** They use `∑`, `DOT`, `BIG MAX` and `SUM`, which the record finds parallel-safe (ledger row 60).
- **Parallel writes are disjoint.** Each parallel loop writes its own rows, planes or elements of a freshly made array.
- **The matrix product never parallelises its summation axis.** The library keeps that axis sequential on purpose.

**Rejected as explanations:**
- **"The runs use one thread."** Not the explanation, though the default is one thread. I ran both checks at four threads (point 4), and the record's scaling run passed the full C4 check at 1 to 4 threads (`explorations/c4-parallelism/measurements/REPORT.md`, "Measurement 2": "Every run passed 40 of 40 checks").
- **"Updates are lost and nothing notices."** Ruled out by what the checks compare. Both quick checks compare against fixed goldens from the reference implementation (`explorations/run-c/goldens`), with tolerance 1e-12 on the loss, the 4192-entry gradient, and the parameters after Adam (`MicroGptFlatQuick.fss:19-20, 47-55`). A single lost term in a gradient sum would move an entry by roughly that term's size, many orders above 1e-12. So the check would fail at more than one thread, provided the losing schedule happens in that run.
- **"The updates are guarded."** Not the explanation either. There is no `atomic` anywhere in C4 (the audit's grep), and none in the APL program's files (my grep).

**Why the results are even bit-identical across thread counts:** the parallel range splits at fixed boundaries, so a reduction's tree does not depend on the schedule (audit §3.6, `RangeInternals.fss`).

**Where the owner's intuition and the earlier report meet:** a `+=` race is real, and I reproduced it on walk and compiled, losing up to 46% of a sum. microGPT simply contains no such update.

## 4. The runs (cheap, done)

**What I ran:** on tree `ad43998a5`, from empty private caches, with this command:

```
bash explorations/coordinator/tools/mg-run.sh <scratch>/mg/t1 t1 1
bash explorations/coordinator/tools/mg-run.sh <scratch>/mg/t4 t4 4
```

**Results.** All four runs printed `VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS`, `rc=0`. The numbers are identical at 1 and 4 threads, in both programs:

```
batch 1 step 1 loss 3.365966947584851 vs 3.365966947584851: diff 0.0 PASS
step 0 batch 1: max |gradient - golden| over 4192: diff 1.1102230246251565E-16 PASS
step 0 batch 1: zero gradient entries - 464: diff 0.0 PASS
step 0 batch 1: max |P after Adam - golden| over 4192: diff 2.7755575615628914E-16 PASS
batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772: diff 4.440892098500626E-16 PASS
```

**Times** (program total, and seconds wall):

| | 1 thread | 4 threads |
|---|---|---|
| Flat (C4) | 27 s, 48 s wall | 44 s, 67 s wall |
| APL | 27 s, 59 s wall | 47 s, 80 s wall |

The two programs ran at once at each thread count, so the four-thread times are inflated by sharing the four CPUs.

**Housekeeping:** `git status` stayed clean. The runs' parser folders are removed. Their outputs remain under the scratchpad folder `reduction/mg/`.

## 5. What I could not verify

- **The full 40-check runs:** not run now, since they take minutes to tens of minutes. The record's four-thread full-check pass is from 2026-09-19, before many library changes.
- **One run per thread count.** A race could in principle hide in one run. The code reading above, not the runs, is the main evidence.
- **Compiled behaviour:** not testable, since microGPT does not compile (F-58). After the switch-over, the compiled path runs the same library code, so the same structure should hold there. That is an inference, not a measurement. On the compiled path, a race would come only from new code with a parallel `+=`. The code generator does not add `atomic` (skill, "Parallelism and mutable state").
- **The library under the views:** I did not audit every library operation that the views call (`PView`, `HeadsView` and the others) for hidden shared writes. In `step` the views only read `p`, and writes go to fresh arrays.
