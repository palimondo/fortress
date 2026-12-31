<!-- The plan of the chunk "step" (6 entries of FACTS) of the clarity workflow's re-sort mode (tools/record-clarity/resort.md): entries that a decision cites, so that the coordinator reads them whole at each start, and that came in after the workflow's last run of 2026-12-04. By the coordinator's clone, 2026-12-25, at `686e65dc2a`; review-queue item 724. -->

# The plan of the chunk "step": what microGPT's compiled step costs, and where its values live

**Why this run.** The coordinator reads these entries whole at each start, since a decision of the curator's cites them. Each has passed a record landing, which brings an entry in line with its batch, and none has passed this workflow. The curator wants entries "so that they don't contain what they do not need to contain. They point to reports where they need to". They "mustn't contain things that go easily out of date. They must be evergreen." So the processor, the boot time, the load, the JDK's build, flags, counts to the unit and line numbers stand in the report that the entry names. The entry keeps the claim, its limits, and one size of an effect where a decision turns on it. A measurement stays as the measurement of the commit that it was taken at.

**What the decision takes from an entry stays in it,** with its conditions. The line below names it. POSITIONS itself does not change here.

**The map does not know these entries.** The sorting map of 2026-12-02 and the checks of 2026-11-24 were made before them. This plan stands in their place: the subjects and the fates below are the clone's, by one reading of the entries, and no source was opened for them. Where a rule of `resort.md` or a source says otherwise, the rule and the source hold, and `proposals.md` says so.

## Receivers and givers outside the chunk

None. The chunks `step`, `classes` and `calls` run side by side, and no claim crosses from one into another by this plan. The five chunks of `tmp/side-loaded-facts/` were rewritten on the same evening, so an entry that one of these points to can read otherwise by now: look at it in `FACTS.md`.

## The entries

- F-489: rewritten in place. Subject: where the time of microGPT's compiled step went, at one commit.
- F-491: rewritten in place. Subject: microGPT compiled against the one library.
- F-497: rewritten in place. Subject: the `double[]` store under boxed reads: what it gains.
- F-498: rewritten in place. Subject: plain against volatile element access with the transaction asked.
- F-502: rewritten in place. Subject: the team's traces of unboxing.
- F-519: rewritten in place. Subject: the places that hold the built-in types' representations.

### F-489
- The plan's line: F-489 · rewritten in place: "where the time of microGPT's compiled step went, at one commit".
- Fates: P-186 cites it for the matrix product's share, P-193 for the collector's pauses and the bytes of number boxes: these stay, as the measurement of the commit that the entry names. Each other part of the split once, with its share. What later work changed (F-506, F-507) stays as a pointer. The second probe's recordings, the machine, the load, the flags and the code lines are the report's.
- Its claims, word for word (C1 is the opening):

~~~
C1. In microGPT's compiled step, the library's matrix product, which at the measured commit `8f138278c7` recursed down to single elements, took about two thirds of the time.
C2. `Matrix.mul` with its local functions `mm` and `mma` (`8f138278c7:Library/FortressLibrary.fss:3141-3193`) held 63 % (C4) and 65 % (C5) of the execution samples at one thread, with every cost below it; its own recursion code, the two closures, held 30 and 33 %, each call taking six boxed `ZZ32` indices and each `do … also do` split making a task object, at that commit (since the arm-in-line change, a split at one thread makes none: F-507); the product's leaf now stops at the grain knob in each dimension (F-506), so its splits are made only above the leaf.
C3. By the innermost frame at one thread, the other parts are: the lookup of generic instances at a size opened at run time, 16 % of C4's samples and 21 % of its step by difference, and in C5 1.7 % of the samples and nothing of the step by difference (F-456, the opened size's call); the array store (the `arrayOps` wrapper, `FortressArrayStore`'s volatile element access, `NativeArray`), 13 and 16 %, and the library's array objects' `get` and `put`, mainly `TransposedMatrix.get`, 6 and 7 %; box construction, 10 and 15 % (F-11, the boxes); the fork/join task code, 12 %, though nothing forks at one thread (F-350, the forks); the other library closures and range loops, 5 to 8 %; run-time type tests, 2.4 %, a floor, since a test inlined into generated code counts for the method that holds it; the transaction checks, `BaseTask.inATransaction()` at captured mutable locals and the store's `getCurrentTransaction()` at each element access, 1.5 to 1.9 % sampled and 2.7 % of the step by difference (F-460, the compiled local's check), where on a scratch floor the store's volatile access and transaction check together take 11 to 14 % of a step about half as long (F-498); the program's own code, 1 to 1.6 %.
C4. Of the bytes allocated, about 52 MB a step in C4 and 39 MB in C5, number boxes are 53 and 61 %, about 20 to 30 MB a step, task objects 25 to 27 % and tuples 6 to 10 %; GC pauses take about 1 % of the run.
C5. A second probe's recordings of the same programs gave box construction 9 and 15 % of the samples and number boxes 52 and 61 % of the bytes.
C6. Most boxes escape: the product passes six boxed `ZZ32` indices into each call of its two closures, and each split's task object holds them (inferred from the sampled frames and classes; no inlining log read).
C7. Which boxes C2 removes in the step, and which it leaves, is measured on scratch floors (F-501).
C8. The whole cost of boxing, with the allocation inlined into its callers, is larger than the construction's share, and sampling cannot separate it (inferred).
C9. At four threads the fork/join code takes 28 to 30 % and the step is 18 to 25 % slower than at one.
C10. So the product's shape, and in C4 the lookup, cost more than the boxes, and the transaction checks are small.
C11. Limits: JFR samples name the innermost method, so code with no frame of its own (type tests, the allocation fast path, interface dispatch) counts for the method that holds it; one recording per program and thread count; each program ran with a one-line change to its vocabulary that took it past its compiled wall (F-488, F-491); the four-thread recordings ran at a load of 3.6 to 6.5 and are rough.
C12. Evidence: measured on a scratch tree at `8f138278c7` by `perf-probes/microgpt-compiled/run.sh <tree> jfr` and `jfr-breakdown.py`, and the shares by difference by class-path shadows in pairs (`shadow-notx.patch`, `shadow-closure-table.patch`) in one session of three rounds; the second probe's recordings by `perf-probes/unboxed-store/run.sh <tree> jfr`, on a scratch tree at `f3a61e53ab`, at a load of 18.7 to 23.3.
C13. Detail: `perf-probes/microgpt-compiled/REPORT.md`, "1. The answer" and "4. The breakdown"; the second probe's recordings, `perf-probes/unboxed-store/REPORT.md`, "4. The measurements".
~~~

### F-491
- The plan's line: F-491 · rewritten in place: "microGPT compiled against the one library".
- Fates: P-7, P-8, P-33 and P-198 cite it for the claim that the three programs compile and run. That and what does not hold with it stay. How often each check was seen, by which script and on which tree: one line of evidence.
- Its claims, word for word (C1 is the opening):

~~~
C1. Compiled against the one library, microGPT's three quick checks, C4's, C5's and the APL program's, run as written, 7 of 7 each, at one thread.
C2. Each program compiles, links with no error and runs with no workaround.
C3. C4's and the APL program's full checks also run compiled, 40 of 40 each, and C5's comparison with C4, `MicroGptAgainstC4`, runs 14 of 14, all on the landed tree `b8fccfd90d`; C5's quick check also runs at four threads.
C4. Limits: the fixes that the three quick checks need are those of F-490 (the dispatch through a later supertrait), F-474 (the generic functional method's call), F-492 (the checker's walks of a grammar) and F-493 (the template gap's parentheses); C5's quick check at four threads ran before the landing on rung C's tree, not on the landed tree; the steady time of a step after the JIT's warm-up is F-508's.
C5. Evidence: observed once each: the quick checks in the gate's compiled check of `b8fccfd90d`, `explorations/coordinator/tools/mg-compiled.sh`, each program compiled on the one library in a fresh folder, linked (link 0) and run at one thread, 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' each; C4's full check on rung K's tree by `explorations/compile-ladder/plan-41/probes/composition/run3.sh` with `FULL=1`, 'VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS'; C5's quick check at four threads on rung C's tree by `run3.sh <tree> c`; the two full checks and C5's check beside C4 on the landed tree `b8fccfd90d` by `run3.sh <base build> landed` with `FULL=1`, 40, 40 and 14 (`compile-ladder/plan-42/probes/base-measures/REPORT.md`, section 2).
C6. Detail: `reviews/batch-41-review.md`, "microGPT compiled: the commit stage's new step, against the probes' floor and the Java step"; `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "5. Programs run old against new"; `compile-ladder/rung-checker-static-name-capture/REPORT.md`, "7. microGPT compiled"; `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "3. The APL program compiled".
~~~

### F-497
- The plan's line: F-497 · rewritten in place: "the `double[]` store under boxed reads: what it gains".
- Fates: P-84, P-85 and P-193 cite it: the store gains nothing while reads return boxes, and the loader's way names a library class, which P-190 rules out as a design. Both stay, with the three semantics that the prototypes drop. The sessions, spreads, machine and loads are the report's.
- Its claims, word for word (C1 is the opening):

~~~
C1. On the compiled path, a `double[]` store for `RR64` arrays, whether chosen in `PrimitiveArray`'s field or given to the instance by the class loader (way A4 of array decision A), does not make microGPT's step faster at one thread while its reads return boxes.
C2. Array decision A, how an array of a number type made through the library's generic array traits gets its unboxed store (P-85), is decided: it builds P-192, the loader's layout by the element type's representation.
C3. The class loader's way runs as a scratch prototype: in `InstantiatingClassloader.readAndExpandGenericThing`, after the renaming and before `defineClass`, ASM's tree API gives the expanded `PrimitiveArray⟦RR64,n⟧` a `double[]` field in place of the store in `mem`, and moves the bodies of `get`, `put` and `init` onto it.
C4. The class keeps its name, supertypes, `RTTI` field and methods, so every type test and dispatch arm sees the same type, and it verifies.
C5. It keeps `T`'s boxed descriptors, so each read still makes a box, and both ways make as many `RR64` boxes: in one session's recordings about 25 MB a step in C4 and in C5, against about 10 MB on the boxed store (F-501, the boxes C2 leaves).
C6. In two sessions of paired rounds the two ways differ by less than the rounds' spread in six of eight timings (C4 and C5 at one and four threads), and the loader's field is faster in the other two.
C7. At one thread neither way is faster than the boxed store beyond the rounds' spread in any session, and the store in the field is slower for C4 in one session, every round; at four threads the loader's field is faster for C5 in one session, and within the spread elsewhere.
C8. On the programs hacked past their walls at main's code then, under a heavy load, the store in the field made the step slower.
C9. So decision A's two ways do not differ by speed, and a `double[]` store gains only with unboxed arithmetic on its elements (F-500, decision B's prototypes).
C10. Limits: scratch patches, not in the tree (`perf-probes/unboxed-store/store.patch`, `perf-probes/unboxing-slice3/loader-layout.patch`); `RR64` only; both drop three semantics of the boxed store: an element access inside a transaction is refused, a second initialisation writes, an unwritten element reads 0.0; measured on C4 and C5 on the scratch floor F1, main's code at `21e272587a` with seven patches, among them the wall fixes that let C4 and C5 run unhacked and the product's leaf at grain 16 (`perf-probes/unboxing-plan/PLAN.md`, section 2).
C11. The loader's prototype names `PrimitiveArray` in a table of the loader: a path keyed to a named library class, which P-190 rules out as a design, so it stays a measurement; a mark from the code generator that names the class, the plan's way to build it, moves the name and keeps the keying (`reviews/array-design-decisions-2026-12-12.md`, section 2, 1g).
C12. The design is the general rule of P-192: the loader gives an instance its layout from the compiler's one table of representations, by the element type's representation, a rule that gives every class, a program's own included, the layout alike; no build of it is measured.
C13. Evidence: measured: under each way, the quick checks 7 of 7 at one and four threads, their lines the floor's byte for byte, and `unboxed-store/StoreCheck.fss` passing; the timings, the fastest steady step's median paired difference, in the sessions of the three slices on 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), JDK 25.0.5, every run at `nice -n 19` beside other agents' work, at loads of 2.3 to 14.6.
C14. Detail: `perf-probes/unboxing-slice3/REPORT.md`, "2. What was built", "1. The numbers" and "5. The allocation a step"; `perf-probes/unboxing-sliceH/REPORT.md`, "1. The numbers"; `perf-probes/unboxing-slice2/REPORT.md`, "1. The numbers"; the hacked programs, `perf-probes/unboxed-store/REPORT.md`, "4. The measurements".
~~~

### F-498
- The plan's line: F-498 · rewritten in place: "plain against volatile element access with the transaction asked".
- Fates: P-193 cites it for the share of the step. The share, its form and its limits stay; the milliseconds, the rounds, the machine and the load are the report's.
- Its claims, word for word (C1 is the opening):

~~~
C1. Plain access to a `double[]` array store, against the boxed store's volatile access with the transaction asked at each element access, takes 11 to 14 % off microGPT's compiled step at one thread.
C2. It was measured on the class loader's `double[]` field (F-497) in two forms, with the same boxes: one reads and writes through a `VarHandle`'s volatile access and asks for the current transaction at each access, as `FortressArrayStore` does; the other uses plain `daload` and `dastore`.
C3. The plain form takes 1.97 ms off C4's step and 1.45 ms off C5's, each of the ten paired rounds, five for each program, of one sign; at four threads 7.7 % off C4's (four rounds of five), and within the spread for C5.
C4. How it differs from F-489: there the transaction checks alone, measured by difference with the boxed store on a scratch tree at `8f138278c7`, took 2.7 % of a step about twice as long.
C5. It prices the boxed store's semantics on the hot path, a choice the curator's to decide (`perf-probes/unboxed-store/REPORT.md`, "Questions for the curator", 3).
C6. Limits: in neither form does the store take part in a transaction, and the programs open none; a scratch patch (`perf-probes/unboxing-slice3/loader-layout.patch`); on the scratch floor F1 (F-497, the `double[]` stores' speed).
C7. Evidence: measured, five rounds of `unboxing-slice3/session.sh`, on 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), JDK 25.0.5, every run at `nice -n 19` beside other agents' work, at loads of 2.3 to 11.4; the quick checks' values unchanged.
C8. Detail: `perf-probes/unboxing-slice3/REPORT.md`, "1. The numbers" and "7. The time's parts, the stop rules, and N's element-wise operations".
~~~

### F-502
- The plan's line: F-502 · rewritten in place: "the team's traces of unboxing".
- Fates: P-191 and P-192 rest on it, on each of its three traces and on the specification's note: every trace stays with what it says and leaves out. The line numbers go; how the optimizer failed in a few words.
- Its claims, word for word (C1 is the opening):

~~~
C1. The team's traces of unboxing are a table of representations by type, a comment in the code generator, and a bytecode optimizer that failed on the one class of version 50 that it was run on.
C2. The table, `compiler/optimization/Unbox.java`, lists what to unbox (a primitive, a singleton object, unboxed fields, and a `comprises` clause whose types are unboxable) with a JVM representation for each; it says nothing of generics, of instantiation or of arrays, and no code calls it (F-129).
C3. The comment, at the loads of an object factory's parameters, says "when we unbox, this will be type-dependent" (`compiler/codegen/CodeGen.java:6379`).
C4. The optimizer, `compiler/asmbytecodeoptimizer/`, reads a compiled jar, inlines native wrappers, removes pairs of boxing and unboxing calls by abstract interpretation (`DefUseChains.java`) and writes `optimizedbytecode_cache` (`bin/BytecodeOptimize`); its tests are switched off (F-185).
C5. Run on the expanded leaf of `Matrix.mul` at `RR64` in `ByteCodeOptimizer.optimize`'s order: `Inlining` stops with a `NullPointerException`, since it reads the compiler's prelude jars by a relative path (`Inlining.java:308-310`) and inlines only calls into `CompilerBuiltin` and `CompilerLibrary`; `AbstractInterpretation` throws "pushStack: … causes stack overflow" (`AbstractInterpretationContext.java:153`); `DefUseChains` marks no value boxed, and its removal is commented out (`DefUseChains.java:57`); the class written back fails ASM's `CheckClassAdapter`.
C6. The class loader's empty stub, `if (false)`, whose comment promises "all the magic expando-stuff" (`InstantiatingClassloader.getClass`), is in the loader's first commit, before generic instantiation was built; the expansion is in another method (F-18), and nothing read ties the stub to unboxing (inferred).
C7. The specification's future-work appendix summarises a note in which a `value` type is an unboxed type, and a field or an element of such a type carries no header (`Specification/appendices/future.tex:29-44`); the note itself is not in the tree.
C8. No source read states a design in which the class loader unboxes.
C9. So an unboxing pass on compiled bytecode cannot build on the optimizer as it is.
C10. Evidence: read in the code and in the git history; the optimizer's failures observed once, on one class written at class-file version 50, before every compiled class rose to 69 (F-521), by a scratch harness (`perf-probes/unboxing-sliceH/TeamOptHarness.java`).
C11. Detail: `perf-probes/unboxing-plan/PLAN.md`, "5. The team's design: one design in two layers?"; `perf-probes/unboxing-sliceH/REPORT.md`, "The mechanism: the team's optimizer first, then ASM".
~~~

### F-519
- The plan's line: F-519 · rewritten in place: "the places that hold the built-in types' representations".
- Fates: P-204 cites it for the number of places. The list of the places stays, each by its class and method and in a few words, since the work on P-192 starts from it; the line numbers go. Climb batch 46, which has not landed as this plan is written, brings a table of which types cross into Java: write the entry for the base, and name in `proposals.md` each word that this makes false.
- Its claims, word for word (C1 is the opening):

~~~
C1. The built-in types' machine representations are written in twelve places of the compiled path, each a partial copy.
C2. The first five: `compiler/optimization/Unbox.java:19-250`, the team's table by type, which no code calls (F-502, the team's traces of unboxing); `NamingCzar.payloadObjects` (`compiler/NamingCzar.java:654-676`), each payload object's payload class (the run-time class that boxes its value, as `FZZ32`; the places below call it the box class) and JVM type, twelve of the one library's types with a JVM primitive, `ZZ8`, `ZZ16`, `NN8` and `NN16` at `I` among them; `NamingCzar.specialFortressDescriptors` and `specialFortressTypes` (`:572-642`), each type's box class, for descriptors; `FortressMethodAdapter.initializeTables` (`compiler/nativeInterface/FortressMethodAdapter.java:171-204`), each box class's `getValue` and `make` descriptors, for the native wrappers; and `NumeralCoercionFold.REPRESENTATION` (`compiler/codegen/NumeralCoercionFold.java:61-75`), each built-in type's Java class, for the numeral fold.
C3. Seven more: the run time's own maps, keyed by strings, each JVM holding the rows of its own library (`runtimeSystem/Naming.java:321-376`), which the loader reads (`Naming.javaDescForTaggedFortressType`, `:418`); the numeral emitters `CodeGen.forIntLiteralExpr` (`compiler/codegen/CodeGen.java:5835`) and `forFloatLiteralExpr` (`:3259`), chains on the type's bare name from `numeralTarget` (`:5786`), with their box classes from NamingCzar's constant pairs (`NamingCzar.java:207-245`); `CodeGen.NUMBER_CONVERSIONS` (`:9825-9837`), read by `convertNumber`; the literal and condition boxes written inline (`Boolean` at `:5755`, `:5912`, `:8429`; `Char` at `:7103`; `JavaString` at `:7114`; void at `:3526`, `:8406`; a size's `ZZ32` at `:9362`); the loader's size box, `FZZ32.make(I)` and `makeSize` by a literal class name (`runtimeSystem/MethodInstantiater.java:221-233`); the foreign-type tables from a Java type to a Fortress type for native bindings (`NamingCzar.java:424-463`, the prelude; `:481-504`, the one library) with the readings of the fourteen `…WithSpecialCompilerHack…` transfer helpers, written in two descriptor chains (`:385-407`, `:507-522`) and in the rewriter (`compiler/BuiltinPrimitiveRewriter.java:174-207`); and the checker's `NumeralConversion` (`scala_src/typechecker/CoercionOracle.scala:550-685`), a set of number types by bare name and which of them the code generator writes as a signed JVM constant.
C4. None of the eleven live places reads another and nothing checks them against each other, so a change of a built-in type's representation must change each of them.
C5. Two copies already disagree: the run time's maps have no `CompilerBuiltin$NN32` or `$NN64` row where NamingCzar enters the prelude's `NN32` and `NN64`, and they have `CompilerBuiltin$Vector`, which NamingCzar lacks; no run shows an effect.
C6. The numeral emitters read a type by its bare name where `payloadObjects` checks its api (`inSelectedLibrary`, `NamingCzar.java:682`).
C7. Walk has a copy of its own beside them, `StaticNativeApp.javaFor` (`interpreter/glue/StaticNativeApp.java:60`).
C8. The design for P-192, the rule of representations by type, gives them one table that all of them read, and P-193 refuses a new copy.
C9. Evidence: read in the code of `8d7128af67`; no run shows it.
C10. Detail: `representation-design/01-table-and-codegen.md`, section 2.5; `reviews/representation-design-types-2026-12-22.md`, "5. The corrections made"; the twelve without the checker's `NumeralConversion`, `reviews/compiler-architecture-review-2026-12-14.md`, "1.1 A type's JVM representation and its box: 11 places".
~~~

