<!-- The writer's proposals for the clarity workflow's chunk "checker", 2026-12-25: for each of the eight entries, its meaning, where each claim of its old text stands by the numbers of plan.md, the source of what changed, what was added, and the words that climb batch 46 makes false; each entry's whole new line is in clean.txt. -->

# Proposals for the chunk "checker"

All eight entries are rewritten in place. The plan asked for a split of F-596; its section says why there is none. No merge, removal, row or repoint, so there is no `proposals.rewrite`, `proposals.add`, `repoint.md` or `splits/`. Each new entry stands whole in `clean.txt`, at the line given, and in `proposals.apply` with its note; it is not copied here a third time. Nothing was run: each settlement is a read of the code, a test or a report.

"Report" below is the report that the entry names. Where I give no source for a sentence, it is the old claim in other words.

## F-587 (clean.txt line 1)

- **Meaning:** the opening is narrower. It names the two forms for which it holds, since its own body denies it for a `+` in parentheses and for a call. "Add up and do not multiply" is bounded to the forms tried (report, section 4: "in the forms that I tried").
- **Claims:** C1 split between the opening and the body. C2 kept. C3 as two rounded averages of the measured commit. C4 to C6 kept.
- **Removed:** from C3, that the averages are the same with and without the small integer types. The task looked for: making the checker faster by checking each expression once. The size of the factor decides it; the comparison answered the probe's own question.
- **Added:** "a small constant factor" (report: "It is a constant factor on the causes"), which says what the averages mean for that decision.
- **Fix round:** a level is one enclosing juxtaposition (report: "3, 5 and 7 times at the bottom of 2, 4 and 6 levels"; `programs/NestedChecks.fss`). "Add up and do not multiply" became "grow at most in step with its depth, and do not multiply from level to level", from the counts of the same section: k+1, one for each level, once, twice. The untried tight juxtaposition is any other than a call of one function on one argument, the only one in the program.

## F-588 (clean.txt line 2)

- **Meaning:** unchanged.
- **Fix round:** the verdict is the standing claim, and the messages are what the compared programs got (report, section 3.1, its table), since F-630 holds a case in which another component's messages come out. That components need no order now stands before the limits, marked as read in the code (`GraphRepository.factsOf`, its comment: "A check reads apis alone, so this ends whatever components use each other").
- **Claims:** C1: what the check reads is the opening; the verdict is the body's first sentence, with "these" spelled out. C2 kept. C3 as the evidence, with "import nothing" as a limit. C4 to C6 and C8 kept.
- **Removed:** from C3, the exact count, how the programs were chosen, and `global.map`; C7, the scripts. The task looked for: planning an order of compiles, or trusting a check over caches that lack something. The limits decide both, and the report's sections name the scripts.

## F-590 (clean.txt line 3)

- **Meaning:** unchanged but for one added condition.
- **Claims:** C1 is the opening. C2 as the kinds of tree compared. C3 as the two libraries and the kept answers. C4 and C5 kept. C6: the skeptic's section 5 in place of the rung report's, since it checks the same finding over more units.
- **Removed:** the counts of units, nodes, programs and classes. The task looked for: blaming the caches for a difference, and changing the printer. What kinds of tree were compared decides both.
- **Added:**
  - A tree that names an opened type is checked again (`GraphRepository.namesOpenedType` and its comment). It is a condition of C3, and whoever gives the check something new to remember needs it. The sentence "So something new ..." is inferred from that code.
  - No gated test compares a tree after the compile's phases with the one read back. Without it, "Tests:" reads as covering both kinds. `ComponentStoreJUTest.testAnEditThatWasTypecheckedFirstIsCompiled` deletes a jar and compiles again, and looks only for a text in the new jar.
- **Fix round:**
  - The opened type is bounded to a type (`namesOpenedType` looks at `VarType` alone; `rung-store-of-components/SKEPTIC.md`, "What stays": "It does not look for opened sizes"), with F-251 for the term.
  - The kept answers: "kept answers put one node into several places of a checked tree" (`climb-batch-44/RECORD.md`, "The review's runs").
  - Test added: `ComponentFactsJUTest.testTheCheckOfAnAskedComponentServesItsCompileAndChangesNoOther`, its assertion "the same where the tree names an opened type".

## F-591 (clean.txt line 4)

- **Meaning:** unchanged. One addition: the fourth folder is written by the optimizer (`ByteCodeOptimizer.java`; F-502), so it is not empty in the same way as the others.
- **Fix round:** the optimizer "failed on the one class that it was run on", as F-502 says, and no more. The reader of `environment_cache` is `SimpleClassLoader` (its `getTheBytes`), which `CUWrapper` calls where the property is on. `check.md` proposed "is called only with the property". I wrote "walk calls its reader ... only with the property", since `TopLevelEnvGenJUTest` and `TopLevelEnvBenchmark` call it without; `build.xml` excludes the test from the misc track.
- **Claims:** C1 to C7 kept. C6 split by its evidence.
- **Removed:** the line number and the two commits. `reviews/grammar-parser-reuse-2026-11-30.md` holds the commits, and the entry names it.

## F-596 (clean.txt line 5)

- **Meaning:** one correction. The trait table is not made once for each file but once for each stage of its compile that asks about types: `new TraitTable` stands in `StaticChecker`, `OverloadingChecker`, `AbstractMethodChecker`, `Desugarer` and `CodeGenerationPhase`. The report's section 5 says it of the overloading check.
- **No split.** The plan's second and third subject fail the test, so there is no new entry to split off.
  - *How often a gate checks the library* (C2's last clause, C6). The decision looked for: dropping a repeated check from the gate. That changes the revival's own tools, and `coordinator/batch-roles/gate.md` names each step. The number was also wrong, since the gate's step 2 builds the library too.
  - *The checker's share of a compile* (C8 to C10). The decision looked for: whether to make the checker or another part faster. The shares were taken before two repairs of the checker's speed (F-586, F-633). PLAN's item takes that decision from `perf-probes/rational-compile/REPORT.md`, section 8.
  - No live file cites the entry for either.
- **Claims:** C1: the memos are the opening, the kept tree is the next sentence. C2 without the gate. C3 as corrected. C4: that a whole file is checked again is kept; the counts became "most of the checker's work", at the measured commit. C5 as a pointer to F-630. C7 removed: that walk checks no types is F-7's, and that `fortress run` judges nothing is F-589's. C11 kept.
- **Added:** an edit of an api has each file checked again that depends on it (report, section 6). "So a new memo helps only within one of these stages" is inferred from the five tables; it changes where a worker looks for a gain.
- **Fix round:** which answer lies where, by `scala_src/types/TypeAnalyzer.scala`: `groundAnswer` and `pSubMemo`, `pExcMemo` for subtype and exclusion answers; `kept` and `answered`; `reduceMemo` and the `normalize...Memo` maps, which are fields of the analyzer and have no counterpart in the trait table.

## F-619 (clean.txt line 6)

- **Meaning:** two corrections. The old warning contradicted the entry's own body: a field's type is right in the tree after the check (report, section 1), so only a tree before the check is wrong for it. And class files take one kind of fact today, not three (F-630; `FactsPublisher`'s header: "Today it publishes one kind of fact"); the other two are for the design's later readers (report, sections 0 and 3).
- **Fix round:** the opening has the old verb "take" again. The Java method of a native operation is no new kind of fact ("nothing new: a native operation is a body `(java ...)`"), and a value type's fields are one ("a new kind of key, `type NAME`"; both report, section 3). That section has more readers, so the entry says "Among". The 63 bodies are lost for both reasons, the getter and the coercion, out of the 450 that can be published (section 1).
- **Claims:** C1 is the opening. C2 as corrected. C3 to C5 kept, by the trees in their order. C6 as corrected. C7: the limits kept; the probe's publisher is no longer "not in the tree", since the tree's was made from it. C8 as the kind of evidence. C9 with section 0 too.
- **Removed:** the count to the unit and the example of a helper's name. The task looked for: publishing a new kind of fact. Which tree has it decides.
- **Added:** the phase PUBLISH and `FactsPublisher` (read in `PhaseOrder.java`), so that the reader finds the place; that the tree does not say which component's operator a call reaches (report, section 1).
- **Words that climb batch 46 makes false** (read in the diff of `origin/wip/46-m-hand`, not landed): there the checker chooses a native operation's helper and writes it into the tree, as a node `NativeOperation` with its `helper`. So these want a new look after its landing: "Until the phase OVERLOADREWRITE, a call of a native operation names an import's alias ..." and, in the warning, "reading a native helper's name from the tree that `fortress typecheck` or `fortress desugar` leaves". A Java method that an `import java` names may still stand as an alias until then; I did not settle that.

## F-621 (clean.txt line 7)

- **Meaning:** three corrections, each read in `TypeSchemaAnalyzer.scala` and `STypesUtil.scala`.
  - "Two" analyzers is too few: `subtypeEDGeneric` extends twice, and `normalizeED` and `subEDsolution` extend again. The entry gives no count.
  - "No subtype answer serves the next" is false: those that read no static parameter are shared through the trait table (F-65).
  - The warning was against asking the oracle about generic declarations at all, which the landed `reachedOverloadings` does. It is now against asking where the answer is not needed.
- **Claims:** C1 is the opening, but for its count. C2 as corrected, without lines. C3 kept, with its scope. C4 kept, "in a scope" added. C5 as corrected. C8 and C9 kept.
- **Removed:** C6 and C7, the prototypes' times and their limits. The decision looked for: whether to compare by the oracle on a new path that every call takes. The slow prototype's cost was that of plain pairs, which are cheap since; the times say nothing of generic ones.
- **Added:** how `reachedOverloadings` avoids comparisons (the report's paragraph on cost; the code's comment), and that no run has measured the generic pairs alone in the code that runs for every call.
- **Fix round:**
  - In the overloading check the generic pairs were measured: "27 for the 5,394 questions about two generic declarations", of 120.5 million nodes (`perf-probes/checker-library-growth/REPORT.md`, section 7), and 27 of 130 in F-586. The entry says "about a fifth". It says "questions", since the count is not of `lteq` alone.
  - The `where` clause left the body. `lteq` compares what `makeDomainWithSelfFromArrow` gives, which carries over the static parameters and no `where` clause, so the clause decides nothing there.
  - "Path" became "checker code that runs for every call", and "the other declarations" became "the declarations that the checker did not choose" (`reachedOverloadings`, its comment "The common call").

## F-626 (clean.txt line 8)

- **Meaning:** unchanged, but the list of ignored fields no longer reads as complete.
- **Claims:** C1 to C5 kept.
- **Fix round:** `syntacticEqGeneric` compares the mark of the static parameters alone (`s_sp.map(_.isLifted) == t_sp.map(_.isLifted)`), and the entry now says so.
- **Added:** `lifted`, and that `syntacticEqGeneric` compares it by itself for the static parameters (`TypeSchemaAnalyzer.scala`; `Fortress.ast`), for whoever compares types by node equality; the pointer to F-657, an observed case of C3. Not named, since I found no decision: the written text of a float literal and of an api's name, which are marked too.

## Outside the chunk, for the coordinator

Neither is written here, since both entries are another chunk's or none's.

- F-444, "The choice a later worker would get wrong: comparing plain declarations by `OverloadingOracle.lteq` on arrow types in this function, which every call reaches (F-621, what the oracle costs)": F-621 shows plain pairs to be cheap. The pair that costs is one with a generic declaration.
- F-586, "two generic declarations are still compared each time": the pair's own answer is kept in its scope; it is the steps below it that no memo answers.

## For a worker to run

Nothing. No entry shows a defect without a row.

## Questions for the curator

None.
