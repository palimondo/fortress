<!-- Plan of the unboxing probes for array decisions A and B (P-85), written 2026-12-11 for the curator by a delegated planner: three slices that scratch prototypes can build to measure how far unboxing takes microGPT's compiled step (the code generator by static type, the class loader's specialised instance, and the two together), what each measures and leaves out, the files and risks of each if built for real, when each stops early, and what the team's own traces say of a design that uses both layers. Nothing here was run or measured; nothing is recommended. Workers run the probes from this plan. Read on 2026-12-13: the probe builds this plan sets key compiler paths to named library classes and functions (its tables, "first `mul`"; its ":141", "The gain does not depend on where the table comes from"); P-190 rules that shape out as a design, so each option built for real takes a general form (`reviews/array-design-decisions-2026-12-12.md`, section 1.6). -->

# The unboxing probes: plan

Decided, and taken as given: unboxed doubles are required (P-17); each number type's array is stored unboxed, with the sizes in the types (P-84); each built-in number type is one value object, so a value of static type `RR64` is of that one class (P-178). Open: array decision A (how an array made through the generic traits gets its unboxed store) and decision B (where unboxed arithmetic happens), P-85.

This plan names no design. Each slice ends in numbers, for the curator.

## 1. What the probes start from

**Measured** (the three reports; none of it run again for this plan):

- The compiled step is 27.7 ms (C4h) and 20.7 ms (C5h) at one thread, against Java's 0.135 ms (`perf-probes/microgpt-compiled/REPORT.md`, section 1).
- 63 to 65 % of it is the library's `Matrix.mul`, inclusive. Number boxes are 53 to 61 % of the bytes: `ZZ32` 28.5 to 29.5 %, `RR64` 20.9 to 24.9 %, `Boolean` 3.4 to 6.7 % (same report, section 4).
- A `double[]` store alone (W1, `store.patch`) made the step 17 to 21 % slower, since each read makes a box; with the product's leaves in `double` (B1, `arith.patch`) it was 6 to 13 % faster than base (`perf-probes/unboxed-store/REPORT.md`, section 1).
- The other costs: the lookup table (a) 21 % of C4h's step, the task where nothing forks (b) 10 to 11 %, the product's leaf ×1.3 to ×1.4 at grain 16 (`perf-probes/naive-costs/REPORT.md`, section 1; the first report, section 8).

**Read in the code, and it shapes every slice:**

- **The step's hot arithmetic is at the static type `T`, not `RR64`.** `Matrix.mul`'s leaves are `pr : T = get(a,b) other.get(b,c)` and `res.put((a,c), res.get(a,c) + pr)` in `trait Matrix[\T extends { Number, MultiplicativeRing[\T\] }, nat s0, nat s1\]` (`Library/FortressLibrary.fss:3123`, `:3142-3150`). The element-wise operations are closures over `T` (`:3134-3141`). `PrimitiveArray`'s `get` is `cast[\T\](mem.get(i))` (`ProjectFortress/LibraryBuiltin/NativeArray.fss:15-25`). The code generator compiles each of these once, as a template; `RR64` appears only when the class loader renames `T` (F-18).
- **The product's indices are at the static type `ZZ32`, also inside the template.** `mma` and `mm` take six `ZZ32` each (`FortressLibrary.fss:3144`, `:3170`), and the `ZZ32` boxes are the largest class of bytes.
- So a rule "unbox where the static type is `RR64`" reaches, in the library's generic code, nothing that is typed `T`; the same rule for `ZZ32` reaches the indices. A specialised instance class reaches the `T`-typed code, but only after instantiation, where no static type of the checker remains, only JVM descriptors.

Both options are therefore probed against this fact, and the third slice (section 5) exists because of it.

## 2. What all three probes share

### The tree and the floors

- **Tree.** The base that the worker's brief names. If it names none: `f3a61e53ab`, seeded from `/home/user/fortress-base40b`, the tree of the reports and of the plan-41 patches. One worktree per probe (`references/worktrees.md`). All variants of one probe run from one tree, by class-path shadows and private caches, as `perf-probes/unboxed-store/run.sh` does (`lib`, `overlay`, `steps`, `jfr`, `check`); copy that script and extend it.
- **F0, the programs unmodified.** The tree with the four wall fixes of `compile-ladder/plan-41/probes/`: `r1435/fix.patch`, `r1436/r1436-fix.patch`, `apl-compiled/r1063.patch` and `apl-compiled/r1441.patch`. With them C4 and C5 run with no hack (`r1435/REPORT.md`, `r1436/REPORT.md`, section 1 of each). The drivers are the speed probe's `C4Steps.fss` and `C5Steps.fss`, on the unhacked programs. F0's figures are not C4h's: C4's rank-3 product now goes through the library's `[:] :=`, which the hack took away.
- **F1, the floor of climb batch 41.** F0 plus `naive-costs/a-opened-size-table.patch`, `naive-costs/b-arm-in-line.patch` and `microgpt-compiled/matrix-leaf.patch` at grain 16. This is the step that unboxing will land on.
- **S, the reference store.** `unboxed-store/store.patch` (W1) on a floor; and **B1**, `unboxed-store/arith.patch`. They anchor every probe to the store report.

If a patch does not apply to the tree, repair it in the worktree and say so; that is not a stop.

### What to measure, for every variant

1. **The values first.** Each program's quick check compiled, 7 of 7, at 1 and at 4 threads, with the losses 3.365966947584851 and 3.4242727838717717 at steps 1 and 2; `unboxed-store/StoreCheck.fss` compiled and under walk. A variant whose values move is not timed: unboxed code multiplies and then adds, as the boxed code does, and never fuses the two.
2. **The step's time.** 300 steps, `FORTRESS_THREADS=1`, then 4. Steady window: steps 100 to 300. Report the minimum and the median of step plus Adam, as the naive-costs probe does (its section 5 gives why the minimum). At least three rounds; in each round the variants run one after another; a gain is the median over the rounds of the differences inside a round. Add rounds where a pair changes sign.
3. **The allocation, by JFR.** One recording of 600 steps per variant (`settings=profile`, `delay`, `jdk.ExecutionSample#period=2ms`, `jdk.ObjectAllocationSample#throttle=2000/s`, `jdk.ThreadAllocationStatistics#period=1s`); drop each thread's first allocation sample. Per step: all bytes, and the bytes of `RR64`, `ZZ32` and `Boolean` boxes, of task objects, of tuples, of `double[]` and `Object[]` (`unboxed-store/perstep.py`).
4. **The boxes left, by site.** New for these probes: group the `RR64` and `ZZ32` allocation samples by the first frame that is not a `make` or a constructor, and put each site in one class: a read from a store; the result of arithmetic; a value crossing into a closure, a task or a call; a value at a generic place (`T`, `Any`); a mutable variable's cell; other. Give MB a step and the count (bytes over 24 for an `RR64`, over 16 for a `ZZ32`). This table is what tells a later design how many boxes each boundary still makes.
5. **The time's parts**, by `jfr-breakdown.py`: store, box, mulrec, forkjoin, lookup, libclos, libobj.

### Telling an option's gain from the other fixes'

- Every variant is built on F1, and the first variant of each probe is built on F0 as well. The option's own gain is the paired difference on one floor: (floor + option) against (floor), and against (floor + S) where the option contains a store.
- The difference between the gain on F0 and on F1 is the interaction, and is reported as such. It is expected (inferred, not measured): with the leaf, more of the step is the leaf's arithmetic and less its recursion, so unboxing has more to remove on F1 and less of the indices' boxes.
- No figure of one session is set beside another session's. Each probe times F0, F1, F1+S and F1+B1 again in its own rounds.

### The machine

One timed session at a time on the machine, nothing else beside it; the three probes take turns for their timed sessions and may build in parallel at `nice -n 19`. Name the machine with every table (`references/records.md`, "Timings and citations"). The store report's session ran at a load of 16 to 19 and its rounds changed sign; wait for a load under about 2 before a timed session, and say the load.

### What each probe commits

A folder `explorations/perf-probes/unboxing-<slice>/` with `REPORT.md`, the scratch patches, `run.sh`, the tables' scripts and the JFR summaries; no edit of the original tree, no record file (`references/committing.md`, on a probe).

## 3. Slice 2: the code generator unboxes by static type

Option 2, the way B3. The team's trace: `compiler/optimization/Unbox.java`.

### The slice

Three parts, each a scratch patch, added one at a time.

- **G, the rule, inside one compiled method** (`unbox.patch`: `CodeGen.java`, `VarCodeGen.java`). An expression whose static type is `RR64` is compiled to leave a `double` on the JVM stack where one of these holds, and as today otherwise:
  - a float literal;
  - a read of an immutable local of static type `RR64` that no closure, local function or task names: the local lives in a `double` slot;
  - a call that the checker resolved to one declaration of `RR64` whose body is a `builtinPrimitive` of a `double` helper (`simpleDoubleArith`'s arithmetic and `Math` functions, `Library/FortressLibrary.fss:386` on): the generator calls the helper itself, `invokestatic` on `double`s, not the boxing wrapper under `native.`; C2 makes `dadd` and `dmul` of them;
  - a call of a store native of part T below.

  The value is boxed, with the library's `make`, where its consumer needs an object: an argument, a return, a field, a tuple, a captured variable, a place typed `T` or `Any`. Comparisons keep their boxed `Boolean`.
- **T, the hot path's text at `RR64`** (`text.patch`, library only, on S). The generator can only see `RR64` where the source says `RR64`. So the slice writes the product once more at `RR64`: a private function of `FortressLibrary` with `mul`'s body (the F1 form, with the leaf), over two stores of `JavaArrayStore` with new natives `getRR64(i: ZZ32): RR64` and `putRR64(i: ZZ32, v: RR64): ()`, bound to `double` helpers of `arrayOps` over W1's `FortressRR64ElementStore`. `Matrix.mul` reaches it by the library's own device, a witness `typecase` and `cast` (the store report, section 2, "The device"), once per product, where the result and both operands are `__DefaultMatrix` over `RR64` element stores; any other operand keeps the generic body. Under G the leaf then compiles to two unboxed reads, `dmul`, an unboxed read, `dadd`, an unboxed write.
- **Z, the indices** (`unbox-zz32.patch`, the generator only). The same rule for `ZZ32` at one boundary: the parameters of a local function that only its own block calls, as `mma` and `mm`. The closure's class gets a second entry whose parameters of static type `ZZ32` are `int`s, and the block's calls of the function use it. This part needs no text at `RR64`: the indices are `ZZ32` in the template itself.

The variants, in order: F1, F1+S, F1+B1, **F1+S+T** (the text, compiled by today's generator), **F1+S+T+G**, **F1+S+T+G+Z**, and F1+Z alone. On F0: F0, F0+S+T+G.

- G's own gain is (F1+S+T+G) against (F1+S+T): the same source, two generators.
- T's part, the text and the direct reads, is (F1+S+T) against (F1+S).
- Against the natives: (F1+S+T+G) beside (F1+B1). B1 keeps the operands' reads boxed and does the arithmetic in Java; G does both in generated code.
- Z's own gain is (F1+Z) against F1, and (F1+S+T+G+Z) against (F1+S+T+G).

### What it leaves out, and why the number still tells

- **No `double` in any descriptor**: parameters, returns, fields, tuples, captured variables and cells stay boxed (but Z's one entry). The slice measures the rule where a value stays in one method, on the path that holds most of the step. What crosses a boundary shows in the table of boxes left, by boundary: that table is the estimate of what the full option still has to remove, and at which boundary.
- **Only the product has text at `RR64`.** The element-wise operations, the row lift, Adam and the programs' own products (`Blocks`' product, the `Diag` objects) keep their boxes. The product is 63 to 65 % of the step, so a gain there is visible; the rest is bounded by the same table.
- **Only `RR64`, and `ZZ32` at one boundary**; no other number type, no `Boolean`.
- **Mutable variables stay in their cells**; nothing inside `atomic` changes.
- **The store is W1's**, with its three dropped semantics (the store report, section 3).
- The text at `RR64` stands in for whatever would make the hot code `RR64`-typed in a real build: written twins in the library (W2, W3), copies made at compile time, or the loader (slice H). The slice measures the generated code, not that choice.

### If built for real

**Files.**
- Code generator: `compiler/codegen/CodeGen.java` (the expression visitors `forOpExpr`, `for_RewriteFnApp`, `forMethodInvocation`, `forFnRef`, `forLocalVarDecl`, `forVarRef`, `forFloatLiteralExpr`, `forIf`, `forBlock`, `forTupleExpr`, `forFnExpr`, `forLetFn`, `forObjectDecl`; the object's factory, whose comment at `:6045` reads "when we unbox, this will be type-dependent"), `VarCodeGen.java` (every kind of variable), `FreeVariables.java` and the task classes (captured values), `compiler/NamingCzar.java` (`jvmTypeDesc` and the descriptors of the special types, `:560-584`), `compiler/OverloadSet.java` (a dispatch method's parameters and its calls of the bodies), `compiler/codegen/ManglingMethodVisitor.java`; `compiler/optimization/Unbox.java` as the table of representations.
- Class loader and runtime: `runtimeSystem/InstantiatingClassloader.java` (the arrow, tuple and closure classes that it synthesises take `FRR64` today: `instantiateArrow`, `instantiateWrappedArrow`, `instantiateConcreteTuple`, `instantiateClosure`), `Instantiater.java` and `MethodInstantiater.java` (a `T` renamed to a type whose values are `double`s is no rename), `compiler/runtimeValues/MutableFValue.java` (a cell of a `double`), `nativeHelpers/` wrappers (`FortressMethodAdapter`).
- Library: none for the rule itself. For reach into generic code: text at each number type, or slice H.
- Walk: no file. Walk keeps its `FFloat`.

**Size** (an estimate, nothing built): 7 to 10 rungs. The rule inside a method, for `RR64`; parameters and returns of functions and methods with one declaration; overloaded names and their dispatch methods; closures and arrow types; fields and object factories; mutable variables, cells and tasks; tuples; then the other six number types and `Boolean`, which repeat each step by table.

**Risks.**
- **Dispatch.** A value of static type `RR64` has that class (P-178), so a call on it of `RR64`'s own declaration needs no test. An overloaded name that has an `RR64` declaration beside one at `Any`, `Number` or a type parameter is entered through a dispatch method on objects (`OverloadSet`): each such name needs an unboxed entry beside the boxed one, or a box at the call. An `asif`, a `typecase` and `SEQV` on an `RR64` need a box or their own unboxed form; `SEQV` compares a float by its bits (P-168).
- **Generics.** Every crossing between `RR64`-typed code and `T`-typed code makes a box or opens one. Today one box flows through many places; unboxed, a value that crosses twice is boxed twice. The option can add allocation where the generic library sits between two `RR64` places. The table of boxes left measures it. A method declared at `T` and defined at `RR64` (an object below `Matrix[\RR64,…\]`) needs a bridge between the two descriptors.
- **`atomic`.** A mutable `RR64` variable or `var` field is a cell that a transaction tracks (`MutableFValue`, `BaseTask.inATransaction()`); unboxed, it needs a `double` cell with the same tracking, or stays boxed. The store natives of part T bypass `TXReadSlot` and `TXWriteSlot`, which take an `Object[]` (`runtimeSystem/Transaction.java:216`, `:292`; F-351): a transaction over elements of a `double[]` needs slots of its own, whose validation compares bits.
- **Parallelism.** A value captured by a task is a field of the task object; the arms of `do … also do` and of a forked call capture `RR64` and `ZZ32` values.
- **Walk's half.** None in code. The two paths must agree (P-180): the unboxed code must call the same helpers or the same IEEE operations as the boxed code, in the same order.
- **The specification.** No sentence of the language changes. `Specification/appendices/future.tex:29-44` records the team's note on unboxed types ("We mean an ``unboxed type'' with the `value` modifier"; "No object identity"): the rule relies on a value object having no identity, which `Specification/basic/objects.tex:24-35` and P-168 give. A value object with a `var` field (R-112) is outside it.

### When to stop early

- **A wall.** The loader's renaming breaks a template that holds `double` instructions (a `VerifyError` or a wrong slot when a class of a generic trait loads): record it, keep G to code outside templates, go on with T's function, which is not generic in `T`. If that fails too, stop: the finding is that the generator's rule cannot live in a template without the loader's help, which is slice H's question.
- **A wall.** The static type of an expression is not on its node where the generator needs it: stop G at the forms where it is, and name the others.
- **No sign of the gain.** If (F1+S+T+G) is within the rounds' spread of (F1+S+T) after five rounds and the `RR64` boxes a step did not fall, C2 already removes what G removes: stop G, report, and run Z alone.
- **Budget.** G is meant as some hundreds of lines. If it passes about 800 lines or two days without the leaf compiled unboxed, stop and report the forms that resist.

## 4. Slice 3: the class loader makes the specialised instance

Option 3, the way W6 (A4), with B2 for the arithmetic. The team's trace: the stub in `runtimeSystem/InstantiatingClassloader.java:168-172`.

### The slice

- **L, the layout** (`loader-layout.patch`: `InstantiatingClassloader.java`, a new scratch class beside it). Where the loader has expanded the template of `NativeArray$PrimitiveArray` and the first static argument is `RR64` (it holds the arguments as it expands: `readAndExpandGenericThing`, `:451-484`), it rewrites the expanded bytes before it defines the class:
  - the field `mem` becomes a `double[]` of the instance, made at the length `n`;
  - `get`, `put`, `init00` and `init0` read and write it, boxing and unboxing at their boundary as the template's descriptors ask;
  - two more methods, `getD(int): double` and `putD(int, double)`, read and write it bare.

  No library file changes, and walk loads nothing new. Two forms of the access, to keep two questions apart: **Lv** mirrors the boxed store's costs (volatile access, the transaction asked at each access, as W1's store does), **Lp** is plain array access.
- **N, the arithmetic as whole operations** (`loader-ops.patch`: the loader and one Java class of operations). A table in the loader names methods of classes instantiated at `RR64`: first `mul` of the `Matrix` springboard, then, as the budget allows, the element-wise `+`, `-`, `scale` and `pmul`. Where the loader expands such a class, it keeps the template's body under another name and puts in its place a test and a call: if the result and the operands are `__DefaultMatrix` over specialised `PrimitiveArray`s, a Java operation over their `double[]`s; otherwise the kept body. The Java product adds in the recursion's order, as the leaf does, so no value moves.

The variants, in order: F1, F1+S, **F1+Lv**, **F1+Lp**, **F1+Lv+N**, and, for N's own part, F1 with the leaf's grain set to `whole` (`matrix-leaf.patch`, the product as one leaf in Fortress). On F0: F0, F0+Lv.

- The layout's own gain is (F1+Lv) against (F1+S): the same boxes at the same reads, the store behind a trait against a field of the instance. Decision A's ways differ in speed only by this figure.
- What the store's semantics cost is (F1+Lp) against (F1+Lv).
- N's gain apart from the algorithm's is (F1+Lv+N) against (F1 at `whole`): one leaf in both, boxed Fortress against `double`s in Java. Against the natives at the leaves: beside (F1+B1).

### What it leaves out, and why the number still tells

- **Only `PrimitiveArray` at `RR64`**: no other number type, not the immutable arrays. Every `RR64` array of both programs keeps its elements there (F-333).
- **No mark from the code generator**: the instances and methods to specialise are a table in the patch. The gain does not depend on where the table comes from.
- **The store's three semantics**: a transaction over an element is refused, the once-only initialisation and the error at an unwritten element are dropped, as in W1's prototype. The programs open no transaction; Lv against Lp prices the access costs.
- **N is B2**: it replaces the operation, and reaches only the methods in its table and only default operands (a `TransposedMatrix` keeps the generic body). The step's other code keeps its boxes; the table of boxes left names them.
- **The specialised class is derived from the expanded template**, not written by hand, since an object's class holds the forwarding methods of its traits. If the rewrite of `PrimitiveArray` proves too large, the fall-back for L is the report's reading of W6, the loader replacing the call of `arrayOps.make` by W1's helper; that fall-back measures the same store as S and so gives no layout figure. Say which form ran.

### If built for real

**Files.**
- Class loader: `runtimeSystem/InstantiatingClassloader.java` (`loadClassHoldingLock`'s branch for a generic, `:291-375`; the stub's `getClass`), `Instantiater.java`, `MethodInstantiater.java`, `InstantiationMap.java`; a new specialiser.
- Code generator: `CodeGen.java` and `NamingCzar.java`, for a mark in the template or in its translation data (the `xlation` that the loader reads) that names what to specialise, so that the loader holds no table of library names.
- Runtime: `compiler/runtimeValues/FortressArrayStore.java` and `FortressRR64ArrayStore.java`, `runtimeSystem/Transaction.java` (slots over a `double[]`), `nativeHelpers/arrayOps.java`.
- Library: `ProjectFortress/LibraryBuiltin/NativeArray.fss` only if the elements move from the Java store into a field of the Fortress object, which the team's form of an instance with a `[D` field needs (F-18, F-333). For the arithmetic: B2's bindings, or nothing if slice H's rewrite does it.
- Walk: no file; it instantiates in its evaluator and keeps its stores (F-18).

**Size** (an estimate): 4 to 6 rungs for the layout: the hook and its mark; `PrimitiveArray` at `RR64` with its semantics; the transactions over its elements; the other number types by table; the immutable arrays. The arithmetic is apart: B2 is a rung for each family of operations, B3 is slice 2 or slice H.

**Risks.**
- **Dispatch.** The specialised class must be the same type as the instance that it replaces: the same name, interfaces, RTTI and methods, or a run-time type test or a dispatch method's arm that tests `PrimitiveArray⟦RR64,n⟧` fails. The loader chooses a call's opcode from the called class's file (`references/compiler.md`, "The runtime"); a class that no file holds must answer there too. Read R-408 and R-559 before any failure at load.
- **Generics.** The instance's methods keep `T`'s boxed descriptors, so a read still makes a box unless its caller is specialised too: alone, the layout is S (measured slower). Each size makes a class (F-129): the specialiser runs once per size, and C4's row views open sizes at run time.
- **`atomic`.** As for slice 2's store: `TXReadSlot` and `TXWriteSlot` take an `Object[]` (F-351). The array store's tracking of elements is part of the switch-over's design; a specialised array must keep it or the curator must drop it (the store report's question 3).
- **Walk's half.** Walk's arrays stay boxed, so the two paths differ in store and not in values. N's Java operations run compiled only; walk runs the template's Fortress. The two must give the same bits: the order of the additions is the risk, and the quick checks compare it.
- **The loader itself.** It rewrites without stack-map frames, so the class files stay at version 1.6 (`references/compiler.md`, "What the code generator does"); a rewrite that needs a newer instruction or a frame is out. Its history is searched linearly on each load (`InstantiatingClassloader.java:110`, `:261`).
- **The specification.** No sentence changes. `future.tex:42` records "Do we want to permit arrays of fixed bounds to be unboxed? No. Unboxed arrays are a different other thing", against a segment of another array: the note is about the language's `value` types, not about the store of a library array, but a reader of the design should see it. P-84 decides the store.

### When to stop early

- **A wall.** The rewritten class fails verification or a type test that the template's class passes, and the cause is not found in a day: fall back to the replaced `arrayOps.make` call, say that the layout figure is not measured, and go on with N on S's store.
- **No sign of the gain.** If (F1+Lv) is within the rounds' spread of (F1+S) after five rounds, the layout has no measured speed of its own: say so, and do not refine L. N still runs, since it carries the option's arithmetic.
- **N beside the leaf.** If (F1+Lv+N) is not faster than (F1 at `whole`), stop before the element-wise operations: the product is the largest part, and the others cannot show more.
- **Budget.** L is meant as one rewrite of one class. Past about 500 lines of scratch Java for L, take the fall-back.

## 5. The team's design: one design in two layers?

**The traces, and what each says.**

- **`compiler/optimization/Unbox.java`** (read). Written by David Chase: created 2009-03-07 (`bce8b45ae9`, 189 lines) and extended 2009-03-11 (`ecd4c41e05`, "Some work on unboxing optimizations"); the later commits that touch it are mechanical (a `StringBuilder` sweep, the copyright notice), and no code calls it (F-129). It is a table of representations by type, not a pass: "Cases for unboxing: 1) primitive. ZZ{8,16,32,64}, RR{32,64}, Boolean 2) singleton (non-generic) object. 3) unboxed fields 4) comprises unboxed", with a bit width and a JVM representation for each (`D` for `RR64`, `V` for a singleton), a tagged encoding for a `comprises` type and a concatenation for "structs". So it covers values and the layout of fields together. It says nothing of generics, of instantiation or of arrays.
- **The loader's stub** (read): `if (false) { // Here will go all the magic expando-stuff. }` in `getClass`. It is in the loader's first commit, 2009-07-29 (`4179cee844`, Chase), before any generic was instantiated ("Generic function instantiation working", 2009-10-15, `68272a9402`). The team's word for instantiating a template is "expand": `readAndExpandGenericThing`, `SAVE_EXPANDED_JAR`, "created by expanding a template" (`Papers/Implementation/MethodMapping.tex:107`), "classloader template expansion" (`Papers/Implementation/TypeMapping.tex:125`). The expansion was then built in `loadClassHoldingLock`, and the stub was left. **Inferred:** the stub is the place first kept for generic instantiation, which is built; nothing read ties it to unboxing or to an instance's layout.
- **The code generator's comment** (read): "when we unbox, this will be type-dependent", at the loads of an object factory's parameters (`CodeGen.java:6045`). The generator's author expected to unbox there, in the generator, at an object's fields.
- **A third trace, which the brief does not name: the bytecode optimizer**, `compiler/asmbytecodeoptimizer/` (read), by Christine Flood, 2010-02 to 2011: about 40 files, 4,450 lines. Its second commit says "First step to multiple optimizations (coercion removal, inlining, unboxing)" (`b54ba0abbd`, 2010-03-12). It reads a compiled jar, inlines the native wrappers, removes pairs of boxing and unboxing calls by abstract interpretation (`DefUseChains.java`, `MethodInsn.isUnBoxingMethod`), and writes the jar into `optimizedbytecode_cache` (`bin/BytecodeOptimize`). `GenerateUnboxedVersions.java` (2011) only prints which `FZZ32` parameters a method uses unboxed. The script `bin/debugOpt` puts `expanded.jar`, the loader's saved instances, on its class path beside the optimized jars. Its tests are switched off (`fortress.unittests.noopt=true`, F-185). Whether it runs on today's jars is not known.
- **The encoding paper** (read): "For the time being, some primitive types are treated as special cases", with `RR64` mapped to the class `FRR64` (`Papers/Implementation/TypeMapping.tex:91-110`; Chase, 2011-01-29, `5c13fce7ea`). The boxed classes are named as the present state. The papers under `Papers/RuntimeInstantiation/`, `Dispatch/`, `Types/`, `Variance/` and `Welterweight/` do not treat unboxing (searched for "unbox", "boxed", "specializ", "representation": no passage).
- **The specification's notes** (read): `Specification/appendices/future.tex:29-44` lists Jan-Willem Maessen's note #82, "Unboxed Types: the design space" (2007), and Guy Steele's email "Re: value vs unboxed" (2008): the `value` modifier means an unboxed type; "If we have a field or array of unboxed object type, the representation should not need to carry around header or type information"; a field or element of trait type that holds an unboxed value is boxed. The notes themselves are not in the tree.

**The answer.**

- **Read:** the team's notion is one: a `value` type is an unboxed type, and the same notion covers a local, a field and an array element (`future.tex`; `Unbox.java`'s four cases). The planned places of the work were the code generator (`CodeGen.java:6045`) and a pass over the generated bytecode (the optimizer).
- **Read:** no source states a design in which the class loader unboxes, alone or with the code generator. The loader's stub does not say it.
- **Inferred:** the design cannot stay in one layer. A generic is compiled once and expanded per instantiation (F-18), and the library's arithmetic is typed `T` (section 1). A representation chosen by type therefore becomes known, for that code, only at expansion. So either the expansion applies the representation, or the generic code keeps boxes at every `T`. `Unbox.java` (March 2009) predates the loader (July 2009) and generic instantiation (October 2009), so its silence on instantiation says nothing either way. `debugOpt`'s class path shows only that the optimizer's author ran optimized jars beside the loader's saved instances, not that the optimizer was to run on them.
- So "a hybrid" is not the team's stated plan; it is what their one notion of an unboxed type requires once generics are expanded by the loader, and their three traces are its parts: the table of representations, the removal of boxes on bytecode, and the place where `T` becomes `RR64`.

## 6. Slice H: the two together

**Probe it: yes**, for a reason that sections 1 and 5 give and no number yet tests. Slice 2 reaches `RR64`-typed source and needs written text to reach the hot path. Slice 3 reaches the instance and needs natives for the arithmetic. Only the combination reaches the library's `T`-typed code with neither. Its probe is last, since it reuses a part of each.

### The slice

In this order:

1. **From slice 3: the hook and the layout.** L as built there (Lv), with `getD` and `putD`.
2. **From slice 2: the rule, applied to instantiated code.** Where the loader has expanded a class at `T := RR64`, a pass over the expanded bytes (`loader-unbox.patch`) does on JVM descriptors what G does on static types. In such a class `T` reads `FRR64`, so the pass can see it. Within one method it:
   - replaces a call of `RR64`'s arithmetic, reached through the interface of `MultiplicativeRing⟦RR64⟧` or of the object itself, by the `double` helper, with its operands opened;
   - replaces a call of `get` or `put` on a specialised `PrimitiveArray`, where the receiver's class is known in the method, by `getD` or `putD`;
   - removes each pair of a box made and opened inside the method, and keeps the box where the value leaves the method.

   Its classes, for the slice: the closures of `mul` (`mma`, `mm`, and the leaf under F1) at `RR64`, the `Matrix` springboard at `RR64`, `__DefaultMatrix` and `__DefaultVector` at `RR64`. A table in the patch names them.
3. **The mechanism for step 2.** First try the team's: `asmbytecodeoptimizer`'s abstract interpretation and `DefUseChains`, called on one class's bytes. Give it half a day. If it does not run on today's class files, write the pass with ASM's tree and analysis jars, which are on the class path (`ProjectFortress/third_party/asm/asm-tree-9.10.1.jar`, `asm-analysis-9.10.1.jar`).
4. **Then Z** from slice 2, unchanged, for the indices.

The variants: F1, F1+S, F1+Lv, **F1+Lv+U** (the pass), **F1+Lv+U+Z**, and slice 2's F1+S+T+G and slice 3's F1+Lv+N again in the same rounds.

- The combination's own gain is (F1+Lv+U) against (F1+Lv).
- Against written text: (F1+Lv+U) beside (F1+S+T+G). The hot path's code should be nearly the same; the figure tells whether deriving it at expansion loses anything.
- Against natives: beside (F1+Lv+N).
- Its reach: the table of boxes left of (F1+Lv+U) against slice 2's, site by site. The sites that only the pass reaches are the `T`-typed ones outside the product.

### What it leaves out, and why the number still tells

- **Nothing crosses a method unboxed**: descriptors keep `FRR64`. As in slice 2, the boxes left by boundary are the estimate of the rest.
- **A table of classes**, not a mark, and only `RR64`.
- **`getD` only where the receiver's class is known in the method.** A read through the trait (`Matrix`'s `get` on an operand that may be a `TransposedMatrix`) keeps its box unless C2 removes it; the table of boxes left counts those reads. They are the first candidates for a descriptor that carries a `double`, which no slice builds.
- The store's semantics, as in slice 3.

### If built for real

It is slice 3's hook and layout, then slice 2's rule in two places: the generator for source typed at a number type, and the loader for code typed `T`, both reading one table of representations (`Unbox.java`'s role). Files: those of both slices; `Instantiater.java` and `MethodInstantiater.java` carry the rewrite of a `T` whose values are `double`s (slot widths, the load, store, return and duplicate instructions, the calls through `T`'s interfaces). Size (an estimate): slice 3's 4 to 6 rungs and slice 2's 7 to 10 share the hook, the store and the tables, and the loader's rewrite adds 3 to 4: 12 to 16 rungs in all. Risks: both lists, and one of its own: one template then has several expanded forms that differ in more than names, so a defect can show at one instantiation only, and every test of a generic must run at a number type and at an object type.

### When to stop early

- **Slice 3's L did not stand**: without the specialised instance there is no `getD`; run U with the arithmetic rule only, on S's store, and say so.
- **A wall.** The expanded bytes of a closure of `mul` cannot be analysed (the analysis needs frames or a class that is not loaded yet): stop U at the classes where it can, and name the others.
- **No sign of the gain.** (F1+Lv+U) within the spread of (F1+Lv) after five rounds, and the `RR64` boxes a step not below F1's: the pass removes only what C2 removes. Stop and report; the remaining boxes cross methods, which no slice here reaches.
- **Slice 2 stopped at its first wall** (the loader's renaming breaks `double` instructions in a template): then slice H's pass is the only form of the rule that can reach template code; raise its budget in place of G's.

## 7. Order, and what the curator gets

1. Slice 2 and slice 3 build in parallel, in two worktrees. Their timed sessions take turns.
2. Slice H starts when slice 3's L stands and slice 2's G compiles the leaf, or when either has stopped at a wall that section 6 names.
3. Each report gives, per variant and per program: the step's minimum and median at 1 and 4 threads with the paired gains, the bytes and the boxes a step, the boxes left by site, the time's parts, the values, the machine and the loads; then what the slice leaves out, the walls met, and the questions for the curator as decisions not taken.

**What the three sets of numbers bear on**, without choosing:

- Decision A: (F1+Lv) against (F1+S), the layout's own speed; (F1+Lp) against (F1+Lv), the price of the store's semantics.
- Decision B: G's gain, N's gain and U's gain on one floor, each against B1's; and Z's, for the boxes that are not `RR64`.
- Reach: the boxes left by site under each, which says how much of the step each way can touch at all.

## 8. Not done for this plan

No build, no run, no measurement. No patch was applied to see whether it still applies. The sizes in rungs are estimates from reading. `git blame` and plain `git log -- <path>` mislead in this repository (`research/authorship.md`, "Caveats"); the dates above come from `git log --follow` and `git log --full-history`, and from `git show` of the named commits.
