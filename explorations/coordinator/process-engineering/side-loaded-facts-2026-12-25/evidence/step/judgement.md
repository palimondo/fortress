<!-- The judgement of the re-sort's chunk "step" of FACTS (F-495, F-499, F-508, F-509, F-518, F-512 to F-517), 2026-12-25: the verdict on each entry after the second cold read, with the source checked; 10 apply (7 lines, 1 merge, 2 removals), F-516 held for three phrases; the trial on a scratch copy, the measures, and what waits on the applier. -->

# Chunk "step": judgement

Base: the eleven lines of FACTS are the same at `08c51ab680`, the plan's commit, and at `686e65dc2a`, `main`'s head now, which has the chunks "bench", "jvm" and "runtime". "SB" is `perf-probes/sized-bounds/REPORT.md`, "SBR" its review, `reviews/sized-bounds-review-2026-12-12.md`, "OC" `perf-probes/offset-cost/REPORT.md`, "AD" `reviews/array-design-decisions-2026-12-12.md`, section 9, "BM" `compile-ladder/plan-42/probes/base-measures/REPORT.md`, "YS" `java-baseline/yardsticks-2026-12-15.md`. Nothing was compiled or run; the code was read.

**Verdicts: 10 apply, 1 hold.** `final.apply` is `proposals.apply` without the block of F-516: F-495, F-499, F-508, F-513, F-514, F-515 and F-517 rewritten, F-512 merged into F-513, F-509 and F-518 removed.

## The groups

- **G1, applied together: F-513, F-512, F-514, F-515.** F-513 takes F-512. F-514 and F-515 name the two scratch builds that F-513 describes, and F-514's limit on the boxed product is F-513's.
- **Applied alone:** F-495, F-499, F-508, F-517, F-509, F-518.
- **Held alone:** F-516. No applied entry points to it, and its old text's pointers (F-452, F-497, F-500, F-513) still find their claims.

## Each entry

- **F-495: apply.** Both failures of the check are settled. The test fails against the one library in both runs on record: `runs.tsv`, line 90, and probe-x's `REPORT.md`, section 2, (d). It fails "at each power where the two differ", since 10 of the 2,000 agree (the prelude-harvest report, 3.1). The body is in `CompilerBuiltin.fss`, `opr ^(self, other:ZZ32): RR64`, and squares; the one library's is a bare binding over `doublePowInt`. P-162 names `RR64`'s power and the bare binding at the prelude's narrow header, as the entry says. The numeral exponent: the test asserts `x^3 = x^e`. The removal of the sentence on Adam's betas passes: the model does not compile against the prelude, so nobody makes that comparison.
- **F-499: apply.** The products (47 and 23, of which 5 and 7) are slice 2's table, the views in the logs slice 3's section 3, the 61 and 72 % slice H's section 6. The inferred sentence holds in the code: F1's leaf stops at `i j k <= matrixGrain` (`matrix-leaf.patch`), the tree's at 16 in each dimension (`mma`, `mm`), and the leaf reads the result back wherever it adds to it. It changes a decision, since a reader would take the two shares for the tree's. The removal of `Diag` and `Select` is right: each has its own `mul`. That every write is to a `__DefaultMatrix` decides nothing: `mul` makes its own result.
- **F-508: apply.** All figures at BM, section 3: the medians, the overlap of the ranges, 10 to 22 % between the two medians. The later run, YS, sections 1 and 4: 11.80 and 11.02 ms, and 15.75 against 11.80 ms for C4's median step. The sentence on 10 % passes the test: PLAN's "Speed." table sets the next landing's figure beside this one.
- **F-513: apply, G1.** The failures are settled. The five calls with the outer `NOT`: OC, section 1, item 1, and the code of `offset`, `NOT` and `AND`. The inlining evidence bound to the two builds: OC, section 8. The product is `Blocks`' `opr juxtaposition` in `ArrayAlgebra.fss`, OC's line 61. The three timings, 0.98, 0.58 and 1.27 ms, each in 7 rounds: SB, "The numbers", and OC, section 4. No gain on F1 at one thread, and mixed signs at four: SB's table. That the two effects make the cost stands as inferred, as OC, section 2.4, has it, though the opening states the cause: an opening carries no limit, and the old one said the same. The 0.3 ms of the plain tests, in 6 of 7 rounds: OC, section 1, item 6.
- **F-512: apply, the merge into F-513, G1.** Its claims stand there: every call from a subscript, the product's reads by `get`, one check and two, the shares at rank 2 (67,600 of 114,489, 7,200 of 39,785), the sampling. The word `offset` in F-513's opening leads to them. The removal of the count under the Java loop and of the counter passes.
- **F-514: apply, G1.** The opening is bounded to C5's step. The new limit is right: OC timed the two unboxed builds alone (sections 7 and 8), and the tree's product is boxed. The patch's text agrees with the form given. "0.5 to 0.6 ms" and "nothing measurable" are the check's cost under the generator's rule, OC, section 4. No test under `ProjectFortress/` holds the error's text; I searched again. That P-190 does not rule the form out is given as the probe's reading.
- **F-515: apply, G1.** Both classes read: the one library's makes each Boolean through a method handle; the prelude's, David Chase's, has `TRUE` and `FALSE`. So the correction of OC's section 6 is right, and it changes what a builder edits. The range, 0.73 to 1.23 ms, and what the two changes give together: OC, section 4.
- **F-516: hold.** Three phrases of the fix round say more than their sources, and nothing in the folder settles them. The rest of the text holds at SB, SBR and AD.
  - The opening, "suffice to prove". By SB, section 3, the second rule "needs a promise of the library", which "nothing in the tree states". All of C4's 77 % and 48 of C5's 55 % rest on it, and the body says so two sentences later. The old opening had "prove ... by two rules". The second reader found the title stronger than the body.
  - "For the first rule the checker lacks one thing". SB, section 9, names a second thing for this rule, "a mark on the subscript node, or its rewriting in the checker"; AD, 8a, has the same mark, and SBR, L1-c, asks for another at the `for`. Who sizes the rung from the entry sizes it too small.
  - "Three ways to build a proof were weighed". AD weighs six: 8a, 8b, 8c, 8i, 8j and 8k.
  - The fix of each is in `queue.md`. With the three the entry can be applied.
- **F-517: apply.** The three conditions: SB, section 5, "Three things must hold". The instances and the views: the same section. The condition on the gain of the `int` counters (rule i with Z) agrees now with F-501. P-190 rules out both builds: F-500, and AD, 8f and 8h. The class loader writes the sizes in already: F-129. What leaves the entry decides nothing.
- **F-509: apply, removed.** I looked for a decision on a run of the ladder after a change and on whether a stop needs a row. PLAN, "Runs.", has the count of 46 and BM, whose section 4 says that the seven need no row. No live file cites the entry.
- **F-518: apply, removed.** I looked for a decision on a walk check, and on the leaf of `mul`. P-30 and `mg-run.sh`'s pair answer the first, with PLAN's later pairs. The second is review-queue item 658, which has the speed probe's own figures under walk. That only a pair of one run measures a difference stands in `fortress-repo`, `references/records.md`. No live file cites the entry.

## Small points that stay

None changes what a worker does, so none holds its entry. They are for whoever next edits these entries.

- F-499, "the floor of the unboxing probes" explains F1 by the word that the reader lacks. F-497 has it, and `concepts.md` asks for it in the skill.
- F-513, "the transaction test stay calls": it is the test at the loop's mutable sum (OC, section 2.1), not at the matrix's elements, whose access is plain in the second build.
- F-514, "nothing measurable with the Java loop" is what the check still costs under the generator's rule. The rule itself took 0.70 ms off there, with mixed signs.
- F-515, the opening can be read as a state of the tree. The next sentence corrects it.
- F-517, "such general reads" has no word before it that it points to: AD, 8h, means a read through a protocol, or a `get` that C2 inlines. The gains of plain access and of the counters are C4's and C5's together: 1.9 and 1.2 ms, 0.5 and 0.7 ms.

## Rows and repoints

No row changes: no `proposals.rewrite` and no `proposals.add`, so no `final.rewrite` and no `final.add`. No row names an entry of the chunk. No `splits/`. `final-repoint.md` holds every repoint of `repoint.md`; I read each cited line, and its words and numbers are right today. A search of the tracked files finds no other live citation of F-509, F-512 or F-518.

`concepts.md`: I added one term from the second cold read, the library's two matrix objects. "Scratch floor" and "leaf", which slowed him most, are there.

## The mechanical checks and the trial

- An opening that holds `R-N`, `P-N` or `F-N`: none printed. A row that names an entry or a decision: no row files. A line number in an applied line: none.
- `clean.txt` and `proposals.apply` hold the same eight lines, and `final.apply` seven of them, letter for letter.
- On a scratch copy of FACTS, POSITIONS, the ledger and their histories at `686e65dc2a`, the rest of the tree linked in, with `--root`: `ledger-clarity/apply.py`, "0 changes"; `record.py apply final.apply`, exit 0, seven entries "rewritten", F-512 "merged into F-513", F-509 and F-518 "removed"; `record.py check`, and with `--base HEAD`, "FACTS.md 523 entries, POSITIONS.md 136 entries; 0 failures", with the reports that it gave before (from 122, section 2, size 2). POSITIONS is unchanged, no pointer to F-509, F-512 or F-518 is left in either, and each of the seven lines stands in FACTS letter for letter. The copy is deleted, and `md5sum` shows `main`'s files unchanged.

## Measures

- **Entries:** 11 old, 8 new, of which F-516 stays old.
- **Characters:** 19,061 old, 17,542 new. **Openings:** 1,891 old, 1,038 new.
- **Claims** (100 in `plan.md`): 63 kept in their entry, 6 moved (F-512's C1, C2, C3, C5, C7 and C8, to F-513), 0 sent to a row, 0 kept for a receiver's chunk, 19 removed whole, 12 held (F-516's). Removed: the seven of F-509 and the seven of F-518; F-512's C4 and C6; F-499's C5; F-508's C5; F-513's C6. Many of the kept and moved claims lost figures, the machine or names that the reports hold.
- **Rows:** 0 rewritten, 0 added.
- **Entries over 600 characters:** 11 old, 8 new.
- **Tokens that the writer stream wrote:** 298,556 (`writer-1.log`) and 59,020 (`writer-2.log`, context 357,576).
- **Each entry's length**, in characters; the last column is `wc -c` of the applied line with its newline:

| Entry | Old | Checker's new | Final | Opening old | Opening final | `wc -c` |
|---|---|---|---|---|---|---|
| F-495 | 1,070 | 1,418 | 1,476 | 131 | 126 | 1,477 |
| F-499 | 1,900 | 2,036 | 2,082 | 216 | 89 | 2,083 |
| F-508 | 1,349 | 1,274 | 1,347 | 128 | 114 | 1,348 |
| F-512 | 1,393 | merged | merged | 191 | | |
| F-513 | 2,738 | 3,036 | 3,331 | 215 | 149 | 3,332 |
| F-514 | 2,118 | 2,175 | 2,404 | 164 | 156 | 2,405 |
| F-515 | 1,176 | 1,527 | 1,589 | 146 | 118 | 1,590 |
| F-516 | 2,337 | 2,552 | held: 2,337 (the new text 2,827) | 140 | 140 (125) | |
| F-517 | 2,711 | 2,829 | 2,976 | 185 | 146 | 2,977 |
| F-509 | 993 | removed | removed | 165 | | |
| F-518 | 1,276 | removed | removed | 210 | | |

## For the coordinator

- **F-516 needs three phrases, not a decision.** `queue.md` has the item and the three sentences. The queue's own rule keeps out what the sources settle, so he need not be asked.
- **`explorations/coordinator/PLAN.md:176`** says that document 2 still repeats the inference that F-513 refutes. It no longer does: `representation-design/02-loader-pass.md`, section 9.1, gives the cause from F-513. The clause can go.
- **`explorations/coordinator/pages/arrays-in-fortress.html:1845`**, "The probe infers that the cost is the call, not the test": F-513 refutes it, and F-514 has the measurement that the line expects from rung F8l.
- **`explorations/coordinator/pages/arrays-in-fortress.html:723`** gives the scratch floor F1's shares of reads as the programs' own (F-499).

## For the chunks that follow

- Claims kept in a giver for another chunk, and claims of a giver outside the chunk: none.
- Homes that depart from the plan: none. Three claims that the plan kept are cut: F-495's sentence on Adam's betas, F-499's C5 and, in F-508, the words "never differenced", a rule that `references/records.md` states.
- For the applier, with G1 (`final-repoint.md`): `pages/arrays-in-fortress.html:1420`, F-512 to F-513, with the report for the two counts; `:1510`, `:1869` and `:2095`, F-512 cut; `:1845`, F-513 kept and the two reports added. With F-499: `:723`, F-499 kept and slice H's report added.
