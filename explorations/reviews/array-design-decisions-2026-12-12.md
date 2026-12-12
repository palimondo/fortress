<!-- The review behind one ask to the curator on the array design after the four unboxing probes of 2026-12-11 and 12: array decision A (how an array of a number type made through the library's generic array traits gets its unboxed store), decision B (where unboxed arithmetic happens), the store's semantics, walk's store, the order of A and B, when the work happens against P-33's order and P-85's "after the switch-over", and how the matrix product reaches the programs' own views; each fork with numbered options, what each does, touches and costs in rungs, how they weigh, and the recommendation last. Written on 2026-12-12 by a delegated review worker for the coordinator, from the record and the probes' reports on `main` at `62fd816311`; read only: nothing was built or run. Fork 8, the bounds checks that the arrays' static sizes can remove, was added the same day by a delegated worker for the coordinator, from the sized-bounds probe's report (`perf-probes/sized-bounds/REPORT.md`, on `main` at `945c1cfb93`), with the combined recommendation, the order of the answers and the rung estimate brought in line; read only as well. What the review infers, and no source or run states, is marked "(inferred)"; an estimate in rungs that is this review's and not the unboxing plan's is marked "(this review's estimate)". Paths are under `explorations/` unless they start with `Library/`, `ProjectFortress/`, `Specification/`, `Specification-1.0-frozen/` or `Papers/`; Java and Scala paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. Line numbers in fork 8 are of `main` at `945c1cfb93`. -->

# The array decisions, after the unboxing probes

*For Pavol. The ask: which way for each of the eight array forks below, now that five probes have measured them on microGPT's compiled step? Answer by fork and option, such as "1a, 2e, 3b".*

## 0. Words used below

- **box**: a heap object that holds one number. The code generator makes every `RR64` value a box, an object of the Java class `FRR64` that holds a `double` (F-11).
- **unboxed**: held as a bare JVM `double` or `int`: in a JVM local, on the JVM's operand stack, or in a Java `double[]` or `int[]`, with no object around it.
- **store**: the Java object that holds an array's elements. Every array that the one library's factories make keeps its elements in one `PrimitiveArray`, whose field `mem` holds the store, today `FortressArrayStore`, an `Object[]` of boxes (F-333).
- **read box**: the box that a read from a `double[]` store makes, because the code that reads it takes an object.
- **cell**: the object, `MutableFValue`, that holds a mutable variable's value on the compiled path; its value is a box.
- **witness `typecase`**: the library's own way to choose by element type: a `typecase` over a function value of type `() -> T` that is never called, then the chosen result returned through `cast` (`array1`, `Library/FortressLibrary.fss:2853-2867`; `additiveIdentity`, `:3694`).
- **template, expansion**: a generic declaration compiles once, as a template class; the class loader, `runtimeSystem/InstantiatingClassloader.java`, makes each instance's class at its first use by copying the template with its static parameters renamed, `T` to `RR64` for example. The team called this expanding (F-18).
- **descriptor**: the JVM's type of a method's parameters and result. Today it names `FRR64`, so every number that crosses a call, a field, a closure or a task is a box.
- **C2, inlining, escape analysis**: C2 is the JVM's optimising compiler. Inlining copies a called method into its caller; escape analysis then removes a box that never leaves the compiled code. On this JDK, C2 inlines a hot method of at most 325 bytes of bytecode (`FreqInlineSize`).
- **pass**: code that reads compiled bytecode and writes it again changed.
- **kernel**: one Java method that does a whole operation, such as a matrix product, over the Java arrays.
- **volatile access**: a Java memory access that every thread sees in program order; dearer than a plain one.
- **transaction**: the work of an `atomic` block. The compiled runtime tracks each mutable variable and, in the store, each element through a transaction slot keyed by the array and the index (`TXReadSlot`, `TXWriteSlot`).
- **view**: an object of a program's own vocabulary that extends `Matrix` over another array, such as C4's `PView`, its weights read out of the flat parameter vector, and C5's `Window`.
- **leaf, grain**: the matrix product `mul` splits its work in halves; a leaf is a block small enough to run as plain loops in sequence, and the grain is the size below which a block is a leaf.
- **Adam, row lift, subarray assignment**: Adam is the update of the parameters after each step; the row lift is the normalisation applied to each row of a matrix (F-11); a subarray assignment is C4's `m[:] := n`, which writes a block of a larger array.
- **floor F0, floor F1**: the probes' two base trees, both `main` with uncommitted patches. F0 has the four wall fixes that let C4 and C5 run compiled unmodified. F1 is F0 with the three fixes that climb batch 41 lands: a lookup table at each call site, the parallel arms run in place where nothing forks, and a leaf for `mul`. "F1+S" is F1 with the variant S, and so on.
- **step, round, spread**: a step is one training step of microGPT with its Adam update, at batch 1. A probe's figure is the fastest of steps 100 to 300 of a 300-step run, at one thread unless said, then the median over several rounds, each round running every variant once. A gain is the median of the differences inside a round. "Every round" means each round's difference had the same sign; "mixed" means the sign changed, so the gain lies within the spread.
- **the selection**: the compile command's reading of the one library under `FORTRESS_LIBRARY=one`, beside the compiler's prelude, the compiler's own three library files, which the switch-over deletes last (P-33, P-37).

Fork 8 adds these words, written as a dictionary writes them:

- **bounds check**: test, in the library's `offset`, that each index of a subscript lies in the array's range; outside it, the subscript raises `FailCalled`.
- **range check**: test that the JVM makes at each read or write of a Java array, that the index lies from 0 to the array's length less 1.
- **vocabulary**: array operations that a program declares outside the library: C4's `run-c4/src/FlatArrays.fss` and C5's `run-c5/fable/lib/ArrayAlgebra.fss`.
- **tabulator**: operation that makes an array by calling a given function once for each index of the array's range, such as the library's `tabulatedVector⟦T,n⟧(f)` and `tabulate(f)`, and the programs' own `tabulatedMatrix`.
- **N**: slice 3's variant in which the class loader puts one Java loop over the `double[]` stores in place of the library's matrix product: option 2b's kernel, as the probes built it.
- **stamped kernel**: copy of the product's Java kernel that the class loader puts into one instance of `mul`, with that instance's sizes written in as constants.
- **loop predication**: C2's removal of a loop's range checks by a few tests before the loop, in place of one test at each pass.
- **range-check elimination**: C2's removal of a loop's range checks by splitting the loop, so that its main part needs none.

## 1. What the forks share

### 1.1 A primer, on C5

- C5's step multiplies matrices of `RR64`, as in `(q, k, v) = (h(x1 wq^T), h(x1 wk^T), h(x1 wv^T))`. The query weights `wq` are a `Window`, a view over the parameter vector θ, and `^T` makes a `TransposedMatrix` of it (`explorations/run-c5/fable/src/MicroGpt.fss:34`, `:43`). The library's `mul` computes each result element as a sum in its leaf, `s := s + get(p,r) other.get(r,q)` (slice H, section 6).
- Today each `get` answers a box out of an `Object[]`, each juxtaposition and each `+` makes a new box, and the mutable sum `s` sits in a cell. Number boxes are about half the step's bytes (F-489).
- Why the design exists. Unboxed doubles and arrays of them are required, since a language meant for high performance cannot box its numbers (P-17). Every number type's array is to be stored unboxed in a Java array of its primitive type, `RR64` in a `double[]` first, with the sizes kept in the types (P-84). His words of 2026-09-19 behind it: "If this should have been high performance language, it cannot be boxed." (P-84's history). On 2026-11-08 he widened it to all numerical code, in his words as the record holds them, cleaned of dictation: "All numerical code in HPC settings must eventually run unboxed in the compiled path." (P-84's and P-85's histories).
- P-85 frames the two decisions: A, how an array of a number type made through the library's generic traits gets its unboxed store; B, where unboxed arithmetic happens. It also keeps three questions of the array design open with no default: how the factory chooses each element type's store, whether the store keeps the size as a field, and whether a factory for a size known only at run time returns the unsized type. All of them come back "after the switch-over"; only their preparation comes before. The probes bear on the first question through decision A (option 1a answers it: below the factories); they do not bear on the other two, which stay as P-85 holds them. The element width, `RR64` or `RR32`, stays review-queue item 37's; every probe ran at `RR64`.
- On 2026-12-11 he chose to measure before deciding. Four probes ran on C4's and C5's compiled step, and all are merged on `main` (section 1.5). No probe changed a model line or a committed file of the tree: each variant is a scratch patch laid over a floor. Every variant's quick checks passed 7 of 7, with the floor's values to the last bit. On 2026-12-12 he asked whether the static sizes can remove the bounds checks; a fifth probe, the sized-bounds probe, measured that on the same floor, and fork 8 (section 9) puts it.

### 1.2 The team's design and its later word

In date order. The team's later decision wins where the team made it the rule, and code that its author called a stub is no decision (P-26).

- **Jan-Willem Maessen, 2007 and 2008.** He wrote the primitive arrays, then `PrimImmutableRR64Array` over a Java `double[]`, with the commit message "Immutable arrays of unboxed RR64.  When you request an immutable array of RR64 these should be used in preference to the boxed version." (`3538182134`, 2008-07-28). Its store writes at every initialisation and answers `true`, and reads `0.0` where nothing was written (`interpreter/glue/prim/PrimImmutableRR64Array.java`). No factory of the team's library ever chose it (F-333). His note on unboxed types, with Guy Steele's email of 2008-09-03, in the specification's future work: a `value` type is an unboxed type; a field or array of one needs no header; "Unboxed arrays are a different other thing" (`Specification/appendices/future.tex:29-44`).
- **David Chase, 2009.** `compiler/optimization/Unbox.java` (2009-03): a table of representations. Its comment lists "Cases for unboxing:": "1) primitive.  ZZ{8,16,32,64}, RR{32,64}, Boolean", "2) singleton (non-generic) object.", "3) unboxed fields" and "4) comprises unboxed"; its table gives `D` for `RR64` (the plan, section 5). It is no pass, no code calls it, and it says nothing of generics or arrays. The loader's stub `if (false) { // Here will go all the magic expando-stuff. }` (`runtimeSystem/InstantiatingClassloader.java:168-172`) came with the loader's first commit, 2009-07-29, before any generic was expanded (2009-10); the unboxing plan's archaeology finds nothing that ties it to unboxing, and reads it as the place first kept for expansion, which was then built elsewhere (`perf-probes/unboxing-plan/PLAN.md`, section 5, inferred there). By P-26 a stub is no decision. The code generator's comment "when we unbox, this will be type-dependent" (`compiler/codegen/CodeGen.java:6045`) puts the work in the generator. Chase's paper of 2011 calls the boxed `FRR64` the present state, "For the time being" (`Papers/Implementation/TypeMapping.tex:91-110`).
- **Christine Flood, 2010 and 2011.** `compiler/asmbytecodeoptimizer/`, about 40 files: a pass over the compiled jar, begun as the "First step to multiple optimizations (coercion removal, inlining, unboxing)" (`b54ba0abbd`, 2010-03-12). It removes a box made and then opened, by abstract interpretation (`DefUseChains.java`). It is the team's latest word on unboxing. Slice H ran its steps on the expanded leaf of `mul` at `RR64`: it does not run on today's class files. Its inlining reads the compiler's prelude jars by a relative path and stops on a null pointer, its abstract interpretation overflows its own stack model, its removal step is commented out (`DefUseChains.java:57`), and the class it writes back fails ASM's check (slice H, section 3). Its tests are off (F-185).
- **What they add up to** (the plan, section 5, inferred there): one notion, the `value` type as an unboxed type, for a local, a field and an array element alike, planned in the code generator and in a pass over bytecode. Since the loader expands generics, the library's code typed `T` becomes `RR64` only at expansion: either the representation is applied there, or that code keeps its boxes. No team source states a design in which the loader unboxes. Among the team's later decisions, P-26 counts specialization, the expansion of generics per instance.

### 1.3 The library's own way

- The library chooses by element type with the witness `typecase` and `cast`, as `array1` does at each number type and `additiveIdentity` does (`Library/FortressLibrary.fss:2853-2867`, `:3694`).
- Every array keeps its elements in one `PrimitiveArray`: in the field `mem` of `__DefaultVector`, `__DefaultMatrix`, `__DefaultArray2` and `__DefaultArray3`, or bare from `array1`'s last arm (`Library/FortressLibrary.fss:2819`, `:2866`, `:3043`, `:3217`, `:3479`; F-333). So one place below every factory chooses every array's store, with no change to the code generator or the loader.
- The library's arithmetic is generic: `Matrix.mul`'s leaf adds and multiplies values of type `T`, with `ZZ32` indices, in a template that the loader expands at `RR64` (the plan, section 1).

### 1.4 The floor, the goal and the machines

- **Climb batch 41**, running now, lands F1's three fixes: the lookup table at each call site, the arms run in place, and the grain knob with a leaf in `mul` (P-186). So F1 approximates the next floor. One difference (inferred): F1's leaf is a block of at most 16 multiply-adds, while the batch builds the knob's number at `mul` as a dimension of at most 16, a leaf of up to 16 by 16 by 16 (review-queue item 658, default (a)). That is near slice 3's "F1 at `whole`", the whole product as one leaf, which ran 20 % (C4) and 21 % (C5) faster than F1 (slice 3, five rounds). The batch's floor may lie between the two.
- **The floor's step.** F1 took 12.7 to 14.4 ms (C4) and 12.6 to 14.1 ms (C5) at one thread, in the four sessions of slices 2, 3 and H; F1 at `whole` took 10.6 and 10.1 ms (slice 3).
- **The goal.** The pure-Java microGPT takes about 0.11 to 0.135 ms a step with Adam (F-355, F-488). So F1 is about 95 to 130 times Java's step. Read every such ratio as rough: the probes timed on a 2.30 GHz Xeon (family 6, model 173), the Java baseline on a 2.10 GHz Xeon (model 207).
- **The bound of the library's shape.** A Java model of the step in the library's fork/join shape, with unboxed arrays and the product stopped at blocks of 16, runs 1.4 to 4.8 times as long as plain loops (F-356). That is about how near a design can come that unboxes every number but keeps the library's algorithms: about 0.15 to 0.65 ms a step (inferred from F-356).
- **Where F1's step goes** (slice 3, section 7, one thread): the product 55 to 66 % of the samples, with every cost below it; the store 23 to 30 %, and box construction 19 to 29 %, by the innermost frame.
- **The sessions.** Slices 2 and 3 timed on the boot of 2026-12-12 00:43:31 UTC, at loads of 2.3 to 12; slice H on the boot of 02:08:46, at 3.8 to 14.6 (its F0 rounds at up to 32). Each slice timed its anchors again in its own rounds, and only pairs inside a round are compared. The store probe ran on the 2.10 GHz machine at a load of 16 to 19, on the same code without F0's four fixes, with each program hacked past its wall by one vocabulary line (C4h and C5h).

### 1.5 Where the evidence is

- The store probe: `perf-probes/unboxed-store/REPORT.md` (ways W1 to W7 for A, B0 to B3 for B, the store's semantics).
- The plan: `perf-probes/unboxing-plan/PLAN.md` (the three slices, each slice's cost if built for real, in rungs).
- Slice 2, the code generator by static type: `perf-probes/unboxing-slice2/REPORT.md`.
- Slice 3, the loader's layout and the product as one Java operation: `perf-probes/unboxing-slice3/REPORT.md`.
- Slice H, the two together: `perf-probes/unboxing-sliceH/REPORT.md`.
- The compiled step's split: `perf-probes/microgpt-compiled/REPORT.md` (F-489).
- The sized-bounds probe, the two bounds checks on N and on F1: `perf-probes/sized-bounds/REPORT.md` (fork 8).
- The earlier review of the timing question: `reviews/arrays-timing-2026-12-07.md`. The speed roadmap: `reviews/speed-roadmap-2026-11-20.md`.
- The review queue's items on these forks: 37 (the element width and decision A), 320 (his lean toward the class loader for A), 509 (settled: an unboxed store takes part in transactions), 626 (C4's layout, one vector with views or nine matrices), 634 (when the array design comes), 658 (what the grain knob's number means for `mul`), and 524 (which Java program is the baseline).

## 2. Fork 1, decision A: how an `RR64` array made through the generic traits gets its `double[]` store

**What was measured.** Two ways were built. W1, variant S, is one witness `typecase` in `PrimitiveArray`'s field, 12 lines of `NativeArray.fss` and one Java store class over a `double[]` (the store probe). W6, variants Lv and Lp, is a rewrite of the expanded `PrimitiveArray⟦RR64,n⟧` by the class loader, which gives the instance a `double[]` field: 266 lines of Java on a hook in `readAndExpandGenericThing` (slice 3). Both keep every value. Neither removes a box: each read makes a read box, since `get` still answers an `FRR64`.

- **The store alone costs time.** On the store probe's base, three rounds, S made the step 17 % (C4h) and 21 % (C5h) slower by medians, 6 % and 15 % by fastest steps, and raised the `RR64` boxes from 12.7 to 29.3 MB a step and from 12.9 to 31.0. On F1 it was 9 % slower for C4 in every round of slice 2, and within the spread in the other columns and sessions (slices 2, 3 and H).
- **The layout has no speed of its own.** The loader's field against W1's store, same boxes, same access costs: −0.06, −0.32, −0.45 and −1.16 ms (C4 and C5, one and four threads; slice 3, five rounds), the first three mixed, only C5 at four threads of one sign. In slice H's rounds, 0.49 ms (3 %) faster for C4 at one thread every round, mixed in the other columns.

**The options.**

- **1a. W1: the store object chooses its Java store by the library's witness `typecase`.**
  - Does: `PrimitiveArray`'s field becomes a witness `typecase` whose `RR64` arm makes a store over a `double[]` and whose other arm makes the boxed store. Every `RR64` array of both programs, whatever its trait, gets a `double[]`, since every factory reaches `PrimitiveArray`. Each other number type gets an arm and a store over its Java primitive array (P-84).
  - Touches: `ProjectFortress/LibraryBuiltin/NativeArray.fss`; a store class beside `compiler/runtimeValues/FortressArrayStore.java`; `nativeHelpers/arrayOps.java`; walk's `interpreter/glue/prim/ArrayOps.java`. No code generator or loader change, no api change, no model line.
  - Walk runs the same `typecase`, and its own operation chooses its store (fork 4).
  - Cost: about 2 to 3 rungs, the transactions over its elements and the other number types included (this review's estimate, from the plan's list of slice 3's rungs less the loader's hook).
  - Measured: S, above.
- **1b. W1b: the Java store chooses by the first value written,** as V8's elements kinds and PyPy's list strategies do. No library line; it needs a safe change of representation under parallel first writes and inside transactions. Not built; no estimate.
- **1c. W2: the four storing objects choose,** each `mem` a store made by a store factory with the witness `typecase`. Touches two apis and four fields; each access goes through a field typed by a trait. Not built.
- **1d. W3: the generic factories choose** (A1 of `reviews/array-design-ways.md`, section 3): `vector`, `matrix` and `array3` return storing objects written for `RR64`, through `cast`. The device checks and runs on both paths (that note's `WayACast` and `WayACastSized`). Touches `FortressLibrary.fss`: three objects and three factories. Not timed.
- **1e. W4: a plain `RR64` factory beside the generic one, chosen by dispatch** (A2). No `cast`, but walk refuses the pair at load today (R-159, R-475). Not built.
- **1f. W5: a factory name per element type** (A3), such as `rr64Vector`. Model lines change, each a diff for him (P-87), and `vector[\RR64,s\]` stays boxed. Not built.
- **1g. W6: the class loader gives the instance `PrimitiveArray⟦RR64,n⟧` a `double[]` field** (A4).
  - Does: at expansion, rewrites the class so that `get`, `put` and `init` read and write its own `double[]`, and adds `getD` and `putD` for code that can take a bare `double`. The class keeps its name, interfaces and type tests.
  - Touches: `runtimeSystem/InstantiatingClassloader.java` (a hook in `readAndExpandGenericThing`), a new specialiser, `runtimeSystem/Instantiater.java`; a mark from the code generator in place of the probe's table of names; `runtimeSystem/Transaction.java` and the stores. Walk: nothing; it keeps its boxed store.
  - Cost: 4 to 6 rungs (the plan, section 4): the hook and its mark, `PrimitiveArray` at `RR64` with its semantics, the transactions over its elements, the other number types, the immutable arrays.
  - Measured: Lv and Lp, above. No wall: the rewritten class verifies and passes every type test of the template's.
  - Risks: the loader writes no stack-map frames, so its class files stay at version 50; each size makes a class (F-129).
  - It is the way of his lean of 2026-09-20 (review-queue item 320).
- **1h. W7: a special type,** an `RR64Vector` lowered by the code generator's table as the prelude's `ZZ32Vector` is (A5). A type that the specification lacks; model lines change. Not built.

**How they weigh.**

- Speed: none is faster alone, and the store alone is slower. A store buys speed only with decision B. So A is chosen by what B needs from it, by its cost and by the library's way.
- What B needs: the `double[]` reachable from the code that reads it. Slice 3's product and slice H's read rule ran on 1g's field. On 1a's store the same array is one object further down (inferred: no probe ran either on 1a).
- The team: Maessen's unboxed store was a library object, used when an `RR64` array is requested: the shape of 1a, 1c and 1d. Chase's table and the loader's stub say nothing of where elements live, and the stub is no decision (P-26). His lean, in his words of 2026-09-20: "So specializing in the class loader is the team's direction. So I don't know why that would be in question. I would try to pursue the team's direction unless we have a clear reason not to go there." (review-queue item 320). Since then: the store sits below the factories, so the loader is not needed to choose it (F-333); the loader's layout measured no speed of its own (slices 3 and H); and the place where the loader pays is decision B, where code typed `T` becomes `RR64` (fork 2). So the lean's reason, specialization, holds in B, and A can follow the library.
- The library: 1a and 1d use its witness `typecase` and `cast`, 1a in one place and 1d in three factories. Walk refuses 1e today; 1f and 1h change model lines; 1h adds a type that the specification lacks.
- Cost and the two paths: 1a about 2 to 3 rungs (estimate), 1g 4 to 6 (the plan). 1a keeps one text that both paths run; 1g is the compiled path's alone.

## 3. Fork 2, decision B: where the arithmetic on numbers is unboxed

**What was measured**, on F1 at one thread unless said.

- **The JIT alone (B0).** Where the text is written at `RR64`, C2 already removes the boxes of the reads and products inside one method: slice 2's rule G removed nothing more (G's own gain +0.04 and −0.33 ms, mixed over five rounds). In the library's generic code it cannot: at `T := RR64` the generic `+` and juxtaposition are dispatching functions of 783 and 374 bytes, above C2's 325, and C2 refuses to inline them, so each result is a box made inside a call (slice H, section 7, by `-XX:+PrintInlining`). The read boxes stay too: under S, 16 to 18 MB more `RR64` boxes a step (the store probe).
- **The store's natives at the leaf (B1).** The leaf's multiply and add done in the result's `double[]` store, the operands still read as boxes. On the store probe's base, 6 % (C5h) and 13 % (C4h) faster than the base, by medians of three rounds. On F1, 3 to 8 % at one thread: 8 % for C4 in every round of slice 2, its range crossing zero in slice 3.
- **The code generator by static type (B3; slice 2).** Rule G unboxes, inside one method, each expression whose static type is `RR64`; rule M puts a mutable local that nothing captures in a JVM local in place of its cell; rule Z gives a local function's `ZZ32` parameters JVM `int`s. On the product written once more at `RR64`, timed alone over three rounds: 0.68 ms, then G 0.56 (18 %, every round), G and M 0.49, G and Z 0.42; a first bench round gave G 2 %. On the step, the written product reached only 5 of C4's 47 products a step and 7 of C5's 23, the others having a program's view as an operand (fork 7), so G's gain on the step is within the spread. Against F1 the written product with G was within the spread in slice 2's rounds and 7 % faster in every round of slice H's. Z also reaches the generic `mul`: 6 % (C4) and 15 % (C5) on top of G, every round.
- **The loader's pass over expanded code (U; slice H).** At each class of `mul` expanded at `T := RR64`: rule a replaces the generic `+`, `-` and juxtaposition by the `double` helpers that `RR64`'s own declarations bind; rule c puts the method's own `RR64` cells in JVM locals; rule r does the reads and writes of a `__DefaultMatrix`, or of a `TransposedMatrix` of one, on its `double[]` behind a type test; rule p removes a box made and opened apart within straight code. Results:
  - against the layout alone, 2.6 ms (18 %, C4) and 2.4 ms (17 %, C5), every round of five; with Z, 30 % and 23 %;
  - with Z and p, against F1, 4.5 ms (33 %) and 4.0 ms (30 %), every round of three, to 9.0 and 9.2 ms;
  - against the code generator on written text (S with T and G), 1.9 and 1.2 ms faster, every round;
  - rules a and c without any `double[]` store, 13 % and 6 % off F1, every round of three;
  - the pass is 665 lines of scratch Java on ASM's tree and analysis libraries.
- **Whole operations as Java kernels (B2, N; slice 3).** The library's product replaced, by the loader in the probe, with one Java loop over the `double[]`s that adds in the leaf's order; the programs' views gathered once a product through their `get`. Results:
  - against F1, 9.1 ms (68 %, C4) and 7.1 ms (55 %, C5) at one thread, 12.3 and 8.4 ms (73 % and 58 %) at four, all 20 pairs of one sign, to 4.4 and 5.3 ms;
  - against the same product as one Fortress leaf (F1 at `whole`), 57 % and 48 %;
  - in slice H's rounds, faster than U by 7.2 and 5.7 ms, and than U with Z and p by 4.8 and 3.5 ms;
  - the element-wise operations as kernels added nothing beyond the spread, but for C4 at four threads;
  - after it the product is 4 to 9 % of the step; Adam takes 31 to 34 %, the row lift 14 to 28 % and C4's subarray assignments 20 % (slice 3, section 7).
- **What no probe did.** None carried a `double` across a call, a field, a tuple, a closure or a task: every descriptor kept `FRR64`. None ran G on the programs' own code: slice 2 compiled only the library with it (its decision 5).

**The options.** The JIT alone is left out as an option, since it changes nothing; its figures are above.

- **2a. The store's natives at the library's sites (B1).**
  - Does: a store operation such as a multiply-add, bound for each site that calls it.
  - Touches: `Library/FortressLibrary.fsi` and `.fss`, `ProjectFortress/LibraryBuiltin/NativeArray.fsi`, `nativeHelpers/arrayOps.java`, walk's `ArrayOps.java`.
  - Reach: only the sites written for it. Cost: about 1 rung a family of sites (this review's estimate).
- **2b. Whole operations as Java kernels (B2).**
  - Does: a kernel for the product, later others, over the `double[]` stores, bound with `builtinPrimitive` (P-58) and called from `Matrix.mul` where the operands are unboxed stores or views that answer theirs; the Fortress body stays for every other case and for walk, and the kernel adds in the leaf's order, so the paths keep the same values.
  - Touches: a kernel class under `nativeHelpers/`; `Matrix.mul` in `Library/FortressLibrary.fss`; the views' protocol (fork 7); walk's side of the binding, by P-58 or by P-169's bend (an open question of the speed roadmap's stage 2).
  - Cost: "a rung for each family of operations" (the plan, section 4); the speed roadmap puts its stage 2, this kernel with the views and walk's side, at 3 or 4 rungs.
  - It is the speed roadmap's stage 2, which carries his direction for a fast matrix product without an external library; the roadmap's own check found its quotation of his words unverified, so they are not quoted here.
  - It unboxes the product's kernel, not Fortress code: Adam, the row lift and the programs' own products keep their boxes. The team's library writes the product in Fortress, and whole-array natives are "Not the team's precedent": the prelude's unboxed `ZZ32Vector` has Fortress loops for its operators (`coordinator/array-design.md`, section 4(b)).
- **2c. The code generator by static type (B3).**
  - Does: slice 2's rules G, M and Z, then numbers unboxed across descriptors: parameters and returns, dispatch methods, closures, fields, cells, tasks and tuples; then the other number types and `Boolean`.
  - Touches: `compiler/codegen/CodeGen.java`, `VarCodeGen.java`, `FreeVariables.java` and the task classes, `compiler/NamingCzar.java`, `compiler/OverloadSet.java`, `ManglingMethodVisitor.java`, `compiler/optimization/Unbox.java` as the table; the loader's synthesised arrow, tuple and closure classes, `runtimeSystem/Instantiater.java`, `MethodInstantiater.java`, `compiler/runtimeValues/MutableFValue.java`. Walk: nothing.
  - Cost: 7 to 10 rungs (the plan, section 3).
  - Reach: code whose static type is a number type, the programs' own included; not the library's code typed `T`, unless the library were written again at each number type, which is not its way.
- **2d. Both layers, one table (slice H, built for real).**
  - Does: the loader applies the representation to code expanded at a number type (U's rules), and the code generator to code typed at one (2c's rules), both reading one table of representations, `Unbox.java`'s role; then descriptors that carry a `double` or an `int`, in both layers.
  - Touches: the files of 2c, the loader's hook (`InstantiatingClassloader.java`), and `Instantiater.java` and `MethodInstantiater.java` for a `T` whose values are `double`s; a pass beside the loader.
  - Cost: 12 to 16 rungs (the plan, section 6), which count 1g's layout with the store's semantics; with 1a in its place, those parts are 1a's 2 to 3 rungs, and 2d keeps about 10 to 13 (this review's estimate).
  - Risks: one template then has expanded forms that differ in more than names, so a defect can show at one instantiation alone, and each generic's tests must run at a number type and at an object type (the plan, section 6).
  - Measured: its part inside one method, 30 to 33 % off F1, above.
- **2e. 2d, with 2b's product kernel beside it** (slice H's first question to him). The kernel takes the library products whose operands it can read; the two layers unbox the rest, the programs' code included.
  - Cost: 2d's and 2b's.
  - Measured: each part apart, not the two together. With the kernel in place, U's measured gain, which is on the product, mostly goes: U applied to every library class at `RR64` gained nothing beyond the spread at one thread (slice H, "table all").

**How they weigh.**

- P-17 and P-84 ask for unboxed numbers in the language, and his words of 2026-11-08 ask it of all numerical code. 2d and 2e give it to all code; 2c to code typed at a number type, not to the library's generic code; 2a and 2b only to the sites and kernels written for them.
- The team's word points to 2d: one notion of an unboxed type across locals, fields and elements (`future.tex`, `Unbox.java`), planned in the code generator (`CodeGen.java:6045`) and in a pass over bytecode (Flood). U is Flood's kind of pass, run at expansion, on the code where `T` has become `RR64`, which a pass over the saved jar never sees. Flood's code does not run on today's class files, so U starts from ASM, as slice H did.
- 2c alone does not reach the library's generic code, where slice H found the boxes that C2 cannot remove. 2d is the one option whose rules reach both the library's code typed `T` and the programs' own.
- Per rung, 2b buys most now: 55 to 73 % off F1 for 3 or 4 rungs, against 30 to 33 % for 2d's part inside one method. After 2b, what is left of the step (Adam, the row lift, the subarray assignments, the indices) is code that only 2d, with descriptors, reaches.
- For the goal, see section 10: 2b leaves the step about 30 to 55 times Java's, 2d's measured part about 65 to 85 times, and only 2d built for real aims at F-356's bound.

## 4. Fork 3: the store's semantics

The boxed store takes part in transactions element by element, keeps an element's first value at a second initialisation, and raises at a read of an element that holds nothing (`compiler/runtimeValues/FortressArrayStore.java:12-19`). Every prototype store dropped all three. Slice 3 priced the access costs: plain access (Lp) against the boxed store's volatile access with the transaction asked at each access (Lv), same boxes, was 1.97 ms (14 %, C4) and 1.45 ms (11 %, C5) faster at one thread, every pair of one sign; at four threads 8 % for C4 in four of five rounds, and within the spread for C5. The record does not split that price between the volatile access and the transaction check. No probe priced a bit per element that records whether it was written.

**Transactions on elements: settled, the placement open.** An array of unboxed numbers takes part in transactions: review-queue item 509, settled by the triage of 2026-12-08, on `Specification/basic/expressions/atomic.tex` and P-169's reason that P-84 stores every number type unboxed, "so a compiled `atomic` write into any array needs that keying". Both options below need transaction slots over a `double[]`, which `runtimeSystem/Transaction.java` lacks (`TXReadSlot` and `TXWriteSlot` take an `Object[]`, `:216`, `:292`), validated by the double's bits: one rung (the plan's list for slice 3).

- **3a. The transaction asked at each access,** as the boxed store does (Lv). No other change. Its price: up to the 11 to 14 % above, with the volatile access.
- **3b. The transaction asked once per method that opens no `atomic` block,** the accesses then plain outside a transaction and through the slots inside one. A task's transaction does not change inside such a method, so every access still takes part (inferred by reading; not traced in `runtimeSystem/BaseTask.java`). Slice 3's kernel asked once per product this way. The hoist is done by U's pass or by the code generator, inside 2d (this review's estimate: no rung of its own). Its gain lies between nothing and Lp's 11 to 14 %. Whether plain access meets the specification's memory model is not settled in the record.

**A second initialisation of an element.** The specification makes "at most once" the programmer's duty, and its footnote says that the implementation of its day signalled a fatal error (`Specification/advanced/parallelism-locality/arrays-distributed.tex:71`). The team's `PrimitiveArray` stopped checking, since validation "doesn't work if the ith element was initialized as part of a failed transaction" (`ProjectFortress/LibraryBuiltin/NativeArray.fss`, `init0`); the boxed stores keep the first value silently, and the two `RR64` stores write the second (R-466).

- **3c. The second write wins,** as the team's own unboxed store does (Maessen, 2008). No cost. An array of numbers then differs from an array of objects on a program that breaks the rule; R-466 holds that difference already.
- **3d. The first value kept, by a written bit per element** beside the `double[]`, set and tested only at initialisation, and tracked in transactions as the boxed store's empty slot is; whether a duplicate raises, as the api's comment says, stays R-466's. About one rung (this review's estimate); its cost at initialisation is not measured.

**A read of an element never written.**

- **3e. It reads zero,** as Java's arrays and the team's unboxed store do. No cost. A program that breaks the rule reads `0.0` where an array of objects raises.
- **3f. It raises, by the written bit, tested at each read.** One more load and test on every read of the hot path; not measured. With 3d, about one rung for both (this review's estimate).

**How they weigh.** Transactions are settled; 3a and 3b differ in price, and 3b keeps the settled answer at less of it. 3c to 3f change only what a program that breaks the specification's own rule sees, and the specification puts that rule on the programmer; the team's unboxed store took 3c and 3e. 3d and 3f keep arrays of numbers alike to arrays of objects, at a cost that 3f puts on every read.

## 5. Fork 4: walk's store for `RR64` arrays

Walk runs the same library text, so under 1a it runs the witness `typecase`, and its loader answers the new store's name with walk's own operation (F-333).

- **4a. Walk answers with its boxed `AtomicArray`,** as the prototypes did: one operation in walk's `ArrayOps.java`. Under 3c or 3e, walk and the compiled path then differ on a program that breaks the specification's rule, and P-180 makes a difference between the paths a defect to fix.
- **4b. Walk answers with its own `double[]` store** (`interpreter/glue/prim/JavaRR64ArrayStoreObject.java`), given `put`, the generic names, the semantics of fork 3, and walk's own transaction tracking, since P-169 keeps walk's array writes inside walk's transactions. About 1 to 2 rungs (this review's estimate). Walk's speed does not count (P-29); the point is that both paths do the same.

**How they weigh.** 4a costs least and leaves a difference only where a program breaks a rule; 4b costs walk's rungs and leaves none. Under 3d and 3f, 4a leaves none either.

## 6. Fork 5: the order of A and B

A rung cannot build on another rung of its own batch (PLAN, "The principle for the batches"), so work that needs the store lands in the store's rung or in a later batch.

- **5a. A first, alone; B after.** Lands the store with no gain: 17 to 21 % slower on the store probe's base, up to 9 % on F1. Each later rung of B is measured against the slower store.
- **5b. B's parts that need no store first, then A with B's reads.** First the loader's hook with U's rules a, c and p, and the code generator's Z and M; then A with U's read rule, in one rung or in the next batch. Measured: rules a and c without a `double[]` store took 13 % and 6 % off F1 (slice H, "Uac"), and Z gained on top of U in every round. Each step lands a gain.
- **5c. A with the product's kernel first (2b), then 2d's rules.** The store never lands alone, and the largest measured gain comes first: 55 to 73 % off F1 (slice 3, on 1g's field; on 1a's store not run, inferred alike).
- **5d. A and the whole of B in one batch.** Where B's reads build on A's store, that is 5b or 5c packed into fewer batches, with the dependent part in A's rung.

**How they weigh.** 5a is the one order that lands a measured slowdown. 5b fits 2d alone, 5c fits 2e; both measure each step as it lands.

## 7. Fork 6: when the work happens, against P-33's order and P-85's "after the switch-over"

The phases are ordered: phase 4, the switch-over, with microGPT's slice first under the one library and "the move of the compiled tests and the prelude's deletion" last; phase 5, microGPT compiles, "its static types, the array design and the code generator's open gaps"; phase 6, microGPT fast (P-33). P-33's text adds: "Code-generator work goes on beside that order, under either library (P-37)." P-85 brings A and B back "after the switch-over"; it was written when the switch-over was one step before phase 5 (review-queue item 634, open, no default). Item 633 is settled: the compiled tests' move and the prelude's deletion come after microGPT compiles. Climb batch 41 targets microGPT's three programs compiled on the one library, 7 of 7 each.

- **6a. After the prelude's deletion,** P-85 as written (item 634, way (b)). The names work (the step that makes the one library the compiled path's own by default; PLAN, phase 4, step 4), the tests' move and the deletion, 2 to 5 batches by the record's estimate (`reviews/arrays-timing-2026-12-07.md`, section 3), come before any of this work. Each array rung then serves one library.
- **6b. On the one library under the selection, after climb batch 41 lands and before the names work** (item 634, way (a); way 3b of `reviews/arrays-timing-2026-12-07.md`). "After the switch-over" is read as "once the compiled path runs microGPT on the one library". P-33 lists the array design in phase 5, which comes before the deletion. Its cost: until the deletion, each array rung keeps the prelude's compiled tests passing too, since one build serves both (F-381). Nothing in A or B rests on the prelude (inferred: every probe ran under the selection).
- **6c. Split: B's compiled-path work now, A after the switch-over.** P-33 and P-37 let code-generator work go on beside the order, and U, Z and M are such work. A's store waits, and with it every gain that needs the store: U's reads and the kernel.

**How they weigh.** 6a delays microGPT fast by the names work, for no reason that the probes found. 6b keeps P-33's list of phases and reads P-85's words anew, which is his to decide. 6c keeps P-85's words for A and holds back the largest gains until after the names.

## 8. Fork 7: how the product reaches the programs' views

In C4, 39 % of the reads inside the product's closures go through a program's view, and in C5 28 % (slice H, section 6, counted over 20 steps). Only 5 of C4's 47 products a step and 7 of C5's 23 have two library matrices as operands; every other has a program's view or its transpose (slice 2, section 2). No library text can name these objects, so U's read rule keeps their call and its box, and slice 3's kernel gathered them through `get`, a box each, once a product. Left alone, a third of the product's reads keep their boxes under every option of fork 2. His notes of 2026-11-15 on C4's layout, one parameter vector with views or several arrays, stay review-queue item 626, in his words: "when we start working on compiled arrays, we might have to reconsider some of this designs and explore alternatives that are split into several arrays".

- **7a. A library protocol by which a matrix answers its store, offset and strides,** a view included, so that the kernel and U's read rule read it directly. An api change made in the library's own way (P-27). About 1 rung (this review's estimate); the roadmap's stage 2 counts it inside its 3 or 4.
- **7b. The views made library matrices, or C4 split into nine sized matrices** (item 626). Model or vocabulary lines, each shown as a diff (P-87).
- **7c. The loader's pass applied to the views' own classes,** which it expands at their sizes. No library or model line; the pass learns each view's shape by a table or a mark.

**How they weigh.** 7a serves every view a program writes, without a model line. 7b answers item 626 and changes the model. 7c ties the pass to each program's classes.

## 9. Fork 8: the bounds checks that the static sizes can remove

His question of 2026-12-12, in his words: "Does the array designs have an alternative that can use static sizes to eliminate bounds checks completely by proving the access patterns will always be safe, so that we get performance advantage from the reified sized types." No fork above had it. The sized-bounds probe answered it on F1 and on N (`perf-probes/sized-bounds/REPORT.md`; every variant's quick checks 7 of 7, with the floor's values to the last bit).

**A primer.** C5's row lift copies the rows of a result into a new matrix (`run-c5/fable/lib/ArrayAlgebra.fss:89-93`):

```
rows⟦nat r, nat c⟧(f: Vector⟦RR64,c⟧ → Vector⟦RR64,c⟧, m: Matrix⟦RR64,r,c⟧): Matrix⟦RR64,r,c⟧ = do
    out = matrix⟦RR64,r,c⟧()
    for i ← 0#r do y = f(row(m, i)); for j ← 0#c do out[i,j] := y[j] end end
    out
  end
```

- On the compiled path each subscript, `out[i,j]` and `y[j]`, passes two checks. First the library's bounds check: `offset` tests `0 ≤ i − b0 < s0` for each index (`Library/FortressLibrary.fss:2631-2638`, rank 2 at `:2945-2953`). Then the JVM's range check, where the store reads or writes its Java array.
- Here neither can fail: `j` runs over `0#c`, and `c` is the size that the types of `out` and `y` hold. Nothing in the compiler uses that today: no optimization uses a size (F-129).

**Where the checks are, and who put them there.**

- The library's check is Jan-Willem Maessen's. The rank-1 `offset`, "Offset converts from b0 indexing to 0 indexing, bounds checking en route", and the rank-2 one are in the repository's first commit, `72ae6881b1` (2007-01-04, `ProjectFortress/FortressLibrary.fss:340-349` and `:522` there), on `trait Array1[\T, nat b0, nat s0\]`: the lowest index and the size were static parameters from the start. In `bb0f48ae45` (2007-09-13) he put the subscript into the shared array trait as `opr[i:I]:E = get(offset(i))` and wrote above `get` "0-based non-bounds-checked indexing" (`Library/FortressLibrary.fss:2393`, `:2405`). So a subscript checks, and code that knows its range calls `get` and does not. (`git blame -w` of these lines on `main` stops at `5a68404fdf`, 2012-07-19, one of the roots where the conversion cut the history (`coordinator/lineage.md`), and names its committer; `git log --follow -- Library/FortressLibrary.fss` and `git show` of the two commits above give the authorship.)
- The JVM's check belongs to the JVM: every array instruction (`aaload`, `daload` and the stores) makes it. Today's `Object[]` store has it (`compiler/runtimeValues/FortressArrayStore.java`), and so does any `double[]`.
- Where a step meets them (the probe's section 3): every call of `offset` comes from the vocabularies, 114K a step in C5 and 40K in C4; none from the library or a model line. The library's product reads by `get`, so its 438K and 497K reads a step (F-499) pass the JVM's check alone.

**The team's earlier text and its later word.**

- The specification gives its lowest-level array, the memory sequence, a second subscript at a static index, `opr [\nat k\] [j: IntegerStatic[\k\]]: T where { k < n }`, and says "If the subscript is a static expression, then its validity is checked statically, and no exception will occur at run time"; the same for a static range (`Specification/advanced-lib/binary.tex:233-262`; the same text in the 1.0 specification of 2008, `Specification-1.0-frozen/advanced-lib/binary.tex`). That proves a constant index, not a loop's. The library has neither type.
- Its FAQ asks "How can a programmer create variable-sized arrays in Fortress, and how to take advantage of the static bounds checking offered by the language at the same time?", and answers with a link to a wiki page that no longer exists (`Specification/appendices/FAQ.tex:55-57`).
- The later word is the compiled path's design of 2009 to 2011: the class loader stamps each generic instance with its static arguments, a size included, in the class's name (`Papers/Implementation/MethodMapping.tex:134-151`), and writes a size that a body reads in as a constant (F-129, P-41). That is half of his picture. Nothing of the team's uses the constant to remove a check: the checker has no rule for an index, `compiler/optimization/` holds only `Unbox.java`, which nothing calls (F-129), and the code generator's case for a subscript never runs: a note in it signed "JWM 9/4/09" asks that the subscript become a method call before it, as the desugarer now makes it (`compiler/codegen/CodeGen.java:7107-7111`; the probe's "Defects").
- P-84 keeps the sizes in the array types, as "central to the team's design".

**The library's own way.** Code that knows its range reads by `get`, with no bounds check: the generators, the element-wise closures, and the product's leaf and recursion (`Library/FortressLibrary.fss:2385-2387`, `:3142-3172`). The author knows the range; nothing proves it.

**The peers.**

- Java: the JVM checks every array access, and the language cannot skip one. C2 removes the range checks of a loop whose index is the counter times a constant plus a value fixed in the loop, by loop predication or by range-check elimination; the probe's machine code shows both (its section 4).
- Swift: each `Array` subscript is checked; the optimizer removes a check that it can prove, and `-Ounchecked` removes them all. Swift compiles a specialized copy of generic code for its arguments, with the arguments in the copy's mangled name. Since Swift 6.2 a type can take an integer generic parameter, as `InlineArray<4, Double>`, whose subscript labelled `unchecked` skips the check (SE-0452, SE-0453).
- Rust: each `a[i]` is checked, and an iterator needs no index; LLVM removes a check that it can prove, as after an `assert!` on the length; `get_unchecked`, in `unsafe` code, skips it. An array `[T; N]` has its size in its type, and generic code is compiled once for each `N`.
- Julia: each access is checked; `@inbounds` skips the checks of a block at the programmer's word, and `--check-bounds` sets them for a whole run. A method is compiled for its arguments' types, and `StaticArrays.jl`'s `SVector{3,Float64}` has its size in its type.
- Fortran: the compilers make no check by default, and a flag adds them, as gfortran's `-fcheck=bounds`.
- None of the five proves an index safe in its type checker from a size in a type: each leaves it to the optimizer, or to the programmer's word.

**What was measured.**

- Layer 1, the library's check. Read at each site, not built: the sizes prove 55 % of C5's calls of `offset` and 77 % of C4's, by two rules. Rule A: an index bound by a range written with the array's size, as `for j ← 0#c` above: 7 % and none. Rule B: the parameter of a function given to a tabulator of that size, as `tabulatedVector⟦RR64,n⟧(fn i ⇒ a[i] / b[i])`: the rest. Those sites rewritten by hand to read by `get` (G): on N, C5's step 1.12 ms shorter (19 %, every round of seven), C4's −0.12 ms, mixed; with no bounds check anywhere (O), −0.98 and −0.10 ms. On F1, over three rounds, C5's gain lies within the spread; C4 was 1.04 ms slower under G in each round, which the probe does not explain.
- The gain is all in the rank-2 `offset`, about 68K calls a step in C5 and 7K in C4, about 15 ns a call. Adam's rank-1 sites cost nothing measurable. Why a rank-2 call costs that much, and why O gains as much as G, was not looked for; the probe infers that `offset` without its check is small enough for C2 to inline, and its tuple goes.
- Layer 2, the JVM's check, on N. In slice 3's product loop, C2 keeps the range check at both reads of every multiply-add. With a kernel for each layout and the sizes passed as values, it keeps the check of each read whose stride is a size. With the kernels stamped into each instance of `mul`, it leaves no range check in the inner loop and unrolls it four times. A `double[]` of exactly the size, tested at entry, changes nothing. The kernels' own time halves: 0.77 to 0.43 ns a multiply-add in C4, 0.93 to 0.42 in C5, every round; the checks are 0.11 to 0.14 ns of that, and the constants' other effects the rest. On the step that is 0.07 to 0.09 ms, about 1.5 %, below what the step's timing resolves (−0.07 and −0.24 ms, mixed).
- On a Fortress leaf (slice H's pass) C2 removes no range check until the leaf's counters are JVM `int`s and the store's access is plain; then it clears the inner loops of the instances whose operands have one layout. Those two changes are worth more than the checks: plain access 1.2 to 1.9 ms, the `int` counters 0.5 to 0.7 ms; the eliminations themselves move the step less than the spread.

**What is not this fork's choice.** The probe's fourth question, the store's plain access, is fork 3's: he answers it there, by 3a or 3b. The probe adds one weight to 3b: on a Fortress leaf, C2 removes the range checks only with plain access. Whether plain access meets the specification's memory model is no one's choice: the coordinator has a worker read `Specification/basic/memory-model.tex` against 3b before the rung that builds it, and the question comes to him only if the team's sources disagree.

**The options.** Two layers, one choice each: an answer names one option of each, such as "8c, 8f". The first layer holds the probe's questions 1 and 2, the second its question 3.

The library's check:

- **8a. The checker proves an index bound by a range written with the size, and the compiler reads by `get`.**
  - Does: a `for` loop reaches the checker as `exp.loop(fn x ⇒ body)` (`compiler/desugarer/PreTypeCheckDesugaringVisitor.java:378`), so for `(lo#n).loop` the checker knows that `x` lies in `lo#n`. Where a subscript's receiver is a `ReadableArray1⟦T,b0,s0⟧` or an `Array2⟦T,b0,s0,b1,s1⟧`, and each index is such a parameter whose `lo` and `n` are the receiver's `b` and `s` in written form (P-55), the checker marks the subscript. The subscript's desugarer then emits `get(i − b0)` or `put` in place of the call of `opr[]`. Walk does not run the checker (P-12) and keeps every check; a proven check never fires, so the two paths agree.
  - Touches: `scala_src/typechecker/impls/Functionals.scala` (the subscript, `:2209`), a fact on a function literal's parameter, the mark on the node, `compiler/desugarer/AssignmentAndSubscriptDesugarer.scala` (`:75`); tests on both paths. No library, model or vocabulary line.
  - Reach: 7 % of C5's calls of `offset`, none of C4's. Gain: not measured alone.
  - Cost: 1 rung (the probe's section 9).
- **8b. 8a, and the tabulators' promise stated in a type of the function's parameter.**
  - Does: the library states that a tabulator calls its function only inside its range, by a new library type for an index that lies in `0#n`, given to the function's parameter. The checker reads it as it reads 8a's range. A program's own tabulator states it in its own signature, and the checker checks its body against it (inferred).
  - Touches: 8a's files; `Library/FortressLibrary.fsi` and `.fss`: the new type, the signatures of `tabulate`, `tabulatedVector` and `ivmap`, and the subscripts or the conversion that the new type needs, since `ZZ32` is a value object that no type extends (inferred); the vocabularies' `tabulatedMatrix`, and C4's literals that name their parameter `ZZ32` (inferred).
  - Reach: 55 % of C5's calls and 77 % of C4's. Gain on N: C5 −1.12 ms (19 %, every round), C4 within the spread.
  - Cost: 2 to 3 rungs, 8a's and 1 to 2 more (the probe's estimate).
- **8c. 8a, and the tabulators' promise kept in a table of the checker.**
  - Does: the checker lists the library's operations that call a function only inside a range that they name: the range's `loop`, which 8a already relies on, and `tabulate`, `tabulatedVector` and `ivmap`. No api changes.
  - Touches: 8a's files and the table.
  - Reach: 55 % and 77 % only where the table covers the programs' own `tabulatedMatrix`, which both vocabularies declare and the library lacks: either the library gains a matrix tabulator for the table to list, or the checker follows a function that hands its function argument straight to a listed one (inferred; the probe's estimate does not say which it counts). Gain: as 8b.
  - Cost: 2 to 3 rungs (the probe's estimate).
- **8d. The vocabularies read by `get` at the sites that the sizes prove, as the library's own code does.**
  - Does: 9 lines of `ArrayAlgebra.fss` and 11 of `FlatArrays.fss` call `get` and `put` in place of the subscript, as the probe's scratch copies did (`proven-c5.patch`, `proven-c4.patch`). A vocabulary line is not a model line, so no diff is due (P-87).
  - Touches: the two vocabularies only.
  - Gain: as 8b; it is the variant that the probe timed.
  - Cost: no compiler rung. The library no longer reports a wrong index at those sites. At rank 2, a column index past the row's end reads an element of the next row and raises nothing, since `__DefaultMatrix.get` reads `mem.get(i s1 + j)` (`Library/FortressLibrary.fss:3253`; inferred).
- **8e. Every bounds check stays,** as today. No rung, no gain.

The JVM's check:

- **8f. The class loader stamps each instance of the product's kernel with its sizes.**
  - Does: with 2b's kernel, the loader copies the kernel's dispatcher and a kernel for each layout of the operands into each instance of `Matrix`'s `mul`, and writes that instance's sizes in as constants. The store's semantics, as fork 3 sets them, stay.
  - Touches: `runtimeSystem/InstantiatingClassloader.java` (the hook) and 2b's kernel class; 130 lines in the probe. It needs 2b first, and few layouts: a program's own view is gathered (fork 7).
  - Gain: the kernels' own time −43 % (C4) and −50 % (C5), every round; the step −0.07 and −0.24 ms, mixed.
  - Cost: 1 rung on top of 2b (the probe's estimate); five more methods in each instance of `mul`, 7 instances in C5 and 9 in C4, whose load cost was not measured.
- **8g. One kernel for all sizes,** as slice 3 built it. C2 keeps the range checks in its inner loop. No rung.
- On a Fortress leaf, under 2d without 2b, the JVM's check has no option of its own: C2 removes it once 2d's `int` counters, its read rule r with constant strides, and fork 3's plain access are built.

**How they weigh.**

- His question asks for a proof. 8a, 8b and 8c prove from the sizes in the checker; 8f has HotSpot prove the kernel's indices from stamped constants, his own picture. 8d gains the same as 8b with no compiler work, by the author's word, the library's own way; it drops the report of a wrong index at 20 sites, and at rank 2 can read a wrong element with no error.
- Where the gain is. The library's check costs C5 about 1 ms once N is in, and nothing measurable before it, nor in C4, which has few rank-2 subscripts. Rule A alone (8a) reaches 7 % of C5's calls; the gain lies in rule B's sites. Part of it may come without a proof, if the 15 ns is the inlining that the probe infers (inferred, not measured).
- 8b against 8c. 8a's rule already rests on one library operation's promise, the range's `loop`; 8c lists more of them, with no new type and no api change. 8b puts the promise in the library's own text, as the sizes are (P-84, P-27), where any tabulator can state it and the checker checks it; the specification's typed static index, `IntegerStatic⟦k⟧`, is its precedent. But it adds a library type that the specification lacks, for an index known only to lie in a range, and it changes signatures and vocabulary lines (inferred). Both need the programs' `tabulatedMatrix` covered for C5's gain.
- The JVM's check. 8f halves the kernel, but the kernel is 0.16 ms of N's 4.5 to 5.8 ms step today. As 2d shrinks the rest toward F-356's bound of 0.15 to 0.65 ms (section 10), the kernel's 0.07 to 0.09 ms becomes a larger share (inferred). 8f is the team's direction, specialization in the loader (item 320), paying in decision B, where fork 1 found the loader pays. In September, with boxed elements, a loop bounded by a size constant was no faster than one bounded by the store's length; its cost was elsewhere, about 31 ns an element (F-129; `perf-probes/nat/size-cost.md`). Unboxed, the constant halves the kernel: the sizes pay once B is built.
- What no option reaches: an index read from data or computed by arithmetic (the probe's classes C and D: 45 % of C5's calls, 23 % of C4's) keeps the library's check under every option.

**The recommendation.** 8c and 8f, both after 2b's kernel lands, since neither gain shows before it: the checker proves ranges and the library's tabulators from the sizes, by a table that extends 8a's rule, with the programs' `tabulatedMatrix` covered; and the loader stamps each instance of the kernel with its sizes. 3 to 4 rungs: 8c 2 to 3, 8f 1. 8c over 8b because it adds no type that the specification lacks and keeps the api; over 8d because he asked for a proof, and the checker gives one where the author's word does not.

## 10. What reaches the goal, and how far each option gets

At one thread, against Java's 0.11 to 0.135 ms a step with Adam, rough across the two machines (section 1.4).

- F1, about climb batch 41's floor: 12.6 to 14.4 ms, about 95 to 130 times Java's step. F1 at `whole`: about 75 to 95 times.
- A alone (1a or 1g): the floor, or up to 9 % slower.
- 2a, the store's natives at the leaf: 3 to 8 % below the floor.
- 2c on the product written at `RR64`: within the spread of the floor to 7 % below it.
- 2d's part inside one method (U with Z and p): 9.0 and 9.2 ms, about 65 to 85 times.
- 2b's kernel for the product: 4.3 to 5.9 ms, about 30 to 55 times.
- Fork 8 on 2b's kernel, as measured on N: the proven sites read by `get`, C5's step 1.12 ms shorter (19 %), C4's within the spread; the stamped kernels, 0.07 to 0.09 ms off the step, within its spread.
- The bound of a fully unboxed library shape (F-356): 1.4 to 4.8 times plain loops, about 0.15 to 0.65 ms (inferred).
- So no measured option comes within ten times of Java's step. What is left after the kernel is code whose numbers cross calls, closures and cells as boxes (Adam, the row lift, the subarray assignments, the indices), which only 2d with descriptors reaches, and no probe built descriptors. The speed roadmap's later stages (vector instructions, batches across cores, `float`) go past the scalar baseline and build on these.
- The recommended answers below come to about 19 to 26 rungs in all: 1a 2 to 3, 2d 10 to 13, 2b 3 or 4 with the views' protocol, 4b 1 or 2, and fork 8's 8c 2 to 3 and 8f 1 (this review's sum of the estimates above; fork 8's are the sized-bounds probe's).
- None of these answers is needed by climb batch 41. Fork 6's is needed before any array rung; forks 1, 3 and 5 before the first; fork 2 before B's first rung; forks 4 and 7 before the rungs that touch walk's store and the product's reads; fork 8 before the rungs that follow the kernel, since 8f builds on 2b's kernel and 8c's gain shows only once the kernel is in. No probe touched the checker count or the distance to the switch-over, which stand at 0 and 0 at the last landed gate (PLAN, "Where we stand"; F-53).

## 11. The recommendation

- **1a**: the store chosen by the library's witness `typecase` in `PrimitiveArray`, for every number type. It departs from his lean toward the loader for A, since the loader's layout measured no speed of its own and the loader pays in B.
- **2e**: both layers for the language, with the product's kernel beside them.
- **3b, 3c, 3e**: the transaction asked once per method; for a second write and an unwritten read, the team's own unboxed store's way.
- **4b**: walk's `RR64` arrays on walk's own `double[]` store, so that both paths do the same.
- **5c**: A with the kernel first, then fork 8's two rungs, then 2d's rules inside a method, then descriptors. Fork 8 comes before 2d's rules because its gain is measured with the kernel in, 1.12 ms on C5 for 8c's sites, while U's measured gain lay in the product, which the kernel takes (fork 2, 2e).
- **6b**: on the one library after climb batch 41, before the names work.
- **7a**: a library protocol by which any matrix, a view included, answers its store, offset and strides.
- **8c, 8f**: the checker proves ranges and the library's tabulators in range from the sizes, by a table that extends the rule for ranges, and the compiler reads those sites by `get`; the class loader stamps each instance of the product's kernel with its sizes, so that C2 drops the range checks from its inner loop.
