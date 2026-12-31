<!-- The assessment of the chunk "step" (11 entries of FACTS, F-495 to F-518) for the clarity workflow's re-sort mode: each settlement with its source, each failing check with its passage, and each claim where the plan and the rules differ. Opus assessor, 2026-12-25, at `5ec4d17b9b` (FACTS and the code as at the plan's base, `08c51ab680`). Nothing was run; every settlement is a bounded read. -->

# Assessment of the chunk "step"

All 11 entries go to rewrite. No entry is `keep`: the plan leaves none as it is, and each holds a line number, a machine line or an opening with a second claim.

| Entry | Disposition | What decides it |
|---|---|---|
| F-495 | reword | a wrong path; a consequence that cannot occur; the test that holds half of it is not named |
| F-499 | reword | opening of three claims; counts of the scratch floor's leaf, given as microGPT's |
| F-508 | reword | history, machine and other floors in the body; the grain and the medians must stay |
| F-509 | reorganize: remove | no decision found; PLAN and the report hold the count |
| F-518 | reorganize: remove | no decision found |
| F-512 | reorganize: merge into F-513 | as the plan says |
| F-513 | reorganize: takes F-512 | as the plan says |
| F-514 | reword | labels that only the report defines; C7 stays here |
| F-515 | reword | "the compiled runtime" is too wide: the prelude's class has the two objects already |
| F-516 | reword | option letters of a review; a reading of P-190 given as the decision |
| F-517 | reword | opening; the gain of `int` counters without its condition, against F-501 |

`remains.md`, section 8 of the map and the checks of 2026-11-24 name none of the 11 (each query answered NOT FOUND). No ledger row names one, and no entry of the chunk names a row, so `proposals.rewrite` and `proposals.add` should stay empty.

## For all entries

**The measurements hang on each other by pointers that this pass would break.** F-514 and F-515 say "measured as F-513's timings", F-517 says "on the machine of F-516". When the machine and the boots leave F-513 and F-516, each of the three needs its own few words: paired timings at one thread, 7 rounds (3 for F-517's leaf), JDK 25.

**The floors.** F-513 to F-517 measure on two unboxed floors, never on the tree. Both are scratch patches on the floor F1 (F-497):
- "the Java product": slice 3's N, the matrix product as one Java loop (F-500). C5's step there is 5.6 to 5.8 ms.
- "the Fortress leaf": slice H's pass **with plain element access and `int` counters** (`LpUZpi` in the reports), 7.1 to 7.7 ms for C5. F-514 and F-515 say only "slice H's leaf", which reads as slice H's own build. That build is another floor (F-517, C9 and C10).

On F1 itself, whose product is still boxed, removing the test or reading the proven sites by `get` stays inside the spread of a 14 ms step (`sized-bounds/REPORT.md`, "1. The answers", item 2). That is a limit with a decision on it: rung F8l waits for L2a "so that the step can show the gain" (`representation-design/02-loader-pass.md`, 9.1). Of the five entries only F-516 (C4) says it. F-513 should hold it once.

**Not in the tree, checked at this commit:** the three `offset`s of `Library/FortressLibrary.fss` still test `if NOT (0 <= c < s) then oops(...)`; `ZZ32`'s `<=` is still `NOT (b < self)`; `FBoolean.make` of `src-one` still goes through a method handle; no checker rule or typed index exists. Neither vocabulary changed since the probes' tree `db23063daa` (`git log` on both files is empty), so the call sites hold.

**Terms that a reader lacks,** for `concepts.md`: C2, the JVM's optimizing compiler (no part of `fortress-repo` has the name, and it stands beside the programs C4 and C5); the scratch floor F1; the leaf of the product. "Steady step" is defined in F-508 and used by F-488 and F-500.

**Reports.** `sized-bounds/REPORT.md`, `offset-cost/REPORT.md` and `plan-42/probes/base-measures/REPORT.md` have no line in INDEX, so the entry's "Detail" is the way to them. It stays in each entry.

## F-495

**Settled**
- *The path in C2 is wrong.* "The prelude's body squares repeatedly (`Library/CompilerLibrary.fss`)": the body is `opr ^(self, other:ZZ32): RR64` in `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss`, today and at `eaf3b4ebc5`; `CompilerLibrary.fss` has no `opr ^`. The report says so too (section 1.1, H2).
- *The one library's binding* is `opr ^(self, b:ZZ32):RR64` in `Library/FortressLibrary.fss`, over `simpleDoubleArith.doublePowInt`, which is `Math.pow`. Walk reads the same library.
- *The spelling `0.85^5` misleads.* The probe bound the base and the exponent to variables, `b: RR64 = 0.85`, `t5: ZZ32 = 5` (`PowProbe.fss`), "so that no fold applies". Written with numerals the power folds exactly, and a numeral exponent beside an `RR64` runs the `RR64` power, on the prelude too (`compiler_tests/NumeralMostSpecificCompiled.fss`: `x^3 = x^e`). Say "0.85 to a `ZZ32` 5".
- *A test in the tree holds the prelude's half,* so "observed once" is too little. `compiler_tests/NumeralMostSpecificCompiled` asserts at 1.3 that the `ZZ32` power is `x (x x)` and differs from the `RR64` power. Run against the one library on 2026-12-25 it failed: "FAIL: the integer power of an RR64 multiplies" (`compile-ladder/plan-46/probes/tests-move/evidence/runs.tsv`, line 90).

**Against the plan ("every claim stays")**
- C2's last sentence fails the test: "microGPT's Adam step takes such powers of its betas, so the model's values compiled against the two libraries need not agree to the last bit (inferred)". The model does not compile against the prelude, which has no array type (R-305; F-11). The task would be a comparison of the model's compiled losses under the two libraries, and there is no such run to compare.
- What the fact does change, from a source: an assertion that holds the prelude's digits fails against the one library (`tests-move/REPORT.md`, the paragraph on the five assertions that go; `table.tsv`, line 381). State it as a property of the test, not as the plan of the move.
- C3's count can shrink to "nearly every power of 0.85 and 0.99 up to 1,000, in a Java transcription". It tells that the difference is the rule.

**Fails**
- Evidence: the path and the test above.
- Present meaning: the model sentence.
- Ownership, pointers: "F-323, P-162" are bare numbers. F-323 is the public bare `^` at `ZZ32`; P-162 is the decision on that binding.

The opening meets the rules.

## F-499

**Settled**
- *The counts of reads are those of the floor F1's leaf, which the tree does not have.* F1's `mul` stops at blocks of at most 16 multiply-adds, `i j k <= matrixGrain` (`perf-probes/microgpt-compiled/matrix-leaf.patch`); the landed `mul` stops where each dimension is at most the knob, 16 (F-506). F1's small leaves read the result matrix back many times, and those reads count as reads of a `__DefaultMatrix`. By arithmetic on the report's own figures (203,776 and 179,200 multiply-adds, two operand reads each): 89,200 of C4's 496,752 reads and 79,984 of C5's 438,384 are of the result. Nearly all of these go under the landed leaf. So on the landed tree the views' share would be about 47 and 34 %, not 39 and 28 %, and the library's two layouts would reach about 52 and 66 %, not 61 and 72 %. This is my inference and no run shows it. The writer should not print these figures. It should scope the counts to F1 and say that its leaf is smaller than the landed one (F-506) and reads the result more often, so the views' share is larger in the tree.
- *The products' counts* (5 of 47, 7 of 23) do not depend on the leaf. **They must stay:** F-500, outside the chunk, cites F-499 for them.
- *The list of views is beyond its support.* `Diag` (both programs) and `Select` are declared as matrices, but each has its own `mul`, and no log shows one as an operand of the library's product. The runs show `PView`, `UnheadsView` and `PlaneView` in C4 and `Window` in C5 (`unboxing-sliceH/REPORT.md`, section 6, the table of reads; `unboxing-slice3/REPORT.md`, section 3, item 1).
- *The APL program was not counted.* The limits do not say it.

**Fails**
- Scope: "Inside the library product's closures a step reads 496,752 elements in C4" and "reaches 61 and 72 % of the product's reads", as above. "Limits: counted on the compiled path, C4 and C5 unhacked, past their walls by scratch patches" leaves out the leaf. The walls are gone from the tree.
- Scope, C6: "a product of the weights needs the views to expose a store, or to be library matrices" holds only for a product that reads the weights' store directly. The Java product reached every view by gathering it through `get` (F-500).
- Opening: three claims, "each has a `TransposedMatrix` or a matrix view of the program's own vocabulary, and the weights are such views". One is enough: no library matrix product of microGPT's compiled step has two `__DefaultMatrix` operands.
- Line numbers: `FlatArrays.fss:36-105`, `ArrayAlgebra.fss:28-47`.

**Fates.** C1, C2 (the four observed views), C3 and C6 stay. C4 stays as shares with the scope above, no counts to the unit. C5: the product always writes its own new `__DefaultMatrix`; keep it in a clause if the writer finds a decision on the store's write path, else remove it. C7 and C8 in a few words.

## F-508

**Settled**
- The figures match the report (section 3) and were confirmed once on another boot: 11.80 and 11.02 ms at one thread (`java-baseline/yardsticks-2026-12-15.md`, sections 1 and 4). No later measurement exists; PLAN's "Speed." table still ends at climb batch 41.
- *What the citing texts need:* C1 to C4 (PLAN `:10`, `:14`, `:150`, `:161`; `HELD.md:79`, why four threads are slower; `tools/revival-page/README.md:50`; `docs/revival-story/state.json:21`; F-488 and F-491), and **the grain**: review-queue item 658 says "the steady step at (a) is F-508's", where (a) is the knob at its default. So "`FORTRESS_LOOP_CHUNK` unset, so the grain is 16" stays from C6.
- *Four threads:* slower by 9 and 8 % in the medians of five rounds, whose ranges overlap (one thread 9.73 to 12.13 and 9.49 to 10.42; four threads 11.02 to 13.02 and 10.25 to 13.64). "So four threads ran slower than one for both programs" should say that it is the medians.

**Fails**
- Present meaning: C5 sets the figures beside two older scratch floors. No decision rests on it; F-488 holds F1's step.
- Ownership: C6 and C7 hold the medians of the median step, the boot, the CPU and the load.
- Opening: "On the landed tree `b8fccfd90d`" may stand, as the plan keeps the commit; the first sentence of the body serves as well and leaves the opening in the words of a search.

**For the writer to test, not in the old text:** one run on another boot gave figures about 10 % higher. A reader with a new figure 10 % away would otherwise call it a change. Its source is the yardsticks note above. If it stays, it can carry "never differenced".

**Fates.** The command `perf-probes/naive-costs/run.sh <tree> steps` stays as the evidence's method: the yardsticks run repeated the measurement by it.

## F-509: remove

**The decision looked for,** by claim:
- C1 to C3, the count. The task is a new run of the ladder after a change, to compare with the last count. PLAN's "Runs." holds it ("46 on the landed tree at `b8fccfd90d`") and names the report. The worker decides the same.
- C4, the 7 that stop. The task is to decide whether a stop needs a ledger row. The report answers it (`base-measures/REPORT.md`, section 4: the ladder's own copies of the vocabulary's operations, "no row"), and PLAN leads there. That the model's three programs have no error site is F-58's.
- C5, how to read a move: a rule of reading that the count carries with it.

**Who cites it:** no live file. `perf-probes/switchover-inventory/REPORT.md:341` and the reviews of December are finished and keep their citation. The claim's own words ("V12Diag", the ladder) stand in no skill, test or tool outside the ladder's folder. PLAN's "after each landing, the ladder runs again" names no entry. Nothing to repoint.

## F-518: remove

**The decision looked for,** by claim:
- C1 to C3, the ratios. The task is reading a walk check after a landing. P-30 gives the rule, `tools/mg-run.sh` gives the pair for the landing at hand, and PLAN's "Runs." holds the ratios of the landings since climb batch 42. A ratio of climb batch 41 changes no reading of them.
- C4, that a ratio scaled by the clock shows more gain than the pair. The rule that follows, only a pair in one run measures a difference, stands in `fortress-repo`, `references/records.md`, "Timings and citations".
- C5 to C7 serve C1.

**Who cites it:** no live file. The measurement stands in the note that INDEX lists (`process-engineering/mg-same-host-2026-12-12.md`, section 4). Nothing to repoint.

## F-512: merge into F-513

**Settled**
- *C1, "every call", rests on a sample:* one call in 97, whose sites sum to 114,404 of 114,489 and 39,648 of 39,785 calls (`reviews/sized-bounds-review-2026-12-12.md`, claim 1). The code agrees: `opr[]` is `get(offset(i))`, and `mul`'s leaf, `tabulate` and the element-wise closures use `get`, `put` and `init0`. Name both kinds of evidence.
- *C2 is true today.* A program's view may subscript inside its own `get` (`Select.get`, `Diag.get`), so "a read of the product makes one check" is meant for the library's layouts.
- *C3, the share that the place needs:* rank 2 is about 59 % of C5's calls and 18 % of C4's (67,600 of 114,489; 7,200 of 39,785), and C5 makes three times as many. That is why the check shows in C5's step and not in C4's. The comparison with "the product's 438,384 and 496,752 reads" takes those from F-499, where they are F1's; leave it out.

**Fates.** C1 and C2 move whole. C3 moves as the shares. C4 (N's count) and C6 (the counter) go: no decision, and the report holds them. C5's sampling joins the evidence.

**Fails:** ownership (one subject with F-513); line numbers `:2640` and `:2628`, which six batch records since 2026-12-18 had to re-map (the entry's history).

**Repoint** (`explorations/coordinator/pages/arrays-in-fortress.html`, the source of the teaching page): `:1420` cites F-512 for C1 and C2, now F-513; `:1510`, `:1869` and `:2095` list F-512 beside F-513, so F-512 is cut there. The records of climb batches 42 to 44b that name F-512 are finished. In FACTS and POSITIONS no other entry points to it.

## F-513

**Settled**
- C1 to C6 match `offset-cost/REPORT.md`, sections 1 and 2; C7 matches section 1, item 6, and "For FACTS" 4; C8's two boots match the two reports.
- *C2 today:* the comparison chain and the method handle stand as described ("Not in the tree", above).
- *C7:* the plain tests were faster than O by 0.29 ms with Adam, 0.31 ms by the step alone, 6 of 7 rounds. "Not an upper bound" is the claim; one figure is enough.
- *C10, "not settable in this product JDK":* keep it in a few words, since a reader would otherwise try the flag.

**The opening.** It should lead to both subjects, where `offset` runs and what it costs, in one claim. The old one holds two ("C2 inlines ... at every compiled subscript", "the rank-2 check costs by ..."). A form that serves: on the compiled path the library's bounds check `offset` costs a rank-2 subscript through C2's limits on inlining, not through its own instructions. A reader who asks where `offset` runs finds it by the word `offset`, so F-512's claims are at home in the body.

**Fails**
- Comprehension: "At `ArrayAlgebra.fss:61`", "without them line 61's closure", "Removing the test's lines (O)", "more off C5's step than O on that floor". Say "C5's block product" and "removing the test".
- Ownership: C6, C8 and C9 give the effect in five figures; C11 the machine, two boots and four scripts.
- Line numbers: `:976-980`, `:20-22`, `:61`.
- C10, "the time of the cutoff and of the escaped Booleans is not separated (inferred)": what is inferred is that these two are the cost. That they were not timed apart is a plain limit.

**Fates.** One size, with its spread: removing the test takes 0.6 to 1.3 ms, 10 to 18 %, off C5's step on the two unboxed floors, in every one of 7 rounds; nothing measurable in C4, nor on F1. C9 stays only as "so a cost a call, taken from the step's difference, does not carry over to other sites", if the writer finds the decision (an estimate from a call count). What the runs do not cover stays: C5 alone for the inlining, one run a variant, one thread. `representation-design/00-rungs.md:62` and `02-loader-pass.md:354` cite F-513 for C1, PLAN `:176` for the refuted inference; the merged entry keeps both.

## F-514

**Settled**
- C1 to C5 and C9 match the report's sections 3 to 5; the patch is library text only.
- *C7 stays here* (the plan leaves it open). It is an alternative for the same decision, how to make the check cheap, and a reader of this entry would otherwise propose it. As a gain of its own it showed nothing (−0.70 and −0.60 ms, signs mixed on both floors), so it does not need an entry. "keeps only about 55 to 62 % of the test's removal" is of the Fortress leaf; on the Java product the check's cost under it lies within the spread. One of the two figures is enough, since "still costs 0.48 to 0.58 ms" says the same.
- *The limit "one thread"* also means that four threads were not timed.

**Fails**
- Comprehension: "C2 then inlines line 61's whole closure"; "slice H's leaf" without its access and counters.
- Present meaning: that it is not in the tree is only implied by "scratch patches". Say that the tree has the chained comparison.
- Evidence: "measured as F-513's timings" (see "For all entries").

**Fates.** C3 in one figure for each floor: 16 and 20 % off C5's step, against 10 and 18 % for the test removed; C4 within the spread. `02-loader-pass.md:354` holds the milliseconds itself. C5 stays: it stops a worker who would aim at fewer bytes. C6 stays with a few words on why it matters (P-190, no fast path for a named function). The 26 cases of `OffsetErrorCheck.fss` stay as evidence on both paths: a search of the test folders for the error's text ("out of bounds; got") finds no test of the tree that holds it. The opening passes if "take as much off C5's compiled step as removing the test" is kept to one claim; a shorter one names the three `offset`s, plain `<` tests and the kept error.

## F-515

**Settled**
- *Only the one library's class makes a new object.* C2 is true of `ProjectFortress/src-one/.../runtimeValues/FBoolean.java`. The prelude's class of the same name, `ProjectFortress/src/.../FBoolean.java`, the team's, already has `TRUE` and `FALSE` and answers `x ? TRUE : FALSE`. So the opening's "in the compiled runtime" is too wide, and the report's section 6, which asks to change the prelude's copy alike, is wrong. This is a sentence to add, read in the code: a worker who builds it changes one class, and gives it the form that the team's own class has.
- *C5 holds in the code:* `nativeHelpers/equalityRule.sEquiv` compares two `FBoolean`s by `getValue()`.
- *The figures:* 0.73 and 1.08 ms with Adam, 0.97 and 1.23 by the step alone, so "0.7 to 1.2" spans both ways of counting. PLAN `:176` cites the entry for "0.7 to 1.2 ms off C5's step"; keep that range, once.

**Fails**
- Scope: "in the compiled runtime", as above.
- Ownership: the timing stands in the opening and three times in C3.
- Comprehension: "slice H's leaf"; "the class put first on the class path of a scratch shadow".
- Line number `:20-22`.

**Fates.** C1, C2, C3 (once), C4 in a clause, C5. "With it, what the bounds check still costs falls within the spread" stays: it tells that the two repairs overlap (F-514). On the Fortress leaf the two together were mixed, so 1.27 ms is the Java product's alone; cut it or say so.

## F-516

**Settled**
- *C1 to C3* recompute from the site tables (55.3, 77.3 and 7.0 %; the review, claim 2). The proof is a reading of each site.
- *C6 is right and its report is wrong.* The report says that a subscript leaves the checker as a `SubscriptExpr`. In the code `PreTypeCheckDesugarer.desugarComponent` runs `AssignmentAndSubscriptDesugarer`, whose `desugarSubscriptExpr` writes `a[b,c,d]` as a method call, before the checker; the history of 2026-12-13 notes the correction. Keep the entry's form. The route by name: `PreTypeCheckDesugaringVisitor.visitLoop` for the loop. F-452 states the subscripted assignment, not the read, so its few words should say so.
- *C4:* "on the floor F1 both moved within the spread" is the report's word, but its table has one sign in each case (C4 +1.04 ms, C5 −0.44 ms, three rounds). "Nothing established on F1" is safe.
- *C8 gives a review's reading as the decision.* P-190 forbids "a proof that removes a check" for a named function. The curator refused the table of tabulators himself. That P-190 also reaches the rule on `(lo#n).loop` is the array review's reading, which leaves the point to him, since the specification makes a range part of the language (`array-design-decisions-2026-12-12.md`, section 9, 8a). Keep whose each one is.
- *C9:* neither built nor measured, still true; the reach of the typed index, all of the 55 and 77 %, is inferred there.

**Fails**
- Comprehension: "way 8a of ... fork 8", "(8c)", "(8i)" are letters of the review. Say what each is; the section's name, "9. Fork 8: the bounds checks that the static sizes can remove", goes to the Detail.
- Opening: two claims, the share and "by two rules that the tree does not build".
- Ownership: C11's machine, boot, priority and loads.
- Line numbers in C6.

**Fates.** C1 to C3 and C6 to C9 stay. C4 once: 1.1 ms, 19 %, off C5's step on the Java product, in every round by the fastest step and mixed by the median; nothing in C4. C5 as a pointer (F-513, why the rank-2 check costs). C10 stays.

## F-517

**Settled**
- C1 to C5 and C9 match the report's sections 4 and 5, one run a variant. "The removal's own part about 0.1 ns" is right: the report's 0.11 to 0.14 is corrected to 0.07 to 0.11 by the review, section 4.
- *C10 needs a condition, or it contradicts F-501.* "the `int` counters 0.5 to 0.7 ms": this was measured with plain access **and with the arithmetic on the indices in `int`s too** (slice 2's Z). F-501 has the same counters moved to `int` slots with their operators still boxed: the step is 30 and 24 % slower. A worker who reads F-517 alone would build the slots first. The writer adds the condition with a pointer (F-501, counters without their operators).
- *C10 against F-498:* plain access takes 1.2 to 1.9 ms here and 11 to 14 % there, on different floors; no conflict.

**Fails**
- Consistency: C10, as above.
- Opening: "only where the loop's strides are constants; a `double[]` store of exactly the operand's size changes none" holds two claims, and the first leaves out what C9 adds. What all claims share: constant strides, `int` counters and plain element access together.
- Comprehension: "way 8h of ... fork 8"; "slice H's rule r".
- Ownership: C6, C9, C10, C12 and C13 hold eight figures, two flags and the tools.

**Fates.** C1 to C5 stay; the names of the two optimizations can go to a word. C7 and C11 stay as the plan says: the copied kernels are keyed to `Matrix`'s `mul`, and the leaf's constant strides came from a rule that names two library classes, so P-190 rules out both as designs. C8 stays as the general form (F-129, the sizes that the class loader writes in), with the limit that strides from general reads are not measured. One size: the removal itself is below what the step's timing resolves (0.07 to 0.09 ms of about 5), while plain access and `int` counters, which it needs, are worth 1.2 to 1.9 and 0.5 to 0.7 ms. "Still 1.6 to 2.7 ms slower than the Java product with copied kernels" compares with a build that P-190 rules out; remove it unless the writer names a decision.

## For the applier and the coordinator

- PLAN `:176` says that document 2 "still repeats the inference that F-513 refutes, that the cost is the call (`representation-design/02-loader-pass.md:351`)". It no longer does: `0b8ac2c5c9` restated section 9.1 from F-513 and F-514. The sentence can go.
- PLAN's step 2, "After each landing, the ladder runs again": no batch text since climb batch 42 names the ladder. Whether the line still holds is the coordinator's to say. It does not change F-509's removal.
- The teaching page (`pages/arrays-in-fortress.html:723`) repeats F-499's shares of reads (39 and 28 %) as the programs'. They are the floor F1's.

## Questions that a read does not settle

None holds an entry back. One needs a run, if a design ever turns on the figure: how many of the landed product's reads go through the programs' views (F-499).
