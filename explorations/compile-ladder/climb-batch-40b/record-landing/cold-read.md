# Cold read of `record-landing/clean.txt`

Read with: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, the references `records.md`, `compiler.md`, `interpreter.md`, part of `library.md`, and grep hits in `gate.md` and `tests-running.md`. Nothing else: no record, history, git or report.

The file holds 42 entries: 40 facts and 2 positions (P-17, P-185), in the file's order below.

Some terms recur and are defined neither in the entries nor in the skill. Each entry that needs one says so:

- labels of the record's work: "decision D", "rung N", "array decision A, way A4", "forks M1 and M2", "probe 1";
- names from the code generator: "finder", "tuple-joining bridge", "override bridge", "principal member";
- "scratch tree" and "class-path shadow" (I read them as a throwaway copy of the tree, and a patched class put first on the class path);
- "the numeral's four numbers".

Three entries contradict the skill's references, which look older (F-341, F-481/F-443, F-486). Each is noted under its entry.

---

### 1. F-11 "The code generator boxes every number."

- **Established:** Compiled code represents every number as an object, so a compiled `RR64` loop has no primitive `dadd`/`dmul`. In Java stand-ins for microGPT's three kernels, boxed elements cost 6.3x (dot product), 6.5x (matrix product) and 2.6x (row lift) over `double[]`. In one small program's hot compiled loop, C2's escape analysis removes every temporary box, a helper's result passed straight into another helper included, as long as inlining reaches the box's constructor chain. What remains is one box per assignment to a mutable variable per iteration: 16 bytes for `ZZ32`, 24 bytes for `RR64`. In microGPT's compiled step, most boxes escape (an inference). A helper reached through `builtinPrimitive` allocates the same as one reached through the prelude's `import java` alias. None of the three kernels compiles against the prelude, which has no arrays. Against the one library, only the dot product compiles and runs (`OneLibraryDot.test`).
- **Conditions:** The escape-analysis result is from one small program, seen once while the prelude's numbers were traits, and not checked since they became value objects. It includes no timing. The multipliers come from Java models, not compiled Fortress. Removal holds only within C2's inline depth (F-302).
- **Consequence:** Boxing is a real cost until unboxing is built (P-17). HotSpot will not remove boxes that escape or that sit on mutable variables. The binding route of a helper does not change its allocation. Of the three kernels, only the dot product can be measured compiled today.
- **Evidence:** `javap`, C2's inlining log and JFR's byte counts on `perf-probes/helper-calls/HelperCalls.fss`, at a load of 20 to 25. The Java models were timed. No test checks either.
- **Could not resolve:**
  - "the prelude's `import java` alias": the skill describes a generated `import java` for `builtinPrimitive`, not an alias in the prelude. Unclear wording.
  - Whether the escape-analysis result still holds now that the numbers are value objects. The entry states it in the present tense but says it has not been observed since the change. Unclear wording, and it blocks relying on the 16-byte and 24-byte figures.
  - "row lift ... `rmsn`": `rmsn` is unexplained (RMS normalisation, I guess). This is model vocabulary and does not block.
  - "no test checks them": "them" can be the models or the observed boxes. Minor.
  - "scratch tree": not defined. I read it as a throwaway copy of the tree.

### 2. F-489 "In microGPT's compiled step, the library's matrix product ... takes about two thirds of the time."

- **Established:** In microGPT's compiled step against the one library, at one thread, `Matrix.mul` with its local recursive functions `mm` and `mma` takes 63 % (C4) and 65 % (C5) of the samples, its callees included. Its own two closures take 30 and 33 %: each call carries six boxed `ZZ32` indices, and each `do … also do` split allocates a task object.
  - By innermost frame:
    - the lookup of generic instances at a size opened at run time: 16 % of C4's samples (21 % of its step by difference), and 1.7 % / none in C5;
    - the array store: 13 and 16 %;
    - the library arrays' `get`/`put`, mostly `TransposedMatrix.get`: 6 and 7 %;
    - box construction: 10 and 15 %;
    - fork/join code: 12 %, although nothing forks at one thread;
    - other closures and range loops: 5 to 8 %;
    - type tests: 2.4 %, a floor;
    - transaction checks: 1.5 to 1.9 % sampled, 2.7 % by difference;
    - the program's own code: 1 to 1.6 %.
  - Allocation is about 52 MB a step (C4) and 39 MB (C5): boxes 53 and 61 %, task objects 25 to 27 %, tuples 6 to 10 %. GC takes about 1 %. A second probe agrees: boxes 9 and 15 % of the samples, 52 and 61 % of the bytes.
  - At four threads, fork/join code takes 28 to 30 %, and the step is 18 to 25 % slower than at one.
  - Verdict: the product's shape, and in C4 the lookup, cost more than boxing. Transaction checks are minor.
- **Conditions:** JFR credits code inlined into a method (type tests, the allocation fast path, interface dispatch) to that method. There was one recording per program and thread count. The programs carried F-488's changed vocabulary lines. The four-thread recordings ran at a load of 3.6 to 6.5 and are rough. The claims "most boxes escape" and "boxing costs more than its construction share" are inferences.
- **Consequence:** For compiled microGPT speed, fix the product's recursion shape (grain, closures, task objects) and C4's opened-size lookup (F-456, R-1460) before unboxing. Do not chase the transaction checks.
- **Evidence:** `perf-probes/microgpt-compiled/run.sh <tree> jfr` and `jfr-breakdown.py` on a scratch tree at `8f138278c7`. The shares "by difference" came from paired class-path shadow patches, over three rounds. The second probe was `perf-probes/unboxed-store/run.sh <tree> jfr` at `f3a61e53ab`, at a load of 18.7 to 23.3.
- **Could not resolve:**
  - "1.7 % and nothing in C5": the entry sets the "X and Y = C4 and C5" convention only at its first figure. Here I read "C5: 1.7 % sampled, nothing by difference". Unclear wording.
  - "the programs carried F-488's vocabulary lines": see entry 3. I cannot tell what was changed in the programs. Unclear wording.
  - "class-path shadows in pairs": "shadow" is not in the skill. I inferred it from `compiler.md`'s "instrumented copies ... ahead of the build on the class path". A concept I lack, but inferable.
  - "with every cost below it": I read this as "its callees included". Minor.

### 3. F-488 "Compiled against the one library, a microGPT training step takes about 150 to 200 times the pure-Java step."

- **Established:** One compiled training step at batch 1 (forward, backward and Adam) takes:

  | Threads | C4 | C5 |
  |---|---|---|
  | 1 | 27.7 ms | 20.7 ms |
  | 4 | 34.5 ms | 24.4 ms |

  The pure-Java step takes 0.135 ms in the same session (F-355), so the compiled step is about 150 to 200 times slower. The first step takes 2.2 to 3.6 s and the next two take 60 to 409 ms. The step is steady by about step 60 at one thread. So the two step times of a quick check are not the steady cost.
- **Conditions:** Each program had one vocabulary line changed to get past its compiled wall: C4 past R-1435, C5 past R-1436 (F-491). The figures are medians over steps 100 to 300 of a 300-step run, then over three rounds. One session, a scratch tree at `8f138278c7`, a load of 0.3 to 5 on 4 CPUs (higher in the four-thread runs). The figures are rough.
- **Consequence:** About 150 to 200x is the current gap to the Java baseline. Never judge compiled speed from the first steps or from a quick check. More threads are slower today.
- **Evidence:** `perf-probes/microgpt-compiled/run.sh <tree> session 3 300` and `java 5 10`.
- **Could not resolve:**
  - "each program carried one vocabulary line past its wall": I cannot tell whether a line was added to the vocabulary to work around the wall, whether the program ran one line beyond the wall, or whether that line changes what the step computes. Unclear wording, and it limits how far the figure describes the programs on `main`.
  - "a quick check's two step times": nothing I may read says that a quick check prints two step times. Minor.

### 4. F-18 "On the compiled path, the class loader `InstantiatingClassloader` makes the class of a generic instantiation at its first use, by rewriting the template's bytecode with ASM."

- **Established:** The loader makes the class of an instantiation at first use by renaming types in the template's bytecode with ASM. So a field of type `T` (`LT;`) becomes `LFRR64;` in `Box⟦FRR64⟧`, never `[D`: instantiation alone keeps numbers boxed.
  - Array elements live in a Java store that `PrimitiveArray` holds behind a trait, so element storage is chosen apart from the loader (F-333).
  - A size is part of the class name, as in `pNatMeth$Box⟦3⟧`. Inside the class, the size's descriptor is `RTTIsize.of("<n>")`.
  - No loader exists that would give an `RR64` instance a `double[]` field (way A4, left open by P-85), and none is measured.
  - The team left two traces of unboxing: a plan in `compiler/optimization/Unbox.java`, which says nothing of instantiation, and an empty `if (false)` stub in the loader that promises "all the magic expando-stuff".
  - Walk instantiates generics in its evaluator, not as classes.
- **Conditions:** Compiled path only. Seen in one probe's class files.
- **Consequence:** Unboxing will not come from instantiation as it is. It needs either way A4, which is open under P-85, or unboxing in the arrays' store (F-333). The team's `Unbox.java` is a plan only.
- **Evidence:** `javap` on "probe 1's" class files (`coordinator/array-design.md` section 9). The two traces were read in the code.
- **Could not resolve:**
  - "way A4 of array decision A, which P-85 leaves open": "array decision A" does not map to any P- entry I can see. The sentence itself describes A4, so the meaning survives. Unclear reference.
  - "probe 1": which probe is not said; only the pointer to section 9 is given. Unclear reference.

### 5. F-350 "Each path forks parallel work by a rule of its own ..."

- **Established:**
  - **Walk.** Tuple elements, operator operands and call arguments become tasks only where `TupleTask.worthSpawning` judges it worth it. Every block of a `do … also do … end` is always a task.
  - **Compiled: what forks.** Tuple elements, operands and call arguments fork only where `ParallelismAnalyzer` marks them; for function calls and dotted calls the whole argument tuple is marked (`CodeGen.evalArg`). Every group, a `do`'s arms included, runs through `CodeGen.genParallelExprs`. The first arm runs in place, and each later arm is offered to `BaseTask.forkIfProfitable`.
  - **Compiled: exceptions in a group.** Every forked arm is joined before an exception leaves the group. The exception that leaves is that of the first arm, in order, that threw. Arms not yet forked do not run. On a `VirtualMachineError`, arms that this thread forked and that have not started are taken back.
  - **Compiled: what the analyzer counts.** It marks nothing written in the prelude, so the prelude's reductions run in sequence (R-982). It marks a group where two or more elements are counted calls. A call counts where its function does work: it runs a `while` or `for` loop, a reduction or a comprehension, or calls a function of the component that does, recursion included. A function whose only work is a call to another component's function does not count; this is read in the code and untested.
  - **Ranges.** A `for` over a range without `seq` splits into `do … also do` blocks.
    - The one library, which walk runs, splits a `ZZ32` range only above `grainSize`, 16 elements, and splits a strided range down to single elements.
    - Compiled, each block after the first forks only if profitable.
    - The prelude's `parloop` splits down to `FORTRESS_LOOP_CHUNK` + 1 elements (1 by default, read at run time), and its reductions and comprehensions split down to single elements whatever that value. This is read in the code, and no run shows it.
    - So compiled against the one library, a reduction over more than 16 elements splits into two halves, passed as a call's two arguments, which can fork. This builds P-175.
  - **microGPT.** Its vectors are 16, 16, 4 and 4 wide, so their reductions fork on neither path (by reading). Compiled, every arm after the first allocates a task object, forked or not, even at one thread.
- **Conditions:** Compiled forking depends on the analyzer's count and on `forkIfProfitable` at run time. Walk's rule and the prelude's chunking were only read in the code.
- **Consequence:** Never depend on the order in which arguments are evaluated. Expect task-object allocation even at one thread. A reduction over 16 or fewer elements never forks.
- **Evidence:** `AlsoArmThrowsJoinsCompiled`, `CallArgumentsForkCompiled`, `GroupJoinsOnJvmErrorCompiled`, `ForkByWorkJUTest`, `ParRangeGrainWalk`. Walk's rule was read in `Evaluator.forDo`.
- **Could not resolve:**
  - "calls a function of the component that does, recursion included, wherever it is declared": "wherever it is declared" can mean anywhere in the component (top level, local, or in a trait or object), or even outside it. The next sentence rules out the second reading only by implication. Unclear wording.
  - Whether a dotted method call counts as a call that does work. The entry says only that its argument tuple can fork; `compiler.md` ("Traps") says it does not count. The entry is silent.
  - What walk does when an arm throws is not stated. Perhaps out of scope.
  - Density: five rules in one entry. Each reads clearly, but finding one takes the whole entry.

### 6. F-356 "In the fork/join shape that the library and the compiled runtime give parallel work, a Java model of microGPT's step with unboxed arrays runs 19 to 80 times slower than plain loops at the library's grains."

- **Established:** Take the Java baseline of microGPT (F-355), with unboxed arrays, and run its vocabulary as tasks on a `ForkJoinPool` in the library's shape: ranges stop splitting at 16, and the matrix product splits down to single elements. It is then 19 to 32 times slower than plain loops at one thread, 55 times at two and 80 times at four. With the product stopped at blocks of 16, it is 1.4 to 4.8 times slower. Threads only pay off from a product of about 128 by 128 with blocks of 64, or a dot product of about 260,000 elements with a grain of 1,024. microGPT's products are 16 by 16 to 64 by 16. So at microGPT's sizes the library's parallel shape costs time at every thread count, and the product's missing grain is the largest cost. The times are a floor for compiled Fortress of this shape, and the compiled step agrees in direction (F-489).
- **Conditions:** A Java model, not Fortress. Measured once on a shared machine of 4 CPUs. Every configuration passes the model's checks.
- **Consequence:** The matrix product needs a grain. Adding threads will not help at microGPT's sizes.
- **Evidence:** `java-baseline/run.sh steps`, `kernels` and `scale`.
- **Could not resolve:** Whether 1.4 to 4.8 spans the thread counts, as 19 to 80 does, is not said. Minor; otherwise clear.

### 7. F-358 "A compiled loop over two `Array1` of 1,000 `RR64` against the one library, in a scratch tree, ran about 45 times faster than under walk and of the order of 100 times slower than the same loop in Java."

- **Established:** The loop `s += a[i] b[i]` ran 5 million iterations in the program's own `seq` loop, against the one library. The library was switched in by hand in a scratch tree, before `main` had `FORTRESS_LIBRARY=one`.

  | Run | As timed | Without a one-line program's time |
  |---|---|---|
  | Compiled, as a process | 1.4 s | about 0.8 s |
  | Walk | 39.8 s | about 36 s |
  | Java over `double[]` | 7.5 ms cold, 4.4 ms warm | |

  Java models put boxing at 6 to 7x, which leaves a factor of 15 or more unexplained (inferred). The other costs, read in the bytecode: the read through the store's wrapper with its checks and `cast`, the range's closure on each iteration, and the transaction check and box on the accumulator, which the loop's closure captures. The run says nothing about microGPT's kernels. A loop of this shape runs untimed on `main` (`OneLibraryDot.test`).
- **Conditions:** Single hand runs, in different sessions at different loads. The JIT's warm-up is inside the 0.8 s, and the verifier was off. An order of magnitude only; no share of the cost was measured.
- **Consequence:** Do not quote the ratios as precise. The wrapper, the closure and the transaction check are costs beyond boxing.
- **Evidence:** `switch-rehearsal.md` section 5; `plan-review-2026-11-10.md` 7.3; `java-baseline/REPORT.md` section 7.
- **Could not resolve:** Nothing that blocks. Clear.

### 8. F-460 "A compiled mutable local keeps the transaction check, `BaseTask.inATransaction()`, only where a closure, a local function or a task names it, or where an atomic block of its scope names it and the access stands outside every such block."

- **Established:**
  - **How the scope is read.** `CodeGen.forLocalVarDecl` scans the local's scope once (`mutableLocalUses`). A mention in a function expression's or local function's body, in a `do` block of several arms, or in a node that the parallelism analysis marks worth a task, is a capture. Every access of a captured local keeps the check (`MutableTaskVarCodeGen`).
  - **Uncaptured locals.** An access inside an atomic block of the scope goes to the transaction, unchecked. If no atomic block names the local, every access goes to its cell, unchecked.
  - **The exception.** An access outside the atomic blocks, to a local that one of them names, keeps the check. A nested block's commit hands its writes to the enclosing transaction, not to the cell. Without the check, a function with such a local, called inside an outer `atomic`, spun forever in `Transaction.TXReadLocation`.
  - The scan errs toward keeping the check. This builds P-183.
  - **Effect.** `TxArray`'s loops drop from 9 and 8 checks to none. A `for` accumulator, which the loop's closure captures, keeps its check. Before the change, the checks were 64 % of `TxArray`'s loop over a `ZZ32Vector` (seven checks an element, 14.8 of 23.2 ns). One smoke timing after the change gave 8.03 ns an element, against 20.75 ns before.
- **Conditions:** Compiled path. The check kept at the exception is a worker's choice that the curator has not ruled on. The timings are a single smoke run under load.
- **Consequence:** To drop the check, keep a mutable local out of closures, local functions, `do` blocks of several arms and nodes that can fork. A `for` accumulator still pays it. Do not drop the check at the exception: it hangs.
- **Evidence:** `LocalTransactionCheckJUTest` (the bytecode); `LocalRevertsInAtomicCompiled` (one and four threads); paired shadow timings in `perf-probes/transactions/`.
- **Could not resolve:**
  - "The check at that access is a worker's choice, which the curator has not decided: the way that he chose gives it the plain cell access (the Detail's section)." "He" can be the curator or the worker. If it is the worker, the sentence contradicts the entry's own claim that the access keeps the check. If it is the curator, "has not decided" contradicts "the way that he chose". So I cannot tell whether a curator-chosen way, P-183 or another, says to drop the check there, nor what a worker must do if the question returns. **Blocks** the Consequence; unclear wording.

### 9. F-58 "Under the compiled checker against the one library, microGPT's Fable C5 and C4 (the flat program) have no error site, and the APL program has one, at its grammar's binding statements, with no declaration stopped."

- **Established:** The checker reports no error site in C4 or C5, and one in the APL program. A "site" is a reported error. A "stop" is a declaration that the checker ended with an internal error at a refused operator (R-1346). A stop is not a site.
  - C4: `FlatArrays`, `FlatData`, `MicroGptFlat` and `MicroGptFlatQuick` have 0 sites each, and nothing stopped. C5's four components do not crash, and the vocabularies have no sites.
  - APL: `FlatArrays2`, `AplMg`, `FlatData2` and `MicroGptApl` have 0 each. The one site is at `AplMgSyntax.fsi:1:2`, reported in `Gpt`'s step and in `adam`. The grammar writes each binding statement as a function expression applied in place. The checker accepts that form written by hand, since R-1428's fix, but refuses it once the grammar expands it (R-1441). Nothing is stopped.
  - The counts are floors: the checker stops reading a declaration at its first refusal, a `DECL-CRASH` counts as no site, and nothing of the APL step and Adam behind R-1441 is read.
  - Not sites: the numeral powers, and `1.0 s` beside a `ZZ32` value, which checks at `RR64`'s product (F-366).
- **Conditions:** Counted on `cbcf11f28c`, the sized programs (C5 on `d78f3e4b8f`). The APL site was seen again on "rung N's code". No test.
- **Consequence:** The checker no longer blocks C4 or C5. For the APL program, R-1441 blocks, and its fix may expose more sites in the step and Adam.
- **Evidence:** `plan-31/probes/model-closure/run.sh check`, counted by `sites.py`, as `f58.sh` runs them.
- **Could not resolve:**
  - "one site at `AplMgSyntax.fsi:1:2`, reported in the object `Gpt` (its step) and in `adam`": one site reported twice, or two reports counted as one? I read one place reported from two declarations. Two readings.
  - "decision D's sized programs", "rung N's code over decision D's prototype": the labels tie to no P- entry or commit here. Unclear reference; it does not block the fact.

### 10. F-487 "C4 and the APL program carry decision D's sized array types, and under walk their quick and full checks pass with today's values."

- **Established:**
  - **Where the sizes live.** They are the `nat` static parameters of one `object Gpt` in each program (`MicroGptFlat.fss:37`, `MicroGptApl.fss:49`), written once in `run`. The APL text is unchanged: the grammar's templates, glue, vocabulary and loader carry the sizes.
  - **C4's shape.** Its views form a chain (`view`, `next`), Adam is a top-level function, and training is `Gpt`'s method `train`.
  - **The vocabularies.** They bound each index parameter with `I extends Index` (P-156), and add the library's ring bound where an element type reaches `Vector` or `Matrix`. They declare every operation at sized types only; no unsized declaration remains (F-478).
  - **Walk runs.** Each quick check passes 7 of 7, each full check 40 of 40, and C5's check beside C4 14 of 14, at a difference of 0.0.
- **Conditions:** Arrays sized at run time stay unsized: `parseRow` takes `Array[\RR64,ZZ32\]`, `numbersOf` drops its count with `ignore`, and the corpus matrix has no size in its type (P-87). Seen on `cbcf11f28c`; no test.
- **Consequence:** Do not add unsized declarations back to the vocabularies; they are not needed. The loaders' unsized arrays are covered by P-87.
- **Evidence:** `mg-run.sh` in its full form, and `run-c5/fable/walk.sh ... MicroGptAgainstC4`, on `cbcf11f28c`.
- **Could not resolve:**
  - "decision D": which POSITIONS entry? P-87 is cited here only for "a loader's line", and in F-450 as "decision D's diff". Unclear reference.
  - "(P-87, a loader's line)": reads either as "P-87 lets a loader's line stay unsized" or as "P-87 is about one line of a loader". Two readings.
  - "the views are a chain (`view`, `next`)": what a view is, and what makes them a chain, is not given. Model vocabulary I lack; it does not block.

### 11. F-450 "C4's step and Adam, written with every array sized from the `nat` static parameters of one generic object instantiated at C4's numerals, run under walk with C4's values and check without error under the compiled checker against the one library."

- **Established:**
  - **The copy.** A probe's copy (`plan-39/probes/static-hyperparameters/c4s/`) declares `object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]`, makes it once as `Gpt[\16, 16, 4, 4, 27\]()`, and has the step and Adam as its methods.
  - **Its sizes.** Each is a parameter, arithmetic on parameters (`4 nEmbd`, `2 vocabSize nEmbd + ...`), a method's own size inferred from an argument (`step[\nat nb, nat np\]`), or a witness value made at those sizes (`N[\nb nHead\]`).
  - **Under walk.** The loss, the gradient and the Adam state equal C4's exactly, at a difference of 0.0. That holds with the weights read through a view whose shape each call writes (`MicroGptStatic`), or through nine named, typed views at static offsets (`MicroGptViews`).
  - **Under the compiled checker.** It reports no site in the copy's vocabulary, loaders or model. It does report errors planted at the ends of `step`, `adam` and the training loop, so it reads each body to the end.
- **Conditions:** The vocabulary is decision D's sized one, plus four edits, not about sizes, needed to reach no site. C4 itself differs (F-487).
  - Under walk, a generic method whose declared type does arithmetic on its own size stops where its object is made (R-1337). So the corpus keys take their size as a static argument.
  - Relations between sizes are checked only at run time, since no size solver is built (R-767). A view's shape is written at its call.
  - Compiled: the vocabulary and the model compile, the `File` import compiles (F-475), and a call at a size known only at run time runs (F-456). Whether a run reaches the step is not measured. A copy with no file reading reached the mask, the first matrix that `Gpt` builds; whether it passes the mask is not measured.
  - Seen at code equal to `690f0eaa69`; no test.
- **Consequence:** The static-hyperparameter route works under walk and passes the checker. A compiled run of it is unproven beyond the mask. A worker on this route must pass the corpus keys' size explicitly, and checks the relations between sizes at run time.
- **Evidence:** `c4s/walk.sh` on `MicroGptStaticQuick` and `MicroGptViewsQuick`, 17 of 17 each against C4. F-58's count command, with the folder's `sites.py`.
- **Could not resolve:**
  - "four more edits ... are needed to reach no site": are the edits in the copy, so that "no site" includes them, or still to be made? I read the former. Unclear wording.
  - "(P-87, decision D's diff)": this suggests that P-87 holds decision D, which conflicts with F-487's "(P-87, a loader's line)". Unclear reference.
  - "witness": I read a value whose type carries a size, as `compiler.md`'s `NatParam`/`N[\n\]`. Inferable.
  - "the corpus keys": a part of the loader I cannot identify. Model vocabulary; minor.

### 12. F-59 "`SUM` and `PROD` take their identity from their static argument, through the library's `additiveIdentity` and `multiplicativeIdentity`."

- **Established:** P-78 is built as a "witness `typecase`": a `typecase` over a value of type `() -> T`, with one arm per number type. Any other `T` falls to `else => cast[\T\](0)`, or `(1)`, which the compiled checker accepts. So under walk, an empty or filtered `SUM` over an additive group that is not a number type ends in `CastError` (R-436). An unwritten static argument is inferred by the checker (F-364, F-221) and by walk (F-228). C4 has no clause-form sum: its two sums, `∑ e` in `sm` and `∑ vm` in `Gpt`'s `step`, run over arrays. The team's tests and the library's own sites write the argument (F-285). `SUM e` over a collection, and `x DOT y`, need none (P-78); walk's `SUM <|1, 2, 3|>` is 6, at `ZZ32` (F-344).
- **Conditions:** The `CastError` is stated for walk, and only for a group that is not a number type.
- **Consequence:** Write the static argument. Do not rely on an empty or filtered `SUM` over a group that a program declares. The model's sums do not reach the fallback.
- **Evidence:** `WitnessIdentityRungG`, `InferBigOperatorUnwritten`, `InferBigOperatorSelfBound`.
- **Could not resolve:**
  - What the compiled path does for that empty `SUM`. The entry says "under walk"; `library.md` states the `CastError` without naming a path. Unclear by omission.
  - Why C4's lack of clause-form sums is in this entry. I infer "the model never needs the identity's fallback". Minor.

### 13. F-364 "The compiled checker instantiates a reduction that writes no static argument by its expected type, else by the type of its body, where the call as written is not accepted."

- **Established:** For `__bigOperator(BIG OP(), clauses)` with no static argument, `reductionApplication` first checks the call as written, where the big operator alone has an instance (a plain bound, or no static parameter). If that fails, or its type does not convert to the expected type, it tries the static argument as the expected type, then as the body's type. Each is tried only within the bound of the operator's one static parameter, and the first form that is accepted and converts wins. The elements convert to the instance.
  - A call's argument has no expected type where the call is accepted without one (P-51), so there a reduction runs at its body's type.
  - So `SUM`, `PROD`, `BIG MIN` and `BIG MAX` need no written argument for the checker, though the library still writes it (F-285).
  - Walk and the checker choose different instances at a method's return type, a field, a top-level variable and an assignment (R-1008).
  - A big operator with two or more static parameters is refused (R-1007). Where the bound names its parameter, an error in the body is reported as the operator's refusal (R-1015).
- **Conditions:** Compiled checker. Seen once, in copies with the argument removed: the library's two `BIG MIN` sites, its list comprehension, and C4's sum in `matOffset` before decision D.
- **Consequence:** In a program for both paths, write the argument at those four places. Write both arguments of `BIG MIN_MAX`. To see a body's own type error, write the argument.
- **Evidence:** `InferBigOperatorSelfBound`, with `InferBigOperatorExpectedType` and `InferBigOperatorUnwritten` still passing.
- **Could not resolve:**
  - "first checks the call as written, where the big operator typed alone has an instance": reads either as "checks as written only when the operator alone has an instance" or as describing the as-written check itself. I read the first. Two readings.
  - "refused (R-1007)": that this applies only when the arguments are unwritten comes from `library.md`, not from the entry. Minor.

### 14. F-73 "The compiled checker infers a generic call's static arguments with coercion."

- **Established:**
  - **A parameter that is a whole parameter type.** Where a type parameter is the whole type of each parameter it occurs in, as `pick[\T\](x: T, y: T)`, it takes the narrowest type that all its arguments convert into and that its bound permits. The candidates are the arguments' static types, their coercion targets, and the bound (only a trait other than `Object` or `Any`).
  - **A parameter fixed elsewhere.** If another argument fixes `T`, through `Box[\T\]`, a narrower argument at a `T` parameter converts: `scale(b, 3)` with `b: Box[\RR64\]` takes `T = RR64`. The expected type takes part too (F-78). Walk also infers with coercion, from run-time types (F-137). This builds P-74 and P-49.
  - **No expected type.** Numeral arguments meet by the join rule (F-380): `pickb(z, 1)` with `z: ZZ64` gives `ZZ64`. Where the rule finds no type, each numeral takes its default.
  - **Tuples and typed values.** The rule reaches the elements of a tuple at a tuple parameter (F-92): `pickb(u, -1)` with `u: NN32` gives `ZZ64`. Typed values of different number types also meet: a `ZZ32` and a `ZZ64` give `ZZ64`.
  - **A float numeral beside a typed value.** Where the candidates tie, the union instance remains and the value stays unconverted: `firstA(k, 2.5)` with `k: ZZ32` is at `OR(ZZ32,RR64)` (R-1444).
  - **Refusals.** A function argument whose parameter type is not written, as `fn x => x` (R-507), and a call beyond 64 combinations of candidate types (R-506).
- **Conditions:** Compiled checker. The tuple and typed-value cases are tested under the one library.
- **Consequence:** Mixed-width calls need no casts. Write the parameter types of a function argument. A float numeral beside a typed integer at one `T` gives a union, which is a defect.
- **Evidence:** `NatLitArgChecker`, `CoercionGenericFnCompiledRungC`, `InferCoercionShapes`, and the `one_library_tests` named.
- **Could not resolve:**
  - "Typed values alone of different number types meet as a type parameter's arguments do": the examples are themselves a type parameter's arguments, so the comparison is circular. I read "by the same join rule". Unclear wording.
  - "where the candidates tie": which candidates (`QQ` and `RR64`) is said only in F-380. Minor.

### 15. F-119 "The library declares `+`, `-`, `MIN` and `MAX` between an array and a number as sixteen generic declarations, the scalar extension, and declares `+` and `-` with a number also as two functional methods of trait `Vector`."

- **Established:**
  - **The sixteen.** Four operators in both orders between `Array[\T,I\]` and `T`, answering the unsized `Array[\T,I\]`. The same four between `Matrix[\T,n,m\]` and `T`, answering `Matrix[\T,n,m\]`.
  - **Bounds at `Array`.** `T` extends `Number`, plus `AdditiveGroup[\T\]` for `+` and `-`, `StandardMin[\T\]` for `MIN`, or `StandardMax[\T\]` for `MAX`. `I` extends `Index`.
  - **Bounds at `Matrix`.** `Number & MultiplicativeRing[\T\]`, plus `StandardMin` or `StandardMax` for `MIN` and `MAX`.
  - **At `Vector`.** `Vector` declares `+` and `-` with the vector first, answering `Vector[\T,n\]` (`FortressLibrary.fsi:1790-1791`).
  - **Missing at `Vector`, and why.** The number-first `+` and `-`, and `MIN` and `MAX` in either order. As top-level sized declarations, P-45's positional rule refuses them beside the unsized block (F-75). As functional methods, a number-first `+` breaks the Meet Rule beside the array's, unless the trait excludes `HasRank`. Both paths refuse `MIN` and `MAX` under a method condition on the trait's parameter (R-1342).
  - **At a number type that a program declares.** The two `Vector` methods run, and the eight `Matrix` declarations raise `CastError` (F-264).
  - Walk checks such overloads against the library's only on a cold cache (F-269). So a pass of `ArrayOperatorsBesideLibrary` shows that they coexist only from an empty cache.
- **Conditions:** Bounds read in `FortressLibrary.fsi`.
- **Consequence:** At a `Vector`, number-first operations and `MIN`/`MAX` come only from the unsized forms, answering `Array`. Avoid the `Matrix` forms at a program's own number type. Run coexistence tests from a cold cache.
- **Evidence:** The five tests named.
- **Could not resolve:**
  - "P-45's positional rule": what the rule says is not given here or in the skill. Needs P-45.
  - "excludes `HasRank`": `HasRank` is a library trait that is not in the skill. A concept I lack; inferable as "the trait of ranked arrays".
  - "The second imports the fixture": "the second" is the second test listed. Minor.

### 16. F-232 "The syntax tree's node hashes start from their class names, not from the JVM's identity hashes."

- **Established:** Every generated node's hash starts from the hash of its class name. makeAST's post-processing of ASTGen's output writes that start, and so do the in-repo generators. A field whose type holds an `Option` hashes through `NodeHash.of`, since the PLT `Option` classes hash by identity. So hash maps and sets of nodes, and the order of the apis in `StaticChecker.checkApis`, iterate in one fixed order, whatever got an identity hash earlier.
  - Two kinds of value still hash by identity, with the nodes that hold them: an inference variable's id, a bare `Object` (no output of the count stage depends on it), and walk's `_WrappedFValue` (R-430).
  - `DeclaredFunction`s, entries of the checker's index rather than nodes, hash by identity. But no ordered choice depends on them: not `ApiTypeExtractor`'s (F-370), not a call's choice of declaration (F-408), and not the code generator's choice of a bridge's candidates, which goes by place (F-354, F-483).
  - Two cold compiles under two hash modes give the same bytes (F-354).
- **Conditions:** Generated node classes, except as listed.
- **Consequence:** The checker's output order is stable, so a moved order is a real change. Do not make output order depend on collections hashed by identity.
- **Evidence:** `NodeHashJUTest`; `OmittedReturnTypeFromApi`.
- **Could not resolve:** Nothing that blocks. Clear.

### 17. F-455 "A compiled class holds the bridges of each of its supertraits, the first or a later one, and a dotted call of an inherited generic method calls the finder by the declaration's own name."

- **Established:**
  - **Later supertraits.** A trait's or object's class extends its first supertrait's class. For each other supertrait, it forwards that supertrait's declared methods (`dumpMethodChaining`) and writes the bridges that the supertrait's class holds (`laterSupertraitBridges`): the generic narrowing finders, the tuple-joining bridges and the plain narrowing bridges. Each goes to the lowest declaration below with the same parameter types, and for a generic one, the same bounds at the type's instance (P-45). So a call through any supertrait finds the type's declaration.
  - **Limit to own parameter types.** This holds only at a declaration's own parameter types: for overloads at different parameter types, no dispatch is written for one that comes through a later supertrait (F-490).
  - **Inherited generic methods and overrides.** A call of an inherited generic method names its finder as the declaration does (`genericMethodFinderName`). An override reached through a later supertrait is bridged at its own instance (`overrideBridges`).
  - **Ties.** Where neither candidate's return type is below the other's, the bridge goes to the first declaration by file, line and column. By reading, a type that the Meet Rule for dotted methods accepts never ties, so the one library's ranges of rank 2 and 3 keep no tie (F-89).
  - **Payload objects.** Their classes (the number objects and `FlatString`; under the one library also `Boolean` and `Char`) extend the payload class, so they inherit no supertrait's bridges and write them for every supertrait.
- **Conditions:** Compiled path. A declaration whose return type is not below the inherited one's is not bridged. The tie's choice has no test.
- **Consequence:** A call through a non-first supertrait works at the same parameter types. Dispatch among overloads through a later supertrait is still broken (F-490, R-1457).
- **Evidence:** The ten tests named.
- **Could not resolve:**
  - "finder" (generic narrowing finder, the finder that `genericMethodFinderName` names): not explained in the entry or the skill. A concept I lack.
  - "tuple-joining bridge", "override bridge": not defined. I guess a bridge between a tuple parameter's spread descriptor (`compiler.md`, F-378) and a joined one. A concept I lack.
  - "a declaration whose return type is not below the inherited one's is not bridged to where it is the only candidate": "bridged to where" is garbled. I read "not bridged, even where it is the only candidate". Unclear wording.
  - "the Meet Rule for dotted methods": the skill names the Meet Rule, and the Meet Rule for Functional Methods, but not this one. Inferable.

### 18. F-372 "The code generator writes each inherited method once into a trait's or an object's class, from the lowest type that declares it, with a forwarder to a body that an imported api's trait holds."

- **Established:**
  - **Once, from the lowest type.** The code generator leaves out a declaration whose method a strictly lower type declares again at the same parameter types, `self` aside.
  - **Gathering for dispatch.** A dispatch method's gathering compares declarations as schemas over each trait's own bounds, not at the instance. So the choice is a relation between two declarations, not the order of the gathered list, and P-47's library shape (`MAX` in `StandardMinMax`, `StandardTotalOrder` and a type below) loads.
  - **Api bodies.** A method that an imported api's trait declares without `abstract` counts as a body in that trait's class. So a trait that is not first in an `extends` clause still gives its body, plain, generic or functional, through a forwarder. The export rule guarantees that the component has the body.
  - **Diamonds.** By `traits.tex:584-590`, an object that reaches a method along two paths, one through a trait that declares it again, inherits both, and the lower one runs. The code generator writes this and the checker accepts it, for self-typed generic traits too (`lowerByReceiver`).
  - **`self` not first.** A functional method with `self` not first is written once, not again beside the dispatch method of its name, so the class loads. Its dispatch method reads each argument at its own local (F-399).
- **Conditions:** Compiled path.
- **Consequence:** A redeclaration in a diamond runs the lower declaration. A non-abstract api method gives its body even from a later supertrait.
- **Evidence:** The five compiler tests.
- **Could not resolve:**
  - "forks M1 and M2 of `coordinator/CLIMB-BATCH-31.md`, section 3; the report's decisions 1 and 3 say how each reading is built": the entry names two readings but not what they are, nor whether a choice between them is still open. Unclear reference.
  - "A dispatch method's gathering still compares ...": "still" relative to what? Minor.
  - The title's "a body that an imported api's trait holds": an api holds no bodies. The text explains that a non-abstract api declaration counts as one. Minor.

### 19. F-483 "A dotted method's signature in the compiled overloading check is its plain receiver and its parameters, a one tuple-typed parameter read as the tuple's elements."

- **Established:** `OverloadingChecker.toMethodArrows` builds a dotted method's signature as the receiver followed by the parameters, with the type's static arguments put in.
  - A single parameter of a tuple type of two or more elements, without varargs or keywords, is spread into its elements (`tupleParamSpread`).
  - A self-typed trait's receiver is read at its plain trait type, and the self type is kept only for the exclusion test (P-157). A trait with a `comprises` clause keeps its self type (R-1438).
  - So `m(x: I)` at `I = (ZZ32, ZZ32)` beside `m(a: ZZ32, b: ZZ32)` is caught: 'Invalid overloading of m in object Both'. Hence no valid program reaches a bridge tie (F-455).
- **Conditions:** A parameter of type `()` is not spread (R-1439). A generic trait's two methods that meet only where its parameter is a pair are accepted (R-1440).
- **Consequence:** Do not overload a dotted method on a tuple parameter against its spread form.
- **Evidence:** The refusals seen in the two `XXX` tests; the members read in `OverloadingChecker.scala`.
- **Could not resolve:**
  - "meets the Meet Rule for dotted methods, 'Invalid overloading of m in object Both'": "meets" normally means "satisfies", but the quoted message is a refusal. I read "is caught by the rule". Two readings, unclear wording.
  - "a trait with a `comprises` clause keeps its self type (R-1438)": the row marks a gap, but whether the gap is the keeping itself is not said. Minor.

### 20. F-250 "Inside a declaration, the compiled checker reads a `where` clause's trait constraint `X extends B` as a bound of `X`."

- **Established:**
  - **Calls.** A constraint on a declaration's own static parameter is added to that parameter's bound in the declaration's arrow, so calls are checked against it. A method's condition on its trait's or object's parameter bounds that parameter in the method's body. A call that breaks a function's own constraint is refused (`g("s")`).
  - **Overloading.** The overloading check reads such constraints as bounds on the own static parameters of functions, functional methods and methods, but not on a trait's parameter or a clause's own variable. So:
    - two overloads that differ only in clauses over excluding traits are valid;
    - a declaration with the clause beside the same one without it is valid;
    - `f[\T\](x: T) where { T extends A }` beside `f(x: B)`, for unrelated `A` and `B`, is refused, as walk refuses it.
  - **Past the checker.** Such pairs stop the code generator where they share a static parameter's name (R-1212), can die in a compiled run (R-537), and an object's two such methods fail to load (R-1389).
  - **Abstract methods.** The abstract-method check reads the constraint too, so a method under a `where` bound implements an abstract method that has the bound in its header, and runs compiled. Walk refuses that object (R-1395).
  - A static argument written at a top-level call is not checked against the bound (R-470). F-256 covers dotted calls, a type's use and `comprises`.
- **Conditions:** Compiled checker; the limits listed.
- **Consequence:** A test of such a pair asserts the checker's answer, not a run.
- **Evidence:** The tests named.
- **Could not resolve:** "beside the same one without it": I read "the identical declaration minus the clause". Minor; otherwise clear.

### 21. F-318 "Under walk, the load check reads an own generic beside a functional method of a generic trait on their declared domains, as two own generics."

- **Established:** Where walk's parameter-by-parameter check refuses a function with its own static parameters beside a functional method of a generic trait (the method has none of its own), walk reads the pair again as two own generics (`genericPairValid`), with the trait's static parameters standing for the method's. In `domainsExcludeTogether`'s meet, the `self` of a directly self-typed trait reads as `C[\X\] & X`, and excludes a type where either part does. Directly self-typed means a parameter `X` bounded by the trait at `X`, with no `comprises` clause or one that lists only `...`.
  - So a program's generic operators between an array of a number type and a number load and run beside a self-typed additive group's own, as compiled.
  - Two cases keep the refusal (R-999, R-1221): a trait that is self-typed through another trait, and a method with static parameters of its own.
  - Walk applies no extender rule of P-146 (R-893).
  - A top-level function more specific than such a method is refused (F-486).
- **Consequence:** Programs can declare generic operators between arrays and scalars beside the library's algebra under walk.
- **Evidence:** `ExclusionVectorScalarWalk`, `ExclusionArrayScalarLibraryShapeWalk`, `GenericBesideTraitMethodInsideWalk`, and the refusal `ExclusionVectorScalarOverlapWalk`.
- **Could not resolve:**
  - "own generic": used here before F-252 defines it. I read "a declaration with static parameters of its own". Minor.
  - "extender rule of P-146": what P-146 says I took from `interpreter.md` (an extender of `T[\A\]` must be an `A`). Minor; clear.

### 22. F-486 "Under walk, the load check refuses a top-level function, plain or generic, more specific than a functional method of a trait in the same component."

- **Established:** Walk refuses, at load, a top-level function, plain or generic, that is more specific than a functional method of a trait in the same component, whether or not the trait has static parameters. The message is 'the top-level function is more specific than the functional method', as the checker's, since the specification makes such a function a static error. A pair that another rule refuses keeps that rule's message ('fails the Return Type Rule'). The check runs after every other reading of the pair (`traitMethodPairValid`, then `topLevelInsideFunctionalMethod` through `refuseTopLevelInsideMethod`).
- **Conditions:** Beside a library trait's method, such a function loads, and a call runs the method (R-1425), because walk checks a program's operator against the library's only on an empty cache (R-342). A top-level function that overlaps a self-typed trait's functional method, with neither more specific and no declaration at their meet, loads (R-1446).
- **Consequence:** Do not write such a pair. Beside a library method it slips through under walk.
- **Evidence:** The four tests named.
- **Could not resolve:**
  - **Conflict with the skill.** `interpreter.md`, "What walk checks", says walk loads a top-level function more specific than a functional method (R-1385), and refuses it only where the function and the program's trait both have static parameters. This entry says walk refuses plain and generic functions, trait generic or not. I take the entry as newer, but a worker who reads both cannot tell.
  - "since walk checks a program's operator against the library's only on an empty cache": this implies that from an empty cache walk would refuse the pair beside a library method. `interpreter.md` says walk loads it beside `FortressLibrary` regardless. Two readings of the cold-cache case.
  - "a program's operator": the entry is about functions in general. Minor.

### 23. F-252 "Under walk, where the parameter-by-parameter check refuses two declarations with static parameters of their own, or a declaration beside a generic trait's functional method that declares none of its own, the load check reads the pair again on its declared domains, by the No Duplicates, Return Type and Meet Rules."

- **Established:** "Own static parameters" means a generic function, a generic object's constructor, or a functional method with static parameters in a type that has none. Walk's load check proceeds as follows.
  - **The parameter check.** It first compares two overloads parameter by parameter. A pair that it finds excluding loads, except a plain declaration inside an own generic's domain where the two differ only at object types, which it reads on declared domains (F-375).
  - **The first step's shortcut.** Two generic functions with matching static parameters (name, kind, bounds) are compared at one shared symbolic instantiation, and two instances of one generic object count as object types that cannot be extended, so they exclude. Thus `o[\T\](x: P[\T\])` and `o[\T\](x: Q[\T\])`, with `P[\T\] excludes { Q[\T\] }`, are found excluding, although a type that extends `P[\ZZ32\]` and `Q[\String\]` has both.
  - **Withdrawal.** Walk then re-reads such an exclusion over each declaration's instances, and withdraws it where the instances do not exclude; that pair is refused (`GenericOverloadInstancesApartWalk`). It keeps the exclusion in three cases:
    - the static arguments can never be equal;
    - the pair still excludes with its static parameters renamed apart;
    - every generic type that both extend forces equal arguments. So `Array` and `ImmutableArray` exclude at all instances, through `ReadableArray`.
  - **Re-reading refused pairs.** A withdrawn pair is read on its declared domains, like a refused one. A refused pair is re-read over all its instances, and loads if it meets the three rules.
  - **Pairs with functional methods.** An own generic beside such a functional method reads as two own generics (F-318), and so do two generic traits' functional methods. A plain declaration beside such a method reads as plain beside own generic, with the self type of a self-typed trait's method "read on either side".
  - **Ordered pairs.** A pair that the parameter check orders is re-read only for No Duplicates (F-274). F-275 has the Return Type Rule.
  - **Instances at ground arguments.** Plain declarations at `Tg[\3\]` and `Tg[\4\]` are refused (R-416). Generic ones load where the whole-type reading finds them apart (F-258); `h[\I\](a: Array[\RR64,I\])` beside `h[\J\](a: Array[\ZZ32,J\])` loaded once, untested.
  - **The Meet Rule's search.** Walk looks for a third, covering declaration only where each position is equal, a static parameter, or matching instances of one generic type (R-539). It makes each type parameter afresh under its bounds, so F-bounds are read and two such bounds can meet.
  - **Others.** Nested pairs over sizes load (`SymbolicNat.unifyStaticArg`). A pair that excludes when read whole loads if neither declaration has its own `where` (F-258, R-787). A varargs pair keeps the refusal (F-257).
- **Consequence:** This tells which generic overload pairs walk loads; for example, do not rely on overloads at `Tg[\3\]` and `Tg[\4\]`.
- **Evidence:** The many tests named.
- **Could not resolve:**
  - "and two instances of one generic object as two object types that cannot be extended": I cannot tell whether this is part of the shared-instantiation reading or a separate rule for objects. Unclear wording.
  - "with the self type of a self-typed trait's method read on either side": "on either side" can mean "on whichever side the method is" or "on both sides". Two readings.
  - Density: about ten rules in sequence. Readable, but a worker looking for one rule must rebuild the order of steps.

### 24. F-258 "Walk and the compiled checker read exclusion between two declarations, one or both with static parameters, over the whole parameter type, by existential reduction."

- **Established:** A value in both declared domains has, at each position, one instance of each generic type that the parameter types there are or extend. So the static arguments of those instances are equal. The domains exclude where these equalities cannot all hold, or where, at the instance they force, some position excludes.
  - **Walk.** The Meet branches of `genericPairValid`, and of `validOnDeclaredDomains`'s generic-beside-plain reading, ask `domainsExcludeTogether`. It reads bounds, but not `where` clauses, varargs or lists of different lengths. At the forced instance, it calls two types that still mention a static parameter apart only if no instance can meet:
    - an object type, against a type that neither it nor its supertypes may be;
    - two traits separated by `excludes`;
    - a `comprises` clause, read only for a parameter of two or more bounds, where one bound's closed clause lists only types that exclude the other type or another bound (R-713).
  - **Walk and F-bounds.** Walk reads an F-bound at an object in the parameter's place and at its supertypes (`boundAtLeaf`), so `RR64` does not exclude `T extends { Number, MultiplicativeRing[\T\] }`. Walk then applies the Meet Rule and refuses an overlap that fails it.
  - **The checker.** `OverloadingOracle.excludes` asks `TypeSchemaAnalyzer.emptyED` besides `subtypeED`: "the reduction's first premise alone, its bounds not read". `meetEmptyWithBounds` reads each static parameter at the top of the meet as its bounds (F-277). On the interpreter's library, `emptyED` was never reached: `subtypeED` showed all 691 tested meets empty.
  - **Agreement and difference.** Both paths agree on a pair of type parameters with excluding bounds. They differ where one declaration has a `where` clause (walk refuses, the checker accepts, R-787), and on a pair that walk's parameter check reads apart and the checker refuses (R-788).
- **Consequence:** Overloads told apart by generic arguments are judged alike on both paths, except for the two differences. A `where` clause on one of them makes walk refuse.
- **Evidence:** The tests named.
- **Could not resolve:**
  - "`emptyED` beside `subtypeED`: the existential reduction's first premise alone, its bounds not read": which of the two is "the first premise alone", and what the premises are. A concept I lack (the premises of existential reduction), and unclear wording.
  - "They differ on such a pair one of whose declarations has a `where` clause": "such a pair" can be the excluding-bounds pair just named, or any pair that excludes read whole, as `interpreter.md`'s R-787 bullet says. Two readings.
  - "reads bounds where `mayBeEqual` and `meetParams` read them": vague. Minor.

### 25. F-339 "Both paths fold an expression of numerals alone exactly into a numeral before the checker."

- **Established:** The fold (`INTEGERLITERALFOLDING`, after `PRETYPECHECKDESUGAR`) is in walk's phase order and in the orders of `typecheck` and `desugar`.
  - **What folds.** Exactly: `+`, `-`, `DOT`, `TIMES`, juxtaposition, `/` by a nonzero numeral, `^` by an integer numeral, prefix `-`, `|x|`, `MIN`, `MAX`, the comparisons, and `DIV`, `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE` and `MINMAX` over integers.
  - **What is left.** The wrapping, saturating and bitwise operators, the shifts, a division by zero, and a possible `-0.0`. Powers fold only within limits (exponent magnitude at most 4096, exponent times the base's bits at most 65536), and `CHOOSE` only within its limits. `p.0 / d` folds only where both are exact doubles. An integer base at a negative exponent is left (F-262).
  - **Results.** An integer numeral, a decimal, either negated, `n / d`, `p.0 / d`, or a boolean. So under walk `2147483647 + 1` is 2147483648 and `0.1 + 0.2` is `0.3`.
  - **Quotients against the one library**, where an integer `/` gives a `QQ`:
    - At a declared `RR64` or `RR32`, the checker converts a folded `n / d` by the type's own `/` on the two numerals, so it rounds once.
    - At a parameter, the quotient is placed like a typed binding, rounded at compile time if wider than the type's precision, and ranks as a coercion. So `ovq(7/2)` runs `ovq(x: QQ)` rather than `ovq(x: RR64)`.
  - **Negative constants.** One with a radix point (folded to `-(0.5)`) converts as the numeral `-0.5` at a binding, an assignment, an argument and a return type of a library number type, but not in a tuple assignment (R-1375). Walk refuses it at `RR32` (R-1443). At a program's own type, it reaches the type only through a coercion from `RR64`.
- **Conditions:** Against the one library, a folded quotient is a `QQ` value at a call with two or more candidates, at a join and at an array literal's element: `k(7/2)` runs `k(x: Any)` (R-1452). The fold's `p.0 / d` is refused where `d` is beyond `ZZ32`'s range (R-1456).
- **Consequence:** A test of fixed-width arithmetic must use typed operands. In overloaded calls, expect a folded quotient to be a `QQ`.
- **Evidence:** `NumeralFoldWalk`, `LiteralFoldCompiled`, `NumeralFoldJUTest`, and the others named.
- **Could not resolve:**
  - "`p.0 / d`": the notation is not explained. I read "a radix-point numeral with zero fraction, over a numeral `d`". Minor.
  - "at a program's own type it reaches the type only through a coercion from `RR64`", with tests named `...Refused`: is this the intended rule, or a gap? No row is cited. Two readings.

### 26. F-341 "Walk's numeral is its default, carrying the numeral's four numbers, and converts from them where its place fixes a type."

- **Established:** Under walk, a numeral is a value of its default type that also carries the numeral's "four numbers". An integer numeral is a `ZZ32`, `ZZ64` or `ZZ` by its value; a radix-point numeral is the nearest `RR64`; there is one value per site.
  - **At typed places.** At a typed binding, an assignment, a field, a parameter, a declared return type or a coercion, walk converts through the place type's coercion from `NaturalNumeral` or `RadixPointNumeral`. The four numbers are bound as numbers that convert where they stand, a `ZZ` where nothing fixes a type (F-407), with one result per site and type.
  - **Folded constants.** A folded constant at a library number type converts from its exact value, outside the coercion. A folded integer quotient is carried with default `QQ`, and converts at these places, a parameter and an array's `init` parameter included.
  - **Refusals when the place runs.** A numeral out of range, rounding to infinity at `RR32` or `RR64`, at a type with no coercion from it, or outside the coercion's `where` clause.
  - **Stored numerals.** A stored numeral (`y = 0.1`) keeps only its default value.
  - **At the default.** Where walk takes a radix numeral's default (an untyped binding, a parameter or varargs element whose type fixes none, a functional method's `self`, a dotted call's receiver), it refuses one that rounds to infinity at `RR64`.
  - **Joins.** A join of numerals alone (`if`, `case`, `typecase`, `label`, `try`) gives the taken numeral at the narrowest default among all branches, read from the tree. A folded quotient joins at `QQ`, between `ZZ` and `RR64`.
  - **Dispatch.** A numeral fits at its default, unless its own coercion reaches a strictly more specific declaration (F-366). If nothing fits, only the coercions from its own type count, and a tie reads it at its default. A type parameter fixed by numerals takes the narrowest default (F-344).
  - **Examples.** `q: QQ = 0.1` is 1/10. `h = 0.5` is `true` for `h: QQ = 1/2`, by `QQ`'s `=`.
  - **At load.** Walk refuses a numeral type written as an extended type, a `comprises` entry, a static argument, a return, variable, field or value-parameter type, a static parameter's bound, or a `typecase` arm's type.
  - **Function expressions.** A function expression's body converts at its declared return type: `fn (u: ZZ32): RR64 => 8` gives the `RR64` 8.0.
  - This builds P-173 under walk.
- **Conditions:** A typed join keeps the taken numeral's default (R-1317). An infinity binds silently at a local of type `Any` or `Number`, or in an untyped tuple (R-1453). A folded quotient whose denominator is beyond `ZZ32` is not converted at a float type (R-1451).
- **Consequence:** Bind a numeral at its typed place to get the exact conversion. Passing it through an untyped variable loses it.
- **Evidence:** The walk tests named.
- **Could not resolve:**
  - "the numeral's four numbers": the entry does not say what they are. `library.md` shows `NaturalNumeral[\n, r, v\]` (three) and `RadixPointNumeral[\n, m, r, v\]` (four). A concept I lack.
  - The sentence "a folded constant at a library number type converts from its exact value, outside the coercion, a folded quotient of integer numerals, which walk carries as a numeral whose default is `QQ`, at each of these places, a parameter and an array's `init` parameter among them" is a run of appositives. I cannot be sure whether the folded quotient is an example of the folded constant or a second subject. Unclear wording.
  - **Conflict with the skill.** `interpreter.md` says `fn (u: ZZ32): RR64 => 8` answers the `ZZ32` 8 (R-1384). This entry says it answers the `RR64` 8.0. I take the entry as newer.

### 27. F-448 "Against the one library, the compiled checker types an array literal of numerals, alone or beside typed elements, at its expected array type's element type where one reaches it, else at the type at which its elements meet."

- **Established:**
  - **Element type.** A numerals' array literal, alone or with typed elements, takes the expected array type's element type if one reaches it, else the type where its elements meet (F-380). So `[k 2 3]` for `k: ZZ32` is `ZZ32`, and `g: RR64[3] = [0 1 3]` and `q: QQ[2] = [0.5 1.5]` are accepted, as walk binds them.
  - **Places accepted.** As a tuple element at a tuple type that names an array type (a checker-only test). With a negated numeral, under both `compile` and `typecheck`. As an argument at a parameter of a wider element type, placed at that type: `sumA([1 2 3])`.
  - **A typed array place.** At a declared array-typed place, each element converts and the literal takes the place's type (`m: RR64[2] = [k 2.5]`).
  - **Quotients.** A folded quotient element stays a `QQ`, so `b: RR64[2] = [1/2 1]` is refused (R-1452).
  - **Written static arguments.** Read as P-185 says: the element type alone, or the whole list checked against lower bounds of 0 and the counted sizes, with the quoted refusal on a mismatch.
  - The code generator has no case for array literals, so they are only typechecked (R-1245).
- **Consequence:** Array literals are checker-only on the compiled path, so test them with `typecheck`. Write `0.5` rather than `1/2` in a float literal.
- **Evidence:** The checker-only tests named.
- **Could not resolve:** Nothing that blocks. Clear.

### 28. F-380 "On the compiled path a numeral converts where it stands: at the expected type where one reaches it, else at the type at which the results of its join, or the elements of its array literal, meet."

- **Established:**
  - **At an expected type.** Where the type has a coercion from the numeral type (a return type, a typed binding, a parameter, or the static type of an `if`'s other, typed branch), the checker applies that coercion to the numeral itself, not to its default. So the code generator folds a constant, and a numeral out of range is a static error. This holds in every result position: a block's end, also after a local declaration, a `case`, a `typecase`, a `label` and its exits, a `try`, and an `atomic` or `tryatomic` expression, inside the transaction. It holds too for each numeral element of a tuple or an array literal.
  - **With no expected type.** One rule applies, which also serves type-parameter inference (F-73), tuple arguments and array literals: the narrowest type, among the typed values' types and the numerals' defaults and coercion targets, that every typed value is substitutable for and every numeral converts into. Numerals alone meet at their narrowest default.
  - **A float numeral's tie.** A tie between its conversions, into `QQ` and `RR64`, is read as `RR64`: `k: ZZ32` beside `2.5` meets at `RR64` in a join and in an array literal. At a type parameter that a typed value fixes, the union stands instead (R-1444).
  - **No type found.** Each numeral takes its default: a `typecase` selector of `String` beside `1` reaches the `ZZ32` clause.
  - **Typed values alone.** They meet by the rule in an array literal and at a type parameter (`ZZ32` and `ZZ64` give `ZZ64`), "since a numeral coercion's domain excludes every type but a numeral type".
  - **Quotients.** A folded quotient in a join is a `QQ` value (R-1452).
  - **Libraries.** The rule holds against both libraries at a join, and against the one library at tuple arguments and array literals.
  - **Defaults where no type reaches.** A numeral that ends a block after a local declaration or local function takes its default. So do the numerals that end a `try`, and the elements of the numeral tuples of a `case`, a `try` or an atomic expression at an untyped tuple binding. A `typecase` selector fixes no type (F-342). The code generator stops at `tryatomic` (R-353).
- **Consequence:** Declare a type to get a numeral at a chosen type; otherwise expect its default or the meeting type.
- **Evidence:** The tests named.
- **Could not resolve:**
  - "since a numeral coercion's domain excludes every type but a numeral type (`CoercionOracle.rejects`)": I cannot see how this explains why a `ZZ32` and a `ZZ64` meet at `ZZ64`. Perhaps it means that numeral coercions are ignored when typed values meet. Unclear wording.
  - "Typed values alone meet by the rule too in an array literal and at a type parameter": does that exclude a join of typed values? Two readings.
  - "So, where no type reaches, ...": the "So" does not follow from the sentence before it. Minor.

### 29. F-354 "Two cold compiles of one source by one build of the compiler give the same class files, and no run has compared the compiles of one source by two builds."

- **Established:** Identical classes come out under the default identity hashes and under `-XX:hashCode=0`, because the code generator writes in fixed orders:
  - a dispatch method's tests, a trait's forwarders and the closure-table fields, by name, then line and column;
  - a type's narrowing bridges within a name, and a generic call's finder, by place;
  - a dispatch method's inference of a static parameter, by the parameters' order.

  A change of the compiler makes a new build, so a comparison of jars across builds is unmeasured; the order tests are the check.
  - **The pitfall.** A loop over a set of `Functional`s, of triples holding them, or of `TypeStructure`s iterates in identity-hash order. Sort it before it writes bytes.
  - **Place order.** It compares absolute file names (`CodeGen.java:1361-1369`), so where a program's declaration meets the library's, the order depends on where the program sits on disk (read in the code).
  - **Closure-table ties.** A tie of name, line and column keeps the order of the sets that hold them. Only an orphaned functional method, cloned for an `opr` parameter, could make one (read in the code).
  - **Incomparable arms.** Dispatch tests two incomparable arms in `ARM_ORDER` (name, static parameters with bounds, return type, line and column, file name). So for a pair that the checker wrongly accepts (R-918), the method that runs does not vary between builds (read in the code).
- **Evidence:** Measured once with build `5b42143876`: two cold compiles, one in each hash mode, of `CompilerBuiltin` (241 classes) and of the one library's 14 components (2,194 classes). No class differed.
- **Consequence:** Sort any set whose iteration writes bytes. Do not compare jars across builds as evidence.
- **Could not resolve:**
  - "finder", in "a generic call's finder where two declarations give its schema": "finder" is undefined (see F-455), and "give its schema" is unclear. A concept I lack, and unclear wording.
  - "an orphaned functional method, cloned from another file's trait for an `opr` parameter": a mechanism I do not know. An edge case; minor.

### 30. F-376 "A compiled dispatcher casts an arm's result to its range where the range is one of its static parameters, or where the arm's declared return type names the arm's own static parameters or its trait's."

- **Established:** The dispatcher that `OverloadSet` writes (`generateCall`, `castArmResultToRange`) casts an arm's result to its range, the dispatcher's declared return type, where that range is a static parameter, which the class loader instantiates. It also casts the result of an arm whose return type names the arm's own or its trait's static parameters to the range, not to the arm's return type, which names a class that the dispatcher's class does not have. So a generic declaration beside one on an object type verifies at every instance, and `CovariantCollection`'s `APPCOV` and F-136's generic arms run.
- **Conditions:**
  - A dispatcher without a principal member casts nothing.
  - R-699's arm dies at the call.
  - At R-538's call, the instance follows the value's run-time type.
  - `namesStaticParameter` reads only type and size references, so a `bool` or `opr` parameter in a return type is missed. No compiled run reaches such an arm (R-307, R-1366; walk runs them, R-1367).
  - At `Box[\Square\]`, `OverloadReturnObjectDomain`'s call fits both `keep[\T\]` and `Box`'s `keep(self)`. By F-408, the checker takes `keep(self)`; this is read, not seen in a run.
- **Consequence:** Generic-beside-plain overloads verify compiled. Generic arms over `bool` or `opr` remain uncovered.
- **Evidence:** The tests named.
- **Could not resolve:**
  - "principal member": not defined in the entry or the skill. A concept I lack, and it blocks the first limit.
  - "at R-538's call the instance stays the one that the value's run-time type gives": whether that is wrong is not said without the row. Minor.

### 31. F-436 "The code generator writes bridges by which a class answers at an inherited method's descriptor whose return type a declaration of the type narrows."

- **Established:** A narrowing, override or tuple-joining bridge to a declaration of the type's own forwards to it "at the type's own static parameters". An object's class answers at every inherited dotted method's or getter's descriptor whose return type a declaration of the same name and parameter types narrows (`generateForwardingFor`, `narrowingBridges`). Compiled path, both libraries.
- **Conditions:** The object pass leaves out:
  - generic methods, whose finders every class gets from `laterSupertraitBridges` for each supertrait whose class it does not extend (F-455);
  - functional methods;
  - pairs whose types name a static parameter.
- **Consequence:** Covariant returns of dotted methods and getters work on objects, except in those cases.
- **Evidence:** The four tests named; read in `CodeGen`.
- **Could not resolve:**
  - "forwards to it at the type's own static parameters": either "instantiated at the type's parameters" or "using the type's names for them" (two of the tests are named `...ParameterName`). Two readings.
  - "override bridge", "tuple-joining bridge", "finder": not defined (see F-455). A concept I lack.

### 32. F-443 "Against the one library, a program on the compiled path can die at run time, give another value, or be refused by the checker, where walk runs it."

- **Established:**
  - **Dies at run time:**
    - `ExportAlignedMembersWalk.fss`, with `IndexOutOfBoundsException`, not traced (R-1442);
    - `AnyList`'s `||` of two lists with different element types (R-1430);
    - `m[:] := n` on two matrices of one shape, whose bounds compare unequal (R-1435, caused by F-490);
    - a call of a generic type's generic functional method whose own static argument names one of the type's parameters (R-1436, F-474);
    - a generic function with the body `cast[\T\](())`, whose class fails verification as it loads (R-1459).
  - **Gives another value:** an object that reaches a trait's more specific overload through a non-first supertrait runs the wider body (R-1457, F-490).
  - MicroGPT's three programs stop at such walls (F-491). Calls at an opened size have limits of their own (F-456).
  - **Refused by the checker:**
    - a `List`'s or `PureList`'s open-range subscript `l[#]` (R-1273, R-1159), while a string's `s[2:]` runs;
    - a `List`'s range subscript `l[1#2]` (R-1283);
    - a call whose receiver's static argument names one of the method's own static parameters (R-1458);
    - a program that imports `QuickCheck` (R-1233);
    - a numeral at a parameter whose trait type its default extends, as `AnyIntegral`, beside a declaration that a coercion reaches (R-1277);
    - a call that leaves a self-bounded type parameter unfixed, as `emptyOf()`, which walk leaves open and runs. Which reading holds is the curator's to decide (R-1432).
  - **Accepted by the checker, stopped by the code generator:** a numerals' literal at a parameter of a wider element type (R-1245).
  - A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time; no program shows it (R-995).
  - A rehearsal of the library switch met its walls one behind another, so fixing one can expose the next.
- **Evidence:** Each row's reproducer. R-1430 and R-1432 at step 7 of climb batch 40's gate; R-1435 at decision D's probe, once R-1300 was fixed; R-1442 in batch 40b's compiled suite. R-1283 has no reproducer, and no program shows R-995.
- **Consequence:** This is the list of known walls before the switch-over. Write compiled tests that avoid them, or `XXX` tests that name them. The `emptyOf()` case awaits the curator.
- **Could not resolve:**
  - "has two names at run time" (R-995): two JVM class names, or two `ilkName`s? Unclear wording; no program shows it.
  - "wall": `compiler.md` defines a code-generator wall narrowly (`sayWhat` or `CompilerError`). Here "wall" also covers run-time deaths and refusals by the checker. Two readings of a defined term. Minor.
  - **Conflict with the skill.** `compiler.md` says R-1300's program "can die at run time with `IllegalMonitorStateException`". This entry's evidence says "once R-1300 was fixed". The skill looks stale; this does not block the entry.

### 33. F-456 "A compiled call that opens a value to its size instantiates the called function when the call runs, at the size read off the value."

- **Established:** Compiled path, both libraries. A call "opens" a value where the checker opens, at the call, a value of a trait whose `comprises` clause lists a type at a `where`-clause size (F-270).
  - **How the call runs.** The code generator loads the callee's template when the call runs (`RTHelpers.loadClosureClass`, as a dispatch method's generic arm does). It reads the opened size's descriptor off the argument that carries it, and pushes the other static arguments' descriptors; a static parameter of the enclosing generic goes through `CONST.RTTI`.
  - **Naming.** No class name holds the opened size. A type that names it is written at its nearest supertype that does not.
  - **What runs.** `array[\E\](n)` at a size computed at run time (through `reflect(n)`), at ranks 1 to 3; a list that grows; ten programs of the compile ladder (`V01Vec`, `V20Heads`, once, at `ac5c0f3140`); and a tuple element type.
- **Conditions:**
  - Shown by runs: a value that the call returns at a type naming the opened size dies at a later dotted or functional call (R-1369). The checker refuses such a call as a juxtaposition operand (R-1370).
  - Read in the code: an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, or at a varargs parameter, keeps the class named by the size and dies at load.
  - Each call makes its instance table afresh, so every call misses (R-1460; its cost in F-489).
- **Consequence:** Arrays sized at run time work, but do not use a size-typed value that such a call returns. Do not name an `E$RTTIc` class, which does not exist; push `CONST.RTTI⟦E⟧`, which instantiation rewrites.
- **Evidence:** `NatOpenRun`, `OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`.
- **Could not resolve:** "opens a value to its size" is not defined in the entry. I took it from `compiler.md`'s `comprises` bullet: a fresh size at a call. Inferable; otherwise clear.

### 34. F-474 "A generic functional method of a generic trait or object compiles as a template over the type's static parameters followed by its own, and a call names it at the receiver's instance of the type's."

- **Established:** The method's wrapper class (`CodeGen.functionalMethodWrapper`) is generic in the type's static parameters, then the method's. `forFunctionalRef` and `forFnRef` prepend the receiver's static arguments where a call gives fewer than the schema needs, and leave a call that already gives all of them as it is. So these run: an object's own such method (`glue[\nat e\](self, b: Bx[\r,e\])` in `Bx[\nat p, nat r\]`), one inherited by an object, and an override in a generic subtrait.
  - **Not reached.** Such a method with `self` not first in a plain trait (R-594), and one overloaded beside a plain declaration (R-724).
  - **A call's own static argument naming a type parameter.** As in C5's `a v` in `Gpt.step`: `Blocks`' `juxtaposition[\nat e\]` at `e := c`, beside `Blocks`' own `c`. The call dies at run time, on both libraries, within a component or across (R-1436).
  - **The reverse.** Where the receiver's static argument names one of the method's own parameters, the checker refuses the call, and walk runs it (R-1458).
  - **Under walk.** A call that writes the method's own static argument runs where the method is the only declaration of its name (`glue[\4\](a, b)` gives 3), and stops beside a top-level function of that name (R-1445).
- **Consequence:** C5's step dies compiled at this call. Avoid the pattern in compiled code until R-1436 is fixed.
- **Evidence:** `GenericObjectFunctionalMethodCompiled`, `GenericTraitGenericFunctionalMethod` and its `Link` test, `GenericTraitFunctionalMethodOverride`. Runs of `BxSameCap.fss` and `XXXGenericFunctionalMethodReceiverArgOwnName.fss` on `f3a61e53ab`.
- **Could not resolve:**
  - "names one of the type's static parameters": either the argument is that parameter (the same symbol), or it merely has the same name (a clash). The example ("`e := c` beside `Blocks`' own `c`", and the file `BxSameCap`) suggests a name clash, in which case renaming would avoid it. The entry does not say. Unclear wording; it **blocks** the Consequence (is there a workaround?).
  - "keep a call's arguments that are already the schema's every one": garbled. I read "leave a call alone when it gives all of the schema's arguments".
  - "Under walk, such a call that writes the method's own static argument": "such a call" is either R-1458's shape or any call that writes the argument. Two readings.

### 35. F-481 "A compiled RTTI's lazy initialisation passes its first error to the program with its class and message."

- **Established:** Compiled path, both libraries. The exception handler that `CodeGen`'s RTTI class writer emits for `lazyInit` covers only the code inside the monitor, and exits the monitor before it throws again (`aload 0; monitorexit; athrow`). So the first error reaches the program with its own class and message, where it used to surface as `IllegalMonitorStateException`.
- **Evidence:** R-1300's program, with only this change, printed `StringIndexOutOfBoundsException` at `instantiateTupleRTTI`, where the base printed `IllegalMonitorStateException`. The test `TupleStaticArgDispatchCompiled` passes once R-1300's factory is fixed too (F-268).
- **Consequence:** An error out of lazy initialisation now shows its real cause.
- **Could not resolve:**
  - "passes once R-1300's factory is fixed too": I cannot tell whether that factory is fixed now. F-443 says "once R-1300 was fixed", which suggests it is, but this entry reads as if the test might still fail. Unclear wording.
  - **Conflict with the skill.** `compiler.md` still says that R-1300's program dies with `IllegalMonitorStateException`.

### 36. F-482 "A generic method call's string of static arguments is made at load wherever a static argument names a type variable or a size, also inside a tuple or an arrow, so a whole array prints compiled."

- **Established:** Compiled path, both libraries. `CodeGen.isSymbolic` reads the whole static argument. So where an argument names a type variable or a size, even nested in a tuple or an arrow, the call's static-argument string, from which the closure's class is named, is built at load by `Naming.hashMethod` and `RTHelpers.symbolicLdc`. An example is `ReadableArray1`'s `asString`, which calls `mapReduce[\String\]` on an `Indexed[\(ZZ32,T),ZZ32\]`.
- **Conditions:** `AnyList`'s `||` of two lists with different element types still dies (R-1430).
- **Consequence:** Printing a whole array works compiled.
- **Evidence:** `OneLibraryRunArrayAsString`: `"" u` for `vector[\RR64,3\](1.5)` equals walk's `[0#3][ 1.5 1.5 1.5 ]`.
- **Could not resolve:** In the example, the written static argument is `String`. The `T` inside a tuple is in the receiver's type, presumably prepended as F-474 describes. The entry does not say which argument is symbolic. Minor; otherwise clear.

### 37. F-484 "A field's initial-value expression names only the fields declared before it, on both paths."

- **Established:** The disambiguator walks an object declaration's or object expression's members in order. In a field's initial value, it refuses the field's own name and the name of any later field, whether or not a top-level name has that name: 'Variable n is not defined here: ...'. Methods see every field. Inside an object expression's initial values, its own field shadows the enclosing object's field of the same name. So a compiled constructor never reads an unset field this way, and walk refuses such a program at load.
- **Consequence:** Order fields so that each initial value uses only earlier ones.
- **Evidence:** The four tests named.
- **Could not resolve:** "shadowing a top-level name or not": I read "refused even when a top-level variable of that name exists". Minor; clear.

### 38. F-492 "Under `FORTRESS_LIBRARY=one`, three of the compiled checker's walks of an api enter its `grammar` declarations, and the generated Scala `Walker` rebuilds a template gap of a concrete class from its null fields."

- **Established:** Three walks of an api enter its `grammar` declarations: `TypeWellFormedChecker.walk`, its `parameterTypeSpans` finder (reached where the api writes a numeral type), and `assertAfterTypeChecking`'s `outFinder`. The disambiguator, by contrast, "stops at" a grammar declaration.
  - **Why it crashes.** A `TemplateGapId` has null `apiName` and `text`. The `Walker` reaches it through `SParam`, matches it as `SId`, and rebuilds it as `new Id(info, null, null)`, which throws. A gap of an abstract class, such as an `Expr` gap, matches no case and passes.
  - **Effects.** `fortress compile` of a program that imports a grammar api with an `Id` gap (`fn i => b` for `i:Id`) crashes (R-1063), and so does the APL program's link (F-491). The same walks cause R-291 (`outFinder` answers `()` for a template's node) and R-1202 ('Unbound type').
  - Without the selector, R-288 stops a grammar earlier.
- **Consequence:** The APL program cannot be compiled until these walks skip grammar declarations or the `Walker` rebuilds gaps correctly.
- **Evidence:** The stacks of R-1063's program and of `probes/finder/GrammarNumUse.fss` on `f3a61e53ab`. The probe's `GrammarApiTemplatesUse.test` fails on the tree. The `Walker`'s cases were read in the code.
- **Could not resolve:**
  - "template gap", "`Id` gap", "`Expr` gap": the skill only says that grammars are expanded. I read a gap as a template's placeholder, typed by a node class. A concept I lack, but inferable.
  - "the disambiguator stops at a grammar declaration": either "does not descend into it", as I read from the contrast with the three walks, or "halts with an error there". Two readings.

### 39. F-493 "A template's gap written in parentheses loses them in the expansion, on both paths."

- **Established:** At a template's parse, `ExprFactory.makeInParentheses` gives a `TemplateGapExpr` an `ExprInfo` without the parenthesized flag. At expansion, `Transform.forTemplateGapOnly` returns the gap's value as it is. So the APL binding template `(fn n => (r))((e))` arrives as `(fn n => (r)) e`. The checker's rule for an applied function expression needs a parenthesized argument, so it does not fire: the function expression is checked alone and refused (R-1441), while the same form written in a program checks. Walk passes the APL quick check 7 of 7, with or without the probe's patch. This is R-290's mechanism for a parenthesized gap; R-290's whole-template cases have another site, not yet found.
- **Consequence:** R-1441 is fixed by keeping the parenthesized flag on gaps; walk is unaffected.
- **Evidence:** The probe's `GrammarParenGapUse.test` fails on the tree with R-1063's patch alone. The two places were read in the code.
- **Could not resolve:** In the example, the inner `(r)` keeps its parentheses while `((e))` loses both pairs. By the mechanism stated, `(r)` should lose its pair too. Either the example abbreviates, or `r` is not a gap. Unclear.

### 40. P-17 "Unboxed doubles and arrays of unboxed doubles are required: without them the revival misses its point." (position)

- **Decided:** The curator makes unboxed doubles, and arrays of unboxed doubles, a requirement of the revival. The reason: a language meant for high performance cannot box its numbers. Today every `RR64` is an `FRR64` object, and Java models put boxed elements at 2.6 to 6.5 times `double[]` on microGPT's kernels (F-11). How arrays store doubles is P-84's decision.
- **Applies:** The compiled path's representation of `RR64` values and arrays of them. No limit in time or scope is stated.
- **Requires:** Do not treat boxing as an acceptable end state. Design toward unboxed `RR64` values and `double[]` storage, with array storage as P-84 decides.
- **Unfinished:** All of it. The code generator emits no primitive `double` arithmetic (`compiler.md`). The loader gives no instance a `double[]` field (F-18). Arrays are not yet stored as `double[]` (`compiler.md`: "The code generator does not build it yet").
- **Could not resolve:**
  - "doubles": `RR64` only, or also `RR32` and the integer types, which box too (F-11)? Unclear scope.
  - "unboxed doubles": in which places? Locals, fields, parameters, returns, across calls? Unclear scope.
  - "How arrays store doubles, as `double[]`, is P-84's decision": either "P-84 decided `double[]`" or "whether to use `double[]` is P-84's to decide". `compiler.md` ("is to be stored as an unboxed `double[]`") supports the first. Two readings.
  - "required": by when? Before the switch-over, or for microGPT's target? Not stated.

### 41. P-185 "An array literal's written static arguments may give its element type alone ... or the array type's whole list ..., where the list's lower bounds and sizes match the literal's own." (position)

- **Decided:** An array literal may write its static arguments in two forms:
  - the element type alone: `[[\RR64\] 1 2 3]`;
  - the array type's whole list (the element type, then the lower bound and size of each axis): `[[\RR64, 0, 3\] 1 2 3]`. It is accepted only where it matches the literal's own lower bounds, which are 0, and its sizes, which are counted from the elements. So `[[\RR64, 0, 4\] 1 2 3]` and a lower bound of 1 are refused. At rank 2 the list has five arguments: `[[\ZZ32, 0, 2, 0, 2\] 11 12; 21 22]`.

  Walk and the compiled checker are to accept the same forms. The reason: the specification gives the syntax, `[ [StaticArgs] RectElements ]`, but not its meaning, and the team wrote both readings. Ryu's walk test of 2008 writes the element type alone; her checker case of 2009 reads the whole list, tested only against stand-in array traits. Since the bounds and sizes can be derived from the literal, the list is accepted where it agrees with them.
- **Applies:** Array literals with written static arguments, on both paths.
- **Requires:** Accept both forms on walk and in the checker, and refuse a whole list that disagrees with the literal.
- **Unfinished:** The checker side is built (F-448). Walk's state is not stated: "are to accept" suggests it may not accept the whole list yet. The code generator has no case for array literals at all (R-1245).
- **Could not resolve:**
  - Whether walk already accepts the whole-list form. The status is not stated.
  - What happens if the elements do not convert to the written element type. Not stated; minor.
  - Lists of other lengths, such as the element type with only some axes: refused by implication. Minor.

### 42. F-342 "The compiled checker converts a numeral where nothing fixes a type into its default."

- **Established:** The checker types a numeral by its numeral type: `Types.INT_LITERAL` and `FLOAT_LITERAL` name `NaturalNumeral` and `RadixPointNumeral` under both libraries, and the prelude declares them too (F-79).
  - **The default.** Where nothing fixes a type (an untyped binding, `Any`, `Object`, `Number`, an unbounded type parameter, a receiver, a result without a declared return type, a `typecase` selector), a numeral becomes a `ZZ32` (a `ZZ64` or `ZZ` by its value), or an `RR64` with a radix point.
  - **Getters.** A getter on a numeral or a folded quotient is the default type's. `(2.5).asRR64` is `RR64`'s; with the one library, `(1/256).asRR64` is `QQ`'s.
  - **Inference and joins.** Numerals alone at a type parameter take the narrowest default, and so do `if` and `try` branches that end in numerals alone (`either(true)` gives a `ZZ64`). In choosing a call's declaration, the conversion into the default ranks as no coercion (F-408). Array literals: F-448. Ties: F-366.
  - **Static errors.** A numeral at a bounded number type, out of range or rounding to infinity there, is a static error, also as a tuple element and in the result positions of an `if`, a `case`, a `do` or a `try`. Where nothing fixes a type, a radix numeral that rounds to infinity at `RR64` is refused, 'The numeral ... rounds to infinity in RR64.', as P-173 says. Against the one library, such a numeral is accepted as an operand of `RR64`'s `+` or prefix `-` (R-1449).
  - A program's type with no coercion from the numeral type refuses a numeral.
  - **Writing the numeral types.** They may be written only as a coercion's or an operator's parameter type. The checker refuses one at another declaration's parameter, where walk loads the function and fails only at a call (R-1406).
  - A numeral coercion's four numbers are `ZZ`s where nothing fixes a type (F-407).
  - This builds P-173's checker, P-174's rule on writing the numeral types, and "P-174's four numbers except at a call and across components".
- **Consequence:** Declare a type to avoid the default. Write the numeral types only in a coercion's or an operator's parameters.
- **Evidence:** The tests named; source in `KindEnv.getType` and `CoercionOracle.buildCoercion`.
- **Could not resolve:**
  - "P-174's four numbers except at a call and across components (F-407)": I read "built, except at a call and across components, where they are not". What "the four numbers" are is not said (see F-341). A concept I lack, and unclear wording.
  - Otherwise clear.

---

## Summary, one line per entry

1. F-11: mostly clear. Unresolved: whether the escape-analysis result still holds since numbers became value objects; "the prelude's `import java` alias".
2. F-489: clear in substance. Unresolved: "carried F-488's vocabulary lines"; "1.7 % and nothing in C5".
3. F-488: unresolved: "carried one vocabulary line past its wall", so I cannot tell what was changed in the programs.
4. F-18: clear. Unresolved labels: "array decision A, way A4", "probe 1".
5. F-350: clear but dense. Unresolved: "wherever it is declared"; whether a dotted call counts as work.
6. F-356: clear.
7. F-358: clear.
8. F-460: blocked. "the way that he chose gives it the plain cell access": who "he" is, and whether the check must stay at that access.
9. F-58: clear. Unresolved: one site or two in `Gpt` and `adam`; the labels "decision D", "rung N".
10. F-487: unresolved: "decision D" maps to no P- entry; "(P-87, a loader's line)" has two readings.
11. F-450: unresolved: whether the "four more edits" are in the copy; the "decision D"/P-87 reference.
12. F-59: clear. Not stated: the compiled path's behaviour for an empty `SUM` over a group that is not a number type.
13. F-364: clear. "first checks the call as written, where ..." has two readings.
14. F-73: clear. "typed values alone meet as a type parameter's arguments do" is circular.
15. F-119: clear. P-45's positional rule and `HasRank` are not explained.
16. F-232: clear.
17. F-455: blocked on concepts: "finder", "tuple-joining bridge" and "override bridge" are undefined; the limit "not bridged to where it is the only candidate" is garbled.
18. F-372: clear. Forks M1 and M2 are named, but their readings are not said.
19. F-483: "meets the Meet Rule ..., 'Invalid overloading'" reads as either satisfies or is refused.
20. F-250: clear.
21. F-318: clear.
22. F-486: contradicts `interpreter.md` (R-1385); the cold-cache case beside a library method has two readings.
23. F-252: readable but dense. Unresolved: "two instances of one generic object as two object types"; "read on either side".
24. F-258: unresolved: "`emptyED` ... the existential reduction's first premise alone"; the referent of "such a pair".
25. F-339: clear. Unresolved: the `p.0 / d` notation; whether the own-type limit is a rule or a gap.
26. F-341: one garbled sentence (the folded constant and the quotient); "four numbers" undefined; contradicts `interpreter.md` on `fn (u: ZZ32): RR64 => 8` (R-1384).
27. F-448: clear.
28. F-380: unresolved: "since a numeral coercion's domain excludes ..." does not explain the claim; whether typed values meet in a join.
29. F-354: clear. "finder" is undefined.
30. F-376: blocked on a concept: "principal member" is undefined.
31. F-436: unresolved: "at the type's own static parameters" has two readings; the bridge kinds are undefined.
32. F-443: clear. Unresolved: "two names at run time" (R-995). The skill's R-1300 text is stale.
33. F-456: clear.
34. F-474: blocked. "names one of the type's static parameters": the same symbol or the same name, so I cannot tell whether renaming avoids R-1436.
35. F-481: unresolved: "passes once R-1300's factory is fixed too", fixed now or not. Contradicts `compiler.md`.
36. F-482: clear.
37. F-484: clear.
38. F-492: "template gap" is a concept I lack; "the disambiguator stops" has two readings.
39. F-493: the example `(r)` keeping its parentheses contradicts the stated mechanism.
40. P-17: scope unclear (which number types; which places are unboxed); "is P-84's decision" has two readings; no milestone.
41. P-185: clear. Walk's current state is not stated.
42. F-342: clear. "P-174's four numbers except at a call and across components" is unclear.
