<!-- The assessment of the chunk "checker" of the clarity workflow's re-sort mode, by resort.md, "The assessor's part": each settlement with its source, each check that fails with its passage, each place where the plan and the rules differ. At `08c51ab680`, 2026-12-25. Read only: nothing was run. -->

# The assessment of the chunk "checker"

Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`; other paths from the repository's root, reports from `explorations/`.

## In short

| entry | disposition | fails | the main settlement |
|---|---|---|---|
| F-587 | reword | scope, ownership | the opening says "at each level of nesting", which its own body denies for a parenthesised `+` and for a call |
| F-588 | reword | ownership, scope | the opening holds two claims; that the programs import nothing is a limit and must outlive the cut of C3 |
| F-590 | reword | ownership | counts to the report; one condition that no entry holds: a kept tree that names an opened type is checked again |
| F-591 | reword | evidence (narrow) | a line number; the fourth folder is written by the optimizer (F-502), the first three by nothing |
| F-596 | reorganize | present meaning, evidence, consistency, ownership | C4 and C8 were counted before three landed repairs of the checker's speed; "four times" leaves out the gate's own build; no split is needed |
| F-619 | reword | consistency, scope, present meaning | C6 contradicts C3 on a field's type; the tree has a publisher since, at the phase `PUBLISH` |
| F-621 | reword | evidence, consistency | "two" analyzers is too few; "no subtype answer serves the next" is false; the times of C6 do not support C5 |
| F-626 | reword | scope (narrow), consistency | the list of ignored fields leaves out `lifted`, which the code minds by hand; F-657 holds a wrong-code case of the same equality |

All eight go to rewrite. None is `keep`; none stays at `investigate`: each doubtful point was settled by a bounded read. No entry of the chunk names a ledger row, and no row names one of them (`git grep -w`), so `proposals.rewrite` has no work from here.

`remains.md`, the map's section 8 and the checks of 2026-11-24 name none of the eight, as the plan says: searched, none found.

**Who cites them in a live file** (finished reports and landing evidence left out): F-587 from F-604; F-588 from none; F-590 from F-493 and from two lines of `.claude/skills/fortress-repo/references/sources.md` (:2656, :2663), and `tests-running.md:85` of that skill restates its test; F-591 from none; F-596 from none; F-619 from none; F-621 from F-444; F-626 from none.

---

## F-587 · how often the checker checks an operand · reword

**Settlements**

- *C1, C2, C3 against the source:* the report's section 4 has each number (`perf-probes/checker-library-growth/REPORT.md`, :147-168): 3, 5 and 7 checks at the bottom of 2, 4 and 6 levels; nine for the chain; one for the nested `+` in parentheses; two for the function of a nested call at any depth.
- *Does it hold at this commit?* Yes, by reading. `scala_src/typechecker/impls/Operators.scala`, the case of a loose `SJuxt`, checks the operands and then hands a new operator expression around them to `tryCheckExpr`; the case of `SAmbiguousMultifixOpExpr` tries the multifix form and then checks the left-associated one. The one later commit on that file (`9f69d006f9`) changed only how a function before the last element is checked. The kept answers of F-633 make a second check cheaper; they do not remove it. The counts of C3 were not taken again: they stay a measurement at `e95e207f4e`.
- *What the second check means for the work* is F-604's (the second check reads the first's output). F-587 needs no such sentence of its own beyond C1.

**Checks that fail**

- **Scope.** "The compiled checker checks an operand again at each level of nesting around it" is wider than the body: "a nested `+` in parentheses is checked once, and the function of a nested call `g(g(a))` twice at any depth". The opening has to name the forms for which it holds: an operand of nested loose juxtapositions, and of a chain of one operator without parentheses.
- **Scope, second.** "the checks add up and do not multiply" is, in the report, "in the forms that I tried". It is also a second claim in the opening. In the body, beside C4.
- **Ownership.** "with the 8- and 16-bit integer types in the library and without them" was the probe's own question (did the checks explain the library's growth). It changes no decision now.

**Plan and rules.** The plan's fates hold. C3 in a few words: about 1.3 checks for an expression and 1.8 for a reference, at the measured commit. The decision that this size carries: whether to build "an expression is checked once" for speed (`reviews/architecture-debt-2026-12-22/evidence/checker.md`, finding 2): it is a small constant factor over the library. C5's "with counters, one run each" is the report's; "no test checks it" stays.

---

## F-588 · what a component's check reads · reword

**Settlements**

- *Does C1 hold since the store (F-589, climb batch 44)?* Yes, by reading `repository/GraphRepository.java`, `load` and `refreshGraph`: a component's node takes its own entry; its analysis reads the apis on which it rests (`restsOn`). Another component is checked in the midst of a compile only when the code generator asks for its facts (`facts`, `ownFacts`; F-630), not by the check. The report `perf-probes/component-summary/REPORT.md`, section 0, item 2, relies on the same property for `FortressBuiltin` and `FortressLibrary`.
- *C3 against the source:* `reviews/disk-caches-2026-12-22/REPORT.md`, 3.1 (697 programs, 0 verdicts and messages that differ, in four states and with the apis analysed anew) and 2.1 (the trace). The traced program does import an api, `Shapes`; the 697 import nothing.

**Checks that fail**

- **Ownership** (the shape's opening). "..., so its verdict does not depend on which of these the caches hold" is a second claim, and "these" could mean the apis' entries too. The claim belongs in the body, in words such as: with or without the library components' trees and jars, a check gives the same verdict and messages.
- **Scope, if the plan's fate is followed carelessly.** C3 is to shrink to a few words. Its "import nothing" is a condition of the claim, and C4 does not hold it: "Limits: the trace is of one program, and nothing was run against the one library". The limit has to say that the compared programs import nothing, so that the only case with an import is the one traced program; and that all of it was against the compiler's prelude.

**Plan and rules.** C7 (three script names) goes: the report's sections name the scripts. C2's "it is the code generator that reads other components, as facts and class headers (F-630)" stays: without it a reader takes "no order" for the whole compile. C5 stays as the meaning for the work; it names a wrong plan, not a rule of work.

---

## F-590 · a syntax tree read back from the caches · reword

**Settlements**

- *C2 and C3 against their sources:* right. `compile-ladder/rung-loader-first-error-array-witness/SKEPTIC.md`, section 5 (83 units after walk's phases, 52 under the one library); `reviews/disk-caches-2026-12-22/REPORT.md`, 2.2 (418 units); `compile-ladder/rung-store-of-components/SKEPTIC.md`, "My programs", 1; `compile-ladder/climb-batch-44/RECORD.md`, "The review's runs", which repeated the comparison with all three rungs in the tree and gives other counts (717 jars and 443), a reason more to leave the counts to the reports.
- *C5:* `nodes_util/TreeReadBackJUTest` stands and does what the entry says; its trees are those after **walk's** phases. That no gated test covers a tree after the compile's phases is a limit worth its few words: a worker who edits the printer or the code generator reads "Test:" as covering both.
- *A condition that the entry lacks, found in the code.* `GraphRepository.refreshGraph` makes code from the kept tree unless `namesOpenedType(checked)`: "its bound is not in the tree but in the memory of the check (KindEnv), so that code cannot be made from the kept tree". Such a component is checked again. So C3's "the code generator makes the same class files of a tree read back as of one just checked" holds partly because the store does not try it for these trees; the skeptic's list held two such programs (`rung-store-of-components/SKEPTIC.md`, "My programs", 1, and its last section). No entry of FACTS holds this (`namesOpenedType`, "opened type", "kept tree" searched). It is a condition of C3. The decision that it changes: a worker who gives the check a new thing to remember outside the tree has to put it into the tree or make the store check again. I recommend the sentence; the writer sources it from the two places above.

**Checks that fail**

- **Ownership.** "418 units on the prelude (...), 2,825,555 nodes, and 52 units under the one library, 161,217 nodes; ... 83 units, 449,463 nodes" and "1,290 programs ..., 8,661 classes, and the 494 of step 7's list under the one library, 4,607 classes": the report's detail. In the entry, the kinds of tree that were compared: after the compile's phases on both libraries, after walk's phases with grammars, `FortressLibrary` among them.

**Plan and rules.** C4 stays, both halves. F-493's pointer ("where the api's entry is read back from the caches (F-590)") and `tests-running.md:85` keep their sense.

---

## F-591 · cache folders that serve nothing · reword

**Settlements**

- *C2:* right. `compiler/phases/PhaseOrder.java` names `ENVGEN` in no list; in walk's list it is commented out, "Disabled because we are not using them". The reader is `CUWrapper.loadCompiledEnvs`, with the switch off by default. The line number `:41` goes; the class and the field's name find it.
- *C3:* right for today: `ProjectProperties` alone names the two folders. The commits are the report's (`reviews/grammar-parser-reuse-2026-11-30.md`, :12). Its claim of what they held, "the team's caches of syntax trees before and after a grammar's expansion", stays as evidence of the team's intent: P-210's question is what idea each piece carries. `reviews/disk-caches-2026-12-22/REPORT.md`, section 1, has the weaker "planned for the DSL grammars (inferred)"; the later note read the commit that removed `CacheBasedRepository(PRESYNTAX_CACHE_DIR)`, so the entry's stronger words stand.
- *C4:* incomplete. The optimizer itself writes the folder: `compiler/asmbytecodeoptimizer/ByteCodeOptimizer.java`, `writeOutJarFile`, run by `bin/BytecodeOptimize`; F-502 says so. The three scripts read it.

**Checks that fail**

- **Evidence, narrow.** "Four folders of the caches serve nothing" beside F-502's "writes `optimizedbytecode_cache`": the first three are made in each caches folder and stay empty; the fourth is not made until somebody runs the team's optimizer, which no `fortress` command does and which fails on today's classes (F-502). One clause in the body settles it.
- **Line number:** "(`interpreter/env/CUWrapper.java:41`)".

**Plan and rules.** The plan's fates hold. Pointer words for F-502: the optimizer that fails on today's classes.

**For the skill writer:** `.claude/skills/fortress-repo/references/build-and-caches.md:82`, "`environment_cache/`: another cache of walk's." is false: nothing fills it and nothing reads it (F-591, C2).

---

## F-596 · what the checker keeps between checks · reorganize (rewritten in place, no split)

**Settlements**

- *C4 is out of date.* The counts are of `e95e207f4e`. The same page has the program's count with the four patches: 0.41 million in place of 2.86 (`reviews/checker-explained-2026-12-22.md`, 3.2, the last row). The patches landed (`b82bca83f0`; F-586), and then the kept choices (`a753eff0a0`; F-633), which took other programs to a small part of their work (`perf-probes/rational-compile/REPORT.md`, 8.2). The 53.0 million for the apis was never counted again. So "walks 53.0 million nodes ... and 2.86 million" is false as a present statement. What holds is the kind of thing: from an empty caches folder the check of the library's apis comes before the program's and is most of the checker's work; from a filled one the program alone is checked. No number is needed for that, and none is safe.
- *C2's "four times" and C6 leave out one build.* The gate's step 2 runs `library-build.sh` into the tree's own caches (`coordinator/batch-roles/gate.md`, step 2), and `ant compileAll` has emptied those where the sources changed (F-100). So `FortressLibrary` is checked there too, five times in all: that build, the distance stage, the build from nothing, the count stage, the onelibrary track. The entry's "four" was the state before the gate had an incremental build. The number changes with each edit of the gate.
- *C6, the test.* The decision that I looked for: whether to drop a repeated check of the library from the gate. That is a change of the revival's own tools; who makes it reads `gate.md` and `gate-beside.sh`, which name each job, and no worker on the tree decides by it. The subject is not the tree's: by `resort.md` it belongs in a skill, and `gate.md` holds the steps. Removed, with C2's last clause.
- *C7, the test.* "walk runs no checker" is F-7's opening. That `testSystem` runs programs under walk is `tests-running.md`'s. The decision (does a change of the checker need `testSystem`?) is taken from these two. Removed. That `fortress run` compiles nothing is held by F-629 and F-589 ("`fortress run` judges nothing").
- *C8 to C10, the test.* The shares were taken at `e95e207f4e`, one run each, before the landed repairs above, which took the compile of 1,540 programs in one JVM from 647 to 399 s of CPU (`rational-compile/REPORT.md`, 8.2). So each share is out of date. The decision: whether the checker or another part of a compile is to be made faster. PLAN's line "The checker's speed, to his target" takes it from `rational-compile/REPORT.md`, section 8, which is newer and complete; for the count stage a worker times its own runs (`compiler.md`, "The checker's time"; F-240). Removed. Nothing live cites them.
- *C3 is inexact.* "The memos of type questions live in the trait table, which is made anew for each file": within one file's compile the type check, the overloading check (`OverloadingChecker`), the check of abstract methods (`AbstractMethodChecker`), the desugarer and the code generator each make a trait table of their own (`new TraitTable`, five sites). The report says so of the overloading check (section 5). So an answer of the type check does not serve the overloading check of the same file. That changes a decision: where a worker expects a new memo to help.
- *C5* is F-630's own ("Where the store has none for the sources as they stand, the component is checked at once"). In F-596 it is a condition of "a compile checks its own file": a pointer with a few words, not a sentence of its own.
- *"on disk"* is F-589's store; a pointer.

**Checks that fail**

- **Present meaning, evidence:** "A compile of a ten-line program from an empty caches folder walks 53.0 million nodes for the one library's apis and 2.86 million for the program"; "The checker's share of a compile's CPU time: 13 % and 17 % ...".
- **Consistency:** "a gate checks the one library's `FortressLibrary` four times", against `gate.md`, step 2, and F-100.
- **Ownership:** three subjects, as the plan says.

**Plan and rules.** The plan asks for a split. By the test neither the second nor the third subject gets an entry, so there is nothing to split off: F-596 is rewritten in place, with one subject. What it owns after that, and no other entry says: that no small answer outlives the check of one file; that the unit of a check is a whole file, so an edit of one line checks the file again; and that the stages within a file share no memo. The rule by which a memo keeps an answer stays F-235's. The opening today ("keeps its small answers for one file's check, and its result, the file's checked tree, on disk") says two things that share one claim; "small answers" needs its object: answers on types. No test checks it, and the kind of evidence is a reading of the code (report, section 5).

---

## F-619 · which tree of a compile states a component's facts · reword

**Settlements**

- *C1 against F-630 and the code:* right, and now built. `compiler/phases/PhaseOrder.java` has the phase `PUBLISH` after `OVERLOADREWRITE` and before `CODEGEN`; `compiler/FactsPublisher.java` reads the facts "off the tree that its own class files are made from". F-630 says only "After its check a component publishes", so F-619 is the entry that says from which tree.
- *C2:* of its three facts, one is taken today. F-630: "the numeral fold alone asks". The report names the others as later needs: "later which Java method a native operation calls and which fields a value type has" (section 0). The plan's "one example" should be the numeral coercion; that a native operation's helper is needed for its body is in C5.
- *C3 against C6, a contradiction within the entry.* C3: "the field `twice` ... has no type in the tree, an `RR64` after it". C6: a later worker would go wrong "reading a helper's name, **or the types of a value type's fields**, from the entry that `fortress typecheck` leaves, or from an earlier tree". By C3 and by the report (section 1: no type before the check, "and `RR64` after it. So a layout cannot come from that tree", the one before the check), the field's type is right in `typecheck`'s entry. What is not final there: getters, inserted coercions, a native helper's name, and which component's operator a call reaches. The writer splits the clause: a helper's name not from `typecheck`'s entry nor `desugar`'s; a type not from a tree before the check.
- *C4:* right (387 of 450 after the check, 450 after the desugaring), and counted for one component. To the entry, without the count to the unit: about one body in seven of `CompilerBuiltin`.
- *C7:* "by a probe's publisher that is not in the tree" is true and misleads: the tree has a publisher since climb batch 44, made from that probe's (the report's "Where it stands, 2026-12-23").
- *The entry of an early command:* since the store, a tree that a command left early carries `until TYPECHECK` in its name and is never taken for a finished one, and `fortress typecheck` uses a finished tree where there is one (`GraphRepository.treeFingerprint`, `load`; F-589). So "the entry that `fortress typecheck` leaves" is the unfinished one. F-589 holds this; a pointer if the writer needs it.

**Checks that fail**

- **Consistency:** C6 against C3, above.
- **Scope, present meaning:** "Such a fact is what a numeral coercion does, which Java method a native operation calls, or which fields a value type has", read beside "each fact that another component's class files take from a component", says that class files take all three today. And the entry nowhere says where the tree does it now, so a reader who has to publish a new kind of fact is told which tree is right and not that `FactsPublisher` already stands at it.

**Plan and rules.** The plan's fates hold but for C6, which is corrected. The meaning for the work, from the report and F-630: a new kind of fact is read off in `FactsPublisher`, at the phase `PUBLISH`, and not at an earlier phase. C8's commit, patches and paths are the report's; "observed in runs on `CompilerBuiltin`, and for the field on one small program; no test" stays.

---

## F-621 · the cost of a comparison by the overloading oracle · reword

**Settlements**

- *C1, "makes two new type analyzers", is too few.* `types/TypeSchemaAnalyzer.scala`: `subtypeEDGeneric` extends the analyzer twice; then `normalizeED` of each side goes through `reduceED`, which extends it again, once or twice for each; then `subEDsolution` extends it for each side that has static parameters. So a generic pair makes several, at least four by this reading. The report gives no count ("which makes new analyzers for each comparison"). The entry should give none: new analyzers.
- *C2, "so no subtype answer of one such comparison serves the next", is false.* A new analyzer has empty memos of its own, but shares the trait table, and the table hands each analyzer the subtype answers that read no static parameter (`TypeAnalyzer.pSub`, `traits.groundAnswer`; F-65). What does not carry over is each answer that read a static parameter of the pair.
- *C3 and C4 against F-586.* F-586's limit says "two generic declarations are still compared each time, since their static parameters get fresh names". The two agree, with their scopes said: the renaming happens inside `subtypeEDGeneric`, after `answered` has looked up the pair by its own names, so a pair's own answer is kept; and since it read static parameters it is kept in that scope's analyzer alone (`TypeAnalyzer.kept`). What the fresh names defeat are the memos below it (the source: "no memo below ever answers for them", `perf-probes/checker-library-growth/REPORT.md`, section 7). So C4's "at its first comparison" is "at its first comparison in a scope".
- *C5 is not what the runs of C6 show.* The history shows how it came: the first text warned against the oracle for **plain** declarations, with these times as its evidence. Climb batch 43 made plain pairs cheap, and the gather turned the choice to **generic** declarations and left the times. The report: in the slow form every pair went through the oracle; in the fast form "Plain domains are compared by `isSubtype`", and generic pairs still went through the oracle. So the 781 s are the cost of plain pairs in a checker that is gone, and the 242 s are a run that does what C5 calls wrong, at no cost that one run shows. The landed code does the same: `STypesUtil.reachedOverloadings`, `atOrBelow`, asks the oracle where either side has static parameters. What keeps it cheap there, by the report and the code's comment: most calls are decided before any comparison, and each pair is compared once (and since F-633 the result is kept for alike calls).
- *C8, "the runs of the two prototypes at `8d28c2eb3a`":* goes with C6.

**Checks that fail**

- **Evidence:** "makes two new type analyzers"; "so no subtype answer of one such comparison serves the next"; and "The choice a later worker would get wrong: comparing generic declarations by the oracle on such a path", supported by C6's times, which measured plain pairs.
- **Consistency:** C5 against the landed `reachedOverloadings`, and against F-444, whose sentence is the old one: "The choice a later worker would get wrong: comparing plain declarations by `OverloadingOracle.lteq` on arrow types in this function, which every call reaches (F-621, what the oracle costs)".
- **Line numbers:** "`scala_src/types/TypeSchemaAnalyzer.scala:148-159`".

**Plan and rules.** "C1 to C5 stay" does not hold for C1's count, C2's last clause and C5's wording. C6 and C7 go whole: the decision that I looked for is whether to compare by the oracle in a new place that every call reaches; for plain pairs C1 and C2 answer it (no new analyzer), and for generic ones the times say nothing. What the entry can say for the work, from the report and the code: on a path that every call takes, leave out first the pairs that need no comparison, as `reachedOverloadings` does, since a generic pair costs new analyzers in each scope. That it is an inference from the code, and no run has measured it alone, is said with it. The opening then: the comparison of two declarations by `OverloadingOracle.lteq` makes new type analyzers only where one of them has static parameters.

**Outside the chunk, for the applier or the coordinator:** F-444's sentence quoted above warns against what F-621 shows to be cheap since climb batch 43; F-586's limit "are still compared each time" would be clearer as "the steps of comparing two generic declarations are answered by no memo". Neither is written here.

---

## F-626 · the equality of syntax-tree nodes · reword

**Settlements**

- *C1, C2 against the generated classes:* `nodes/VarRef.java`, `FloatLiteralExpr.java`, `APIName.java`, `StaticParam.java`, `ExprInfo.java`, `SpanInfo.java`, `equals`: right for position, parentheses and type. `ProjectFortress/astgen/Fortress.ast` marks more fields: `lifted` of a static parameter and of a static argument (whether it is the declaring trait's), and the written text of a float literal and of an api's name.
- *Does the rest of the list change a decision?* `lifted` does: types are nodes, and the checker's memos are keyed by them. `TypeSchemaAnalyzer.syntacticEqGeneric` compares `isLifted` by hand under the comment "A static param's equality does not read whether it is lifted from the declaring trait". A worker who compares or remembers types by node equality would not see it. The two texts change none that I could name.
- *C3:* right. `CoercionOracle.numberConversions` is a set over an `IdentityHashMap`.
- *C4:* right: `reviews/evidence/node-equality/NodeEq.java` stands, with its output in its header.
- *F-657, outside the chunk, is the same equality in the code generator,* with an observed wrong class and a gated test (`compiler_tests/EqualTextClosuresCompiled`). No merge: F-626 owns the equality, F-657 what the code generator keeps by it.

**Checks that fail**

- **Scope, narrow:** "leave out the source position, the parentheses and an expression's type" reads as the whole list and is not.
- **Consistency:** the entry does not point to F-657, which shows the consequence that C3 states. A pointer, with a few words: a closure that got another's static parameters.

**Plan and rules.** "Stays as it is" was open; `keep` needs every check to pass, and these two do not. The change is small: one more field in C2 and one pointer. Nothing is cut: C4 and C5 are the evidence and the section.
