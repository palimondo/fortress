# Cold read of clean.txt: eight facts

Context used: `CLAUDE.md`, the `fortress-repo` core, and look-ups in its parts (not `revival-changes.md`, not `sources.md`). Nothing of the record was read. All eight entries are facts.

Two terms block or slow the reading in several entries, and are described once here:

- **"scratch floor F1 (F-497 ...)"** (F-499, F-513, F-516; plain "F1" in the Evidence of F-513 and F-516). Not in the skill. Two readings: a base build, not landed, on which the probes were built; or a lower bound of the time, as in "price floor". The gloss in F-499, "the floor of the unboxing probes", repeats the word and explains nothing. F-513 and F-516 give no gloss, only "with the product still boxed" and "whose product is boxed". I took it as a base build close to the tree, but not equal to it. What it changes against the tree is told only for one thing, a smaller leaf. Kind: unclear wording.
- **"leaf"** (F-499, F-513, F-514, F-515, F-517). Not in the skill. In F-499 the words "where the product stops its split" let me infer it: the library's matrix product splits recursively, and the leaf is the block, and the loop over it, where it stops. F-513, F-514, F-515 and F-517 say "the library's own leaf" and explain nothing, so an entry printed alone does not say what a leaf is. Kind: a concept of this library that I lack and could not find in the skill, and one phrase would supply it.

---

## F-495: `RR64`'s `^` at a `ZZ32` exponent, prelude against one library

**Established:** In compiled code, an `RR64` raised to a `ZZ32` value gives a result that differs in its last digits by the library that the program is compiled against. The compiler's prelude computes the power by repeated squaring and multiplying. The one library calls Java's `Math.pow` directly. Example: 0.85 to the 5 is `0.4437053124999999` with the prelude and `0.44370531249999995` with the one library.

**Conditions:** Only where the exponent is a `ZZ32` value. A numeral exponent beside an `RR64`, as in `x^3`, is an `RR64` and runs another declaration, so it is not concerned. The difference is the normal case: at nearly every power of 0.85 and 0.99 up to 1,000. That breadth comes from a Java copy of the prelude's body, not from Fortress runs.

**Consequence:** Do not assert the prelude's digits, nor that such a power equals the product written out, in a test that must hold under the one library. `compiler_tests/NumeralMostSpecificCompiled` holds such an assertion (`x^three = x (x x)` at 1.3). It passes against the prelude and fails against the one library, so it will turn red at the switch-over unless changed. The one library's form is the decided one (P-162), so the difference is no defect to repair in the library.

**Evidence:** The two values seen in one compiled run against each library (`PowProbe.fss`), the two declarations read in the code, a Java transcription for the breadth, and the test's run in the tests-move report.

**Could not resolve:**
- "a bare native binding at the prelude's header" (unclear wording, resolved by a look-up): I read it as "the body is only the native call, and the signature is the one that the prelude declares". "Header" is explained in `library.md`; "bare" is not. "At the prelude's header" could be misread as a place in the prelude file.
- The entry does not say outright which result is the right one, or what is to be done with the test. I inferred the first from P-162. It does not say who mends the test.
- Walk is not mentioned. I infer that walk gives the one library's digits, since it reads the same binding.

---

## F-499: No library matrix product in the compiled step has two `__DefaultMatrix` operands

**Established:** In the products that microGPT's training step makes through the library's matrix product, at least one operand is always either a transpose (`TransposedMatrix`, from `^T`) or a matrix view declared by the program's own vocabulary. The weights are such views: `PView` in C4, over one flat array of parameters, and `Window` in C5. C4 also multiplies two more views of its own. A step makes 47 products in C4 and 23 in C5. In only 5 (C4) and 7 (C5) are both operands the library's own, and then it is always a plain matrix by the transpose of a plain matrix.

**Conditions:** C4 and C5, compiled; the APL program was not counted. The share of the reads (61 % in C4, 72 % in C5 from a plain library matrix or the transpose of one) holds on the scratch build F1. In the tree the views' share is larger, which is inferred and not measured.

**Consequence:** An optimisation that is chosen only when both operands are `__DefaultMatrix` never runs in microGPT. One chosen when both are the library's layouts reaches 5 and 7 products. One that decides for each operand apart reaches most element reads. Library code cannot name the programs' views. So to read the weights' storage directly, either a view must offer its store through some interface, or the weights must be library matrices. The remaining way is to copy a view's elements out through `get` first.

**Evidence:** Runs of scratch builds that logged the operands' types at each product, and counted the reads over 20 steps.

**Could not resolve:**
- "scratch floor F1 (F-497, the floor of the unboxing probes)": see the top. The gloss is circular.
- `__DefaultMatrix` (a concept that I lack; not in the skill): I inferred the library's ordinary concrete matrix object, which holds its elements in a store. The entry calls it only "the library's own". `TransposedMatrix` is explained well enough.
- "F1's leaf is smaller than the tree's ..., so F1 reads the result ... back more often": understood only after working it out (each leaf adds into the result, so more leaves read it more often). "Leaf" is explained only through the gloss of F-506. Unclear wording, mild.
- "library matrix product": I read "a product computed by the library's own `mul`". Whether the 47 and 23 leave out products that a vocabulary computes itself, as C5's block-diagonal product (F-513), is not said.
- "gather a view through its `get`": I read "copy its elements into an array first". Mild.

---

## F-508: The steady training step takes about 10 ms at one thread

**Established:** At commit `b8fccfd90d`, compiled against the one library, one training step with the Adam optimiser after the JIT's warm-up takes 10.81 ms (C4) and 10.05 ms (C5) at one thread, and 11.79 and 10.85 ms at four. So four threads bring no gain, and by the medians they are a little slower. The step is about 96 (C4) and 89 (C5) times the pure-Java step (0.113 ms).

**Conditions:** The figure is the fastest of steps 100 to 300 of a run, and the median of that over five runs. It holds for that commit, the machine and boot of the measurement, and the default grain (16). The typical step is 10 to 22 % longer than the fastest. The ranges at one and four threads overlap, so "four are slower" is weak. The pure-Java figure was taken on another boot, so the ratios are rough. The APL program was not timed.

**Consequence:** Use about 10 ms as the size of the step. Do not read a change of the code out of a figure from another boot that differs by some 10 %: the unchanged code gave 11.80 and 11.02 ms on another boot. A comparison needs the old and the new code timed together.

**Evidence:** Measured by `perf-probes/naive-costs/run.sh <tree> steps` and its `table.py`; the later run in the yardsticks note.

**Could not resolve:** nothing that blocks. "By the medians of the five runs, the median step is ... longer than the fastest" needs two readings, because "median" is used for steps within a run and for runs. "Grain knob" is not in the skill by that name, but `FORTRESS_LOOP_CHUNK` is, so it resolves.

---

## F-513: `offset` slows a rank-2 subscript through C2's inlining limits

**Established:** On the compiled path, `a[i]` and `m[i,j]` go through the library's bounds check `offset` before the element is read, and the JVM then makes its own range check. The library's matrix product and its element-wise operations read by `get` and so skip `offset`. In microGPT's step all calls of `offset` come from subscripts in the programs' vocabularies. The check is costly at rank 2, and not for the few instructions that it runs. Per index it makes five calls that answer a `Boolean`, each with a new object. These calls use up HotSpot's budget for one compile, so other calls (the store's `get`, the arithmetic, the loop's body) are not inlined. And the innermost Booleans lie too deep to be inlined, so they are really allocated.

**Conditions:** Removing the test took 0.6 to 1.3 ms (10 to 18 %) off C5's step at one thread, and nothing measurable off C4's. That holds on two scratch builds whose matrix product works on unboxed numbers. With the product still boxed there was no gain. By F-514 the tree has it boxed today. The inlining was read for C5 only, one run for each variant, JDK 25. At four threads there is no clear figure. That the two effects are the cause is inferred, and they were not timed apart.

**Consequence:** Taking `offset` out of the library product's reads gains nothing: it is not there. The place to work on is the rank-2 check in subscripts, and its number and depth of Boolean calls, not its byte count. Expect a gain only once the product is unboxed. Do not take "removing the test" as the most that can be won: the plain form of F-514 won 0.3 ms more. Do not compute a cost per call and carry it to another site.

**Evidence:** Calls counted in runs, their sites sampled, subscripts read in the code; C2's inlining log and allocation recordings; paired timings.

**Could not resolve:**
- "scratch floor F1" and "the library's own leaf": see the top. No gloss here for either.
- "with plain element access (no volatile access and no transaction test)" beside "So the store's `get`, the arithmetic and the transaction test stay calls": the second scratch build is described as having no transaction test, and then the transaction test stays a call in the product of `Blocks`. Either the plain access is only in the library's leaf, and `Blocks` keeps the ordinary access, or the second sentence is about the first build only. I take the former. Unclear wording.
- The title states the cause as a fact, and the Limits say that it is inferred. A reader of the title alone takes it as shown.
- "one index costs five calls": works out against `NOT (0 <= c < s)` with `<=` as `NOT (b < self)`. Clear.
- "C2" is never said to be HotSpot's optimising compiler. I know it from Java; the skill does not name it.
- That the tree's product is boxed today, which decides whether the fact matters now, must be taken from F-514 or F-515.

---

## F-514: `offset` with plain `<` tests

**Established:** The three bounds checks (ranks 1 to 3) can be written without the chained comparison: test `a < b0`, then test `c < s0`, each with its own `oops`. This keeps the error's text, the order in which the dimensions are checked, and the `IntegerOverflow` of the subtraction. It makes C5's step 16 and 20 % shorter on the two scratch builds, at least as much as dropping the test (10 and 18 %). The tree still has the slower form.

**Conditions:** Compiled path, one thread, the two scratch builds of F-513, whose product is unboxed. Not timed with the boxed product that the tree has. There removing the test gained nothing, so no gain is to be expected yet. C4 does not change measurably. Walk's time was not measured.

**Consequence:** The change is a library edit, ready as `offset-plain.patch`, and by the probe's reading P-190 allows it, because the compiler names nothing. That is a reading, and no decision of the curator. Whoever makes it aims at fewer and shallower Boolean calls, not at fewer bytes, and adds a test of the out-of-range error, since no test holds it. A rule of the code generator that compares `ZZ32` as `int` is the weaker way, and it writes into the compiler how the library defines `<=`, `>` and `>=`.

**Evidence:** Paired timings; the quick checks' output unchanged at one and four threads; `OffsetErrorCheck.fss` passes on both paths; a search for the error's text in the tests.

**Could not resolve:**
- "it left the check costing 0.5 to 0.6 ms with the library's own leaf, in every round, and nothing measurable with the Java loop": two readings. (a) With the Java loop the check then costs nothing measurable, so there the rule does as well as the plain form. (b) With the Java loop the rule gained nothing measurable. The grammar gives (a), but "gains less" before it leads to (b). Unclear wording.
- "the library's own leaf": see the top.
- Whether the plain form is to be built, and who decides, is not said. I read it as open.

---

## F-515: `FBoolean.make` with two Booleans made once

**Established:** The one library's runtime class `FBoolean` makes a new object for every Boolean. The prelude's class of the same name, the team's, already hands out one of two fixed objects. Doing the same in the one library's class made C5's step 0.7 to 1.2 ms shorter, of 5.6 and 7.1 ms. C4 did not change measurably. The gain is largely the same gain as that of the plain bounds check (F-514). Both together gave more than either alone only on the build with the Java loop, 1.3 ms.

**Conditions:** Compiled path, one thread, on the two scratch builds with an unboxed product. Not timed with the boxed product that the tree has. Not in the tree: a scratch class was measured.

**Consequence:** The change belongs in `src-one`'s `FBoolean` alone, since `src`'s has it. It serves every Boolean of every program, and no program can see it (`SEQV` compares Booleans by value). Do not add its gain to that of F-514.

**Evidence:** Paired timings of the scratch class, the quick checks' values unchanged; the two classes read in the code. That no program can see it is by reading, not by a run.

**Could not resolve:**
- "both changes together ... took 1.3 ms off with the Java loop": whether this is more than each alone is not said, since F-515 does not divide its 0.7 to 1.2 ms between the builds. I inferred "more" from the contrast with the next clause. Mild.
- "the library's own leaf": see the top.
- The title says that C5 "is faster where `FBoolean.make` answers one of two Booleans", which can be read as a state of the tree. The second sentence corrects it.

---

## F-516: The static sizes prove 55 % of C5's and 77 % of C4's `offset` calls in range

**Established:** For more than half of the calls of the bounds check, the sizes in the arrays' types are enough to know that the index is in range. Two rules would show it. (1) The index is bound by a range written with the array's own size, as `j` of `for j <- 0#c` for a matrix of `c` columns: 7 % of C5's calls, none of C4's. (2) The index is the parameter of a function given to a tabulating factory of the array's size: the rest, so about 48 % in C5 and all 77 % in C4. Nothing in the tree uses either rule.

**Conditions:** The sites were classified by hand; no proof is built. Rule 2 rests on a promise that no text of the tree makes: that a tabulator calls its function only with indices in range. The gain (1.1 ms, 19 % of C5's step) was seen with those sites rewritten by hand, with the product as one Java loop, at one thread, and it is clear only by the fastest step, not by the median step. C4 gained nothing measurable, and neither did the build with the boxed product.

**Consequence:** Such a proof has to be made in the checker, since the later stages see only a call of a function with an index. It needs a new kind of fact, that a function literal's parameter lies in a range. A table of the library's tabulators is refused (P-190). A rule that trusts `(lo#n).loop` waits for the curator: a review reads P-190 as covering it, but ranges are in the specification. An index type that carries its range would need no name in the compiler, and is neither built nor measured. So a worker builds none of the three without a decision.

**Evidence:** Calls counted on F1; paired timings at one thread, with the quick checks' values unchanged; the desugaring read in the code; the array-design review for the three ways.

**Could not resolve:**
- "scratch floor F1": see the top.
- "about as much as removing the test of every call took in the same session" (1.1 ms, 19 %, with the Java loop) beside F-513 and F-514, where removing the test took 10 % with the Java loop, if F-514's "10 and 18 %" keeps the order of its builds. I take it that the sessions differ. The entry does not say so, and a reader who holds both figures cannot tell which one is right.
- "in each of 7 rounds by the fastest step, and mixed by the median step": I read "some rounds faster, some slower, if a run is judged by its median step". Terse.
- "reads P-190's words as reaching it": "as covering this rule too". Understood on the second reading.
- "compiled calls": calls counted at run time, or places in the code. I take the former, since the Evidence says "the calls counted on F1".
- "suffice to prove" in the title is stronger than the body, where rule 2, most of the share, also needs the unstated promise.

---

## F-517: When C2 removes the JVM's range checks from the matrix product's inner loop

**Established:** HotSpot drops its own array range checks from the product's inner loop only if three things hold together: the strides are constants in the code, the loop counters are Java `int`s, and the elements are read and written plainly (not volatile, no transaction test). Neither an exactly sized `double[]` nor a length test before the loop helps. The removal itself gains almost nothing. The gain lies in two of the things that it needs: plain access took 1.2 to 1.9 ms off the step, and `int` counters after it 0.5 to 0.7 ms.

**Conditions:** `RR64` matrices, JDK 25, two scratch builds, machine code read from one run for each variant. The leaf's timings are three rounds at one thread. Even with all three things, only instances whose operands always come in one layout lose the checks: 3 of 13 in C5 and 5 of 15 in C4. An instance that also reads a program's view keeps them. `int` counters gained only together with index arithmetic on `int`s. With their operators still boxed they make the step slower.

**Consequence:** Do not work for the removal of the JVM's checks as such, and do not pad or trim arrays for it. Plain access is worth more, but it gives up the volatile access and the transaction test, and that is the curator's decision (F-498). Neither scratch build may be landed as it is: both name library functions or classes, which P-190 rules out. The general way is to let C2 work on ordinary compiled Fortress code, in which the class loader already writes the sizes as constants. Nobody has measured whether strides that come from there are enough.

**Evidence:** HotSpot's machine code of the loops, a timer around the Java loops, paired timings.

**Could not resolve:**
- "C2's own rules on code that the language compiles": I read "no special rule of ours; C2's ordinary optimisation, applied to the bytecode that our compiler writes for any program". Unclear wording.
- "strides that come from such general reads": "such general reads" points back to "a size read as a value (F-129)". Found on the second reading.
- "plain access took 1.2 to 1.9 ms off the step, and `int` counters after it 0.5 to 0.7 ms": of which program, C4 or C5, is not said.
- "the library's own leaf": see the top. "Its strides are values of the run" means values known only at run time. Clear in context.
- The heading words "on N" and "slice H's pass" in the Detail are names of the probe that the entry does not explain. They do not matter for its meaning.

---

## For all eight

- The Detail and Evidence paths (`perf-probes/...`, `compile-ladder/...`, `reviews/...`, `java-baseline/...`) leave out `explorations/`, while F-499 and the skill's queries write it out. Mild: the folder can be guessed.
- "Round" (of a paired timing) and "the spread" (of the rounds' results) are not explained in the entries or in the parts that I read, but are understandable.
- Only F-508 names the commit that it measured.
