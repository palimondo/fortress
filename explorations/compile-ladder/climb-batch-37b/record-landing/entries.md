<!-- The record-landing workflow's evidence of the entries: each FACTS and POSITIONS entry that 39d771869..fc9b75abb added, changed or removed (the batch 37b, landed at d56b64bcb, and the landing's own steps to fc9b75abb), written by evidence.py. -->

# The entries that the range changed

- The batch, 39d771869..d56b64bcb: 38 entries: F-19, F-35, F-53, F-63, F-79, F-85, F-175, F-240, F-276, F-279, F-285, F-286, F-303, F-305, F-306, F-312, F-314, F-316, F-323, F-324, F-325, F-327, F-329, F-330, F-332, F-341, F-356, F-363, F-367, F-368, F-379, F-397, F-398, F-417, F-418, F-419, F-420, F-421
- After the landing, d56b64bcb..fc9b75abb: 2 entries: F-383, F-415
- Now over 600 characters: 39 of 40: F-19, F-35, F-53, F-63, F-79, F-85, F-175, F-240, F-276, F-279, F-285, F-286, F-303, F-305, F-306, F-312, F-314, F-316, F-323, F-324, F-325, F-327, F-329, F-330, F-332, F-341, F-356, F-363, F-367, F-368, F-379, F-383, F-397, F-398, F-417, F-418, F-419, F-420, F-421

Each entry below: its size at the base, at the landing and now, its section now, its line at the base and now, the history blocks of the range (oldest first, each with who wrote it and its note), and the report sections that it or a block cites, as numbers [S1], [S2] ... into the last part, "The cited sections". Print an entry's whole history with `facts-extract.sh 'history:F-N'`.

## F-19, changed

- Size: at the base 2028 characters; at the landing 2028 characters; now 2028 characters, over 600.
- Section now: "Execution model".

At the base:

- F-19 **By the specification, the iterations of a `for` loop, the elements of a tuple, and the arguments of a call or an operator may run in parallel, and a program must assume that they do.** A `for` loop is sequential only if every generator is, as `seq(g)` or `sequential(g)` makes it. An implementation may also run them one after another (`evaluation/parallelism.tex:88-90`), so a program cannot count on parallel runs either. For the elements of a tuple and the operands of an operator, each path starts a task only where it judges it worth it: walk by `TupleTask.worthSpawning`, which also governs a call's arguments, and the code generator by `ParallelismAnalyzer`. Compiled, the arguments of a function call and of a dotted method call fork where the analyzer marked the argument tuple (`CodeGen.evalArg`; joins: F-350); it counts no call in the prelude's files (row 982) or of a function declared later in the file (row 987). A `for` loop over a range without `seq` runs by splitting the range into `do … also do … end` blocks. Under walk, every such block is a task, and walk's library splits a `ZZ32` range into chunks of at most 16 elements (F-350), and a range with a stride down to single elements (`Library/RangeInternals.fss:1498-1585`). Compiled, the first block runs in place, and each other block forks only where `BaseTask.forkIfProfitable` judges it worth it, as tuple elements do; the compiler prelude's `parloop` splits down to `FORTRESS_LOOP_CHUNK` elements, 1 by default. `FORTRESS_THREADS` sizes the pool of worker threads (the `fortress-repo` skill, "Parallelism and mutable state"). By grep, no program under `explorations/`, the model programs and the probes, writes `spawn`, which starts an explicit thread, or an `also do` block, so their parallelism comes only from loops, tuples and arguments. The revival's tests under `ProjectFortress/` write both. Source: `Specification/basic/expressions/for.tex:28-32`, `tuple-expr.tex:23-24`, `operator-app.tex:58-59`, `evaluation/parallelism.tex:50-80`.

Now:

- F-19 **By the specification, the iterations of a `for` loop, the elements of a tuple, and the arguments of a call or an operator may run in parallel, and a program must assume that they do.** A `for` loop is sequential only if every generator is, as `seq(g)` or `sequential(g)` makes it. An implementation may also run them one after another (`evaluation/parallelism.tex:95-97`), so a program cannot count on parallel runs either. For the elements of a tuple and the operands of an operator, each path starts a task only where it judges it worth it: walk by `TupleTask.worthSpawning`, which also governs a call's arguments, and the code generator by `ParallelismAnalyzer`. Compiled, the arguments of a function call and of a dotted method call fork where the analyzer marked the argument tuple (`CodeGen.evalArg`; joins: F-350); it counts no call in the prelude's files (row 982) or of a function declared later in the file (row 987). A `for` loop over a range without `seq` runs by splitting the range into `do … also do … end` blocks. Under walk, every such block is a task, and walk's library splits a `ZZ32` range into chunks of at most 16 elements (F-350), and a range with a stride down to single elements (`Library/RangeInternals.fss:1498-1585`). Compiled, the first block runs in place, and each other block forks only where `BaseTask.forkIfProfitable` judges it worth it, as tuple elements do; the compiler prelude's `parloop` splits down to `FORTRESS_LOOP_CHUNK` elements, 1 by default. `FORTRESS_THREADS` sizes the pool of worker threads (the `fortress-repo` skill, "Parallelism and mutable state"). By grep, no program under `explorations/`, the model programs and the probes, writes `spawn`, which starts an explicit thread, or an `also do` block, so their parallelism comes only from loops, tuples and arguments. The revival's tests under `ProjectFortress/` write both. Source: `Specification/basic/expressions/for.tex:28-32`, `tuple-expr.tex:23-24`, `operator-app.tex:58-59`, `evaluation/parallelism.tex:57-87`.

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: parallelism.tex :88-90 to :95-97; parallelism.tex :50-80 to :57-87; hunks read: rung L's box at :16-22 (git diff -U0 39d7718690 HEAD)

## F-35, changed

- Size: at the base 1166 characters; at the landing 1166 characters; now 1166 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-35 **The `FortressLibrary` api has 9 declarations with a dead size: a size parameter that occurs in none of the api declaration's parameter types or return type.** They are the three one-dimensional `subarray` methods, with `nat o`; the two-dimensional `subarray`, with `nat o0` and `nat o1`, and the three-dimensional one, with `nat o0` to `nat o2`; and the traits `Rank`, `Indexed1`, `Indexed2` and `Indexed3`, whose `nat n` occurs in no member's type but tells `Rank[\1\]` from `Rank[\2\]`, as `Rank1 extends Rank[\1\]` does (`FortressLibrary.fsi:1355`). The component's `subarray` bodies read their offsets as values. The api declarations check clean, since a size that reaches no type, name or value is no error (P-40). The census of 2026-09-21 found 25 and missed the three-dimensional `subarray`; the 17 vector and matrix operators have lost their sizes since (P-40). Where a component declares a function without the api's dead size, the export checker reports the api's declaration as missing, since it compares static-parameter lists by length, name and kind. Detail: `perf-probes/nat/REPORT.md` sections 2 (the 25, by line) and 7 (the export checker).

Now:

- F-35 **The `FortressLibrary` api has 9 declarations with a dead size: a size parameter that occurs in none of the api declaration's parameter types or return type.** They are the three one-dimensional `subarray` methods, with `nat o`; the two-dimensional `subarray`, with `nat o0` and `nat o1`, and the three-dimensional one, with `nat o0` to `nat o2`; and the traits `Rank`, `Indexed1`, `Indexed2` and `Indexed3`, whose `nat n` occurs in no member's type but tells `Rank[\1\]` from `Rank[\2\]`, as `Rank1 extends Rank[\1\]` does (`FortressLibrary.fsi:1363`). The component's `subarray` bodies read their offsets as values. The api declarations check clean, since a size that reaches no type, name or value is no error (P-40). The census of 2026-09-21 found 25 and missed the three-dimensional `subarray`; the 17 vector and matrix operators have lost their sizes since (P-40). Where a component declares a function without the api's dead size, the export checker reports the api's declaration as missing, since it compares static-parameter lists by length, name and kind. Detail: `perf-probes/nat/REPORT.md` sections 2 (the 25, by line) and 7 (the export checker).

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: FortressLibrary.fsi :1355 to :1363; hunks read: rung N's hunks at :137, :170, :493-494, :509-511 and :1081 (git diff -U0 39d7718690 HEAD)

## F-53, changed

- Size: at the base 1376 characters; at the landing 1377 characters; now 1377 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-53 **At the last landed gate, climb batch 37's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported, and classes the errors by root cause (F-54). At that gate it checks `value object Char` to its end, with no crash (F-334). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage; the component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and nothing crashes (F-233). A rise in either is reported and turns no gate red on its own; the count stage can still turn the gate red on the faults that F-66 names, such as a crash that no rung listed (P-39). A rung measured by either takes the last landed gate's tables as its starting values: that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv`, which holds the last landed gate's sites, none now (the `coordinator` skill's `references/batch.md`, "The checker count and the distance").

Now:

- F-53 **At the last landed gate, climb batch 37b's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported, and classes the errors by root cause (F-54). At that gate it checks `value object Char` to its end, with no crash (F-334). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage; the component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and nothing crashes (F-233). A rise in either is reported and turns no gate red on its own; the count stage can still turn the gate red on the faults that F-66 names, such as a crash that no rung listed (P-39). A rung measured by either takes the last landed gate's tables as its starting values: that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv`, which holds the last landed gate's sites, none now (the `coordinator` skill's `references/batch.md`, "The checker count and the distance").

History blocks of the range:

- Written by the commit stage: 2026-11-30 08:21Z · rewritten · by climb batch 37b commit stage: the last landed gate's figures from compile-ladder/climb-batch-37b/gate/distance.txt, its #total line, and checker-count.txt, its #total line; both 0, as before

Report sections that the entry cites: [S1] `references/batch.md`, "The checker count and the distance".

## F-63, changed

- Size: at the base 1265 characters; at the landing 1265 characters; now 1265 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-63 **The one library's api declares `String`'s `split` and `splitWithOffsets` once, abstract; redeclares no `zip` in `List`, where the inherited `ZeroIndexed.zip` serves; has `Condition.map` return `Condition[\G\]`, the component's type; and closes `QQ` by `comprises { ... }`.** `Condition` is the sequential generator trait at `Library/FortressLibrary.fsi:1008`. In their earlier forms, the pair declared twice and `List`'s `zip[\F\](other: List[\F\])`, the checker refused the api (measured). The other repairs tried, the plain pair kept once and a `zip` narrowed to `ZeroIndexed`, read the same count; the forms kept follow the specification's export rules (the report's Decisions). The `Condition.map` error was seen only under a checker change that did not land; otherwise it is read from the export check's comparison of return types, and no test gates that edit. `QQ`'s clause lists no type, since its one value type `Ratio` is private to the component, and an api may leave out a private type only by `...` (`Library/FortressLibrary.fsi:397`). No api-declared type extends `QQ`, so F-64's refusal, which falls on such a type, does not arise. Detail: `compile-ladder/rung-library-defects/REPORT.md`, "Summary", "Decisions" and "Defects and their homes".

Now:

- F-63 **The one library's api declares `String`'s `split` and `splitWithOffsets` once, abstract; redeclares no `zip` in `List`, where the inherited `ZeroIndexed.zip` serves; has `Condition.map` return `Condition[\G\]`, the component's type; and closes `QQ` by `comprises { ... }`.** `Condition` is the sequential generator trait at `Library/FortressLibrary.fsi:1015`. In their earlier forms, the pair declared twice and `List`'s `zip[\F\](other: List[\F\])`, the checker refused the api (measured). The other repairs tried, the plain pair kept once and a `zip` narrowed to `ZeroIndexed`, read the same count; the forms kept follow the specification's export rules (the report's Decisions). The `Condition.map` error was seen only under a checker change that did not land; otherwise it is read from the export check's comparison of return types, and no test gates that edit. `QQ`'s clause lists no type, since its one value type `Ratio` is private to the component, and an api may leave out a private type only by `...` (`Library/FortressLibrary.fsi:399`). No api-declared type extends `QQ`, so F-64's refusal, which falls on such a type, does not arise. Detail: `compile-ladder/rung-library-defects/REPORT.md`, "Summary", "Decisions" and "Defects and their homes".

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: FortressLibrary.fsi :1008 to :1015; FortressLibrary.fsi :397 to :399; hunks read: rung N's hunks at :137, :170, :493-494, :509-511 and :1081 (git diff -U0 39d7718690 HEAD)

Report sections that the entry cites: [S2] `compile-ladder/rung-library-defects/REPORT.md`, "Summary".

## F-79, changed

- Size: at the base 1360 characters; at the landing 1360 characters; now 1360 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-79 **In the interpreter's library, the numeral types are `NaturalNumeral[\n, r, v\]` and `RadixPointNumeral[\n, m, r, v\]`, traits whose static parameters are the four numbers, below `Numeral`, a sibling of the number types under `Number`, and each number type converts from them by a coercion generic over the four numbers.** It builds P-174's numeral types in the one library (`Library/FortressLibrary.fsi:456-464`): `NaturalNumeral` lies below `AnyNaturalNumeral` and `RadixPointNumeral` below `AnyRadixPointNumeral`, which exclude each other; none declares a method, no value of them exists when a program runs, and no `=` pair ties them to a number type. The five integer types and `QQ` convert from `NaturalNumeral` exactly, `QQ` from `RadixPointNumeral` exactly, and `RR64` and `RR32` from both by one rounding through `simpleDoubleArith.numeralToDouble` and `numeralToFloat`. The compiled checker's `Types.INT_LITERAL` and `FLOAT_LITERAL` name these two types under both libraries (`compiler/Types.java:85-95`), the prelude declaring them too. Under walk a numeral reaches these declarations where its place fixes a type (F-341). Tests: `ProjectFortress/tests/NumeralTypesWalk.fss`, `NumeralOwnTypeWalk.fss`, `NumeralStaticDesignWalk.fss`, and the count stage's 0. Detail: `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why".

Now:

- F-79 **In the interpreter's library, the numeral types are `NaturalNumeral[\n, r, v\]` and `RadixPointNumeral[\n, m, r, v\]`, traits whose static parameters are the four numbers, below `Numeral`, a sibling of the number types under `Number`, and each number type converts from them by a coercion generic over the four numbers.** It builds P-174's numeral types in the one library (`Library/FortressLibrary.fsi:458-466`): `NaturalNumeral` lies below `AnyNaturalNumeral` and `RadixPointNumeral` below `AnyRadixPointNumeral`, which exclude each other; none declares a method, no value of them exists when a program runs, and no `=` pair ties them to a number type. The five integer types and `QQ` convert from `NaturalNumeral` exactly, `QQ` from `RadixPointNumeral` exactly, and `RR64` and `RR32` from both by one rounding through `simpleDoubleArith.numeralToDouble` and `numeralToFloat`. The compiled checker's `Types.INT_LITERAL` and `FLOAT_LITERAL` name these two types under both libraries (`compiler/Types.java:85-95`), the prelude declaring them too. Under walk a numeral reaches these declarations where its place fixes a type (F-341). Tests: `ProjectFortress/tests/NumeralTypesWalk.fss`, `NumeralOwnTypeWalk.fss`, `NumeralStaticDesignWalk.fss`, and the count stage's 0. Detail: `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: FortressLibrary.fsi :456-464 to :458-466; hunks read: rung N's hunks at :137, :170, :493-494, :509-511 and :1081 (git diff -U0 39d7718690 HEAD)

Report sections that the entry cites: [S3] `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why".

## F-85, changed

- Size: at the base 1353 characters; at the landing 1353 characters; now 1353 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-85 **In the interpreter's library, the rung's repairs of the generator, condition, reduction and nested-generator declarations that the compiled checker refused are in forms that the library already uses. `__bigOperator2`'s fused branch passes its result through `cast[\O0\]`.** That branch, the `typecase` branch that runs a nested big operator through `generate2`, casts its result to `O0` (`Library/FortressLibrary.fss:1670`), the library's device for an arm whose type the `typecase` cannot show (F-264), so the checker no longer types its body `OR(I0,O0)` where `O0` is declared (row 632) and no site of these declarations is on the distance (F-53). Each method body of `Condition` that calls `cond` writes the call's result type as its static argument, such as `cond[\Maybe[\G\]\]`. The sites that the rung left were cleared by other work: F-250 holds the identity functions' `cast` and the typed `embiggen`, F-93 how library code reads a generator's size and index (row 629), and F-144 how the reductions without an identity are typed at their element type (row 628). Gated by `tests/GeneratorDeclarations.fss` and `tests/NestedReductionFusion.fss`, which run the arm fused, and the cast by the distance stage. Detail: `compile-ladder/rung-generator-slips/REPORT.md` sections 5 and 8; `compile-ladder/rung-body-arguments/REPORT.md` section 9.

Now:

- F-85 **In the interpreter's library, the rung's repairs of the generator, condition, reduction and nested-generator declarations that the compiled checker refused are in forms that the library already uses. `__bigOperator2`'s fused branch passes its result through `cast[\O0\]`.** That branch, the `typecase` branch that runs a nested big operator through `generate2`, casts its result to `O0` (`Library/FortressLibrary.fss:1678`), the library's device for an arm whose type the `typecase` cannot show (F-264), so the checker no longer types its body `OR(I0,O0)` where `O0` is declared (row 632) and no site of these declarations is on the distance (F-53). Each method body of `Condition` that calls `cond` writes the call's result type as its static argument, such as `cond[\Maybe[\G\]\]`. The sites that the rung left were cleared by other work: F-250 holds the identity functions' `cast` and the typed `embiggen`, F-93 how library code reads a generator's size and index (row 629), and F-144 how the reductions without an identity are typed at their element type (row 628). Gated by `tests/GeneratorDeclarations.fss` and `tests/NestedReductionFusion.fss`, which run the arm fused, and the cast by the distance stage. Detail: `compile-ladder/rung-generator-slips/REPORT.md` sections 5 and 8; `compile-ladder/rung-body-arguments/REPORT.md` section 9.

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: FortressLibrary.fss :1670 to :1678; hunks read: rung N's hunks at :179, :189, :201, :215, :786-791, :1833 and :4873-4885 (git diff -U0 39d7718690 HEAD)

## F-175, changed

- Size: at the base 1024 characters; at the landing 1024 characters; now 1024 characters, over 600.
- Section now: "The specification and the repository's lineage".

At the base:

- F-175 **The specification reads a `comprises` clause at the level of values in every passage.** It builds P-60. Appendix I's entry "Traits with comprises clauses read at the level of values" records the change. A call whose argument's static type stands between two closed traits runs the declaration that covers its value. Where its declarations have no static parameters, its type is the intersection of its most specific declarations' return types. Appendix I names three places where the compiled path departs. The checker checks a `comprises` clause at the closed trait's immediate subtypes only (row 487). The checker refuses the Meet Rule's example for closed traits when its declarations have static parameters (row 546). The checker's verdict on an overload set can depend on the components compiled before it in the same JVM (row 547). Detail: `Specification/appendices/changes.tex:3486-3681`, with the rows at `:1677` and `:3752-3755`; `compile-ladder/rung-spec-overloading/decision-record.md` sections 8 and 9.

Now:

- F-175 **The specification reads a `comprises` clause at the level of values in every passage.** It builds P-60. Appendix I's entry "Traits with comprises clauses read at the level of values" records the change. A call whose argument's static type stands between two closed traits runs the declaration that covers its value. Where its declarations have no static parameters, its type is the intersection of its most specific declarations' return types. Appendix I names three places where the compiled path departs. The checker checks a `comprises` clause at the closed trait's immediate subtypes only (row 487). The checker refuses the Meet Rule's example for closed traits when its declarations have static parameters (row 546). The checker's verdict on an overload set can depend on the components compiled before it in the same JVM (row 547). Detail: `Specification/appendices/changes.tex:3492-3687`, with the rows at `:1677` and `:3752-3755`; `compile-ladder/rung-spec-overloading/decision-record.md` sections 8 and 9.

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: changes.tex :3486-3681 to :3492-3687; hunks read: rung N's hunks above :3486 (:1312 to :2905) (git diff -U0 39d7718690 HEAD)

## F-240, changed

- Size: at the base 2204 characters; at the landing 2205 characters; now 2205 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-240 **The checker's count stage takes about 105 s and its distance stage 196 s at the last landed gate, climb batch 37's.** At climb batch 15b's gate they took 325 s and 1,075 s; the solver's memos (F-235) make most of the difference, not load. Its rise from about 90 s at climb batch 21b's gate is the `FortressLibrary` component's check now run to its end, past its cleared type errors into the export check, not load: rung runs that stopped at those errors took 91 s and 99 s, runs past them 149 s and 151 s, one run each. Since climb batch 21b the checker checks every symbolic operator (F-281), which costs the count stage about 15 to 25 % by its rung's timings of its base and its head in one session. From climb batch 22's gate to climb batch 26's it stayed between about 150 s and 180 s. The count table records no seconds, so its time is the file times of the gate's log; the distance stage (`FortressLibrary` 123 s), over fourteen components, ran at a start load of 0.58, then beside the first minutes of `testFast`, so its time is one under that suite's load, against 188 s (119 s) at 0.38 at climb batch 36b's. Both stages about halved at climb batch 27's gate, and no run measured why: each gate ran each stage once, and neither the emptied `Number` (F-324) nor the distance's check stopped at `Char` (F-54) is shown to be the cause. Load can lengthen a stage more than twofold: climb batch 16's merged code took 217 s for the distance stage at its gate, at a load average of 3.3, and nearly the same code took 574 s at 4.6 to 5.3. So a time compares only with one taken under a like load. Source: the file times of the gate's log and `compile-ladder/climb-batch-37/gate/distance.txt`. Detail: `reviews/batch-31-review.md`, section 4; `reviews/batch-32-review.md`, section 4; `reviews/batch-27-review.md`, section 2; `reviews/batch-26-review.md`, section 2; `reviews/batch-25-review.md`, section 2; `reviews/batch-24-review.md`, section 2; `reviews/batch-23-review.md`, section 2; `reviews/batch-22c-review.md`, section 2; `reviews/batch-22-review.md`, section 2; `reviews/batch-21b-review.md`, section 2; `reviews/batch-17-review.md`, section 1; `reviews/batch-16-review.md`, section 2.

Now:

- F-240 **The checker's count stage takes about 110 s and its distance stage 199 s at the last landed gate, climb batch 37b's.** At climb batch 15b's gate they took 325 s and 1,075 s; the solver's memos (F-235) make most of the difference, not load. Its rise from about 90 s at climb batch 21b's gate is the `FortressLibrary` component's check now run to its end, past its cleared type errors into the export check, not load: rung runs that stopped at those errors took 91 s and 99 s, runs past them 149 s and 151 s, one run each. Since climb batch 21b the checker checks every symbolic operator (F-281), which costs the count stage about 15 to 25 % by its rung's timings of its base and its head in one session. From climb batch 22's gate to climb batch 26's it stayed between about 150 s and 180 s. The count table records no seconds, so its time is the file times of the gate's log; the distance stage (`FortressLibrary` 128 s), over fourteen components, ran at a start load of 0.23, then beside the first minutes of `testFast`, so its time is one under that suite's load, against 196 s (123 s) at 0.58 at climb batch 37's. Both stages about halved at climb batch 27's gate, and no run measured why: each gate ran each stage once, and neither the emptied `Number` (F-324) nor the distance's check stopped at `Char` (F-54) is shown to be the cause. Load can lengthen a stage more than twofold: climb batch 16's merged code took 217 s for the distance stage at its gate, at a load average of 3.3, and nearly the same code took 574 s at 4.6 to 5.3. So a time compares only with one taken under a like load. Source: the file times of the gate's log and `compile-ladder/climb-batch-37b/gate/distance.txt`. Detail: `reviews/batch-31-review.md`, section 4; `reviews/batch-32-review.md`, section 4; `reviews/batch-27-review.md`, section 2; `reviews/batch-26-review.md`, section 2; `reviews/batch-25-review.md`, section 2; `reviews/batch-24-review.md`, section 2; `reviews/batch-23-review.md`, section 2; `reviews/batch-22c-review.md`, section 2; `reviews/batch-22-review.md`, section 2; `reviews/batch-21b-review.md`, section 2; `reviews/batch-17-review.md`, section 1; `reviews/batch-16-review.md`, section 2.

History blocks of the range:

- Written by the commit stage: 2026-11-30 08:21Z · rewritten · by climb batch 37b commit stage: the count stage's about 110 s from the file times of the gate's log (checker-count/javac.txt to run.txt, 112 s; step 7's log written before the stage's start); the distance stage's 199 s and FortressLibrary 128 s from compile-ladder/climb-batch-37b/gate/distance.txt, its #seconds line, its #machine line's load at start 0.23 and its first line's 14 components; compared against climb batch 37's 196 s (123 s) at 0.58

## F-276, changed

- Size: at the base 1430 characters; at the landing 1430 characters; now 1430 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-276 **String's four concatenation families are three top-level operators each, as juxtaposition's are; with the known fixes beside them, the full check of symbolic operators loses the library's 54 known-fix errors.** `||`, `|||`, `//` and `///` are declared at `(Any, String)`, `(String, String)` and `(String, Any)` (`Library/FortressLibrary.fsi:2664-2683`); the `(String, String)` `||` reaches `FlatString`'s and `Concatenable`'s own `||` by `typecase`, which String's api states (`Library/String.fsi:17-19`, `:29-31`), so under walk `"ab" || "cd"` stays a `FlatString` of depth 0. The known fixes beside them: `EmptyString`'s meet, `Integral`'s and `ZZ`'s `=`, String's api header extending `DelegatedIndexed`, `Maybe`'s `|self|` and subscript meets, `Float`'s `|self| : RR64` and `^` meet, and the api's six vector and matrix `+` and `-` out. With these alone on climb batch 21's base the full check went 191 to 137, the 54 of F-245 gone and none come; the stock count stayed 3 and the distance 5. Under walk, a program's own trait with a functional `||`, `|||`, `//` or `///` that can meet `String` needs `excludes { String }` or the meet, where walk analyses the library afresh (row 342). Tests: `tests/StringConcatenationFamiliesWalk.fss`; the distance stage, which checks every operator (F-281); `tests/XXXFunctionalMethodMeetOperator.fss`. Detail: `compile-ladder/rung-symbolic-library/REPORT.md` sections 1, 3 and 4.

Now:

- F-276 **String's four concatenation families are three top-level operators each, as juxtaposition's are; with the known fixes beside them, the full check of symbolic operators loses the library's 54 known-fix errors.** `||`, `|||`, `//` and `///` are declared at `(Any, String)`, `(String, String)` and `(String, Any)` (`Library/FortressLibrary.fsi:2672-2691`); the `(String, String)` `||` reaches `FlatString`'s and `Concatenable`'s own `||` by `typecase`, which String's api states (`Library/String.fsi:17-19`, `:29-31`), so under walk `"ab" || "cd"` stays a `FlatString` of depth 0. The known fixes beside them: `EmptyString`'s meet, `Integral`'s and `ZZ`'s `=`, String's api header extending `DelegatedIndexed`, `Maybe`'s `|self|` and subscript meets, `Float`'s `|self| : RR64` and `^` meet, and the api's six vector and matrix `+` and `-` out. With these alone on climb batch 21's base the full check went 191 to 137, the 54 of F-245 gone and none come; the stock count stayed 3 and the distance 5. Under walk, a program's own trait with a functional `||`, `|||`, `//` or `///` that can meet `String` needs `excludes { String }` or the meet, where walk analyses the library afresh (row 342). Tests: `tests/StringConcatenationFamiliesWalk.fss`; the distance stage, which checks every operator (F-281); `tests/XXXFunctionalMethodMeetOperator.fss`. Detail: `compile-ladder/rung-symbolic-library/REPORT.md` sections 1, 3 and 4.

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: FortressLibrary.fsi :2664-2683 to :2672-2691; hunks read: rung N's hunks at :137, :170, :493-494, :509-511 and :1081 (git diff -U0 39d7718690 HEAD)

## F-279, changed

- Size: at the base 915 characters; at the landing 915 characters; now 915 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-279 **Under walk an `Array2` or `Array3` based above zero slices like a 0-based one, and so does a shifted `Array2`.** `Array2.subarray` and `Array3.subarray` hand their 0-based views the offset less the base, and `Array3`'s `[:]` passes its base, as `Array1`'s do (`Library/FortressLibrary.fss:2999`, `:3403`, `:3382`; `:2711`). `SubArray2`'s own `subarray` subtracts its own base (`:3083`), so these read the right elements: a slice of a shifted `Array2`, and the `shift` of a slice, of a column, of a row or of a shifted `Array2`. Compiled under the one library, a column or row subscript of a shifted `Array2` is refused, since `shift` answers the unsized `Array` (row 1161). Tests: `Array2SliceAtNonzeroBase`, `Array3SliceAtNonzeroBase`, `Array2ShiftedSlice`. Detail: `compile-ladder/rung-slices-list-equality/REPORT.md`, sections 1 and 5; `compile-ladder/rung-library-arrays-strings/REPORT.md`, section 1.

Now:

- F-279 **Under walk an `Array2` or `Array3` based above zero slices like a 0-based one, and so does a shifted `Array2`.** `Array2.subarray` and `Array3.subarray` hand their 0-based views the offset less the base, and `Array3`'s `[:]` passes its base, as `Array1`'s do (`Library/FortressLibrary.fss:3008`, `:3403`, `:3382`; `:2711`). `SubArray2`'s own `subarray` subtracts its own base (`:3083`), so these read the right elements: a slice of a shifted `Array2`, and the `shift` of a slice, of a column, of a row or of a shifted `Array2`. Compiled under the one library, a column or row subscript of a shifted `Array2` is refused, since `shift` answers the unsized `Array` (row 1161). Tests: `Array2SliceAtNonzeroBase`, `Array3SliceAtNonzeroBase`, `Array2ShiftedSlice`. Detail: `compile-ladder/rung-slices-list-equality/REPORT.md`, sections 1 and 5; `compile-ladder/rung-library-arrays-strings/REPORT.md`, section 1.

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: FortressLibrary.fss :2999 to :3008; hunks read: rung N's hunks at :179, :189, :201, :215, :786-791, :1833 and :4873-4885 (git diff -U0 39d7718690 HEAD)

## F-285, changed

- Size: at the base 1920 characters; at the landing 1920 characters; now 1920 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-285 **The interpreter's library writes the static argument of every clause form whose big operator's bound names its parameter, and of every list comprehension, in the twelve components that the distance checks beside `List`'s two imports (F-288); `__bigOperator2`'s fused arm casts its result to `O0`.** It follows P-78: `BIG MIN[\ZZ32\]` in `String`'s `upto` and `beyond` (`Library/FortressLibrary.fss:4668`, `:4674`), and `<|[\E\] self[i] | i <- r |>` in `List`'s range subscript (`Library/List.fss:151`), beside `SUM[\T\]` at `Library/FortressLibrary.fss:2804`, `:3192`, `:3197`, `SUM[\ZZ32\]` at `:4852`, `:4869`, and the team's `transpose` (`List.fss:504`). The clause forms left unwritten are of plain-bounded big operators (`BIG ||`, `BIG AND`, `BIG OR`), which the checker takes at their bound, or of `BIG LEXICO`, which has no static parameter. The fused arm (`Library/FortressLibrary.fss:1670`) uses the library's cast device for an arm whose type the `typecase` cannot show (F-264), as `__builtinFactory1`'s `N[\0\]` arm does (`:2824`). So the distance holds no site of an unwritten argument or of the fused arm. The checker infers such an unwritten argument itself (F-364); the library's sites stay written. Under walk, the written comprehension makes `List`'s strided subscript answer a `List[\E\]`; `PureList`'s, at `Library/PureList.fss:73`, writes it too, and answers a `List[\E\]`. Compiled under the one library, a pure list's range subscript, strided or not, is refused, since `PureList`'s api declares none and the checker types it at `ZeroIndexed`'s (row 1159). Tests: the distance stage (`explorations/coordinator/tools/distance/run.sh`, its typecheck kind 0); `tests/WrittenReductionArgumentsWalk`; `tests/NestedReductionFusion`; `tests/PureListStridedSubscriptWalk`, `tests/PureListStridedSubscriptObjectsWalk`. Detail: `compile-ladder/rung-body-arguments/REPORT.md`, sections 3, 5, 7 and 9.

Now:

- F-285 **The interpreter's library writes the static argument of every clause form whose big operator's bound names its parameter, and of every list comprehension, in the twelve components that the distance checks beside `List`'s two imports (F-288); `__bigOperator2`'s fused arm casts its result to `O0`.** It follows P-78: `BIG MIN[\ZZ32\]` in `String`'s `upto` and `beyond` (`Library/FortressLibrary.fss:4677`, `:4674`), and `<|[\E\] self[i] | i <- r |>` in `List`'s range subscript (`Library/List.fss:151`), beside `SUM[\T\]` at `Library/FortressLibrary.fss:2813`, `:3192`, `:3197`, `SUM[\ZZ32\]` at `:4852`, `:4869`, and the team's `transpose` (`List.fss:504`). The clause forms left unwritten are of plain-bounded big operators (`BIG ||`, `BIG AND`, `BIG OR`), which the checker takes at their bound, or of `BIG LEXICO`, which has no static parameter. The fused arm (`Library/FortressLibrary.fss:1678`) uses the library's cast device for an arm whose type the `typecase` cannot show (F-264), as `__builtinFactory1`'s `N[\0\]` arm does (`:2824`). So the distance holds no site of an unwritten argument or of the fused arm. The checker infers such an unwritten argument itself (F-364); the library's sites stay written. Under walk, the written comprehension makes `List`'s strided subscript answer a `List[\E\]`; `PureList`'s, at `Library/PureList.fss:73`, writes it too, and answers a `List[\E\]`. Compiled under the one library, a pure list's range subscript, strided or not, is refused, since `PureList`'s api declares none and the checker types it at `ZeroIndexed`'s (row 1159). Tests: the distance stage (`explorations/coordinator/tools/distance/run.sh`, its typecheck kind 0); `tests/WrittenReductionArgumentsWalk`; `tests/NestedReductionFusion`; `tests/PureListStridedSubscriptWalk`, `tests/PureListStridedSubscriptObjectsWalk`. Detail: `compile-ladder/rung-body-arguments/REPORT.md`, sections 3, 5, 7 and 9.

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: FortressLibrary.fss :4668 to :4677; FortressLibrary.fss :2804 to :2813; FortressLibrary.fss :1670 to :1678; hunks read: rung N's hunks at :179, :189, :201, :215, :786-791, :1833 and :4873-4885 (git diff -U0 39d7718690 HEAD)

## F-286, changed

- Size: at the base 1049 characters; at the landing 1049 characters; now 1049 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-286 **The api's `String` writes `abstract` on every member that its component's trait leaves without a body, and every string object defines them.** `Library/FortressLibrary.fsi:2585-2660` writes 14 of `String`'s members `abstract`: `size`, `depth`, `asFlatString`, `isBalanced`, `verify`, `asDebugStringIndented`, `get`, `uncheckedSubstring`, `rangeContains`, `splitWithOffsets`, `split`, `balanced`, `opr ||(self, c:Char)` and `writeOn`. The component's trait (`Library/FortressLibrary.fss:4599-4735`) declares all 14, none with a body. `FlatString`, `CatString`, `EmptyString` and `SubString` each define all 14 under walk. `String`'s `excludes` clause is `{ Number, Char, AnyMultiplicativeRing }` on both sides; `AnyList` states its exclusion of `String` itself (`Library/List.fsi:55`). So `String` has no entry in the `FortressLibrary` export error (F-282). Gated by `ProjectFortress/tests/StringMembersPromisedWalk.fss` and by the distance stage's per-site list. Detail: `compile-ladder/rung-string-members/REPORT.md`, sections 1, 2 and 5.

Now:

- F-286 **The api's `String` writes `abstract` on every member that its component's trait leaves without a body, and every string object defines them.** `Library/FortressLibrary.fsi:2593-2668` writes 14 of `String`'s members `abstract`: `size`, `depth`, `asFlatString`, `isBalanced`, `verify`, `asDebugStringIndented`, `get`, `uncheckedSubstring`, `rangeContains`, `splitWithOffsets`, `split`, `balanced`, `opr ||(self, c:Char)` and `writeOn`. The component's trait (`Library/FortressLibrary.fss:4608-4744`) declares all 14, none with a body. `FlatString`, `CatString`, `EmptyString` and `SubString` each define all 14 under walk. `String`'s `excludes` clause is `{ Number, Char, AnyMultiplicativeRing }` on both sides; `AnyList` states its exclusion of `String` itself (`Library/List.fsi:55`). So `String` has no entry in the `FortressLibrary` export error (F-282). Gated by `ProjectFortress/tests/StringMembersPromisedWalk.fss` and by the distance stage's per-site list. Detail: `compile-ladder/rung-string-members/REPORT.md`, sections 1, 2 and 5.

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: FortressLibrary.fsi :2585-2660 to :2593-2668; FortressLibrary.fss :4599-4735 to :4608-4744; hunks read: rung N's hunks at :137, :170, :493-494, :509-511 and :1081; rung N's hunks at :179, :189, :201, :215, :786-791, :1833 and :4873-4885 (git diff -U0 39d7718690 HEAD)

## F-303, changed

- Size: at the base 1485 characters; at the landing 1485 characters; now 1485 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-303 **Walk carries `RR64` in a Java `double`, so a helper binding with a parameter or result declared `RR64` loads; the object `RR64`'s 61 bindings, and the top-level `fromRawBits`, name `simpleDoubleArith`'s helpers, and every value they give under walk is the glue classes'.** `javaFor` maps `RR64` to `double` (`interpreter/glue/StaticNativeApp.java:64`); a type named `Float` is undefined. The 61 (`Library/FortressLibrary.fss:384-576`) are `asString`, `asExprString`, `|self|`, the six comparisons with `=` and `=/=`, `MIN`, `MAX`, unary `-`, `+`, `-`, `DOT`, `TIMES`, juxtaposition, `/`, `SQRT`, `^` at an `RR64`, an `RR32` and a `ZZ32` exponent, the nine elementary functions with `atan2`, `floor`, `ceiling`, the floor and ceiling brackets, `truncate`, `round`, `isNaN`, `isInfinite`, `rawBits`, `nextUp`, `nextDown`, `narrow` and the 18 directed roundings; `fromRawBits` is at `Library/FortressLibrary.fss:4793` (`nativeHelpers/simpleDoubleArith.java`). F-299 counts the bindings that name a helper. Test: `tests/NativeHelperFloatCarriedWalk.fss`, with `tests/NativeHelperFamilyFloatWalk.fss`, `tests/NativeHelperFamilyFloatBitsWalk.fss`, `compiler_tests/NativeHelperFamilyFloatCompiled` and `compiler_tests/NativeHelperFamilyFloatBitsCompiled`. Detail: `compile-ladder/rung-natives-float/REPORT.md`, "What changed and why"; `compile-ladder/rung-natives-float-bits/REPORT.md`, "What changed and why"; `compile-ladder/rung-number-objects/REPORT.md`, "What changed and why".

Now:

- F-303 **Walk carries `RR64` in a Java `double`, so a helper binding with a parameter or result declared `RR64` loads; the object `RR64`'s 61 bindings, and the top-level `fromRawBits`, name `simpleDoubleArith`'s helpers, and every value they give under walk is the glue classes'.** `javaFor` maps `RR64` to `double` (`interpreter/glue/StaticNativeApp.java:64`); a type named `Float` is undefined. The 61 (`Library/FortressLibrary.fss:386-578`) are `asString`, `asExprString`, `|self|`, the six comparisons with `=` and `=/=`, `MIN`, `MAX`, unary `-`, `+`, `-`, `DOT`, `TIMES`, juxtaposition, `/`, `SQRT`, `^` at an `RR64`, an `RR32` and a `ZZ32` exponent, the nine elementary functions with `atan2`, `floor`, `ceiling`, the floor and ceiling brackets, `truncate`, `round`, `isNaN`, `isInfinite`, `rawBits`, `nextUp`, `nextDown`, `narrow` and the 18 directed roundings; `fromRawBits` is at `Library/FortressLibrary.fss:4802` (`nativeHelpers/simpleDoubleArith.java`). F-299 counts the bindings that name a helper. Test: `tests/NativeHelperFloatCarriedWalk.fss`, with `tests/NativeHelperFamilyFloatWalk.fss`, `tests/NativeHelperFamilyFloatBitsWalk.fss`, `compiler_tests/NativeHelperFamilyFloatCompiled` and `compiler_tests/NativeHelperFamilyFloatBitsCompiled`. Detail: `compile-ladder/rung-natives-float/REPORT.md`, "What changed and why"; `compile-ladder/rung-natives-float-bits/REPORT.md`, "What changed and why"; `compile-ladder/rung-number-objects/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: FortressLibrary.fss :384-576 to :386-578; FortressLibrary.fss :4793 to :4802; hunks read: rung N's hunks at :179, :189, :201, :215, :786-791, :1833 and :4873-4885 (git diff -U0 39d7718690 HEAD)

Report sections that the entry cites: [S4] `compile-ladder/rung-natives-float/REPORT.md`, "What changed and why"; [S5] `compile-ladder/rung-natives-float-bits/REPORT.md`, "What changed and why"; [S6] `compile-ladder/rung-number-objects/REPORT.md`, "What changed and why".

## F-305, changed

- Size: at the base 1468 characters; at the landing 1468 characters; now 1468 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-305 **`CHOOSE` on `ZZ32` and `ZZ64` names its helper on both paths, and the helper is exact, raises `IntegerOverflow` where the binomial coefficient does not fit, and shares no state between calls.** It builds P-73. `ZZ32`'s and `ZZ64`'s `CHOOSE` name `simpleIntArith.intOverflowingChoose` and `simpleLongArith.longOverflowingChoose` (`Library/FortressLibrary.fss:918`, `:1030`), which the compiler's prelude binds too, `NN32`'s compiled `CHOOSE` through the `ZZ64` helper; `NN32`'s binding in the one library names `simpleUnsignedIntArith.unsignedIntOverflowingChoose` through the `NN32` transfer (F-313). Past their safe-bound tables every coefficient overflows, from `34 CHOOSE 17` on `ZZ32` and `68 CHOOSE 34` on `ZZ64`, and the helpers raise `IntegerOverflow` there (`nativeHelpers/simpleIntArith.java:222-225`, `simpleLongArith.java:200-203`); each slow-path call has its own scratch array (`simpleIntArith.java:174-175`, `simpleLongArith.java:153-154`), so calls in parallel no longer corrupt each other. Swept against the exact value, 64,649,240 `ZZ64` pairs and 6,023,925 `ZZ32` pairs give walk's glue arithmetic. Test: `tests/ChooseHelperWalk.fss`, `tests/ChooseHelperZZ64Walk.fss`, `compiler_tests/ChooseHelperCompiled`, `compiler_tests/ChooseHelperZZ64Compiled`, `compiler_tests/ChooseTableCompiledRungE`; the guards `tests/ChooseZZ32Walk.fss` and `tests/ChooseZZ64Walk.fss`. Detail: `compile-ladder/rung-natives-choose/REPORT.md`, sections 1, 2 and 5.

Now:

- F-305 **`CHOOSE` on `ZZ32` and `ZZ64` names its helper on both paths, and the helper is exact, raises `IntegerOverflow` where the binomial coefficient does not fit, and shares no state between calls.** It builds P-73. `ZZ32`'s and `ZZ64`'s `CHOOSE` name `simpleIntArith.intOverflowingChoose` and `simpleLongArith.longOverflowingChoose` (`Library/FortressLibrary.fss:926`, `:1030`), which the compiler's prelude binds too, `NN32`'s compiled `CHOOSE` through the `ZZ64` helper; `NN32`'s binding in the one library names `simpleUnsignedIntArith.unsignedIntOverflowingChoose` through the `NN32` transfer (F-313). Past their safe-bound tables every coefficient overflows, from `34 CHOOSE 17` on `ZZ32` and `68 CHOOSE 34` on `ZZ64`, and the helpers raise `IntegerOverflow` there (`nativeHelpers/simpleIntArith.java:222-225`, `simpleLongArith.java:200-203`); each slow-path call has its own scratch array (`simpleIntArith.java:174-175`, `simpleLongArith.java:153-154`), so calls in parallel no longer corrupt each other. Swept against the exact value, 64,649,240 `ZZ64` pairs and 6,023,925 `ZZ32` pairs give walk's glue arithmetic. Test: `tests/ChooseHelperWalk.fss`, `tests/ChooseHelperZZ64Walk.fss`, `compiler_tests/ChooseHelperCompiled`, `compiler_tests/ChooseHelperZZ64Compiled`, `compiler_tests/ChooseTableCompiledRungE`; the guards `tests/ChooseZZ32Walk.fss` and `tests/ChooseZZ64Walk.fss`. Detail: `compile-ladder/rung-natives-choose/REPORT.md`, sections 1, 2 and 5.

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: FortressLibrary.fss :918 to :926; hunks read: rung N's hunks at :179, :189, :201, :215, :786-791, :1833 and :4873-4885 (git diff -U0 39d7718690 HEAD)

## F-306, changed

- Size: at the base 1307 characters; at the landing 1307 characters; now 1307 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-306 **Under walk, 26 native bindings of the object `ZZ64` and 22 of the object `ZZ` name helpers of `nativeHelpers/`, keep every value the glue classes gave, and their `DIV` by zero throws `DivisionByZero`.** The 48 (in `Library/FortressLibrary.fss:951-1061` and `:1170-1279`) name 29 helpers of `simpleLongArith`, `simpleIntArith`, `simpleUnsignedLongArith` and `simpleArbitraryPrecisionArith`, those that the compiler's prelude binds for the same operations, and 11 new ones, four of `REM` and `MOD` (F-312) and seven of the divisors, `ZZ`'s `CHOOSE` and `cmp` (F-314); `ZZ64`'s four wrapping bindings name the wrapping helpers that the prelude binds under its `BOX` spellings (row 348). `longOverflowingDiv` and `div` raise the library's `DivisionByZero` under walk (F-24); `REM` and `MOD` name the new helpers, and raise `DivisionByZero` at a zero divisor too (F-312). A `ZZ` helper takes only a `ZZ` value, walk's `FBigNum`, since walk's loader unboxes a `BigInteger` by `getBigInteger`; walk's coercions convert another integer operand first. Test: `tests/NativeHelperFamilyIntegersWalk.fss`, `tests/ZZ64DivisionByZeroWalk.fss`, `tests/ZZDivisionByZeroWalk.fss`, `compiler_tests/NativeHelperFamilyIntegersCompiled`. Detail: `compile-ladder/rung-natives-integers/REPORT.md`, "What changed and why".

Now:

- F-306 **Under walk, 26 native bindings of the object `ZZ64` and 22 of the object `ZZ` name helpers of `nativeHelpers/`, keep every value the glue classes gave, and their `DIV` by zero throws `DivisionByZero`.** The 48 (in `Library/FortressLibrary.fss:959-1069` and `:1170-1279`) name 29 helpers of `simpleLongArith`, `simpleIntArith`, `simpleUnsignedLongArith` and `simpleArbitraryPrecisionArith`, those that the compiler's prelude binds for the same operations, and 11 new ones, four of `REM` and `MOD` (F-312) and seven of the divisors, `ZZ`'s `CHOOSE` and `cmp` (F-314); `ZZ64`'s four wrapping bindings name the wrapping helpers that the prelude binds under its `BOX` spellings (row 348). `longOverflowingDiv` and `div` raise the library's `DivisionByZero` under walk (F-24); `REM` and `MOD` name the new helpers, and raise `DivisionByZero` at a zero divisor too (F-312). A `ZZ` helper takes only a `ZZ` value, walk's `FBigNum`, since walk's loader unboxes a `BigInteger` by `getBigInteger`; walk's coercions convert another integer operand first. Test: `tests/NativeHelperFamilyIntegersWalk.fss`, `tests/ZZ64DivisionByZeroWalk.fss`, `tests/ZZDivisionByZeroWalk.fss`, `compiler_tests/NativeHelperFamilyIntegersCompiled`. Detail: `compile-ladder/rung-natives-integers/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: FortressLibrary.fss :951-1061 to :959-1069; hunks read: rung N's hunks at :179, :189, :201, :215, :786-791, :1833 and :4873-4885 (git diff -U0 39d7718690 HEAD)

Report sections that the entry cites: [S7] `compile-ladder/rung-natives-integers/REPORT.md`, "What changed and why".

## F-312, changed

- Size: at the base 1375 characters; at the landing 1375 characters; now 1375 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-312 **`REM` and `MOD` on `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ` name helpers of `nativeHelpers/` on both paths, keep every value the glue classes gave, and throw `DivisionByZero` at a zero divisor.** The ten bindings (`Library/FortressLibrary.fss:910-913`, `:1022-1025`, `:1130-1133`, `:1248-1251`; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:328-331`) name `simpleIntArith.intRem` and `intMod`, `simpleLongArith.longRem` and `longMod`, `simpleUnsignedIntArith.unsignedIntRem` and `unsignedIntMod`, `simpleUnsignedLongArith.unsignedLongRem` and `unsignedLongMod` (through the transfers of F-308), and `simpleArbitraryPrecisionArith.rem` and `mod`: `REM` the remainder of the truncating division, `MOD` of the floor division with the divisor's sign, and on the natural numbers `MOD` the same as `REM`. At a zero divisor each raises `DivisionByZero` by its simple name, which the class path's `LibraryNames` maps to the compiled library's class (F-336), and walk raises the library's `DivisionByZero` (F-24). 626 printed pairs are the old code's. Test: `tests/ZZ32RemainderByZeroWalk`, `ZZ64RemainderByZeroWalk`, `NN32RemainderByZeroWalk`, `NN64RemainderByZeroWalk`, `ZZRemainderByZeroWalk`, `NativeHelperFamilyRemainderWalk`; `compiler_tests/NativeHelperFamilyRemainderCompiled`. Detail: `compile-ladder/rung-natives-remainders/REPORT.md`, "What changed and why".

Now:

- F-312 **`REM` and `MOD` on `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ` name helpers of `nativeHelpers/` on both paths, keep every value the glue classes gave, and throw `DivisionByZero` at a zero divisor.** The ten bindings (`Library/FortressLibrary.fss:918-921`, `:1022-1025`, `:1130-1133`, `:1248-1251`; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:328-331`) name `simpleIntArith.intRem` and `intMod`, `simpleLongArith.longRem` and `longMod`, `simpleUnsignedIntArith.unsignedIntRem` and `unsignedIntMod`, `simpleUnsignedLongArith.unsignedLongRem` and `unsignedLongMod` (through the transfers of F-308), and `simpleArbitraryPrecisionArith.rem` and `mod`: `REM` the remainder of the truncating division, `MOD` of the floor division with the divisor's sign, and on the natural numbers `MOD` the same as `REM`. At a zero divisor each raises `DivisionByZero` by its simple name, which the class path's `LibraryNames` maps to the compiled library's class (F-336), and walk raises the library's `DivisionByZero` (F-24). 626 printed pairs are the old code's. Test: `tests/ZZ32RemainderByZeroWalk`, `ZZ64RemainderByZeroWalk`, `NN32RemainderByZeroWalk`, `NN64RemainderByZeroWalk`, `ZZRemainderByZeroWalk`, `NativeHelperFamilyRemainderWalk`; `compiler_tests/NativeHelperFamilyRemainderCompiled`. Detail: `compile-ladder/rung-natives-remainders/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: FortressLibrary.fss :910-913 to :918-921; hunks read: rung N's hunks at :179, :189, :201, :215, :786-791, :1833 and :4873-4885 (git diff -U0 39d7718690 HEAD)

Report sections that the entry cites: [S8] `compile-ladder/rung-natives-remainders/REPORT.md`, "What changed and why".

## F-314, changed

- Size: at the base 1066 characters; at the landing 1106 characters; now 1106 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-314 **Under walk, `GCD` and `LCM` on the five integer types, `partitionL` on the four fixed widths, `CHOOSE` on `NN64` and `ZZ`, `ZZ`'s `cmp` and `nanoTime` name 18 new helpers of `nativeHelpers/`, which keep every value the glue classes gave and share no state.** It builds P-58, P-70 and P-73. The helpers stand at the ends of `simpleIntArith`, `simpleLongArith`, `simpleUnsignedIntArith`, `simpleUnsignedLongArith` and `simpleArbitraryPrecisionArith`, and the fixed widths' helpers share one unsigned Euclid's algorithm, `simpleUnsignedLongArith.unsignedLongGcd`. `nanoTime` answers `ZZ64` through a `long`, which the compiled checker reads as `ZZ64` (row 75). `ZZ`'s `CHOOSE` keeps the 1 of walk's former glue `BigNum.choose` at `k < 0` or `k > n`, where the specification gives 0 (row 887). Test: `tests/NativeHelperFamilyDivisorsWalk.fss`, `compiler_tests/NativeHelperFamilyDivisorsCompiled`. Detail: `compile-ladder/rung-natives-divisors/REPORT.md`, "1. What changed and why", whose table gives each string's line and its helper, and "5. Old against new".

Now:

- F-314 **Under walk, `GCD` and `LCM` on the five integer types, `partitionL` on the four fixed widths, `CHOOSE` on `NN64` and `ZZ`, `ZZ`'s `cmp` and `nanoTime` name 18 new helpers of `nativeHelpers/`, which keep every value the glue classes gave, but `ZZ`'s `CHOOSE` out of range, and share no state.** It builds P-58, P-70 and P-73. The helpers stand at the ends of `simpleIntArith`, `simpleLongArith`, `simpleUnsignedIntArith`, `simpleUnsignedLongArith` and `simpleArbitraryPrecisionArith`, and the fixed widths' helpers share one unsigned Euclid's algorithm, `simpleUnsignedLongArith.unsignedLongGcd`. `nanoTime` answers `ZZ64` through a `long`, which the compiled checker reads as `ZZ64` (row 75). `ZZ`'s `CHOOSE` answers the specification's 0 at `k < 0`, or `k > n` for a natural `n`, where walk's former glue `BigNum.choose` gave 1. Test: `tests/NativeHelperFamilyDivisorsWalk.fss`, `compiler_tests/NativeHelperFamilyDivisorsCompiled`. Detail: `compile-ladder/rung-natives-divisors/REPORT.md`, "1. What changed and why", whose table gives each string's line and its helper, and "5. Old against new".

History blocks of the range:

- Written by the gather: 2026-11-30 06:48Z · rewritten · from `explorations/compile-ladder/rung-characters-past-ffff/REPORT.md`, "What changed and why" · by climb batch 37b gather: rung U closes row 887 (cites [S9])

Report sections that the entry cites: [S10] `compile-ladder/rung-natives-divisors/REPORT.md`, "1. What changed and why".

## F-316, changed

- Size: at the base 958 characters; at the landing 1003 characters; now 1003 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-316 **Under walk, `GCD` and `LCM` are nonnegative, `0 LCM 0` is 0, and on the four fixed widths `n CHOOSE k` answers 0 for `k < 0` or `k > n`.** `GCD` and `LCM` hold this on the four fixed widths and on `ZZ`. On `ZZ`, `CHOOSE` answers 1 for `k < 0` or `k > n`, where the specification gives 0 (row 887, `tests/XXXChooseZZOutOfRangeWalk.fss`). A `GCD`, `LCM` or `CHOOSE` result that its type cannot hold, such as a fixed width's `MIN GCD 0`, raises `IntegerOverflow` (F-132). `LCM` carries no sign, so code that takes a direction from it must compute the sign itself. The team's `tests/RangePrototype.fss` does so with `(a DIV (a GCD b)) DOT b`, `DOT` being multiplication. The library's ranges do not depend on that sign. Gated by `tests/IntSemanticsRungI.fss` for `GCD` and `LCM` (rows 334 and 385, fixed), and by `tests/PowChooseLcmRungE.fss` for `CHOOSE` (row 337, fixed). Detail: `compile-ladder/rung-int-semantics-walk/REPORT.md` sections 4.2 and 7.

Now:

- F-316 **Under walk, `GCD` and `LCM` are nonnegative, `0 LCM 0` is 0, and on the five integer types `n CHOOSE k` answers 0 for `k < 0`, or `k > n` at a natural `n`.** `GCD` and `LCM` hold this on the four fixed widths and on `ZZ`. On `ZZ` too, `CHOOSE` answers 0 for `k < 0`, or `k > n` at a natural `n` (`tests/ChooseZZOutOfRangeWalk.fss`); at a negative `n` it is review-queue item 333's. A `GCD`, `LCM` or `CHOOSE` result that its type cannot hold, such as a fixed width's `MIN GCD 0`, raises `IntegerOverflow` (F-132). `LCM` carries no sign, so code that takes a direction from it must compute the sign itself. The team's `tests/RangePrototype.fss` does so with `(a DIV (a GCD b)) DOT b`, `DOT` being multiplication. The library's ranges do not depend on that sign. Gated by `tests/IntSemanticsRungI.fss` for `GCD` and `LCM` (rows 334 and 385, fixed), and by `tests/PowChooseLcmRungE.fss` for `CHOOSE` (row 337, fixed). Detail: `compile-ladder/rung-int-semantics-walk/REPORT.md` sections 4.2 and 7.

History blocks of the range:

- Written by the gather: 2026-11-30 06:48Z · rewritten · from `explorations/compile-ladder/rung-characters-past-ffff/REPORT.md`, "What changed and why" · by climb batch 37b gather: rung U closes row 887 (cites [S9])

## F-323, changed

- Size: at the base 1148 characters; at the landing 1166 characters; now 1166 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-323 **The floats' natives over `Number` and `AnyIntegral` are declared at `RR64` or convert in Fortress, and six others name one-line helpers.** `random`, `RR64`'s `atan2`, `printThreadInfo` and `RR64`'s `^` take an `RR64`, which coercion reaches from a `ZZ32`, an `RR32` or a numeral; another number type writes the conversion with its getter, `x.asRR64` (P-165). `RR64`'s power over `AnyIntegral` converts its exponent by each type's own getter `asRR64` around a public bare `^` at `ZZ32` on `simpleDoubleArith.doublePowInt` (P-162). `RR64`'s and `RR32`'s mixed powers, `RR64`'s floor and ceiling brackets, and `FlatString`'s `=` and `flatConcat` at a `Char` name new helpers that compute as their glue did, `flatConcat` past U+FFFF keeping the low 16 bits (row 872). `printThreadInfo` at `RR64` is Fortress through `asString`, so a numeral prints as a float, `3.0`. F-299 and F-32 give the library's counts of bindings. Test: `tests/NativeHelperFloatMixedWalk`, `tests/NativeHelperRationalArgumentWalk`, `compiler_tests/NativeHelperFamilyFloatMixedCompiled`. Detail: `compile-ladder/rung-natives-float-number/REPORT.md`, sections 1, 5 and 6.

Now:

- F-323 **The floats' natives over `Number` and `AnyIntegral` are declared at `RR64` or convert in Fortress, and six others name one-line helpers.** `random`, `RR64`'s `atan2`, `printThreadInfo` and `RR64`'s `^` take an `RR64`, which coercion reaches from a `ZZ32`, an `RR32` or a numeral; another number type writes the conversion with its getter, `x.asRR64` (P-165). `RR64`'s power over `AnyIntegral` converts its exponent by each type's own getter `asRR64` around a public bare `^` at `ZZ32` on `simpleDoubleArith.doublePowInt` (P-162). `RR64`'s and `RR32`'s mixed powers, `RR64`'s floor and ceiling brackets, and `FlatString`'s `=` and `flatConcat` at a `Char` name new helpers that compute as their glue did, except that `flatConcat` at a `Char` past U+FFFF appends the whole character. `printThreadInfo` at `RR64` is Fortress through `asString`, so a numeral prints as a float, `3.0`. F-299 and F-32 give the library's counts of bindings. Test: `tests/NativeHelperFloatMixedWalk`, `tests/NativeHelperRationalArgumentWalk`, `compiler_tests/NativeHelperFamilyFloatMixedCompiled`. Detail: `compile-ladder/rung-natives-float-number/REPORT.md`, sections 1, 5 and 6.

History blocks of the range:

- Written by the gather: 2026-11-30 06:48Z · rewritten · from `explorations/compile-ladder/rung-characters-past-ffff/REPORT.md`, "What changed and why" · by climb batch 37b gather: rung U closes row 872 (cites [S9])

## F-324, changed

- Size: at the base 1353 characters; at the landing 1353 characters; now 1353 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-324 **The one library's `Number` declares nothing; each number type declares its own getter `asRR64` and an `=` at each number type it coerces from or into.** It builds P-160's second step and P-165. `Number`'s `comprises` clause, `asFloat`, `=` and `exactValue` are struck (`Library/FortressLibrary.fss:381-382`, `.fsi:289-290`); the eight types declare `getter asRR64(): RR64` in their apis, abstract in `QQ`, and no type declares `asFloat`; 42 declarations give a pair of `=` for each of the 21 coercions, so two numbers of different types compare by value where a coercion joins them, and otherwise by the fallback `a SEQV b` or a written `x.asRR64 = y`; the vector norm is declared at each of the eight types; the reflective generator chooses among the five former listed types. A program's own number type compares by its own `=` or by the fallback. Gated by `tests/AsRR64GetterWalk`, `one_library_tests/OneLibraryAsRR64Getter`, `tests/NumberOwnTypeNoAsFloatWalk`, `NumberEqualityOwnTypeWalk`, `NumberMixedEqualityWalk`, `VectorNormElementTypesWalk`, `NumberOwnTypeArrayWalk`, `NumberOpenTraitPlusBesideArrayWalk` and the team's `ReflectiveQuickCheckTest`. Detail: `compile-ladder/rung-number-open/REPORT.md`, and for the getter, with the lines of its eight declarations, `compile-ladder/rung-as-rr64-getter/REPORT.md`, "What changed and why".

Now:

- F-324 **The one library's `Number` declares nothing; each number type declares its own getter `asRR64` and an `=` at each number type it coerces from or into.** It builds P-160's second step and P-165. `Number`'s `comprises` clause, `asFloat`, `=` and `exactValue` are struck (`Library/FortressLibrary.fss:383-384`, `.fsi:289-290`); the eight types declare `getter asRR64(): RR64` in their apis, abstract in `QQ`, and no type declares `asFloat`; 42 declarations give a pair of `=` for each of the 21 coercions, so two numbers of different types compare by value where a coercion joins them, and otherwise by the fallback `a SEQV b` or a written `x.asRR64 = y`; the vector norm is declared at each of the eight types; the reflective generator chooses among the five former listed types. A program's own number type compares by its own `=` or by the fallback. Gated by `tests/AsRR64GetterWalk`, `one_library_tests/OneLibraryAsRR64Getter`, `tests/NumberOwnTypeNoAsFloatWalk`, `NumberEqualityOwnTypeWalk`, `NumberMixedEqualityWalk`, `VectorNormElementTypesWalk`, `NumberOwnTypeArrayWalk`, `NumberOpenTraitPlusBesideArrayWalk` and the team's `ReflectiveQuickCheckTest`. Detail: `compile-ladder/rung-number-open/REPORT.md`, and for the getter, with the lines of its eight declarations, `compile-ladder/rung-as-rr64-getter/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: FortressLibrary.fss :381-382 to :383-384; hunks read: rung N's hunks at :179, :189, :201, :215, :786-791, :1833 and :4873-4885 (git diff -U0 39d7718690 HEAD)

Report sections that the entry cites: [S11] `compile-ladder/rung-as-rr64-getter/REPORT.md`, "What changed and why".

## F-325, changed

- Size: at the base 2633 characters; at the landing 2675 characters; now 2675 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-325 **The code generator compiles a type assumption at a method call's receiver, at a call whose every dispatched argument is an assumption, at a call of an overloaded function or operator of its component where only some dispatched arguments are assumptions, and as a value; the other partial calls stay refused, and so does such a call where a declaration at or below the resolved one is generic or its own dispatch would hold a functional method.** At a receiver, `(e asif T).m(args)` calls the body that `T` gives `m` as a static method of its trait's `DefaultTraitMethods` class, `self` first. Where every dispatched argument of a call is an assumption, the call runs the declaration that the checker resolves, without dispatch. Where only some are, the call of an overloaded function or operator declared in the call's own component reaches the declarations at or below the resolved one whose parameter at each assumed argument accepts the assumed type and that the other arguments' static types do not exclude. It dispatches among them on the other arguments' run-time types, as walk does: one declaration reached gets a direct call; else the call takes the resolved declaration's dispatch method where that holds the same declarations, or a dispatch method of their own, in a class `<component>$asif@<span>`. Elsewhere the assumption is the value at `T`. Refused with 'Can't compile a dispatched call whose arguments are not all type assumptions': a partial call of a functional method; a partial call of an overloaded method whose receiver is an assumption too; a dotted method call with an assumption at an argument; and a partial call whose own dispatch would hold a functional method. Refused with messages of their own: a generic declaration at or below the resolved one, a generic method on an assumed receiver, an overloaded generic function. Row 818 names each refused form's `XXX` test, in its reproducer and its notes. Under walk the assumption stays on a bound value (row 919), a tuple under one cannot be taken apart (row 920), and a generic method on an assumed receiver stops (row 922); an overloaded one runs (`tests/AsIfOverloadedMethodWalk`). Source: `compiler/codegen/CodeGen.java`, `forAsIfExpr`, `assumedReceiverCall`, `assumedArgumentsCall`, `partiallyAssumedCall`; `compiler/OverloadSet.java`, `membersUnderAssumptions`, `generateDispatchAmong`. Tests: `compiler_tests/AsIfCallsCompiled`, `AsIfPartialCallCompiled`, `AsIfPartialDispatchCompiled`, `tests/AsIfCallsWalk`. Detail: `compile-ladder/rung-partial-assumption/REPORT.md`, "What changed and why"; `compile-ladder/rung-codegen-asif/REPORT.md`.

Now:

- F-325 **The code generator compiles a type assumption at a method call's receiver, at a call whose every dispatched argument is an assumption, at a call of an overloaded function or operator of its component where only some dispatched arguments are assumptions, and as a value; the other partial calls stay refused, and so does such a call where a declaration at or below the resolved one is generic or its own dispatch would hold a functional method.** At a receiver, `(e asif T).m(args)` calls the body that `T` gives `m` as a static method of its trait's `DefaultTraitMethods` class, `self` first. Where every dispatched argument of a call is an assumption, the call runs the declaration that the checker resolves, without dispatch. Where only some are, the call of an overloaded function or operator declared in the call's own component reaches the declarations at or below the resolved one whose parameter at each assumed argument accepts the assumed type and that the other arguments' static types do not exclude. It dispatches among them on the other arguments' run-time types, as walk does: one declaration reached gets a direct call; else the call takes the resolved declaration's dispatch method where that holds the same declarations, or a dispatch method of their own, in a class `<component>$asif@<span>`. Elsewhere the assumption is the value at `T`. Refused with 'Can't compile a dispatched call whose arguments are not all type assumptions': a partial call of a functional method; a partial call of an overloaded method whose receiver is an assumption too; a dotted method call with an assumption at an argument; and a partial call whose own dispatch would hold a functional method. Refused with messages of their own: a generic declaration at or below the resolved one, a generic method on an assumed receiver, an overloaded generic function. Row 818 names each refused form's `XXX` test, in its reproducer and its notes. Under walk the assumption stays on a bound value (row 919), a binding takes a tuple under one apart into its plain elements (`tests/AsIfTupleWalk.fss`), and a generic method on an assumed receiver stops (row 922); an overloaded one runs (`tests/AsIfOverloadedMethodWalk`). Source: `compiler/codegen/CodeGen.java`, `forAsIfExpr`, `assumedReceiverCall`, `assumedArgumentsCall`, `partiallyAssumedCall`; `compiler/OverloadSet.java`, `membersUnderAssumptions`, `generateDispatchAmong`. Tests: `compiler_tests/AsIfCallsCompiled`, `AsIfPartialCallCompiled`, `AsIfPartialDispatchCompiled`, `tests/AsIfCallsWalk`. Detail: `compile-ladder/rung-partial-assumption/REPORT.md`, "What changed and why"; `compile-ladder/rung-codegen-asif/REPORT.md`.

History blocks of the range:

- Written by the gather: 2026-11-30 06:44Z · rewritten · from `explorations/compile-ladder/rung-walk-evaluator-small-defects/REPORT.md`, "What changed and why" · by climb batch 37b gather: rung W closes row 920 (cites [S12])

Report sections that the entry cites: [S13] `compile-ladder/rung-partial-assumption/REPORT.md`, "What changed and why".

## F-327, changed

- Size: at the base 1232 characters; at the landing 1232 characters; now 1232 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-327 **The integers' shifts and powers over `AnyIntegral` convert their count or exponent in Fortress and call public bare bindings at narrow headers.** `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ` keep `LSHIFT`, `RSHIFT` and `^` over `AnyIntegral` (and `ZZ`'s `shift`) as plain Fortress around a public bare `builtinPrimitive` binding at a `ZZ32` count (`ZZ32`, `NN32`, `ZZ`) or a `ZZ64` count (`ZZ64`, `NN64`) and a `ZZ32` exponent, declared in the api; private functions `shiftCount32`, `shiftCount64`, `powerCount32` (`Library/FortressLibrary.fss:800-845`) and `countNN32`, `exponentNN32` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:234-260`) keep `ZZ32.shiftCount`'s saturation and `ZZ32.powCount`'s sign and parity, a `ZZ` count or exponent clamped in `ZZ` and then read by `.asZZ32`. Ten new helpers and five existing; every value of the walk guard is the glue's. Meaning: the 16 bindings count among F-299's 373, a `ZZ32` count or exponent reaches its bare binding directly, and P-69 and P-153 hold on both paths at these declarations. Test: `tests/NativeHelperShiftPowerWalk`, `compiler_tests/NativeHelperFamilyShiftPowerCompiled`. Detail: `compile-ladder/rung-natives-shift-power/REPORT.md`, "What changed and why".

Now:

- F-327 **The integers' shifts and powers over `AnyIntegral` convert their count or exponent in Fortress and call public bare bindings at narrow headers.** `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ` keep `LSHIFT`, `RSHIFT` and `^` over `AnyIntegral` (and `ZZ`'s `shift`) as plain Fortress around a public bare `builtinPrimitive` binding at a `ZZ32` count (`ZZ32`, `NN32`, `ZZ`) or a `ZZ64` count (`ZZ64`, `NN64`) and a `ZZ32` exponent, declared in the api; private functions `shiftCount32`, `shiftCount64`, `powerCount32` (`Library/FortressLibrary.fss:808-853`) and `countNN32`, `exponentNN32` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:234-260`) keep `ZZ32.shiftCount`'s saturation and `ZZ32.powCount`'s sign and parity, a `ZZ` count or exponent clamped in `ZZ` and then read by `.asZZ32`. Ten new helpers and five existing; every value of the walk guard is the glue's. Meaning: the 16 bindings count among F-299's 373, a `ZZ32` count or exponent reaches its bare binding directly, and P-69 and P-153 hold on both paths at these declarations. Test: `tests/NativeHelperShiftPowerWalk`, `compiler_tests/NativeHelperFamilyShiftPowerCompiled`. Detail: `compile-ladder/rung-natives-shift-power/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: FortressLibrary.fss :800-845 to :808-853; hunks read: rung N's hunks at :179, :189, :201, :215, :786-791, :1833 and :4873-4885 (git diff -U0 39d7718690 HEAD)

Report sections that the entry cites: [S14] `compile-ladder/rung-natives-shift-power/REPORT.md`, "What changed and why".

## F-329, changed

- Size: at the base 828 characters; at the landing 857 characters; now 857 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-329 **A `Char`'s `asExprString` writes one text on both paths, which the parser reads back at every code point.** Walk's binding and the prelude's name `nativeHelpers/simpleChar.charToExprString` (P-163): `'\"'`, `'\\'`, the five escapes, the code alone for the other controls, U+201C, U+201D, U+2028, U+2029, the surrogates and past U+FFFF, else the character, a space and its code, `'é 00e9'`. The parser reads codes of four to six digits in either case (`parser/Literal.rats:460-466`). A character past U+FFFF written as itself does not parse (row 924). Test: `tests/NativeHelperFamilyCharWalk`, `compiler_tests/NativeHelperFamilyCharCompiled`, `tests/CharExprStringReadBack`; `tests/XXXCharLiteralSupplementary`. Detail: `compile-ladder/rung-char-expr-string/REPORT.md`, "Old against new: every code point in six forms".

Now:

- F-329 **A `Char`'s `asExprString` writes one text on both paths, which the parser reads back at every code point.** Walk's binding and the prelude's name `nativeHelpers/simpleChar.charToExprString` (P-163): `'\"'`, `'\\'`, the five escapes, the code alone for the other controls, U+201C, U+201D, U+2028, U+2029, the surrogates and past U+FFFF, else the character, a space and its code, `'é 00e9'`. The parser reads codes of four to six digits in either case (`parser/Literal.rats:467-473`). A character past U+FFFF written as itself, alone or followed by its code, parses as that character. Test: `tests/NativeHelperFamilyCharWalk`, `compiler_tests/NativeHelperFamilyCharCompiled`, `tests/CharExprStringReadBack`; `tests/CharLiteralSupplementary`. Detail: `compile-ladder/rung-char-expr-string/REPORT.md`, "Old against new: every code point in six forms".

History blocks of the range:

- Written by the gather: 2026-11-30 06:48Z · rewritten · from `explorations/compile-ladder/rung-characters-past-ffff/REPORT.md`, "What changed and why" · by climb batch 37b gather: rung U closes row 924 (cites [S9])
- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: Literal.rats :460-466 to :467-473; hunks read: rung U's hunks at :446-461 (git diff -U0 39d7718690 HEAD)

Report sections that the entry cites: [S15] `compile-ladder/rung-char-expr-string/REPORT.md`, "Old against new: every code point in six forms".

## F-330, changed

- Size: at the base 1362 characters; at the landing 1362 characters; now 1362 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-330 **Walk carries `FortressLibrary`'s `JavaBufferedWriter` in a Java `FortressBufferedWriter`, and `stdOut`, `stdErr`, `Writer` and `BufferedWriter` are plain Fortress objects over it.** The trait's `write`s, `flush` and `close` and its three factories, over a file name, standard output and standard error, are natives on `nativeHelpers/fileOps` (`Library/FortressLibrary.fss:2072-2081`, `:2094-2099`); walk's loader carries the trait by its name through `FortressBuiltin`'s private native object `JavaBufferedWriterObject` (`interpreter/glue/StaticNativeApp.java:70`), and the checker's walk-world table reads `FortressBufferedWriter` and `FortressBufferedReader` as the one library's traits (`compiler/NamingCzar.java:492-493`). A missing file raises the library's `FileNotFoundException`, which a `catch` sees. `BufferedWriter` keeps no buffer of its own: each write, `flush` and `close` passes to the stream it wraps, while its api still takes a size (`Library/Writer.fss:38-44`, `Library/Writer.fsi:24`); a worker chose it, since a buffer in a `var` field would need `atomic` around I/O. `FileWriteStream` is a plain `WriteStream` over `JavaBufferedWriter` too, with its `flush` (F-332). Test: `tests/NativeHelperWriterWalk`, `compiler_tests/NativeHelperFamilyWriterCompiled`. Detail: `compile-ladder/rung-io-writer/REPORT.md`, "What changed and why".

Now:

- F-330 **Walk carries `FortressLibrary`'s `JavaBufferedWriter` in a Java `FortressBufferedWriter`, and `stdOut`, `stdErr`, `Writer` and `BufferedWriter` are plain Fortress objects over it.** The trait's `write`s, `flush` and `close` and its three factories, over a file name, standard output and standard error, are natives on `nativeHelpers/fileOps` (`Library/FortressLibrary.fss:2081-2090`, `:2094-2099`); walk's loader carries the trait by its name through `FortressBuiltin`'s private native object `JavaBufferedWriterObject` (`interpreter/glue/StaticNativeApp.java:70`), and the checker's walk-world table reads `FortressBufferedWriter` and `FortressBufferedReader` as the one library's traits (`compiler/NamingCzar.java:492-493`). A missing file raises the library's `FileNotFoundException`, which a `catch` sees. `BufferedWriter` keeps no buffer of its own: each write, `flush` and `close` passes to the stream it wraps, while its api still takes a size (`Library/Writer.fss:38-44`, `Library/Writer.fsi:24`); a worker chose it, since a buffer in a `var` field would need `atomic` around I/O. `FileWriteStream` is a plain `WriteStream` over `JavaBufferedWriter` too, with its `flush` (F-332). Test: `tests/NativeHelperWriterWalk`, `compiler_tests/NativeHelperFamilyWriterCompiled`. Detail: `compile-ladder/rung-io-writer/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: FortressLibrary.fss :2072-2081 to :2081-2090; hunks read: rung N's hunks at :179, :189, :201, :215, :786-791, :1833 and :4873-4885 (git diff -U0 39d7718690 HEAD)

Report sections that the entry cites: [S16] `compile-ladder/rung-io-writer/REPORT.md`, "What changed and why".

## F-332, changed

- Size: at the base 1606 characters; at the landing 1606 characters; now 1606 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-332 **Walk carries `FortressLibrary`'s `JavaBufferedReader` in a Java `FortressBufferedReader`, and `FileReadStream`, `Reader`, `stdIn` and `FileWriteStream` are plain Fortress objects over the Java-backed traits `JavaBufferedReader` and `JavaBufferedWriter`.** The trait's eight methods and its two factories, over a file name and for standard input, are natives on `nativeHelpers/fileOps` (`Library/FortressLibrary.fss:2083-2103`); walk's loader carries the trait by its name through `FortressBuiltin`'s private native object `JavaBufferedReaderObject` (`interpreter/glue/StaticNativeApp.java:71`). `File` and `Reader` are plain components, and each object holds its Java-backed value in its field `under`. `uncheckedReadChar` answers -1 at the end by the reader's `eof`, since `jbrRead` answers 0 there. `FileWriteStream` is a `WriteStream` with its `flush`; its write of a string that is not flat makes one write and no flush (`Library/File.fss:57`), where `Writer`'s flushes after it (`Library/Writer.fss:32-35`), which the rung's judge chose to keep the file stream's buffering (climb batch 28's rung R, `compile-ladder/rung-io-reader/JUDGE.md`). A missing file raises `FileNotFoundException`, and a read after `consume` raises `IOFailure`. A `catch` sees each on both paths, since a compiled helper's raise builds the exception of the library in use (F-336). F-299 counts the bindings. Tests: `tests/NativeHelperReaderWalk`, `compiler_tests/NativeHelperFamilyReaderCompiled`, `compiler_tests/FileOpsRaiseCaughtCompiled`. Detail: `compile-ladder/rung-io-reader/REPORT.md`, "What changed and why".

Now:

- F-332 **Walk carries `FortressLibrary`'s `JavaBufferedReader` in a Java `FortressBufferedReader`, and `FileReadStream`, `Reader`, `stdIn` and `FileWriteStream` are plain Fortress objects over the Java-backed traits `JavaBufferedReader` and `JavaBufferedWriter`.** The trait's eight methods and its two factories, over a file name and for standard input, are natives on `nativeHelpers/fileOps` (`Library/FortressLibrary.fss:2092-2112`); walk's loader carries the trait by its name through `FortressBuiltin`'s private native object `JavaBufferedReaderObject` (`interpreter/glue/StaticNativeApp.java:71`). `File` and `Reader` are plain components, and each object holds its Java-backed value in its field `under`. `uncheckedReadChar` answers -1 at the end by the reader's `eof`, since `jbrRead` answers 0 there. `FileWriteStream` is a `WriteStream` with its `flush`; its write of a string that is not flat makes one write and no flush (`Library/File.fss:57`), where `Writer`'s flushes after it (`Library/Writer.fss:32-35`), which the rung's judge chose to keep the file stream's buffering (climb batch 28's rung R, `compile-ladder/rung-io-reader/JUDGE.md`). A missing file raises `FileNotFoundException`, and a read after `consume` raises `IOFailure`. A `catch` sees each on both paths, since a compiled helper's raise builds the exception of the library in use (F-336). F-299 counts the bindings. Tests: `tests/NativeHelperReaderWalk`, `compiler_tests/NativeHelperFamilyReaderCompiled`, `compiler_tests/FileOpsRaiseCaughtCompiled`. Detail: `compile-ladder/rung-io-reader/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: FortressLibrary.fss :2083-2103 to :2092-2112; hunks read: rung N's hunks at :179, :189, :201, :215, :786-791, :1833 and :4873-4885 (git diff -U0 39d7718690 HEAD)

Report sections that the entry cites: [S17] `compile-ladder/rung-io-reader/REPORT.md`, "What changed and why".

## F-341, changed

- Size: at the base 2699 characters; at the landing 2739 characters; now 2739 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-341 **Walk's numeral is its default, carrying the numeral's four numbers, and converts from them where its place fixes a type.** An integer numeral is a `ZZ32`, `ZZ64` or `ZZ` by its value, a radix-point numeral the `RR64` nearest its value, one value per site (`interpreter/evaluator/values/Numerals.java`). At a typed binding, an assignment, a field, a parameter, a declared return type and a coercion it converts through the place type's coercion from `NaturalNumeral` or `RadixPointNumeral`, run with the four numbers bound as numbers that convert where they stand, a `ZZ` where nothing fixes a type (F-407), one result per site and type; a folded constant at a library number type converts from its exact value, outside the coercion; a numeral out of the type's range, one that rounds to an infinity at `RR32` or `RR64`, one at a type with no coercion from it, or one outside its coercion's `where` clause is refused there when it runs; a store keeps its default alone. Dispatch fits it at its default, unless its own coercion reaches a declaration strictly below, which then runs (F-366), else by its own type's coercions only, and reads a tie at the default; a type parameter that several numerals fix takes the narrowest default holding them all. So `q: QQ = 0.1` is 1/10 and `y: RR64 = 0.5` is `SEQV` a computed 0.5, and `h = 0.5` is `true` for `h: QQ = 1/2`, by `QQ`'s `=`, which the numeral reaches by its own coercion, not the library's `=` over `Any` (F-366; `tests/NumeralEqualsNumberWalk`). At load walk refuses a numeral type written as a type that a trait or an object extends, as a type that a trait's `comprises` clause lists, as a static argument, or in a return type, a variable's, a field's or an object's value parameter's type; one written as a static parameter's bound or a `typecase` arm's type loads (row 1135). Tests: `tests/NumeralTypesWalk.fss`, `NumeralOwnTypeWalk.fss`, `NumeralNoCoercionRefusedWalk.fss`, `NumeralAtReturnWalk.fss`, `NumeralWhereRefusedWalk.fss`, `NumeralFoldedConstantLibraryWalk.fss`, `NumeralRoundsToInfinityWalk.fss`, `NumeralPointRoundsToInfinityWalk.fss`, `NumeralPointRoundsToInfinityAtParameterWalk.fss`, `NumeralFoldedRoundsToInfinityWalk.fss`, and the load check's `NumeralType*Walk.fss`. Detail: `compile-ladder/rung-numeral-types/REPORT.md`, "What changed and why"; `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why"; `compile-ladder/rung-numeral-leftovers/REPORT.md`, "1. What changed and why"; `compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md`, "Row 981: a numeral type in a comprises clause (fork L3)"; `compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md`, "1. What changed and why".

Now:

- F-341 **Walk's numeral is its default, carrying the numeral's four numbers, and converts from them where its place fixes a type.** An integer numeral is a `ZZ32`, `ZZ64` or `ZZ` by its value, a radix-point numeral the `RR64` nearest its value, one value per site (`interpreter/evaluator/values/Numerals.java`). At a typed binding, an assignment, a field, a parameter, a declared return type and a coercion it converts through the place type's coercion from `NaturalNumeral` or `RadixPointNumeral`, run with the four numbers bound as numbers that convert where they stand, a `ZZ` where nothing fixes a type (F-407), one result per site and type; a folded constant at a library number type converts from its exact value, outside the coercion; a numeral out of the type's range, one that rounds to an infinity at `RR32` or `RR64`, one at a type with no coercion from it, or one outside its coercion's `where` clause is refused there when it runs; a store keeps its default alone. Dispatch fits it at its default, unless its own coercion reaches a declaration strictly below, which then runs (F-366), else by its own type's coercions only, and reads a tie at the default; a type parameter that several numerals fix takes the narrowest default holding them all. So `q: QQ = 0.1` is 1/10 and `y: RR64 = 0.5` is `SEQV` a computed 0.5, and `h = 0.5` is `true` for `h: QQ = 1/2`, by `QQ`'s `=`, which the numeral reaches by its own coercion, not the library's `=` over `Any` (F-366; `tests/NumeralEqualsNumberWalk`). At load walk refuses a numeral type written as a type that a trait or an object extends, as a type that a trait's `comprises` clause lists, as a static argument, or in a return type, a variable's, a field's or an object's value parameter's type, or as a static parameter's bound or a `typecase` arm's type (`tests/NumeralTypeBoundWalk.fss`, `NumeralTypeTypecaseWalk.fss`). Tests: `tests/NumeralTypesWalk.fss`, `NumeralOwnTypeWalk.fss`, `NumeralNoCoercionRefusedWalk.fss`, `NumeralAtReturnWalk.fss`, `NumeralWhereRefusedWalk.fss`, `NumeralFoldedConstantLibraryWalk.fss`, `NumeralRoundsToInfinityWalk.fss`, `NumeralPointRoundsToInfinityWalk.fss`, `NumeralPointRoundsToInfinityAtParameterWalk.fss`, `NumeralFoldedRoundsToInfinityWalk.fss`, and the load check's `NumeralType*Walk.fss`. Detail: `compile-ladder/rung-numeral-types/REPORT.md`, "What changed and why"; `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why"; `compile-ladder/rung-numeral-leftovers/REPORT.md`, "1. What changed and why"; `compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md`, "Row 981: a numeral type in a comprises clause (fork L3)"; `compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-11-30 06:47Z · rewritten · from `explorations/compile-ladder/rung-walk-load-coercion-spawn/REPORT.md`, "What changed and why" · by climb batch 37b gather: rung L closes row 1135 (cites [S18])

Report sections that the entry cites: [S19] `compile-ladder/rung-numeral-types/REPORT.md`, "What changed and why"; [S3] `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why"; [S20] `compile-ladder/rung-numeral-leftovers/REPORT.md`, "1. What changed and why"; [S21] `compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md`, "Row 981: a numeral type in a comprises clause (fork L3)"; [S22] `compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md`, "1. What changed and why".

## F-356, changed

- Size: at the base 1396 characters; at the landing 1396 characters; now 1396 characters, over 600.
- Section now: "Execution model".

At the base:

- F-356 **In the fork/join shape that the library and the compiled runtime give parallel work, a Java model of microGPT's step with unboxed arrays runs 19 to 80 times slower than plain loops at the library's grains, and 1.4 to 4.8 times slower with the matrix product stopped at blocks of 16.** The library's range stops its split at 16 elements (`grainSize`, `Library/RangeInternals.fss`; P-175), and its matrix product splits down to single elements (`Library/FortressLibrary.fss:3131-3189`). The model is the baseline of F-355 with its vocabulary on a `ForkJoinPool` and plain loops at the leaves, so its times are a floor for compiled Fortress with this structure. At the library's grains a step takes 19 to 32 times the plain step on one thread, 55 times on two and 80 on four. Threads gain only from a product of about 128 by 128 with blocks of 64, and a dot product only from about 260,000 elements with a grain of 1,024; the model's products are 16 by 16 to 64 by 16. So at microGPT's sizes the library's parallel shape costs time at any thread count, and the matrix product's missing grain is the largest part of the cost. Measured once on a shared machine of 4 CPUs; every configuration passes the checks. Commands: `java-baseline/run.sh steps`, `kernels` and `scale`. Detail: `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

Now:

- F-356 **In the fork/join shape that the library and the compiled runtime give parallel work, a Java model of microGPT's step with unboxed arrays runs 19 to 80 times slower than plain loops at the library's grains, and 1.4 to 4.8 times slower with the matrix product stopped at blocks of 16.** The library's range stops its split at 16 elements (`grainSize`, `Library/RangeInternals.fss`; P-175), and its matrix product splits down to single elements (`Library/FortressLibrary.fss:3140-3198`). The model is the baseline of F-355 with its vocabulary on a `ForkJoinPool` and plain loops at the leaves, so its times are a floor for compiled Fortress with this structure. At the library's grains a step takes 19 to 32 times the plain step on one thread, 55 times on two and 80 on four. Threads gain only from a product of about 128 by 128 with blocks of 64, and a dot product only from about 260,000 elements with a grain of 1,024; the model's products are 16 by 16 to 64 by 16. So at microGPT's sizes the library's parallel shape costs time at any thread count, and the matrix product's missing grain is the largest part of the cost. Measured once on a shared machine of 4 CPUs; every configuration passes the checks. Commands: `java-baseline/run.sh steps`, `kernels` and `scale`. Detail: `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: FortressLibrary.fss :3131-3189 to :3140-3198; hunks read: rung N's hunks at :179, :189, :201, :215, :786-791, :1833 and :4873-4885 (git diff -U0 39d7718690 HEAD)

Report sections that the entry cites: [S23] `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

## F-363, changed

- Size: at the base 1880 characters; at the landing 1880 characters; now 1880 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-363 **A superscript follows a dotted access and a parenthesised call on both paths.** `p.wq^T`, `B.n^2`, `B.f()^T` and `B.data[5]^2` parse as the operator applied to the whole dotted primary to its left, and `(f(x))^T`, `(f(x))!` and `(a^b)!` run under walk as they do compiled; `f(x)^T` and `f(x)^2` stay a static error on both paths (walk: "the argument should not be immediately followed by a non-expression element"; the checker: "Item at this location must be an expression, not an operator."). The parser reads a primary with a dot as the front of the math items that follow it (`parser/Expression.rats:386-400`), so a subscript, a parenthesised item or a tight identifier after a dotted method call parses too; of these, one test compiles a subscript, `Maker.f()[5]^2` (`compiler_tests/SubscriptThenSuperscriptCompiled`). The one node kind that the parser builds for a single item is the one the parenthesised spelling built, so neither the checker nor the code generator changed. Walk's postfix branch evaluates an operand in parentheses as one expression (`interpreter/evaluator/Evaluator.java:965-970`). So a model line may write `p.wq^T x` and `(onehot(ks, 5))^T dx`; a selector after a superscript, `B.data^T.v`, is still a syntax error, and a superscript after a subscript that is a math item of its own, `x[5]^2` or `B.f()[5]^2`, compiles (F-387) and runs under walk (F-398); in `B.data[5]^2` the subscript is part of the dotted primary. Tests: `tests/SuperscriptAfterDottedAccess.fss`, `tests/SuperscriptAfterParenthesisedCall.fss`, `tests/SuperscriptAfterCallRefused.fss` with its `.test`, and `compiler_tests/SuperscriptAfterDottedAccessCompiled.test`, `SuperscriptAfterParenthesisedCallCompiled.test`, `XXXSuperscriptAfterCallRefusedCompiled.test`. Detail: `compile-ladder/rung-superscript-after/REPORT.md`, "Each form on the base and after" and "The trees".

Now:

- F-363 **A superscript follows a dotted access and a parenthesised call on both paths.** `p.wq^T`, `B.n^2`, `B.f()^T` and `B.data[5]^2` parse as the operator applied to the whole dotted primary to its left, and `(f(x))^T`, `(f(x))!` and `(a^b)!` run under walk as they do compiled; `f(x)^T` and `f(x)^2` stay a static error on both paths (walk: "the argument should not be immediately followed by a non-expression element"; the checker: "Item at this location must be an expression, not an operator."). The parser reads a primary with a dot as the front of the math items that follow it (`parser/Expression.rats:386-400`), so a subscript, a parenthesised item or a tight identifier after a dotted method call parses too; of these, one test compiles a subscript, `Maker.f()[5]^2` (`compiler_tests/SubscriptThenSuperscriptCompiled`). The one node kind that the parser builds for a single item is the one the parenthesised spelling built, so neither the checker nor the code generator changed. Walk's postfix branch evaluates an operand in parentheses as one expression (`interpreter/evaluator/Evaluator.java:957-962`). So a model line may write `p.wq^T x` and `(onehot(ks, 5))^T dx`; a selector after a superscript, `B.data^T.v`, is still a syntax error, and a superscript after a subscript that is a math item of its own, `x[5]^2` or `B.f()[5]^2`, compiles (F-387) and runs under walk (F-398); in `B.data[5]^2` the subscript is part of the dotted primary. Tests: `tests/SuperscriptAfterDottedAccess.fss`, `tests/SuperscriptAfterParenthesisedCall.fss`, `tests/SuperscriptAfterCallRefused.fss` with its `.test`, and `compiler_tests/SuperscriptAfterDottedAccessCompiled.test`, `SuperscriptAfterParenthesisedCallCompiled.test`, `XXXSuperscriptAfterCallRefusedCompiled.test`. Detail: `compile-ladder/rung-superscript-after/REPORT.md`, "Each form on the base and after" and "The trees".

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: Evaluator.java :965-970 to :957-962; hunks read: rung W's hunks at :954-962 (the a^b! branch deleted) and :1249-1259 (git diff -U0 39d7718690 HEAD)

Report sections that the entry cites: [S24] `compile-ladder/rung-superscript-after/REPORT.md`, "Each form on the base and after".

## F-367, changed

- Size: at the base 2068 characters; at the landing 2176 characters; now 2176 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-367 **Under walk a generic function is a value, received at the arrow type of its parameter or variable.** A function with static parameters has a type of its own as a value (`interpreter/evaluator/types/FTypeGenericArrow.java`), below `Any` and below each arrow type it can be received at. A parameter, of a function or a constructor, a local variable declared with an arrow type, and a variable of arrow type at an assignment, a mutable top-level variable among them, receive the instance that a direct call with arguments of the arrow's domain types runs (`interpreter/evaluator/values/Fcn.java`, `received`; `interpreter/evaluator/EvaluatorBase.java`, `instanceReceivedAt`). A generic callee's static parameters are fixed by its other arguments first, so the row lift `rows(rmsn, x)` runs with a sized `rmsn`. Where the arrow type leaves a static parameter of the function open, and at `Any`, a type parameter or an untyped place, the value stays generic and each application infers its static arguments, as a direct call does; the compiled checker refuses those forms (row 1021, walk's departure), except at `Any`, where it accepts the reference and the compiled run dies (row 1012; F-365). An overloaded name keeps its whole overload set, and its type as a value holds its generic overloads, so `pick(twice)`, for an overloaded `twice` with a generic declaration, runs the `pick` declared over an arrow type and not `pick(x: Any)` (`interpreter/evaluator/values/OverloadedFunction.java:3067`); no test pins this choice. Not built: an immutable top-level variable keeps the generic value (row 1019), and a callee's type parameter fixed only by a value's run-time type refuses the function (row 1018). A function declared in a block with static parameters of its own does not run under walk at all, called or passed (row 1020). Tests: `tests/GenericFunctionAsValueWalk.fss`, `GenericFunctionRowLiftWalk.fss`, `GenericFunctionAssignedWalk.fss`. Detail: `compile-ladder/rung-generic-function-value/REPORT.md`, "The rule as built" and "Runs to report, not tests".

Now:

- F-367 **Under walk a generic function is a value, received at the arrow type of its parameter or variable.** A function with static parameters has a type of its own as a value (`interpreter/evaluator/types/FTypeGenericArrow.java`), below `Any` and below each arrow type it can be received at. A parameter, of a function or a constructor, a local variable declared with an arrow type, and a variable of arrow type at an assignment, a mutable top-level variable among them, receive the instance that a direct call with arguments of the arrow's domain types runs (`interpreter/evaluator/values/Fcn.java`, `received`; `interpreter/evaluator/EvaluatorBase.java`, `instanceReceivedAt`). A generic callee's static parameters are fixed by its other arguments first, so the row lift `rows(rmsn, x)` runs with a sized `rmsn`. Where the arrow type leaves a static parameter of the function open, and at `Any`, a type parameter or an untyped place, the value stays generic and each application infers its static arguments, as a direct call does; the compiled checker refuses those forms (row 1021, walk's departure), except at `Any`, where it accepts the reference and the compiled run dies (row 1012; F-365). An overloaded name keeps its whole overload set, and its type as a value holds its generic overloads, so `pick(twice)`, for an overloaded `twice` with a generic declaration, runs the `pick` declared over an arrow type and not `pick(x: Any)` (`interpreter/evaluator/values/OverloadedFunction.java:3067`); no test pins this choice. An immutable top-level variable declared with an arrow type receives the instance too (`tests/GenericFunctionTopLevelVariableWalk.fss`). Not built: a callee's type parameter fixed only by a value's run-time type refuses the function (row 1018). A function declared in a block with static parameters of its own does not run under walk at all, called or passed (row 1020). Tests: `tests/GenericFunctionAsValueWalk.fss`, `GenericFunctionRowLiftWalk.fss`, `GenericFunctionAssignedWalk.fss`, `GenericFunctionTopLevelVariableWalk.fss`. Detail: `compile-ladder/rung-generic-function-value/REPORT.md`, "The rule as built" and "Runs to report, not tests".

History blocks of the range:

- Written by the gather: 2026-11-30 06:47Z · rewritten · from `explorations/compile-ladder/rung-walk-load-coercion-spawn/REPORT.md`, "What changed and why" · by climb batch 37b gather: rung L closes row 1019 (cites [S18])

Report sections that the entry cites: [S25] `compile-ladder/rung-generic-function-value/REPORT.md`, "The rule as built".

## F-368, changed

- Size: at the base 1317 characters; at the landing 1378 characters; now 1378 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-368 **Under walk a top-level array literal with a declared type is built into the library array of that type, in the variable's cell.** `LazilyEvaluatedCell.getValueNull` builds an immutable variable's literal when the cell is first forced, so a reader above the declaration, an importer and `forVarDecl4`'s type check all see the array; `BuildEnvironments.forVarDecl4` builds a `var` variable's. Both call `LHSEvaluator.topLevelArray`, which runs the block's code, `libraryArray`. So under walk a table of the model can be a top-level literal with a declared type, as `shp: ZZ32[9] = [...]`; the code generator compiles no array literal (the `fortress-repo` skill's `references/compiler.md`), so such a line does not compile. The declared size is checked only at the top level, by `forVarDecl4`; a block binds a literal of another size (row 1022). A field declaration of an object takes the same code. An untyped top-level literal stays a paste (row 49); a `var` bound in a block to a literal is immutable (row 1024), and a literal assigned to a variable is not built (row 1025). Tests: `tests/ObjectFieldArrayLiteral.fss`, `tests/TopLevelArrayLiteral.fss`, `TopLevelArrayLiteralSize.fss`, `TopLevelArrayLiteralElement.fss`. Detail: `compile-ladder/rung-toplevel-array-literal/REPORT.md`, "What changed and why".

Now:

- F-368 **Under walk a top-level array literal with a declared type is built into the library array of that type, in the variable's cell.** `LazilyEvaluatedCell.getValueNull` builds an immutable variable's literal when the cell is first forced, so a reader above the declaration, an importer and `forVarDecl4`'s type check all see the array; `BuildEnvironments.forVarDecl4` builds a `var` variable's. Both call `LHSEvaluator.topLevelArray`, which runs the block's code, `libraryArray`. So under walk a table of the model can be a top-level literal with a declared type, as `shp: ZZ32[9] = [...]`; the code generator compiles no array literal (the `fortress-repo` skill's `references/compiler.md`), so such a line does not compile. The declared size is checked at the top level by `forVarDecl4` and in a block by `LHSEvaluator.forLValue`, with one message (`tests/BlockArrayLiteralSize.fss`). A field declaration of an object takes the same code. An untyped top-level literal stays a paste (row 49); a `var` bound in a block to a literal is mutable (`tests/ArrayLiteralLocalVar.fss`), and a literal assigned to a variable is not built (row 1025). Tests: `tests/ObjectFieldArrayLiteral.fss`, `tests/TopLevelArrayLiteral.fss`, `TopLevelArrayLiteralSize.fss`, `TopLevelArrayLiteralElement.fss`. Detail: `compile-ladder/rung-toplevel-array-literal/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-11-30 06:44Z · rewritten · from `explorations/compile-ladder/rung-walk-evaluator-small-defects/REPORT.md`, "What changed and why" · by climb batch 37b gather: rung W closes rows 1022 and 1024 (cites [S12])

Report sections that the entry cites: [S26] `compile-ladder/rung-toplevel-array-literal/REPORT.md`, "What changed and why".

## F-379, changed

- Size: at the base 1618 characters; at the landing 1618 characters; now 1618 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-379 **The one library and walk declare `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` each as one value object, and a program's object below one is refused at load.** P-178's one-library half holds: the objects are `Library/FortressLibrary.fss:384`, `:846`, `:951`, `:1063`, `:1170`, and walk builds their native values from the glue classes of the same names, such as `interpreter/glue/prim/ZZ32.java`, found by a table (`interpreter/evaluator/BuildEnvironments.java:459-470`). No `Int`, `Long`, `Float`, `BigNum` or `UnsignedLong` is declared in the library or used by walk's Java; a typecase arm at one of those names is refused on both paths, 'Int is undefined.' (row 959, fixed; F-382). So `asif` at one of the five is the identity, and `object Mine extends ZZ32` is refused, 'Attempt to extend object type ZZ32'. Walk's load check reads pairs over the five as over objects: a valid generic-beside-plain pair at `ZZ64` loads (row 550, fixed), and so do two kinds of invalid pair: a plain declaration with no written return type beside a generic one (row 1044), and two plain lists whose more specific one returns a type not below the other's, against the Subtype Rule, such as `f(x: Number): ZZ32` beside `f(x: ZZ64): String` (row 697). With `NN32` and `RR32`, objects already, seven of the eight number types are objects, `QQ` the trait; the compiler's prelude declares the same seven as value objects (F-388). Tests: `tests/NumberTypesAreObjectsWalk.fss`, `tests/NumberTypeExtendRefusedWalk.fss`. Detail: `compile-ladder/rung-number-objects/REPORT.md`, "What changed and why" and "What a program sees differently".

Now:

- F-379 **The one library and walk declare `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` each as one value object, and a program's object below one is refused at load.** P-178's one-library half holds: the objects are `Library/FortressLibrary.fss:386`, `:846`, `:951`, `:1063`, `:1170`, and walk builds their native values from the glue classes of the same names, such as `interpreter/glue/prim/ZZ32.java`, found by a table (`interpreter/evaluator/BuildEnvironments.java:459-470`). No `Int`, `Long`, `Float`, `BigNum` or `UnsignedLong` is declared in the library or used by walk's Java; a typecase arm at one of those names is refused on both paths, 'Int is undefined.' (row 959, fixed; F-382). So `asif` at one of the five is the identity, and `object Mine extends ZZ32` is refused, 'Attempt to extend object type ZZ32'. Walk's load check reads pairs over the five as over objects: a valid generic-beside-plain pair at `ZZ64` loads (row 550, fixed), and so do two kinds of invalid pair: a plain declaration with no written return type beside a generic one (row 1044), and two plain lists whose more specific one returns a type not below the other's, against the Subtype Rule, such as `f(x: Number): ZZ32` beside `f(x: ZZ64): String` (row 697). With `NN32` and `RR32`, objects already, seven of the eight number types are objects, `QQ` the trait; the compiler's prelude declares the same seven as value objects (F-388). Tests: `tests/NumberTypesAreObjectsWalk.fss`, `tests/NumberTypeExtendRefusedWalk.fss`. Detail: `compile-ladder/rung-number-objects/REPORT.md`, "What changed and why" and "What a program sees differently".

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: FortressLibrary.fss :384 to :386; hunks read: rung N's hunks at :179, :189, :201, :215, :786-791, :1833 and :4873-4885 (git diff -U0 39d7718690 HEAD)

Report sections that the entry cites: [S6] `compile-ladder/rung-number-objects/REPORT.md`, "What changed and why".

## F-383, changed

- Size: at the base 1543 characters; at the landing 1543 characters; now 1448 characters, over 600.
- Section now: "The harness and the gate".

At the base:

- F-383 **Walk's harness counts a static error that a phase after the parse raises before the run, such as the disambiguator's, as a refusal at load, so a walk `.test` whose `load_` keys expect a refusal at load passes on such an error that its keys match; it reports a refusal of the parser's syntax check as 'Failed after load'.** `InterpreterTest.thrownAtLoad` (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java`) counts a `StaticError` in the cause chain or a frame of `Driver.evalComponent`; the syntax check's refusal, as 'Object method n lacks a body.', reaches it as a `ProgramError` of the parse (row 1160). So no plain walk test asserts such a refusal; a compiled test does, as `compiler_tests/XXXObjectMethodAfterObjectExpr.test`. A compiled test of a refusal is `XXX`-named, and is green when the compile refuses as its keys expect: a plain-named compile test is red whenever the compile reports errors. A failure that the library raises with `fail`, as a native array's subscript out of bounds (F-415), prints `FAIL:` before it throws (`Library/FortressLibrary.fss:54-57`), and the harness fails a plain test whose output holds `FAIL`. So a walk test asserts such a failure only as a stop at load, from a plain top-level initializer, with `load_exception_contains=FailCalled`. Tests: `tests/TypecaseUndefinedArmWalk.test`, `tests/NativeArraySubscriptBoundsWalk`. Detail: `compile-ladder/rung-typecase-unbound-arm/REPORT.md`, "10. Decisions"; `compile-ladder/rung-library-arrays-strings/REPORT.md`, section 1.8.

Now:

- F-383 **Walk's harness counts a static error that a phase after the parse raises before the run, such as the disambiguator's, as a refusal at load, so a walk `.test` whose `load_` keys expect a refusal at load passes on such an error that its keys match; it reports a refusal of the parser's syntax check as 'Failed after load'.** `InterpreterTest.thrownAtLoad` (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java`) counts a `StaticError` in the cause chain or a frame of `Driver.evalComponent`; the syntax check's refusal, as 'Object method n lacks a body.', reaches it as a `ProgramError` of the parse (row 1160). So no plain walk test asserts such a refusal; a compiled test does, as `compiler_tests/XXXObjectMethodAfterObjectExpr.test`. A compiled test of a refusal is `XXX`-named, and is green when the compile refuses as its keys expect: a plain-named compile test is red whenever the compile reports errors. A failure that the library raises with `fail` prints `FAIL:` before it throws (`Library/FortressLibrary.fss:54-57`), and the harness fails a plain test whose output holds `FAIL`. So a walk test asserts such a failure only as a stop at load, from a plain top-level initializer, with `load_exception_contains=FailCalled`. Test: `tests/TypecaseUndefinedArmWalk.test`. Detail: `compile-ladder/rung-typecase-unbound-arm/REPORT.md`, "10. Decisions"; `compile-ladder/rung-library-arrays-strings/REPORT.md`, section 1.8.

History blocks of the range:

- Written by worker (after the landing): 2026-11-30 08:29Z · rewritten · by worker: Its example and test of a native array's subscript dropped: The curator's ruling of 2026-11-30: row 932 was not a defect; the native arrays' unchecked subscript is the team's design, the performance linchpin under the library's own checks, and an index out of bounds there ends with Java's runtime exception. The fix of b465ba04a and its test NativeArraySubscriptBoundsWalk are removed.

Report sections that the entry cites: [S27] `compile-ladder/rung-typecase-unbound-arm/REPORT.md`, "10. Decisions".

## F-397, changed

- Size: at the base 1219 characters; at the landing 1219 characters; now 1219 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-397 **A numeral with a radix point keeps its digits as written in the node that both paths read, so its digit count `n` counts its leading zeros: `00.5` is `RadixPointNumeral[\3, 1, 10, 5\]`.** It builds P-174's digit count. `ExprFactory.makeFloatLiteralExpr` removes only apostrophes and U+202F from the numeral's text (`nodes_util/ExprFactory.java:1637-1638`), as `makeIntLiteralExpr` does, and `NumeralNumbers.of` counts `n` from that text for the checker and for walk (`nodes_util/NumeralNumbers.java:71-100`); the value, `m` and `v` are read as before. A message that quotes the numeral shows it as written. A folded `MIN`, `MAX` or `|x|` whose answer is a written radix-point operand keeps that operand's text, so its numeral type in a checker message counts the operand's zeros; a folded `+` takes its value's digits. This rule for folded constants is a worker's choice, not a decision of the curator; no coercion reads a folded constant's numbers (P-174). Tests: `tests/RadixPointLeadingZerosWalk.fss`, `compiler_tests/RadixPointLeadingZerosCompiled.test`. Detail: `compile-ladder/rung-radix-point-leading-zeros/REPORT.md`, "What changed and why" and "Every reader of the node's text, and what it now sees".

Now:

- F-397 **A numeral with a radix point keeps its digits as written in the node that both paths read, so its digit count `n` counts its leading zeros: `00.5` is `RadixPointNumeral[\3, 1, 10, 5\]`.** It builds P-174's digit count. `ExprFactory.makeFloatLiteralExpr` removes only apostrophes and U+202F from the numeral's text (`nodes_util/ExprFactory.java:1640-1641`), as `makeIntLiteralExpr` does, and `NumeralNumbers.of` counts `n` from that text for the checker and for walk (`nodes_util/NumeralNumbers.java:71-100`); the value, `m` and `v` are read as before. A message that quotes the numeral shows it as written. A folded `MIN`, `MAX` or `|x|` whose answer is a written radix-point operand keeps that operand's text, so its numeral type in a checker message counts the operand's zeros; a folded `+` takes its value's digits. This rule for folded constants is a worker's choice, not a decision of the curator; no coercion reads a folded constant's numbers (P-174). Tests: `tests/RadixPointLeadingZerosWalk.fss`, `compiler_tests/RadixPointLeadingZerosCompiled.test`. Detail: `compile-ladder/rung-radix-point-leading-zeros/REPORT.md`, "What changed and why" and "Every reader of the node's text, and what it now sees".

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: ExprFactory.java :1637-1638 to :1640-1641; hunks read: rung U's hunk at :687-712 (git diff -U0 39d7718690 HEAD)

Report sections that the entry cites: [S28] `compile-ladder/rung-radix-point-leading-zeros/REPORT.md`, "What changed and why".

## F-398, changed

- Size: at the base 1776 characters; at the landing 1776 characters; now 1776 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-398 **Walk applies a subscript that is a math item with all its indices, and binds a tuple binding's names from one run of its right side.** `x[5]^2` is `(x[5])^2`, `m[3,7]^2` is `(m[3,7])^2`, `g[3][7]` is `(g[3])[7]` and `x[5]k` is `(x[5]) k` under walk as on the compiled path (F-387): `evalAndInvokeMethod`, the one helper of `mathItemApplication`, evaluates every index as `forSubscriptExpr` does (`interpreter/evaluator/Evaluator.java:1069-1071`). A tuple binding at the top level or as a field of an object or object expression runs its right side once: a tuple expression of as many elements as names binds each name to its own element, and any other right side binds a temporary declared at the names' types, which each name reads through the desugarer's own `Local` or `Member` reference (`interpreter/rewrite/DesugarerVisitor.java:854`, `:868-877`, `:878-893`, `:897`), as the compiled path does (F-369); a numeral converts to its name's declared type, as at a single binding. Where such a right side does not convert to the names' types, walk's message names the temporary, not the name, as 'Type mismatch binding (5,6) ... to *tuple_<span> (type (NN32,String))'; this message is a worker's choice, not a decision of the curator. An array literal inside a right side that is not a tuple expression, bound at an array type, is not built and stops at load (row 1105). So a program for both paths writes these forms unparenthesised, and binds a call's tuple to names directly. Tests: `tests/SubscriptThenSuperscriptWalk.fss`, `tests/TopLevelTupleBindingOnceWalk.fss`, `tests/FieldTupleBindingOnceWalk.fss`, `tests/TupleBindingNumeralTypesWalk.fss`. Detail: `compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md`, "What changed and why" and "Old against new".

Now:

- F-398 **Walk applies a subscript that is a math item with all its indices, and binds a tuple binding's names from one run of its right side.** `x[5]^2` is `(x[5])^2`, `m[3,7]^2` is `(m[3,7])^2`, `g[3][7]` is `(g[3])[7]` and `x[5]k` is `(x[5]) k` under walk as on the compiled path (F-387): `evalAndInvokeMethod`, the one helper of `mathItemApplication`, evaluates every index as `forSubscriptExpr` does (`interpreter/evaluator/Evaluator.java:1054-1056`). A tuple binding at the top level or as a field of an object or object expression runs its right side once: a tuple expression of as many elements as names binds each name to its own element, and any other right side binds a temporary declared at the names' types, which each name reads through the desugarer's own `Local` or `Member` reference (`interpreter/rewrite/DesugarerVisitor.java:854`, `:868-877`, `:878-893`, `:897`), as the compiled path does (F-369); a numeral converts to its name's declared type, as at a single binding. Where such a right side does not convert to the names' types, walk's message names the temporary, not the name, as 'Type mismatch binding (5,6) ... to *tuple_<span> (type (NN32,String))'; this message is a worker's choice, not a decision of the curator. An array literal inside a right side that is not a tuple expression, bound at an array type, is not built and stops at load (row 1105). So a program for both paths writes these forms unparenthesised, and binds a call's tuple to names directly. Tests: `tests/SubscriptThenSuperscriptWalk.fss`, `tests/TopLevelTupleBindingOnceWalk.fss`, `tests/FieldTupleBindingOnceWalk.fss`, `tests/TupleBindingNumeralTypesWalk.fss`. Detail: `compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md`, "What changed and why" and "Old against new".

History blocks of the range:

- Written by the gather: 2026-11-30 06:58Z · rewritten · by climb batch 37b gather: citations re-mapped after the batch's hunks: Evaluator.java :1069-1071 to :1054-1056; hunks read: rung W's hunks at :954-962 (the a^b! branch deleted) and :1249-1259 (git diff -U0 39d7718690 HEAD)

Report sections that the entry cites: [S29] `compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md`, "What changed and why".

## F-415, removed

- Size: at the base 622 characters; at the landing 622 characters; now none.
- Section now: none.

At the base:

- F-415 **Under walk a native array's subscript checks its bounds and raises the library's `FailCalled`, which a `catch` sees.** `PrimitiveArray`, `PrimImmutableArray` and `PrimImmutableRR64Array` subscript through `ReadableArray1`'s `offset` (`ProjectFortress/LibraryBuiltin/NativeArray.fss:17`, `:19`, `:29`, `:39`), so `array[\String\](2)[5]` raises 'Index of dimension 1 out of bounds; got 5 which is not in 0#2', as a vector's subscript does. F-383 gives how a walk test asserts such a failure. Test: `tests/NativeArraySubscriptBoundsWalk`. Detail: `compile-ladder/rung-library-arrays-strings/REPORT.md`, section 1.8.

History blocks of the range:

- Written by worker (after the landing): 2026-11-30 08:29Z · removed · by worker: The curator's ruling of 2026-11-30: row 932 was not a defect; the native arrays' unchecked subscript is the team's design, the performance linchpin under the library's own checks, and an index out of bounds there ends with Java's runtime exception. The fix of b465ba04a and its test NativeArraySubscriptBoundsWalk are removed.

## F-417, added

- Size: at the base none; at the landing 816 characters; now 816 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-417 **Under walk a typecase tuple pattern binds by position.** Where a `typecase` clause's pattern is a tuple (no type name, two or more bindings) and the value a tuple, each plain pattern's name binds to its own element, a type pattern binds no name, and a nested pattern binds inside its element; elsewhere a single name takes the whole value. So `(s: String, ZZ32) => s` gives the string and `(first, ZZ32) => first` gives `"s"` for `("s", 3)`. Two `_` names in one pattern still stop, 'Redefinition of Var/value _' (row 1164). Source: `interpreter/evaluator/Evaluator.java`, `forTypecase`, `bindByPosition`, `bindNested`. Tests: `tests/TypecaseTypeOnlyElementWalk.fss`, `tests/TypecaseTupleArmMixedBinderWalk.fss`. Detail: `compile-ladder/rung-walk-evaluator-small-defects/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-11-30 06:44Z · added · from `explorations/compile-ladder/rung-walk-evaluator-small-defects/REPORT.md`, "What changed and why" · by climb batch 37b gather: rung W, rows 1068 and 1065 (cites [S12])

Report sections that the entry cites: [S12] `compile-ladder/rung-walk-evaluator-small-defects/REPORT.md`, "What changed and why".

## F-418, added

- Size: at the base none; at the landing 639 characters; now 639 characters, over 600.
- Section now: "Execution model".

Now:

- F-418 **Under walk a spawned thread that completes abruptly defers its exception.** Its `ready` answers `true`, its `wait` returns, and its `val` throws the exception, as `Specification/basic/evaluation/parallelism.tex`, "Threads and Parallelism", gives: `SpawnTask.compute` keeps the body's exception and marks the result ready, and `result()` throws it (`interpreter/evaluator/tasks/SpawnTask.java`). The compiled path gives a spawned thread no methods (row 82). Test: `tests/SpawnAbruptCompletionWalk.fss`, which ends at one thread and at four. Detail: `compile-ladder/rung-walk-load-coercion-spawn/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-11-30 06:47Z · added · from `explorations/compile-ladder/rung-walk-load-coercion-spawn/REPORT.md`, "What changed and why" · by climb batch 37b gather: rung L, row 938 (cites [S18])

Report sections that the entry cites: [S30] `Specification/basic/evaluation/parallelism.tex`, "Threads and Parallelism"; [S18] `compile-ladder/rung-walk-load-coercion-spawn/REPORT.md`, "What changed and why".

## F-419, added

- Size: at the base none; at the landing 684 characters; now 684 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-419 **Walk refuses a cyclic type hierarchy at load.** Two traits that extend each other, two generic traits that extend each other's instances, or a trait that extends its own instance stop at load with the compiled checker's message, 'Cyclic type hierarchy: Type X transitively extends itself.', once an instance's supertypes are computed (`interpreter/evaluator/types/FTraitOrObject.java`, `visitTrait`); a generic pair that no object instantiates still loads. Tests: `tests/CyclicTraitHierarchyWalk.fss`, `CyclicGenericTraitHierarchyWalk.fss`, `CyclicSelfInstanceTraitHierarchyWalk.fss`. Detail: `compile-ladder/rung-walk-load-coercion-spawn/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-11-30 06:47Z · added · from `explorations/compile-ladder/rung-walk-load-coercion-spawn/REPORT.md`, "What changed and why" · by climb batch 37b gather: rung L, row 372 (cites [S18])

Report sections that the entry cites: [S18] `compile-ladder/rung-walk-load-coercion-spawn/REPORT.md`, "What changed and why".

## F-420, added

- Size: at the base none; at the landing 1162 characters; now 1162 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-420 **A character past U+FFFF is one code point on both paths.** The parser reads it written as itself, alone or followed by its code, and reads the short names that begin with two hexadecimal digits, as `'BETA'`, before a hexadecimal code; `Char`'s `asString`, `||` of a string and such a `Char`, and a `Writer`'s `write` of it give the whole character at every valid code point, under walk and compiled, and at an invalid code point each keeps one 16-bit unit. Strings still index by 16-bit units (row 912), and a reader still splits such a character (row 931). Source: `parser/Literal.rats`, `CharLiteralContent` and `SupplementaryCharacter`; `nodes_util/ExprFactory.java`, `makeCharLiteralExpr`; `nativeHelpers/simpleChar.java`, `simpleConcatenate.java`, `fileOps.java`; `interpreter/evaluator/values/FChar.java`. Tests: `tests/CharLiteralSupplementary.fss`, `tests/CharLiteralShortName.fss`, `tests/CharAsStringSupplementaryWalk.fss`, `tests/ConcatenateCharSupplementaryWalk.fss`, `tests/WriterCharSupplementaryWalk.fss` and their compiled twins in `compiler_tests/`. Detail: `compile-ladder/rung-characters-past-ffff/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-11-30 06:48Z · added · from `explorations/compile-ladder/rung-characters-past-ffff/REPORT.md`, "What changed and why" · by climb batch 37b gather: rung U, rows 925, 924, 872, 915 and 927 (cites [S9])

Report sections that the entry cites: [S9] `compile-ladder/rung-characters-past-ffff/REPORT.md`, "What changed and why".

## F-421, added

- Size: at the base none; at the landing 1444 characters; now 1444 characters, over 600.
- Section now: "The library's arrays and algebra".

Now:

- F-421 **The one library's comparisons, integer pairs and `Maybe` follow the specification: `CMP` agrees with `<`, `LEXICO` follows its table at `Unordered`, `Integral` has `DIVREM` and `DIVMOD`, `Maybe` has `isNothing`.** `LessThan`'s and `GreaterThan`'s `CMP` against another total comparison answer themselves, a total comparison `LEXICO Unordered` is its left argument and `EqualTo`'s the right. `DIVREM` is `(self DIV b, self REM b)`; `DIVMOD` is the floor quotient with `self MOD b`, computed as the truncating quotient stepped down by one where `MOD` and `REM` differ, so it raises `IntegerOverflow` only where the pair does not fit, as `ZZ32`'s least value `DIVMOD -1`; both throw `DivisionByZero` at a zero divisor, as `DIV` does. `isNothing` is `NOT self.holds`. The prelude declares neither pair (P-37). Source: `Library/FortressLibrary.fss`, `Integral`, `LessThan`, `GreaterThan`, `Maybe`; `Specification/advanced-lib/comparison.tex`, "Top-level Total Comparison Values"; `Specification/basic/operators/opr-overview.tex`, "Multiplication, Division, Modulo, and Remainder Operators". Tests: `tests/ExclusionRemainderRungH.fss`, `tests/LexicoUnorderedWalk.fss`, `tests/DivRemDivModWalk.fss`, `tests/MaybeIsNothingWalk.fss`. Detail: `compile-ladder/rung-library-numbers-comparisons/REPORT.md`, "What changed and why, row by row"; for `DIVMOD`'s body, `compile-ladder/rung-library-numbers-comparisons/SKEPTIC.md`, "Findings and fixes".

History blocks of the range:

- Written by the gather: 2026-11-30 06:48Z · added · from `explorations/compile-ladder/rung-library-numbers-comparisons/REPORT.md`, "What changed and why, row by row" · by climb batch 37b gather: rung N, rows 881, 456, 457 and 332; DIVMOD's body as its skeptic's fix 933c2d5238 left it (cites [S31])

Report sections that the entry cites: [S32] `Specification/advanced-lib/comparison.tex`, "Top-level Total Comparison Values"; [S33] `Specification/basic/operators/opr-overview.tex`, "Multiplication, Division, Modulo, and Remainder Operators"; [S31] `compile-ladder/rung-library-numbers-comparisons/REPORT.md`, "What changed and why, row by row"; [S34] `compile-ladder/rung-library-numbers-comparisons/SKEPTIC.md`, "Findings and fixes".

# The cited sections

Each cut at 2500 bytes. Print one whole with the query under its heading, from the worktree.

## [S1] .claude/skills/coordinator/references/batch.md, "The checker count and the distance"

`facts-extract.sh 'doc:.claude/skills/coordinator/references/batch.md#The checker count and the distance'`

.claude/skills/coordinator/references/batch.md:58-65, 711 bytes.

~~~~
## The checker count and the distance

Until the switch-over lands, the gate of every batch reports the checker count and the distance. Neither turns the gate red.

- If a rung's test is the checker count or the distance, it takes the last landed gate's tables as its starting values.
- If every file that a rung changes lies outside what the two measures read, the rung runs neither and lists those files (`STAGE_BLIND`). Its skeptic checks the list against the branch's diff.
- The review after the batch ties every new or risen row of the count's table to a named rung edit.
- The post-batch review lists each line of the team's tests that a rung rewrote to keep its checked value, with its before and after.
~~~~

## [S2] explorations/compile-ladder/rung-library-defects/REPORT.md, "Summary"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-defects/REPORT.md#Summary'`

explorations/compile-ladder/rung-library-defects/REPORT.md:11-24, 2704 bytes, cut at 2500.

~~~~
## Summary

I repaired the five api defects in Library/{RangeInternals,FortressLibrary,List}.fsi. The count stage reads 93 before and 103 after on this branch, not the record's 102. The difference is one decision, flagged for Pavol.
Defect 5 (QQ): I wrote comprises { AnyIntegral, ... }, not the record's comprises { AnyIntegral }. The component's QQ also comprises the private Ratio (FortressLibrary.fss:524, :599), and Specification/basic/components/source-code.tex:386-392 says an api clause may leave out a component-private type only by writing '...'.
The record's form moves the error rather than removing it. A probe of that shape is refused in the component (the private type is "not eligible to extend it"), and the export check (ExportChecker.scala:720-735) also rejects the mismatched lists.
The one error my clause keeps is a checker defect: TypeHierarchyChecker.scala:209-212 refuses any api trait that extends a trait whose comprises clause has '...', even one the clause lists. The team's own Compiled3.q has the same shape and gets the same refusal.
That defect now has a gated expected-failure test, compiler_tests/XXXComprisesEllipsisListed. It went red under a deliberate local checker fix and back to expected failure after the revert.
With that checker fix in place the stage reads 102, the record's number. Under rung P's placement, rebuilt from the triage's committed patches, my library reads 24 where the record's text reads 23. Condition.map's unmasked error is gone either way.
The manifest must declare expectedCheckerCount 103 for L, and the merged expectation with P becomes 24 (FortressLibrary row 6).
Nothing broke that I could measure. Thirteen interpreter programs are byte-identical before and after, apart from two timing lines. Across the nine compiled programs that import List and the eighteen microGPT components, phases and first errors are unchanged.
Precondition failure: neither my worktree nor my branch existed at launch. I created only mine, by remote-container.md:96-110, and pushed it.
The harness refused REPORT.md and record.md. Their content is in this result, and the RECORD items in notDone are ready for the coordinator to fold.

[Correction at the landing, the skeptic's correction 2: the expected-failure test `compiler_tests/XXXComprisesEllipsisListed` named above did not land. The team's `XXX3q.test` and `XXX10p.test` have the same shape and go red under the same listed-type fix, so they are row 354's gated home 2 (`probes/skeptic/junit-
~~~~

## [S3] explorations/compile-ladder/rung-static-numerals/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-static-numerals/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-static-numerals/REPORT.md:11-66, 13554 bytes, cut at 2500.

~~~~
## 1. What changed and why

The rung's commits, on `wip/rung-static-numerals` from `b5b0f82c13`:

| commit | what |
|---|---|
| 8ec860f0b7 | the probe's patch, as applied (`git apply`, one whitespace warning, 90 paths, unchanged) |
| 9f33376ad4 | the prelude's `NN64` numeral coercion reads `v` as unsigned 64 bits (a file of the patch) |
| c4c9deb6bb | the fold's evaluator, `compiler/codegen/NumeralCoercionFold.java`, and its unit test |
| b35cf99c6c | the code generator's numeral places: the library's types by their own coercion, folded; one method per numeral coercion; the minus with the coercion; the static initializer's fill on demand (a file of the patch) |
| dfe04ba962 | `CoercionDesugarer.foldsTo` for folded constants only; the rung's compiled and library tests |
| 063495022b | `NumeralStaticDesignCompiled`'s `Written` coercion binds its operands first, row 971's workaround (a file of the patch) |
| 1484bf7dc9 | walk converts a folded constant at a library type from its exact value (`Numerals.java`, a file of the patch); two walk guards |
| 9af764850d | fork A8: the compiled path's `IntLiteral` and `FloatLiteral` classes and names deleted |
| 4c1a8de543 | row 957's second case as an `XXX` run pair |
| dde414aba4 | the unit test sets the compiler's library names before it reads the analyzed prelude |

**Step 1, the probe's build.** `git apply explorations/compile-ladder/plan-30/probes/draft-numerals.patch` applied with one warning, `draft-numerals.patch:432: trailing whitespace.` on `CompilerBuiltin.fsi`'s `trait ZZ` line, which the base has; no hunk failed; 90 paths, `git status --short | wc -l` printing 90. Built by `ant compileAll` and the library order: "BUILD SUCCESSFUL / Total time: 46 seconds", the five jars. Later changes to files of the patch: `CompilerBuiltin.fss` (9f33376ad4, the `NN64` coercion), `CodeGen.java` (b35cf99c6c), `NumeralStaticDesignCompiled.fss` (063495022b, row 971), `Numerals.java` (1484bf7dc9, fork A3); each reason is in its commit and below.

**Step 2, a numeral as written at a library type through the type's own coercion, folded from its body (fork A1).** `CoercionDesugarer.foldsTo` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/CoercionDesugarer.scala:44-60`) retypes only a folded constant at its library type; a numeral as written keeps its call of the type's numeral coercion, generic over its four numbers. The code generator's site rule (`CodeGen.java:7224-7237`, `numeralCoercionSiteDesc`) no longer excludes 
~~~~

## [S4] explorations/compile-ladder/rung-natives-float/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-float/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-natives-float/REPORT.md:15-21, 3035 bytes, cut at 2500.

~~~~
## What changed and why

- `ProjectFortress/src/com/sun/fortress/interpreter/glue/StaticNativeApp.java:51`, `javaFor`: `if (t.equals("RR64") || t.equals("Float")) return double.class;`. A `Float` is walk's run-time `RR64` (`FFloat`); `unbox` reads a Java `double` from any value by `getFloat()` (`:196`), and `box` makes an `FFloat` of a `double` whatever the declared name (`:218`), so the one line is the whole carry, for a parameter and for a result. Twelve of the 30 declare a parameter `Float`; without the line walk refuses the library at load.
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:55-193`, `value object Float`, 30 strings, each the one line after its header, one line for one: `asString` and `asExprString` (`:56`, `:58`, `doubleToString`), `opr |self|` (`:80`, `doubleAbs`), `=`, `<`, `<=`, `>`, `>=` (`:82`, `:86`, `:88`, `:90`, `:92`; `doubleEQ`, `doubleLT`, `doubleLE`, `doubleGT`, `doubleGE`), the unary `-` (`:102`, `doubleNeg`), `+`, `-`, `DOT`, `TIMES`, juxtaposition, `/` (`:104`, `:106`, `:108`, `:110`, `:113`, `:115`; `doubleAdd`, `doubleSub`, `doubleMul` three times, `doubleDiv`), `SQRT` (`:117`, `doubleSQRT`), `^` at a `Float` and at an `RR64` exponent (`:155`, `:159`, `doublePow`), `sin`, `cos`, `tan`, `asin`, `acos`, `atan`, `log`, `exp` (`:165` to `:181`, `doubleSin` to `doubleExp`), `floor`, `ceiling` (`:183`, `:187`), `truncate`, `round` (`:191`, `:193`, `doubleTruncate`, `doubleRound`, at `ZZ64`, fork 11). Each line is the families table's (`families-base.tsv`, 30 of 30 checked by script); the edit's changed lines equal the patch's, 62 of them (`diff` of the two sorted sets prints nothing).
- Left on their glue classes, as the brief gives: `isNaN`, `isInfinite`, `rawBits`, `nextUp`, `nextDown`, `narrow`, `=/=`, `MIN`, `MAX`, the 18 directed roundings, `^` at an `RR32` and at an `AnyIntegral` exponent, `atan2`, `|\self/|` and `|/self\|`: 32. The 33rd `Float$Pow` string of the file, `:329`, is `RR32`'s `^` at a `Float` exponent, not `Float`'s.
- Counted over the library's one-line strings (`git grep -h -o 'builtinPrimitive("com.sun.fortress.nativeHelpers' -- Library ProjectFortress/LibraryBuiltin | wc -l`): 21 on the base, 51 on this tree; the strings under `com.sun.fortress.interpreter`, 392 and 362. By F-32's count of 449 live bindings: 51 name a helper and 398 a glue class, with this rung alone.
- Tests: `ProjectFortress/tests/NativeHelperFamilyFloatWalk.fss` (the walk guard, 146 assertions over the 30 on the worker's head, 22
~~~~

## [S5] explorations/compile-ladder/rung-natives-float-bits/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-float-bits/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-natives-float-bits/REPORT.md:15-23, 4107 bytes, cut at 2500.

~~~~
## What changed and why

- `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleDoubleArith.java:136-246`: 28 public static helpers at the class's end, each one line that returns what its glue class's `f` returns (`ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/Float.java:94-98`, `:136-242`, `:250-254`, `:280-290`, `:394-434`): `doubleIsNaN` and `doubleIsInfinite` (`Double.isNaN`, `Double.isInfinite`), `doubleRawBits` (`Double.doubleToRawLongBits`, a `long`), `doubleNextUp` and `doubleNextDown` (`DirectedRounding.nextUp`, `nextDown`), `doubleToFloat` (`(float) a`, a `float`), `doubleNE` (`a != b`), `doubleMin` and `doubleMax` (`Math.min`, `Math.max`), the ten NaN-free roundings and roots `doubleAddUpNoNaN`, `doubleSubUpNoNaN`, `doubleMulUpNoNaN`, `doubleDivUpNoNaN`, `doubleSqrtUp`, `doubleAddDownNoNaN`, `doubleSubDownNoNaN`, `doubleMulDownNoNaN`, `doubleDivDownNoNaN`, `doubleSqrtDown` (`DirectedRounding.addUpNoNaN` to `sqrtDown`), the eight IEEE ones `doubleAddUp` to `doubleDivDown` (`DirectedRounding.addUp` to `divideDown`), and `doubleFromRawBits` (`Double.longBitsToDouble`). Each is named `double` and its glue class's name, as the sample's `doubleAddUpNoNaN`; `narrow` and `=/=` take the brief's `doubleToFloat` and `doubleNE`, beside `floatToDouble` and `doubleEQ`. `DirectedRounding` is named in full, as the sample does, so that nothing but the class's end changes. Every parameter and result is `double`, `float`, `long` or `boolean`, which the compiler prelude's wrapper maps, and the prelude's library order made its five jars with the new methods in the wrapper.
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:61-153`, `value object Float`, 27 strings, each the one line after its header, one line for one: `isNaN` `:61`, `isInfinite` `:64`, `rawBits` `:67`, `nextUp` `:71`, `nextDown` `:74`, `narrow` `:78`, `=/=` `:84`, `MIN` `:96`, `MAX` `:98`, `PLUS_UP` to `SQRT_DOWN` `:119` to `:137`, `IEEE_PLUS_UP` to `IEEE_SLASH_DOWN` `:139` to `:153`.
- `Library/FortressLibrary.fss:4535`: `fromRawBits`'s string, `doubleFromRawBits`.
- Left on glue classes, as the brief gives: `Float`'s `^` at an `RR32` and at an `AnyIntegral` exponent, `atan2`, `|\self/|` and `|/self\|` (`FortressBuiltin.fss:157`, `:163`, `:177`, `:185`, `:189`), item 331; `:329` is `RR32`'s `^`, rung P's.
- Counted (`git grep -h -o 'builtinPrimitive("com.sun.fortress.nativeHelpers' <rev> -- Library ProjectFortress/LibraryBuiltin | wc -l`): 173 at `97a416b18`, 201 at `c0b8dc0ed`
~~~~

## [S6] explorations/compile-ladder/rung-number-objects/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-number-objects/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-number-objects/REPORT.md:15-75, 10096 bytes, cut at 2500.

~~~~
## What changed and why

P-178 asks that each built-in number type be one `value object` under its own name, as `NN32` and `RR32` already are, and that walk's native objects `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` go. The one library had the pattern `trait ZZ32 ... excludes {...} comprises { Int }` with `value object Int extends ZZ32` in `FortressBuiltin`; a program could not name the object as a type to good effect, but it could extend the trait (row 551), and the trait's 56 bodies through `asFloat(self)` ran only under `asif RR64`.

### The library's text, by file (`git diff --numstat -M 647163a9c4 HEAD`)

| File | Added | Deleted | What |
|---|---|---|---|
| `Library/FortressLibrary.fss` | 164 | 80 | five `trait X ... excludes ... comprises { O }` become `value object X ...`; each takes its object's members |
| `Library/FortressLibrary.fsi` | 11 | 21 | the five headers; `abstract` off the five `asFloat` |
| `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss` | 1 | 186 | the five objects deleted; `RR32`'s `opr ^(self, b:Float)` names `RR64` (`:191`) |
| `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi` | 1 | 15 | the five objects' declarations deleted; `RR32`'s `^` at `RR64` (`:107`) |
| `Library/ReflectiveQuickCheck.fss` | 4 | 4 | the comment of `adaptType`: its example `Float` below `RR64` becomes `FlatString` below `String` |

The members each type took from its object (the merge was made by a script that matched members by name and parameter types, the object's `Float` read as `RR64`):

- `ZZ32` (`Library/FortressLibrary.fss:846`) from `Int`: the getters `asString` and `asExprString` (`simpleIntArith.intToString`), placed after `one`, since an object's getters stand before its methods; the body of `asFloat` (`intToDouble`) in place of the trait's abstract declaration.
- `ZZ64` (`:951`) from `Long`: `asString`, `asExprString` (`longToString`), `asFloat` (`longToDouble`).
- `ZZ` (`:1170`) from `BigNum`: `asString`, `asExprString` (`simpleArbitraryPrecisionArith.toString`), `asFloat` (`toDouble`).
- `NN64` (`:1063`) from `UnsignedLong`: the getters `zero` and `one`, which the trait lacked, and `asString`, `asExprString` (`unsignedLongToString`), before the trait's first getter; `asFloat` (`unsignedLongToDouble`).
- `RR64` (`:384`) from `Float`, 61 bindings: the getters `asString` and `asExprString` (new, after `one`); the bodies of the getters `isNaN`, `isInfinite`, `rawBits`, `signBit`, `nextUp`, `nextDown`; `asFloat(self) = self`; `nar
~~~~

## [S7] explorations/compile-ladder/rung-natives-integers/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-integers/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-natives-integers/REPORT.md:11-26, 3902 bytes, cut at 2500.

~~~~
## What changed and why

P-58 has each native binding's string name a static helper of `nativeHelpers/`, step by step, checked by the compiled checker from the step that moves it; F-299 has walk load such a string beside its glue classes and raise a helper's `DivisionByZero` or `IntegerOverflow` as the library's own. This rung moves the next 36, in `Library/FortressLibrary.fss` only, one string per binding, the planner's `explorations/compile-ladder/plan-24/probes/rung-Z.patch` taken as it is (`git apply` on the base, 36 lines changed for 36):

- trait `ZZ64` (`:831-905`), 20: `=` and `<` on `simpleLongArith.longEQ` and `longLT`; the prefix `-` and `DOTMINUS` on `longOverflowingNeg` and `longWrappingNeg`; `+`, `DOTPLUS`, the infix `-` and `DOTMINUS` on `longOverflowingAdd`, `longWrappingAdd`, `longOverflowingSub` and `longWrappingSub`; `DOT`, `TIMES` and juxtaposition on `longOverflowingMul`, `DOTTIMES` on `longWrappingMul`; `DIV` on `longOverflowingDiv`; `BITAND`, `BITOR`, `BITXOR` and `BITNOT` on `longBitAnd`, `longBitOr`, `longBitXor` and `longBitNot`; `narrow` on `simpleIntArith.longWrappingToInt`; `unsigned` on `simpleUnsignedLongArith.makeNN64FromZZ64WithSpecialCompilerHackForNN64ResultType`; `big` on `simpleArbitraryPrecisionArith.makeZZfromZZ64`.
- trait `ZZ` (`:1007-1076`), 16, all of `simpleArbitraryPrecisionArith`: `=` on `eq`; the prefix `-` and `DOTMINUS` on `neg`; `+` and `DOTPLUS` on `add`; the infix `-` and `DOTMINUS` on `sub`; `DOT`, juxtaposition, `TIMES` and `DOTTIMES` on `mul`; `DIV` on `div`; `BITAND`, `BITOR`, `BITXOR` and `BITNOT` on `and`, `oor`, `xor` and `not`.

28 helpers in all. Left on their glue classes, as the brief has them: `ZZ64`'s `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE` (rung K), `LSHIFT`, `RSHIFT`, `^` and `partitionL` (`:873-899`); `ZZ`'s `cmp`, `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE`, `LSHIFT`, `RSHIFT`, `shift`, `^`, `narrow` and `widen` (`:1020-1084`). None of the 36 is left on its glue class.

`longOverflowingDiv` raises `fortress.CompilerBuiltin$DivisionByZero` at a zero divisor (`ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleLongArith.java:78-82`), and so does `div` (`simpleArbitraryPrecisionArith.java:42-45`); walk's loader raises that as the library's `DivisionByZero` (`ProjectFortress/src/com/sun/fortress/interpreter/glue/StaticNativeApp.java:186-192`). So `ZZ64`'s and `ZZ`'s `DIV` by zero now throw `DivisionByZero`, which a `catch` sees, as the specification says. The glue classes they replace divide with
~~~~

## [S8] explorations/compile-ladder/rung-natives-remainders/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-remainders/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-natives-remainders/REPORT.md:11-29, 3699 bytes, cut at 2500.

~~~~
## What changed and why

Rows 336 and 848: under walk, the ten bindings of `REM` and `MOD` on the five integer types named glue classes that divide with no zero test (`interpreter/glue/prim/Int.java:130-134`, `:158-162`; `Long.java:144-148`, `:170-174`; `NN32.java:137-141`, `:164-169`; `UnsignedLong.java:138-142`, `:164-169`; `BigNum.java:164-168`, `:200-208`), so a zero divisor ended the run with a Java `ArithmeticException`, which walk makes a `ProgramError` that no `catch` takes (F-24). P-58 has each binding name a static helper of `nativeHelpers/`, which both paths call; a helper's raise of `fortress.CompilerBuiltin$DivisionByZero` reaches a Fortress `catch` as the library's `DivisionByZero` (F-24), as `DIV` on the same five types already does (F-306, F-308).

The change is the planner's `explorations/compile-ladder/plan-25/probes/rung-R.patch`, applied with `git apply`, its five source comments rewritten (decision 1):

- Ten helpers, each pair right after its class's overflowing division helper (fork 2), each raising `fortress.CompilerBuiltin$DivisionByZero` at a zero divisor and computing every other value as the glue class it replaces (fork 4):
  - `simpleIntArith.intRem` (`a % b`) and `intMod` (`Math.floorMod`), `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleIntArith.java:84-94`;
  - `simpleLongArith.longRem` and `longMod`, the same at `long`, `simpleLongArith.java:84-94`;
  - `simpleUnsignedIntArith.unsignedIntRem` and `unsignedIntMod`, both `Integer.remainderUnsigned`, `simpleUnsignedIntArith.java:67-76`;
  - `simpleUnsignedLongArith.unsignedLongRem` and `unsignedLongMod`, both `Long.remainderUnsigned`, `simpleUnsignedLongArith.java:80-89`;
  - `simpleArbitraryPrecisionArith.rem` (`BigInteger.remainder`) and `mod` (`BigInteger.mod`, negated through the divisor's absolute value where the divisor is negative, as `BigNum$Mod`), `simpleArbitraryPrecisionArith.java:47-58`.
- Ten strings moved, each one line: trait `ZZ32`'s `REM` and `MOD` (`Library/FortressLibrary.fss:781`, `:783`) to `simpleIntArith.intRem` and `intMod`; trait `ZZ64`'s (`:874`, `:876`) to `simpleLongArith.longRem` and `longMod`; trait `NN64`'s (`:957`, `:959`) to `simpleUnsignedLongArith.unsignedLongRem` and `unsignedLongMod`, through the `NN64` transfers (F-308); trait `ZZ`'s (`:1054`, `:1056`) to `simpleArbitraryPrecisionArith.rem` and `mod`; value object `NN32`'s (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:441`, `:443`) to `simpleUnsignedIntArith.unsignedIntRem
~~~~

## [S9] explorations/compile-ladder/rung-characters-past-ffff/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-characters-past-ffff/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-characters-past-ffff/REPORT.md:11-26, 3433 bytes, cut at 2500.

~~~~
## What changed and why

Six rows, one commit each, in the section's order, each test seen failing through the harness on the base's code before its fix was built, and passing after.

| row | commit | fix, by file and member | test (walk; compiled) |
|---|---|---|---|
| 925 | ca495f18a4 | `parser/Literal.rats`, `CharLiteralContent`: `UnicodeCharLiteralContent` moved from the second choice to after the last name (`:446`), so `UnicodeHexChar`'s `ErrorProduction2` no longer commits on the two hexadecimal digits that eleven names begin with | `tests/CharLiteralShortName.fss` (promoted from `XXXCharLiteralShortName`); `compiler_tests/CharLiteralSupplementaryCompiled` (its last two asserts) |
| 924 | dce46e7861 | `parser/Literal.rats`, `CharLiteralContent`: a redundant choice and a single-character choice over the new `SupplementaryCharacter` (a high and a low surrogate, `:459-461`), the redundant check against `a1.codePointAt(0)` (`:447-448`), and the error production taking a pair too (`:451`); `nodes_util/ExprFactory.java`, `makeCharLiteralExpr(Span, String)`: a text of one code point reads by `codePointAt(0)`, and the 'character, space, code' form by its first code point (`:694-707`) | `tests/CharLiteralSupplementary.fss` (promoted from `XXXCharLiteralSupplementary`); `compiler_tests/CharLiteralSupplementaryCompiled` |
| 872 | d68f4aa0c3 | `nativeHelpers/simpleChar.java`, `charToString`, and `interpreter/evaluator/values/FChar.java`, `getString`: `new String(Character.toChars(x))` where `Character.isValidCodePoint(x)`, else today's `(char)` form | `tests/CharAsStringSupplementaryWalk.fss` (rewritten); `compiler_tests/CharAsStringSupplementaryCompiled` |
| 915 | df6454ddaa | `nativeHelpers/simpleConcatenate.java`, `nativeConcatenateChar`: guarded as row 872's | `tests/ConcatenateCharSupplementaryWalk.fss` (new); `compiler_tests/ConcatenateCharSupplementaryCompiled` |
| 927 | a077e1ae5c | `nativeHelpers/fileOps.java`, `jbwWriteChar`: `w.write(new String(Character.toChars(c)))` through `FortressBufferedWriter.write(String)`, guarded as row 872's, else `w.write(c)` | `tests/WriterCharSupplementaryWalk.fss` (promoted from `XXXWriterCharSupplementaryWalk`); `compiler_tests/WriterCharSupplementaryCompiled` |
| 887 | a0c67c8125 | `nativeHelpers/simpleArbitraryPrecisionArith.java`, `choose`: returns `BigInteger.ZERO` where `k < 0`, or `n >= 0` and `k > n`, before the loop; the comment above it now says so (`:174-178`) | `tests/ChooseZZOutOfRangeWalk.fss` (promoted fr
~~~~

## [S10] explorations/compile-ladder/rung-natives-divisors/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-divisors/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-natives-divisors/REPORT.md:14-31, 2989 bytes, cut at 2500.

~~~~
## 1. What changed and why

P-58 has each binding name a static helper that both paths call; P-70 and P-73 give the values: `GCD` and `LCM` nonnegative, `IntegerOverflow` where a result does not fit its fixed width. Climb batch 25's fork 7 has each new helper compute as its glue class does. The commit `dcc1ee79b` moves the 18 strings and adds the 18 helpers:

| owner | binding | string at | helper |
|---|---|---|---|
| trait `ZZ32` | `GCD`, `LCM`, `partitionL` | `Library/FortressLibrary.fss:785`, `:787`, `:808` | `simpleIntArith.intGcd`, `intLcm`, `intPartition` (`simpleIntArith.java:417-434`) |
| trait `ZZ64` | `GCD`, `LCM`, `partitionL` | `:878`, `:880`, `:899` | `simpleLongArith.longGcd`, `longLcm`, `longPartition` (`simpleLongArith.java:355-378`) |
| trait `NN64` | `GCD`, `LCM`, `CHOOSE`, `partitionL` | `:961`, `:963`, `:965`, `:982` | `simpleUnsignedLongArith.unsignedLongGcd`, `unsignedLongLcm`, `unsignedLongOverflowingChoose`, `unsignedLongPartition` (`simpleUnsignedLongArith.java:233-266`) |
| trait `ZZ` | `cmp`, `GCD`, `LCM`, `CHOOSE` | `:1021`, `:1058`, `:1060`, `:1062` | `simpleArbitraryPrecisionArith.cmp`, `gcd`, `lcm`, `choose` (`simpleArbitraryPrecisionArith.java:132-163`) |
| top level | `nanoTime` | `:4522` | `simpleLongArith.longNanoTime` (`simpleLongArith.java:380-382`) |
| value object `NN32` | `GCD`, `LCM`, `partitionL` | `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:445`, `:447`, `:468` | `simpleUnsignedIntArith.unsignedIntGcd`, `unsignedIntLcm`, `unsignedIntPartition` (`simpleUnsignedIntArith.java:235-251`) |

Each helper's Java types carry the declared types (`int` for `ZZ32` and `NN32`, `long` for `ZZ64` and `NN64`, `BigInteger` for `ZZ`), `self` first; the `NN32` and `NN64` positions reach the helpers through the rewrite's transfers (F-308). Each raises `fortress.CompilerBuiltin$IntegerOverflow` where its glue class raises `IntegerOverflow`, which walk raises as the library's own (F-299). The glue computations they follow: `Int.java:136-150`, `:214-218`, `:308-358`; `Long.java:150-162`, `:226-230`, `:274-279`; `NN32.java:143-156`, `:221-225`; `UnsignedLong.java:144-162`, `:221-225`, `:263-324`; `BigNum.java:170-198`, `:268-272`, `:326-345` (all under `ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/`). No glue class is edited, and none of the 18 is left on one.

No helper keeps state between calls: each works in its locals, and the two `CHOOSE` helpers loop over local accumulators; neither has a scratch array (`simp
~~~~

## [S11] explorations/compile-ladder/rung-as-rr64-getter/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-as-rr64-getter/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-as-rr64-getter/REPORT.md:11-57, 6372 bytes, cut at 2500.

~~~~
## What changed and why

P-165: "`ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR32` and `RR64` each declare the getter `asRR64`, so the written conversion into `RR64` is `x.asRR64` at every concrete type". F-324 records the departure that this rung closes: "It builds P-160's second step and P-165, but for P-165's name: the types declare `asFloat`, not the getter `asRR64` (no row)."

The declarations, as written (commit 70c02a126a):

- `Library/FortressLibrary.fsi`: `getter asRR64(): RR64` in `RR64` (`:321`), `ZZ32` (`:585`), `ZZ64` (`:657`), `NN64` (`:521`), `ZZ` (`:727`), each under its doc comment "The value as a float, the explicit conversion into %RR64%."; `abstract getter asRR64(): RR64` in `trait QQ` (`:412`).
- `Library/FortressLibrary.fss`: `RR64`'s `getter asRR64(): RR64 = self` (`:422`); `QQ`'s abstract `getter asRR64(): RR64` (`:642`); `Ratio`'s `getter asRR64(): RR64 = num.asRR64 / den.asRR64` (`:727`), below the team's note on large numerators; `ZZ32`'s (`:862`), `ZZ64`'s (`:971`), `NN64`'s (`:1085`) and `ZZ`'s (`:1193`) on their natives `intToDouble`, `longToDouble`, `unsignedLongToDouble` and `toDouble`, unchanged.
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:65` (`RR32`), `:131` (`NN32`); `.fss:103` and `:280`, on `floatToDouble` and `unsignedIntToDouble`.

`asFloat` goes with no alias (fork F1).

Every use rewritten, by file:

- `Library/FortressLibrary.fss`: `RR64`'s two coercions, `coerce(x: ZZ32) = x.asRR64`, `coerce(x: RR32) = x.asRR64` (`:386-387`, beside rung N's numeral coercions at `:388-389`); `RR64`'s `^` at an `AnyIntegral` exponent, `self^(c.asRR64)` five times (`:514-518`); the vector norm at seven element types, `SQRT squaredNorm(me).asRR64` (`:2893-2899`); `strToFloat`'s quotient, `(...).asRR64` (`:4866`).
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:193`: `RR32`'s `^`, `narrow((self.asRR64)^b)`.
- `Library/QuickCheck.fss:371`: `(genZZ64.generate(c).asRR64) (x / ... + y / ...)`, parenthesised so that the juxtaposition that follows is not read as an argument list of the getter.
- `Library/Random.fss:203`: `|\ 9007199254740992.0 (* 2^53 *) __systemRandom() /|` (the deviation above: 2^53 is an `RR64` exactly, so the value is the same).
- `Library/String.fss:529`: `narrow(ssizeField.asRR64 / numFlatField.asRR64)`.
- `Library/Timing.fss:30-32`: `duration.asRR64` three times.
- 32 test files under `ProjectFortress/tests/` (list below), the 18 demos above and `ProjectFortress/one_library_tests/OneLibraryDot.fss:9`
~~~~

## [S12] explorations/compile-ladder/rung-walk-evaluator-small-defects/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-evaluator-small-defects/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-walk-evaluator-small-defects/REPORT.md:11-21, 3995 bytes, cut at 2500.

~~~~
## What changed and why

Each row has its own commit on `wip/rung-walk-evaluator-small-defects`, in the section's order.

1. **Row 1006** (`a66192a107`). `Evaluator.forOpExpr`'s postfix case refused an operand that is an exponentiation, 'Syntax Error: an exponentiation should not be immediately followed by a non-expression element.' The branch, the comment sentence that read the specification as refusing `a^b!`, and the helper `isExponentiation` that only it called are deleted (`Evaluator.java:954-969` now). `juxtameaning.tex:150-151` makes a static error only of an exponentiation followed by a subscripting or an exponentiation; its refusal stays (`Evaluator.java:1249`). The other refusal that the section keeps (`:1255-1259`) is not of that rule: it refuses a math primary that ends in an exponentiation where a postfix operator follows, so `a[1]^2!` stays refused, 'an exponentiation should not be immediately followed by a postfix operator.' (skeptic's correction; row 1163, `tests/XXXPostfixAfterSubscriptPower.fss`). The deleted helper also answered true for a postfix application, so `x!!` is no longer refused either; the specification does not refuse it. Test: `PostfixAfterExponentiation` (promoted from `XXXPostfixAfterExponentiation`), `n^2!` is 1009 and `n^T!` 1103, the compiled path's values in row 1006.
2. **Rows 1068 and 1065** (`9b5488b4e0`). `forTypecase` paired a pattern's collected names with the elements from the first, and bound a single name to the whole value. Now, where the clause has no name, its pattern is a tuple (no type name, more than one binding: `isTuplePattern`, `Evaluator.java:1485-1488`) and the value an `FTuple`, `bindByPosition` (`:1492-1509`) binds each plain pattern's name to the element at its position, binds no name for a type pattern, and binds a nested pattern inside its element (`bindNested`, `:1511-1517`). A pattern that is no tuple keeps today's binding of a single name to the whole value. Tests: `TypecaseTypeOnlyElementWalk` (promoted from `XXXTypecaseTypeOnlyElementWalk`); `TypecaseTupleArmMixedBinderWalk`, whose first assert now asserts the element. Row 1064, whether an undeclared name in a tuple arm is a binder, is not settled by this: the test keeps today's reading of that form.
3. **Rows 1022 and 1024** (`836dba2d5e`). `LHSEvaluator.forLValue` stored the array that `libraryArray` builds with `putValue`. It now refuses it where `!outerType.typeMatch(theArray)`, with `forVarDecl4`'s message (`LHSEvaluator.java:206-215
~~~~

## [S13] explorations/compile-ladder/rung-partial-assumption/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-partial-assumption/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-partial-assumption/REPORT.md:11-32, 4220 bytes, cut at 2500.

~~~~
## What changed and why

A type assumption `e asif T` gives the call around it the static and the dynamic type `T` at `e` (`type-annotation.tex:45-48`). Walk does so by wrapping only the assumed value (`Evaluator.java:109-116`), so the other arguments dispatch on their own run-time types. The code generator compiled an assumption at a receiver and at a call whose every dispatched argument is one; at some arguments and not all it threw `ASSUMPTION_PARTIAL_CALL` (base `CodeGen.java:7290`), and the one library's `String` has that form twice (`Library/String.fss:67`, `:69`).

Now, for a call of an overloaded function or operator of the component whose resolved declaration has a dispatch method (`CodeGen.java:7300-7303`, in `assumedArgumentsCall`), `partiallyAssumedCall` (`CodeGen.java:7313-7366`) does fork P1:

1. It rebuilds the component's overload set of the name at the call's number of arguments and splits it as the component's start does (`topLevelOverloadSet`, `CodeGen.java:7368-7379`), and finds the member whose JVM signature is the resolved one's (`OverloadSet.memberWithSignature`, `OverloadSet.java:2284-2289`).
2. The declarations the call can reach (`OverloadSet.membersUnderAssumptions`, `OverloadSet.java:2300-2333`): the members at or below the resolved declaration (`membersAtOrBelow`, `:2291-2298`) whose parameter at each assumed position takes the assumed type (`TypeAnalyzer.lteq`), and whose parameter at each other position the argument's static type does not exclude (`TypeAnalyzer.definitelyExcludes`), the resolved one always among them. The resolved declaration is applicable at every run of the call, so the most specific applicable declaration of a run is at or below it (`overloading.tex:309-311`, with the overloading rules' guarantee of a most specific one): no member outside this part can be chosen.
3. What is emitted (`CodeGen.java:7345-7365`): one reached, the static call of its body, `NamingCzar.mangleAwayFromOverload(name)` at the resolved signature, as the call whose every argument is an assumption does; every member of the resolved declaration's dispatch method reached, a call of that dispatch method; else a dispatch method among the reached members alone, which `OverloadSet.generateDispatchAmong` (`OverloadSet.java:2333-2351`) writes with the set's own machinery (`makeSubset`, `splitInternal`, `generateAnOverloadDefinitionInner`), into a class of its own named `<component>$asif@<span>` with an ordinal on a repeat, as a function express
~~~~

## [S14] explorations/compile-ladder/rung-natives-shift-power/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-shift-power/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-natives-shift-power/REPORT.md:9-43, 5927 bytes, cut at 2500.

~~~~
## What changed and why

Each of the 16 declarations keeps its public header over `AnyIntegral` and its api line, converts its count or exponent in Fortress, and calls a public bare `builtinPrimitive` binding at the narrow header, which the api now declares beside it (P-162, the public spelling, fork I1). No stage refused a pair, so no bare half takes the private spelling. Commits: `c17db57e0` (the two tests), `e46dd6f40` (the edit), `baa3a18fb` (`ZZ`'s left shift onto the existing `shiftLeft`, finding 4 of `record.md`).

The bindings, each with its narrow header and its helper's Java signature:

| type | declaration over `AnyIntegral` | bare binding | helper | new? |
|---|---|---|---|---|
| `ZZ32` | `LSHIFT` (`FortressLibrary.fss:847`) | `opr LSHIFT(self,b:ZZ32):ZZ32` (`:845`) | `simpleIntArith.intBitLeftShift(int,int):int` (`simpleIntArith.java:369`) | existing |
| `ZZ32` | `RSHIFT` (`:850`) | `opr RSHIFT(self,b:ZZ32):ZZ32` (`:848`) | `simpleIntArith.intBitRightShift(int,int):int` (`:374`) | existing |
| `ZZ32` | `^` (`:855`) | `opr ^(self, b:ZZ32):ZZ32` (`:853`) | `simpleIntArith.intPower(int,int):int` (`:450`) | new |
| `ZZ64` | `LSHIFT` (`:943`) | `opr LSHIFT(self,b:ZZ64):ZZ64` (`:941`) | `simpleLongArith.longBitLeftShift(long,long):long` (`simpleLongArith.java:343`) | existing |
| `ZZ64` | `RSHIFT` (`:946`) | `opr RSHIFT(self,b:ZZ64):ZZ64` (`:944`) | `simpleLongArith.longBitRightShift(long,long):long` (`:348`) | existing |
| `ZZ64` | `^` (`:951`) | `opr ^(self, b:ZZ32):ZZ64` (`:949`) | `simpleLongArith.longPower(long,int):long` (`:403`) | new |
| `NN64` | `LSHIFT` (`:1029`) | `opr LSHIFT(self,b:ZZ64):NN64` (`:1027`) | `simpleUnsignedLongArith.unsignedLongBitLeftShift(long,long):long` (`simpleUnsignedLongArith.java:288`) | new |
| `NN64` | `RSHIFT` (`:1032`) | `opr RSHIFT(self,b:ZZ64):NN64` (`:1030`) | `simpleUnsignedLongArith.unsignedLongBitRightShift(long,long):long` (`:293`) | new |
| `NN64` | `^` (`:1037`) | `opr ^(self, b:ZZ32):NN64` (`:1035`) | `simpleUnsignedLongArith.unsignedLongPower(long,int):long` (`:300`) | new |
| `ZZ` | `LSHIFT` (`:1129`) | `opr LSHIFT(self, b:ZZ32): ZZ` (`:1127`) | `simpleArbitraryPrecisionArith.shiftLeft(BigInteger,int):BigInteger` (`simpleArbitraryPrecisionArith.java:111`) | existing |
| `ZZ` | `RSHIFT` (`:1132`) | `opr RSHIFT(self, b:ZZ32): ZZ` (`:1130`) | `simpleArbitraryPrecisionArith.bigBitRightShift(BigInteger,int):BigInteger` (`:185`) | new |
| `ZZ` | `shift` (`:1135`) | `shift(self, k:ZZ32): ZZ` (`:1133`) | `si
~~~~

## [S15] explorations/compile-ladder/rung-char-expr-string/REPORT.md, "Old against new: every code point in six forms"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-char-expr-string/REPORT.md#Old against new: every code point in six forms'`

explorations/compile-ladder/rung-char-expr-string/REPORT.md:62-72, 2078 bytes.

~~~~
## Old against new: every code point in six forms

A scratch class (`tmp/rung-char-expr-string/sweep/CharSweepC.java`) parses `component Sw export Executable` / `c = <form>` with `compiler/Parser.parseString`, the parse both paths run first, and compares each literal's `getCharVal()` with the code point. It ran on this tree's build and on the base build's classes (`/home/user/fortress-base27/ProjectFortress/build`, read only, with caches under this tree's `tmp/`), for every code point of the BMP, of plane 1 and of plane 16, and every 7th of planes 2 to 15 (917,504 code points per form), in six forms: the helper's text, the code in lower case, in upper case, `U+` and the code, and the character with its code in lower and in upper case. Its lines on this tree include:

    helper 0..FFFF step 1: tried 65536, not read back 0 []
    helper 10000..1FFFF step 1: tried 65536, not read back 0 []
    helper 20000..FFFFF step 7: tried 131072, not read back 0 []
    helper 100000..10FFFF step 1: tried 65536, not read back 0 []
    redL 0..FFFF step 1: tried 65536, not read back 71 [0:error, 1:error, ...]

and on the base, `helper 0..FFFF ... not read back 6`, `helper 10000..1FFFF ... 6000`, `helper 20000..FFFFF step 7 ... 6857`, `helper 100000..10FFFF ... 65536`, the review's counts (section 2.4, point 12). Compared code point by code point (a `python3 -I` over the two folders of failures): in no form and range does a code point fail on this tree that the base read, and no literal reads as another character on either. So every literal that parses today parses to the same character (the reserved point is not reached). The 71 of the BMP that the redundant form refuses are the 65 controls, `"`, `\`, U+201C, U+201D, U+2028 and U+2029, exactly those the helper writes otherwise. The redundant form fails at every code point past U+FFFF on both trees (row 924). One run of the base's sweep, `redU` over planes 2 to 15, printed no line and wrote an empty file the first time; run again alone it printed `redU 20000..FFFFF step 7: tried 131072, not read back 131072`.
~~~~

## [S16] explorations/compile-ladder/rung-io-writer/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-io-writer/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-io-writer/REPORT.md:9-33, 5698 bytes, cut at 2500.

~~~~
## What changed and why

Commits on `wip/rung-io-writer`: `3b3e83d59` (the change and its two tests), `85236bf98` (an expected failure for a defect measured on the way).

- `Library/FortressLibrary.fsi:1204-1224`, `.fss:1874-1897`, beside `IOFailure`: `object FileNotFoundException extends CheckedException`, with `asString` "File not found" (fork W4); `trait JavaBufferedWriter excludes { String, Number, Boolean, Char, JavaBufferedReader }` with `write(s: FlatString)`, `write(c: Char)`, `flush()` and `close()` as public natives on `fileOps.jbwWriteString`, `jbwWriteChar`, `jbwFlush` and `jbwClose`, and `write(s: String)`, which flattens by a `typecase` on `asFlatString` and calls the native, as `printlnWithThread` does; `trait JavaBufferedReader`, with the mirror excludes clause and no methods (fork W1); the factories `makeJavaBufferedWriter(name: FlatString)` on `jbwOpen`, and `makeJavaBufferedStdOut()` and `makeJavaBufferedStdErr()` on the new helpers.
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:738-741` (the object at :740), at the component's end: `private object JavaBufferedWriterObject extends JavaBufferedWriter end`. Its native constructor, the new `ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/JavaBufferedWriterObject.java`, registers itself in its Java constructor, as the glue's `Writer` does, so that it is ready when the environment is built; its nested class `Value` is walk's value of the trait and holds a `FortressBufferedWriter`. Walk makes the object's own singleton as it initialises the component (the first run of my test stopped at `FortressBuiltin.fss:740:1-741:2` while `makeNativeObject` raised an error), so `makeNativeObject` answers a `Value` that holds no writer, which no helper is passed. No `builtinPrimitive` string names the constructor.
- `ProjectFortress/src/com/sun/fortress/interpreter/glue/StaticNativeApp.java`: `javaFor` carries `JavaBufferedWriter` by name in `FortressBufferedWriter` (:51-69); `carried` admits that class (:97-101); `unbox` takes the writer out of a `JavaBufferedWriterObject.Value` (:292-295) and `box` makes one from a helper's result (:318). `javaForSelf(String)` already falls through to `javaFor`; only its comment names the trait (:106). A program cannot declare a type of the name, since `FortressLibrary` declares it (`interpreter.md`, "What walk checks").
- `ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:490-491`: the walk-world table maps `FortressBufferedReader` to `Fort
~~~~

## [S17] explorations/compile-ladder/rung-io-reader/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-io-reader/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-io-reader/REPORT.md:9-51, 8048 bytes, cut at 2500.

~~~~
## What changed and why

Commits on `wip/rung-io-reader`: `f27f6013` (the two tests, failing on the base), `14be0d36` (the change, the compiled guard's final form and the expected failure `XXXFileOpsRaiseCaughtCompiled`), then this report.

- `Library/FortressLibrary.fss:1959-1968`, `.fsi:1265-1279`: `trait JavaBufferedReader` gains the prelude's eight methods, each a public native in P-58's form on its `fileOps` helper; `.fss:1976-1979`, `.fsi:1284-1285`: `makeJavaBufferedReader(name: FlatString)` on `jbrOpen` and `makeJavaBufferedStdIn()` on the new `jbrStdIn`, after `makeJavaBufferedStdErr` (fork R4). The api's comment says what the reader answers at the end and after `consume`.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/fileOps.java:96-99`, beside `jbwStdErr`: `public static FortressBufferedReader jbrStdIn()`, a `FortressBufferedReader` named `<stdin>` over a `java.io.BufferedReader` over an `InputStreamReader` of `System.in` in UTF-8, made at each call, as the glue's `inputReader` reads `System.in` in UTF-8 (`interpreter/glue/prim/Reader.java:268-272`, `:57`).
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:793-796`, right after `JavaBufferedWriterObject`: `private object JavaBufferedReaderObject extends JavaBufferedReader end`. Its native constructor is the new `ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/JavaBufferedReaderObject.java`, rung W's `JavaBufferedWriterObject.java` with the reader's names: it registers itself in its Java constructor, and its nested `Value` holds a `FortressBufferedReader`; the singleton that walk makes holds none and no helper is passed it.
- `ProjectFortress/src/com/sun/fortress/interpreter/glue/StaticNativeApp.java`, four methods: `javaFor` carries `JavaBufferedReader` by name in `FortressBufferedReader` (`:71`, its comment `:55-58`), `carried` admits that class (`:104`), `unbox` takes the reader out of a `JavaBufferedReaderObject.Value` (`:300-303`), `box` makes one (`:327`); two imports (`:4`, `:13`). `javaForSelf(String)` falls through to `javaFor`, unchanged.
- `Library/File.fss` and `.fsi`: `component File`, no longer native, and without the glue's `language` and `package`. `object FileReadStream(fileName: String, under: JavaBufferedReader) extends { ReadStream, FileStream }` (`.fss:23-45`): `asString` is the glue's text, `"<Read handle to \"" || fileName || "\">"` (fork R5); `eof`, `ready`, `whenUnconsumed`, `consume`, `uncheckedReadLine`, `uncheckedRead(k)` and `close` call `under`
~~~~

## [S18] explorations/compile-ladder/rung-walk-load-coercion-spawn/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-load-coercion-spawn/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-walk-load-coercion-spawn/REPORT.md:11-20, 3728 bytes, cut at 2500.

~~~~
## What changed and why

1. **Row 372** (e5827c9951). `FTraitOrObject.visitTrait` (FTraitOrObject.java:244-265) recursed on `getExtends()` with no mark, so a cycle overflowed the stack. It now takes a set `onPath` of the traits whose extends it is visiting; a trait met again on the path raises 'Cyclic type hierarchy: Type X transitively extends itself.', the compiled checker's message; the trait leaves the set when its extends are done, so a diamond is not a cycle. Tests: tests/CyclicTraitHierarchyWalk (X extends Y, Y extends X), CyclicGenericTraitHierarchyWalk (X[\T\] extends Y[\T\] and back, with object O extends X[\ZZ32\]), CyclicSelfInstanceTraitHierarchyWalk (trait T[\X extends N\] extends T[\N\], with object O extends T[\M\]), each with load_exception_contains=Cyclic type hierarchy.
2. **Row 761** (c40800bfa4). `NodeComparator.subtypeCompareTo(StaticArg, StaticArg)` (NodeComparator.java:422-441) had its BoolArg case commented out and fell to the InterpreterBug. It now calls a new `compare(BoolArg, BoolArg)` (:337-347): two `BoolBase` values ordered by their value, any other pair 0, as `compare(IntArg, IntArg)` does for `IntBase` (:325-335). Test: tests/XXXBoolStaticArgMethod.fss promoted to tests/BoolStaticArgMethod.fss (component line changed).
3. **Row 1135** (e9b07609a9). `BuildEnvironments.checkNumeralTypesWritten` (BuildEnvironments.java:1212-1273) gains `forStaticParam`, refusing each type of the extends clause, and `forTypecaseClause`, refusing in its match type, both by `refuseNumeralTypesIn`. Tests: tests/XXXNumeralTypeBoundWalk and XXXNumeralTypeTypecaseWalk promoted (.fss and .test renamed, component lines changed). NumeralTypeWrittenWalk and NumeralTypeExtendedWalk unchanged and green in testSystem.
4. **Row 1019** (69a03a7fa3). `Coercions.coerceToDeclared` (Coercions.java:346) returns `Fcn.received(ft, v)` where `ft.typeMatch(v)` holds, so the lazy cell of a typed top-level variable (env/LazilyEvaluatedCell.java:75, its only caller) holds the generic function's instance at the arrow type. `Fcn.received` changes only a generic function at an arrow type. Test: tests/XXXGenericFunctionTopLevelVariableWalk promoted (load_exception_contains=Closure/Constructor for half param 1).
5. **Row 938** (0178b2e91b). `SpawnTask.compute` (SpawnTask.java:32-47) catches the exception of the body, keeps it in a new volatile field `deferred`, and sets `resultIsReady`; `result()` (:64-72) throws the kept exception after the wait, and `waitForResult()` return
~~~~

## [S19] explorations/compile-ladder/rung-numeral-types/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-numeral-types/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-numeral-types/REPORT.md:11-39, 7574 bytes, cut at 2500.

~~~~
## What changed and why

**The library.** `Library/FortressLibrary.fsi:454-494` and `.fss:668-721` declare, beside `Ratio`, `trait Numeral extends Number comprises { NaturalNumeral, RadixPointNumeral }` with the four getters abstract (`digits`, `fractionDigits` and `radix` at `ZZ32`, `digitValue` at `ZZ`), and the value objects `NaturalNumeral(digits: ZZ32, radix: ZZ32, digitValue: ZZ)`, whose `fractionDigits` is 0, and `RadixPointNumeral(digits: ZZ32, fractionDigits: ZZ32, radix: ZZ32, digitValue: ZZ)`. Each has `asString`, the numeral as the Working Draft writes one (its digits in its radix, at least `digits` of them, upper case, the radix point after `digits - fractionDigits` of them, `_r` where the radix is not ten), `asFloat(self): RR64` by one rounding, and its reversed `=` pairs: `NaturalNumeral` at the eight number types, `RadixPointNumeral` at `RR64`, `QQ` and `RR32`, each `do c: T = self; (c = b) end` as the library writes its pairs (`.fss:418` at the base). The number types' coercions, renamed or new, each with its pair:

| type | coercions from the numeral types, and their bodies | pair |
|---|---|---|
| `RR64` | `coerce(x: NaturalNumeral) = asFloat(x)`, `coerce(x: RadixPointNumeral) = asFloat(x)` (`.fss:389-390`) | both (`.fss:419-420`) |
| `QQ` | `Ratio(x.digitValue, 1)`; `x.digitValue / r^(x.fractionDigits)` for `r: ZZ = big(x.radix)`, reduced by `ZZ`'s `/` (`.fss:565-569`) | both (`.fss:588-589`) |
| `AnyIntegral` | `ZZ32`, `ZZ64` or `ZZ` by the value, which is never negative (`.fss:723-728`) | none, as at the base |
| `ZZ32`, `ZZ64`, `NN64`, `ZZ` | `x.digitValue.asZZ32`, `.asZZ64`, `.asNN64`, `x.digitValue` (`.fss:829`, `:935`, `:1045`, `:1155`) | `NaturalNumeral` (`:845`, `:956`, `:1064`, `:1175`) |
| `NN32` | `x.digitValue.asNN32` (`FortressBuiltin.fss:430`) | `NaturalNumeral` (`:453`) |
| `RR32` | `numeralRR32(x.digitValue, x.radix, 0)` and `numeralRR32(x.digitValue, x.radix, x.fractionDigits)` (`FortressBuiltin.fss:214-215`) | both, new (`:258-259`) |

`RR64` comprises `{ Float }` (`.fsi:294`); `Float`'s `asFloat(self): RR64` (`FortressBuiltin.fss:82`); the `^` over the numeral in `ZZ32`, `ZZ64`, `NN64`, `ZZ` and `NN32` renamed, its body `self^(b.digitValue.asZZ32)`; `pi` and `e` at `RR64` (`Library/Constants.fsi:16-17`, `.fss:15-16`); `ReflectiveQuickCheck.fss:40` chooses `theType[\ZZ32\]()` where it chose `IntLiteral`, and the arm `theType[\IntLiteral\]() => Just[\AnyGen\](genZZ32)` (`:157` at the base), which repeated the `ZZ32` arm
~~~~

## [S20] explorations/compile-ladder/rung-numeral-leftovers/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-numeral-leftovers/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-numeral-leftovers/REPORT.md:12-34, 6167 bytes, cut at 2500.

~~~~
## 1. What changed and why

All eight steps of the section are built. Rows 971, 979, 958, 967 and 974 close; row 442 loses its numeral half; row 960 has its new reproducer.

1. **An integer numeral at the prelude's RR64 and RR32** (row 442's numeral half; P-37's exception, P-174). `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:894` and `:956`, with their headers at `CompilerBuiltin.fsi:402` and `:445`:

       coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) = jNumeralToDouble(v, jBigToZZ64(r).asZZ32, 0)
       coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) = jNumeralToFloat(v, jBigToZZ64(r).asZZ32, 0)

   Each is its type's radix-point coercion at no digits after the point, so the value is the exact value rounded once (P-173). The fold needed no change: `NumeralCoercionFold` evaluates the body, the literal `0` included, and the class file holds the constants: `javap -p -c -constants NumeralNaturalAtFloatCompiled.class` prints `ldc2_w #85 // double 3.0d`, `ldc #104 // float 1.6777216E7f`, `ldc2_w #123 // double 1.2345678901234568E29d`, `ldc #140 // float 1.2345679E29f` and `ldc2_w #144 // double -3.0d`.
2. **A numeral coercion that starts a task** (rows 971 and 979; P-176; fork N1).
   - `MainWrapper.main` (`runtimeSystem/MainWrapper.java:92-95`) sets the program's arguments, then calls `initializeInRootTask` (`:30-46`), which reaches `FortressExecutable.initializeInRootTask` (`runtimeSystem/FortressExecutable.java:113-141`) by reflection through `icl`, the class loader's copy of the run time's classes.
   - That method makes a `FortressTaskRunnerGroup` of one thread, invokes on it a root `BaseTask` whose `compute` sets itself as the thread's task and calls `Class.forName(name, true, loader)` for each name, and shuts the pool down; `main` waits in `invoke`. What a load or an initialization throws is carried back and thrown unchanged on the main thread.
   - The names are the program's component class, then the class of each component that it imports, at any depth: `InstantiatingClassloader.componentClasses` (`runtimeSystem/InstantiatingClassloader.java:185-248`) reads the class names in the constant pools of the classes of the component's jar, and takes each top-level class whose class file is in a jar of its own name, as `NumeralCoercionSpawnImportedApi.jar!/NumeralCoercionSpawnImportedApi.class` or `fortress.CompilerBuiltin.jar!/fortress/CompilerBuiltin.class`. This is row 979's repair by the same way: every component's class
~~~~

## [S21] explorations/compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md, "Row 981: a numeral type in a comprises clause (fork L3)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md#Row 981: a numeral type in a comprises clause (fork L3)'`

explorations/compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md:31-33, 544 bytes.

~~~~
### Row 981: a numeral type in a comprises clause (fork L3)

`evaluator/BuildEnvironments.java`, `checkNumeralTypesWritten` (`:1203-1237`): the visitor's new `forTraitDecl` (`:1228-1234`) refuses each type of a trait's `comprises` clause that names `NaturalNumeral` or `RadixPointNumeral`, by the same `refuseNumeralType` and so with the message of an `extends` clause, 'NaturalNumeral cannot be written in a program except as a parameter's type.' The three other forms (a variable's, a field's, a return type) stay as they are (fork L3; P-12).
~~~~

## [S22] explorations/compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md:12-20, 4373 bytes, cut at 2500.

~~~~
## 1. What changed and why

**Row 1125 (fork G1).** An object instantiates each generic method of a name at symbolic static arguments, one instantiation per key (`Constructor.java:203-216`). The key held the name and the static parameters' kinds, so `tk[\U extends Number\](y: U)` and `tk[\U extends ZZ32\](y: U)` shared one instantiation, their instances one signature, and `putIfAbsent` kept the first met. `genericKey` (`Constructor.java:906-926`) now writes, for each static parameter, its kind and its bounds: each bound through `BoundWriter` (`:933-962`) as the classes and names of its nodes, nested, with every reference to one of the method's own static parameters written as its position, names without their apis, a bound of `Any` dropped, the bounds sorted. So `Generator`'s `map[\G\]` and `Indexed`'s `map[\R\]` still share a key, and an object's redeclaration at the same bound under another name still hides the trait's; two methods that differ in their bounds get instances of their own.

With two instances, walk's load check met a pair that its parameter-by-parameter check refuses: the first build of the key alone refused the test's `Nested` at load, 'tk[\U extends FortressLibrary.ZZ32\](y:U) ... and tk[\U extends FortressLibrary.Number\](y:U) ... have parameters with generic type, at least one pair of parameters must have excluding types' (section 2, the run after the first build). P-45 has walk judge two generic declarations by the checker's rules on their declared domains. So `validOnDeclaredDomains` (`OverloadedFunction.java:795-801`) reads a pair of two generic dotted methods' symbolic instances through the new `methodPairValid` (`:1126-1149`): the No Duplicates Rule where each declared domain lies inside the other, the Return Type Rule where one does, through `returnRuleAtEveryInstance`; a pair neither of whose domains lies inside the other is not read there and keeps the parameter-by-parameter check, as before. `methodInstanceHolding` (`:1156-1169`) finds the instance of a symbolic instance's generic method that holds a domain as `methodDeclaredBelow` does at a call (`:2864-2890`, the same inference from values that carry only types), and `symbolicStatics` (`:1176-1181`) gives `returnRuleAtEveryInstance` the static arguments of either kind of declaration. A call then chooses as rung L built it (`preferredDeclaration`, F-405): `Nested.tk(n)` for a `ZZ32` answers 3.

**Row 1122 (fork G2).** `returnRuleAtEveryInstance` (`OverloadedFunction.java:1364-
~~~~

## [S23] explorations/java-baseline/REPORT.md, "6. Fork/join: the baseline in the shape of the library and the compiled runtime"

`facts-extract.sh 'doc:explorations/java-baseline/REPORT.md#6. Fork/join: the baseline in the shape of the library and the compiled runtime'`

explorations/java-baseline/REPORT.md:195-286, 10751 bytes, cut at 2500.

~~~~
## 6. Fork/join: the baseline in the shape of the library and the compiled runtime

`variants/forkjoin/FlatArrays.java` gives the vocabulary's loops and sums the shape that the Fortress library and its compiled runtime give parallel work, on a `java.util.concurrent.ForkJoinPool`. What a piece computes once it is no longer split is the baseline's plain loop, so its time is a floor for what compiled Fortress could reach with this structure and unboxed arrays.

| Shape | In the tree | In the variant |
|---|---|---|
| a parallel range | `Library/RangeInternals.fss:1310-1345`: a range of more than `grainSize` = 16 elements (`:20`) splits at the highest power-of-two boundary inside it; the two parts are the arms of a `do ... also do` | `forRange`, used by the model's row loops (`rows(rmsn)`, `rows(sm)`, ...), by `adam`'s loop over the 4,192 elements, by the loop over the planes and by the elementwise passes |
| a reduction | the same split, the two results joined; at most 16 elements fold left to right (`:1365-1373`) | `dot`, `sum`, `max`: no shared accumulator |
| the matrix product | `Library/FortressLibrary.fss:3044-3102`: the largest of the three dimensions is halved by `partition` (the largest power of two below it); the halves of the rows and of the columns are forked, the halves of the summed dimension run in sequence; it stops at one element | `mma`, under `mul`, `mulT`, `addMulT`, `tMul` and on each plane under the three `heads*` |
| the arms | `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1717-1770` and `runtimeSystem/BaseTask.java`: every arm but the first becomes a task object; `forkIfProfitable` forks it if the pool has more than one thread and the worker's surplus of queued tasks is at most the spawn threshold (5, `FortressExecutable.java:26`); the first arm runs in place; `joinOrRun` joins the task or runs it in place | `Arm`: the same two methods; the program's body runs as a task of the pool |

Not given the shape: `gatherAdd`, `onehotTMul`, `addInto` and the elementwise loops written in `step` itself stay plain loops, and `onehotTMul` stays a scatter where the Fortress multiplies by a 0/1 matrix.

**Grains.** `baseline.grain` is the range's grain and `baseline.mmgrain` the product's: a product whose three dimensions are all at most that is one plain block. The library's own are 16 for the range and 1 for the product, which has no grain: it forks down to single elements. Timed: the library's (16, 1); (16, 16), the product g
~~~~

## [S24] explorations/compile-ladder/rung-superscript-after/REPORT.md, "Each form on the base and after"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-superscript-after/REPORT.md#Each form on the base and after'`

explorations/compile-ladder/rung-superscript-after/REPORT.md:68-91, 1857 bytes.

~~~~
## Each form on the base and after (points to report)

One program for each form, run under walk and compiled, on the old code (`tmp/…/probes/run.sh old`, through `old-fortress.sh /home/user/fortress-base33`) and on the edit (`run.sh new`). "SE" is the bare `Syntax Error` at the `^`.

| form | base, walk | base, compiled | after, walk | after, compiled |
|---|---|---|---|---|
| `x.v^T` | SE | SE | 107 | 107 |
| `(B.data^T).v` | SE | SE | 101 | 101 |
| `B.n^2` | SE | SE | 9 | 9 |
| `(B.data^*).v` | SE | SE | 201 | 201 |
| `(B.twin^T).v`, a getter | SE | SE | 102 | 102 |
| `(B.f()^T).v`, a method call | SE | SE | 101 | 101 |
| `B.n^T d` | SE | SE | 206 | 206 |
| `B.data[5]`, guard | 6 | 6 | 6 | 6 |
| `(B.data!).v`, guard | 301 | 301 | 301 | 301 |
| `(f(3))^T` | refused, "a function argument should not be immediately followed by a non-expression element" | 104 | 104 | 104 |
| `(f(3))^T d` | refused, the same | 208 | 208 | 208 |
| `((f(3))^T) d` | refused, the same | 208 | 208 | 208 |
| `(f(3))^2` | 16 | 16 | 16 | 16 |
| `f(3)^T` | refused, "Syntax Error: the argument should not be immediately followed by a non-expression element." | refused, "Item at this location must be an expression, not an operator." | the same refusal | the same refusal |
| `f(3)^2` | refused, as `f(3)^T` | refused, as `f(3)^T` | the same | the same |
| `twice(B.n)^2` | refused, as `f(3)^T` | refused, as `f(3)^T` | the same | the same |

`(f(3))^2` ran under walk on the base: the infix `^` never entered the postfix branch. `(f(3))!` and `(d^3)!` are in the test and not in this table: the probe programs of the two declared `!` on another type; on the base walk refused both ("a function argument…", "an exponentiation should not be immediately followed by a non-expression element"), which the walk test's failing run does not reach past its first assertion.
~~~~

## [S25] explorations/compile-ladder/rung-generic-function-value/REPORT.md, "The rule as built"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-generic-function-value/REPORT.md#The rule as built'`

explorations/compile-ladder/rung-generic-function-value/REPORT.md:23-30, 2140 bytes.

~~~~
## The rule as built

- **When.** At the binding of a parameter of a function or of a constructor (`NonPrimitive.buildEnvFromParams`; `F156s` for the constructor) and of a local variable declared with a type, after the place's type has matched the value.
- **From what.** From the place's run-time arrow type: the function's static arguments are those that a direct call with arguments of the arrow's domain types infers; the instance's type must be a subtype of the arrow type (so its range is checked too). A generic callee's own static parameters are fixed first, by its other arguments alone.
- **Open.** Where no declared parameter type mentions some static parameter of the function (`tag[\nat k\](x: ZZ32)`), where a type of the arrow's domain is unfixed, and at any place that is not of arrow type (`Any`, an untyped local, a type parameter), the value stays generic, and each application infers its static arguments from its arguments' run-time types, as a direct call does (`GenericFunctionOrConstructor.applyInnerPossiblyGeneric`, unchanged). P-48's rule for an unfixed parameter and walk's open parameter are untouched: the same inference runs.
- **No instance.** Where the arrow type fixes every static parameter and no instance fits, the place does not match the value, and walk answers the place's own refusal, which names the value's type: `Unification error: Closure/Constructor for app2 param 1 (f:Vector[\RR64,2\]->Vector[\RR64,3\]) got arg half[\nat n\](...) ... of type half[\n\]`. This departs from the section's words "the refusal that a direct call with those arguments gives": the match is a predicate that overload dispatch also asks, so it cannot raise the call's own error. Where the value stays generic, the refusal is the direct call's (`undefined variable [k]` for `tag`, below).
- **An overloaded name** is not instantiated at the binding. Each application chooses a declaration by its arguments' run-time types, as dispatch does everywhere in Fortress.
- **Not reached:** a top-level variable and an assignment (defect 2 below); a callee's type parameter that a value's run-time type fixes (defect 1 below).
~~~~

## [S26] explorations/compile-ladder/rung-toplevel-array-literal/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-toplevel-array-literal/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-toplevel-array-literal/REPORT.md:9-22, 2779 bytes, cut at 2500.

~~~~
## What changed and why

Commit 06b90ba6cf, on `wip/rung-toplevel-array-literal`, cut from db352c1776. Three files of walk, four tests.

Walk evaluates an array literal to a paste, an `IUOTuple` (`Evaluator.forArrayElements`). In a block, `LHSEvaluator.forLValue` builds a paste into a library array when the variable has a declared type that is the array trait of the paste's rank. At the top level nothing built it: an immutable variable's cell (`LazilyEvaluatedCell`) kept the paste, and `BuildEnvironments.forVarDecl4` then compared the paste with the declared type and stopped.

1. `LHSEvaluator.libraryArray(paste, declared, at)` (`LHSEvaluator.java:120-152`) is the block's building code, moved out of `forLValue` unchanged: the element type from the declared type, the factory `arrayK[\T, sizes\]()` at the paste's extents, the copy. It returns null where the declared type is not the array trait of the paste's rank. `forLValue` calls it (`:204-206`) and keeps its other arms as they were.
2. `LHSEvaluator.topLevelArray` (`:154-168`) calls it for a top-level variable: it returns the paste itself where nothing is built, so that `forVarDecl4`'s 'Type mismatch binding' stays the report, and it reports an element that the array refuses as 'Unification error: ...' at the literal, as `Evaluator.invokeMethod` and `Fcn.functionInvocation` do for a call (`Evaluator.java:1047-1053`). Without the wrap the run printed `null`: no call encloses a top-level binding, and the `UnificationError` lost its message on its way out of the task pool.
3. `LazilyEvaluatedCell.getValueNull` (`LazilyEvaluatedCell.java:71-74`) builds the literal of an immutable variable declared with a type when the cell is first forced, before the coercion to the declared type that the cell already made. So every reader sees the array: an initializer above the declaration, a function, an importer, and `forVarDecl4`'s check, which now passes, or refuses an array of another size.
4. `BuildEnvironments.forVarDecl4`, mutable arm (`BuildEnvironments.java:764-767`), builds a `var` variable's literal before its type check. `forVarDecl3` (`:718-723`) gives the cell that a `var` holds before its initialization the declared type, so that an initializer above it that subscripts the variable sees the array and not the paste.

A field declaration takes the same passes (`BuildObjectEnvironment` extends `BuildEnvironments`), so a field of a singleton or of a constructed object that is declared with an array type and boun
~~~~

## [S27] explorations/compile-ladder/rung-typecase-unbound-arm/REPORT.md, "10. Decisions"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-typecase-unbound-arm/REPORT.md#10. Decisions'`

explorations/compile-ladder/rung-typecase-unbound-arm/REPORT.md:159-172, 3655 bytes, cut at 2500.

~~~~
## 10. Decisions

1. **The refusal is in `TypeDisambiguator`, which both paths run.** Fork D1's default. Ways not taken: the checker only, which leaves walk's answer wrong (D1's way not taken); walk's `Evaluator.forTypecase`, walk only; the parser, which needs no mark (section 7).
2. **The exemption keeps exactly the names that a binding rewrite takes, the elements of a tuple of names; every other undefined name in an arm's type is refused, in an arrow type or a static argument too.** Ways not taken: refuse only the bare arm and keep the flag for every other name, which leaves `NoSuch -> ZZ32` failing only when run under walk and `Maybe[\NoSuch\]` compiled with no message (section 5); refuse the tuple's elements too, ending the team's binding form, which goes beyond D1's text, which names "a typecase arm whose name binds no type variable" and the bare arm of row 959, while rung C's judge names two binding forms (`rung-checker-overloading/JUDGE.md`, section 2, point 2) and a gated team test uses the tuple form (`AfterTypeChecking.test:16`). Left to the curator.
3. **The set of spared names is kept by identity, from the arm before it is resolved, with nested tuples.** Way not taken: a boolean flag over the tuple arm, which would spare a name inside an element's arrow type that no rewrite takes. `typeToPatternBinding` (`TypeDisambiguator.java:216-238`) recurs on nested tuples and binds only their `VarType` elements, as the set does.
4. **The bare-name binder rewrite is removed.** Way not taken: keep it; after the refusal it is reached only with the error already reported.
5. **The team's `Compiled7.PatternMatching.b` is respelled `x: Any =>`.** Ways not taken: drop it from `AfterTypeChecking.test`, or make it an expected failure, each losing the check that a binder arm typechecks. The respelling is the clause the old rewrite built.
6. **The walk harness counts a static error of the phases as a refusal at load.** Ways not taken: keep the walk test `XXX`-named with no keys, the team's negative-test form (`tests/XXXLabelShadowing.fss`), which checks no message and is not the promotion the brief asks for; leave the plain test red. Evidence: before the change the harness read walk's refusal as ' Failed after load' over '    NoSuchTypeHere is undefined.' (section 1).
7. **The compiled sibling is named `XXXTypecaseUndefinedArmCompiled`, not the brief's `TypecaseUndefinedArmCompiled`.** The harness reds a plain-named compile test whose compile reports errors, whateve
~~~~

## [S28] explorations/compile-ladder/rung-radix-point-leading-zeros/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-radix-point-leading-zeros/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-radix-point-leading-zeros/REPORT.md:11-22, 1943 bytes.

~~~~
## What changed and why

`ExprFactory.makeFloatLiteralExpr(Span, String)` deleted every leading zero but one from the text that it keeps in the `FloatLiteralExpr` node (base `ExprFactory.java:1640-1643`), and `NumeralNumbers.of(FloatLiteralExpr)` counts the digit count `n` from that text on both paths (`nodes_util/NumeralNumbers.java:71-100`): the checker types the node from it (`scala_src/typechecker/impls/Misc.scala:474-477`; `CoercionOracle.scala:531-533` for a negated one), and walk binds a coercion's `n` from it (`interpreter/evaluator/values/Numerals.java:208-231`). So `00.5` was `RadixPointNumeral[\2, 1, 10, 5\]`, where P-174 and `literals.tex:101` make `n` 3. The edit deletes the four lines of the trim (fork R1): the node keeps the digits as written, apostrophes and narrow no-break spaces removed, its leading zeros among them, as an integer numeral's node already does. The values are unchanged: `intPart` is read by `new BigInteger(digits, base)`, which takes leading zeros, and `m` and `v` come from the digits after the point. Now at `ExprFactory.java:1637-1640`:

```java
        // Delete every apostrophe and U+202F NARROW NO-BREAK SPACE
        s = s.replace("'", "").replace("\u202F", "");

        int dotLoc = s.indexOf('.');
```

Tests: `ProjectFortress/tests/XXXRadixPointLeadingZerosWalk.fss` promoted by `git mv` to `RadixPointLeadingZerosWalk.fss` (component renamed), and its compiled twin `ProjectFortress/compiler_tests/RadixPointLeadingZerosCompiled.fss` with `RadixPointLeadingZerosCompiledLink.test` (`link`) and `RadixPointLeadingZerosCompiled.test` (`link`, `run`, `run_out_contains=PASS`), from `explorations/compile-ladder/plan-35/probes/programs/compiler_tests/P35RadixPointLeadingZerosCompiled.fss` with its prefix dropped: a `value object Digits` whose coercion answers `bigToZZ64(n).asZZ32`, the helper bound as `FloatLiteralValuePrint.fss:17` binds it. It asserts 3 for `00.5` and 2 for `0.5`.
~~~~

## [S29] explorations/compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md:17-22, 2447 bytes.

~~~~
## What changed and why

1. **The subscript (row 1, fork W1).** A primary whose math items are a subscript and then a superscript, another subscript or an expression, as `m[3,7]^2`, `g[3][7]` or `x[5]k`, applies each item in turn to the element before it (`Evaluator.java:1191-1222`, `stepThree`). For a subscript, `mathItemApplication` calls `evalAndInvokeMethod(front, opString, sub.getExprs(), loc)` (`Evaluator.java:1187`). That helper evaluated its list by `evalInvocationArgs`, which evaluates "the tail of the list, EXCLUDING THE FIRST ELEMENT" (`Evaluator.java:1380-1397`): right for a juxtaposition's list, whose first element is the function, wrong for a subscript's indices. `evalAndInvokeMethod` now evaluates every index with `evalExprListParallel`, as `forSubscriptExpr` does (`Evaluator.java:1037`). Its one caller is `mathItemApplication`: `grep -rn "evalAndInvokeMethod" ProjectFortress/src` prints only `Evaluator.java:1069`, `:1070` and `:1187`. `evalInvocationArgs` is unchanged for its three other callers (`Evaluator.java:1312`, `:1356`, `:1377`), whose lists begin with the function.
2. **The tuple binding (row 1026, fork W2).** Walk's own rewrite, `DesugarerVisitor.forVarDecl`, turns `(first, second) = e` into a temporary `*tuple_<span> = e` and one declaration per name. Each name's initializer was a field reference on `e` itself, so `e` ran once for each name and once more (the temporary). Each name now reads its element from the temporary: `Expr tempRef = (isMember ? new Member() : new Local()).replacement(ExprFactory.makeVarRef(at, temp))` (`DesugarerVisitor.java:872`), where `isMember` is the flag `atTopLevelInsideTraitOrObject` read on entry (`:854`), before the method clears it. At the top level the reference is a variable at the top level's depth, as every top-level name's reference is; inside an object or an object expression it is `$self.*tuple_<span>`, as a reference to a sibling field is. The same member serves a field declared in tuple notation, which ran its right side three times on the base too (below); the objects chapter gives such a field the meaning of a top-level declaration (`objects.tex:295-297`).

Walk's desugarer is walk's alone: its only constructions are `interpreter/env/CUWrapper.java:215` and `:217`, and `explorations/coordinator/map/modules-and-phases.md:349` places it after the shared phase chain, with no counterpart in the compiler. So the compiled path is unchanged.
~~~~

## [S30] Specification/basic/evaluation/parallelism.tex, "Threads and Parallelism"

`facts-extract.sh 'doc:Specification/basic/evaluation/parallelism.tex#Threads and Parallelism'`

Specification/basic/evaluation/parallelism.tex:12-175, 8233 bytes, cut at 2500.

~~~~
\section{Threads and Parallelism}
\seclabel{threads-parallelism}

\note{Reduction variables and deferred exceptions are not yet supported.}
\revision{revival-supported}{The interpreter supports deferred exceptions: a
spawned thread that completes abruptly is ready, its \VAR{wait} returns, and
its \VAR{val} throws the deferred exception
(\nolinkurl{ProjectFortress/tests/SpawnAbruptCompletionWalk.fss}).
On the compiled path a spawned thread has no methods (row~82 of the
revival's gap ledger).
Reduction variables are not supported.}

\note{Thread fairness guarantee (Jan's email titled ``Re: Clarifying fairness guarantees'' sent on 14 Mar 2007)}

\note{Fix citations:

Victor's email titled ``Re: Fortress 1.0 spec (revision 4793)'' sent on
31 Mar 2008}

There are two kinds of threads in Fortress:
\emph{implicit} threads and \emph{spawned}  (or \emph{explicit}) threads.
Spawned threads are objects created by the \KWD{spawn} construct,
described in \secref{spawn}.

A thread may be in one of five states: \emph{not started},
\emph{executing}, \emph{suspended}, \emph{normally completed} or
\emph{abruptly completed}.  We say a thread is \emph{not started}
after it is created but before it has taken a step.  This is only
important for purposes of determining whether two threads are
executing simultaneously; see \secref{threadlocal}.  A thread is
\emph{executing} or \emph{suspended} if it has taken a step, but has
not completed; see below for the distinction between executing and
suspended threads.  A thread is \emph{complete} if its expression has
completed evaluation.  If the expression completes normally, its value
is the result of the thread.

Every thread has a \emph{body} and an \emph{execution environment}.
The body is an intermediate expression, which the thread evaluates in
the context of the execution environment; both the body and the
execution environment may change when the thread takes a step.  This
environment is used to look up names in scope but bound in a block
that encloses the construct that created the thread.  The execution
environment of a newly created thread is the environment of the thread
that created the new thread.

In Fortress, a number of constructs are \emph{implicitly parallel}.
An implicitly parallel construct creates a \emph{group} of one or
more implicit threads.  The implicitly parallel constructs are:
\begin{itemize}
\item {\bf Tuple expressions:} Each element expression of the tuple
  expression is evaluated in a separate implicit
~~~~

## [S31] explorations/compile-ladder/rung-library-numbers-comparisons/REPORT.md, "What changed and why, row by row"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-numbers-comparisons/REPORT.md#What changed and why, row by row'`

explorations/compile-ladder/rung-library-numbers-comparisons/REPORT.md:13-22, 3080 bytes, cut at 2500.

~~~~
## What changed and why, row by row

1. Row 881 (698942eece). `opr DIVREM(self,b:I):(I,I) = (self DIV b, self REM b)` and `opr DIVMOD(self,b:I):(I,I) = ((self - (self MOD b)) DIV b, self MOD b)` on `Integral[\I\]`, Library/FortressLibrary.fss:786-787, with their api lines at Library/FortressLibrary.fsi:493-494 (fork N1). The bodies are the operators chapter's definitions: `(m - m MOD n) DIV n` is the floor quotient, since `m - m MOD n` is a multiple of n. Test: tests/XXXDivRemDivModWalk.fss promoted to tests/DivRemDivModWalk.fss (git mv), with basic-integers.tex:519-522's four rows of each.
2. Row 579 (57e8c84d25). The api's Integral states `opr |\self/|: I`, `opr |/self\|: I` and `round(self): I` (Library/FortressLibrary.fsi:509-511), which its component declares (Library/FortressLibrary.fss, trait Integral). Test: one_library_tests/OneLibraryIntegralBrackets (a ZZ32 variable's two brackets and round). The numeral's brackets are not fixed by it: see "A row that is not small".
3. Row 456 (3e32d7dd7c). LessThan's `opr CMP(self, other:TotalComparison)` answers LessThan (Library/FortressLibrary.fss:189), GreaterThan's GreaterThan (:201), as their own `<` (:191, :202), EqualTo's CMP and the prelude (CompilerBuiltin.fss:1511, :1531) give. Test: tests/ExclusionRemainderRungH.fss:24, :25, :29, :30 and :55 rewritten to the answers that agree with `<`.
4. Row 457 (2c0cfc63cb). `opr LEXICO(self, other:Unordered): Comparison = self` in TotalComparison (Library/FortressLibrary.fss:179) and `= other` in EqualTo (:215), with api lines at Library/FortressLibrary.fsi:137 and :170. Test: tests/XXXLexicoUnorderedRungH.fss promoted to tests/LexicoUnorderedWalk.fss, with EqualTo LEXICO Unordered added.
5. Row 140 (d3b2e9f5a1). strToFloat (Library/FortressLibrary.fss:4869-4877) strips and remembers a leading `-`, sums the digits under `SUM[\ZZ\]` with `ten: ZZ = 10` and `big` of each digit, and negates the quotient before `.asRR64`. Test: tests/StrToFloatWalk.fss ("-1.5", a 17-digit whole mantissa, a 17-digit mantissa with a fraction, "3.25"). tests/FlatTowerRungF.fss:128 stays and passes.
6. Row 332 (b3a35d4f64). `getter isNothing(): Boolean = NOT self.holds` in value trait Maybe (Library/FortressLibrary.fss:1829), and `getter isNothing(): Boolean` in its api (Library/FortressLibrary.fsi:1081). Test: tests/MaybeIsNothingWalk.fss.
7. Row 431 (0e1b6430ce). genZZ's perturb recurses on `obj RSHIFT 32` (Library/QuickCheck.fss:322), ZZ's `RSHIFT(self, b: ZZ32): ZZ` (Library/Fortres
~~~~

## [S32] Specification/advanced-lib/comparison.tex, "Top-level Total Comparison Values"

`facts-extract.sh 'doc:Specification/advanced-lib/comparison.tex#Top-level Total Comparison Values'`

Specification/advanced-lib/comparison.tex:101-202, 4823 bytes, cut at 2500.

~~~~
\section{Top-level Total Comparison Values}

%% LessThan: TotalComparison
%% EqualTo: TotalComparison
%% GreaterThan: TotalComparison
\Variable{\EXP{\TYP{LessThan}\COLON \TYP{TotalComparison}}}
\Variable*{\EXP{\TYP{EqualTo}\COLON \TYP{TotalComparison}}}
\Variable*{\EXP{\TYP{GreaterThan}\COLON \TYP{TotalComparison}}}

The immutable variables \TYP{LessThan}, \TYP{EqualTo}, and \TYP{GreaterThan}
have as their values the three total comparison values
that respectively signify whether a left-hand comparand is less than,
equal to, or greater than a right-hand comparand.
They are top-level variables declared in \library.



\Trait{Fortress.Standard.Comparison}

When the comparison operator \OPR{CMP} is applied to values belonging
to a partial order, rather than a total order, it typically returns a value
of type \TYP{Comparison}, which includes the three values
\TYP{LessThan}, \TYP{EqualTo}, and \TYP{GreaterThan} of type
\TYP{TotalComparison} and also a fourth value, \TYP{Unordered}.

This trait, like trait \TYP{TotalComparison}, supports an associative operator \OPR{LEXICO} that
is useful for supporting lexicographic comparison of ordered sequences;
the trick is to compare the sequences elementwise and then to use the
\OPR{LEXICO} operator to reduce the sequence of comparison results.
Note that \TYP{EqualTo} is the identity for \OPR{LEXICO},
and all other comparison values are left zeroes for \OPR{LEXICO}.


%% value trait Comparison
%%     extends { IdentityEquality[\Comparison\],
%%               Associative[\Comparison,LEXICO\],
%%               HasIdentity[\Comparison,LEXICO\],
%%               HasLeftZeroes[\Comparison,LEXICO\] }
%%     comprises { TotalComparison, Unordered }
%%   opr LEXICO(self, other: Comparison): Comparison
%%   isLeftZero(_: Operator[\LEXICO\]): Boolean
%%   opr ===(self, other: Comparison): Boolean
%%   getter hashCode(): ZZ64
%%   toString(): String
%% end
%%
%% Unordered: Comparison
\begin{Fortress}
\(\KWD{value}\;\;\KWD{trait}\:\TYP{Comparison}\)\\
{\tt~ ~ ~ ~}\pushtabs\=\+\(    \KWD{extends} \{\, \null\)\pushtabs\=\+\(\TYP{IdentityEquality}\llbracket\TYP{Comparison}\rrbracket,\)\\
\(              \TYP{Associative}\llbracket\TYP{Comparison},\OPR{LEXICO}\rrbracket,\)\\
\(              \TYP{HasIdentity}\llbracket\TYP{Comparison},\OPR{LEXICO}\rrbracket,\)\\
\(              \TYP{HasLeftZeroes}\llbracket\TYP{Comparison},\OPR{LEXICO}\rrbracket\,\}\)\-\\\poptabs
\(    \KWD{comprises} \{\,\TYP{TotalComparison}, \TYP{Unordered}\,\}\)\-\\\popt
~~~~

## [S33] Specification/basic/operators/opr-overview.tex, "Multiplication, Division, Modulo, and Remainder Operators"

`facts-extract.sh 'doc:Specification/basic/operators/opr-overview.tex#Multiplication, Division, Modulo, and Remainder Operators'`

Specification/basic/operators/opr-overview.tex:113-188, 3985 bytes, cut at 2500.

~~~~
\subsection{Multiplication, Division, Modulo, and Remainder Operators}

For most integer, rational, floating-point, complex, and interval expressions,
multiplication can be expressed using any of `\EXP{\cdot}' or
`\EXP{\times}' or simply juxtaposition.
However,
the \EXP{\times} operator is used to
express the shape of matrices, so if expressions using multiplication are used
in expressing the shape of a matrix, it may be necessary to avoid the
use of '\EXP{\times}' to
express multiplication, or to use parentheses.

For integer, rational, floating-point, complex, and interval expressions, division is expressed by \EXP{/}.
When the operator \EXP{/} is used to divide one integer by another,
the result is rational.
The operator \EXP{\div} performs truncating integer division:
\EXP{m \div n = \mathit{signum}\left({m \over n}\right) \left\lfloor \left| {m \over n} \right| \right\rfloor}.
The operator \OPR{REM} gives the remainder from such a truncating division:
\EXP{m \OPR{REM} n = m - n (m \div n)}.
The operator \OPR{MOD} gives the remainder from a floor division:
\EXP{m \OPR{MOD} n = m - n \left\lfloor {m \over n} \right\rfloor};
when \EXP{n>0} this is the usual modulus computation that evaluates integer \VAR{m}
to an integer \VAR{k} such that \EXP{0\leq{}k<n} and \VAR{n} evenly divides \EXP{m-k}.

The special operators \OPR{DIVREM} and \OPR{DIVMOD} each return a pair of values,
the quotient and the remainder; \EXP{m \OPR{DIVREM} n} returns
\EXP{(m \div n, m \OPR{REM} n)} while
\EXP{m \OPR{DIVMOD} n} returns
\EXP{(\left\lfloor {m \over n} \right\rfloor, m \OPR{MOD} n)}.

Multiplication of a vector or matrix by a scalar is done with juxtaposition,
as is multiplication of a vector by a matrix (on either side).  Vector dot product
is expressed by `\EXP{\cdot}' and vector cross product by
`\EXP{\times}'.  Division of
a matrix or vector by a scalar may be expressed using `\EXP{/}'.

The syntactic interaction of juxtaposition, \EXP{\cdot}, \EXP{\times},
and \EXP{/} is subtle.
\See{operator-precedence} for a discussion of the relative precedence of
these operations and how precedence may depend on the use of whitespace.

The handling of overflow depends on the type of the number produced.
For integer results, overflow throws an \TYP{IntegerOverflow}.
Rational computations do not overflow.
For floating-point results, overflow produces \EXP{+\infty} or \EXP{-\infty}
according to the rules of IEEE 754.
For intervals, overflow produces an appropriate containing interval
~~~~

## [S34] explorations/compile-ladder/rung-library-numbers-comparisons/SKEPTIC.md, "Findings and fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-numbers-comparisons/SKEPTIC.md#Findings and fixes'`

explorations/compile-ladder/rung-library-numbers-comparisons/SKEPTIC.md:21-27, 2731 bytes, cut at 2500.

~~~~
## Findings and fixes

1. Defect, settled: DIVMOD raised IntegerOverflow where its pair fits (Library/FortressLibrary.fss:787 at eeb9ebc4d9, `((self - (self MOD b)) DIV b, self MOD b)`: `self - self MOD b` leaves the type's range at its least value with a positive divisor and at its greatest with a negative one). The section's step 1 gives that body, but the operators chapter, which fork N1 names as the bodies' source, defines `m DIVMOD n` as the pair of the floor of m/n and m MOD n (Specification/basic/operators/opr-overview.tex:139-140) and raises IntegerOverflow only for an integer result that overflows (:155). Fix 933c2d5238: the truncating quotient, stepped down by `self.one` where `self MOD b` and `self REM b` differ, with `self MOD b`; the step down cannot leave the range, since a remainder makes |b| at least 2. Test: three assertions added to tests/DivRemDivModWalk.fss. Failing on the worker's head: `echo "Expected failure: ..."; harness-one.sh $PWD/tmp/rung-library-numbers-comparisons/skeptic/h ProjectFortress/tests/DivRemDivModWalk.fss` at 06:23:23Z, tree eeb9ebc4d9: 'FortressException: IntegerOverflow' / 'FAILURES!!!'. Passing at 06:23:40Z: 'OK (1 test)'.
2. Defect, contested: strToFloat read a leading `+` as the digit -5 ('+1.5' is -48.5), where strToInt beside it, the precedent the worker's own commit message names ("as strToInt does"), strips it (Library/FortressLibrary.fss, strToInt, `elif s[0] = '+' then (1, false)`), and row 140's claim is that strToFloat "mis-parses a sign". Fix aa58ca3ef1: strToFloat strips a leading `+` too. Test: one assertion added to tests/StrToFloatWalk.fss. Failing on 933c2d5238: at 06:25:22Z 'FAIL: a RR64: -48.5 =/= a RR64: 1.5; strToFloat of +1.5, its leading plus read as the sign, as strToInt reads it' / 'FAILURES!!!'. Passing at 06:25:32Z with FlatTowerRungF and DivRemDivModWalk: 'OK (3 tests)'. Contested because fork N1 says "strToFloat reads a leading minus" and nothing on record names the plus: I chose the library's way.
3. Corrections, e642cdd967: REPORT.md cited comparison.tex:126-136 for the LEXICO table, which is at :166-178, and FortressLibrary.fsi:766 for ZZ's RSHIFT, which is at :773 on the worker's head; record.md's findings 1, 5 and 6 and its Revival change now state the DIVMOD body, the leading plus and the lines my fixes moved.

After my last fix, `ant testOneLibrary` on aa58ca3ef1 (e642cdd967 changes prose only): 'compile .../Library/FortressLibrary  OK', 'Tests run: 68, Failures: 0, Errors: 0', 
~~~~
