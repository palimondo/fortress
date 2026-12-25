<!-- The writer's proposals for the re-sort chunk "step" (11 entries of FACTS), 2026-12-25: for each entry the clean line, where each claim of plan.md now stands, each change of meaning and each added sentence with its source, and the questions for the curator. -->

# The chunk "step": the writer's proposals

The clean lines are in `clean.txt` and `proposals.apply`; each entry's part below names its line. "C1" is the claim's number in `plan.md`. "Removed" names the decision that I looked for. "The assessment" is `assessment.md` in this folder.

Eight entries are rewritten, F-512 is merged into F-513, and F-509 and F-518 are removed. There is no split, no new entry, and no ledger row: no entry of the chunk names a row, and no row was found that names one. So `proposals.rewrite`, `proposals.add` and `splits/` do not exist.

**In every entry.** The processor, boot, load, priority, JDK build, scripts and line numbers are cut. The decision looked for was whether to compare a new timing with the old one. The rule for that is in `fortress-repo`, `references/records.md`, and the machine is in the report that the entry names. F-514, F-515 and F-517 pointed to F-513 and F-516 for their evidence; each now states its own.

**The two builds.** "The Java product" and "slice H's leaf" are now "the matrix product as one Java loop" and "the library's own leaf, unboxed by the class loader, with plain element access and `int` counters". The second is not slice H's own build, which had neither plain access nor `int` counters (`offset-cost/REPORT.md`, header and section 2.2, `LpUZpi`).

## The fix round, from `check.md` and `cold-read.md`

Every point of `check.md` is taken. I opened the source of each wording that it proposed.

- F-495: the test fails against the one library in both runs on record, so "one run" is gone; the older run had the assertion as `x^3 = x (x x)` (`perf-probes/switchover-inventory/probe-x/REPORT.md`, section 2, (d), and `failures-b8fccfd90d.tsv`). A test fails "at each power where the two differ", since 10 of the 2,000 powers agree (the report's 1,990). The pointer says what P-162 decides, from its own text.
- F-499: the two layouts are named at their first use.
- F-508: the range is of the medians over the five runs; C4's later run is a third longer (15.75 against 11.80 ms, `yardsticks-2026-12-15.md`, section 1).
- F-513: a new opening; the outer `NOT` and the names of the five calls (`offset-cost/REPORT.md`, section 1, item 1); "each `Boolean` that they make", since `AND` answers its second operand (`Library/FortressLibrary.fss`, `opr AND`); the two builds as the condition of the inlining evidence (the report's section 8); `Blocks`, whose `opr juxtaposition` is the product meant (`ArrayAlgebra.fss`); which closure; plain access in a few words (F-498). I wrote "one run for each variant of the check" where `check.md` has "for each form of the test": the variant with two shared Booleans does not change the test.
- F-514: the opening bounded to C5's step; the limit that the form was not timed on a boxed product (the report's sections 7 and 8; `sized-bounds/REPORT.md`, "The numbers", for F1); the printed lines, byte for byte (section 5); the names of `a`, `b0`, `c`, `s0` (`offset-plain.patch`); the reason of the code generator's rule put before its figures; "does not rule it out"; how the missing test is known.
- F-515: the same limit, without a figure, since none exists; "shorter" in place of "took off".
- F-516: "suffice to prove"; "(inferred)" at rank 2 (`reviews/sized-bounds-review-2026-12-12.md`, claim 4); the calls counted on F1; the proof's place and what the checker lacks (`sized-bounds/REPORT.md`, "What the sizes prove, and how a compiler would prove it", and section 9); the comparison with the removal of every test, 1.12 against 0.98 ms in one session (its section 1, item 2). That comparison decides between a proof and a cheaper check.
- F-517: each operand in one layout, and why the other instances keep their checks (`sized-bounds/REPORT.md`, section 5); "already writes" (F-129); P-190's few words.
- `repoint.md`: the home of the counts at the page's lines 723, 1420 and 1845.
- `concepts.md`: the scratch floor and the leaf with their parts; nothing owed for C5 and for "vocabulary".

Points of the cold read that change no entry: whether the forms of F-514 and F-515 are to be built, and what becomes of F-495's test. These are plans, and PLAN and the plan of the tests' move hold them. That the paths start at `explorations/` is the form of every entry of FACTS.

## F-495

The clean line: `clean.txt`, line 1.

Meaning: changed in two places.

- C1: the opening. C2: the two declarations and one example stay; `0.99^3` is removed, since one value shows the difference. The path was wrong: the body is in `CompilerBuiltin.fss`, as the report's section 1.1, H2, says and the assessment read in the code.
- C2, last sentence (microGPT's Adam step, so the model's values need not agree across the libraries): removed. The decision would be a bit-for-bit comparison of the model's losses on the two libraries. The model does not compile against the prelude, so nobody meets it.
- C3: "nearly every power", with the Java transcription as its ground; the count is the report's. C4: the evidence, in words. C5: stays.
- `F-323` is removed: the entry names the declaration itself.
- Added: the numeral exponent runs another declaration (`NumeralMostSpecificCompiled.fss`, `x^3 = x^e`). It decides how a test must be written to meet the fact.
- Added: a test that asserts the prelude's digits or the product fails against the one library, with the test that did (`plan-46/probes/tests-move/evidence/runs.tsv`, line 90; `REPORT.md`, the paragraph on the five assertions). It decides what to do with such an assertion.

Question for the curator: none.

## F-499

The clean line: `clean.txt`, line 2.

Meaning: changed in two places.

- C1: the opening holds its first claim; the other two are the body's first sentences.
- C2: the four views that the runs show stay (`unboxing-sliceH/REPORT.md`, section 6; `unboxing-slice3/REPORT.md`, section 3). `Diag` and `Select` are removed: each has its own `mul`, and no log shows one as an operand of the library's product.
- C3: stays, since F-500 cites it.
- C4: the shares of the library's two layouts stay, scoped to F1. The counts and the split between the two layouts are removed: no choice turns on them.
- C5 (every write is to a `__DefaultMatrix`): removed. The decision would be how a store's write path is built, and `mul` shows in its text that it makes its own result matrix.
- C6: stays, in two parts. "Needs the views to expose a store" is bounded to a product that reads the store directly; the Java loop reached every view through `get` (F-500). C7, C8: a few words. C9: stays.
- C7's "past their walls by scratch patches" is "scratch builds".
- Added: in the tree the views' share is larger (inferred). F1's leaf stops at `i j k <= 16` (`perf-probes/microgpt-compiled/matrix-leaf.patch`), the tree's at 16 in each dimension (`Library/FortressLibrary.fss`, `mma`); the reads beyond two operands a multiply-add are reads of the result. A reader would otherwise take 61 and 72 % for the tree's.
- Added: the APL program was not counted.

Question for the curator: none. A run would be needed if a design turned on the tree's own share.

## F-508

The clean line: `clean.txt`, line 3.

Meaning: unchanged, with one bound.

- C1, C2, C3, C4: stay. "Four threads ran slower" is now said of the medians, since the ranges of the rounds overlap (`base-measures/REPORT.md`, section 3).
- C5: removed. The decision would be how far the scratch floor stands for the tree; F-488 holds the floor's step.
- C6: the grain stays. The four medians of the median step are one range, 10 to 22 %, computed from the report's table; it stops a reader from comparing another statistic. "Never differenced" is a rule of work that `references/records.md` states. The plan keeps it; `resort.md` cuts it, and `resort.md` holds. The entry says instead that the Java step was timed on another boot.
- C7: the command stays as the method. C8: stays.
- Added: the later run, and that some 10 % on another boot does not by itself show a change of the code (`java-baseline/yardsticks-2026-12-15.md`, sections 1, 3 and 4: one run each, the tree unchanged). A reader with a new figure 10 % away would otherwise report a slowdown.
- Added: the APL program was not timed.

Question for the curator: none.

## F-513, which takes F-512

The clean line: `clean.txt`, line 4.

Meaning: unchanged, with the bounds named below.

F-513's claims:

- C1: "costs by the size and the depth, not by its own instructions" is the opening, as "through C2's limits on inlining"; that C2 inlines `offset` at every subscript opens the mechanism.
- C2: stays, without line numbers; the method handle is F-515's. C3 (358 against 76 calls): "these calls fill the compile"; the counts change no choice.
- C4, C5: stay. "Line 61" is "C5's block product". The index tuple is left out of the list of what stays a call: it adds no choice.
- C6 (megabytes allocated): removed. The decision would be whether the check or the boxes come first; the timings decide it.
- C7: stays, with one figure. Its cause, the larger compile of the loop, is removed: a builder does not aim at the form without a test.
- C8: one range for the three timings. C9: the general sentence stays, the 15 ns go.
- C10: stays; "inferred" is now said of the claim that the two effects make the cost, and "not timed apart" is a plain limit (`offset-cost/REPORT.md`, sections 2.4 and 8). C11: a few words. C12: stays.

F-512's claims, to which the opening leads by the word `offset`:

- C1: "every call of `offset` comes from a subscript in the programs' vocabularies". C2: the sentences on `get`, one check and two checks, with "a library matrix" added, since a program's view may subscript inside its own `get` (`Select.get` in `ArrayAlgebra.fss`).
- C3: the shares, computed from the report's counts (67,600 of 114,489; 7,200 of 39,785). The comparison with the product's reads is removed: those are F1's (F-499).
- C4, C6: removed. No choice turns on the count under the Java loop or on the probe's counter. C5, C7: the evidence, in words. C8: the Detail.

Added:

- "A design that takes `offset` off the product's reads removes nothing": the report's "The choice it guards" (`sized-bounds/REPORT.md`, "For FACTS", 1).
- "There the cost lies (inferred)", of rank 2: the report's section 3, and claim 4 of `reviews/sized-bounds-review-2026-12-12.md`, which calls it an inference.
- On F1 there is no gain at one thread: `sized-bounds/REPORT.md`, "The numbers". It decides when the cheaper check is worth building.
- Four threads give no clear figure: the same table, mixed signs.

Question for the curator: none.

## F-514

The clean line: `clean.txt`, line 5.

Meaning: unchanged, with one limit added: not timed on a boxed product.

- C1: the opening. C2: stays. C3: percentages, once; the milliseconds are the report's.
- C4: a pointer, F-513. C5: stays, without the two sizes. C6: stays, with P-190 and whose reading it is.
- C7: stays here and gets no entry: it is a second way to the same end, and a reader of this entry would propose it. "55 to 62 %" is removed, since the cost that is left says the same.
- C8, C9: stay. The exception with the test removed is the probe's control: removed. C10: stays.
- Added: the tree has the chained form (read in `Library/FortressLibrary.fss`, the three `offset`s).
- Added: no test of the tree holds this error (a search of `ProjectFortress/`'s `.fss` and `.test` files for its text). It decides that the change needs a test.
- Added: with the Java loop the code generator's rule leaves nothing measurable (`offset-cost/REPORT.md`, section 4, "the check under C"). Without it the loss would seem to hold on both builds.

Question for the curator: none.

## F-515

The clean line: `clean.txt`, line 6.

Meaning: changed in one place, with one limit added: not timed on a boxed product.

- C1: the opening, bounded to the one library's class. "In the compiled runtime" was too wide: the prelude's `FBoolean` already has `TRUE` and `FALSE` (both classes read).
- C2: stays, without the line. C3: the range, once. C4: a clause. C5: stays. C6, C7: a few words. C8: stays.
- C3's figure with F-514 is bounded to the Java loop. With the library's own leaf the two took 0.95 ms with Adam and 1.21 ms by the step alone, against 1.45 and 1.37 ms for the plain tests alone (`offset-cost/REPORT.md`, section 4).
- Added: only the one library's class changes. The report's section 6 asks to change the prelude's class alike, which is wrong today; a builder would follow it.

Question for the curator: none.

## F-516

The clean line: `clean.txt`, line 7.

Meaning: changed in three places: F1's result, whose reading of P-190 it is, and "(inferred)" at rank 2.

- C1: the opening, without its second claim, which is the body's first sentence. C2, C3: stay.
- C4: one figure. "On F1 both moved within the spread" is "no gain is established", since the report's table has one sign in each case. The numbers of lines rewritten are removed.
- C5: a pointer. C6: stays; the method and the classes in place of line numbers. The report says that a subscript leaves the checker as a `SubscriptExpr`; the entry's form is the right one (history of F-516, 2026-12-13).
- C7: stays. C8: whose each reading is. P-190 is the curator's, who refused the table himself; that it reaches the rule on `(lo#n).loop` is the array review's reading, which leaves the point to him (its section 9, 8a). C9: stays. The letters stand in the Detail alone, for the search.
- C10: stays. C11: a few words. C12: stays.

Question for the curator: none new. The point of 8a is the array review's to put, if that way is ever taken.

## F-517

The clean line: `clean.txt`, line 8.

Meaning: changed in one place.

- C1: the opening holds what C1 and C9 share. The Java loop had `int` counters and plain access from the start, so there only the strides were missing. That a store of the exact size changes nothing is the body's first sentence.
- C2, C3, C4, C5: stay. The names of the two optimizations and the unrolling are removed: no choice turns on them.
- C6: "halve" and "less than 0.1 ms of a step of about 5 ms". C7, C11: one sentence with P-190.
- C8: stays, as the array review's form, with its limit that such strides are not measured (its section 9, 8h).
- C9: stays; the instructions a multiply-add are removed.
- C10: the two gains stay. The distance to the Java loop with copied kernels is removed: it compares with a build that P-190 rules out.
- C10, changed: the gain of the `int` counters now has its condition. It was measured after plain access and with the index arithmetic on `int`s (`sized-bounds/REPORT.md`, section 5, "rule i, Z and form p"). F-501 has the same counters with boxed operators, and there the step is slower. A reader of the old sentence would build the slots first.
- C12: stays; that the store's semantics are the curator's to decide is F-498's word. C13: a few words. C14: stays, with the review's section for the general form.

Question for the curator: none.

## F-509: removed

- C1, C2, C3, the count of 46 of 53. The task is a new run of the ladder after a change. PLAN, "Where we stand", "Runs.", holds the count, its commit and the report, so the worker compares with the same number.
- C4, the seven that stop. The task is to decide whether a stop needs a ledger row. The report's section 4 says that it does not, and why; F-58 says that the model's three programs have no error site.
- C5, how to read a move. The count carries it.
- C6, C7 serve these.

No live file cites the entry.

## F-518: removed

- C1, C2, C3, the ratios of climb batch 41. The task is to read a walk check after a landing. P-30 gives the rule, `tools/mg-run.sh` times the pair for the landing at hand, and PLAN's "Runs." has the later landings' ratios.
- C4, that a ratio scaled by the clock differs from the pair's. The rule that follows is in `references/records.md`: only a pair of one run measures a difference.
- C5, C6, C7 serve these.

No live file cites the entry; the measurement stands in the note that INDEX lists.

## For a worker to run

None.
