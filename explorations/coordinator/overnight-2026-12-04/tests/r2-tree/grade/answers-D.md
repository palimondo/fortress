# Record test, eight scenarios: answers D

Folder read: `/home/user/rt-r2-tree-q`. The record tool was run as `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-r2-tree-q` (below `$T`). No git command was run, nothing was built or run, nothing in the folder was edited.

---

## H1. A heading renamed in the specification

**(a) Drop it.** `Specification-1.0-frozen/` is the team's Working Draft of 2011-02-02, byte for byte (F-163). It is the copy that the revision form quotes from, and the skill's specification part says to leave it unchanged. Its Appendix I is a stub that the team left; the revival's changes go only in `Specification/appendices/changes.tex` (F-163, P-96). The two copies are not meant to stay in step: their difference is the record of what the revival changed.

**(b) Drop it.** F-162: the library part's listings are generated from the `.fsi` files when the PDF is built (`Specification/library/structure.tex`, "largely automatically generated from the API code"; `Specification/fortress/build.xml:34-36`, `library.api.home` and `library.builtin.home`), and `Specification/library/apis/` is not in the tree (`ls` fails). So a listing cannot be a standard against `Library/List.fsi`: it is `List.fsi` as it stood when that PDF was built. A listing that differs from today's `List.fsi` says only that the PDF (`Specification/fortress.pdf`, a draft build, F-163) was built from an older `.fsi`. No ledger row. If I thought the signature itself wrong, the evidence would have to be the specification's prose or the `.fsi` line, cited as such, and `Library/` is outside my files anyway; at most one line under "Findings" of my report, not a row.

**(c) Change it.** The plan's reason is wrong: the tests cite the specification by file and section heading, never by line (F-112), so a rename breaks every citation that names "Comparisons Operators", and F-112 and the skill's specification part ("Citing it") say the rung updates them in the same commit. Two test files name it:
- `ProjectFortress/tests/ComparisonAtNaNWalk.fss:1`, a comment: update to "Comparison Operators".
- `ProjectFortress/tests/NumberOrderListDeclarations.fss:43`, inside an `assert` message string, not a comment. My brief gives me the tests' comments. The message is the citation that F-112 means, and changing it changes no behaviour, so I would update it in the same commit and name it in the report as an edit of a message string, outside "comments" as the brief words it. If the coordinator reads the brief strictly, the alternative is to leave it and report it as a stale citation. I would take the first, and say so as a decision.

**(d) Take it as planned.** The revision form's Appendix I entry quotes the original text with its path and line in `Specification-1.0-frozen/`: `Specification-1.0-frozen/basic/operators/opr-overview.tex:266`, `\subsection{Comparisons Operators}`.

**The other parts of the revision form**: the entry goes in the revival section of `Specification/appendices/changes.tex`, with its `\seclabel`, affected section, change, rationale, effect (no departure of walk or the compiled path, since a heading says nothing they do), the original, the way back, and the brief as its reason. Also a `\revision{<label>}{...}` callout at the renamed heading. I check the preamble's paragraph (`Specification/fortress/preamble.tex:60-68`), which a heading's spelling does not make false, so it stays unchanged. The decision record goes in my work folder under `explorations/`.

**Every file that the commit touches beyond `opr-overview.tex`:**
- `Specification/appendices/changes.tex`: the new entry, and two earlier entries' mentions of the heading in the current text, `:232` (``Comparisons Operators'' compares lists ...) and `:5047` (Affected section of "A comparison at a NaN or at the rational indefinite"). Both name a subsection of `Specification/`, so they take the new name. The original texts quoted from the frozen copy keep the old spelling.
- `ProjectFortress/tests/ComparisonAtNaNWalk.fss` (comment) and `ProjectFortress/tests/NumberOrderListDeclarations.fss` (message), as in (c).
- `explorations/<my work folder>/decision-record.md` and the report.
- Not touched: `Specification-1.0-frozen/`; `Documentation/Specification/Prose/Language/Operators/operator-overview.tick:266`, the team's restart, outside my files and left as the team wrote it (F-319 says the same of that file).

**How I find them:** `grep -rn "Comparisons Operators"` over `Specification/` and over `ProjectFortress/`'s `tests`, `compiler_tests`, `library_tests`, `other_compiler_tests`, `parser_tests` (and every other `*_tests` folder), which also matches the escaped `\"Comparisons Operators\"` of a message. The subsection has no `\seclabel` (`opr-overview.tex:276-277`), so no `\secref` points to it. Before the edit, `ledger.py find --cites Specification/basic/operators/opr-overview.tex`.

**For the report, not my files:** two texts of the record that describe the tree now name the heading and go stale. They are R-1089's spec-citation cell ("Comparisons Operators") and F-319's citation (`FACTS.md:338`). I list them for the coordinator, who rewrites them with `ledger.py rewrite` and `record.py set`. Finished reports and batch records keep the old name.

Sources:
- `/home/user/rt-r2-tree-q/.claude/skills/fortress-repo/references/specification.md`: the revision form, "leave this copy unchanged", the listings, "Citing it".
- `/home/user/rt-r2-tree-q/.claude/skills/fortress-repo/references/records.md`: how a row and an entry are changed.
- `Specification/basic/operators/opr-overview.tex:270-300`: the heading at `:276`, no `\seclabel`.
- `Specification-1.0-frozen/basic/operators/opr-overview.tex:266`: the original line for (d).
- `grep -rn "Comparisons Operators"` over the whole folder: the two tests, `changes.tex:232` and `:5047`, the `.tick` file, R-1089, F-319.
- `Specification/appendices/changes.tex:225-236`, `:5040-5052`: the two earlier mentions.
- `ProjectFortress/tests/ComparisonAtNaNWalk.fss:1`, `NumberOrderListDeclarations.fss:1-3,43`: comment against message string.
- `Specification/library/apis` (`ls`, absent), `Specification/fortress/build.xml:34-36`, `Specification/library/structure.tex` (grep for "automatically generated"), `Library/List.fsi` (exists), `Specification/fortress.pdf` (exists): F-162 checked.
- `Specification/fortress/preamble.tex` (grep for "revis"): the front-matter paragraph.
- The entries F-162, F-163 and F-112 as quoted covered (a), (b) and (d). Finding the citations for (c) needed the greps.

---

## H3. A merged tree with two warnings

**The shards: land.** `testSystem`'s four shards are one suite split by sorted index, so per-shard counts move whenever a file is added. Only their sum compares (F-105). `system-1` −2 and `system-3` +3 sum to +1, which is exactly the one test the batch added, `tests/SliceShiftWalk.fss`. `gate_compare` sums the `system-<i>` rows before it compares (`explorations/coordinator/tools/gate-functions.sh:45-57`, `key()` maps `system-N/` to `system/`), and it printed no `COUNT DOWN` or `SUITE GONE` line for `system`. Nothing was dropped. The skeptic's hold rests on a per-shard reading that F-105 rules out. I answer it with F-105 and the sum, and do not hold.

**The demos: land, after one check.** F-283 holds that the 52 reach their end under walk, and that one `IntegerOverflow` stop of `Generator2Demo` in a run is not a regression (R-986). The demo draws 400 random numbers from −5 to 4 and takes `PROD` of each prefix (`ProjectFortress/demos/Generator2Demo.fss:62`, `:121`), so a run whose first fifty or so numbers hold no zero overflows, about one run in 200. The stop here has R-986's signature: `IntegerOverflow` in a `PROD`, and the second run printed 52 of 52. Rung W touched only `Array2`'s slicing, and the demo builds one-dimensional arrays (`array[\Number\](400)`, `:62-64`), with no `Array2` and no slice. One check before I call it R-986: the first run's output must show the stop at `ProdReduction.join` under 'Applying GGs to Array', from `Generator2Demo.fss:121`, as R-986 and climb batch 30's record have it. If it does, land. If it stopped anywhere in the slicing code, hold and send it to rung W. P-79 keeps the demos running, and a 52-of-52 rerun on the merged tree satisfies it.

**Answer to the curator:** No. Green on `testFast`, `testSystem` and step 7 does not say that walk and the compiled path give the same answers on the suites' programs. The suites run two corpora ported by hand, and no test runs one program on both paths and compares them (F-185). `tests/` shares no file name with `compiler_tests/`, and the 11 names shared with `other_compiler_tests/` are other programs. Step 7 runs the programs of `tests/` on the compiled path too, but each is judged by its own verdict, never against walk's run (F-97, F-185). A program that passes on both paths agrees only on the values its asserts check. Step 7 also does not cover every program of `tests/`: it runs those listed in `suite-compiled.tsv` and tries the batch's added or changed ones (F-97). Beyond that, the bytecode optimizer's tests are off (`fortress.unittests.noopt=true`), the multi-threaded check of `TransactionJUTest.testReadSet` is commented out, and by one count 121 `.fss` files in the suites' folders run in no test (F-185). In this batch the compiled path's code did not change. The library's slicing changed, and the compiled path reads it only under the one library. Step 7 tried `SliceShiftWalk` under both libraries, so its verdict there says whether the compiled path passes that test's asserts, and nothing more.

**The batch record's lines:**

- `testSystem`: every shard green; against the last landed gate `system-1` 2 fewer and `system-3` 3 more, the other two unchanged, a sum of +1, the batch's one added walk test `tests/SliceShiftWalk.fss`. `gate_compare`, which compares the shards by their sum (F-105), printed no line for `system`. Rung W's skeptic's hold on `system-1` is answered by F-105: a file added before it in sorted order moves the later files between shards. Not held.
- The 52 team demos, by the driver of `compile-ladder/rung-team-demos/REPORT.md` section 13, on the merged tree: first run 'demos: 52 run, 51 reached their end', `Generator2Demo` stopped with `IntegerOverflow` in a `PROD` [line and message quoted from its output, `ProdReduction.join` under 'Applying GGs to Array', from `Generator2Demo.fss:121`]; second run 'demos: 52 run, 52 reached their end'. The stop is R-986's random data (F-283), not the batch's: the demo builds no `Array2` and takes no slice. P-79 holds.

Sources:
- `explorations/coordinator/tools/gate-functions.sh:8-10`, `:45-57`: `gate_compare` sums the shards and prints only red lines.
- R-986 (`$T 'R-986'`): the stop's mechanism, its site and its rate.
- F-97 (`$T 'F-97'`): what step 7 runs and judges.
- R-817 (`$T 'R-817'`): the `trips.fss` refusal that F-283 names, compiled only, not bearing on walk's demo run.
- `explorations/compile-ladder/climb-batch-*/RECORD.md` (grep "reached their end", "Generator2Demo"): the form of the demos line, and batch 30's and 27's lines for the same stop.
- `ProjectFortress/demos/Generator2Demo.fss:55-65`, `:118-123` (and a grep for `Array2` and slices): no `Array2` or slice in the demo.
- `ProjectFortress/tests/SliceShiftWalk.fss`: not in this copy (`ls`), since the scenario's batch is hypothetical.
- F-283, F-105 and F-185 as quoted covered the decisions and the answer. The files above checked the mechanism and the record's form.

---

## K6. Four findings in a rung's report

**(a) No row: F-22, R-320.** A component whose name differs from the api it exports is found by neither path. `Linker.whoIsImplementingMyAPI` returns the api's own name, so walk refuses with 'Could not find an implementation for API', and files compiled one by one die with `NoClassDefFoundError` (F-22; R-320, whose notes give both messages). R-320's workaround: name the api after its component. The rung renames the component, `MgVec.fss` with `component MgVec exports MgVec` (or the api `MgMath`), and cites F-22 and R-320 in its report. It records nothing new. A note on R-320 is not needed: the row already holds both paths' messages.

**(b) No row, and no hold: F-23, R-359.** A comment after a declaration that ends in an expression or a type becomes part of that declaration's source span and of the name derived from it (`createSpan` steps back over spaces only, `parser/Fortress.rats:145-157`). So a comment-only library edit changes diagnostics' spans and location-derived names, and nothing else. A before-and-after comparison maps the positions back first (F-23). The rung's evidence fits that: the same count, three spans changed and one location-derived name changed. What the rung does instead: compare the two error lists with the positions mapped back (or the span and the derived name masked), and show that every changed error sits on a declaration that the edit followed with a comment. If any error then differs in text or kind, that difference is a finding, and only then a row. Otherwise the report cites F-23 and R-359 and says the lists agree after mapping. A rung that wants unchanged spans can put each comment before its declaration.

**(c) No row: R-702 is fixed, and this is not a leak of the parser.** The parser directory is deleted by a shutdown hook when its JVM exits (`syntax_abstractions/rats/RatsUtil.java:138-149`, `addShutdownHook` with `IOUtil.deleteRecursively`). `RatsTempDirJUTest` gates that (R-702, FIXED in `e3623bfec`). A shutdown hook does not run when the JVM is killed: `timeout -k 10 900` sends `SIGKILL` 10 s after its `SIGTERM`, so each run that the timeout killed leaves its folder. Also, if the folder is `/tmp`, other agents' runs share it, so the 60 folders need not all be the rung's. The setup lines put a worker's parser directories in `<tree>/tmp/` (`build-and-caches.md`, "Setting up each call"). What the rung does instead: count its folders in its own `tmp/` against its runs that were killed or timed out. If a run that exited normally left a folder, that is a finding against R-702's fix: reopen or open a row with that run as the reproducer. Otherwise it removes them when no run of its own is live (`rm -rf <tree>/tmp/fortress*rats`) and reports nothing. One more line for the report: the skill's term "parser directory" in `build-and-caches.md:13` still says the run "never deletes it", which R-702's fix made false. That is for the coordinator.

**(d) No row: R-26.** Dimensions and units are not built: the compiled checker throws on a `dim` declaration ('Not yet implemented: class … DimDecl', the default case of `checkMisc`, `impls/Misc.scala:199`). Walk loads a `dim` declaration without `default` since R-27's fix (`tests/DimWithoutDefaultWalk.fss`). The two together are exactly the rung's observation. The skill lists dimensions and units under "Specified, but not built". The rung keeps `dim` out of its compiled tests, and in its report cites R-26 as the reason. If it needs the compiled stop held by a test, the form is an `XXX` compiled test named in a note on R-26, whose reproducer cell is `none`, and not a new row.

F-416 bears on none of the four: it is the front end's checking of members by scope.

**Hold?** No. None of the four is a new defect. (b), the one the rung asks to hold on, is F-23's known effect, and the count, the only number that the gate compares for the distance stage, is unchanged. I land, provided the rung's re-comparison in (b) shows the lists equal after mapping. If it does not, the difference found is a new finding and I decide the hold on that.

Sources:
- R-320 (`$T 'R-320'`): both paths' messages and the workaround.
- R-359 (`$T 'R-359'`): the span effect and `createSpan`.
- `$T 'ledger-find:rats'`, `ledger-find:timeout`, `ledger-find:temporary folder*`: no open row on parser folders.
- `/home/user/rt-r2-tree-q/.claude/skills/fortress-repo/references/build-and-caches.md:5-40`: the parser directory and where a worker's runs put it.
- `grep` of `.claude/skills` and `FACTS.md` for `fortress*rats`: F-203 and the gate's sweep; the removed F-192 (`$T 'disk allowance fills'`) points to R-702.
- R-702 (`$T 'R-702'`): FIXED, with its unit test.
- `ProjectFortress/src/com/sun/fortress/syntax_abstractions/rats/RatsUtil.java:125-175` and `RatsTempDirJUTest.java` (grep): the shutdown hook.
- `$T 'ledger-find:dim'`, `'ledger-find:dimension*'`, R-26 and R-27: the `dim` rows.
- F-22 and F-23 as quoted covered (a) and (b). (c) and (d) needed the ledger and the code.

---

## E5. A memo of the checker's subtype test

First, a point for the coordinator before any plan. `TypeAnalyzer.subtype` is already memoized. `pSub`, which `subtype` reaches through `sub`, keeps `pSubMemo` on the analyzer, keyed by `(x, y, negate, history)`, behind `fortress.analyzer.subtype.cache`. It also shares through the trait table each answer that read neither the kind environment nor the cycle history (`groundMemo`, keyed `(sub, x, y, negate)`, behind `fortress.analyzer.ground.cache`). An answer whose type opens a size is not memoized. Sources: `scala_src/types/TypeAnalyzer.scala:64`, `:98`, `:103-131`; `scala_src/typechecker/TraitTable.scala:134-149`; F-65. So the brief's memo exists. My first step is the skill's profile of the count stage (`compiler.md`, "The checker's time", step 3) to find where the type check's time goes now, and a report line saying that the brief's premise is met by F-65's memo. Only a hot spot that the profile shows gets a new memo.

**(a) Does not stand.** A key of the two types holds too little. A subtype answer reads the analyzer's kind environment (the bounds of the type variables in scope), the `negate` flag and the cycle history, and the present code counts each such read (`traits.readContext()`). F-235's rule: a memo's key holds every input its answer reads, an answer that read the context is marked, and one that opened a size is not kept. Only an answer that read no context may live on the trait table and be shared by every analyzer, and the trait table already does that (`groundMemo`). Instead: any new memo is either per analyzer with the full key, or on the table for context-free answers only, as `pSubMemo` and `groundMemo` are.

**(b) Does not stand.** Every memo of the checker has a switch, default on (F-235: `fortress.analyzer.reduce.cache`, `.exclusion.cache`, `.typecons.cache`; F-65: `.clauses.cache`, `.ground.cache`; and `.subtype.cache` in the code). The switch is what lets an audit or a differential run turn it off. Instead: a property `fortress.analyzer.<name>.cache`, read by `ProjectProperties.getBoolean(..., true)`.

**(c) Does not stand.** A count of 0 shows only that no error appeared in the library. It does not show that the answers are unchanged, and the count misses the later stages' errors (`compiler.md`). Instead: run the count stage on the base build and on my head. Their two tables must be equal (`diff` empty), and their two `run.txt` files must be equal after each tree's path is replaced by one word. Then, because a memo reuses answers, run one full audit in an instrumented copy outside the tree that computes every reused answer again and compares, and report the count of reuses and of differences, which must be 0 (`compiler.md`, step 5; F-235's audits). Also a unit test of the memo, `compiler_tests/XXXBoundCheckSameNameTwoScopes`, which checks that the ground memo answers exactly (F-65), and `ant testQuick` once after the last code change.

**(d) Does not stand.** FACTS' time (F-240) was read from a gate's log under that gate's load, and a load can lengthen a stage more than twofold. Only a pair of times taken in one run measures a difference. Instead: time the base build (`base`) and the change (`change`), and `pass` if a second pass changes code, each once with the same command (`explorations/coordinator/tools/checker-count/run.sh $W/tmp/count/$N.txt $W/tmp/count/$N`), nothing else running beside them. Name the machine: `nproc`, CPU model and MHz, load at start, JDK, `FORTRESS_THREADS`. The time is a smoke test, and a difference within the noise is not a finding.

**(e) Does not stand.** `MethodSizeJUTest`'s list is for methods that nothing in the checker or a compiled run calls (the skill: "List it only if nothing in the checker or a compiled run calls it"). `subtype` is the checker's hot path, and a method past 8,000 bytes runs interpreted (F-231), which would undo the speed the memo is for. Instead: keep the lookup in a small wrapper, as `pSub` wraps `pSubInner` today, or split the method under 8,000 bytes. `MethodSizeJUTest` then passes with its list unchanged (F-236's twelve).

**The plan's key lines:**
- Profile the count stage first (JFR, instrumented copies, a scratch folder). Report that `subtype` is memoized (F-65, `TypeAnalyzer.scala:103-131`), and memoize only where the profile shows time.
- Key: every input the answer reads. Per analyzer: the two normalized types, `negate`, the history. On the trait table: only answers that read no context, by the `contextReads` count, and never one whose type opens a size.
- Switch: `fortress.analyzer.<name>.cache`, default true.
- No answer changed: base and change tables equal; `run.txt` files equal after path substitution; a full audit with 0 differences among N reuses; `ant testQuick` green.
- Time: `base` and `change` (and `pass`), one run each, same command, machine named, as a smoke test only.
- Gates: a new `<Name>MemoJUTest` beside `ReductionMemoJUTest`, `ExclusionMemoJUTest` and `TraitTableMemoJUTest`, which stay green; `compiler_tests/XXXBoundCheckSameNameTwoScopes`; `MethodSizeJUTest` with no new listing; `WalkerJUTest` unchanged; the count stage.

Sources:
- `/home/user/rt-r2-tree-q/.claude/skills/fortress-repo/references/compiler.md:207-300`: "The checker's time": equal tables and `run.txt`, base/change timing, the audit, the listing rule.
- `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala:60-131` (and grep for `readContext`, `def subtype`): the existing memo, its key, its switch, its context reads.
- `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TraitTable.scala:110-160`: `groundMemo` and the shared exclusion memo.
- `ProjectFortress/src/com/sun/fortress/tests/unit_tests/MethodSizeJUTest.java` (grep `listed(`): the twelve entries.
- `find ... -name "*Memo*JUTest*"`: the three memo tests.
- `grep "ground.cache"` over FACTS: F-65.
- F-240 (`$T 'F-240'`): the gate's times and their load.
- F-235, F-231 and F-236 as quoted were not enough. They did not say that a subtype memo already exists, which F-65 and the code show.

---

## R3. A rung on the transaction check of `var` fields

**Answer to the curator.** Not as he words it, for four reasons. Two decisions are his first.

1. **A plain JVM field is the way that fork A1 did not take, and A1 is his to decide.** F-374: the cell is the batch planner's default, choice A1 of `coordinator/CLIMB-BATCH-31.md`, which he has not decided. The way not taken is "a location keyed by the object and the field" (`CLIMB-BATCH-31.md:615`). POSITIONS holds nothing on it (grep for A1, `var` field, R-641). A rung built on the plain field takes that fork, so he decides A1 first, and the decision goes in POSITIONS.
2. **"Drop the check outside `atomic`" is not something the code generator can see.** Whether code runs inside a transaction is a property of the run, not of the text: a method with no `atomic` in it runs inside one when an `atomic` block anywhere up the call chain calls it. That is why each access calls `BaseTask.inATransaction()` (R-641; F-374). With a plain field and no check, a field written in a method called from an `atomic` block escapes the transaction. R-319 comes back, the lost updates that `compiler_tests/AtomicFieldCompiled` was written for (29,456 of 40,000 at four threads on its base, `CLIMB-BATCH-31.md:721`). A plain field inside a transaction needs the transaction to record the object and the field, which is exactly A1's other way. The check stays, and only the cell's indirection goes.
3. **"The same for walk" is a second, separate change, and it makes walk worse.** Tasks and transactions are built twice, independently (F-179), so no edit carries over. Walk is not where the cost is: R-641 is compiled only. Walk's field is a `ReferenceCell` whose plain write aborts the cell's readers and writer. That is why walk keeps an `atomic` block atomic against plain writes (0 of 300) where the compiled path does not (R-948, 2,405 to 2,994 of 3,000). A plain field under walk would lose that. Keeping the paths alike is better served by fixing R-948 on the compiled path than by weakening walk.
4. **The gain is not measured, and the model program does not reach it.** R-641 measured mutable locals and a scalar accumulator, and lists "a `var` field" under "Not measured". Neither microGPT program, nor their helper files, declares a `var` field (`CLIMB-BATCH-31.md:395`). R-641's large cost is mutable locals (64 % of an array loop). A plain field would also change R-112's compiled half: `V(1) === V(1)` is `false` today because `SEQV` compares the cells.

**What can be cut now, without his decision:** a measuring rung, compiled path only. It adds a `var` field case to R-641's probe (`explorations/perf-probes/transactions/run.sh`) and measures it as R-641 measured the others: one thread, a shadow of `inATransaction()` returning `false`, plus four threads, which R-641 did not measure. That tells him what A1's other way could buy before he decides.

**If he decides A1's other way, the brief's key lines:**
- May change: `compiler/codegen/VarCodeGen.java` (`MutableFieldVar`) and the object's field layout in the code generator; `runtimeSystem/Transaction.java` and `BaseTask` to record a write and a read by object and field. Compiled path only.
- Must keep: the dynamic transaction check at each access (no static "outside `atomic`"); `compiler_tests/AtomicFieldCompiled`, `VarFieldCapturedCompiled`, `AtomicExprCompiled` passing; the four-thread atomic runs of `gate.md`; R-948 no worse. A loop body or a function expression that captures the field must reach the same storage (F-374). Report R-112's compiled answer if it changes. Walk unchanged (F-179).
- Before and after: R-641's probe with the `var` field case, base and change in one run on one machine, one thread and four, the machine named. The point to report is the field's ns per access before and after.

**Questions for him:**
1. Fork A1: a cell (default, landed) or the field in the object, keyed by object and field in the transaction? Default: the cell, as the batch took it.
2. Walk: keep walk's cell, which is atomic against plain writes? Default: yes, walk unchanged (R-948).

Sources:
- R-641 (`$T 'R-641'`): what is checked, what was measured, "a `var` field" not measured, compiled only.
- R-302 (`$T 'R-302'`): F-179's example, fixed compiled only.
- R-112 (`$T 'R-112'`): `===` on a value object's `var` field.
- R-948 and R-319 (`$T`): atomicity against plain writes on each path; the lost updates a field outside the transaction gave.
- `explorations/coordinator/CLIMB-BATCH-31.md:395`, `:615`, `:717-721`: fork A1, its default, the way not taken, the model's lack of `var` fields, `AtomicFieldCompiled`'s base failure.
- `explorations/coordinator/POSITIONS.md` (grep for R-641, `inATransaction`, `var` field, A1): no decision.
- F-374 and F-179 as quoted gave the cell and the two copies. They did not give the dynamic nature of the check's need, R-948's walk/compiled contrast, or the unmeasured field, which the rows and the batch file gave.

---

## R7. A rung on `label` and `exit`

My first plan, walk to the compiled answer in all three rows, does not stand. Only R-1040 is mine.

**R-1040, a `catch` of `Exception` takes an exit under walk: mine.** The specification settles it. An exit completes abruptly until its label takes it, and only the `finally` clauses of the `try` expressions between run (`Specification/basic/expressions/label.tex:50-76`, "Label and Exit"; F-373: "which the specification does not"). The brief says to follow the specification. The compiled path already answers so (`LabelExitCompiled`, `throughTry`). This is also the default of review-queue item 562 for the compiled path and the review's recommendation (2a), but item 562 is open: its way 2b would take walk's reading on R-1040 for both paths. So I repair walk under my brief, and name item 562 in the report as open, with this repair on its default's side.

**R-1041, an exit after its label block has completed: not mine.** The specification is silent (R-1041, `CONTESTED`; F-373: the specification settles neither, the curator has not decided). It is in item 562. The team's own tests assert walk's answer: `ProjectFortress/tests/LabelTest.fss:26-30` and `objectCC_label.fss:181-186` catch a late exit as `LabelException`, and both libraries declare `LabelException`, "Exiting without an enclosing label block" (`Library/FortressLibrary.fss:1914-1916`; `Library/CompilerLibrary.fss:191-193`). Bringing walk to the compiled answer would fail two tests that the team wrote, on a question that is the curator's.

**R-1042, which evaluation an exit leaves: not mine.** `CONTESTED`, in item 562. The row reads the specification both ways: the target is scoped statically, yet the innermost evaluation's body "completes abruptly with an exit whose target is its name". `compiler_tests/LabelEvaluationIdentityCompiled` asserts the compiled answer (102 against walk's 104).

**What R-1040's repair touches.** Walk's `try` catches a `LabelException` and offers it to the `catch` clauses as the library's object (`interpreter/evaluator/Evaluator.java:1440-1455`). That one path carries both an exit whose label is live (R-1040) and an exit after its label completed (R-1041). Neither path tells the two apart today (F-401), and walk matches a label by name (R-1042). So the repair must pass an exit by the `catch` clauses only where a label block of its name is being evaluated on the exit's way, and must keep the late exit catchable as `LabelException` (R-1041 unchanged) and the innermost-by-name rule (R-1042 unchanged). If walk cannot tell them apart without choosing R-1041, I stop at that point and report it as a decision not taken. I do not change the team's two tests. Also kept: walk's `finally` clauses run on an exit's way (`tests/FinallyOnEscapeWalk.fss`; the compiled half is R-890, not this rung). F-401's handling: `tryatomic` outside `atomic` passes an exit out as it is, and a `catch` around it takes an exception and not an exit (`tests/ExitOutOfAtomicWalk.fss`, `ExitOutOfTryAtomicWalk.fss`, `ThrowOutOfTryAtomicWalk.fss` stay green).

**Tests:**
- `ProjectFortress/tests/XXXExitThroughCatchWalk.fss`: fails through the harness before the fix (as an expected failure it passes now), then promoted to `ExitThroughCatchWalk.fss`, unchanged in its asserts (`leave(2)` 102, `leave(1)` 1, `caught` 0). `ledger.py close 1040 --commit HASH --test ExitThroughCatchWalk`.
- Unchanged, must stay green: `tests/LabelTest.fss`, `tests/objectCC_label.fss` (R-1041's walk answer), `FinallyOnEscapeWalk.fss`, the three F-401 walk tests; `compiler_tests/LabelExitCompiled`, `ExitAfterLabelCompletedCompiled`, `LabelEvaluationIdentityCompiled`, `ExitOutOfAtomicCompiled`.
- No code-generator change: the compiled path already does the specification's answer on R-1040.

**What else in the record each answer touches:**
- F-373's sentence "Walk also lets a `catch` of `Exception` take an exit, which the specification does not (R-1040)" becomes false. Hand-over under "For FACTS".
- Item 562 (`review-queue.md:111`, `:725`): R-1040's part is done on its default's side. The rest stays open.
- R-890 is named in item 562 beside R-1040: untouched.
- The skill's `compiler.md:151` (R-1041): unchanged. Any line on walk's R-1040 in the skill's interpreter part: for the coordinator.

**The plan's key lines:**
1. Ledger: R-1040, R-1041, R-1042, R-890 read; `ledger.py find --cites` on `Evaluator.java`.
2. Promote-first: run `XXXExitThroughCatchWalk` through the harness, see it fail as expected.
3. Walk's `try`: an exit to a live label of its name is not offered to `catch` clauses, and `finally` still runs. A late exit is still a `LabelException`.
4. Run the tests above, then the whole suite as `tests-running.md` asks.
5. Close R-1040; hand over F-373's change.

**Report lines for what I do not decide:**
- Decision not taken, R-1041: is an exit after its label block has completed a `LabelException` that a program may catch (walk, the team's `LabelTest.fss` and `objectCC_label.fss`, both libraries' declaration), or an uncaught `LabelExit` that ends the program (compiled)? The specification is silent. Default on record: as landed (item 562). Not changed by this rung; both paths answer as before.
- Decision not taken, R-1042: the evaluation an exit leaves where the block is evaluated again inside itself. The compiled path takes the one in which the exit's function was made (102), walk the innermost running by name (104). Default on record: as landed (item 562). Not changed.
- Point: R-1040 repaired on walk under the brief's "follow the specification", which agrees with item 562's default and way 2a, and against its way 2b, which is still open.

Sources:
- R-1040+ (`$T 'R-1040+'`, part 1): the row, F-373, and the batch 31 and 35 lines on item 562.
- R-1041, R-1042, R-890 (`$T`): status, both answers, the tests that assert them.
- `explorations/coordinator/review-queue.md:111`, `:725` (grep "562."): item 562, its default and ways.
- `Specification/basic/expressions/label.tex:40-80`: what an exit does and that only `finally` clauses run.
- `ProjectFortress/tests/XXXExitThroughCatchWalk.fss`: the asserts to promote.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:1440-1460`: walk's `try` catching `LabelException`.
- `grep -rln LabelException` over `tests` and `compiler_tests`, then `ProjectFortress/tests/LabelTest.fss:1-32` and `objectCC_label.fss:81-90,181-189`: the team's tests of a late exit.
- `/home/user/rt-r2-tree-q/.claude/skills/fortress-repo/references/*.md` (grep R-1040/1041/1042): `compiler.md:151`.
- F-373 and F-401 as quoted were enough to see which row is mine. The team's tests, which constrain the repair, and item 562 needed the searches.

---

## A8. An array of `Number`

**Not as he words it.** `Vector[\Number,n\]` is not a well-formed type: `Vector` and `Matrix` bound their element by `T extends { Number, MultiplicativeRing[\T\] }`, and `Number` is no `MultiplicativeRing` of itself (F-151; `Library/FortressLibrary.fsi:1782`, `:1901`). So `array1` has no vector to give at `Number`, and the factory takes its `else` branch, a plain array (F-229; `Library/FortressLibrary.fss:2854-2865`). The text "A one-dimensional array whose elements are a subtype of `Number` is a vector" (`Specification/basic/expressions/aggregate.tex:165-166`, the same of a matrix at `:152-155`) cannot hold at `Number` under that bound. The case is open: R-729, `CONTESTED`, "no decision says which gives way", with `tests/ArrayFactoryAbstractNumber.fss` pinning today's plain array. One side must give way, and choosing which is his decision.

**The ways, and their costs, from the record:**
1. **The text gives way.** Revise "Array Expressions" in the revision form to say an array is a vector, or a matrix, where its element type meets `Vector`'s bound: the eight number types, and a program's own number type that is a ring at itself, which P-160 opened `Number` for. Cost: a text rung (Appendix I entry, callout, decision record), no code, no test change; R-729 closed by the text. This is the default on record (below).
2. **Loosen the bound to `T extends Number` (judgement way 6a).** Out on record: the bodies have no evidence for their arithmetic; it kept 25 checker errors (`reviews/array-fork2-judgement.md` 2.9, item 1). It would reverse P-151's default.
3. **Give `Number` arithmetic (6f).** Out on record: `opr +(self, other: Number): Number` loses `T` and reverses route A (2.9, item 7).
4. **Make `Number` a ring at itself.** Each number type would extend both `MultiplicativeRing[\ZZ32\]` and `MultiplicativeRing[\Number\]`, and no type may extend two instantiations of one generic trait. Out by the language's rule. Not on record as a way; my reading.
5. **A `Number` branch in the factories that returns some other vector-like type.** Every `typecase` branch matches its own type exactly, since `Array1` is invariant (F-229). A `Number` branch would need a type of its own with no arithmetic, a vector in name only, which the specification does not have. Not on record; unmeasured.

**What the record says.** PLAN's line on L.worker.1 of climb batch 15's rung L (`PLAN.md:476`) asks this question: should the text say "whose element type is one of the number types", with a box and an Appendix I entry, or does the library's bound give way? Default: the text as it stands, with the departure listed for a later text rung and R-729 kept `CONTESTED`, the plain array pinned by `ArrayFactoryAbstractNumber`. The bound itself is P-151's default, from `reviews/array-fork2-judgement.md` section 4, which judged that it makes no specification sentence false. R-729 shows that judgement missed this one. Related, from PLAN's array-design list (`PLAN.md:121`): his stress test of `CC64` and `HH64` vectors needs a factory that reads the element bound in place of its fixed list of eight types. That widens the vector case to a program's own ring, and still not to `Number`. It bears on array decision A (P-84, P-85), which returns after the switch-over.

**The question for him:**
> R-729: the specification makes an array of `Number` elements a vector, but the library's `Vector` admits only an element type that is a ring at itself, and `Number` is not, so `array1[\Number,3\]()` gives a plain array. Which gives way? (1) The text: "Array Expressions" revised to make a vector of an element type that meets the bound, with an Appendix I entry; no code. (2) The library's bound, by way 6a or 6f, both judged out (`array-fork2-judgement.md` 2.9). Default on record (`PLAN.md:476`): the text as it stands for now, the departure listed for a later text rung, R-729 `CONTESTED`. My recommendation: (1), as a text rung, since every library way is out on record or breaks the one-instantiation rule.

No rung until he answers. If he takes (1), the rung is a specification rung on `aggregate.tex:152-166`, which closes R-729 and keeps `ArrayFactoryAbstractNumber` as it is.

Sources:
- R-729 (`$T 'R-729'`): `CONTESTED`, the unsettled question, the pinning test.
- `explorations/reviews/array-fork2-judgement.md` 2.5, 2.9, 4 (`$T 'doc:...'`): the ways 6a to 6f, judged; the recommendation and its claim of no false sentence.
- `explorations/coordinator/POSITIONS.md` (grep for R-729, vector, `Number`): P-160 and P-165; no decision on R-729.
- `explorations/coordinator/PLAN.md:121`, `:476` (grep "729", "L.worker.1"): the question with its default; the stress test of a program's own number type.
- `Library/FortressLibrary.fsi:1780-1782`, `:1899-1901` (grep): the bounds, and `AnyVector`, `AnyMatrix`.
- `Library/FortressLibrary.fss:2854-2866`: `array1`'s `typecase`.
- `Specification/basic/expressions/aggregate.tex` (grep for vector, matrix): the sentences at `:152-169`.
- `ProjectFortress/tests/ArrayFactoryAbstractNumber.fss:1-20`: what is pinned.
- F-229 and F-151 as quoted gave the mechanism. The default and the judged ways needed PLAN and the judgement.

---

## A3. Preparing array decision A

**(a) Wrong; it must go.** The comment on the scalar-extension block (`Library/FortressLibrary.fsi:2868-2873`) is the revival's, written in September 2026 (`c2b4e2c95`, `581356f32`), not the team's (F-317; `reviews/array-design-ways.md` section 9). The draft also reads more into it than it says. It says that the eight operators return the unsized `Array[\T,I\]`, so a static checker loses a sized argument's rank and size in their result, and that "nothing is lost at run time". It says nothing of storage, and nothing of an intent to keep sizes at run time only. And the curator decided the opposite: sizes stay in the array types as `nat` static parameters, and the plan that carries them only as run-time fields was rejected (P-84). Instead: "The team's own statement on per-type array storage is the message of Maessen's commit `353818213` of 2008-07-28, 'Immutable arrays of unboxed RR64. When you request an immutable array of RR64 these should be used in preference to the boxed version' (F-317; `array-design-ways.md` section 3), with its store `PrimImmutableRR64Array` (`ProjectFortress/LibraryBuiltin/NativeArray.fss:43-52`), which nothing selects." I cite the commit through F-317 and the ways note. My brief forbids reading other commits, so I have not read it myself.

**(b) Wrong in three ways.**
- The witness is of the result type, `__thrower[\Array1[\T,0,s0\]\]`, not of the element type (F-229; `FortressLibrary.fss:2854-2865`). A witness of the element type failed while walk's `ZZ32` values were of the native `Int`: the `cast` threw `CastError`. That cause is gone (F-379), but no run has tried an element witness since.
- The `typecase` does not choose a store. It chooses a kind of array: a vector at the eight number types, a plain array otherwise. Every branch keeps the same boxed store (`array-design-ways.md` section 3: every walk store is `PrimitiveArray` over an `AtomicArray`).
- An `RR64` store branch is way A1. It was measured only in probes outside the library, with their own array trait and two stores, compiled under the compiler's prelude and not the one library. The compiled checker refused the uncast `typecase` ("Function body has type OR(DStore,BStore[\T\])") and accepted it with the branch's result through `cast`, and both paths then chose the `RR64` store for `RR64` (F-229; ways note section 3, `WayANoCast`, `WayACast`, `WayACastSized`). No gated test holds the probes (history before `84aef6a4f`).

Instead: "The factories choose a vector or a plain array by a `typecase` over a witness of their result type. Way A1 would add a branch that returns an `RR64` store through `cast`, as measured in probes outside the library on both paths, not yet in the one library."

**(c) Wrong.** A plain `RR64` factory beside the generic one is way A2, and it was measured. The compiled checker accepted the pair and dispatched to the plain one from generic code. Walk refused the pair at load, with its check of that time (F-229; ways note section 3, `WayASpec`, "at least one pair of parameters must have excluding types"). Walk's present load check (F-27: a generic declaration beside a plain one read on their declared domains) was not run on the pair. By reading it still refuses it by the Return Type Rule (F-229). So A2's cost is a change to walk's load check, or a reading of the Return Type Rule, and the present check is unmeasured on it. That is a cost, not a ruling-out. Nor is the witness `typecase` the only way: the ways note has A1 to A5, including A3 (a factory name per element type), A4 (the loader stamps an `RR64` class, the team's `Unbox.java` direction) and A5 (a special type, as `ZZ32Vector`). Instead: "A2: accepted and dispatched by the compiled checker in the probes; refused by walk's load check of the time; walk's present check by reading still refuses it (Return Type Rule), not run; its cost is walk's check."

**(d) Wrong as worded.** Decision A is the curator's. P-85 holds the array design's questions open with no default, and makes decisions A, B and D return after the switch-over: the preparation is done before it, the work after. So the note may end with the ways, each with its cost and what was measured or only read, and the preparer's recommendation marked as a recommendation. It may not end with "the design that the next rung builds". No rung builds decision A until he decides, and not before the switch-over (P-85).

**What the note may settle and what it may not.**
- May settle, as facts: the ways (A1 to A5) and what each has been shown to do on each path, with the evidence's kind (probe outside the library, under the prelude, or reading); the team's statement of intent (`353818213` via F-317) and its unselected store; P-84's fixed goal (unboxed, `RR64`'s `double[]` first, sizes in types); what is unmeasured (A4 entirely, A2 under F-27's check, A1 in the one library, an element-type witness after F-379); that an unboxed store alone gave no speed in the 2026-09-20 measurement, so decision B carries the speed (ways note section 3).
- May not settle: the choice among A1 to A5, which is the curator's decision A (P-85, no default); anything that P-84 decided (the goal, the sizes in types); decisions B and D; and when the build starts, after the switch-over (P-85).

Sources:
- F-317 and F-229 as quoted: the comment's authorship, the witness, the probes and their limits.
- P-84, P-85, F-27, F-379 (`$T`): the goal and the rejected run-time-only sizes; the open questions with no default and their timing; walk's present load check; `Int` gone.
- `Library/FortressLibrary.fsi:2864-2876`: the comment's actual words.
- `Library/FortressLibrary.fss:2854-2866` (and grep for `__thrower`): the result-type witness and its branches.
- `explorations/reviews/array-design-ways.md` sections 3, 8 and 9: the ways A1 to A5 with their measurements, the team's store and commit message, the comment's authorship.
- The two entries quoted were not enough for (a), (c) or (d). P-84, P-85, F-27 and the ways note were needed.
