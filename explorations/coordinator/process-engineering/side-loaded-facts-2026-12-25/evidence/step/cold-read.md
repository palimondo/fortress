# Cold read of `clean.txt`

Read with `CLAUDE.md`, the core of the `fortress-repo` skill, and look-ups in its `references/` (not `revival-changes.md`, not `sources.md`). Nothing else was opened. All eight entries are facts.

Each point under **Could not resolve** is marked: *wording* (unclear text), *concept* (a term that I lack and that the skill does not give), or *gap* (the entry leaves out something that the reader needs next). "Minor" means that I guessed the sense and am fairly sure of it.

## For all eight entries

- Detail paths (`compile-ladder/...`, `perf-probes/...`, `reviews/...`, `java-baseline/...`) name no root, while F-499 also cites `explorations/run-c4/...` in full. I take the root as `explorations/`. Minor, *wording*.
- C2, HotSpot, inlining, allocation and volatile access I know from the JVM. Neither the entries nor the skill explain C2 (HotSpot's optimising compiler). Minor, *concept*.
- F-513, F-514, F-515, F-516 and F-517 measure on two scratch builds whose step takes 5 to 7 ms. The tree's step takes about 10 ms (F-508). Only F-513 and F-516 say what happens where the product is still boxed (on F1: no gain shown). F-514 and F-515 say nothing about a gain on the tree as it stands.

## F-495: `^` of an `RR64` at a `ZZ32` exponent

- **Established:** On the compiled path, `x^n` with `x: RR64` and `n: ZZ32` can differ in the last bits between the two libraries. The compiler's prelude multiplies repeatedly (square and multiply), and the one library calls Java's `Math.pow`. For 0.85 to the 5th: `0.4437053124999999` (prelude), `0.44370531249999995` (one library). The difference is the usual case, not an exception.
- **Conditions:** The compiled path, exponent of type `ZZ32`. An exponent written as a numeral beside an `RR64`, as in `x^3`, is an `RR64` and goes to another declaration, so the fact does not cover it. That the difference is common was computed with a Java transcription of the prelude's body, for the bases 0.85 and 0.99 and exponents up to 1,000.
- **Consequence:** A test must not assert the prelude's digits for such a power, nor that the power equals the written-out product to the bit: it fails against the one library. `compiler_tests/NumeralMostSpecificCompiled` does so (`x^three = x (x x)` at 1.3), passes against the prelude, and failed in its one run against the one library.
- **Evidence:** One compiled run against each library gave the two values (`PowProbe.fss`). The two declarations were read in the code. The failing test was run once.
- **Could not resolve:**
  - *Gap:* what to do with `NumeralMostSpecificCompiled`. The entry does not say whether its assertion is to be changed, or whether the one library's digits are the right ones. "P-162, the decision on such bindings" names the decision but not its content, so I cannot tell whether `Math.pow` is decided or only present.
  - "a bare binding of `Math.pow`": I read it as a declaration whose whole body is `builtinPrimitive(...)`, with no correction of the result. Minor, *wording*.
  - "beside the report": the report is named only in the next sentence. Minor, *wording*.

## F-499: the operand types of microGPT's compiled matrix products

- **Established:** In a compiled training step, no matrix product that goes through the library has two plain library matrices (`__DefaultMatrix`) as operands. At least one operand is a transpose (`TransposedMatrix`, from `^T`) or a matrix view that the program declares in its own vocabulary. The weights are such views: `PView` in C4, `Window` in C5. C4 makes 47 products a step, C5 23. In 5 (C4) and 7 (C5) of them both operands are the library's own: a `__DefaultMatrix` by a transpose of one.
- **Conditions:** C4 and C5 only, not the APL program. The shares of the element reads (61 % and 72 % are of a `__DefaultMatrix` or of the transpose of one) hold on the scratch build F1. In the tree the views' share is larger, which is inferred.
- **Consequence:** An optimisation chosen by "both operands are `__DefaultMatrix`" reaches nothing. One chosen by "both operands have one of the library's two layouts" reaches 5 and 7 products. One that chooses for each operand apart reaches most reads. The library cannot name the views. So a product that reads the weights' store directly needs views that expose a store, or weights that are library matrices. Otherwise it gathers a view through its `get`.
- **Evidence:** Runs of scratch builds that logged the operands' types at each product and counted the reads over 20 steps.
- **Could not resolve:**
  - "the scratch floor F1 (F-497, the floor of the unboxing probes)": *wording*. "Floor" is explained neither here nor in the skill. It could be the base build that the probes compare with, a lower bound of the time, or a build with the minimal change. From F-513 and F-516 I learn that F1's product is boxed. The entry does not say how F1 differs from the tree, apart from the leaf.
  - "F1's leaf": I took it as the block at which the recursive split of the product stops, from "where the product stops its split". Minor, *wording*.
  - "the library's two layouts": they are not listed. I take them as `__DefaultMatrix` and the transpose of one. Minor, *wording*.
  - "The other reads go through the programs' views", but at least one operand can also be a transpose of a view. I assume that this counts as a view. Minor.

## F-508: the time of the steady training step

- **Established:** At commit `b8fccfd90d`, compiled against the one library, a warmed-up training step with Adam takes about 10 ms at one thread: C4 10.81 ms, C5 10.05 ms. At four threads it takes 11.79 and 10.85 ms, so four threads do not help. That is about 96 and 89 times the pure-Java step (0.113 ms).
- **Conditions:** The number is the median over five runs of the fastest step among steps 100 to 300. The loop grain is the default, 16. The APL program was not timed. The Java baseline is from another boot. The five runs' ranges overlap between one and four threads. A run's median step is 10 to 22 % longer than its fastest.
- **Consequence:** This is the figure for the compiled speed at that commit. A timing from another boot that differs by about 10 % does not by itself show a change of the code: the same code gave 11.80 and 11.02 ms on another boot. A comparison has to use the same statistic (fastest step, median of five).
- **Evidence:** Measured with `perf-probes/naive-costs/run.sh <tree> steps` and `table.py`.
- **Could not resolve:** nothing that blocks. "Boot" is a start of the machine (the skill, `records.md`). "Grain knob" reads from `FORTRESS_LOOP_CHUNK`, which the skill explains.

## F-513: why the bounds check `offset` costs

- **Established:** On the compiled path, `a[i]` and `m[i,j]` first run the library's bounds check `offset`, then `get`, and the JVM checks the store's range again. The check is dear at rank 2. Its own instructions are not the cause: its comparisons are many calls on boxed values, each answering a new `Boolean` object, and they use up C2's limits. So other code around the subscript is no longer inlined, and Booleans are allocated. Removing the test took 0.6 to 1.3 ms (10 to 18 %) off C5's step, and nothing measurable off C4's.
- **Conditions:** Two scratch builds in which the matrix product is unboxed. With the product boxed (F1), no gain shows. One thread; four threads give no clear figure. The inlining was read for C5 only, on JDK 25. That the two effects make the cost, and that it lies at rank 2, is inferred.
- **Consequence:** The library's matrix product and element-wise closures read by `get` and never run `offset`, so taking `offset` out of the product gains nothing. The calls come from subscripts in the programs' vocabularies. A cheaper test can gain more than the removal of the test did (F-514). Do not multiply a cost per call by a number of calls at another site.
- **Evidence:** Calls counted on F1 with their sites sampled, subscripts read in the code, C2's inlining log, allocation recordings, paired timings.
- **Could not resolve:**
  - The title and first sentence, "costs a rank-2 subscript by what its test brings into C2's compile": *wording*. "Costs a subscript by" can be read as "costs a subscript" or "its cost is measured by". I understood it only after "How it works".
  - "one index costs five calls that answer a `Boolean`": *wording*, and I cannot make the count certain. For `0 <= c < s` I count `<=`, the `<` inside it, `NOT`, the second `<` and `AND`: five. But F-514 gives the tree's form as `if NOT (0 <= c < s)`, and the outer `NOT` makes six. If `<=` only hands on the object of its `NOT`, there are five new objects but six calls. The entry does not say which five it means. `AND` is mentioned only in F-514.
  - `c` and `s` in `0 <= c < s` are not named. From F-514: `c` is the index less the lowest index, `s` the size. Minor, *wording*.
  - "C5's block product": *wording*. By the sentence that every call of `offset` comes from the vocabularies, it must be a function of C5's vocabulary and not the library's product or its leaf. The entry does not say so, and "block" suggests the leaf.
  - "the closure is not inlined into its loop": which closure is not said. I take it as the body of the block product's loop. Minor, *wording*.
  - "plain element access": explained only in F-517 (without the volatile access and the transaction test). In this entry a reader can take it for ordinary array access. *Wording*.
  - "one run a variant": the variants are not introduced here. I take them as the builds with different forms of `offset`. Minor, *wording*.

## F-514: `offset` written with plain `<` tests

- **Established:** The three `offset` checks (ranks 1 to 3) can be written with two plain `<` tests for each index, without `<=`, `NOT`, `AND`, a chained comparison or a numeral. They then raise the same error in the same order, and the compiled program is as fast as with no test at all: 16 and 20 % off C5's step, against 10 and 18 % for the removal.
- **Conditions:** Measured on the two scratch builds of F-513, at one thread. C4 shows no change beyond the spread. Walk's time under the plain form is not measured. The tree still has the other form.
- **Consequence:** If the check is made cheaper, write the plain form in the library: what counts is fewer and shallower calls that answer a `Boolean`, not fewer bytes and not the avoided tuple. By the probe's reading, P-190 does not forbid it. A rule of the code generator that compiles `ZZ32` comparisons as JVM comparisons gains less, and writes into the compiler how `ZZ32`'s `<=`, `>` and `>=` are defined. No test of the tree asserts the out-of-range error, so a worker who changes `offset` has to add one.
- **Evidence:** Paired timings; the quick checks' values the same to the bit at one and four threads; `OffsetErrorCheck.fss` passes on both paths.
- **Could not resolve:**
  - *Gap:* whether the plain form is to be landed, is waiting for the curator, or is only a result. "By the probe's reading P-190 ... does not reach it" sounds like an open point, but nothing says who confirms it.
  - "it left the check costing 0.5 to 0.6 ms with the library's own leaf, in every round, and nothing measurable with the Java loop, since `AND`, `NOT` and the Booleans stay": *wording*. The reason explains the cost that is left, but stands after "nothing measurable", where it seems to explain the opposite. Also, "gains less" then holds for one of the two builds only.
  - `a`, `b0`, `c`, `s0` are not named. I take them as the index, the lowest index, their difference and the size. Minor, *wording*.
  - "the library's own leaf unboxed": the leaf is not explained in this entry either. See F-499. Minor, *wording*.
  - "does not reach it" in "P-190 ... does not reach it": I read it as "does not forbid it". Elsewhere in these entries "reach" means "applies to a product". Minor, *wording*.

## F-515: `FBoolean.make` answering one of two objects

- **Established:** The one library's run-time class `FBoolean` makes a new object for each Boolean. If it answers one of two objects made once, as the prelude's class of the same name does already, C5's step gets 0.7 to 1.2 ms faster on the two scratch builds of F-513. C4's does not change beyond the spread.
- **Conditions:** The compiled path, one thread, the two scratch builds (steps of 5.6 and 7.1 ms). The gain overlaps with the plain tests of F-514: together they took 1.3 ms off with the Java loop, and with the library's own leaf no more than the plain tests alone.
- **Consequence:** Only the class in `ProjectFortress/src-one/` would change. The change serves every Boolean of every program, so it is no special case for microGPT. By reading, no program can see it, because `SEQV` compares Booleans by value. Do not add its gain to that of F-514.
- **Evidence:** Paired timings of a scratch class (`boolean-canon.patch`), the quick checks' values unchanged, the two classes read in the code.
- **Could not resolve:**
  - The title "microGPT's C5 is faster where ..." names no condition, but the gain was seen only on the two scratch builds. Whether it holds on the tree, whose product is boxed, is not said, neither in the title nor under Limits. *Wording* or *gap*.
  - *Gap:* whether the change is to be made. As in F-514, the entry gives the state (not in the tree) only by its present tense.
  - "The two objects took 0.7 to 1.2 ms off": on first reading, "took" sounds like a cost. Minor, *wording*.

## F-516: what the arrays' static sizes prove about `offset`

- **Established:** For 55 % of C5's and 77 % of C4's calls of `offset`, the array's size in its type is enough to show that the index is in range. Two rules would show it: the index is the variable of a range written with the array's size (`j <- 0#c`), or it is the parameter of a function given to a tabulating factory of the array's size (`tabulatedVector[\T,n\]`). Nothing in the tree applies either rule.
- **Conditions:** The sites were classified by reading. No proof is built. The second rule, which gives most of the share, rests on an unstated promise, that a tabulator applies its function only to indices in its range. Rewriting the proven sites by hand to `get` took 1.1 ms (19 %) off C5's step with the product as one Java loop, and nothing measurable off C4's. On F1 no gain is established. One thread.
- **Consequence:** The proof cannot be made in the code generator or the class loader. A table of the library's tabulators in the checker is refused (P-190). A checker rule that trusts `(lo#n).loop` is open and for the curator. An index type that carries its range, with an unchecked subscript chosen by overloading, names no library function, and is neither built nor measured. So a worker builds none of the three now.
- **Evidence:** Calls counted, paired timings at one thread, the quick checks' values unchanged, the desugaring read in the code.
- **Could not resolve:**
  - The title, "The arrays' static sizes prove ...": it reads as if the tree makes the proof today. The text corrects it at once. Minor, *wording*.
  - "The code generator and the class loader cannot make such a proof, since they see neither the range nor the subscript: before the checker runs, ...": *wording*. The rewriting happens before the checker, so by this reason the checker does not see them either. Yet the next sentences plan the proof in the checker. The entry does not say what the checker has and the code generator lacks.
  - "By the first rule the checker would hold a fact about a function literal's parameter": the sentence stands alone. I cannot tell whether it is an objection, a requirement or a description. *Wording*.
  - "the array review": it has no gloss where it first stands. It is the file that Detail names last. Minor, *wording*.
  - "in each of 7 rounds by the fastest step, and mixed by the median step": I read it as: compared by each run's fastest step, every round gains, and compared by its median step, some rounds gain and some lose. Minor, *wording*.
  - Removing the test of every call took 0.6 ms or 10 % with the Java loop (F-513, F-514), and here removing the calls at the proven sites alone took 1.1 ms or 19 % on the same build. The entry does not explain that the part gains more than the whole. I guess that `get` also saves the call, the subtraction and the tuple. *Gap*.
  - "tabulator" is not defined, but its example and the skill (`library.md`, "The factories that take a function") make it clear.

## F-517: when C2 removes the JVM's range checks in the product's inner loop

- **Established:** In a compiled matrix product, C2 drops the JVM's range checks from the inner loop only if the strides are constants, the loop counters are `int`s and the elements are read by plain access. An exactly sized `double[]`, or a test of the lengths before the loop, does not help. The removal itself gains next to nothing (under 0.1 ms of a step of about 5 ms). What gains is what it needs: on the library's leaf, plain access 1.2 to 1.9 ms, then `int` counters 0.5 to 0.7 ms.
- **Conditions:** `RR64` only, JDK 25, two scratch builds, the machine code of one run a variant, the leaf's timings from three rounds at one thread. The conditions are necessary, not sufficient: on the library's leaf only 3 of 13 (C5) and 5 of 15 (C4) instances lost their checks. The counters gain only if the index arithmetic is on `int`s too. With boxed operators, `int` counters make the step slower.
- **Consequence:** Do not work for the removal of the range checks as a goal. Plain access gives up the store's volatile access and transaction test, which is the curator's to decide (F-498). Neither scratch build may be landed, because both treat named library code specially (P-190). The general way is to let C2 work on code in which the class loader has written the sizes as constants. The strides that this gives are not measured.
- **Evidence:** HotSpot's machine code of the loops, a timer around the Java loops, paired timings.
- **Could not resolve:**
  - "the instances whose two operands have one layout": *wording*, two readings. (a) Both operands have the same layout. (b) Each operand has a single layout, so that the reads in that instance are not mixed. F-499 says that the products of two library matrices are always a `__DefaultMatrix` by a transpose, which speaks against (a). The entry does not say why the other instances keep their checks, so the text does not settle it.
  - "the copied loops are keyed to `Matrix`'s `mul`": I read it as: the loader recognises `mul` by name and copies the loops in. Minor, *wording*.
  - "with the sizes that the class loader writes into every instance as constants (F-129, a size read as a value)": I cannot tell whether the class loader does this today or would do it in the general form. The skill says that the loader puts the static arguments into the copied template, which suggests today. Minor, *wording*.
  - "on N" and "slice H's pass" in Detail are section titles with names of the probe. They do not block the search for the section. Minor.
