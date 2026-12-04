<!-- The re-sort's chunk "runtime", night of 2026-12-04: the judge's verdict on each of its 29 entries after the second cold read, with the source checked; each merge and move ruled as one group; the scratch run of the final files; the chunk's measures; and the lines for the chunks that follow. 29 apply, 0 hold. -->

# Chunk "runtime": judgement

Base: `main` at `204fb4175`. FACTS, POSITIONS, the ledger, PLAN and the review queue are unchanged since 2026-12-02 (their last commits `c9f1537c2`, `a58cabaa3`, `1f884140f`), the plan's base. Read: `proposals.md`, `proposals.apply`, `clean.txt` (its entry lines equal `proposals.apply`'s), `proposals.rewrite`, `proposals.add`, `repoint.md`, `concepts.md`, `assessment.md`, `check.md`, `cold-read-2.md`, `plan.md` (its head and each entry's claims), `resort.md`, `GOAL.md`; each entry's old line against its final line by a word diff; the judgements of the chunks classes, comprises, integers and numerals for lines on this chunk; the sources named below. F-179 is not in this run: the assessor kept it as it stands.

**Verdicts: 29 apply, 0 hold.** Each failure that `check.md` named is closed in the final text, and I read each against its source. The second cold reader raises terms, which `concepts.md` now lists, and points in words that the old lines already held; none leads a worker to act wrongly. Three small points stand in applied text and are listed under "For the coordinator": F-352's line names three of the trait table's four apis, F-351 does not carry F-333's report pointer, and F-381's "every command" reads wider than meant. One repoint that `repoint.md` misses, `PLAN.md:9` on F-352, is in "For the chunks that follow".

`final.apply` is every block of `proposals.apply`, in its order. `final.rewrite` is every line of `proposals.rewrite`, `final.add` the row of `proposals.add` with its section and label lines, and `final-repoint.md` every line of `repoint.md`. There is no `splits/`. `concepts.md` gains ten terms from the second cold read and two lines for the skill writer. `queue.md` holds no item: no entry is held, and `proposals.md` writes no question for the curator.

## The groups

- **G1, the rehearsal and the second set: F-353 merged into F-396; F-352 cut to its claim 8; F-381, F-358.** F-396 takes F-353's main claim, the second set, fixed from `main`'s `src-one` (claim 6), and its claim 9; F-381 takes F-353's claims 2 and 12 (one JVM serves one library, `probe-y.md` section 2). F-396 takes F-352's claim 7 (R-995) and, against the map's cut, the part of claim 6 that P-33 and `PLAN.md:79` rest on, that the walls stood one behind another; F-358 names its scratch tree by what it was. F-352 keeps tonight only claim 8, for the chunk classes. The repoints `sources.md:1518`, `PLAN.md:12`, `:79`, `:108` and P-33's pointer go with it, and `PLAN.md:9` (below). F-353 cannot merge apart from F-396's line, nor F-352's claims leave apart from F-396 and F-358, so the five entries are one group. Applied.
- **G2, the forks: F-19's claims 4 to 11 into F-350; F-356's grain.** F-350's opening names both paths, so a reader who looks for walk's forks finds them; F-356 keeps P-175 beside its pointer to F-350, and F-350 builds P-175. Applied.
- **G3, the atomic expression: F-374's claims 7 and 8 into F-351, with `AtomicExprCompiled` and its report copied; F-333's claim 4 (chunk natives) into F-351.** The repoints `sources.md:1363`, `:1365`, `key.md:108`, `:112` go with it. Applied.
- **G4, varargs: F-86's code-generator half into F-390; R-604 and R-1017 without "F-390".** Applied.
- **G5, the boxes: F-301's claims 6 and 7 (chunk natives) into F-11, with a copy of its claim 8; F-302 points to F-11 for their conditions.** Applied.
- **G6, F-414's claim 3 (chunk classes) into F-117**, with `TupleLocalVarCompiled` and its report section. Applied.
- **G7, F-181's claim 8 (chunk classes) into the new row R-?1**, sibling R-50, not F-34; R-1076 loses "F-34". Applied.

## Each entry

- **F-9: apply.** The check's three points are in: R-69 gives the error, `Vector is undefined.`, and its probe is gone, as R-69's notes say; `f(i: Index)` cites "R-69's notes" again; the prelude's library api is named as one file of the prelude. The sentence from "Walk cannot do so" to "(R-833)" is kept word for word for F-7 (chunk harness), whose writer takes it (`harness/proposals.md`, "F-7"). The second reader's doubts ("the Java checker", one switch or two) sit in that sentence, which leaves with it; "the Java checker" is added to `concepts.md`. Checked: old F-9, R-69, R-833's claim.
- **F-11: apply, G5.** Claim 5 is scoped to the prelude, and the one library's `OneLibraryDot.test` runs the dot product, as the assessor and the checker read. "The library's form and the prelude's" is now the `builtinPrimitive` binding against the prelude's `import java` alias, which `perf-probes/helper-calls/REPORT.md` section 5 gives ("`addLib` and `addImp` are the same, down to the constant-pool entry"; "The bytes. The same"); the row lift is `perf-probes/kernels/REPORT.md`, "(c) `krows`". The evidence sentence copied from F-301 bounds the boxes to the trait form, as its source does. The second reader's "main representational cost" is the old opening. Checked: both reports' sections, F-301 at the base.
- **F-12: apply.** The check passed it. The transaction check is a bare verdict with R-641, which holds it for every mutable local; the cut pointer to F-40 changes no decision. "The native wrapper" is in `concepts.md`. Checked: old F-12 by word diff.
- **F-19: apply, G2.** Claims 4 to 11 stand in F-350; the four sections replace the line numbers; "(where each path forks: F-350)" leads to them. `key.md:112` and `:213` cite F-19 for the specification's rule, which stays. Checked: old F-19 by word diff against F-350's final line.
- **F-350: apply, G2.** The dropped conditions are back, and they are the code: `CodeGen.evaluateSubExprsAppropriately` calls `forExprsParallel` only where `pa.worthParallelizing(x)`; `forDoParallel` calls `genParallelExprs`, which calls `forkIfProfitable` on each arm after the first. "Splits into two halves, a call's two arguments, which can fork" is P-175's `red.join(loop'(lo, mid-1), loop'(mid, hi))`, and P-175 itself says "F-350 gives what it does now". The second reader's "an exception leaves no arm running" beside the `VirtualMachineError` is the old line's. Checked: `CodeGen.genParallelExprs`, `evaluateSubExprsAppropriately`, `forDoParallel`; P-175; R-987 by the check.
- **F-302: apply.** The check passed it. The opening states the limit that holds today; the depth 12 is the trait form's, as its body says. Checked: old F-302 by word diff.
- **F-351: apply, G3.** The opening holds one claim. "A nested block is not atomic against a plain write that another thread of its outer block makes (R-984, an open gap)" is R-984's claim ("not atomic with respect to a write that another thread of its outer block makes outside a nested block"). F-333's claim 4 comes with `ArrayStoreJUTest` but without F-333's report, `rung-array-store/REPORT.md`, "What changed and why", whose bullet on `Transaction.java` gives the slot keys; the entry names `Transaction.java` as read, so no decision turns on the pointer ("For the coordinator"). Checked: R-984, `rung-array-store/REPORT.md`, F-333 at the base.
- **F-355: apply.** "1,200 times slower than this baseline a step, and 2,600 times a position" is `python-comparison.md`, "1. The answer" ("1,180 as each program runs"; "2,600 times"). "Fork medians" is in `concepts.md`. Checked: that section.
- **F-356: apply, G2.** The coverage failure is closed: "(the grain, by the curator's decision P-175: F-350)", and F-350 builds P-175. "Its vocabulary" is in `concepts.md` (the model's vocabulary, P-87). Checked: P-175.
- **F-357: apply.** The check passed it. The claim is a limit of the model program; the added sentence changes a decision (no library row, no repair of the library's reader).
- **F-358: apply, G1.** "A loop of this shape, over 1,000 elements, runs on `main`, untimed" is right: `OneLibraryDot` runs 1,000 products once. The scratch tree is named by what it was (`switch-rehearsal.md` section 1). Checked: old F-358 by word diff.
- **F-418: apply.** "Compiled under the one library" is back: walk answers these methods with its glue (F-335), and under the prelude `Thread` is undefined (R-82's claim). Checked: old F-418, F-335's final line.
- **F-34: apply, G7.** The patch is named from `plan-31/PROBES.md` section 3 ("which applies `measure-hacks.patch` (the rehearsal's naming tables and converters, its trait-table search)"). F-181's claim 8 goes to R-?1: F-34's opening would not lead a reader to it. Checked: `PROBES.md`, R-50, `git grep -l ArrayComprehension` on `compiler/codegen/` (empty).
- **F-58: apply** (investigate, its count kept). Claim 8 is restored as an earlier measure, since `PLAN.md:112` cites F-58 for it and decision D rests on it; "decision D, its sized array types, is open" is P-87's ("Decision D, still open"). The 42 are scoped to `c0c35b4f9e`, and the opening carries no count. The site at line 72 keeps its kind, "a scalar beside an array without sizes", and `model-diffs.md` section 5 gives its line, so the classes judge's removal of F-369's claim 8 ("F-58 holds the model's site at line 72") keeps its home. The writer's run question is the coordinator's (below). Checked: P-87, `PLAN.md:112`, `classes/judgement.md`, F-369.
- **F-61: apply.** Each step's state is a present property: F-67's opening (the checker checks `nat` and `int`), F-53's (the distance is 0 at climb batch 37b's gate), F-32's (28 bindings still name glue classes). `PLAN.md:65` cites F-61 for the steps, which stay. "The number tower" is in `concepts.md`. Checked: the openings of F-67, F-53, F-32, F-131.
- **F-86: apply, G4.** The check passed it; the message is F-390's now.
- **F-335: apply.** The check passed it; each handle says what its P-entry holds.
- **F-352: apply, G1** (its line tonight). The kept line stands alone, from `TraitTable.scala`'s hack ("A terrible search hack to try to get around the apiName bug"). It names `CompilerBuiltin`, `CompilerLibrary` and `CompilerAlgebra`; the hack also searches `GeneratorLibrary`, its fourth loop. The line lives only until the chunk classes lands, F-391 there names the four (`classes/concepts.md`), and no action turns on the fourth ("For the coordinator"). The removals pass the test (below); of their live citers, P-33 and `PLAN.md:79` (the walls) and `PLAN.md:12` are in `repoint.md`, and `PLAN.md:9` is not: it cites F-352 for "In a scratch tree switched onto the one library, three small programs ran compiled, but no matrix, none of the library's own array algebra and no microGPT". F-358 holds that ground ("It says nothing about microGPT's kernels: no matrix, no library reduction and no parallel loop ran"), and F-396 runs the other two programs on `main` (`OneLibraryRunHello`, `OneLibraryArr`), so the claim is not lost; the repoint to F-358 is listed for the applier. Checked: `TraitTable.scala`, `PLAN.md:9`, `:12`, `:79`, P-33.
- **F-353 (merge into F-396): apply, G1.** The check's rule failure is closed: F-396 takes the main claim. Its twelve classes are `src-one`'s (listed by `find`). `PLAN.md:108`'s "about 200 s a gate, F-353" goes to `probe-y.md`, "Questions for the curator" ("two rungs, perhaps three, about 200 s"), which holds it. Checked: `ProjectFortress/src-one`, `probe-y.md`.
- **F-381: apply, G1.** The check passed it. "Unset, every command reads the compiler's prelude" is the old words, moved up; the second reader took it as the compile-side commands, as meant ("For the coordinator").
- **F-390: apply, G4.** The check passed it: six `OneLibraryVarargs*.test`, and R-1098's few words say what is contested.
- **F-396: apply, G1.** "Can run" in the opening; R-995's two names are its claim's ("its `RTTIc` holds the trait's interface, descriptors the carrier"); "`=` of two empty lists" and the vectors filed at R-643 "by the shape of its failure" are `rung-one-library-run-walls/SKEPTIC.md`, its table (`SkOneList`, `SkOneVecOps`) and finding 8; R-1140 and R-1149 hold the messages cut. "Met the switch-over's walls one behind another, each found only once a hack passed the one before it" is the rehearsal's method ("push, hacking past each wall", section 2 "in the order met") and P-33's reason. The second reader's doubt on "need no class of the second set" reads as meant: the payload classes have one copy, in `build`, over whichever `FValue` the class path puts first. Claim 14 is kept for F-408, which the chunk export says holds it already. Checked: `src-one`, R-995, R-1140, R-1149, `SKEPTIC.md`, `switch-rehearsal.md`, P-33.
- **F-410: apply.** The opening says what the body gives. The second reader's conflict with the skill is the skill's: `compiler.md:50-51` still lists R-1101 and R-1102, both FIXED; listed for the skill writer. Checked: R-1101, R-1102, `compiler.md:48-51`.
- **F-97: apply.** All 18 stop at `disambiguate`, and 'Array is undefined.' is the first error of 8 (`microgpt-phase.md`: also `ImmutableArray`, `DelegatedIndexed`, `Char`, `Vector`); the sentence now gives it as an example. "MicroGPT's eighteen components" is in `concepts.md`. Checked: `climb-batch-35b/gate/ladder/microgpt-phase.md`.
- **F-109: apply.** The check passed it. "An approved test line" is in `concepts.md` (`rung-flat-tower/REPORT.md` section 9).
- **F-117: apply, G6.** The check passed it; the cell's type is marked as the worker's choice with its report section.
- **F-373: apply.** Claim 8 is corrected from its rows: R-1040 is NEGATIVE-VERIFIED, implementation gap (walk), "The specification names no `LabelException`"; R-1041 is CONTESTED, "The specification is silent"; R-1042 is CONTESTED, "Unsettled: which reading stands". R-340 holds the workaround ("bind it first"). Checked: the four rows.
- **F-374: apply, G3.** "Choice A1" in place of "fork A1"; R-112's notes hold the cause (`SEQV` compares cells by identity) and `Lazy`. Checked: R-112.
- **F-401: apply.** The check passed it; R-1041's few words agree with its notes ("Such an exit commits the `atomic` blocks it leaves, on both paths").

Every removal passes the test of "What stays, and what is removed": F-58's claim 4 (the sites' lines; their kinds stay, and the report's section 5 gives each line), F-352's claims 1, 3 to 5, 10 and 11 (the scratch tree's history; F-381, F-396 and F-358 hold what runs and how) and 2 and 9 (repeats of F-381 and F-396), the rest of its claim 6 (sixteen walls, each row fixed or fixed under the selection), F-353's claims 1, 3 to 5 and 11 (probe Y's history) and 7, 8 and 10 (repeats of F-336, F-396 and F-410), F-396's claim 6 and F-410's claim 6 (F-336 holds both), F-97's claim 4 (the list file's header holds the 197). The checker searched for live citers; I found one more, `PLAN.md:9`, whose ground stands in F-358.

## Rows

`final.rewrite` and `final.add` are every line of their proposals. No row names an `F-N` or a `P-N`, and no row of the copy's ledger names an entry of this chunk. R-604 differs from its row only by "Codegen: F-390." cut; the `assert` clause that the first round cut is back. R-1017 says "compiled, it stopped at R-1091 (fixed since) and was not run again", since R-1091 is FIXED, and P-148's substance in words, "so its rung also times the checker", which is P-148's "The rung times the checker before and after its change"; the path prefix `scala_src/typechecker/impls/` is cut for room. R-1076's found-by cell says "codegen measure". R-?1 holds the code generator's half of array comprehensions, by reading, sibling R-50; its found-by cell is the map that F-181's history names (`coordinator/map/spec-to-implementation.md`, its row "array comprehensions": "**no `forArrayComprehension`**"). Lengths with `wc -c` on the copy's ledger, row and notes cell: R-604 1,112 and 680; R-1017 1,196 and 679; R-1076 434 and 48; R-?1 (row 1237 on the copy) 914 and 437. All under 1,200 and 700.

Applied entry lines with `wc -c` (bytes, with the newline), on the scratch copy: F-9 907, F-11 1,685, F-12 1,201, F-19 924, F-350 3,071, F-302 1,289, F-351 2,451, F-355 1,540, F-356 1,413, F-357 879, F-358 1,606, F-418 805, F-34 1,942, F-58 2,324, F-61 864, F-86 773, F-335 1,515, F-352 501, F-381 1,265, F-390 1,979, F-396 3,469, F-410 1,316, F-97 918, F-109 749, F-117 1,111, F-373 2,005, F-374 1,353, F-401 1,584.

## The scratch run

On a copy at `/home/user/fortress/tmp/judge-runtime/` (FACTS, POSITIONS, the ledger and their histories copied at their paths; the rest of the tree linked in), with `--root`:
- `ledger.py add` of `final.add`'s row, section 12: "row 1237". I replaced `R-?1` by `R-1237` in a copy of `final.apply` (it stands only in F-34's note); the real number is the one that the landing gives.
- `ledger-clarity/apply.py` on this folder: "row 604: rewritten (1111 characters)", 1017 (1,195), 1076 (431); "apply.py: 3 changes".
- `record.py apply --by 'the re-sort, chunk runtime'`: the 28 lines "rewritten", "F-353: merged into F-396", "F-396: F-353 merged in, rewritten".
- `record.py check` and `record.py check --base HEAD`: "FACTS.md 347 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, size 2", the same report as `main`'s check (348 entries there). `ledger.py check`: 1,236 rows, "0 fail the template"; with `--base HEAD` its one finding is the new row ("gone none; new 1237"). `ledger.py landing-check HEAD`, HEAD then `58a8739b9`, with the same record files: "58a8739b9..HEAD: no finding".

Nothing on `main` was changed: `git status` shows no tracked file changed.

## Measures

- **Entries:** 29 at the base; 28 after (F-353 merged). F-352 merges into F-396 once the chunk classes lands, which makes 27.
- **Characters:** 41,265 become 41,395. **Openings:** 5,340 become 3,996. Python `len` of each line, and of its bold title, old at `main`, new from the scratch copy.
- **Claims** (251 in `plan.md` for the 29 entries): kept 200; moved 18; sent to a row 6; kept for a receiver's chunk 4; removed 20; gone at the base 3; held 0.
  - Moved: F-19's 4 to 11 (F-350); F-86's 4, with claim 3's code-generator half (F-390); F-352's 7 and, in part, 6 (F-396) and 12 (F-396, F-358); F-353's 2 and 12 (F-381), 6 and 9 (F-396); F-374's 7 and 8 (F-351).
  - Sent to a row, a bare verdict kept: F-12's 6 (R-641); F-61's 6 (R-305); F-396's 13 and 17 (R-1140, R-1149, their messages); F-373's 14 (R-340's workaround); F-374's 11 (R-112).
  - For a receiver: F-9's 6 and 7 (F-7, chunk harness); F-352's 8 (F-391, chunk classes); F-396's 14 (F-408, chunk export).
  - Removed: F-58's 4; F-352's 1 to 5 and 9 to 11; F-353's 1, 3, 4, 5, 7, 8, 10 and 11; F-396's 6; F-410's 6; F-97's 4. Gone at the base: F-396's 8 to 10.
  - From givers outside the chunk: F-301's 6 and 7, with 8 copied (F-11); F-333's 4 (F-351); F-414's 3, with 4 and 5 copied (F-117); F-181's 8 (R-?1).
- **Rows:** 3 rewritten (R-604, R-1017, R-1076), 1 added (R-?1).
- **Entries over 600 characters:** 28 of 29 old (F-117 under); 27 of 28 new (F-352 under).
- **Tokens that the writer stream wrote:** 261,019 (`writer-1.log`, context 261,019) and 70,838 (`writer-2.log`, context 446,285), 331,857 in all.
- **Each entry's length, old and new, and its opening's.** "Check" is the checker's table in `check.md`, on the text before the fix round; "New" is the final text, from the scratch copy.

| Entry | Old | Check | New | Opening old | Opening new |
|---|---|---|---|---|---|
| F-9 | 701 | 820 | 906 | 204 | 176 |
| F-11 | 846 | 1,553 | 1,680 | 114 | 114 |
| F-12 | 1,308 | 1,200 | 1,200 | 208 | 98 |
| F-19 | 2,024 | 923 | 923 | 182 | 182 |
| F-302 | 1,278 | 1,288 | 1,288 | 185 | 139 |
| F-350 | 1,542 | 2,637 | 3,062 | 328 | 191 |
| F-351 | 1,898 | 2,392 | 2,450 | 119 | 118 |
| F-355 | 1,498 | 1,502 | 1,537 | 187 | 156 |
| F-356 | 1,396 | 1,379 | 1,412 | 282 | 205 |
| F-357 | 774 | 878 | 878 | 201 | 95 |
| F-358 | 1,359 | 1,542 | 1,605 | 242 | 200 |
| F-418 | 721 | 786 | 804 | 73 | 73 |
| F-34 | 1,871 | 1,851 | 1,941 | 199 | 145 |
| F-58 | 2,401 | 2,010 | 2,321 | 205 | 166 |
| F-61 | 998 | 751 | 863 | 154 | 101 |
| F-86 | 909 | 772 | 772 | 162 | 162 |
| F-335 | 1,303 | 1,514 | 1,514 | 128 | 155 |
| F-352 | 2,432 | 311 | 500 | 283 | 167 |
| F-353 | 1,953 | merged | merged | 255 | |
| F-381 | 1,146 | 1,264 | 1,264 | 217 | 112 |
| F-390 | 1,901 | 1,978 | 1,978 | 204 | 115 |
| F-396 | 2,509 | 3,387 | 3,468 | 244 | 137 |
| F-410 | 1,330 | 1,283 | 1,315 | 152 | 193 |
| F-97 | 759 | 864 | 917 | 146 | 138 |
| F-109 | 632 | 748 | 748 | 141 | 172 |
| F-117 | 432 | 1,110 | 1,110 | 120 | 138 |
| F-373 | 2,095 | 2,004 | 2,004 | 177 | 177 |
| F-374 | 1,643 | 1,351 | 1,352 | 127 | 70 |
| F-401 | 1,606 | 1,583 | 1,583 | 101 | 101 |
| Total | 41,265 | 39,681 | 41,395 | 5,340 | 3,996 |

## For the coordinator

- F-58, the writer's questions 1 and 2: one run of `compile-ladder/plan-31/probes/model-closure/run.sh check` on today's `main` under `FORTRESS_LIBRARY=one` settles whether C4 still has 42 sites of its own, 23 of them the index bound. `PLAN.md:112` states the 42 of "today's one library"; F-58 now scopes them to `c0c35b4f9e`.
- R-1017, the writer's question 3: settled. P-148's sentence is "The rung times the checker before and after its change", which the row's words now give. Whether `va(5)` runs compiled under the selection since R-1091's fix is not known; the row says so.
- R-?1 is filed `NEGATIVE-VERIFIED` by reading, with reproducer `none`, after R-50's practice. The chunk comprises' queue item 2 asks whether a row known by reading takes that status; its answer covers R-?1. The other way the writer names, the code generator's half in R-50's notes, needs no decision: no program reaches the code generator with an array comprehension while R-50 stands.
- R-643's text names no vector; F-396 says that the skeptic filed the vectors there by the shape of the failure. A note on R-643 would carry the vector case.
- F-352's line tonight names three of the trait table's four apis; `TraitTable.scala` also searches `GeneratorLibrary`. The line is cut when the chunk classes lands, and F-391 names the four.
- F-351 cites `rung-compiled-transaction` and `rung-atomic-expr-field` but not `compile-ladder/rung-array-store/REPORT.md`, "What changed and why", the report of the claim that came from F-333 (the natives writer expected it copied). A later pass can add it.
- F-381's "Unset, every command reads the compiler's prelude" is the old words; walk reads the interpreter's library always (the skill's `compiler.md`). A later pass can say "every command that calls `useCompilerLibraries()`".
- The note of F-352's block in `final.apply` says that the chunk classes writes claim 8 into F-372; the classes judge put it in F-391. The note of the later merge should say F-391.
- `review-queue.md:1057`, item 206 (settled), says that the compile half "is built (F-97)"; F-97 says that step 7 compiles no microGPT component. It is a closed item.

## For the chunks that follow

- **Kept in a giver for a receiver's chunk** (the applier cuts each sentence from the giver once its receiver's chunk lands):
  - F-9's claims 6 and 7, "Walk cannot do so as it stands: it runs with type checking and the Scala checker off, the Java checker is gone (`compiler/StaticChecker.java:228-229`), and it has no case for the `CoercionInvocation` nodes that the checker inserts, by reading (R-833).", for F-7, chunk harness, which takes them (`harness/proposals.md`, "F-7 (takes F-9's claims 6 and 7)"). F-9 keeps "P-12 has walk run the checker on its own programs after the switch-over."
  - F-352's claim 8, its whole line tonight, for F-391, chunk classes, whose judge applied it there, not into F-372 as `plan.md` and the note give (`classes/judgement.md`, G3). Once the chunk classes has landed, the applier runs `merge F-352 into F-396` with F-396's line unchanged; the merge note says that claim 8 went to F-391, claims 7, 12 and the walls to F-396, claim 12 also to F-358, and the rest was removed (this folder's `proposals.md`, F-352). F-372 takes nothing.
  - F-396's claim 14, "A call on `self` in `QQ comprises { Ratio }` takes `Ratio`'s declaration in every JVM (F-408).", for F-408, chunk export, which says that F-408 holds it already as its claim 10 (`export/proposals.md`).
- **Claims of a giver outside the chunk that now stand in this chunk too** (the applier cuts each from its giver once this chunk lands):
  - F-301's claims 6 and 7 (chunk natives), now in F-11, with claim 8 copied. F-40's pointer "(F-301)" for "the boxes of its mutable variables stay" then cites F-11 (`natives/proposals.md`, F-301: "F-40 and F-11 cite F-301 for these").
  - F-333's claim 4 (chunk natives), now in F-351. Then `sources.md:1147` and `:1158` cite F-351 for it (`final-repoint.md`, "Once the givers' chunks land").
  - F-414's claim 3 (chunk classes), now in F-117, with `TupleLocalVarCompiled` and its report section.
  - F-181's claim 8 (chunk classes), "An array comprehension has no case either.", now the new row R-?1. F-181 keeps no bare verdict: its subject is the code generator's `where` clauses and contracts, no decision needs a FACTS pointer to R-?1, and the skill writer's line on `compiler.md` gives the list its case. The classes judge asked for this ruling.
- **Claims whose home departs from the map or lies outside the chunk:** F-353 merged into F-396, not F-381; its claims 6 and 9 in F-396, 8 cut as a repeat of F-396. F-352's claim 8 in F-391 (above); its claims 2 and 9 cut as repeats, not moved; the walls of its claim 6 kept in F-396 against the map's cut. F-181's claim 8 in R-?1, not F-34. F-374's claim 11 a pointer to R-112, against the map's "stays". F-61's claims 1 and 4 stay against the map's cut, and its claim 2 stands as the steps' present state. F-12's claim 6 a bare verdict, against "stays as it is". F-351 copies only `AtomicExprCompiled` of F-374's claim 12.
- **`repoint.md`'s part for the applier**, applied (`final-repoint.md`): POSITIONS P-33, "those walls stand one behind another (F-352)", cites F-396 when this chunk lands (`record.py merge` would repoint it only at F-352's later merge). The lines outside FACTS in `final-repoint.md` (`sources.md:1518`, `:1363`, `:1365`; `key.md:108`, `:112`; `PLAN.md:12`, `:79`, `:108`) are repointed when this chunk lands.
- **A repoint that `repoint.md` misses**, found by the judge: `explorations/coordinator/PLAN.md:9`, "In a scratch tree switched onto the one library, three small programs ran compiled, but no matrix, none of the library's own array algebra and no microGPT (F-352)". F-352 no longer states it; cite F-358, which holds the scratch tree's loop and "no matrix, no library reduction and no parallel loop ran". This chunk's claims removed from F-352 rest on it; it lands with this chunk.
- **For the skill writer** (`concepts.md`, "For the skill writer"): `sources.md:1305`; `compiler.md`'s list of what the compiled path cannot compile lacks array comprehensions (R-?1); `compiler.md:50-51` lists R-1101 and R-1102, both fixed (F-410), and lacks F-396's departures at R-1137, R-643, R-1138, R-1140, R-1149 and R-1151; `sources.md:1519` is stale with it.
