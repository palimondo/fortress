# The prelude's harvest, and the switch-over's remaining work

<!-- Probe of 2026-12-11 for plan 41, by an Opus worker, on f3a61e53ab. It lists every design in the compiler's prelude, and in the compiled run time's knobs that the prelude's code reads, that the one library lacks or does differently: who wrote each and when, whether it is the team's later word, whether the record decides it, and whether microGPT's path touches it. It then sizes the switch-over's remaining work in rungs, with the mechanical parts set apart from the curator's decisions. It is a reading, with two runs: a power on both libraries, and 40 sampled compiled tests under the one library. -->

## The two answers

### 1. The harvest

The prelude's four files hold **27 designs of the team that the one library lacks or does differently** (section 1), counting the one run-time knob that their code reads. The files are `Library/CompilerLibrary.fsi` and `.fss`, `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi` and `.fss`, `Library/CompilerAlgebra.fsi` and `.fss`, and `Library/CompilerSystem.fsi` and `.fss`. They also hold 12 pieces of text with nothing to take: the revival's own copies, and the team's stubs (section 1.4).

**microGPT's path touches 8 of the 27.** In order of need:

1. **H1. The grain, read at run time.**
   - **The prelude.** Its `parloop` takes its chunk from `FORTRESS_LOOP_CHUNK` when the program runs (Flood, 2011-11-10).
   - **The one library.** A constant grain of 16, and its matrix product splits to single elements.
   - **The specification.** A block size for each generator.
   - **Steele, 2015.** He spoke of a "dynamic choice" at run time.
   - **Status: open.** Decision **D1**.
2. **H2. `RR64`'s power at a `ZZ32` exponent, by repeated squaring** (Maessen, 2009; Steele, 2011).
   - All three programs' Adam steps call it.
   - The one library uses `Math.pow`.
   - **Status: decided by P-162.** It is a bootstrap by its own commit's words.
   - **Measured here.** The two answer different last bits at the model's own betas: `0.85^5` is `0.4437053124999999` on the prelude and `0.44370531249999995` on the one library.
3. **H3. Deterministic parallel random numbers** (Alvis, 2012).
   - The model draws no random number.
   - The design's run-time half, the pedigree, runs in the constructor of every task that the model forks.
   - **Status: open.** Decision **D2**.
4. **H4. `CompilerSystem` against `System`.**
   - **Status: settled** by review-queue item 319 and F-293. PLAN:67 still asks the question.
5. **H5. `nanoTime` answering `RR64`.**
   - The model's timing line needs the one library's `ZZ64`.
   - **Status: nothing to take.**
6. **H6. `ZZ32Vector`**, the team's unboxed `int[]` behind a library trait (Flood, 2011).
   - It is the precedent for P-84's stores.
   - **Status:** P-84 decides the direction, and P-85 leaves the design open.
7. **H7. `fail(s): Zilch`.**
   - **Status: weighed** by the foundations review. The one library's generic `fail` serves the model's vocabulary.
8. **H8. `BIG MAX` with an identity.**
   - **Status: decided** by P-78 and F-60.
   - The model's maxima are never empty.

**The other 19 are off the model's path.**

- The record decides 9, or the one library already has them (H19 to H27).
- **10 are open:**
  - **D3**, the team's late compiler-world vocabulary: H10 to H17. These are `<<`, `>>` and `<<<`, `floorAverage` and `ceilingAverage`, `CONVERSE`, `MINNUMMAX`, the constants, three `String` methods and `IntegerDomainError`. Four of the team's compiled tests use some of them.
  - **D4**, R-348's saturating test lines (H9), which have no target in the one library until R-797.
  - H18, the unchecked cast failure, which waits on R-352.

### 2. The switch-over's remaining work: about 13 to 16 rungs

About 8 to 9 of them are mechanical (section 2).

| part | rungs | kind |
|---|---|---|
| (a) the names switch | 1–2 | mechanical |
| (b) N5 | 2 | one mechanical; the second holds PLAN's open point |
| (c) the library order and tracks | 1 | mechanical |
| (d) `CompilerSystem`'s 28 programs | 1 | mechanical |
| (e) the compiled tests | 3–4 | two mechanical; D3 and D4 |
| (f) R-381 and R-383 | 1 | mechanical |
| (g) R-320 | 1 | P-33's design; the run does not need it |
| (h) R-813 and R-814 | 1 | |
| (i) PLAN's other step-4 lines | 2–3 | two hold decisions already on PLAN |

**The compiled tests, measured and read.**

- 1,252 `.test` files on three tracks run against the prelude today.
- By reading, 90 of their programs use a name that only the prelude declares.
- Measured, **38 of 40 sampled tests pass under the one library as written**. One fails at `CompilerSystem`. One fails at R-343, a name collision that no reading of the prelude predicts, and that R-343's row records under walk only.
- R-348's respelling is 10 run files and 126 lines, not PLAN:59's "at least 48 compiler tests". About 65 of those lines assert saturation, which has no target until R-797.
- The gate's step 7 lists 110 programs of the interpreter's suite that run compiled under the prelude only.
- The 549 `XXX` tests were not run.

## 1. The harvest

### 1.0 How each item was judged

- **The one library** is walk's library, which `fortress compile` reads with `FORTRESS_LIBRARY=one`. Each one-library citation is at f3a61e53ab.
- **Who wrote a line and when:** the oldest hit of `git log --follow -S'<text>' -- <file>` (section 5, command 1).
  - A date marked *(snapshot)* is the line's first appearance in one of the conversion's parentless snapshot commits (`e177c3e2c2`, `4180a0dace`), so the line may be older.
  - Such a snapshot's message still names the work (`research/authorship.md`; `explorations/reviews/foundations/prelude-lens.md`, section 5).
- **"Later word"** applies P-26:
  - the later date on the point at issue wins, where the team built the code alike for all its types, or stated its rule in a commit message, a comment or the checker;
  - a stub, or a workaround of a limit, serves only the implementation.
- **"Record"** is what `explorations/coordinator/tools/facts-extract.sh` finds. Its `positions:` and title queries were run on each item's words, and POSITIONS and FACTS were also grepped for them (section 5, command 2).
- **"microGPT"** means a model line or vocabulary line of one of the three programs that reaches the design: C4 (`explorations/run-c4/src/`), the APL program (`explorations/apl/mg/`) or C5 (`explorations/run-c5/fable/`).

### 1.1 On microGPT's path, in order of need

**H1. The loop's chunk, read from the run time (`FORTRESS_LOOP_CHUNK`).**

- **What it does.**
  - `parloop` (`Library/CompilerLibrary.fss:357-369`) halves a `ZZ32` range at its midpoint into `do … also do … end`. The brief cites `:326-339`, but `:326` is the debugging `__loop`, which prints "BLAP!".
  - It runs a block in sequence (`countedseqloop`, `:371-379`) once `jLoopChunk() >= hi-lo` (`:358-359`), that is, a block of at most chunk + 1 elements.
  - `jLoopChunk` is `nativeHelpers/runtime.java:26`, `FortressExecutable.loopChunk`. That is the environment variable `FORTRESS_LOOP_CHUNK`, default 1 (`runtimeSystem/FortressExecutable.java:28`, `:53-57`). So by default the split stops at blocks of two.
  - Only `loop`, the `for` loop, reads the chunk. A reduction or a comprehension goes through `gen` (`:381-396`), which splits to single elements and joins as `r.join(gen(…), gen(…))`. Those halves never fork, since the parallelism analyzer skips every call written in the prelude (R-982).
- **Who and when.**
  - The halving `parloop`: Maessen, `e4e630756d`, 2009-08-18.
  - `countedseqloop`: Maessen, `78afd97692`, 2009-10-07.
  - The chunk: Christine Flood, `7caf58ad9d`, 2011-11-10, "Added parameter for loop chunking". Flood owned the run time's fork/join work (`research/authorship.md:46`).
- **The one library.**
  - A constant `grainSize` of 16 (`Library/RangeInternals.fss:18-20`), the revival's (`76b21f4981`, 2026-11-10; P-175). It is read by both `loop` and `generate` of the parallel scalar range (`:1341-1380`), which split at a power-of-two boundary (Maessen, 2008, `ec62365b16`).
  - A strided range splits to single elements (F-350).
  - The matrix product `mul` recurses to single elements (`Library/FortressLibrary.fss:3142-3199`).
  - Nothing reads `FORTRESS_LOOP_CHUNK`.
- **The specification.** Its `BlockedRange(lo, hi, b)` runs a block of at most `b` elements in sequence and halves a larger one, with `b` a value of each generator (`Specification/advanced/parallelism-locality/defining-generators.tex:70-85`; `SpecData/examples/advanced/Generators.GeneratorDefn.fss`, copyright 2008–2009).
- **The team's word after the repository.** In his Google Tech Talk of 2015 (`research/extracts/SteeleGoogleTechTalk2015-extract.md:237-245`), Steele asks for:
  - "parallel near the root, sequential at or near the leaves";
  - "arrays at the leaves";
  - a "dynamic choice between sequential processing and recursive subdivision when iterating an integer range — 'This is something we were experimenting with in Fortress'".
- **Later word.** On the point "where the grain comes from", Flood's 2011 knob is the team's latest code, after the 2008 range and the 2008–09 example. Her commit message states it, so it counts under P-26. It was built for one method of one generator, though, not alike for all, and its default of 1 is no grain. So the later word is a grain chosen at run time, not its value. Steele's 2015 talk points the same way.
- **Record.**
  - P-175 decides that the one library's parallel range stops at a grain, and F-350 holds 16.
  - PLAN's phase 6 leaves "the grain's value, his 'right forking constants'" to a measurement on compiled reductions at one and four threads (review-queue item 500).
  - F-356 measured, in a Java model of the model's step, that the library's grains cost 19 to 80 times the plain loops, and 1.4 to 4.8 times with the product stopped at blocks of 16.
  - The record does not decide whether the grain is a constant, a run-time knob, a dynamic choice or a value of each generator, nor whether `mul` and the strided range take it.
  - No POSITIONS or FACTS title holds "chunk". F-350 states the prelude's `FORTRESS_LOOP_CHUNK` as a fact only.
- **microGPT.** Yes, first. It reaches every `for` over `0#r` (`explorations/run-c4/src/FlatArrays.fss:123`, `:136`, `:146`), every `tabulate`, `SUM` and `BIG MAX`, and every matrix product. F-356 finds the product's missing grain the largest part of the cost.
- **Open: decision D1.**

**H2. `RR64`'s power at a `ZZ32` exponent, by repeated squaring.**

- **What it does.** `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:918-933` squares the base and halves the exponent. A negative exponent takes the reciprocal, with a special case for the most negative `ZZ32` (`:930`, "Screw case").
- **Who and when.**
  - The squaring: Maessen, `116e5e6fa2`, 2009-08-21, whose message says "ZZ32 and RR64 arithmetic can't be commingled at all at the moment".
  - The negative exponents: Steele (gls), `4a3f153757`, 2011-01-05.
- **The one library.** `opr ^(self, b:ZZ32):RR64` binds `simpleDoubleArith.doublePowInt` (`Library/FortressLibrary.fss:527-528`), which is `Math.pow` (`nativeHelpers/simpleDoubleArith.java:76-78`).
- **Later word.** No. By its own commit it is a bootstrap of the 2009 prelude, so under P-26 it serves only the implementation, as `prelude-lens.md` reads it (its P6).
- **Record.** Decided by P-162: the model's powers, "all at a `ZZ32` exponent", reach a bare binding at the prelude's narrow header. That takes the team's header and not its body.
- **microGPT.** Yes. Every program's Adam step calls it:
  - C4: `beta1^t` and `beta2^t` at `explorations/run-c4/src/MicroGptFlat.fss:85`;
  - C5: `β1^t` at `explorations/run-c5/fable/src/MicroGpt.fss:71`;
  - APL: `B1*t` at `explorations/apl/mg/MicroGptApl.fss:117`, through `pow(b, e) = b^e` (`AplMg.fss:40`).
- **Measured here (section 3.1).** At the model's betas, the two bodies differ in their last bits. Compiled, `0.85^5` is `0.4437053124999999` on the prelude and `0.44370531249999995` on the one library. Over t from 1 to 1,000 at both betas, 1,990 of 2,000 powers differ, in a Java transcription of the body.
- **A note.** The model's reference program in Python computes `**` with C's `pow`, which `Math.pow` stands near. This is a note, not a decision. Nothing to take.

**H3. Deterministic parallel random numbers (`drandom`, `drandomZZ32`).**

- **What it does.**
  - `CompilerBuiltin.fss:1591-1592` binds `nativeHelpers/DeterministicRandom.java`. It mixes the current task's "pedigree" dot product (DotMix), so a draw depends on the task's place in the fork tree, not on the schedule.
  - Every `BaseTask` keeps the pedigree: `gamma`, `dotProduct` and `nextMagicNumber`, set in both constructors (`runtimeSystem/BaseTask.java:69-111`).
- **Who and when.**
  - Claire Alvis: `60144fe6e7`, 2012-06-15, "Adding an implementation of drandom to the Library Builtins", and `a4b2d6ff4d`, 2012-06-18, "drandomZZ32 is working correctly now".
  - `MagicNumbers`' odd longs: Chase, `5a68404fdf`, 2012-07-19.
  - This is the team's last library-level design.
- **The one library.** `random(a)` binds `LocalRandom.scaledRandomDouble` (`Library/FortressLibrary.fss:4839`), and there is no deterministic form. The specification has none.
- **Later word.** Yes, as a design stated in its commit messages. Nothing earlier competes with it.
- **Record.** Nothing: no hit for `drandom`, "pedigree" or "deterministic random" in POSITIONS or FACTS.
- **microGPT.** The model draws no random number: its data and first weights are fixed (`FlatData.fss`, `MicroGptData.fss`). The pedigree's arithmetic, though, runs in the constructor of every task that the model forks, under either library. It is one table read and one addition, and no run here measured it.
- **Open: decision D2.**

**H4. `CompilerSystem` (`args: StringVector`, `getProperty`) against `System`.**

- **What it is.** The compiled path's own `System` (`Library/CompilerSystem.fsi`, `.fss`; copyright 2009 and 2011).
- **The one library.** `Library/System.fsi`: `args: ImmutableArray[\String,ZZ32\]`, `programName`, and `getEnvironment` and `getProperty` at `String` and `FlatString`.
- **Record.** Decided: it goes with the prelude, and its 28 programs take `System`. That is F-293, and review-queue item 319, settled 2026-12-08 by the triage. PLAN:67 still asks the question (section 4, points).
- **microGPT.** Yes. C4 and the APL program import `System`, and C4's quick check calls `getProperty` (`explorations/run-c4/src/MicroGptFlatQuick.fss`).

**H5. `nanoTime(): RR64`.**

- **Who and when.** `CompilerBuiltin.fsi:23`, `.fss:351`: Maessen, `8bcdc87566`, 2009-08-18.
- **The one library.** `nanoTime():ZZ64` (`Library/FortressLibrary.fss:4824`): Maessen, `1c492019fe`, 2007-12-13.
- **Later word.** No. It is later by date, but it is the 2009 "stripped-down minimalist" prelude's: no rule is stated, and it is alike for nothing.
- **Record.** No entry. F-314 names only `nanoTime`'s helper.
- **microGPT.** Yes. The model times its steps as `(nanoTime() - t0) DIV 1000000` (`MicroGptFlat.fss:76`), which needs the one library's integer.
- **Nothing to take.** Three revival tests need respelling (section 2(e)).

**H6. `ZZ32Vector` and `StringVector`: unboxed Java arrays behind library traits.**

- **What it is.**
  - `CompilerBuiltin.fss:1075-1119`, over `compiler/runtimeValues/FZZ32Vector.java`, an `int[]`;
  - with `makeZZ32Vector`, `fill`, `fill2`, the vector-and-scalar `+`, `-`, `MIN` and `MAX`, and `PREFIX_SUM` (`CompilerLibrary.fss:482-517`).
- **Who and when.** Flood, `24717d4adf`, 2011-09-07; Steele, `d535963cb9`, 2011-10-12.
- **The one library.**
  - Generic boxed arrays, with a second store `FJavaRR64ArrayStore` in `src-one` (F-396);
  - `PREFIX_SUM`, and the array-and-number operators (P-160).
- **Record.**
  - P-84 decides the direction: every number type's array is stored unboxed, `RR64`'s `double[]` first.
  - P-85 leaves the array design open until after the switch-over.
  - `explorations/coordinator/array-design.md:67-83` names `FZZ32Vector` as the precedent, and F-183 records the class.
- **microGPT.** Its arrays are its hot path.
- **A point.** The precedent's Java class and `NamingCzar`'s table entries for it go in N5. After that, they live only in git and in `array-design.md`.

**H7. `fail(s: String): Zilch`, a declared bottom result.**

- **Who and when.** `CompilerLibrary.fss:73-76`. First appears there at Steele's `4c157a1ea6`, 2012-05-24. `prelude-lens.md` dates the design to `0886e9654`, 2011-06-13.
- **The one library.** The generic `fail[\T\]`, which the checker's instance rule (P-48) accepts.
- **Record.** Weighed by the foundations review (`prelude-lens.md`, section 3, item 1). No POSITIONS entry names `Zilch`.
- **microGPT.** Yes. Its vocabulary calls `fail` at `()` (`FlatArrays.fss:38-39`, `FlatArrays2.fss:41-42`).
- **Nothing new to take.**

**H8. `BIG MAX` with an identity.**

- **Who and when.** `ZZ32Max.empty` is -2^31 (`CompilerLibrary.fss:466-479`): Steele, `d535963cb9`, 2011-10-12, at `ZZ32` only, beside the monomorphic generators.
- **The one library.** No identity: an empty `BIG MAX` raises `EmptyReduction`.
- **Record.** Decided by P-78 and F-60.
- **microGPT.** It touches the model with no effect: the softmax's `BIG MAX` is over rows that are never empty.

### 1.2 Off microGPT's path: the team's designs that the record does not decide

These make up D3, apart from H9's saturating test lines, which are D4.

**H9. The saturating operators, spelled `DOT…` in the prelude.**

- **What it is.** On the four fixed-width types, `DOTPLUS`, `DOTMINUS` and `DOTCROSS` saturate, and `BOX…` wraps (`CompilerBuiltin.fss:674-675` and siblings). The helpers are `nativeHelpers/simpleIntArith.java`'s `intSaturating*` and their siblings.
- **Who and when.** Steele, `9ce7d8189b`, 2011-09-08.
- **The one library.** Wrapping ∔ ∸ ⨰ only, and no saturating operator (R-797).
- **Record.**
  - The spellings are decided: P-38 and R-348, the tests respelled.
  - Saturation itself is decided: P-73 puts it in "a later step of its own".
  - Open: what the tests' saturating lines do before that step (D4).
- **A point.** At the deletion the saturating helpers stay in `nativeHelpers/`, bound by no library.
- [2026-12-15, at the boot-gap fixes: **D4 is answered.** He answered it at 21:31 UTC on 2026-12-11 ("the first way, like your recommendation is to build them into one library, that's fine"), recorded at 23:41 UTC that day in P-73's rewrite (`6ef2a10267`): the one library declares the specification's saturating operators over the existing saturating helpers before the switch-over (R-797), and R-348's saturating test lines are respelled to them. The "Open" line above predates the answer; D4 needs no review-queue item (`coordinator/process-engineering/boot-gap-2026-12-15.md`, section 2.1).]

**H10. The shifts `<<` and `>>` (count taken modulo the width) and `<<<` (an overflow-checked arithmetic shift).**

- **What it is.**
  - All four fixed-width types, at all four count types (`CompilerBuiltin.fss:723-734` on `ZZ32`), and `ZZ`'s `<<<`.
  - `<<<` raises `IntegerOverflow` where bits would be lost, and a negative count shifts right (`simpleIntArith.java:379-393`).
- **Who and when.** Steele, `4180a0dace` *(snapshot)*, 2012-05-18, "Shift operators << and >> and <<<".
- **The one library.** `LSHIFT` and `RSHIFT`, with P-69's meaning, and `ZZ`'s `shift`. The specification has `<<`, `>>` and `<<<` only as operator tokens (`Specification/basic/operators/operator-app.tex:26`).
- **Later word.** Yes: the rule is stated, and it is alike for all four types.
- **Record.**
  - P-69 decides what `LSHIFT` and `RSHIFT` mean, but not whether `<<`, `>>` and `<<<` exist.
  - `<<<` is the fixed-width shift that raises, as P-73 asks of fixed-width arithmetic.
  - F-124 notes only that they "keep their own rules".
- **Tests that use it.**
  - The team's `library_tests/ShiftTest.fss` (2011, 110 lines) and `ShiftTest2.fss` (48 lines), run by `library_tests/Integer.test`;
  - the revival's `compiler_tests/IntSemanticsRungB.fss:155` (`ZZ`'s `<<<`).

**H11. `floorAverage` and `ceilingAverage`, averages without overflow.**

- **What it is.** On `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ` (`CompilerBuiltin.fss:746-747` and siblings).
- **Who and when.** Steele, `4180a0dace` *(snapshot)*, 2012-05-18, "new methods floorAverage and ceilingAverage do not risk overflow".
- **The one library.** Neither; nor the specification.
- **Later word.** Yes: the rule is stated, and it is alike for all five types.
- **Record.** No decision. R-453, the prelude's own midpoint overflow, names them as its remedy.
- **Tests that use it.** The team's `library_tests/AverageTest.fss`, run by `Integer.test`.

**H12. `CONVERSE` on `Comparison`: the comparison with its operands switched.**

- **What it is.** `CompilerBuiltin.fss:1461`, `:1483` and the three objects, documented in the comment at `:1426-1445`.
- **Who and when.** Steele, `b3c2e13425`, 2011-07-15.
- **The one library.** It spells the same operation `INVERSE` (`Library/FortressLibrary.fsi:109`, `:117`; Maessen, `1c492019fe`, 2007-12-13). The specification has neither name.
- **Later word.** `CONVERSE`, whose rule is stated.
- **Record.** Nothing.
- **Tests that use it.** The team's `library_tests/ComparisonTest1.fss`.

**H13. `MINNUMMAX` and `MINMAXNUM` on `RR64`: the ordered pair with NaN placed.**

- **What it is.** `CompilerBuiltin.fss:915-916`.
- **Who and when.** Steele, `da52915878`, 2011-07-22.
- **The one library.** `MINNUM`, `MAXNUM` and `MINMAX` only. The specification has neither name.
- **Record.** Nothing.
- **Tests that use it.** None.

**H14. The integer constants `ZZ32_MIN` … `NN64_MAX`.**

- **What it is.** `CompilerLibrary.fss:643-650`.
- **Who and when.** Steele, `e177c3e2c2` *(snapshot)*, 2012-05-22.
- **The one library.** The getters `minimum` and `maximum`, on `ZZ32` and `ZZ64` only (`FortressLibrary.fsi:583-584`, `:655-656`).
- **Record.** Nothing.
- **Tests that use it.** `AverageTest.fss`.

**H15. Names for the character categories and directionalities.**

- **What it is.** Constants at `CompilerLibrary.fss:656-713`.
- **Who and when.** Steele, `2f5eb0a16e`, 2011-06-24.
- **The one library.** `Char`'s `getType` and `getDirectionality`, with no names for their results.
- **Record.** Nothing.
- **Tests that use it.** None.

**H16. `String`'s `backto`, `before` and `lastIndexOf`, the last answering an `Option`.**

- **What it is.** `CompilerBuiltin.fss:442-447`.
- **Who and when.** Steele, `655e65d530`, 2012-06-05.
- **The one library.** `upto` and `beyond` (`FortressLibrary.fsi:2650-2651`), and `Indexed`'s `indexOf` answering `Maybe`. None of the three.
- **Record.** Nothing.
- **Tests that use it.** None.

**H17. `IntegerDomainError`.**

- **What it is.** `CompilerBuiltin.fsi:717`, in the api of copyright 2011.
- **Where it is raised.** No Java helper raises it (grep of `ProjectFortress/src`).
- **The one library.** It does not declare it.
- **Record.** Nothing.
- **Tests that use it.** None.

**H18. The unchecked cast failure `CastException`, against the one library's checked `CastError`.**

- **What it is.** `CompilerLibrary.fss:247`.
- **Who and when.** Tristan King, `6864a52df4`, 2012-02-15.
- **Record.** `prelude-lens.md`, section 6(b), a side finding, and no decision covers it. It matters once R-352's `throws` check is built.
- [2026-12-15, at the boot-gap fixes: **decided by the record.** The one library's `CastError` is unchecked since `c156002034` (2026-12-09), before this probe's base: review-queue item 278, settled at the triage of 2026-12-08, made it so by the specification's `cast`, which throws `CastError` with no `throws` clause (`Specification/basic/expressions/casting.tex:24-34`), and F-426 states it, gated by `tests/CastErrorUncheckedWalk.fss`. So both libraries' cast failures are unchecked, the name is the specification's, and R-352's check meets no difference. H18 counts among the designs that the record decides, and has no review-queue item.]

### 1.3 Off microGPT's path: what the record decides, or what the one library already has

- **H19. The wrapping spellings: `BOX…` wraps in the prelude.** Decided by P-38 and R-348.
- **H20. `Option`, `Some`, `NoneObject` and the bare `None` with `coerce(_: None)`.**
  - Steele, `e177c3e2c2` *(snapshot)*, 2012-05-22, from the split of GenTest5.
  - Decided by P-90: `Maybe` with the parametric `Nothing[\T\]`, and the bare form left for later.
- **H21. `===` on `Any` with special cases, and `NEQV` on `Any`.**
  - Chase, `c643b2f3bf`, 2010-05-07.
  - Decided by P-168: `SEQV` follows the specification's rule, and `NEQV` is logical, on `Boolean`.
- **H22. The `comprises T` self type of `Equality` and `StandardTotalOrder`** (`Library/CompilerAlgebra.fsi`; for `StandardTotalOrder`, Steele's `655e65d53` and `59fdeff62`, 2012-06).
  - Weighed: `prelude-lens.md`, section 3, item 2.
  - The one library keeps the F-bound (P-146).
- **H23. `String`'s `||` with `self` on the left only.** Weighed: `prelude-lens.md`, section 3.
- **H24. `print` and `println` at `Object`, and `println(a, b, …)`, which renders a tuple** (`CompilerBuiltin.fsi:55-72`).
  - The bound at `Object` goes with the prelude (PLAN:59).
  - The device that prints a tuple compiled is PLAN:66's open question. Its default: keep the cast and decide in the names batch.
- **H25. `debugString` over `Any` and over tuples of up to seven** (Steele, `e177c3e2c2` *(snapshot)*). It is part of H24's device question.
- **H26. The overflow-checked `CHOOSE` natives** (Steele, `1b21c66c71`, 2011-09-13). Already taken: the one library binds `intOverflowingChoose` (`FortressLibrary.fss:926-927`).
- **H27. `JavaBufferedReader` and `JavaBufferedWriter`** (Steele, `1238ab95e6`, 2011-07-12). Already in the one library's `File` and `Reader`, and in the second set's `FJavaBufferedReader` (F-396).

The prelude also holds the one library's own designs, carried into it so that both paths agree until the switch-over:

- the numerals, and the seven number types as value objects (P-37's two exceptions);
- the conversion getters (P-161);
- the integer powers (P-153).

They go with the prelude, and nothing is to be taken from them.

### 1.4 Prelude text with nothing to take

**The revival's own lines, of 2026-09.** Each copies a one-library declaration or works around one:

- the comparing `assert` and `deny` forms (`CompilerLibrary.fss:90-142`, `b52a32ac2d`);
- the prelude's `Maybe` (`6823d52b68`);
- `recordTime` and `printTime` (`45cad71c3e`);
- `HasRank` (`cee79d3f1c`);
- `String`'s `//` (`9373985b4e`).

**The team's stubs, by their own words.**

- `GeneratorZZ32`, `ReductionZZ32`, `ReductionString` and `FilteredRange` (Maessen, 2009; Steele, 2011): the "bogus" monomorphic generators of `prelude-lens.md`, section 4;
- their midpoint split, "Danger of overflow" (R-453);
- `__loop`, which prints "BLAP!";
- the `Matrix` stub (Allen, `dbc91f830f`, 2011-04-28);
- `RR32`, with its coercions only;
- `String`'s placeholder comparisons `= false` (R-1089);
- `Infinity`, `NegativeInfinity` and `IndefiniteNumber` as empty objects (J.-B. Tristan, `c52cbc2e24`, 2011-12-20), which nothing uses.

### 1.5 The run time's knobs

- **Read by the prelude's code:** `FORTRESS_LOOP_CHUNK` (H1), and, through `drandom`, the tasks' pedigree (H3).
- **Bound by no library:** `runtime.numThreads()` (`runtime.java:27`).
- **Read by the run time under either library:** `FORTRESS_THREADS`, `FORTRESS_SPAWN_THRESHOLD`, `FORTRESS_HELP_JOIN`, `FORTRESS_EXP_BACKOFF` and `FORTRESS_MACHINE_CONSTANT` (`FortressExecutable.java:37-74`). `FORTRESS_SPAWN_THRESHOLD` defaults to 5 and is read by `BaseTask.worthSpawning`. These stay after the deletion and are no part of the harvest.

## 2. The switch-over's remaining work, sized in rungs

What is left is PLAN's phase 4, step 4 (`explorations/coordinator/PLAN.md:57-72`), with the rows that it names. A rung is one landed unit with its own test, under the gate, as the climb batches count them. The sizes are this probe's judgement from reading, except the counts marked "measured".

**(a) The names switch itself: 1 to 2 rungs, mechanical.**

- **The default.** The one library becomes the compiled path's default: `Shell.useCompilerLibraries()` (`Shell.java:375-388`) and the selection of F-381 (`repository/ProjectProperties.java:290`, `compiler/WellKnownNames.java:149-153`).
- **The prelude's names come out of the implementation.** About 17 source files outside the run-time classes of (b) name the prelude (section 5, command 4):
  - `WellKnownNames.java:41-42`, `:118-119`;
  - `Types.java:175` (`GeneratorZZ32`, used by the checker's `case` guard, `impls/Functionals.scala:2490`);
  - the trait table's search by the prelude's api names, `scala_src/typechecker/TraitTable.scala:83-91`, which goes with the prelude (F-391);
  - `linker/Linker.java:150`;
  - `compiler/codegen/ParallelismAnalyzer.java:195-197`, whose skip of the prelude's calls is R-982, which then closes;
  - the name sets of `CoercionOracle.scala:686`, `TypeWellFormedChecker.scala:80`, `codegen/NumeralCoercionFold.java:58` and `desugarer/CoercionDesugarer.scala:43`;
  - `disambiguator/TopLevelEnv.java:976-978`;
  - `runtimeSystem/Naming.java:239`;
  - the bootstrap stubs `ProjectFortress/src/fortress/CompilerBuiltin.java`.
- **The branches on the prelude's mode.** About ten more, which come out with it:
  - `areCompilerLibraries()` at `KindEnv.scala:119` and `:134`, `Functionals.scala:2490`, `TopLevelEnv.java:976` and `NamingCzar.java:1071`;
  - `compiledPathUsesOneLibrary` at `NamingCzar.java:613` and `:664`, `LibraryNames.java:20`, `OneLibraryJUTest` and `NamingCzarJUTest`.
- **The check.** The gate checks all of this, since every compiled track then runs on the one library.

**(b) N5: 2 rungs.**

- **The move: 1 rung, mechanical.**
  - The 9 classes that both `ProjectFortress/src` and `src-one` hold keep their `src-one` copy: `FBoolean`, `FCharacter`, `FException`, `FJavaBufferedReader`, `FJavaBufferedWriter`, `FJavaString`, `FValue`, `LibraryNames` and `MutableFValue`.
  - The 3 that only `src-one` holds move in: `FJavaArrayStore`, `FJavaRR64ArrayStore` and `fortress/FortressLibrary.java`.
  - `FZZ32Vector`, `FStringVector` and `FString`, which extends the prelude's `String`, go. So do `NamingCzar`'s table entries for the two vectors.
  - The second class path (`build-one` first) and the world test of fork 5 are dropped (PLAN:60).
- **The second rung: R-368, R-1250 and R-1299.**
  - It also decides how a helper's Java `String` is named. 30 run programs bind helpers at `JavaString`, the prelude's name (23 in `compiler_tests/`, 7 in `other_compiler_tests/`).
  - Whether a public method of a type that no Fortress type maps is skipped or refused is PLAN:60's open point. It is not taken here.

**(c) The library order, the tracks and the tools: 1 rung, mechanical.**

- **The tracks.** `build.xml` pins `FORTRESS_LIBRARY` empty on the `compiler`, `othercompiler` and `library` tracks (`build.xml:1230-1233`, the macro `fastTrack`). They all take the one library, and `default_repository/caches` and `caches-one` become one.
- **The library order.** It becomes the one library's fourteen compiles plus `System` (d). The skill's `build-and-caches.md`, "The library order", changes with it.
- **The scripts.** `bin/comp/finit` and `bin/runOptCollect` name the prelude.
- **Left as they are.** `ProjectFortress/BirdyLib/` (17 files import the prelude) and the root `CompilerLibrary/` folder of api copies are read by no build and no test. They stay, uncompilable, or go.
- **A point: the bytecode optimizer.** It is Flood's and Chase's work of 2010, and it is wired to the prelude by path:
  - it reads the prelude's two jars and inlines only calls into them (`compiler/asmbytecodeoptimizer/Inlining.java:39-44`, `:308-310`; `bin/BytecodeOptimize*`);
  - the record lists it as "finished, unwired" (`explorations/coordinator/map/dormant-code.md:170`, `:188`);
  - after the deletion it inlines nothing, unless it is pointed at `FortressBuiltin` and `FortressLibrary`. That is phase 6's matter, not the switch's.

**(d) `CompilerSystem`'s 28 programs: 1 rung, mechanical.**

- **The 28.** 27 programs of `compiler_tests/` and 1 of `other_compiler_tests/` import `CompilerSystem` by name (section 5, command 3; F-293). They use `args[0]`, `|args|` and `strToInt(args[0])`, and several are parse-error tests. `import CompilerSystem.{args}` becomes `import System.{args}`.
- **`System`'s jar.** `System` is not among the fourteen components that `one_library_tests/OneLibraryComponents.test` compiles, so its jar joins the library order. F-290 reads no checker error in it on `832f7d0d91`.
- **Three more programs** import the prelude by name, `CompilerBuiltin` or `CompilerAlgebra`:
  - `compiler_tests/Compiled6.u.fss` (`AfterTypeChecking.test`);
  - `other_compiler_tests/MaybeTest15a.fss` and `MaybeTest16.fss` (`MaybeTest.test`).
- **Eight `.test` files name the prelude's files.**
  - Four compile the prelude itself, and go: `CompilerBuiltinAPI`, `CompilerBuiltinComponent`, `CompilerLibraryAPI` and `CompilerLibraryComponent`.
  - Four pin a message that names it, as 'CompilerBuiltin.Exception has a comprises clause', and are respelled: `XXX9ad` to `XXX9ag`.

**(e) The compiled tests' move: 3 to 4 rungs, two of them mechanical. The rest needs D3 and D4.**

- **What runs on the prelude today.** 1,252 `.test` files on three tracks: `compiler_tests` 1,190 (549 of them `XXX`), `other_compiler_tests` 39 and `library_tests` 23.
- **By reading.** 90 of the programs that those files run use a name that only the prelude declares, or that it declares at another type: 70, 10 and 10 (section 5, command 5). The 28 of (d) are among them. The names:
  - `JavaString` (30);
  - the monomorphic generators (8);
  - `Character` (6);
  - `Option` (5);
  - `nanoTime` at `RR64` (3);
  - `ZZ32Vector` and `StringVector`;
  - `makeCharacter`, `CONVERSE`, `drandom`, `<<<`;
  - R-348's spellings.
- **Measured on a sample (section 3.2).** 38 of 40 sampled non-`XXX` tests of `compiler_tests/` pass under the one library as written. One fails at `CompilerSystem` (d). One fails at R-343's name collision, which no prelude-only name predicts. So, apart from `CompilerSystem`, about 1 test in 20 needs work, on the order of 30 to 40 of the about 700 non-`XXX` tests of the three tracks.
- **R-348.** 10 run files hold the reversed spellings, in 126 lines:
  - `compiler_tests/IntLiteralWrapRepairR2`, `IntSemanticsRungB`, `NN64WrappingNegationHelperCompiled`, `NativeHelperFamilyIntegersCompiled`, `NativeHelperFamilyUnsignedCompiled` and the reproducer `XXXBoxDotSpellingsRungW`;
  - `library_tests/AverageTest`, `Integer3`, `Integer4` and `ShiftTest2`;
  - 35 more lines in 4 files that no `.test` runs.

  About 78 of the lines are the prelude's wrapping, spelled `BOX…`, and respell to ∔ ∸ ⨰: mechanical. About 65 are its saturation, spelled `DOT…`, and the one library has no saturating operator until R-797: D4. PLAN:59's "at least 48 compiler tests" is an older count (`open-items-2026-09-26.md:212`) that took in respellings since done.
- **R-383.** By reading, no compiled test binds `shift`. The word appears only in the reproducer `XXXShiftDeclRungI.fss` and in a comment.
- **R-343.** `compiler_tests/ExportVarRungX` exports a variable named `shared`, which the one library declares as a function. The test is renamed, or R-343 is repaired (section 3.2).
- **The team's tests of prelude-only designs.** `library_tests/ShiftTest` and `ShiftTest2` (H10), `AverageTest` (H11, H14) and `ComparisonTest1` (H12) need D3. Either the one library takes the design, or the team test is respelled, which changes a team test.
- **Three revival tests** write `t0: RR64 = nanoTime()`: `AlsoArmThrowsJoinsCompiled`, `CallArgumentsForkCompiled` and `GroupJoinsOnJvmErrorCompiled`. They are respelled to `ZZ64` (H5). The sample's control shows the refusal.
- **The `XXX` tests.** The 549 `XXX` tests each expect a named failure. Each needs judging under the one library, where it can pass or fail otherwise. They were not run.
- **The gate's step 7.** Its list holds 110 programs of the interpreter's suite that run compiled under the prelude only (`explorations/compile-ladder/gate/suite-compiled.tsv`, column 2: 110 `prelude` against 285 `one`). At the switch-over each passes under the one library or leaves the list.
- **The rows that retire with the prelude.** They close with their tests in these rungs (PLAN:65, :66, :70, :71): R-453, R-1208, R-479, R-481, R-528, R-529, R-1178, R-1179, R-1059, R-1087, R-1089, R-965, R-321, R-523, R-524, R-525 and R-442. R-982 closes in (a).
- **The split.**
  - One mechanical rung for the respellings by name.
  - One for R-348's wrapping lines and the team tests, once D3 and D4 are decided.
  - One for the `XXX` tests and step 7's list, whose failures nothing has measured. Any new defect among them, as R-343's case was, is a rung of its own.

**(f) R-381 and R-383: 1 rung, mechanical.**

- **R-381** closes once the compiled path reads the one library, whose `LSHIFT` and `RSHIFT` take any count (`Library/FortressLibrary.fsi:632-635`; F-327). Its row names no reproducer, so the rung writes one, on both paths.
- **R-383.** `XXXShiftDeclRungI` is promoted, and `shift` becomes reserved. No test binds it (e).

**(g) R-320: 1 rung, a design that P-33 places in the switch-over.**

- **What is open.** The component repository's search for the component that exports an api (`linker/Linker.java:62`; F-22).
- **Not on the switch's run.** By reading, no api of the one library is implemented by a component of another name: every `Library/*.fsi` and `ProjectFortress/LibraryBuiltin/*.fsi` has a `.fss` of its name, `Executable` aside.

**(h) R-813 and R-814: 1 rung.** The name-binding rung that PLAN's parked list already holds ("Phase 3's candidates at its end"): the checker's `importsOnDemand` and the disambiguator's `except`. The respelled tests can meet R-813 where a name imported by name is also imported on demand from another api. No run here shows one.

**(i) PLAN's other step-4 lines: 2 to 3 rungs.**

- the compiled fold of the one library's own numeral coercions (PLAN:68);
- `GCD` and `LCM` on `ZZ` (PLAN:72);
- the `CC64` stress test under `SEQV` (PLAN:63);
- walk's unused `IntLiteral` and `FloatLiteral` glue (PLAN:69), mechanical;
- R-1063 beside R-288 (PLAN:64);
- the coordinator's default for `ReflectiveQuickCheckTest`'s nine properties (PLAN:62);
- two decisions already on PLAN: the device that prints a tuple compiled (PLAN:66), and R-368's skip-or-refuse (b).

**Mechanical, and the curator's.**

- **Mechanical.** (a), (b)'s move, (c), (d), (f), two of (e)'s rungs and (i)'s clean-up: about 8 to 9 rungs.
- **Needing a decision.**
  - D3 and D4, below, inside (e).
  - D1 and D2, the harvest's open items on microGPT's path. They do not block the switch, but they decide what the one library takes before the prelude's text is gone.
  - PLAN's two open points in (b) and (i).
- **The total.** (a) to (i) come to about 13 to 16 rungs. Any defects that the `XXX` tests and step 7's list show come on top.

## 3. The two runs

**Where they ran.**

- On the base build `/home/user/fortress-base40b`, at `eaf3b4ebc5`, the landed tree of climb batch 40's run 1, through `explorations/coordinator/tools/old-fortress.sh`.
- Each with a private caches folder under this worktree's `tmp/`, under `nice -n 19`.
- No base build at f3a61e53ab exists, and the main tree is in use by run 2's landing (decision 1).
- The machine is shared: a load of 18 to 25 on 4 CPUs. So no time here is a timing.

### 3.1 `RR64`'s power at a `ZZ32` exponent, on both libraries (H2)

`PowProbe.fss`, beside this report, binds `b: RR64 = 0.85`, `c: RR64 = 0.99`, `t5: ZZ32 = 5` and `t3: ZZ32 = 3`, so that no fold applies, and prints `b^t5` and `c^t3`. It was compiled and run against the prelude, then with `FORTRESS_LIBRARY=one` (`run-powprobe.sh`):

    == prelude
    0.85^5 = 0.4437053124999999
    0.99^3 = 0.9702989999999999
    == one library
    0.85^5 = 0.44370531249999995
    0.99^3 = 0.970299

`PowCmp.java`, beside this report, is a Java transcription of the prelude's body, run beside `Math.pow`. It gives the same four values. At the two betas, 1,990 of the 2,000 powers for t from 1 to 1,000 differ:

    0.85^5  pow=0.44370531249999995  squaring=0.4437053124999999  DIFFER
    0.99^3  pow=0.970299  squaring=0.9702989999999999  DIFFER
    t=1..1000, bases 0.85 and 0.99: 1990 of 2000 differ

### 3.2 40 compiled tests under the one library, as written

**The sample.** 40 `.test` files (`sample.txt`), drawn with `shuf -n 40 --random-source=<(yes 41)` from the 633 non-`XXX` `.test` files of `eaf3b4ebc5`'s `compiler_tests/` whose first program does not import `CompilerSystem`.

**How each ran.** Each `.test` was a `junit` run in a JVM of its own, judged by the harness's own verdict, with the base build's `caches-one` copied into the private folder (`run-sample.sh`).

**The controls.** Three known cases ran first. Each failed under the selection, which shows that the one library was read:

- `DefaultRenderRungS`: `StringVector`;
- `CallArgumentsForkCompiled`: `t0: RR64 = nanoTime()`, refused at `nanoTime() - t0`, a `ZZ64` against an `RR64`;
- `Compiled2`: `CompilerSystem`.

**The result: 38 of 40 pass as written.**

- **36 passed at the first run.**
- **Two more pass once their compiling sibling has run.** `InferLoneBoundThree` and `InferResultOnlyCoerced` are `run`-only halves. They failed alone with 'Could not load', and passed once their siblings `InferLoneBoundThreeLink` and `InferResultOnlyCoercedLink` had run first, as in the suite.
- **Two fail.**
  - **`Compiled90`.** It runs `Compiled90`, `Compiled100` and `Compiled260`. Only `Compiled260` fails, at 'StringVector is undefined.', because it imports `CompilerSystem.args`. That is part 2(d)'s case, inside a `.test` whose first program does not import it.
  - **`ExportVarRungX`.** It stops at name binding, three times: 'Variable 'shared' not found.' (`ExportVarRungX.fss:9`, `:10`, `:11`). Its api's other variable `fixed` resolves. The one library declares a function `shared[\T extends Any\](x:T): T` (`Library/FortressLibrary.fsi:45`). That is R-343's case, which the row records under walk only: "The compiled prelude has no `shared`". So R-343 reaches the compiled path at the switch-over. This is the one failure of the sample that no prelude-only name predicts.

The table, the harness's verdict per `.test` (the runs' seconds are under load and are no timing):

| `.test` | verdict | | `.test` | verdict |
|---|---|---|---|---|
| AbstractMethodCoveredPairs | OK (3) | | GenericTraitFunctionalMethodOverride | OK (2) |
| AtomicOwnWriteNestedCompiled | OK (2) | | InferCallArgumentContext | OK (3) |
| CoercionTieCovered | OK (3) | | InferCallArgumentOverloaded | OK (3) |
| Compiled11 | OK (9) | | InferLoneBoundThree | OK after its Link |
| Compiled12.invariantInference | OK (6) | | InferO2Pos | OK (3) |
| Compiled13 | OK (6) | | InferResultOnlyCoerced | OK after its Link |
| Compiled15 | OK (12) | | InferResultOnlyIfWithoutElse | OK (3) |
| Compiled5.ax.A | OK (3) | | IntegerConversionHelpersCompiled | OK (2) |
| Compiled6.ac | OK (3) | | IntegerPowerContractCompiledLink | OK (1) |
| Compiled9.CompiledCoercions | OK (2) | | LiteralDefaultResultCompiled | OK (2) |
| **Compiled90** | **3 of 9 fail** (`Compiled260`) | | LocalRevertsInAtomicCompiled | OK (2) |
| CoverWiderArm | OK (3) | | NatOverrideChecker | OK (2) |
| ExclusionSelfTypeScalarRight | OK (1) | | NatRtCase | OK (3) |
| ExpectedTypeChoiceWrittenRungT | OK (3) | | OprParamOnlyObjectCompiledLink | OK (1) |
| ExportAbstractMemberDefined | OK (1) | | Overriding | OK (3) |
| **ExportVarRungX** | **2 of 2 fail** (R-343) | | PowZZ32CompiledRungELink | OK (1) |
| FieldTupleBindingCompiled | OK (2) | | SelfTypedMethodNarrowedReturn | OK (3) |
| FloatNumeralOneRounding | OK (2) | | TryOperandRungELink | OK (1) |
| FunctionalMethodComprisedObjectLink | OK (1) | | GenericCoverCallLink | OK (1) |
| FunctionalMethodValueGenericTraitCompiledLink | OK (1) | | GenericPositionalBoxLink | OK (1) |

**What the sample says.** Of the non-`XXX` compiled tests, about 1 in 20 fails under the one library as written, apart from `CompilerSystem`'s programs. 38 of 40 is a 95% interval of roughly 83% to 99% passing. Two kinds of failure appear:

- a prelude-only name, which the reading count of section 2(e) finds;
- a collision with a name that only the one library declares, which no reading of the prelude finds.

**What it does not cover.** The 549 `XXX` tests, `other_compiler_tests/` and `library_tests/` were not run.

## 4. For the record

### Defects

**Measured: R-343 reaches the compiled path under the one library.**

- **What fails.** `compiler_tests/ExportVarRungX` exports a variable named `shared` through its api. Under `FORTRESS_LIBRARY=one` it stops at name binding, 'Variable 'shared' not found.', at `ExportVarRungX.fss:9`, `:10` and `:11` (section 3.2). The one library declares `shared[\T extends Any\](x:T): T` (`Library/FortressLibrary.fsi:45`).
- **What the row says.** R-343 records walk only: "The compiled prelude has no `shared`". Under the prelude the test passes, being landed.
- **For the ledger.** A note to R-343 is owed, that the compiled path under the one library shows it too, with `compiler_tests/ExportVarRungX` as its run. This probe may not write the ledger.

**Read in the code, with no run showing it:**

- the prelude's `parloop` stops at blocks of chunk + 1 elements, so the default chunk of 1 leaves pairs (`Library/CompilerLibrary.fss:359`);
- its `gen` ignores the chunk.

Both go with the prelude.

### Sentences of the specification made false

None. This probe changes no code.

### Decisions

These are mine. No decision of the curator covers them.

1. **The runs' base.** I ran on `/home/user/fortress-base40b`, at `eaf3b4ebc5`, through `old-fortress.sh`.
   - The other ways: build a base at f3a61e53ab, about 200 s and the library order at a load of 20, or wait for run 2.
   - The 51 commits between the two are climb batch 40b's landing, its review repair and decision D. They change 23 files of the implementation and the library. So the sample's count is of the code before climb batch 40b.
2. **What counts as a design.** A declaration or body that the team wrote, whose shape or behaviour the one library lacks or gives differently.
   - The revival's lines and the team's self-named stubs are listed apart (section 1.4).
   - The other way is `prelude-lens.md`'s narrower test: a design only where a commit or a text of the team gives it on purpose. Under it, H5, H13 and H15 to H17 would drop out.
3. **The order of microGPT's need.** By how much of the model's run each item reaches:
   - the grain reaches every loop and product;
   - the power, every Adam step;
   - the pedigree, every task;
   - the rest, only the model's entry, its timing or its error paths.
4. **A correction checked and withdrawn.** The squaring body of H2 is Maessen's (`116e5e6fa2`, 2009-08-21); Steele's `4a3f153757` (2011-01-05) added the negative exponents. So `prelude-lens.md`'s reading of it as a 2009 bootstrap stands.
5. **The probe's scripts.** The committed scripts are the ones that ran, with the worktree's and the base build's paths made into arguments.

### Points to report

- **The brief's citation.** The brief cites `Library/CompilerLibrary.fss:326-339` for `parloop`, which stands at `:357-369`.
- **PLAN's stale line on `CompilerSystem`.** PLAN:67 still asks whether `CompilerSystem` goes, with "nothing deletes it until he answers". Review-queue item 319 was settled 2026-12-08, and F-293 states it.
- **R-348's count.** PLAN:59's "at least 48 compiler tests" for R-348 is 10 run files and 126 lines today. About 65 of those lines have no target before R-797.
- **The bytecode optimizer.** It is wired to the prelude's jars by path (2(c)), and goes idle at the deletion.
- **`ZZ32Vector`.** The precedent for P-84's unboxed stores leaves the tree with N5 (H6).
- **The saturating helpers.** They stay in `nativeHelpers/`, unbound, from the deletion until R-797 (H9).
- **R-343 at the switch-over.** It reaches the compiled path once the compiled path reads the one library, whose `shared` collides with `ExportVarRungX`'s exported variable (Defects, above).
- **Steele's 2015 talk.** His "dynamic choice between sequential processing and recursive subdivision when iterating an integer range" (H1) is a later word on the grain that P-175's record does not cite.

### For FACTS

A hand-over: this probe may not write FACTS.

1. **The prelude's chunk.**
   - **The fact.** On the compiled path, against the compiler's prelude, a parallel `for` over a `ZZ32` range splits until a block holds at most `FORTRESS_LOOP_CHUNK` + 1 elements, a value read at run time with the default 1. A reduction or comprehension over the same range splits to single elements, whatever the variable.
   - **Limits.** The prelude only. Nothing in the one library reads the variable.
   - **The choice it guards.** A worker who takes the prelude's knob for a grain of both loops and reductions.
   - **Evidence.** Read in the code, and no run shows it: `Library/CompilerLibrary.fss:357-396`, `nativeHelpers/runtime.java:26`, `runtimeSystem/FortressExecutable.java:53-57`.
   - **Detail.** Section 1.1, H1.
2. **The two powers.**
   - **The fact.** Compiled, `RR64`'s `^` at a `ZZ32` exponent answers different last bits on the two libraries: repeated squaring on the prelude, `Math.pow` on the one library. `0.85^5` is `0.4437053124999999` against `0.44370531249999995`, and `0.99^3` is `0.9702989999999999` against `0.970299`.
   - **Limits.** Two values were run compiled. The 1,990 of 2,000 come from a Java transcription of the body, not a compiled run.
   - **The choice it guards.** Comparing the model's losses across the two libraries bit for bit.
   - **What decides it.** P-162 decides the binding.
   - **Evidence.** `explorations/compile-ladder/plan-41/probes/prelude-harvest/PowProbe.fss` and `run-powprobe.sh`, on `eaf3b4ebc5`, base40b, a shared machine of 4 CPUs.
   - **Detail.** Section 3.1.
3. **No api under another name.**
   - **The fact.** No api of the one library is implemented by a component of another name, `Executable` aside. So R-320 does not stand on the switch-over's run.
   - **Evidence.** Read: every `Library/*.fsi` and `ProjectFortress/LibraryBuiltin/*.fsi` has a `.fss` of its name.
   - **Detail.** Section 2(g).
4. **The sample.**
   - **The fact.** On `eaf3b4ebc5`, 38 of 40 non-`XXX` compiled tests drawn at random from `compiler_tests/` pass unchanged when compiled and run under the one library (`FORTRESS_LIBRARY=one`), judged by their own `.test` verdicts.
   - **The two that fail.**
     - `Compiled90`, whose third program imports `CompilerSystem`;
     - `ExportVarRungX`: 'Variable 'shared' not found.' (R-343).
   - **Limits.**
     - A sample of 40, about a 95% interval of 83% to 99%.
     - `compiler_tests/` only; the `XXX` tests and the other two tracks were not run.
     - A run-only `.test` passes only after its compiling sibling.
   - **The choice it guards.** Sizing the tests' move from the name count alone.
   - **Detail.** Section 3.2.

### Commands

See section 5.

### Rules for the skills

- **Snapshot hits in `git log`.** `git log --follow -S` on the prelude's files often stops at a parentless snapshot commit: `e177c3e2c2`, `4180a0dace` and `5a68404fdf` each add the whole tree, `.antrc_*` included.
  - Check a hit with `git show --stat <hash> | head`. Where it is a snapshot, write "first appears in a snapshot".
  - The snapshot's message can still name the work, as `4180a0dace`'s does.
  - Without `--follow`, `-S` returned `5a68404fdf` for most strings tried.
  - Evidence: section 5, command 1.
- **The old code under the one library.** To run compiled tests of the old code under the one library, copy the base build's `default_repository/caches-one` into the private caches folder before the first `old-fortress.sh` call, and export `FORTRESS_LIBRARY=one`.
  - The reason: the script fills a new private folder from `caches`, the prelude's, not from `caches-one` (`explorations/coordinator/tools/old-fortress.sh`, its `cp -a` line).
  - Evidence: the controls of section 3.2 fail as the one library makes them fail.

### Questions for the curator: decisions not taken

**D1. Where does the one library's grain come from, and what does it reach?**

- **The sources.**
  - The specification's `BlockedRange(lo, hi, b)`, a block size for each generator: the Working Draft's example, copyright 2008–2009 (`defining-generators.tex:70-85`).
  - The interpreter's range, with no grain: Maessen, 2008.
  - Flood's run-time knob `FORTRESS_LOOP_CHUNK`, for `loop` only, default 1: 2011-11-10. This is the team's later word in code, stated in its commit message.
  - Steele's Google Tech Talk of 2015, a later work after the repository: "parallel near the root, sequential at or near the leaves", "arrays at the leaves", and a "dynamic choice between sequential processing and recursive subdivision when iterating an integer range", which "we were experimenting with in Fortress" (`research/extracts/SteeleGoogleTechTalk2015-extract.md:237-245`).
  - The revival's constant 16: P-175, 2026-11-10.
  - The measurement F-356: at the model's sizes, every grain that the library has costs time, and the product's missing grain costs most.
  - None of the type group's late positions, nor the POPL 2019 paper, speaks to it.
- **The ways.**
  - (i) Keep the constant 16, and measure its value in phase 6 as PLAN plans. No code changes now.
  - (ii) Read the grain at run time through the existing helper `runtime.loopChunk()`, which climb batch 28's fork H1 already maps, with its default raised from 1 to a measured value. This changes `RangeInternals.fss:20` into a call. Phase 6 can then tune the grain without recompiling the library.
  - (iii) A dynamic choice, as in Steele's 2015 talk: split while the pool wants work, else run the block in sequence. The run time's `BaseTask.worthSpawning` already answers that question for a fork. Today every split builds a task object, even one that is not forked (`reviews/parallelism-foundations-2026-11-08.md:263`).
  - (iv) A grain for each generator, as the specification's example has it. That is a new api.
  - (v) Beside any of these, give `mul`'s recursion (`FortressLibrary.fss:3142-3199`) and the strided range the same grain. F-356 finds the product the largest cost.
- **Current behaviour.** (i) keeps it, with `mul` down to single elements.

**D2. Do the deterministic random numbers go with the prelude?**

- **The question.** Do `drandom` and `drandomZZ32` go with the prelude, or does the one library take them? And does the pedigree in `BaseTask` stay?
- **The sources.** Alvis's `60144fe6e7` and `a4b2d6ff4d`, 2012-06: the team's last library design. It is in no text of the specification, and nothing in the record.
- **The ways.**
  - (i) Let them go. The helpers in `DeterministicRandom.java` stay, unbound, and the pedigree runs in every task for nothing.
  - (ii) Declare `drandom` and `drandomZZ32` in the one library over the same helpers, a two-line binding each. Walk then needs a task pedigree of its own, since the helper casts the current thread to the compiled `FortressTaskRunner` (`DeterministicRandom.java:53`). Otherwise the binding is compiled-only.
  - (iii) Let them go, and take the pedigree out of `BaseTask`. This changes the run time.
- **Current behaviour.** (i) keeps it after the deletion. Today the prelude declares them and the one library does not.

**D3. Does the one library take the team's late compiler-world vocabulary?**

- **The question.** The vocabulary is H10 to H17:
  - `<<`, `>>` and `<<<`;
  - `floorAverage` and `ceilingAverage`;
  - `CONVERSE`, where the one library spells `INVERSE`;
  - `MINNUMMAX` and `MINMAXNUM`;
  - the integer constants and the character constants;
  - `backto`, `before` and `lastIndexOf`;
  - `IntegerDomainError`.
- **The sources.** Steele, 2011-06 to 2012-06, the rules stated in his commit messages and comments. None is in the specification. The one library's counterparts, where it has any, are Maessen's of 2007–2008.
- **The ways.**
  - (i) Take them into the one library. P-37's "takes a design of the prelude's where it is the team's later decision" covers it, and P-26 counts stated code. That is about 130 declarations, most of them the 49 shift overloads and the 53 character constants, and the four team tests then run unchanged.
  - (ii) Take none, and respell the team's tests `ShiftTest`, `ShiftTest2`, `AverageTest` and `ComparisonTest1`. This changes team tests.
  - (iii) Take some, item by item. `<<<` and the averages are the strongest: alike for all integer types, stated, and in line with P-73.
- **Current behaviour.** None of the ways keeps it: today the team tests run on the prelude only. (ii) keeps the one library's text as it is.

**D4. What happens to R-348's saturating test lines at the switch-over?**

- **The question.** About 65 lines of the compiled and library tests assert the prelude's saturation, spelled `DOT…`.
- **The sources.** The specification's ⊞ ⊟ ⊡ ⊠ saturate. P-73 puts saturation in "a later step of its own" (R-797). The prelude's saturating helpers are Steele's, 2011-09-08.
- **The ways.**
  - (i) Build R-797 before the switch: the one library's `BOX…`, over the existing helpers. The lines are then respelled to `BOX…`.
  - (ii) Move those lines into `XXX` tests that name R-797.
  - (iii) Drop them.
- **Current behaviour.** (i) keeps their coverage. (ii) keeps it as expected failures.

## 5. Commands

Run each from the worktree's root, `/home/user/fortress-pharvest`, at f3a61e53ab, except where a command names the base build.

1. **Who wrote a line, and when.** The oldest hit, then a check of whether that hit is a snapshot commit:

       git log --format='%h %ad %an' --date=short --follow -S'<text>' -- <file> | tail -1
       git show --stat --format='%h %ad %an%n%s' --date=short <hash> | head

2. **The record's queries.**

       T=explorations/coordinator/tools/facts-extract.sh
       $T 'P-37' 'P-38' 'P-26' 'F-293' 'P-175' 'F-350' 'F-356' 'P-73' 'P-69' 'P-84' 'P-85' 'P-90' 'P-78' 'P-162' 'P-168'
       $T --check 'positions:grain' 'positions:saturating' 'positions:shift' 'positions:Maybe' 'positions:random' \
                  'chunk' 'random' 'nanoTime' 'shift*' 'average*' 'CONVERSE' 'Option' 'ZZ32Vector' 'fail' 'power' 'BIG MAX'
       $T 'R-348' 'R-381' 'R-383' 'R-320' 'R-813' 'R-814' 'R-368' 'R-1250' 'R-1299' 'R-797' 'R-982'
       $T 'map:design-intent-sources.md#The map, by design area@Generators'
       grep -P -- '<word>' explorations/coordinator/POSITIONS.md explorations/coordinator/FACTS.md

3. **The programs that import the prelude by name.**

       grep -l 'import Compiler\(Library\|Builtin\|Algebra\|System\)' ProjectFortress/{compiler,other_compiler}_tests/*.fss

4. **The sources that name the prelude, and the branches on its mode.**

       grep -rc 'CompilerBuiltin\|CompilerLibrary\|CompilerAlgebra\|CompilerSystem' ProjectFortress/src --include=*.java --include=*.scala | grep -v ':0$'
       grep -rn 'areCompilerLibraries\|compiledPathUsesOneLibrary' ProjectFortress/src --include=*.java --include=*.scala

5. **The run programs that use a name only the prelude declares.**
   - The table of names and patterns is `prelude-only-names.tsv`, beside this report.
   - R-348's pattern is added to it: `\b(BOXPLUS|BOXMINUS|BOXDOT|BOXCROSS|DOTPLUS|DOTMINUS|DOTCROSS)\b|⊞|⊟|⊡|⊠|∔|∸|⨰`.
   - A program counts where a `.test` file of its folder names it in `tests=`.

   For each folder `$d`:

       while IFS=$'\t' read -r name re; do grep -lP -- "$re" $d/*.fss; done < prelude-only-names.tsv

6. **The two runs (section 3).** Each takes the base build as an argument, and writes under the calling worktree's `tmp/`:

       explorations/compile-ladder/plan-41/probes/prelude-harvest/run-powprobe.sh /home/user/fortress-base40b
       explorations/compile-ladder/plan-41/probes/prelude-harvest/run-sample.sh <list> /home/user/fortress-base40b

   The sample was drawn as follows:

       shuf -n 40 --random-source=<(yes 41) eligible.txt

   `eligible.txt` holds the non-`XXX` `.test` files of the base's `compiler_tests/` whose first program does not import `CompilerSystem`.
