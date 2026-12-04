<!-- The writer's proposals for the re-sort's chunk "runtime", 2026-12-04: for each entry, where each claim of its old text stands now, by the claim numbers of plan.md, the claims that came in, the departures from the map, the sentences added, the meaning, and the questions; each entry's whole new line is in proposals.apply and clean.txt. -->

# Proposals for the chunk "runtime"

Each entry's whole line is in `proposals.apply`, with its note, and in `clean.txt`. Nothing was run. Every settlement is a bounded read of the code, a test, a row or a report, or comes from `assessment.md`, which I checked where I relied on it.

## The fix round

From `check.md` and `cold-read.md`. Each entry's note line in `proposals.apply` ends with what this round changed, after "the fix round:".

- F-9: R-69 holds the error, `Vector is undefined.`, not a program, and its probe is gone. `f(i: Index)` cites R-69's notes again. The prelude's library api is named as one file of the prelude. Meaning: unchanged.
- F-11: "The kernels' costs are measured on Java models" cut, a repeat. "The library's form and the prelude's" is now named: the `builtinPrimitive` binding against the `import java` alias, the same bytes. F-358 is "a loop of its shape". "Row lift" is defined from the kernels report, "(c) `krows`". Meaning: unchanged. The check notes that the judge may leave the forms' sentence in F-301; I kept it here, as the map sends it.
- F-350: the compiled conditions are restored from the code. Elements, operands and arguments fork only where `ParallelismAnalyzer` marks them, and every group, a `do`'s arms among them, goes through `genParallelExprs`, which offers each later arm to `forkIfProfitable`. The halves are named as a call's two arguments, which "can fork". The analyzer's rule is whole, from R-987's notes. The vectors' sentence points to F-356 for the matrix product. "It builds P-175" is added (coverage: F-356 was P-175's only citer). Meaning: the conditions that the merge had dropped are back.
- F-351: the opening keeps one claim, "tracks mutable variables and array elements"; validation and restart open the body. R-984's sentence now says it is an open gap: "A nested block is not atomic against a plain write that another thread of its outer block makes". Meaning: unchanged.
- F-355: Python's factor is given a step and a position, 1,200 and 2,600. Meaning: unchanged.
- F-356: P-175 is kept beside the grain's pointer, as the curator's grain. Meaning: unchanged.
- F-358: "The same loop runs on `main`" became "A loop of this shape, over 1,000 elements, runs on `main`, untimed (`OneLibraryDot.test`)". Meaning: unchanged.
- F-418: "Compiled under the one library" restored; walk answers these methods with its glue. Meaning: unchanged.
- F-34: the measure's patch is named (`measure-hacks.patch`). Meaning: unchanged.
- F-58: claim 8 is restored as an earlier measure, the 17 sites with the index bound written, since `PLAN.md:112` cites it and decision D rests on it. The later diffs' evidence is named (`model-diffs.md`, "2. The states"). P-87's few words name decision D. The 42 stay scoped to `c0c35b4f9e` (investigate). Meaning: unchanged.
- F-61: each step's state is a present property with its entry: the first two hold (F-67; F-53, the distance at 0), and the third is open (F-32). Meaning: unchanged.
- F-352: the kept line stands alone. `TraitTable.scala` falls back to a search of the prelude's three apis by a type's simple name, the team's search hack, and no compiled test reaches it.
- F-353: merged into F-396 (below).
- F-396: "runs" became "can run" in the opening. R-995's two names are given: the RTTI names the trait's interface, the descriptors the carrying class. It takes the merge of F-353.
- F-410: the opening says "the object's own method, typed at the library's `String`", as the body gives it.
- F-97: 'Array is undefined.' is now an example; it is the first error of 8 of the 18.
- F-374: "fork A1" became "choice A1".
- Rows: R-604, R-1017 and R-?1 (below).
- `repoint.md`: `sources.md:1518` and `PLAN.md:12` follow the merge into F-396; `PLAN.md:112` is listed as keeping F-58.
- `concepts.md`: five concepts added (the native wrapper, the transaction's global lock and snapshot, the stub traits, an array type without sizes, the model's vocabulary). The compiler's prelude is three apis. One line is added for the skill writer: `compiler.md` lists no array comprehension.

Files: `proposals.apply` (28 entry lines and one merge, F-353 into F-396), `proposals.rewrite` (R-604, R-1017, R-1076), `proposals.add` (one new row, R-?1), `repoint.md`, `concepts.md`, `clean.txt`. No `splits/`: no entry of the chunk gives claims to a new entry. F-179 is not mine (the assessment keeps it).

## Parts kept for other chunks

- F-9: the sentence "Walk cannot do so as it stands: it runs with type checking and the Scala checker off, the Java checker is gone (`compiler/StaticChecker.java:228-229`), and it has no case for the `CoercionInvocation` nodes that the checker inserts, by reading (R-833)." Kept in F-9 for the chunk harness, which writes it into F-7. It has no test or report pointer of its own; R-833's reproducer is the row's.
- F-352: its whole new line, the trait table's search, is claim 8, kept in F-352 for the chunk classes, which writes it into F-372. Then F-352 is retired as merged into F-396, with F-396's line unchanged.
- F-396: the sentence "A call on `self` in `QQ comprises { Ratio }` takes `Ratio`'s declaration in every JVM (F-408)." Kept in F-396 for the chunk export, which writes it into F-408.
- F-181 (chunk classes) gives its claim 8, "an array comprehension has no case either" in the code generator, to this chunk. Its home is the new row R-?1, not F-34 (see F-34). F-181 keeps the claim until this chunk lands; then the applier cuts it from F-181.

## F-9

- Claims: 1 opening, with "the compiler's prelude" for "the compiler's library", the record's word for `CompilerLibrary.fsi`. 2 stays, now with R-69, which states it (its claim: "`fortress typecheck` is not an oracle for interpreter programs"). 3 stays. 4 stays, without the number R-69, which now serves claim 2. 5 stays, as its own sentence. 6 and 7 kept for F-7, above.
- Settled: claim 6, "a defect that names no row": R-833 holds it (its claim names the type checking off, the Java checker gone and the missing `CoercionInvocation` case). The team removed the Java checker on purpose (`StaticChecker.java`, "The Java version of the type checker is gone now."); walk's lack of the Scala checker is what P-12 asks to change, so R-833 rightly holds it as a gap.
- Added: "Read in `Shell.java`; R-69 holds a walk program that the default check refuses." The evidence's kind, which the entry lacked.
- Meaning: unchanged.

## F-11

- Claims: 1, 2 opening. 3 stays. 4 stays. 5 corrected: false under the one library. It now reads "Against the compiler's prelude, no such kernel compiles, since the prelude has no array type (R-305). Against the one library, `one_library_tests/OneLibraryDot.test` compiles and runs the dot product in the program's own loop (its time in a scratch tree: F-358), and no test compiles the other two kernels." Source: `assessment.md`, F-11, and the test's files on `main` (`OneLibraryDot.fss`, 18 lines, and `.test`). The pointer to P-37 is cut: the sentence on the one library says what it meant. 6 now holds the claim that came in, not the pointers "(F-301)".
- Came in: F-301's claims 6 and 7 (the sentences "In a hot compiled loop, escape analysis removes every temporary box, …" and "One box stays … The library's form and the prelude's allocate the same.") and a copy of its claim 8 (the evidence, "The boxes were observed once, …"), with `perf-probes/helper-calls/REPORT.md` sections 2 to 5 in place of section 4. Opening that leads a reader to them: "The code generator boxes every number, and boxing is the main representational cost". F-301 keeps them until this chunk lands.
- Added: "The kernels' costs are measured on Java models." The evidence's kind for claim 4.
- Meaning: claim 5 changes, from its source (false today). Otherwise unchanged.

## F-12

- Claims: 1 opening, the three costs moved to the body (they were a second claim in the opening). 2 stays. 3 stays. 4 stays. 5 stays. 6 is now a bare verdict with R-641, which holds the check before every read and write of a mutable local; this departs from the map's "stays as it is", as the assessment found. 7 stays. 8 stays. The report pointer "The four timings" moved from claim 1 to the detail.
- Removed: the pointer "(F-40, what a size costs at run time, whose sized loop pays the same check)". The decision looked for: a worker who weighs the transaction check in a loop. R-641 holds the check for every mutable local and its measured share, so the worker decides the same without F-40. F-40 is not changed, and it does not need F-12.
- Meaning: unchanged.

## F-19

- Claims: 1 opening. 2 stays. 3 stays, with the line `parallelism.tex:95-97` cut (its section is in the sources) and a pointer "(where each path forks: F-350)", since claim 3 is the limit that F-350 now fills in. 4 to 11 moved to F-350 (below). 12 stays: settled true on 2026-12-04, by grep (the `.fss` files under `explorations/` hold `spawn` and `also` only in comments and strings). 13 stays, with each line number replaced by its section: "For Loops", "Tuple Expressions", "Operator Applications", "Threads and Parallelism" (one section to each file).
- Settled: claim 8, "Under walk, every such block is a task": true, read in `Evaluator.forDo`, which makes a `TupleTask` for each block and runs them by `TupleTask.invokeAll`, with no `worthSpawning` check. It now stands in F-350.
- Meaning: unchanged.

## F-350

- Claims: 1 opening's subject, now in the body as its second sentence ("Compiled, the arms, …"). 2 stays. 3 stays, with `BaseTask.java:113-131` cut to `BaseTask.joinIfForked`. 4 stays (R-982). 5 stays, merged with F-19's claim 9 (see below), with the line numbers of `RangeInternals.fss` cut. 6 stays, "will fork" now "forks". 7 stays, with `MicroGptFlat.fss:17` cut to the file. 8 stays.
- Came in, from F-19: 4 (walk's `TupleTask.worthSpawning`), 5 (the arguments fork where the analyzer marked them, `CodeGen.evalArg`), 6 (R-982 and R-987; R-982 was already here), 7 (a `for` over a range splits into `do … also do … end` blocks), 8 (walk's blocks are tasks, with the reading of `Evaluator.forDo`), 9 (the strided range down to single elements), 10 (`forkIfProfitable` and `parloop`), 11 (`FORTRESS_THREADS`, with its skill pointer).
- Departure from the map: the map sends claims 4, 8 and 9, walk's forking, to F-350, whose opening began "On the compiled path". I rewrote the opening to name both paths, "Each path forks parallel work by a rule of its own: …", so that a reader who looks for walk's forks finds them. The old opening's claim, the join, is the body's second sentence. The opening no longer says "only where each judges a task worth it", since walk's `do` blocks fork with no check.
- Merged: F-19's "walk's library splits a `ZZ32` range into chunks of at most 16 elements" and F-350's "the one library's parallel `ZZ32` range splits only a range of more than `grainSize`, 16" are one fact: walk's library is the one library (`Library/RangeInternals.fss`). One sentence states it: "The one library, which walk runs, splits a parallel `ZZ32` range only where it holds more than `grainSize`, 16, elements, and splits a range with a stride down to single elements".
- Added: "Walk's forks are read in the code (`interpreter/evaluator/Evaluator.java`, `forDo`)." The evidence's kind for the claims that came in.
- R-987 is CONTESTED (whether the analyzer is repaired before the switch-over). Its behaviour stays as a limit with its row.
- Meaning: unchanged.

## F-302

- Claims: 1 corrected for scope: the depth 12 was the trait form's measure, so it moved from the opening to the sentence "When the prelude declared its number types as traits, …". The opening now states the present rule, the limit and the box that passes it (claim 2). 3 stays. 4 stays as history that claim 6 rests on. 5 stays. 6 stays, put in the past: "so an operator … kept its temporary boxes", since it follows from the trait form's depth. 7 stays, with `CodeGen.java:6047-6054` replaced by `CodeGen.forTraitDecl`; the line now holds other code, and the rule is `abstractSuperclass = superInterfaces[0] + NamingCzar.springBoard` in that method. 8 stays, with `FZZ32.java:22` cut to the file. 9 stays; "Observed once (F-301)" now reads "Observed once, on the probe and under the conditions that F-11 gives for the boxes", since F-11 now holds that evidence.
- "In those loops" had no referent; it is now "in F-11's hot loops".
- Meaning: the opening's claim is narrowed to what holds today (depth 12 only for the trait form). No claim is lost.

## F-351

- Claims: 1 opening, widened to name atomic expressions and array elements, what the entry's claims share now. 2 to 7 stay; "Open:" cut from 7 (a status word). 8 the source lines became names: `runtimeSystem/Transaction.java`, `runtimeSystem/BaseTask.java`, `CodeGen.forAtomicBlock`, `forAtomicBlockHelper` and `forTry`, all present on `main`; `BaseTask.leaveTransaction` was already named. 9 stays; `ArrayStoreJUTest` named by its path, `compiler/runtimeValues/ArrayStoreJUTest`, which is under `src/`, not a tests folder.
- Came in: F-374's claims 7 and 8 ("`atomic e` is compiled by `CodeGen.forAtomicBlock` on the block that holds `e`, with the block's limits (R-322, …); F-380 gives how a numeral in its value or its body converts."), with the test `AtomicExprCompiled` and `rung-atomic-expr-field/REPORT.md`, "What changed and why". F-333's claim 4 ("The transaction keys an element of the compiled `FortressArrayStore`, an `Object[]`, by array and index (`TXReadSlot`, `TXWriteSlot`)."), kept in F-333 until this chunk lands. Opening that leads to them: "A compiled `atomic` block or atomic expression runs in a transaction that tracks variables and array elements, …".
- Departure from the map: the map copies F-374's claim 12 (three tests) to F-351. I copied only `AtomicExprCompiled`, the test of `atomic e`. `AtomicFieldCompiled` and `VarFieldCapturedCompiled` test a `var` field's cell, F-374's claim, and stay there.
- Added: "Read in the code:" before the source names, the evidence's kind.
- Meaning: unchanged.

## F-355

- Claims: 1 opening, with "that P-7 names as the baseline" moved to the body as "It is the baseline that P-7 names." 2 to 9 stay.
- Meaning: unchanged.

## F-356

- Claims: 1 opening. 2 moved from the opening to the body's first sentence (a second measure). 3 stays: "(`grainSize`, `Library/RangeInternals.fss`; P-175)" became "(the grain: F-350)", since F-350 states the grain of 16; P-175, the decision that set a grain, is cut, as F-350 states the fact that a reader needs. `FortressLibrary.fss:3140-3198` became "the matrix's `mul`". 4 to 7 stay.
- Meaning: unchanged.

## F-357

- Claims: 1 opening, without its measure; the measure is the body's first sentence. 2 to 5 stay.
- Settled: claim 1, "a defect that names no row", is a limit, not a defect. `FlatData.parseFloat` is the model program's own reader (`explorations/run-c4/src/FlatData.fss`), and neither the specification nor the team's design asks a program's own reader to round correctly (`resort.md`: "a limit, kept in the entry, where neither does"). No row.
- Added: "The parser is the model program's own code (`explorations/run-c4/src/FlatData.fss`), not the library's." The decision: without it, a worker who reads "not correctly rounded" may file a library row or repair the library's number reader.
- Meaning: unchanged.

## F-358

- Claims: 1 opening, without the mark "of F-352"; the scratch tree is named by what it was in the body ("switched the compiled path onto the one library by hand, before `main` had its selector"), since F-352's line will no longer state it. 2 moved from the opening to the body. 3, 4, 6 stay. 5 stays, with each pointer given its words: "(R-641)" for the transaction check and "(F-12, the same costs in a scalar loop)".
- Added: "The same loop runs on `main`, untimed (F-11)." The decision: a worker who wants a timing of this loop on `main` takes `OneLibraryDot.test`, which F-11 names, and does not rebuild the scratch tree. Source: `assessment.md`, F-358 and F-11.
- Meaning: unchanged.

## F-418

- Claims: 1, 2, 4, 5 stay. 3 corrected for scope: "On the compiled path `spawn` does not compile (R-82). Under the one library, `Thread`'s `wait`, `ready`, `stop` and `val` raise `FailCalled` until it does (F-335); the compiler's prelude declares no `Thread`." Source: R-82's claim (the prelude: `Thread is undefined.`) and its notes (the one library: `FailCalled`).
- Settled: F-418 against R-82. The row's claim and its notes agree once the library is named; the row needs no change, and it names no entry.
- Meaning: claim 3 narrowed to the library where it holds, from its source.

## F-34

- Claims: 1 opening, without "and a test in every gate compiles the fourteen whole", a second claim, which stays in the body (claim 3). 2 to 7 stay. Line numbers: `OneLibraryJUTest.java:44` became `OneLibraryJUTest`; `Library/String.fss:67`, `:69` became "`String`'s two calls of `concatAndBalanceIfNecessary` with a type assumption, `s1 asif String`, at one argument (`Library/String.fss`)". I read the two lines on `main`.
- F-181's claim 8: settled, R-50 covers the compiled path only in part. Its notes say that `ExprDisambiguator` has no case for `ArrayComprehension`, a phase both paths run, and "the compiled path was not tried". No file of `compiler/codegen/` names `ArrayComprehension` (searched on 2026-12-04). So the code generator's half is a new row, R-?1 in `proposals.add`, with R-50 as its sibling. No FACTS sentence takes it: F-34's opening is about the library's declarations and would not lead a reader to array comprehensions, and the row holds the claim whole. This departs from the map, which sends the claim to F-34.
- R-1076 named "F-34 measure" in its found-by cell; `proposals.rewrite` writes it as "codegen measure".
- Meaning: unchanged.

## F-58 (investigate)

- Claims: 1 corrected for scope and kept: the count "42 distinct sites" is from one measurement on `c0c35b4f9e`, and the entry now says so ("On `c0c35b4f9e`, …, C4 had 42 distinct sites of its own") and adds "No run has counted them on a later commit." The opening states the property without the count. 2 stays (23 of the index bound, with "P-156, the index bound"). 3 stays (the four later diffs). 4 removed as the map says, except the kinds of `MicroGptFlat`'s 8 sites, which stay in words ("`DOT`, `view` and `gather` on arrays without sizes, and a scalar beside an array without sizes"); the line lists go to the report, `model-diffs.md` section 5, which gives each site's line. The decision for the line list: a worker who repairs the sites opens the report's section 5 anyway, to see each site; the entry says which section. The pointer to F-369 (the tuple bindings' typed names that uncovered the last site) goes with the lines. 5 stays, without line numbers: "the sum in `matOffset`" for line 38's sum, read in `MicroGptFlat.fss`. 6 stays, without line numbers. 7 stays. 8 removed (the scratch tree's count of 17 before climb batch 32). The decision looked for: a worker who sizes the model's checker work. The count on `c0c35b4f9e` replaces it, and no one compares against a tree that is gone. 9 stays.
- Unsettled: whether the 42 sites, 23 of them the index bound, still hold on today's `main`. Since `c0c35b4f9e`, 9 commits touched `Library/` and 9 the Scala checker; the model changed only by the four diffs that the entry counts. It needs one run: `compile-ladder/plan-31/probes/model-closure/run.sh check` under `FORTRESS_LIBRARY=one`. I kept the count as it stands, scoped to its commit.
- Meaning: claim 1 scoped to its commit, from its source. Otherwise unchanged.

## F-61

- Claims: 1 opening, now in the present: the report names three steps. The map cuts it as history, but `PLAN.md:65` cites F-61 for "the third of the three steps that `perf-probes/prelude/REPORT.md` named", so it stays (`resort.md`: a claim that PLAN cites is not removed). 2, "are done", removed: a status. The decision looked for: a worker who asks which step remains reads F-67, F-131 and F-32, the pointers of claim 3, which hold each step's state. 3 stays. 4 stays, against the map's fate (cut, history): it is the limit of the three steps ("so the steps leave out the components' errors"), which a reader would misread without, and it now carries claim 5. 5 stays as the pointer only: "which the distance to the switch-over counts (F-53)"; the value "is 0 since climb batch 22" is cut, since F-53 holds the distance's value, which each landing replaces. 6 stays as a bare verdict with R-305, whose notes hold the shim's argument ("No minimal shim: `FlatArrays` uses the array protocol …").
- Added: "Read in the report." The evidence's kind.
- I weighed removing the entry. PLAN's citation keeps it, and claim 6 changes a worker's decision (no prelude array shim), so it stays.
- Meaning: unchanged.

## F-86

- Claims: 1, 2 stay. 3 stays for the checker (R-604); its half on the code generator, "the code generator refuses a varargs declaration with 'Can't compile VarArgs yet', naming the missing type", moved to F-390, which now quotes the message. 4 became the pointer "The code generator's side, under each library: F-390." 5 stays.
- Meaning: unchanged.

## F-335

- Claims: 1 opening, now scoped: "Under the one library, …"; the binding's sentence lists the helpers in the order of the methods. 2, 3, 4 stay. 5 stays, marked as a worker's choice with its record: `compile-ladder/rung-runtime-threads/REPORT.md`, "11. Decisions", decision 6 ("A task's `parent` read by reflection"); `runtime.java:71-90` became `runtime.printTaskTrace`. 6 stays. 7, the handles "P-162's pair" and "P-58's form, P-169", now say what each holds: "Each binding is a bare `builtinPrimitive` call naming its helper (P-58, P-169: the form and these bindings), and `val` is a public declaration around a private bare binding, the pair that P-162 gives." 8, 9 stay.
- Meaning: unchanged.

## F-352 (kept tonight with claim 8; then merged into F-396)

- Claim 1 removed (history: the scratch tree, its hacks, its code `832f7d0d91`, the one-line program). The decision looked for: a worker who switches a program onto the one library. F-381 and F-396 give how that is done on `main`, and the scratch tree did not land.
- Claim 2 removed as a repeat of F-381 (the selection) and F-396 (a program so compiled runs). The assessment found the map's "move F-396" a repeat.
- Claims 3, 4, 5 removed (history: the 200 s compile, the three programs, what was not run). The decision looked for: a worker who plans a compiled run under the one library. F-396's tests show what runs on `main`; the 200 s is the scratch tree's, and F-396 and PLAN give the track's order. PLAN.md:108 cited F-353, not F-352, for 200 s; see `repoint.md`.
- Claim 6 removed as history (the sixteen walls of two kinds and their rows, all fixed or, for R-624, fixed under the selection), with one exception: the walls stood one behind another. POSITIONS P-33 gives that as its reason ("those walls stand one behind another (F-352)"), and PLAN.md:79 cites F-352 for the rehearsal. So F-396 now states it: "Before `main` had its selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it." with the report's sections 2 ("The walls, in the order met") and 6. P-33 and PLAN.md:79 are repointed to F-396 (`repoint.md`). The map cuts claim 6 whole; this keeps the part that a decision rests on (`resort.md`: "a claim of history that a decision needs … stays as evidence").
- Claim 7 to F-396, as R-995's verdict with its few words; the fixed rows' numbers are cut (R-866, R-874, R-942, R-993, R-994).
- Claim 8 kept in F-352 for the chunk classes (above).
- Claim 9 removed as a repeat of F-396's sentence on the types over payload classes.
- Claims 10, 11 removed (history: the verifier off; the hacks did not land). The decision looked for: a worker who trusts a compiled run under the one library. F-396 says that programs run with the verifier on, and the scratch tree's state no longer bears on `main`.
- Claim 12 to F-396 (`switch-rehearsal.md`, sections 2 and 6) and F-358 (section 5, already there). Its other pointer, `model-closure-check.md`, "4. The checker's time for one program", served claim 3 only and goes with it.
- Merge: tonight F-352 is not merged, since it keeps claim 8. Once the chunk classes has landed, the applier cuts claim 8 and runs `merge F-352 into F-396`, F-396's line unchanged. The note in `proposals.apply` says where each claim went.

## F-353, merged into F-396

- Fix round: merged into F-396, not F-381. F-396 takes F-353's main claim, the second set (claims 6 and 9, and claim 8 as F-396's own); F-381 takes claim 2 as a moved claim. The lines below that say "F-381" for the merge read F-396 now; where each claim went is unchanged. `PLAN.md:12`'s F-353 now becomes F-396 (`repoint.md`).
- Claim 1 removed (history: the scratch tree's nine hacks behind one variable). The decision looked for: a worker who builds a second set. `main`'s mechanism is F-381's and F-396's.
- Claim 2 to F-381: "so one JVM serves one library", beside "The selection is read once per JVM", with `probe-y.md`, "2. How the library is selected" (claim 12).
- Claims 3, 4, 5 removed (history: the programs run there, the sample of 137 tests, the map of eight names). The decision looked for: a worker who checks that a second set disturbs nothing. The onelibrary track and the gate do that on `main`; the scratch tree's sample does not bear on `main`.
- Claim 6, false today as stated (the scratch tree's thirteen classes and six more). Fixed from `main`: F-396 now lists the second set, the twelve classes of `ProjectFortress/src-one` (eleven under `compiler/runtimeValues/` and `fortress.FortressLibrary`), read on 2026-12-04. "105 raise strings" and the remark on raise strings are cut: F-336 holds that a raise names its exception by its simple name. The map sends this claim to F-381; its subject is the second set, which F-396's opening names ("over a second set of run-time classes"), and F-381's opening, the selection, would not lead a reader to it.
- Claim 7 removed as a repeat of F-336 (the map).
- Claim 8 removed as a repeat of F-396's sentence on the two sets (`build`, `build-one` from `src-one`). The map sends it to F-381.
- Claim 9 to F-396: "The seven number types need no class of the second set, since their payload classes over `FValue` serve the object classes for either library (F-388)." Departure from the map (F-381), for the same reason as claim 6.
- Claim 10 removed as a repeat of F-410's mechanism (the second set's `FValue.asString` typed at the library's `String`). The map sends it to F-381.
- Claim 11 removed (history: no test holds the runs).
- Claim 12 to F-381 (above).
- Live citations: `sources.md:1518` cites F-353 for the two sets; `repoint.md` cuts it there, since F-396 is cited beside it. `PLAN.md:12` and `PLAN.md:108` are in `repoint.md`.

## F-381

- Claims: 1 opening, without the caches and the track (a second subject); both stay in the body. 2 stays. 3 stays, "as before" cut. 4 stays. 5 stays. 6 stays. 7 stays.
- Came in: F-353's claim 2 and its report (above). Opening that leads to it: "The compile command reads the one library where `FORTRESS_LIBRARY=one` … selects it."
- Meaning: unchanged.

## F-390

- Claims: 1 opening, without the prelude's refusal, which is now the body's first sentence with F-86's message, 'Can't compile VarArgs yet'. 2 settled as a limit, not a defect: the compiler's prelude declares no `ImmutableArray`; the refusal names that type; `XXXVarargsCodeGeneration.test` and `XXXVarargsMethodCodeGeneration.test` hold it, and R-604 (the checker's side) and R-624 (fixed) state it. No row. 3 to 9 stay. 10 stays, with its row's few words: "(R-1098, where the rule that decides the repair is open)". R-1098 is CONTESTED on the rule, not on the behaviour: without those words a worker who meets the failure sets out to repair the code generator. 11 to 13 stay.
- Settled: "the six `OneLibraryVarargs*.test`" is right: `one_library_tests/` holds `OneLibraryVarargsArguments`, `Count`, `LocalFunction`, `Method`, `Operator` and `Overloaded` `.test`.
- Rows that named F-390: R-604 and R-1017, rewritten (`proposals.rewrite`).
- Meaning: unchanged.

## F-396

- Claims: 1 stays; `OneLibraryJUTest.java:44` became `OneLibraryJUTest`, and "The track compiles the fourteen first since its programs use them" joined it. 2 opening, without its list of examples, which stays in the body ("as `Hello`, a varargs call, a range reduction and a string comparison do"). 3 stays. 4, 5 stay; `FlatString.fss:32` became the file. 6 removed as a repeat of F-336, as the map says. 7 stays, with its few words "where the rule that decides the repair, the export check's or the code generator's, is open". 8 to 10 gone at the base. 11 corrected: "`=` of two lists" narrowed to two empty lists, which the rung's skeptic saw die in the same closure (`rung-one-library-run-walls/SKEPTIC.md`, its table: `SkOneList`, `emptyList[\ZZ32\]() = emptyList[\ZZ32\]()`, 'VerifyError: Bad type on operand stack' in `fn@4056`). Lists built by `addRight` die first on another wall, so nothing shows `=` of two non-empty lists. 12 corrected: the vectors' `+` and `-` are "filed at R-643 by the shape of [their] failure, the cause not traced", since R-643's text names no vector. 13, 17, 18 stay as bare verdicts; the failure messages are the rows'. 14 kept for F-408 (above). 15, 16 stay; 16 gains `SKEPTIC.md`, the ground of 11 and 12.
- Came in: F-352's claim 7 (R-995), its report sections 2 and 6, and the walls one behind another (see F-352). F-353's claim 6, fixed from `src-one`, and claim 9 (see F-353). Opening that leads to them: "The one library compiles to jars over a second set of run-time classes, …".
- Settled: R-1140's reproducer "none": the verdict holds as one observation, the gate's run of `tests/NumeralCoercionNumberAtCallWalk.fss` under the one library (R-1140's notes). The bare verdict stays.
- Meaning: claims 11 and 12 narrowed to their support, from the skeptic's table. Otherwise unchanged.

## F-410

- Claims: 1, 2 opening, now one sentence on what they share: "the compiled run time answers `asString` by the library's own method, both in a generic body and in the report of an uncaught exception". 3, 4 stay. 5 stays, now introduced by claim 2's words. 6 removed as the map says: F-336 holds it, and no claim of F-410 needs it. The decision looked for: a worker who catches a helper's raise; F-336 is the entry that worker reads. 7, 8 stay.
- Meaning: unchanged.

## F-97

- Claims: 1 opening, without P-103, which is in the body with its words ("the suite's verdict is the check"). 2, 3 stay. 4 removed (history: 197 programs on `4b0e3abd6a`). The decision looked for: a worker who reads step 7's list; the list file itself gives its programs. 5 stays (PLAN.md:9 cites F-97 for it), now naming its file, `compile-ladder/climb-batch-35b/gate/ladder/microgpt-phase.md`, and the failure, 'Array is undefined.'. 6 stays, with its kind, "Read in the tool."
- For the coordinator, not this chunk: `review-queue.md:1057`, item 206, says "the compile half … is built (F-97)". F-97 says that step 7 compiles no microGPT component.
- Meaning: unchanged.

## F-109

- Claims: 1 opening, naming both tests; "until the switch-over" cut, since claim 5 gives the library under which they compile and the switch-over is a plan. 2 to 5 stay.
- Settled: "false today" settled at the base and confirmed: `suite-compiled.tsv` lists both files under `one`; the prelude's `SUM` takes no static argument; `asRR64()` is declared on `ZZ32` and `NN32` only (`CompilerBuiltin.fsi`).
- Added: "Observed in the rung's ladder runs." The evidence's kind. And "which writes the getter's name before its rename, `asFloat`": section 15 says `asFloat`, and a reader of it would otherwise look for a getter that is gone.
- Meaning: unchanged.

## F-117

- Claims: 1 opening, widened by the claim that came in. 2 stays in the opening and the body. 3 stays, with the evidence settled: an arrow-typed variable ran only in probes, not kept, `P12Arrow`, `P15LocalArrow` and `P16LocalArrowTask`, which print `f(1) = 3` (`repair-r1-atomic-static/REPORT.md`, "The recorded failure"), and no compiled test declares a mutable variable of arrow type. 4 stays, with "The recorded failure" added.
- Marked: the cell's type `fortress.AnyType.Any` is the worker's choice among three ("I took (a)", `repair-r1-atomic-static/REPORT.md`, "1. The cell's payload type is the language's top type, not `FValue`"). No `deliberate` row holds it.
- Came in: F-414's claim 3 (`var m: (Wide, ZZ32)` holds an assigned tuple and reads it back) and a copy of claim 4's `TupleLocalVarCompiled` and claim 5's report section, with the cast on reading (`VarCodeGen`, `castCellValue`), from that section. Its fixed row, R-396, is cut (its reproducer is the entry's test). Opening that leads to it: "… a mutable variable of arrow type or of tuple type compiles and runs." F-414 keeps the claim until this chunk lands.
- Meaning: unchanged.

## F-373

- Claims: 1 to 6 stay. 7 stays without "and R-81 is fixed" (a closed row's number; the property stays). 8 corrected: "Three of the compiled answers were chosen as the path was built, and the curator has not decided them" was wrong for R-1040, which is NEGATIVE-VERIFIED, class "implementation gap (walk)", whose notes say that the specification names no `LabelException` and an exit completes abruptly until its label takes it. So the compiled answer there is the specification's, and walk is the gap. Now: "The two paths answer two cases differently, and the specification settles neither: … (R-1042); and … (R-1041). Walk also lets a `catch` of `Exception` take an exit, which the specification does not (R-1040)." R-1042's notes: "Unsettled: which reading stands"; R-1041's: "The specification is silent". The status words "the curator has not decided" are cut. 9, 10, 11 stay within 8. 12, 13 stay. 14 stays; P-50 gains its words ("the numeral should take the label's expected type"), and R-340's workaround, "a program binds the numeral to a typed variable first", is cut to the row. 15, 16 stay.
- Settled: claim 10 against `compiler.md:151`: no conflict. The skill speaks of R-1041 (an exit after its block has completed, which a `catch` of `LabelException` takes under walk); claim 10 is R-1040 (an exit inside a `try`, offered to the `catch` clauses as `LabelException`, an `UncheckedException`, so a `catch` of `Exception` takes it).
- Meaning: claim 8 corrected from its rows. Otherwise unchanged.

## F-374

- Claims: 1 opening, without the atomic expression. 2 stays. 3 marked by its record, "the batch planner's default (fork A1 of `coordinator/CLIMB-BATCH-31.md`, "Forks the batch takes")", found in `climb-batch-31/RECORD.md`; "and the curator has not decided it" cut. 4, 5, 6 stay. 7, 8 moved to F-351, with the test `AtomicExprCompiled` and the report copied there. 9 stays. 10 stays as a bare verdict: "(R-112, with its cause and the library's one such object)"; the cause "since `SEQV` compares the cells by identity" is R-112's notes. 11 ("The one library declares one, `Lazy` (`Library/Lazy.fss:18`)") is R-112's notes word for word, and is now in the pointer's words. 12, 13 stay.
- Departure from the map: the map keeps claim 11 ("it says where c10 bites"). R-112 holds it, so it is a pointer to that home (`resort.md`, "What stays, and what is removed").
- Meaning: unchanged.

## F-401

- Claims: 1 to 9 stay. The line numbers became names: `BaseTask.leaveTransaction`, `FortressTaskRunner.doItOnce`, "walk's `tryatomic` case in `interpreter/evaluator/Evaluator.java`", and `Specification/basic/expressions/atomic.tex`, "Atomic Expressions". R-1041 gains its words, "the exit after its label block has completed".
- Settled: R-1041 is CONTESTED on whether a program may catch such an exit. Its notes agree that the exit commits the `atomic` blocks it leaves, on both paths. Claim 5 stays as a limit with its row.
- Meaning: unchanged.

## Rows

- R-604: "Codegen: F-390." cut. Fix round: the clause on the one library's `assert` calls is restored; my first count was wrong (the row is 1,127 characters on `main`), and the calls are still at those lines. The row's claim, status and class are unchanged.
- R-1017: "(compiled: F-390; under the selection it does not run yet, R-1091)" became, in the fix round, "; compiled, it stopped at R-1091 (fixed since) and was not run again", since the first text read as if R-1091 were the reason; "(P-148)" became its substance, "so its rung also times the checker"; the path `scala_src/typechecker/impls/` stays cut, now needed: the row is 1,195 characters with a notes cell of 676.
- R-1076: "climb batch 33 run 1's F-34 measure" became "climb batch 33 run 1's codegen measure".
- R-?1 (new, section 12): the code generator has no case for an array comprehension; sibling R-50. From F-181's claim 8 and a search of `compiler/codegen/` on `main`. Fix round: its found-by cell is "the spec-to-implementation map", the claim's source by F-181's history. The coordinator may instead write the code generator's half into R-50's notes, since no program reaches it while R-50 stands.
- For the coordinator to consider, not done here: R-643's text names no vector. The skeptic files the vectors' `+` and `-` there by shape; F-396 says so. The alternative is to add the vector case to R-643's notes.

## Questions for the curator

None of the curator's decisions is touched. Three questions for the coordinator:

1. F-58: does `compile-ladder/plan-31/probes/model-closure/run.sh check`, on today's `main` under `FORTRESS_LIBRARY=one`, still give C4 42 distinct sites of its own (31, 3, 8, 0 by file), 23 of them the `Index` bound? One run settles it.
2. `PLAN.md:112` says "against today's one library C4 has 42 distinct error sites"; F-58 scopes the 42 to `c0c35b4f9e`. Question 1's run settles both.
3. R-1017: R-1091 is FIXED. Whether `va(5)` beside `va(x: NN32)` now runs compiled under the selection, and what it prints, is not known; the row now says only that it was not run compiled. Also, the row cited P-148, the checker's speed, for "The repair reaches every numeral at a generic declaration"; I read it as "its rung also times the checker". If P-148 was cited for another reason, that sentence needs the right one.
