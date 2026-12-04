<!-- The checker's report on the re-sort's chunk "runtime", 2026-12-04: for each of the writer's 29 entries, coverage of every claim of plan.md, the rules of resort.md, fidelity to the sources, the cold reader's answers against the source meaning, what the new text adds, and each failure by class; then the rows, the repoints and the concepts. -->

# Check of the chunk "runtime"

Read: `check.md` (the brief), `resort.md`, `writer.md`; in this folder `plan.md` (each entry's block and claims), `assessment.md`, `proposals.md`, `proposals.apply`, `proposals.rewrite`, `proposals.add`, `repoint.md`, `concepts.md`, `clean.txt`, `cold-read.md`. Each old line from `FACTS.md` on `main` (unchanged since 2026-12-02, the plan's base), each new line from `clean.txt` (identical to the entry lines of `proposals.apply`). Sources opened where a sentence needed them: rows R-50, R-69, R-82, R-112, R-322, R-604, R-641, R-643, R-833, R-982, R-984, R-987, R-995, R-1017, R-1040, R-1041, R-1042, R-1076, R-1091, R-1137, R-1140, R-1149; P-7, P-33, P-58, P-87, P-148, P-156, P-162, P-169, P-175; `CodeGen.genParallelExprs`, `evaluateSubExprsAppropriately`, `forTraitDecl`; `BaseTask.forkIfProfitable`; `Evaluator.forDo`; `TraitTable.scala`; `NamingCzar` (the varargs message); `VarCodeGen.castCellValue`; `src-one/`; `one_library_tests/`; `Library/String.fss`; the reports `perf-probes/helper-calls/REPORT.md`, `perf-probes/kernels/REPORT.md`, `plan-32/probes/model-diffs.md`, `plan-31/probes/switch-rehearsal.md`, `plan-31/probes/probe-y.md`, `climb-batch-35b/gate/ladder/microgpt-phase.md`, `rung-flat-tower/REPORT.md` section 15, `java-baseline/python-comparison.md`, `coordinator/CLIMB-BATCH-31.md`; `PLAN.md` lines 9, 12, 65, 79, 108, 112; `review-queue.md` items 250, 512. Nothing was run.

## Summary

| entry | old | new | verdict |
|---|---|---|---|
| F-9 | 701 | 820 | wording (2), uncertain-fidelity settled (1) |
| F-11 | 846 | 1553 | wording (2), rule (1) |
| F-12 | 1308 | 1200 | pass; a concept the reader lacked |
| F-19 | 2024 | 923 | pass |
| F-302 | 1278 | 1288 | pass; a concept the reader lacked (listed) |
| F-350 | 1542 | 2637 | fidelity, fixed by wording (dropped conditions; "forks its halves") |
| F-351 | 1898 | 2392 | rule (opening), wording (R-984), a concept the reader lacked |
| F-355 | 1498 | 1502 | pass; one older wording point |
| F-356 | 1396 | 1379 | coverage (P-175 cut), a concept the reader lacked |
| F-357 | 774 | 878 | pass |
| F-358 | 1359 | 1542 | wording |
| F-418 | 721 | 786 | fidelity, fixed by wording (the compiled path dropped) |
| F-34 | 1871 | 1851 | pass; older wording points |
| F-58 | 2401 | 2010 | coverage (claim 8, cited by PLAN), wording (2), uncertain fidelity (the open count) |
| F-61 | 998 | 751 | wording (the steps' state) |
| F-86 | 909 | 772 | pass |
| F-335 | 1303 | 1514 | pass |
| F-352 | 2432 | 311 | wording (the kept line does not stand alone) |
| F-353 | 1953 | merged | rule (merged into the wrong entry) |
| F-381 | 1146 | 1264 | pass |
| F-390 | 1901 | 1978 | pass |
| F-396 | 2509 | 3387 | fidelity, fixed by wording (opening broadened), wording (R-995) |
| F-410 | 1330 | 1283 | wording (opening), a concept the reader lacked |
| F-97 | 759 | 864 | fidelity, fixed by wording (the message) |
| F-109 | 632 | 748 | pass |
| F-117 | 432 | 1110 | pass |
| F-373 | 2095 | 2004 | pass |
| F-374 | 1643 | 1351 | wording (minor) |
| F-401 | 1606 | 1583 | pass |
| total | 41265 | 39681 | |

Rows: R-604 rule; R-1017 rule and wording; R-1076 pass; R-?1 rule (found-by cell).

## The entries

### F-9

- Coverage: claims 1 to 5 stay; 6 and 7 are kept word for word in the sentence from "Walk cannot do so as it stands" to "(R-833)", which the applier can cut. Pass.
- Rule: opening one claim, its condition kept. The line number `StaticChecker.java:228-229` stays only in the sentence kept for F-7, as the plan asks. Pass.
- Added: "So by default it is no oracle ... (R-69, the row of this gap)" (claim 2 now cites its row; passes). "Read in `Shell.java`; R-69 holds a walk program that the default check refuses." (the evidence's kind; passes the test, but see fidelity).
- Fidelity, uncertain, settled: "R-69 holds a walk program that the default check refuses". R-69's reproducer is `none`, and its notes say the probe `explorations/libvector-probes/p30_capstone.fss` is gone; the row holds the message, `Vector is undefined.`, not a program. Class wording: "Read in `Shell.java`; R-69 gives the error that the default check gave a walk program, `Vector is undefined.`; its probe is gone."
- Comprehension: the reader asks which program `f(i: Index)` is and whether it ran. The old line cited R-69 at this sentence; the rewrite moved R-69 to claim 2 and left the sentence bare. Class wording: "Under the selection, `f(i: Index)` passes the check (R-69's notes)."
- Comprehension, minor: the opening calls `Library/CompilerLibrary.fsi` "the compiler's prelude", one file of the prelude's three (`CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra`; the skill's core). R-69 says "it checks against `Library/CompilerLibrary.fsi`". Class wording: "against the compiler's prelude, whose library api is `Library/CompilerLibrary.fsi`".

### F-11

- Coverage: claims 1 to 4 and 6 stay; 5 corrected from its source (true: `OneLibraryDot.fss` sums the products of two `array1[\RR64, 1000\]` in a `seq` loop and is a `compile`/`run` test). F-301's claims 6 and 7 came in, and its claim 8 is copied with its report sections 2 to 5. The P-37 pointer is cut; the one library's sentence carries its meaning, and R-305 and F-61 keep the prelude's lack of arrays. Pass.
- Rule, what the text adds: "The kernels' costs are measured on Java models." repeats the sentence before it ("In Java models of microGPT's three kernels, boxed elements cost ..."). It changes no decision. Class rule: cut it.
- Comprehension: "The library's form and the prelude's allocate the same." came from F-301, where "form" is the native binding's form; in F-11 it has no referent, and the cold reader could not resolve it. Source: `perf-probes/helper-calls/REPORT.md`, section 5, "The library's form against the prelude's": a `builtinPrimitive` binding and the prelude's `import java` alias give byte-identical code. Class wording: "A helper called through the one library's `builtinPrimitive` binding and through the prelude's `import java` alias allocates the same (the same bytes)." The claim's subject is the natives' form, F-301's own; the map sent it here, and F-11's opening (boxing) leads to it only through "allocate", so the judge may prefer to leave it in F-301.
- Wording: "(its time in a scratch tree: F-358)". F-358 timed a loop of the same shape, 5 million iterations in a scratch tree, not this test. Class wording: "(a loop of its shape, timed in a scratch tree: F-358)".
- Comprehension, older: "row lift" is not defined (the reader lacked it). It belongs to this entry alone. Class wording, from `perf-probes/kernels/REPORT.md`, "(c) `krows`": "2.6× (row lift, `rmsn` over each row of a 16×16 matrix)". The reader's other point ("main" against F-358's unattributed rest) is the old claim, unchanged.

### F-12

- Coverage: claims 1 to 8 stay; claim 6 is now a bare verdict with R-641, which holds the check for every mutable local. The cut pointer to F-40 changes no decision: R-641 holds the check and its measured share. Pass.
- Rule: opening one claim, no line number. Added sentences: none beyond regrouping. Pass.
- Comprehension: the reader lacked "the native wrapper", the class that the compiled path writes in `nativewrapper_cache/` around each helper (F-301). A concept the reader lacked: define it in the area part on the compiled path, "Natives"; `concepts.md` does not list it. The reader's other points ("would attack" in a scalar loop; "within the boxing and the cell") are the old wording, unchanged.

### F-19

- Coverage: claims 1 to 3, 12 and 13 stay; 4 to 11 are in F-350 (checked there). The line numbers became the four sections, each checked in its `.tex` file (`for.tex` "For Loops", `tuple-expr.tex` "Tuple Expressions", `operator-app.tex` "Operator Applications", `parallelism.tex` "Threads and Parallelism"). `key.md:112` and `:213` cite F-19 for the specification's rule, which stays. Pass.
- Comprehension: matches the source. Pass.

### F-350

- Coverage: F-350's claims 1 to 8 and F-19's 4 to 11 are present; claim 9 of F-19 is merged with claim 5 of F-350 into one sentence on the one library (right: walk runs `Library/RangeInternals.fss`). The opening's departure from the map is argued in `proposals.md` and meets "Where a claim goes". Pass.
- Fidelity, dropped conditions (class wording, from the code). F-19 said: "For the elements of a tuple and the operands of an operator, each path starts a task only where it judges it worth it: walk by `TupleTask.worthSpawning` ..., and the code generator by `ParallelismAnalyzer`", and "each other block forks only where `BaseTask.forkIfProfitable` judges it worth it, as tuple elements do". The new text keeps the analyzer only for argument tuples and `forkIfProfitable` only for a range's blocks: "Compiled, the arms, elements, operands and arguments fork through one method, `CodeGen.genParallelExprs`" reads as unconditional. In the code, `forTupleExpr` and the operator's case call `evaluateSubExprsAppropriately`, which calls `forExprsParallel` only where `pa.worthParallelizing(x)`; `forDo` sends a `do` of two or more arms to `forDoParallel` with no such check; and `genParallelExprs` calls `forkIfProfitable` on each arm after the first. Proposed: "Compiled, a tuple's elements, an operator's operands and a call's arguments fork only where `ParallelismAnalyzer` marks them, and every group, a `do`'s arms among them, goes through one method, `CodeGen.genParallelExprs`, which offers each arm after the first to `BaseTask.forkIfProfitable` and joins every arm that it forked before an exception leaves the group."
- Fidelity, made visible by the merge: "So compiled against the one library, a reduction over more than 16 elements forks its halves" now stands beside "each other block forks only where `BaseTask.forkIfProfitable` judges it worth it", and the cold reader asked which holds. The halves are a call's two arguments (P-175: `red.join(loop'(lo, mid-1), loop'(mid, hi))`), so they fork where the analyzer marked the call and `forkIfProfitable` agrees. Class wording: "So compiled against the one library, a reduction over more than 16 elements splits into two halves, which can fork."
- Comprehension: the analyzer's rule is half stated ("it counts a call by where its function is declared"). R-987's notes give the other half. Class wording: "... and it marks a tuple, an operator's operands or an argument tuple where two or more elements are calls that it counts, and it counts a call by where its function is declared, ... (R-987)".
- Comprehension, older: "a reduction over one of them forks nothing on either path" was read as the whole model; F-356 says the matrix product splits to single elements. Class wording: "so a reduction over one of these vectors forks nothing on either path (the matrix product splits further: F-356)".
- Added: "Walk's forks are read in the code (`Evaluator.forDo`)": the evidence's kind for the claims that came in; passes.

### F-302

- Coverage: claims 1 to 9 stay; 1 is narrowed to the trait form, from the entry's own body ("When the prelude declared ...", "The depth of the value-object form is not measured"); 7's method checked (`forTraitDecl`, `abstractSuperclass = superInterfaces[0] + NamingCzar.springBoard`). Pass.
- Rule: opening one subject, no line number. Added: "Observed once, on the probe and under the conditions that F-11 gives" (the pointer's few words); passes.
- Comprehension: "springboard" lacked (listed in `concepts.md`, area part on the compiled path: right). The reader's other points (the depth's counting, "a top-level binding at 10", the singular "the prelude's box ... `FZZ32`") are the old wording.

### F-351

- Coverage: claims 1 to 9 stay; F-374's 7 and 8 and F-333's 4 came in, with `AtomicExprCompiled` and the report. Kept in F-333 until this chunk lands, as the rules ask. Pass.
- Rule, opening: "runs in a transaction that tracks variables and array elements, validates itself and every ancestor, and restarts the block whose transaction an abort names" holds three claims. "The shape of an entry": "no second claim". Proposed: "A compiled `atomic` block or atomic expression runs in a transaction that tracks mutable variables and array elements." Validation and restart then open the body.
- Wording: cutting "Open:" left "A nested block sees a plain write by another thread that runs its outer block (R-984)." with no verdict, and the reader could not tell a defect from a design. R-984 is an open implementation gap (NEGATIVE-VERIFIED). Proposed: "A nested block is not atomic against a plain write that another thread of its outer block makes (R-984, an open gap)."
- Concept the reader lacked: the compiled transaction's global lock (a version clock) and a transaction's snapshot of it. Define in the area part on the compiled path, "The runtime"; not in `concepts.md`.
- Added: "Read in the code:" (the evidence's kind); passes.

### F-355

- Coverage: claims 1 to 9 stay; P-7 moved to the body with its few words. Pass.
- Comprehension, older: "pure Python is about 1,200 times slower" was read as per step or per position. `java-baseline/python-comparison.md`, "1. The answer": "1,180 as each program runs", and 2,600 per position. Class wording: "about 1,200 times slower a step, and 2,600 times a position".

### F-356

- Coverage: claims 1 to 7 stay. One removal fails. Class coverage: "(`grainSize`, `Library/RangeInternals.fss`; P-175)" became "(the grain: F-350)". P-175 is the curator's decision that the one library's range stops its split at a grain ("you need the right forking constants") and that a call's arguments fork. F-356 was the only FACTS entry that cited it, and F-350 does not. The decision it changes: a worker who would lower the grain so that microGPT's vectors of 16 fork, or give the matrix product a grain, must know that the grain is the curator's ruling. Fix: F-350 gains "It builds P-175 (a call's arguments fork; the range stops its split at a grain)", or F-356 keeps "(the grain: F-350; P-175, the curator's grain)".
- Concept the reader lacked: "its vocabulary", the array operations that the model is written in (P-87). Define in the short orientation, where microGPT is named.

### F-357

- Coverage: claims 1 to 5 stay; the defect settled as a limit, by `resort.md` ("a limit, kept in the entry, where neither does"). Added: "The parser is the model program's own code ..., not the library's.": it changes a decision (no library row, no repair of the library's reader); passes. Pass.

### F-358

- Coverage: claims 1 to 6 stay; the mark "of F-352" replaced by what the tree was, which `switch-rehearsal.md`, section 1, gives. Pass.
- Added: "The scratch tree switched the compiled path onto the one library by hand, before `main` had its selector." (needed once F-352 no longer states it; passes). "The same loop runs on `main`, untimed (F-11)." (passes the test, but see wording).
- Wording: "the same loop". `OneLibraryDot.fss` runs 1,000 products once; the timed loop ran 5 million iterations. Proposed: "A loop of this shape, over 1,000 elements, runs on `main`, untimed (`one_library_tests/OneLibraryDot.test`)."

### F-418

- Coverage: claims 1 to 5 stay; claim 3 scoped to the library where `FailCalled` holds, from R-82's claim and notes. Pass.
- Fidelity, a dropped condition (class wording): the old sentence put both halves on the compiled path: "On the compiled path `spawn` does not compile, and `Thread`'s ... raise `FailCalled` until it does". The new second sentence, "Under the one library, `Thread`'s `wait`, `ready`, `stop` and `val` raise `FailCalled` until it does (F-335)", lost "compiled", and walk runs the one library and answers these methods with its glue (F-335). The cold reader read it so. Proposed: "Compiled under the one library, `Thread`'s `wait`, `ready`, `stop` and `val` raise `FailCalled` until `spawn` compiles (F-335); the compiler's prelude declares no `Thread`."

### F-34

- Coverage: claims 1 to 7 stay; the second claim left the opening for the body. `String.fss`'s two calls checked on `main` (`concatAndBalanceIfNecessary(s1 asif String, s2)`). F-181's claim 8 goes to R-?1, a departure argued in `proposals.md`. Pass.
- Comprehension, older points the cold reader could not resolve ("the bound `Any`", "the measure's patch", "a declaration counts at its first wall"). For the patch, `plan-31/PROBES.md` names it: class wording, "without the measure's patch (`measure-hacks.patch`: the rehearsal's naming tables, converters and trait-table search)". "The bound `Any`" is the distance stage's setting (F-53); F-53 does not define it either, so it stays for the skill's part on the gate.

### F-58 (investigate)

- Coverage, class coverage: claim 8 ("In a scratch tree of before climb batch 32 ... the compile command reported 17, 15 of them the model's static types, its arrays without sizes (P-87)") is removed, but `PLAN.md:112` restates it and cites F-58: "and 17 under a scratch compile command with the index bound written, 15 of them its arrays without sizes (F-58), so the diff of 2026-09-29 is stale". `resort.md`: a claim that PLAN cites "is not removed: it is moved, and the citing line is repointed, or it stays". It also bears on a decision: decision D (P-87), the sized array types, rests on how many sites remain once the index bound is written. Fix: keep it as evidence, scoped: "In a scratch tree with `I extends Index` written in the helpers and `gather`'s bound widened, the compile command reported 17, 15 of them the model's arrays without sizes (decision D, P-87)."
- For the coordinator: `PLAN.md:112` says "against today's one library C4 has 42 distinct error sites"; F-58 now scopes that count to `c0c35b4f9e`.
- Fidelity, uncertain: the opening states in the present that C4 "has error sites of its own, among them the index bound". No run since `c0c35b4f9e` supports the present tense; the writer kept the claim as the investigate rule asks. One run settles it (the writer's question 1).
- Comprehension: the reader asked how "The model's four later diffs ... add no site and remove none" is known when "No run has counted them on a later commit". `model-diffs.md`, "2. The states", counted each diff applied to that tree. Class wording: "The model's four later diffs, each applied to that tree in turn, add no site and remove none (`model-diffs.md`, "2. The states")."
- Wording, minor: "(P-87, the model's text stays as written)" is cited for the cause, arrays without sizes, which P-87's decision D (sized types, open) answers. Proposed: "(P-87: the model's text stays, and decision D, its sized array types, is open)".
- Concept the reader lacked: an array type "without sizes" (no size static arguments). Define in the area part on the library's arrays, beside decision D.
- Removals checked: claim 4's line lists (the report's section 5 holds each site's line; the kinds stay); `sources.md:1305` cites F-58 for `1.0 s`, which stays.

### F-61

- Coverage: claim 1 kept for `PLAN.md:65` (right by the rules); 3 stays; 4 kept as the steps' limit; 5 cut to the pointer (F-53 owns the value); 6 to R-305, whose notes hold the shim's argument. Claim 2 removed ("are done").
- Comprehension, class wording: with claim 2 gone, the cold reader could not tell which steps remain ("A worker cannot tell from the entry which steps remain"). The state is a present property, not history: step 1 holds (F-67: "The compiled type checker checks `nat` and `int` static parameters"), step 2 holds (F-53: the distance is 0), step 3 is open (F-32). Proposed: "The first two hold today (F-67; F-53, the distance at 0); the third, the native bindings' move, is open (F-32)."
- Added: "Read in the report." (the evidence's kind); passes.

### F-86

- Coverage: claims 1 to 5 stay; claim 3's code-generator half moved to F-390, which now quotes the message (checked: `NamingCzar.java`, "Can't compile VarArgs yet: the library in use, ..."). Pass.

### F-335

- Coverage: claims 1 to 9 stay; the handles now say what each P-entry holds (checked against P-58, P-162, P-169). Pass.

### F-352 (kept tonight with claim 8)

- Coverage: claims 1, 3 to 6, 10, 11 removed as history, each with its decision; claims 2 and 9 cut as repeats (F-381; F-396); 7 to F-396 (R-995); 12 to F-396 and F-358; the walls' order kept in F-396 for P-33 and `PLAN.md:79`. Pass.
- Comprehension, class wording: the kept line does not stand alone; the cold reader could not tell what is searched or what "stays" means. Source: `TraitTable.scala`, the team's "terrible search hack": a type name not in the current table is looked up in the apis `CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra`. Proposed: "After R-942's fix, the checker's trait table (`TraitTable.scala`) still falls back to a search of the prelude's apis by a type's simple name, the team's search hack, and no compiled test reaches that search (F-391)." The line is temporary, so this matters only until the chunk classes lands.

### F-353 (merged)

- Coverage: claims 1, 3, 4, 5, 11 removed as history; 7, 8, 10 cut as repeats (F-336, F-396, F-410); 2 and 12 to F-381; 6 fixed from `src-one` (twelve files, checked) and 9 to F-396. Live citers: `sources.md:1518` (cut), `PLAN.md:12`, `:108` (repointed); `review-queue.md:1378`, item 512, is under "(a) Settled or stale", a finished record. Pass.
- Rule: `merge F-353 into F-381`. `resort.md`: "write it as merged into the entry that takes its main claim". F-353's main claim, its opening, is the second set of run-time classes; the writer moved it to F-396 (claims 6 and 9, and claim 8 as F-396's own), and `repoint.md` itself says F-381 "holds the selection, not the two sets". Fix: `merge F-353 into F-396`; F-381 takes claim 2 as a moved claim.

### F-381

- Coverage: claims 1 to 7 stay; F-353's claim 2 and its report came in. Pass.

### F-390

- Coverage: claims 1 to 13 stay; "the six `OneLibraryVarargs*.test`" checked (six files). R-1098's few words agree with the row (contested on the rule). Pass.

### F-396

- Coverage: claims 1 to 5, 7, 11 to 13, 15 to 18 stay; 6 cut (F-336); 14 kept word for word for F-408; 11 and 12 narrowed to their support (the skeptic's table). Came in: F-352's 7 and the walls, F-353's 6 and 9. Pass.
- Fidelity, made broader (class wording): the old opening said that a program "can run on the compiled path, as one that prints a line, ... does"; the new one says "and a program compiled against them runs on the compiled path", which reads as every program, while the body lists eight departures. Proposed: "... and a program compiled against them can run on the compiled path."
- Comprehension: "has two names at run time" did not say which (the cold reader). R-995's claim gives them. Class wording: "has two names at run time, its RTTI naming the trait's interface and its descriptors the carrying class, which no program shows yet (R-995)."
- Added: the second set's twelve classes (F-353's claim 6 fixed; a worker who edits a run-time class needs to know whether it has a twin); the seven number types need no class of the second set (F-353's claim 9); R-995; the walls one behind another (P-33's ground). Each passes the test.

### F-410

- Coverage: claims 1 to 5, 7, 8 stay; 6 cut (F-336 holds it). Pass.
- Wording: the opening's "answers `asString` by the library's own method" departs from the old "at the library's `String`" and from the body, where the object's own getter runs ("runs the object's getter"; "the exception's own `asString`"). Proposed: "Against the one library, the compiled run time answers `asString` by the object's own method, typed at the library's `String`, both in a generic body and in the report of an uncaught exception."
- Concept the reader lacked: "the stub traits of `src-one/fortress/FortressLibrary.java`", hand-written Java interfaces that stand for the library's traits in the second set. Define in the area part on the compiled path, beside the second set.

### F-97

- Coverage: claims 1 to 3, 5, 6 stay; 4 removed (history; the list file's header holds it). `sources.md:140`, `:1630` and `PLAN.md:9` cite F-97 for what stays. Pass.
- Fidelity, beyond the source (class wording): "all 18 stopped at the disambiguate phase under the prelude, 'Array is undefined.'". `climb-batch-35b/gate/ladder/microgpt-phase.md`: all 18 stop at disambiguate, but the first error is 'Array is undefined.' for 8, 'ImmutableArray is undefined.' for 3, 'DelegatedIndexed is undefined.' for 3, 'Char is undefined.' for 2 and 'Vector is undefined.' for 2. Proposed: "all 18 stopped at the disambiguate phase under the prelude, each at a type that the prelude does not declare, as 'Array is undefined.'".
- Added: "Read in the tool." (the evidence's kind); passes.

### F-109

- Coverage: claims stay; the opening names both tests. Added: "Observed in the rung's ladder runs" (true: `rung-flat-tower/REPORT.md`, section 15, the ladder subset before and after) and the note on `asFloat` (the report's old name; passes). Pass.

### F-117

- Coverage: claims 1 to 4 stay; F-414's claim 3 came in with `TupleLocalVarCompiled` and its report section (`VarCodeGen.castCellValue` exists). The worker's choice is marked by its report section. Pass.

### F-373

- Coverage: claims 1 to 16 stay; claim 8 corrected from R-1040 (NEGATIVE-VERIFIED, implementation gap (walk); "The specification names no `LabelException`"), R-1041 ("The specification is silent") and R-1042 ("Unsettled: which reading stands"). R-340's workaround left to the row. Pass.

### F-374

- Coverage: claims 1 to 6, 9, 10, 12, 13 stay; 7 and 8 to F-351 with the test and the report copied; 11 (`Lazy`) is a pointer to R-112, whose notes hold it word for word. The default's record checked: `coordinator/CLIMB-BATCH-31.md`, "Forks the batch takes", item A1, "Default: so". Repoints of `sources.md:1363`, `:1365` and `key.md:108`, `:112` are in `repoint.md`. Pass on coverage and rule.
- Wording, minor: the cold reader stumbled on "fork A1", where "fork" means a design choice beside the chunk's forked tasks. Proposed: "The cell is the batch planner's default, choice A1 of `coordinator/CLIMB-BATCH-31.md`, "Forks the batch takes"."

### F-401

- Coverage: claims 1 to 9 stay; line numbers became names (`BaseTask.leaveTransaction`, `FortressTaskRunner.doItOnce`, walk's `tryatomic` case, "Atomic Expressions"). R-1041's few words agree with its notes. Pass.

## Rows

- R-604, class rule: the row lost a true sentence it did not need to lose. `proposals.md` says the cut of "as do the one library's `assert` calls with five and six (`Library/String.fss:446-447`, `:486`)" brought the row under 1,200 characters, "it was 1,281". By `wc -c` the row on `main` is 1,127 characters with a notes cell of 695; cutting "Codegen: F-390." alone leaves notes of 679. The two `assert` calls are still at those lines on `main`. Fix: restore the clause; cut only "Codegen: F-390.".
- R-1017, class rule and wording. The cut path `scala_src/typechecker/impls/` was not needed either (the row was 1,194; with the other edits and the path it is 1,182). "(compiled: F-390; under the selection it does not run yet, R-1091)" was false today, since R-1091 is FIXED (`3a0bae976`), so a correction was due; but "not run compiled (R-1091)" reads as if R-1091 were the reason. Proposed: "; compiled under the selection it stopped at R-1091, fixed since, and has not been run again". "(P-148)" as "so its rung also times the checker" agrees with P-148 ("The rung times the checker before and after its change"); pass on that part.
- R-1076: pass (60 characters or fewer in the found-by cell, no entry number).
- R-?1, class rule: its found-by cell, "the fortress-repo skill's compiler.md", is not where the claim came from: `compiler.md` names no array comprehension, and F-181's history gives the claim's source as `coordinator/map/spec-to-implementation.md`, "3. Feature by feature, chapter by chapter" (its row "array comprehensions": "no `forArrayComprehension`" in the code generator). Proposed found-by: "the spec-to-implementation map". The rest holds: 917 characters, notes 436, no `F-N` or `P-N`, its notes agree with R-50. Its status, `NEGATIVE-VERIFIED` with reproducer `none` and "by reading, not run", follows R-50's and R-833's practice; the coordinator may weigh writing the code generator's half into R-50's notes instead, since no program can reach it while R-50 stands.

## Repoints

- `repoint.md` is complete for the live files that I found (`sources.md:1518`, `:1363`, `:1365`; `key.md:108`, `:112`; `PLAN.md:12`, `:79`, `:108`; P-33), except `PLAN.md:112`, which cites F-58 for the removed claim 8 (under F-58 above). With `merge F-353 into F-396`, `PLAN.md:12`'s F-353 also becomes F-396.
- `review-queue.md:1242` (item 250, F-19) and `:1378` (item 512, F-352 and F-353) are under "(a) Settled or stale": finished records, which keep their citations.

## Concepts

- Missing from `concepts.md`: the native wrapper (F-12; area part on the compiled path, "Natives"); the compiled transaction's global lock and snapshot (F-351; area part, "The runtime"); the stub traits of `src-one/fortress/FortressLibrary.java` (F-410; area part, beside the second set); an array type without sizes (F-58; area part on the library's arrays, beside decision D); the model's vocabulary (F-356; the short orientation).
- `concepts.md`'s "the compiler's prelude" names `Library/CompilerLibrary.fsi` with `CompilerBuiltin`; the skill's core and `TraitTable.scala` give three files, `CompilerAlgebra` too.
- For the skill writer, beside the writer's line: `compiler.md`, "What the compiled path cannot compile yet", lists no array comprehension; R-?1 holds it.
