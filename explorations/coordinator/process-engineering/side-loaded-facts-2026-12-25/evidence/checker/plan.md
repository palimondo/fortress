<!-- The plan of the chunk "checker" (8 entries of FACTS) of the clarity workflow's re-sort mode (tools/record-clarity/resort.md): entries that came in from probes and reviews since 2026-12-04 and that no record landing has rewritten. By the coordinator's clone, 2026-12-25, at `08c51ab680`; review-queue item 724. -->

# The plan of the chunk "checker": the compiled checker, the caches and the syntax tree

**Why this run.** The curator wants these entries put through the same process as the batches' entries, "so that they don't contain what they do not need to contain. They point to reports where they need to". They "mustn't contain things that go easily out of date. They must be evergreen." So the processor, the boot time, the load, the JDK's build, flags, counts to the unit and line numbers stand in the report that the entry names, and the entry keeps the claim, its limits, and one size of an effect where a decision turns on it. A measurement stays as the measurement of the commit that it was taken at.

**The map does not know these entries.** The sorting map of 2026-12-02, its `map.json`, its section 8, `evidence/remains.md` and the checks of 2026-11-24 were made before them, so nothing there names one. This plan stands in their place: the dispositions, the owners and the fates below are the clone's, by one reading of the entries, and no source was opened for them. Where a rule of `resort.md` or a source says otherwise, the rule and the source hold, and `proposals.md` says so.

**Facts of the JVM or the JDK alone.** Whether they belong in FACTS is a question of the curator's that he has not answered (review-queue item 724). Until then none is removed for that reason: the test of `resort.md` decides, as for every other entry.

## Receivers and givers outside the chunk

None. The five chunks of this run, `step`, `bench`, `jvm`, `checker` and `runtime`, run side by side, and no claim crosses from one into another by this plan. Pointers between them stay as they stand at the base.

## The entries

- F-587: rewritten in place. Subject: how often the checker checks an operand.
- F-588: rewritten in place. Subject: what a component's check reads.
- F-590: rewritten in place. Subject: a syntax tree read back from the caches.
- F-591: rewritten in place. Subject: cache folders that serve nothing.
- F-596: split. Subject: what the checker keeps between checks.
- F-619: rewritten in place. Subject: which tree of a compile states a component's facts.
- F-621: rewritten in place. Subject: the cost of a comparison by the overloading oracle.
- F-626: rewritten in place, or stays as it is. Subject: the equality of syntax-tree nodes.

### F-587
- The plan's line: F-587 · rewritten in place: "how often the checker checks an operand".
- Fates: C1, C2 and C4 stay; C3 in a few words. F-604 points here.
- Its claims, word for word (C1 is the opening):

~~~
C1. The compiled checker checks an operand again at each level of nesting around it, and the checks add up and do not multiply.
C2. In nested loose juxtapositions of numbers, `a (a (a a))`, the operand at level k is checked k+1 times, and a chain of nine `+` without parentheses checks its innermost sum nine times; a nested `+` in parentheses is checked once, and the function of a nested call `g(g(a))` twice at any depth.
C3. Over `FortressLibrary`'s component an expression is checked 1.32 times on average and a reference to a function or an operator 1.76 times, with the 8- and 16-bit integer types in the library and without them.
C4. Not tried: a tight juxtaposition of functions, subscripts, reductions and function expressions.
C5. Measured on `e95e207f4e`'s checker with counters, one run each; no test checks it.
C6. Detail: `perf-probes/checker-library-growth/REPORT.md`, "4. The checks of each expression".
~~~

### F-588
- The plan's line: F-588 · rewritten in place: "what a component's check reads".
- Fates: C1, C2, C4 and C5 stay; C3 and C7 as evidence in a few words.
- Its claims, word for word (C1 is the opening):

~~~
C1. The compiled check of a component reads the apis' entries of the caches alone, no other component's tree and no jar, so its verdict does not depend on which of these the caches hold.
C2. So components that use each other, as the one library's `FortressBuiltin` and `FortressLibrary` do, need no order to be checked in; it is the code generator that reads other components, as facts and class headers (F-630).
C3. Observed at `e95e207f4e`, against the compiler's prelude: a traced `fortress typecheck` of a program read only `.tfi` files of `analyzed_cache` and the linker's `global.map`; and 697 programs of `compiler_tests/`, those that export `Executable`, import nothing and are no `XXX` test, got the same verdicts and messages from caches as the library order leaves them, without the library components' trees, without its jars, without both, and with the apis analysed in the same JVM.
C4. Limits: the trace is of one program, and nothing was run against the one library.
C5. The choice a later worker would get wrong: planning an order of compiles so that one component's check finds another's results.
C6. No test.
C7. Evidence: `reviews/disk-caches-2026-12-22/scripts/e0-trace.sh`, `e2-states.sh` and `e3-freshapis.sh`.
C8. Detail: `reviews/disk-caches-2026-12-22/REPORT.md`, "2.1 Who writes and who reads" and "3.1 The class files".
~~~

### F-590
- The plan's line: F-590 · rewritten in place: "a syntax tree read back from the caches".
- Fates: C1, C4 and C5 stay; the counts of C2 and C3 are the report's. F-493 points here, and the sources of the worker skill cite it.
- Its claims, word for word (C1 is the opening):

~~~
C1. A syntax tree read back from the caches is the tree that was written, field by field.
C2. Compared by reflection, leaving out each node's random number, `uid`, and fields that keep a hash: after the compile's phases, 418 units on the prelude (its five components, the apis that they and the programs use, and programs of `compiler_tests/`), 2,825,555 nodes, and 52 units under the one library, 161,217 nodes; after walk's phases, 83 units, 449,463 nodes, the grammars' tests, their apis and the programs that use them, and the components `FortressLibrary`, `List`, `Map`, `Set` and `Stream`; no field differs.
C3. The code generator makes the same class files of a tree read back as of one just checked: 1,290 programs of `compiler_tests/`, `library_tests/` and `other_compiler_tests/` against the prelude, 8,661 classes, and the 494 of step 7's list under the one library, 4,607 classes, none differs (`compile-ladder/rung-store-of-components/SKEPTIC.md`, "My programs", 1), and none with the checker's kept answers (F-633) in the tree (`compile-ladder/climb-batch-44/RECORD.md`, "The review's runs").
C4. The choice a later worker would get wrong: blaming the entries' text form for a difference between a first compile and a later one; and testing the round trip on a tree out of a filled caches folder, which was read back already and shows no more what it lost.
C5. Test: `nodes_util/TreeReadBackJUTest`, over `syntax_abstraction_tests/For.fsi` and each api that it depends on.
C6. Detail: `compile-ladder/rung-loader-first-error-array-witness/REPORT.md`, "5. A grammar's cached parentheses (R-1468)", and its `SKEPTIC.md`, "5. A grammar's cached parentheses"; `reviews/disk-caches-2026-12-22/REPORT.md`, "2.2 Names and contents".
~~~

### F-591
- The plan's line: F-591 · rewritten in place: "cache folders that serve nothing".
- Fates: Every claim stays; the line number and the commits of C2 and C3 go.
- Its claims, word for word (C1 is the opening):

~~~
C1. Four folders of the caches serve nothing, `environment_cache`, `presyntax_cache`, `syntax_cache` and `optimizedbytecode_cache`.
C2. `environment_cache` was for walk's compiled name tables: the phase that fills it, `ENVGEN`, is in no phase list, and its reader is behind the property `fortress.test.compiled.environments`, off by default (`interpreter/env/CUWrapper.java:41`).
C3. `presyntax_cache` and `syntax_cache` were the team's caches of syntax trees before and after a grammar's expansion (`1a3411016f`, `def9dbdd18`, 2008; read in the history); only `ProjectProperties`, which makes them, names them now.
C4. `optimizedbytecode_cache` was for the team's bytecode optimizer (F-502), and the scripts `bin/runOpt`, `bin/debugOpt` and `bin/runOptCollect` name it.
C5. The choice a later worker would get wrong: looking for what fills the folders, or deleting them as dead before the idea that each served is studied (P-210).
C6. Read in the code; in the runs at `e95e207f4e` the first three were empty and the fourth was not made.
C7. Detail: `reviews/disk-caches-2026-12-22/REPORT.md`, "1. What is in the folder, who made it, and why". For the two caches of syntax trees, `reviews/grammar-parser-reuse-2026-11-30.md`.
~~~

### F-596
- The plan's line: F-596 · split: "what the checker keeps between checks".
- Fates: C1 to C3 and C5 stay. C4: the numbers once. C6 and C7 count how often a gate checks the library: a second subject, which changes with the gate; test it for a decision, and give it an entry only if one turns on it. C8 to C10, the checker's share of a compile's time, are a third subject: the same test.
- Its claims, word for word (C1 is the opening):

~~~
C1. The compiled checker keeps its small answers for one file's check, and its result, the file's checked tree, on disk.
C2. So a compile checks its own file and, where the store has no result for them, the apis that it reads and the components whose facts it needs, and a gate checks the one library's `FortressLibrary` four times.
C3. The memos of type questions live in the trait table, which is made anew for each file, and in the analyzer of each scope.
C4. A compile of a ten-line program from an empty caches folder walks 53.0 million nodes for the one library's apis and 2.86 million for the program, from a filled folder the 2.86 alone; an edit of one line checks its whole file again.
C5. A component whose facts another's compile reads (F-630) is checked in the midst of it where the store has none.
C6. The four checks of a gate, each from an empty folder on the same sources, are the count stage, the distance stage, the onelibrary track and the build of both libraries from nothing (`coordinator/tools/library-build.sh --from-nothing`); step 7 finds the library in its copy of the tree's caches (`coordinator/tools/suite-compiled/run.sh`, `one_library`).
C7. `fortress run` and walk run no checker, so `testSystem` and `testSpecData` do not.
C8. The checker's share of a compile's CPU time: 13 % and 17 % for the ten-line program on the prelude and on the one library, 32 % over 39 programs of step 7's list in one JVM, 17 % for `CompilerBuiltin`, 37 % for `FortressBuiltin` against the one library; of the count stage, about 96 %.
C9. Limits: one run each beside a running batch, so the shares are rough; the share in a compile of `FortressLibrary` is not measured.
C10. Measured on `e95e207f4e`; no test checks it.
C11. Detail: `reviews/checker-explained-2026-12-22.md`, "5. What is remembered, and for how long" and "6. Each kind of run".
~~~

### F-619
- The plan's line: F-619 · rewritten in place: "which tree of a compile states a component's facts".
- Fates: C1, C3 to C5 stay; C2 with one example. Check each claim against F-630, which describes the published facts as built since.
- Its claims, word for word (C1 is the opening):

~~~
C1. Of the trees that a compile makes, only the last, the one that the code generator is handed, states each fact that another component's class files take from a component.
C2. Such a fact is what a numeral coercion does, which Java method a native operation calls, or which fields a value type has.
C3. The check writes the types: before it, a coercion's body names no type for the numeral's numbers, and the field `twice` of `value object U(x: RR64) twice = x + x end` has no type in the tree, an `RR64` after it.
C4. The phase DESUGAR gives 63 of the 450 bodies of the prelude's `CompilerBuiltin` that can be written down their final form, since a getter is no method and an inserted coercion is a node of its own before it.
C5. Only after OVERLOADREWRITE does a call of a native operation name its helper's class, method and descriptor, as `simpleUnsignedIntArith.toLong "(I)J"`, in place of the import's alias, `jUnsignedIntToLong`.
C6. The choice a later worker would get wrong: reading a helper's name, or the types of a value type's fields, from the entry that `fortress typecheck` leaves, or from an earlier tree.
C7. Limits: counted for `CompilerBuiltin`, by a probe's publisher that is not in the tree and names no library type or function; no test checks it.
C8. Evidence: observed in runs at `386ad87512`'s code with the probe's patches, `perf-probes/component-summary/tools/phases.sh`, and for the field, `programs/Lay.fss` beside it, in the entries that `fortress grammar` and `fortress typecheck` write on the unchanged tree.
C9. Detail: `perf-probes/component-summary/REPORT.md`, "1. The tree".
~~~

### F-621
- The plan's line: F-621 · rewritten in place: "the cost of a comparison by the overloading oracle".
- Fates: C1 to C5 stay; the prototype's times of C6 and C7 only as far as C5 needs them. F-444 points here.
- Its claims, word for word (C1 is the opening):

~~~
C1. A comparison of two declarations by `OverloadingOracle.lteq` makes two new type analyzers with empty memos where either declaration has static parameters, and none where neither has.
C2. `TypeSchemaAnalyzer.subtypeEDInner` answers two domains without static parameters and without a `where` clause by `ta.lteq`, in the comparison's own analyzer; any other pair extends the analyzer by each side's static parameters (`subtypeEDGeneric`; `scala_src/types/TypeSchemaAnalyzer.scala:148-159`), so no subtype answer of one such comparison serves the next.
C3. A pair's answer is remembered by `TypeAnalyzer.answered` (F-586).
C4. So on a path that every call takes, the oracle costs plain declarations a memo's lookup or one subtype question, and a pair with a generic declaration two analyzers at its first comparison.
C5. The choice a later worker would get wrong: comparing generic declarations by the oracle on such a path.
C6. Before plain domains were answered so, a prototype that compared every pair of a call's declarations by the oracle checked and compiled `FortressLibrary` in 781 s, and with plain domains compared by `isSubtype` in 242 s, where the base took 295 s.
C7. Limits: those are one run each in a JVM of 768 MB, beside other work, the first beside a heavier load, without the patches of F-586, so they show that the first form was wrong and no gain of the second.
C8. Evidence: read in the code; the runs of the two prototypes at `8d28c2eb3a`.
C9. Detail: `perf-probes/dispatch-functional-methods/REPORT.md`, "1. The design", its paragraph on the cost in the checker; the plain pair, `compile-ladder/rung-checker-answers-asked-once/REPORT.md`, "1. What changed and why".
~~~

### F-626
- The plan's line: F-626 · rewritten in place, or stays as it is: "the equality of syntax-tree nodes".
- Fates: Every claim stays.
- Its claims, word for word (C1 is the opening):

~~~
C1. Two nodes of the syntax tree with the same content are equal, wherever they stand in the source.
C2. `equals` and `hashCode` of the generated node classes leave out the source position, the parentheses and an expression's type (`ProjectFortress/astgen/Fortress.ast`, `ignoreForEquals`).
C3. So a hash map or a set keyed by a node takes two like nodes of different places for one, and a map that must tell them apart is keyed by identity, as `numberConversions` in `scala_src/typechecker/CoercionOracle.scala` is.
C4. Evidence: observed for a variable reference at two places, `reviews/evidence/node-equality/NodeEq.java`; for the other nodes, read in the code.
C5. Detail: `reviews/unused-files-harvest-2026-12-23.md`, section 2, item 11.
~~~

