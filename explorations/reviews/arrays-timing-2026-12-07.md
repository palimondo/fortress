<!-- When the array work starts, now that microGPT's slice comes first: the review behind one ask to Pavol, the curator, on review-queue items 634, 229, 230 and 37, with a primer, each part's ground and need, seven ways numbered for an answer such as "3b", and the recommendation last, written on 2026-12-07 by a delegated Opus worker for the coordinator from the record and the tree at `main` `2458c7dbd`. Read only: nothing was built or run. Paths are under `explorations/` unless they start with `Library/`, `ProjectFortress/`, `Specification/` or `.claude/`. What the review infers, and no source states, is marked "(inferred)". Corrected at the curator's word of 2026-12-07 for the compiled path's transaction costs and for what runs compiled today, from the record and the tree at `main` `cfe681c7a`, read only (section "Corrected on 2026-12-07"); that correction was lost with the container before its push, and was redone in place on 2026-12-08. -->

# When the array work starts

*For Pavol. The ask: when do the array design and the model's sized types come, now that microGPT's slice comes first? Answer with a way's number, such as "3b".*

## Corrected on 2026-12-07

*You pointed out that the cost on the compiled path is the software transactional memory, and that the record holds it. This review had weighed speed by boxing alone, from Java models that have no transactions. The correction counts the transaction costs, and corrects what runs compiled today.*

- **What was missing.** microGPT opens no transaction, but its compiled code pays for the transactional memory all the same. The code cannot know whether a transaction is open, so it asks before every read and write of a mutable variable (R-641), and the array store asks before every read and write of an element (`ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/FortressArrayStore.java:35-57`). Outside `atomic` the answer is always no.
  - The variable check is measured: 64 % of a compiled loop over an array with mutable locals, so the loop runs 2.8 times as fast without it (`perf-probes/transactions/REPORT.md:22`). That is the largest share of a compiled loop that the record has measured.
  - The element check has no measurement.
  - Section 1.3 gives what each array decision and the transaction work buy, alone and together, and where the record has no measurement.
- **What runs today was understated.** The library's own `DOT` on two `Vector[\RR64,4\]` and a `SUM` over two vectors already run compiled, untimed and not gated (the ladder's rungs 8 and 9). The matrix is the wall (section 1.3).
- **The ways do not change.** They are the same seven. The transaction work is not an array decision. Its first step, no check on a local variable that no closure captures, needs none of the answers of items 634, 229, 230 and 37, so it adds no way here (section 2.6). Three ways gain a cost (section 3):
  - 2a and 3a need item 509, the store inside transactions, before microGPT compiles, since decision A brings it;
  - 4b decides item 509 by default, at its way (a), against P-169's reason, unless it is asked before climb batch 39.
- **The recommendation does not change: 3b.** With the transaction costs counted, decision A is still not the first lever (section 4).
  - The largest measured lever, the check on a plain local, needs no array answer.
  - Decision A's own share of the transaction cost, the element check, is item 509's answer, and has no measurement.
  - A, B, item 509 and the step that keeps an unboxed accumulator out of a cell change together in phase 6, as 3b keeps them.
- **Two additions.** Way 3's preparation gains a timed pair: the library's `DOT` and `SUM` over vectors, with and without the check (section 3). And an item for removing the check on a plain local variable is owed, the next ask after this one (section 2.6).
- **What changed in the text.** "In short", the first kind of work; section 1.3, its first point and its last; section 2.4, decision A's need for speed; section 2.6, one finding, and two pointers fixed since; section 3, each way's line for speed, the pieces of work, the asks under 2a and 2b, way 3's preparation and cost, and way 4b's cost; section 4, all but "Against waiting on asks". The correction's own citations are at `main` `cfe681c7a`.

## In short

- You asked: "How far are we from starting the work on arrays? ... Do I need to review some ...? Or can you like let me know when do you start working on arrays?"
- The array work is of three kinds. The first kind starts in the next batch. The other two wait for your word on when.
  - **The library's arrays, compiled as they are.** The library's own matrices made to run on the compiled path, every number still boxed; its vectors' `DOT` and `SUM` already run there, untimed (section 1.3). This is climb batch 39, the batch after the two runs of climb batch 38 now in flight (`coordinator/PLAN.md:49-58`). None of the four array items is needed for it.
  - **The model's sized types (decision D).** Sizes written in microGPT's own types, so that the checker can check its shapes. microGPT cannot compile without them (the ladder's walls 7 and 9, below).
  - **The array design (decision A and three open questions), then decision B.** An unboxed store, a Java `double[]`, under the library's arrays; then arithmetic on bare doubles.
- PLAN puts decision D and the array design in phase 5, right after climb batch 39's milestone (`coordinator/PLAN.md:109-116`). Your decisions put them "after the switch-over" (P-85, P-87). The switch-over's last step, the prelude's deletion, now comes last, after the model (P-33). So the record holds two orders, and PLAN keeps both until you choose (`coordinator/PLAN.md:109`; item 634).
- Phase 5 can start after about 4 to 6 runs: climb batch 38's two runs, then climb batch 39's 2 to 4. At about two days a run, that is about 1.5 to 3 weeks (inferred; section 3).
- What you need to review now: this one question. The other parts can come one at a time, in the order of section 4.

## 1. A primer: the array work, and why it waits

### 1.1 Words used below

- **The one library**: the interpreter's library. Since your decision of 2026-11-17, microGPT's slice first, the compile command reads it beside the compiler's prelude when `FORTRESS_LIBRARY=one` selects it (P-33; F-381). This review calls that "the selection".
- **The prelude**: the compiler's own three library files, `CompilerLibrary`, `CompilerBuiltin` and `CompilerAlgebra`, which you see as a bootstrap to remove (P-37). It has no array type (F-11; R-305).
- **The switch-over**: the move of the compiled path onto the one library. Its last step holds the names, the move of the compiled tests and the prelude's deletion (`coordinator/PLAN.md:62-64`).
- **A box**: a number wrapped in a heap object. On the compiled path every `RR64` is an `FRR64` object (F-11). **Unboxed**: the bare JVM `double`.
- **A store**: the object that holds an array's elements. Today every store of the library's arrays holds boxes, in a Java `Object[]` (`ProjectFortress/LibraryBuiltin/NativeArray.fss:15-25`; F-333).
- **A size in a type**: a number that a type carries, a `nat` static parameter. `Vector[\RR64,16\]` is a vector of 16 `RR64` numbers. `Matrix[\RR64,27,16\]` is 27 rows of 16. The compiled checker checks sizes before the program runs (P-40). `Array[\RR64,ZZ32\]` is an array of `RR64` indexed by one `ZZ32`. Its type holds no size: it is **unsized**.
- **A rank-3 array**: an array indexed by three numbers, such as microGPT's attention, one 16×16 plane for each head.
- **Decision D**: the sizes in microGPT's own types, shown to you as a diff of the model's lines (P-87).
- **Decision A**: how an array of a number type, made through the library's generic array traits, gets its unboxed store, `RR64`'s `double[]` first (P-84, P-85).
- **Decision B**: where the arithmetic runs on bare doubles (P-85). PLAN puts it in phase 6, microGPT fast (`coordinator/PLAN.md:128`).
- **The array design's three questions** (P-85): how the array factory chooses the store of each element type; whether the store also keeps the size as a field; whether a factory for a size known only at run time returns the unsized `Array`.

### 1.2 microGPT's arrays, in Fortress

First, a matrix times a vector.

- A matrix is a table of numbers. A 2×3 matrix has 2 rows of 3.
- A matrix times a vector multiplies each row with the vector, element by element, and adds the products. So each row's length must equal the vector's length. These are the inner sizes.
  - `[1 2 3; 4 5 6]` times `[1 1 1]` gives `[6 15]`: two rows, so two numbers.
  - The order matters. `[1 1]` times `[1 2 3; 4 5 6]` adds the rows and gives `[5 7 9]`. Now the vector needs 2 numbers, not 3, and the result has 3.
- The library writes the rule into the type. Its declaration, with the element's bound left out (`Library/FortressLibrary.fsi:1940-1941`):

  ```
  opr DOT[\T, nat n, nat m\](me: Matrix[\T,n,m\], v: Vector[\T,m\]): Vector[\T,n\]
  ```

  `m` comes twice: the matrix's columns and the vector's length. That is "the inner dimensions match", checked before the program runs.

The flat microGPT program, C4, takes its shapes from one table (`run-c4/src/MicroGptFlat.fss:17`, `:35-36`). The token table `wte` is 27×16: 27 tokens, 16 numbers each. Attention's `wq` is 16×16. The feed-forward's `f1` is 64×16. One model line (`run-c4/src/MicroGptFlat.fss:55`):

```
m0 = x3 f1^T
```

`x3` holds a row of 16 numbers for each position. `f1^T` is `f1` turned on its side, 16×64. The product, written by juxtaposition, gives 64 numbers for each position. The two 16s are the inner sizes.

Today C4 writes its arrays unsized. A vector function (`run-c4/src/MicroGptFlat.fss:22`):

```
rmsn(x: Array[\RR64,ZZ32\]): Array[\RR64,ZZ32\] = x / SQRT (epsilon + (x DOT x) / |x|)
```

Its vocabulary, `FlatArrays`, makes its arrays with the library's factory for a length known only at run time (`run-c4/src/FlatArrays.fss:14`):

```
vec(n: ZZ32, f: ZZ32 -> RR64): Array[\RR64,ZZ32\] = array[\RR64\](n).tabulate(f)
```

`array[\RR64\](n)` makes an array of `n` numbers, and `tabulate(f)` puts `f(i)` at each index `i`. The result's type holds no size.

Walk runs this. It chooses each call by the objects at run time, and those are the library's `Vector` and `Matrix` (`reviews/array-design-ways.md:46`). The compiled checker sees only the types, so it refuses the library's sized `DOT` on an unsized array (F-58). Decision D's diff writes the size in (`reviews/decision-d-diff.md:58-59`):

```
rmsn[\nat s\](x: Vector[\RR64,s\]): Vector[\RR64,s\] = x / SQRT (epsilon + (x DOT x) / |x|)
```

`[\nat s\]` makes `rmsn` generic in the length `s`. The body does not change. On 2026-09-29 the diff took 21 model lines out and put 29 in, with no operator changed (`reviews/array-design-ways.md:81`).

### 1.3 The three kinds of array work

1. **The library's arrays, compiled as they are, boxed.** The compiled ladder ran 53 microGPT-shaped programs compiled under the one library, on `f9aca7fa2d`. 8 ran as written (`compile-ladder/plan-38/probes/ladder.md:5`):
   - an `Array1` written in a loop, and a dot product of two `Array1` in the program's own loop, each held by a gated test (rungs 2 and 3, `ladder.md:37-38`: `OneLibraryArr`, `OneLibraryDot`);
   - the library's own `DOT` on two `Vector[\RR64,4\]`, and `SUM[\RR64\][i <- 0#4] a[i] b[i]` over two vectors (rungs 8 and 9, `ladder.md:44-45`). These are the library's own kernels, on vectors. They run, untimed, and no gated test holds them (`coordinator/PLAN.md:58`);
   - a parallel `for` that writes an array (rung 50, `ladder.md:102`), and three rungs that print and bind constants (rungs 1, 5 and 6).

   None of the vocabulary's 32 operations ran as written. The wall is the matrix: every matrix and every rank-3 array fails the JVM's check as its class loads, R-1054's form in the library's own `Array2` and `Array3`. 22 of the 32 operations and 19 model lines stand behind it (`ladder.md:119`). Climb batch 39 takes this wall and the ones after it, to a milestone: a matrix program and the library's `DOT` over vectors as gated run tests, timed against Java (`coordinator/PLAN.md:49-58`).
2. **The model's sized types, decision D.** Two of the ladder's walls are the model's own text. Wall 7: `array[\RR64\](n)` dies as its class loads, with 15 operations and 16 model lines behind it (`ladder.md:124`; R-1173). Wall 9: the checker refuses the model's unsized arrays at the library's sized operators (`ladder.md:126`; F-58). The ladder's programs pass both by writing their sizes in their types (`ladder.md:61-66`, rungs 18b to 20b; `:106`, rung 53). That is decision D's direction (`coordinator/PLAN.md:60`).
3. **The array design and decision A, then decision B.** A `double[]` under each `RR64` array, then arithmetic on bare doubles. Your decisions require both: a language meant for high performance cannot box its numbers (P-17, P-84).
   - Neither is needed for microGPT to compile. Boxed stores compile and run today, the library's `DOT` and `SUM` on vectors among them (rungs 2, 3, 8, 9 and 50, above).
   - **What the compiled path pays besides boxes: the transaction checks.** microGPT opens no transaction (`reviews/parallelism-foundations-2026-11-08.md:260`, `:268`). The compiled code cannot know whether a transaction is open, so it asks before each access. Outside `atomic` the answer is always no.
     - Before every read and write of a mutable variable (R-641). Measured at one thread, outside `atomic`, against a copy of the check that always answers no: 64 % of a loop over an array with mutable locals, 23.17 against 8.39 ns an element, so 2.8 times; 9 to 15 % of a loop whose accumulator a closure captures (`perf-probes/transactions/REPORT.md:21-22`, on the prelude at `8f0bc7389`). This is the largest share of a compiled loop that the record has measured.
     - The library's own reduction leaf has the first loop's shape: its `result` and `i` are mutable locals that no closure captures, 6 checks an element (`Library/RangeInternals.fss:1365-1375`; `reviews/transaction-checks-ways-2026-11-17.md:146`, by reading). Whether the library's vector `DOT`, a `SUM` over index-value pairs, reaches that leaf is not traced (`:148`).
     - Before every read and write of an element of the `Object[]` store (`FortressArrayStore.java:35-57`). No measurement.
     - A transaction itself costs about 210 ns a block against 15 ns for a plain increment (`reviews/parallelism-foundations-2026-11-08.md:195`). microGPT's path opens none.
   - **What each piece buys, by the record's measurements.**
     - Decision D: it lets the model compile. No measurement bears on its speed.
     - Decision A alone, a `double[]` store with boxed traffic: nothing, in Java models. A `double[]` read through an accessor that boxes was 8.9 times the bare loop on the dot product, against 6.4 times for boxes alone (`reviews/array-design-ways.md:108`). Those models have no transaction check (`perf-probes/kernels/REPORT.md`, section 2).
     - Decision A's side of the transactions: today's `double[]` store has no check (`FortressRR64ArrayStore.java:3-8`), where the `Object[]` store checks each element. Whether it keeps none, one an element, or one a bulk operation is item 509's answer. No source measures any of them; item 509 gives about 1 to 2 ns an element for one an element, at R-641's rate (`coordinator/review-queue.md:718`).
     - Decision B alone, over boxed stores: no measurement.
     - A with B: 6.3 times on the dot product, 6.5 on the matrix product and 2.6 on the row lift, in Java models with no transaction check (F-11).
     - The check's removal on a mutable local that no closure captures: 2.8 times on the measured loop above. It is way 2 of `reviews/transaction-checks-ways-2026-11-17.md` (`:161-173`), one rung in the code generator, and needs none of the array answers (section 2.6). B's unboxed accumulator needs such a local held in a JVM slot, not in a cell, which holds a box: that review's way 2b (`:175`, inferred there). So B and that second step change together.
     - Together: no measurement. The factors above were measured on different loops, so they do not multiply on record.
   - **The first compiled loop's distance from Java is still unsplit.** `s += a[i] b[i]` over two `Array1` ran about 100 times slower than Java, of which boxing explains 6 to 7 (F-358).
     - By reading, that loop pays about 6 variable checks and 2 element checks a step: 4 in the range's `loop` leaf, 2 for the captured `s`, and the store's 2 (`reviews/transaction-checks-ways-2026-11-17.md:146-147`; the sum inferred). At R-641's rate the variable checks would be 6 to 12 ns of its 160 ns a step (`reviews/plan-review-2026-11-10.md:320`) (inferred).
     - But that timing was one cold run with the JIT's warm-up inside it, and in the probe the checks did not cost a fixed rate each: about 4 of the array loop's 15 ns appeared only with C2's escape analysis, for a reason not examined (`perf-probes/transactions/REPORT.md:115-120`). So the record cannot say how the rest splits among the checks, the store's `cast` and the range's closure.

### 1.4 Why the design work waits today

- On 2026-09-22 you put decisions A, B and D after the switch-over, and wrote: "But at the same time, like I think we should do the whole prep for the arrays" (`coordinator/review-queue.md:472`). The entry of that day: they "stay after the switch-over, with plain explainers prepared beforehand" (`git show 0b4568a3d:explorations/coordinator/POSITIONS.md`, line 70).
- Why after: the compiled path then read only the prelude, which has no array type (F-11; R-305). No compiled array program could run before the compiled path read the one library (inferred; `coordinator/PLAN-history.md:723`: "The array types reach the compiled path with the interpreter's library at the switch-over").
- On 2026-11-17 you took microGPT's slice first (P-33). The compile command now reads the one library beside the prelude. The deletion comes last, "beside or after the model, test by test" (`reviews/plan-review-2026-11-10.md:307`).
- So the reason for the wait no longer holds for the slice: compiled array programs run today under the selection (F-396; `ladder.md`, rungs 2, 3, 8 and 9) (inferred). The words "after the switch-over" stayed in P-85 and P-87. Item 634 asks which reading holds.

## 2. The four parts

### 2.1 Item 634: when

**What it asks.** When the array design (P-85's three questions, with decisions A and B) and decision D come, now that the prelude's deletion is last. Its three ways (`coordinator/review-queue.md:416`): (a) in phase 5, on the one library, before the deletion; (b) after the deletion, so microGPT compiles last; (c) the array questions answered now, and decision D's diff shown at microGPT's first compile. No default on record.

**What the record says.**
- P-85: the three questions "return after the switch-over with the array decisions A, B and D".
- P-87: "Nothing of decision D is applied before microGPT compiles, after the switch-over."
- P-87's first texts tied decision D to phase 5, not to the switch-over: "nothing is applied until phase 5" (`coordinator/POSITIONS-history.md:868`, 2026-10-13), "nothing of it is applied before PLAN phase 5" (`:976`). The words "after the switch-over" came in the rewrite of 2026-10-22, as where phase 5 then stood: "before PLAN's phase 5, where microGPT compiles, after the switch-over" (`:2808`). So decision D's anchor is microGPT's first compile (inferred from the history).
- P-33: "the move of the compiled tests and the prelude's deletion come last". The way you took, A2, puts the deletion "beside or after the model" (`reviews/plan-review-2026-11-10.md:307`).
- **Way (b) reverses that order.** If decision D waits for the deletion, microGPT compiles only after it, and the deletion comes before the model (inferred). Way (b) also cannot meet item 633's default, the deletion "after microGPT compiles" (`coordinator/review-queue.md:763`): each would wait for the other (inferred).

**Which work needs its answer, and when.** The item says the planning of climb batch 39 (`coordinator/review-queue.md:419`). Climb batch 39 needs none of the array answers: each of its walls is a code-generator or library row (`coordinator/PLAN.md:51-57`; `ladder.md`, section 3), and its milestone's programs can write their own sizes, as the ladder's sized programs did (`ladder.md:61-66`) (inferred). So the answer is needed by phase 5's first batch, after climb batch 39's milestone. It is needed sooner only if the preparation runs during climb batch 39, as ways 3 and 4 do.

### 2.2 Item 229: the factory for a size known only at run time

**What it asks.** P-85's third question asks whether a factory for a size known only at run time returns the unsized `Array`. Item 229 asks whether that question still waits for the switch-over, or came forward with item 30. Item 30 holds way 4a, built at a default: the checker reads such a size as fixed for one call (F-270). Default: it waits (`coordinator/review-queue.md:465-470`).

**What the team's texts and the record say.**
- The specification's factory for a run-time size returns the unsized type: `array[E](size: I): Array[E,I]`, "of the specified runtime-determined size". `array1[E,n]()` is the factory "of statically determined size n" (`Specification/advanced/parallelism-locality/arrays-distributed.tex:41-44`).
- The library does the same: `array[\E\](x:ZZ32):Array[\E,ZZ32\] = __arr1(__thrower[\E\],reflect(x))` (`Library/FortressLibrary.fss:2499`). `reflect` turns the number into a value whose type carries it.
- The checker opens that value to a size fixed for the call (way 4a; F-270). The compiled call that does so dies as its class loads (R-1173; F-270). This is the ladder's wall 7, 'NoClassDefFoundError: n#75$RTTIc' (`ladder.md:124`).

**Which work needs its answer, and when.** The item says the switch-over (`coordinator/review-queue.md:470`; `coordinator/PLAN.md:105`). Under the slice-first order, microGPT meets this factory at phase 5's start: `vec`, `zeros`, `keys` and `mat` call it (`run-c4/src/FlatArrays.fss:14-17`). There are two ways past it. One repairs R-1173 in the code generator, which builds further on way 4a. The other writes the sizes in the types, decision D (`ladder.md:124`). Decision D's diff opens its run-time sizes through `reflect` in 10 bridge lines, and those lines are this question's answer (`reviews/array-design-ways.md:84`, `:317`). So items 229 and 30 are needed before decision D's diff is redone, at phase 5's start (inferred).

### 2.3 Item 230: what "the whole prep" covers

**What it asks.** Your words of 2026-09-22: "I think we should do the whole prep for the arrays." P-85: "The whole preparation for the array work is to be done before the switch-over; only the work itself waits." Default: plain explainers of the array decisions (`coordinator/review-queue.md:472-477`).

**What exists.**
- `coordinator/array-design.md` (2026-09-19): the first design sketch, with eight probes.
- `reviews/decision-d-diff.md` (2026-09-27, re-based 2026-09-29): decision D's diff, measured.
- `reviews/array-design-ways.md` (2026-09-29): every way for six array questions, the library's own way first, with probes on both paths.
- `reviews/arrays-primer-2026-11-17.md`: the teaching page "Arrays in Fortress". It told you "You need to do nothing now" (`:24`).
- `reviews/speed-roadmap-2026-11-20.md`: the road from microGPT compiled to microGPT fast, with decisions A and B in its order.

**What is out of date.**
- Decision D's diff is stale against today's library. Against the one library, C4 has 42 error sites of its own under the checker (F-58; `coordinator/PLAN.md:111`). The patch is only in git (P-87).
- Decision A's probes used their own array trait and compiled against the prelude, not the one library (F-229; `reviews/array-design-ways.md:109`).
- Way A4, the class loader's way, has no probe (F-18).
- The profile of the first compiled loop, which would split its time among the store's checks, the cast, the range and the accumulator, is proposed and not run (`reviews/plan-review-2026-11-10.md:337`; `reviews/speed-roadmap-2026-11-20.md`, M5).
- Part of the store now exists. It is a compiled `double[]` store with `get` and `init` and no `put`, which "takes no part in a transaction" (`ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/FortressRR64ArrayStore.java:3-27`). Its carrier for the one library is built (F-396). The team's immutable `RR64` array sits over it, and no factory chooses that array (`ProjectFortress/LibraryBuiltin/NativeArray.fss:37-45`; F-333). The ways of 2026-09-29 counted this store as still to write (`reviews/array-design-ways.md:132`).

**Which work needs its answer, and when.** The item says the switch-over (`coordinator/review-queue.md:477`). The deletion now comes last, so "before the switch-over" now lets the preparation run until after the work that it prepares (inferred). Your words put "the whole prep" before the work. So the answer is needed before phase 5's first batch (inferred).

### 2.4 Item 37: the width, the model's sized types and the store

**What it asks.** Three of the array forks (`coordinator/review-queue.md:458-463`).
- **The element width**, `RR64` or `RR32`. Default `RR64`. Its place after the switch-over was the coordinator's recommendation of 2026-09-25, which you did not answer (`coordinator/review-queue.md:461`). Your question, why `RR64` and not `RR32`, is owed an answer. The reason on record: the reference's float64 results, and the checks' tolerances of 1e-12, which by the ways' reading only `RR64` meets (`reviews/array-design-ways.md:229`). The speed roadmap puts `float` at its stage 5 (`reviews/speed-roadmap-2026-11-20.md:17`).
- **Decision D** (`reviews/array-design-ways.md:81-89`):
  - D1, the re-based diff.
  - D2, the vocabulary over the unsized `Array`, the model unchanged and its shapes unchecked. Your ruling of 2026-09-19 refuses it: "I don't know [that] we can sidestep the nat issue".
  - D3, D1 in the specification's `T^n` notation, which neither path takes today.
  - D4, every size static from the top, the batch size fixed at compile time.
- **Decision A** (`reviews/array-design-ways.md:132-140`):
  - A1, the library's own type test in the factories, with its `cast`.
  - A2, a plain `RR64` factory beside the generic one.
  - A3, a factory name for each element type.
  - A4, the class loader makes an `RR64` instance's class with a `double[]` field: the team's direction, and your lean of 2026-09-20 (item 320).
  - A5, a special type, as `ZZ32Vector`.

**What the team's texts say.**
- The sized array type: "The type of a k-dimensional array expression is Array k[T, 0, n0, ..., 0, n(k-1)] ... This type can be abbreviated as T[n0, ..., n(k-1)]" (`Specification/basic/expressions/aggregate.tex:130-137`, quoted at `reviews/array-design-ways.md:62`).
- Jan Maessen, 2008, of the team's immutable `RR64` array: "When you request an immutable array of RR64 these should be used in preference to the boxed version" (commit `353818213`, quoted at `reviews/array-design-ways.md:106`).
- The loader's empty place for unboxing, since 2009: `if (false) { // Here will go all the magic expando-stuff.` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java:168`; F-18).

**Which work needs its answer, and when.**
- The width: no work waits on it. Decision D's diff writes `RR64` in every type line, so the width comes before that diff is redone (`reviews/array-design-ways.md:316`).
- Decision D: phase 5's start, walls 7 and 9 (`coordinator/PLAN.md:60`). Item 626 comes before it. You wrote that "when we start working on compiled arrays, we might have to reconsider some of this designs and explore alternatives that are split into several arrays" (`coordinator/review-queue.md:542`). Decision D's diff is written over one vector with nine views (`reviews/decision-d-diff.md:79`). Nine sized matrices would change it. So item 626 comes before decision D's diff is redone (inferred).
- Decision A: not needed for microGPT to compile (section 1.3). Needed for speed: the roadmap's first stage stands on the store (`reviews/speed-roadmap-2026-11-20.md:73`, `:94`), but the stage's rung that removes the check on a plain local does not (`:87`; section 2.6). Item 509 comes with it: today a `double[]` store takes no part in a transaction (`FortressRR64ArrayStore.java:6`; `coordinator/review-queue.md:715`). Item 509 says "no planned work". Decision A meets it (inferred).

### 2.5 The other array items

These are array questions too, each in the queue with its default. None of them is about when.
- Item 31: the element bound of `Vector` and `Matrix`, built at a default.
- Item 248: whether your read-only matrix is a `ReadableArray2` above `Array2`.
- Item 545: array comprehensions, whose size rule leans on decision D.
- PLAN's item 61: `I extends Index` in the vocabulary, no model line changed. Its default is the first batch in which the checker reads microGPT (`coordinator/PLAN.md:209`).

### 2.6 Pointers in the record that this review found stale or missing

- `coordinator/PLAN.md:60`, `:109`, item 634 and the consolidation's D1 name the ladder's wall 7 "R-307". R-307 is now a row on `bool` static parameters. The run-time size's wall is R-1173, filed at `887386090` on 2026-11-30, after the ladder ran (`714d3fd50`). Fixed since in PLAN (`6c5c2ca2f`). Item 634's own text names no row for the wall (no match for R-307 in `git show 2458c7dbd:explorations/coordinator/review-queue.md`); its source, the consolidation's D1, a finished report, keeps the old number.
- Items 229 and 230 stand under "Before the switch-over" (`coordinator/PLAN.md:105`; `coordinator/review-queue.md:32-33`). In the order of the work, that now comes after phase 5. They are needed at phase 5's start (sections 2.2 and 2.3).
- Item 509 says "no planned work" (`coordinator/review-queue.md:715`). Decision A's store meets it (section 2.4).
- Item 634 says "Needed by: the planning of climb batch 39" (`coordinator/review-queue.md:419`). Climb batch 39 needs none of the array answers (section 2.1). Fixed since (`6c5c2ca2f`).
- **No item of the queue holds the removal of the transaction check on a plain local variable (R-641).** Found by the correction of 2026-12-07.
  - It is the largest lever that the record has measured on compiled code: 64 % of a loop over an array with mutable locals, 2.8 times (`perf-probes/transactions/REPORT.md:22`; section 1.3). The library's reduction leaf has that loop's shape, by reading (section 1.3).
  - Its first step needs none of the array answers. It is one rung in the code generator (`VarCodeGen.java`, `CodeGen.java`): no check on a mutable local that no closure captures. It holds whatever item 510 answers, rests on the specification's rule that a block undoes only what existed before it began, and can land before the switch-over (`reviews/transaction-checks-ways-2026-11-17.md:161-173`, `:257`). It changes how a local is read and written, not the store or the arithmetic, so items 634, 229, 230 and 37 do not bear on it (inferred).
  - The record holds it in three places, none an item with its "Needed by" line: PLAN's phase 6, which asks that the transactional memory's role be explained to you before the checks change (`coordinator/PLAN.md:129`); the speed roadmap's stage 1 and its decision 5 (`reviews/speed-roadmap-2026-11-20.md:13`, `:27`, `:87`); and R-641. The review of the checks' ways, written for your question on R-641, recommends this step first (`reviews/transaction-checks-ways-2026-11-17.md:257`), and its section 1 is a primer on transactions.
  - The queue holds every consequential question with the work that needs it (`coordinator/review-queue.md:1`), and this one touches microGPT's speed. The roadmap's stage 1 waits on phases 4 and 5 as a whole (`reviews/speed-roadmap-2026-11-20.md:94`), but this step does not (inferred, from the checks' review).
  - So an item is owed, apart from the array work, with that review as its explainer.

## 3. The ways forward

Each way says what it does, what it touches in the tree, its cost in batches, and what it does for a fast compiled microGPT. A batch with its landing costs 5M to 14M tokens (`reviews/plan-review-2026-11-10.md:294`).

**What every way shares.** Climb batch 38's runs 2 and 3, then climb batch 39 to its milestone.
- The record's estimate of 2026-11-10 was 3 to 5 batches to this milestone (`reviews/plan-review-2026-11-10.md:306`). More than ten runs have landed since, and it is not reached (F-358, F-396). From climb batch 35 on it left the batches' lists (`coordinator/BOOT.md:15` at `2458c7dbd`).
- Climb batch 39's list holds about twelve rows, most in the code generator (`coordinator/PLAN.md:51-58`). Phase 4 has landed at most three rungs in `CodeGen.java` in one batch (`reviews/plan-review-2026-11-10.md:294`). Walls stand one behind another (F-396). So climb batch 39 is about 2 to 4 runs (inferred).
- Nine runs landed from climb batch 33b's landing on 2026-11-18 to climb batch 38's first run on 2026-12-07, about two days a run, with pauses (`git log`) (inferred).

**The pieces of work, used below.**
- **Decision D's work.** The model and its vocabulary: `run-c4/src/MicroGptFlat.fss`, `FlatArrays.fsi`, `FlatArrays.fss` and `FlatData` (`reviews/array-design-ways.md:81`). Also R-1173 in the code generator if the run-time factory stays. With microGPT's other needs, 1 or 2 batches (`reviews/plan-review-2026-11-10.md:306`).
- **Decision A's work by way A1.** A `put` on the compiled store (`FortressRR64ArrayStore.java`) and on its library trait (`Library/FortressLibrary.fss:2542-2546`); a writable `RR64` object beside the immutable one (`NativeArray.fss:37-45`); the `RR64` arms of the factories, as `array1`'s (`Library/FortressLibrary.fss:2861`) and `vector`'s, `array2`'s and `matrix`'s; item 509's answer. About 1 batch (inferred). By way A4: the class loader (`InstantiatingClassloader.java:168`) and the code generator, of unknown size (`reviews/array-design-ways.md:140`).
- **Decision B's work.** Unboxed arithmetic in the code generator, 3 to 5 rungs of the roadmap's first stage, which holds 6 to 8 rungs in 2 batches (`reviews/speed-roadmap-2026-11-20.md:100`). With it, the accumulator held in a JVM slot, not in a cell (`reviews/transaction-checks-ways-2026-11-17.md:175`).
- **The check's removal on a plain local.** One rung of the same stage (`reviews/speed-roadmap-2026-11-20.md:87`, `:100`). No array answer bears on it, so no way below moves it (section 2.6).
- **Phase 4's last step.** The names, the move of the compiled tests and the prelude's deletion: 2 to 5 batches (`reviews/plan-review-2026-11-10.md:307`).

### Way 1. After the prelude's deletion

- **What it does.** Reads "after the switch-over" as written. Decision D and the array design wait until phase 4's last step lands, and microGPT compiles after the deletion. Item 634's way (b).
- **What it touches.** Nothing now. Then the prelude's three files deleted and the compiled tests moved (`coordinator/PLAN.md:64`). Then decision D's and decision A's files.
- **Its cost.** No batch more in all. The order changes: the last step's 2 to 5 batches come before decision D's 1 or 2.
- **For a fast compiled microGPT.** The first compiled microGPT step comes 2 to 5 batches later. The deletion comes before the model, which reverses the order of your decision of 2026-11-17, and item 633's default cannot hold (section 2.1). The largest measured lever, the check on a plain local, does not wait on the deletion (section 2.6), so way 1 delays the array work and the whole step's measure, not that lever (inferred).

### Way 2. In phase 5, on the one library, before the deletion

- **What it does.** Reads "after the switch-over" as "once the compiled path reads the one library", which the selection gives now (F-381). Phase 5 starts after climb batch 39's milestone, as PLAN orders it (`coordinator/PLAN.md:109`). The questions come to you when phase 5 starts, each after its probe (`.claude/skills/coordinator/SKILL.md:169`). Item 634's way (a).
- **What it touches.** Decision D's files in phase 5; decision A's in phase 5 or 6, as below.
- **2a. Decision D and decision A both in phase 5,** as PLAN lists them (`coordinator/PLAN.md:111`, `:116`), and B in phase 6.
  - Its cost: decision D's 1 or 2 batches, then decision A's 1 (by A1) or more (by A4), before microGPT compiles.
  - For speed: microGPT's first compiled step has the `double[]` store and boxed traffic, which the Java models show no faster than boxes alone (section 1.3). Its element check is item 509's answer, so item 509 comes before microGPT's first compile too; the check has no measured cost either way (section 1.3). If you confirm the class loader's way (A4), its unknown size comes before microGPT's first compile (inferred).
- **2b. Decision D in phase 5; decision A moves to phase 6 with decision B,** after microGPT's first compiled timing.
  - Its cost: the same batches. Decision A's batch leaves the road to the first compile: about 1 batch sooner by A1, more by A4 (inferred).
  - For speed: A and B land together, and their effect is measured as one pair. Even with A4, a read through the generic trait still returns a box unless B changes it (`reviews/arrays-primer-2026-11-17.md:545`), so A4 and B change together (inferred). Item 509 and the accumulator's JVM slot change with them (section 1.3), so the pair measures the boxes, the element check and the accumulator's cell at once. The check's removal on a plain local, built before them, keeps its own gain apart (inferred).
  - It bends two texts. Your decision of 2026-11-17 lists "the array design" in phase 5 (P-33). P-84 calls the storage and the sizes "one design"; 2b reads that as met by the sizes that the library's types already carry (inferred).
- **Under 2a and 2b,** phase 5's first batch waits for the asks: the width, item 626, items 229 and 30, decision D's redone diff, and under 2a decision A with item 509.

### Way 3. Prepared now, asked in order, built in phase 5

- **What it does.** Way 2's order for the work, with the preparation and the asks moved ahead of phase 5. While climb batch 39 runs, the coordinator runs the preparation as probes. Nothing of it lands on `main`. Item 634's way (c), widened.
  - Decision D's diff redone on today's one library, after item 626, for the layout you choose.
  - Decision A's ways probed on the one library's own arrays, with a first probe of the class loader's way (A4).
  - The profile of the first compiled loop.
  - A timed pair on the library's own `DOT` and `SUM` over vectors, which run compiled today (rungs 8 and 9; section 1.3), with and without the transaction check, by the transactions probe's method (`perf-probes/transactions/REPORT.md`, sections 1 and 2; `run.sh` beside it):
    - rung 8's and rung 9's programs, each call repeated in a timed loop, compiled under `FORTRESS_LIBRARY=one`, at the model's width of 16, which the range's grain of 16 runs as one sequential leaf (`Library/RangeInternals.fss:1313-1321`) (inferred);
    - fresh JVMs at one thread, 15 runs a variant and the third timed loop, as the probe took them: the tree as it is, against the same command with a class-path shadow of `inATransaction()` that answers no;
    - the checks of each method counted by `javap`, as `run.sh` prints them, so that the timed loop's own checks are known.

    It measures R-641's share on the library's kernels, where the record has it only on the prelude's loops; the checks' review put this after the switch-over's slice (`reviews/transaction-checks-ways-2026-11-17.md:242-250`), and the selection runs these kernels now. It is a microGPT-shaped kernel, not a scalar loop with literals, so it keeps item 205's rule. The shadow does not reach the element check, which asks `BaseTask.getCurrentTransaction()` (`FortressArrayStore.java:35-37`), so a third variant with that check shadowed too would split the two (inferred).
  - The questions then come to you one at a time, in the order of section 4, before phase 5's first batch.
- **What it touches.** Now: scratch worktrees, and notes under `reviews/`. In phase 5 and after: as way 2.
- **Its cost.** No batch more. Probes of about 1M tokens each, as probe Y and the profile were sized (`reviews/plan-review-2026-11-10.md:335`, `:337`), about 4M to 6M in all with the timed pair (inferred). The coordinator launches a probe without your go (`.claude/skills/coordinator/SKILL.md:112`). A batch holds the machine, so the timed probes run between runs, at low load (`reviews/speed-roadmap-2026-11-20.md:303`).
- **3a. Decision D and decision A both in phase 5,** as 2a.
- **3b. Decision D in phase 5; decision A with decision B in phase 6,** as 2b, with the same two bends.
- **For a fast compiled microGPT.** As 2a or 2b for the array decisions. Phase 5 does not stand still while asks wait. The timed pair gives, during climb batch 39 and before any array decision, the first compiled measure of the checks on the library's own kernels, the ground for the check's own item (section 2.6).

### Way 4. Started inside climb batch 39

- **4a. Decision D joins climb batch 39.** The batch aims past the matrix milestone at microGPT's forward step. The ladder's forward step, written at sized types, already passes the checker and the code generator and stops at the first wall, R-1054 (`ladder.md:106`).
  - What it touches: climb batch 39's rows and decision D's files.
  - Its cost: way 3's asks before climb batch 39 is planned, since a known fork is put as an ask before the batch is briefed (`.claude/skills/coordinator/SKILL.md:106`). Climb batch 39 waits for them. It may save one batch later (inferred).
  - For speed: the first compiled microGPT step can come one batch sooner, if the asks are quick (inferred). It changes none of the per-element costs of section 1.3.
- **4b. Decision A's store, by way A1, joins climb batch 39.** The milestone's timing becomes a pair, the boxed store against the `double[]` store.
  - What it touches: decision A's files by A1 (above).
  - Its cost: about 2 or 3 rungs in climb batch 39 (inferred). Decision A is answered now, A1 over your lean to A4, and P-85's "only the work itself waits" is bent. Item 509 comes with it: the store as built takes no part in a transaction, its way (a), which contradicts P-169's reason. Unless item 509 is asked before climb batch 39, 4b decides it so by default.
  - For speed: by the Java models, the store's form alone shows no gain until decision B (section 1.3). As built, the `double[]` store also has no element check where the `Object[]` store has one. So the pair would mix the store's form with the element check, which has no measure of its own (inferred).

## 4. How the ways weigh, and the recommendation

**Against your decisions.**
- Way 1 reverses the order that you chose on 2026-11-17. The others keep it.
- Ways 2 and 3 keep the words of P-85 and P-87, read as "once the compiled path reads the one library". P-87's history supports that reading for decision D (section 2.1).
- Ways 2b and 3b bend your phase list (P-33) and read P-84's "one design" anew. Way 4b bends P-85's "only the work itself waits", and decides A over your lean, and item 509 at its way (a) against P-169's reason unless it is asked first.

**Against a fast compiled microGPT.**
- The first compiled microGPT step is the first measure of the whole step (`reviews/speed-roadmap-2026-11-20.md:71`; P-29). Way 1 delays it most, by 2 to 5 batches. The first measures of the per-element costs need not wait for it: the library's `DOT` and `SUM` over vectors run compiled today, and way 3's timed pair measures the checks on them during climb batch 39 (section 3). Under the other ways the coordinator can run the pair too, as a probe (inferred).
- The costs on record, by how they were measured (section 1.3):
  - the check before each read and write of a mutable variable: measured on compiled code, 64 % of a loop over an array with mutable locals, 2.8 times, and 9 to 15 % of a loop with a captured accumulator (R-641);
  - the boxes: 6.3 to 6.5 times on the dot and matrix products, from Java models with no transaction check (F-11);
  - the element check, the store's `cast` and the range's closure: no measurement. With the two above, they make the first compiled loop's distance from Java, about 100 times, of which boxing explains 6 to 7 and the rest has no measured share (F-358; `reviews/plan-review-2026-11-10.md:320-321`).
- So the first lever that the record has measured on compiled code is the check on a plain local, and it lies outside this item: it needs none of the array answers (section 2.6). Decision A is still not the first lever, and its place in phase 5 or phase 6 changes no early speed (inferred).
- Decision A alone buys no speed in the Java models; with B it removes the boxes (section 1.3). Its share of the transaction cost, the element check, is item 509's answer and has no measurement. B's unboxed accumulator needs a JVM slot, not a cell (inferred in the checks' review). So A, B, item 509 and that slot change together. Ways 2b and 3b build them together, as PLAN's rule groups work "by what has to change together" (`coordinator/PLAN.md:16`). The check's removal on a plain local does not have to change with them; built first, its gain is measured alone (inferred).

**Against waiting on asks.**
- Ways 2a and 2b put about five asks, each with its probe, between climb batch 39 and phase 5's first batch. Way 3 runs them during climb batch 39. Way 4a puts them before climb batch 39.

**What you review, and when, under way 3.**
1. Now: this question, item 634.
2. Right after it, apart from the array work: the transaction check on a plain local variable, as its own item once it is filed, with the checks' review as its explainer (section 2.6).
3. During climb batch 39, one at a time: the width (item 37's first fork); the layout, one vector with views or nine matrices (item 626); the factory for a run-time size, with way 4a (items 229 and 30); then decision D's redone diff, each model line shown.
4. Before decision A's batch: the store's way (item 37's last fork, with item 320, your lean), and the store inside transactions (item 509).
5. Nothing for climb batch 39 itself.

**Recommendation: way 3b.**
- Read "after the switch-over" as "once the compiled path reads the one library". It does so now, under the selection.
- Run the preparation now, as probes, during climb batch 39, the timed pair of the library's `DOT` and `SUM` over vectors among them. That is "the whole prep" of item 230, and it lets phase 5 start with no stall.
- Answer item 229 with item 30, before decision D's diff is redone.
- Build decision D in phase 5's first batch, right after climb batch 39's milestone, on the one library, before the deletion. Item 633's default, the deletion after microGPT compiles, still holds.
- Build decision A with decision B in phase 6, after microGPT's first compiled timing. Decision A then rests on a compiled microGPT, and A4, your lean, comes with the B that it needs.
- If you want your phase list kept word for word, take 3a. It differs only in where decision A's batch sits, with item 509: before microGPT's first compile, not after.
- Apart from this item: ask the removal of the transaction check on a plain local variable (R-641) next, as its own item (section 2.6). It is the largest lever measured on compiled code, and it needs no array answer, so it changes no way here.
- So the array work starts in three steps. Climb batch 39, the library's arrays compiled, is the batch after the two runs in flight. The preparation starts now, between runs. Decision D starts right after climb batch 39's milestone, about 4 to 6 runs from now (inferred).
