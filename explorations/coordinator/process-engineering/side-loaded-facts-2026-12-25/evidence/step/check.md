<!-- The check of the re-sort chunk "step" (11 entries of FACTS, F-495 to F-518): each claim's coverage, each failure by class with the wording proposed, and what the new text adds. Opus checker, 2026-12-25, at `9d7aa9b752`. -->

# Check of the chunk "step"

Sources opened: the reports that the entries name, `reviews/sized-bounds-review-2026-12-12.md`, `reviews/array-design-decisions-2026-12-12.md` section 9, `perf-probes/switchover-inventory/probe-x/`, the patches, and the code (`Library/FortressLibrary.fss`, `CompilerBuiltin.fss`, both `FBoolean.java`, `CodeGen.java`, `PreTypeCheckDesugarer.java`, C5's vocabulary). One small run of mine: `PowCmp.java` of the prelude-harvest probe, printing also the powers at which the two bodies agree.

## Mechanical checks

- The two commands of `resort.md` print nothing. `proposals.rewrite`, `proposals.add` and `splits/` do not exist, and none is owed: no ledger row names an entry of the chunk or holds one of its claims (`ledger-find:` for `FBoolean make`, `offset bounds check`, `doublePowInt`: not found).
- The entry lines of `clean.txt` and `proposals.apply` are the same. On a scratch copy `record.py apply proposals.apply` applied all blocks, and `record.py check` gave "0 failures".
- No line number and no machine line is left in the eight entries.

## In one table

| Entry | Result |
|---|---|
| F-495 | fidelity: 2; wording: 1 |
| F-499 | wording: 1; concept: 2; coverage: 1 (`repoint.md`) |
| F-508 | fidelity: 1 |
| F-513, with F-512 | fidelity: 2; wording: 3; concept: 2; coverage: 1 (`repoint.md`) |
| F-514 | fidelity: 3; wording: 4 |
| F-515 | fidelity: 1 (a limit); wording: 1 |
| F-516 | fidelity: 2; wording: 4 |
| F-517 | wording: 2; rule: 1 |
| F-509 | pass: removed |
| F-518 | pass: removed |

## F-495

**Fidelity 1, a run that the entry denies.** "in its one run against the one library it failed at that line". There are two runs. F-522's run of 14 December ran the test's older form, `x^3 = x (x x)`, whose numeral was then a `ZZ32`, and it failed there too: "FAIL: the integer power of an RR64 multiplies: the numeral exponent is a ZZ32" (`perf-probes/switchover-inventory/probe-x/failures-b8fccfd90d.tsv`, line 1040; `probe-x/REPORT.md`, section 2, (d)). Settled. Wording: "against the prelude it passes, and against the one library it fails at that line."

**Fidelity 2, too strong.** "So a test that asserts the prelude's digits, or that the power equals the product, fails against the one library." At small exponents the two agree: the transcription gives the same double for 0.85 at the exponents 1 to 4, and for 0.99 at 1, 2, 4, 5, 7 and 13, the 10 of 2,000 that the report leaves over. Wording: "... fails against the one library at each power where the two differ."

**Wording, the cold reader's gap** ("I cannot tell whether `Math.pow` is decided or only present"). The pointer's words "the decision on such bindings" do not say what is decided. P-162 decides that this power is a bare native binding at the header that the prelude declares. Wording: "(`simpleDoubleArith.doublePowInt`; P-162, which makes this power a bare native binding at the prelude's header)". His other gap, what becomes of the test, needs no sentence: the plan of the tests' move holds it (`plan-46/probes/tests-move/evidence/hand.tsv`, line 55), and a plan does not belong in the entry.

**Coverage.** C1 to C5 stand as `proposals.md` says. The removal of C2's last sentence holds: the prelude has no array type, so nobody runs the model against it. The corrected path is right (`CompilerBuiltin.fss`, `opr ^(self, other:ZZ32): RR64`; `CompilerLibrary.fss` has no `opr ^`). The rest matches the report's section 3.1.

## F-499

**Coverage, in `repoint.md`.** A live line cites F-499 for counts that leave it: `pages/arrays-in-fortress.html:723`, "194K of 497K a step ... 123K of 438K (F-499)". `repoint.md` lists this line only for its reading of the shares. Give it the counts' home too: `perf-probes/unboxing-sliceH/REPORT.md`, "6. The boxes left, by site, and the reach of the reads".

**Wording.** "the library's two layouts" is used twice and never listed, and the cold reader had to guess. Wording at the first use: "code chosen by the library's two layouts for both operands, a `__DefaultMatrix` or the transpose of one, reaches those 5 and 7".

**Concepts that the reader lacked:**
- **scratch floor, F1**: "Floor" was read three ways. Define it for every worker in the part of the compiled path (`fortress-repo`, `references/compiler.md`): the tree at one commit with a set of scratch patches, against which the probes of one series are timed; F1 is the unboxing probes' (F-497). Beside the entries of this chunk, F-488, F-497, F-498, F-500, F-501 and F-506 use it.
- **leaf**: the block at which `Matrix.mul` stops its split and runs nested loops. The library part (`references/library.md`).

**Fidelity.** Pass. The products (47 and 23, 5 and 7), the observed views and the 61 and 72 % match the three reports. Cutting `Diag` and `Select` is right: each declares its own `mul`, and slice H's table of reads names every view that the product reads, without them. The inferred sentence on the tree holds: F1's leaf stops at `i j k <= matrixGrain` (`matrix-leaf.patch`), the tree's at 16 in each dimension, and with two operand reads a multiply-add, 89,200 of C4's reads and 79,984 of C5's are of the result.

**Coverage of the claims.** Pass. F-500's two citations of F-499 (5 of 47 and 7 of 23; the reads through views) still find their claims. I found no decision for C5 (where writes go) or for the counts to the unit, beside the page's line above.

## F-508

**Fidelity, false of the entry's own later run.** "a run's median step is 10 to 22 % longer than its fastest". The source gives the medians over the five rounds of two statistics (12.60 against 10.81, 13.71 against 11.79, 11.07 against 10.05, 13.21 against 10.85), not a property of each run. In the later run that the entry cites, C4's median step is 15.75 ms against 11.80, 33 % longer (`java-baseline/yardsticks-2026-12-15.md`, section 1). Wording: "by the medians of the five runs, the median step is 10 to 22 % longer than the fastest; in C4's later run it is a third longer".

**Comprehension.** The cold reader has the source meaning, but for this range.

**The added sentence** "So a figure of another boot that differs by some 10 % does not by itself show a change of the code" passes. `references/records.md` holds the rule; the entry gives the size of the drift for this step, which the skill does not, and PLAN's "Speed." table will set the next landing's figure, of another boot, beside this one.

**Coverage.** Pass. "Never differenced" is stated by the skill. F-488 holds F1's step. The grain, which review-queue item 658 needs, stays.

## F-513, which takes F-512

**Fidelity 1, the Booleans.** "For each index the test is `0 <= c < s` ... so one index costs five calls that answer a `Boolean`, each a new object". Two faults, both settled in the code. The five calls are `<`, `NOT`, `<`, `AND` and the outer `NOT` (`offset-cost/REPORT.md`, section 1, item 1), and the entry leaves the outer `NOT` out, so the cold reader could not make the count come out. And `AND` makes no object where its first operand is true: its body is `if a then b else false end`, so it answers `b` itself. The old entry said only that each Boolean is made by `FBoolean.make`. Wording: "For each index the test is `NOT (0 <= c < s)`, with `c` the index less the lowest index and `s` the size. Each comparison is a call of a library operator on two boxes, and `ZZ32`'s `<=` is `NOT (b < self)`, so one index costs five calls that answer a `Boolean` (`<`, `NOT`, `<`, `AND`, `NOT`), and each `Boolean` that they make is a new object (F-515, `FBoolean.make`)."

**Fidelity 2, a condition dropped.** "C2's inlining was read for C5 alone, one run a variant, on JDK 25". The old limit adds "on the Java product and on slice H's leaf". Without it, "C2 inlines `offset` at every compiled subscript of C5" reads as a finding on the tree or on F1, where no log was taken (`offset-cost/REPORT.md`, section 8). Wording: "C2's inlining was read for C5 alone, on those two builds, one run for each form of the test, on JDK 25".

**Wording:**
- The opening. The cold reader understood "costs a rank-2 subscript by what its test brings into C2's compile" only after "How it works". Wording: "On the compiled path, the library's bounds check `offset` slows a rank-2 subscript through C2's limits on inlining, not through its own instructions." It covers both effects, the limit on nodes and the limit on depth.
- "At C5's block product" reads as a block of the library's product, which the same entry says never runs `offset`. It is the product that C5's vocabulary declares for `Blocks`, its block-diagonal matrices (`ArrayAlgebra.fss`, `Blocks`' `opr juxtaposition`). Wording: "At the product of block-diagonal matrices that C5's vocabulary declares (`Blocks`), which makes 43 % ...".
- "the closure is not inlined into its loop": which closure is not said. Wording: "and the closure that is the loop's body is not inlined into the loop".

**Concepts that the reader lacked:**
- **C2**: agreed with `concepts.md`, the part of the compiled path.
- **plain access**: `concepts.md` puts it in the library part with the store, which is right. Until it stands there, three words here help: "with plain element access (no volatile access and no transaction test)".

**Coverage, in `repoint.md`.** `pages/arrays-in-fortress.html:1420` gives "114K a step in C5 and 40K in C4 ... (F-512)" and is repointed to F-513, which does not hold these counts. Repoint it to F-513 and, for the counts, `perf-probes/sized-bounds/REPORT.md`, "Where `offset` runs". Line 1845 of the page cites F-513 for "0.98 ms (17 %) ... in one boot and 0.58 ms (10 %) in another", where the entry now gives one range: add the two reports' "The numbers" sections there.

**Fidelity of the rest.** Pass. 0.6 to 1.3 ms and 10 to 18 % are the three timings (0.98, 0.58, 1.27 ms), all 7 rounds each. 59 and 18 % and "about three times" recompute. "No gain" on F1 and "no clear figure" at four threads match the probe's table. "There the cost lies (inferred)" matches the review's claim 4.

**Coverage of the claims.** Pass for F-513's 12 and F-512's 8. "Every call" keeps its two kinds of evidence. I looked for a decision on the bytes allocated, on 358 against 76 calls and on the call count under the Java loop, and found none; no live file cites them. The opening leads to F-512's claims by the word `offset`.

## F-514

**Fidelity 1, the opening is broader than the evidence.** "are as fast compiled as with no test", and the cold reader took from it that "the compiled program is as fast as with no test at all". The evidence is C5's step, on two scratch builds, at one thread; C4 showed nothing for either. The old opening had the bound. Wording: "Written with plain `<` tests, the library's three bounds checks `offset` keep their error and take as much off C5's compiled step as removing the test does."

**Fidelity 2, a limit that the reader needs.** The entry says that the tree has the other form and that the plain form took 16 and 20 % off C5's step. It does not say that no run timed the form where the product is boxed, as it is in the tree. The probe ran on the two unboxed builds alone (`offset-cost/REPORT.md`, sections 7 and 8), and on F1 even the test's removal showed no gain. The cold reader named this gap for F-514 and F-515. It decides when the form is worth building. Wording, in the limits: "not timed with the product boxed, as the tree has it, where removing the test showed no gain (F-513)".

**Fidelity 3, small.** "the quick checks' values unchanged to the bit". The source compares the printed lines: "their lines the floor's byte for byte". Wording: "the quick checks' printed lines unchanged, byte for byte, at one and four threads".

**Wording:**
- The code generator's rule. The reason "since `AND`, `NOT` and the Booleans stay" follows "nothing measurable" and seems to explain it. Wording: "A rule of the code generator in its place gains less, since `AND`, `NOT` and the Booleans stay. It compiles a comparison of two `ZZ32` values as the JVM's comparison of `int`s. Tried on the library's code alone (`codegen-cmp.patch`), it left the check costing 0.5 to 0.6 ms with the library's own leaf, in every round, and nothing measurable with the Java loop."
- `a`, `b0`, `c` and `s0` are not named. Wording: "The plain form subtracts first, as the tree's does, `c = a - b0`, with `a` the index and `b0` the lowest index, and then tests `if a < b0 ...` and, with `s0` the size, `if c < s0 ...`".
- "P-190 ... does not reach it": the reader needed two readings, since "reach" means "applies to a product" elsewhere. Wording: "P-190, no fast path for named library functions, does not rule it out".

**The cold reader's other gap,** whether the form is to be landed, needs no sentence: PLAN holds the plan (rung F8l beside F-514), and plans stay out of the entry.

**"No test of the tree holds this error"** holds as far as a search shows: no test file holds the error's text, and no test catches `FailCalled` from a subscript. Say how it is known: "No test of the tree holds this error (a search for its text)."

**Coverage.** Pass. C7 stays as the second way to the same end, as the assessor settled. The chained form is in all three `offset`s today.

## F-515

**Fidelity, the same missing limit as F-514.** The gain was timed only where the product is unboxed. Neither the opening nor the limits say so, and the cold reader could not tell whether it holds on the tree. Wording, in the limits: "not timed with the product boxed, as the tree has it" (`offset-cost/REPORT.md`, sections 7 and 8). No figure on F1 exists for this change, so add none.

**Wording.** "The two objects took 0.7 to 1.2 ms off" was read as a cost at first. Wording: "With the two objects C5's step was 0.7 to 1.2 ms shorter, ...".

**Fidelity of the rest.** Pass. The prelude's class has `TRUE`, `FALSE` and `make(x) = x ? TRUE : FALSE`; the one library's calls a method handle each time. The report's section 6, which asks to change both classes, is wrong, as the assessor found. The range spans the two ways of counting (0.73 and 1.08 ms with Adam, 0.97 and 1.23 by the step alone). Together with F-514 on the leaf the gain is 0.95 ms with mixed signs, against 1.45 for the plain tests alone, so the entry's bound is right.

**Coverage.** Pass. PLAN's citation (0.7 to 1.2 ms) still finds its figure.

## F-516

**Fidelity 1, an inference without its mark.** "The gain is in the rank-2 `offset`". The probe's review: "Holds as an inference, not a measurement" (`reviews/sized-bounds-review-2026-12-12.md`, claim 4), and F-513 marks the same claim "(inferred)". The old entry lacked the mark too. Wording: "The gain is in the rank-2 `offset` (inferred; F-513, why its test costs)."

**Fidelity 2, small, a condition dropped.** The calls and shares were counted on the scratch floor F1; the entry no longer says it. Wording, in the evidence: "the calls counted on F1".

**Wording:**
- The proof's place. "The code generator and the class loader cannot make such a proof ...: before the checker runs, ..." gives a reason that holds for the checker too, and the cold reader stopped there. The source gives the other half: "The proof belongs in the checker. Only there are the array's static type and the sizes' written forms known", and in the loader "nothing says what range called it" (`sized-bounds/REPORT.md`, "What the sizes prove, and how a compiler would prove it"). Wording: "A proof belongs in the checker: only there are the array's static type and the sizes as written known. The code generator and the class loader see neither the range nor the subscript, only a function called with an index, since `PreTypeCheckDesugaringVisitor.visitLoop` writes ...".
- "By the first rule the checker would hold a fact about a function literal's parameter" stands alone, and the reader could not place it. Wording: "For the first rule the checker lacks one thing: a fact about a function literal's parameter, that its values lie in the range." (The same report, section 9: "none exists".)
- The part that gains more than the whole. The reader set 1.1 ms here against 0.6 ms in F-513 and explained it wrongly, by the call that `get` saves. The two are of two boots; in one session the proven sites and the removal of every test gained alike, 1.12 and 0.98 ms (the same report, "1. The answers", item 2). This decides between a proof and a cheaper check. Wording, after the 1.1 ms: "about as much as removing the test of every call took in the same session".
- The opening "prove" reads as if the tree makes the proof. Wording: "The arrays' static sizes suffice to prove 55 % of C5's and 77 % of C4's compiled calls of the bounds check `offset` in range." Minor, and in the same class: "the array review" stands without a gloss at its first place. Wording: "the review of the array design".

**Fidelity of the rest.** Pass. The order of the desugaring is right in the code (`AssignmentAndSubscriptDesugarer`, then `PreTypeCheckDesugaringVisitor`, both in `PreTypeCheckDesugarer.desugarComponent`, before the checker). The table's refusal is the curator's (the array review, section 9, 8c), and the reach of P-190's words to `(lo#n).loop` is the review's, with the point left to him (8a): the entry now says whose each is.

**Coverage.** Pass, all 12 claims.

## F-517

**Wording:**
- "the instances whose two operands have one layout": the cold reader found two readings and could not choose. The source: "the instances of the leaf whose two operands have one layout in the profile. An instance that also reads through a view keeps the call path and its checks" (`sized-bounds/REPORT.md`, section 5). Wording: "Then it clears the inner loops of the instances where each operand always comes in one layout: 3 of 13 in C5 and 5 of 15 in C4. An instance that also reads through a program's view keeps its checks."
- "the sizes that the class loader writes into every instance as constants": the reader could not tell whether it does so today. It does (F-129). Wording: "the sizes that the class loader already writes into every instance as constants".

**Rule, a pointer without its few words.** "and P-190 rules out both". F-514 and F-516 give the words, F-517 does not. Wording: "and P-190, no fast path for named library functions, rules out both".

**Fidelity.** Pass. The old opening left out the two conditions of the leaf, and the new one holds what both builds share. The condition added to the gain of the `int` counters is right: slice 2's Z unboxes the arithmetic and the comparisons on the indices, and slice H found the slots without it 30 and 24 % slower (F-501), so the two entries now agree. "Less than 0.1 ms of a step of about 5 ms" is 0.07 to 0.09 of 4.5 to 5.8 ms.

**Coverage.** Pass, all 14 claims. I found no decision for the names of the two optimizations, the unrolling, the instructions a multiply-add or the distance to the copied kernels, which P-190 rules out as a build. No live file restates them.

## F-509: removed, pass

A run of the ladder after a change is compared with PLAN, "Runs.", which gives 46 at `b8fccfd90d` and the report; its section 4 names the 7 that stop and says that they have no row and why. No live file cites F-509.

## F-518: removed, pass

A walk check is read by P-30 and by the pair that `mg-run.sh` times at the landing at hand; PLAN's "Runs." holds the pairs since climb batch 42. The rule behind C4 stands in `references/records.md`. No live file cites F-518. The measurement stands in `mg-same-host-2026-12-12.md`, section 4.

## The two lines of `concepts.md` that the skill already answers

- "C5 should stand there too": `SKILL.md`, "model program", names C5 today.
- **vocabulary**: `references/interpreter.md`, "The model program", defines it, with both files. The cold reader used it without trouble. No new definition is owed.

## What the text adds

| Entry | Old, characters | New | Opening, old and new |
|---|---|---|---|
| F-495 | 1,070 | 1,418 | 131, 126 |
| F-499 | 1,900 | 2,036 | 216, 89 |
| F-508 | 1,349 | 1,274 | 128, 114 |
| F-512 | 1,393 | merged | 191, – |
| F-513 | 2,738 | 3,036 | 215, 154 |
| F-514 | 2,118 | 2,175 | 164, 131 |
| F-515 | 1,176 | 1,527 | 146, 118 |
| F-516 | 2,337 | 2,552 | 140, 114 |
| F-517 | 2,711 | 2,829 | 185, 146 |
| F-509 | 993 | removed | 165, – |
| F-518 | 1,276 | removed | 210, – |
| **all** | **19,061** | **16,847** | **1,891, 992** |

Each added sentence, tested for a decision and at its source:

| Entry | The sentence | Verdict |
|---|---|---|
| F-495 | a numeral exponent beside an `RR64` runs another declaration | stays: how to write a test that meets the fact (`NumeralMostSpecificCompiled.fss`, `x^3 = x^e`) |
| F-495 | a test that asserts the prelude's digits or the product fails | stays, corrected: fidelity 2 |
| F-495 | `NumeralMostSpecificCompiled` and its run | stays, corrected: fidelity 1 |
| F-499 | in the tree the views' share is larger (inferred), with its reason | stays: a reader would take 61 and 72 % for the tree's |
| F-499 | the other reads go through the programs' views; the APL program not counted | stay: a condition and a limit |
| F-508 | the later run, and what a difference of 10 % shows | stay |
| F-508 | the ranges overlap; the APL program not timed | stay: limits |
| F-513 | a design that takes `offset` off the product's reads removes nothing | stays: the report's "The choice it guards" |
| F-513 | there the cost lies (inferred); no gain on F1; no clear figure at four threads | stay: where and when a cheaper check pays |
| F-514 | the tree has the other form; no test holds the error | stay; the second says how it is known |
| F-514 | with the Java loop the generator's rule leaves nothing measurable | stays, reordered: wording |
| F-515 | the prelude's class already answers one of two, so only the one library's changes | stays: the report's section 6 says otherwise and is wrong |
| F-515 | with the leaf the two changes took no more off than the plain tests | stays: the 1.3 ms is the Java loop's alone |
| F-516 | whose each reading of P-190 is; why the review leaves the point to the curator | stay |
| F-517 | the condition of the `int` counters | stays: without it F-517 and F-501 lead to opposite builds |
