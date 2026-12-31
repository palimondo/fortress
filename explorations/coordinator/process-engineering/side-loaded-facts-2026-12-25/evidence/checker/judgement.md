<!-- The judge's verdict on each of the eight entries of the clarity workflow's chunk "checker" (re-sort mode), 2026-12-25, after the second cold read, with the source checked; the scratch run of the final files; the chunk's measures; and the lines for the coordinator. 8 apply, 0 hold. -->

# Chunk "checker": judgement

Base: `main` at `617b7d1891`. The chunks `bench` and `jvm` landed there while I judged. The eight entries of this chunk are unchanged since `08c51ab680`, the plan's base. The blocks of `proposals.apply` and the lines of `clean.txt` are the same text.

**Verdicts: 8 apply, 0 hold.** I read each point that `check.md` named as a fidelity failure in the final text and at its source, as if the wording had no source yet: all are closed. One sentence of F-596 is a little wider than the code, and no wider than the report and F-65; it is named below. The entries stand alone: no merge, split, removal of an entry, row or repoint. `final.apply` is every block of `proposals.apply`, in its order. So there is no `final.rewrite`, `final.add`, `final-splits/` or `final-repoint.md`. `queue.md` holds no item. `concepts.md` gains one row from the second cold read.

Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`.

## Each entry

- **F-587: apply.** The opening names the two forms for which it holds, and "do not multiply" is bounded to the forms tried, as the report has it. "Inside k of them ... k+1 times" is the report's 3, 5 and 7 at 2, 4 and 6 levels. The only call in the program is of one function on one argument, so "any tight juxtaposition other than such a call" is right. The size of the factor stays: it decides whether to check each expression once. Checked: `checker-library-growth/REPORT.md`, section 4; `programs/NestedChecks.fss`.
- **F-588: apply.** The verdict is the standing claim, and the equal messages are what the compared programs got. That the compared programs import nothing is a limit now. That components need no order is marked as read in the code: the comment of `factsOf` says "A check reads apis alone, so this ends whatever components use each other", which answers the second reader's doubt. Checked: `GraphRepository.factsOf`, `ownFacts`; `disk-caches-2026-12-22/REPORT.md`, 2.1 and 3.1; F-630.
- **F-590: apply.** The added condition is in the code: a kept tree that names an opened type is not used, and an opened size is not looked for. `ComponentFactsJUTest` compares `FactsCell`'s code from its source and after a check for its facts, "the same where the tree names an opened type". `TreeReadBackJUTest` reads trees of walk's phases alone, so the limit on the compile's phases is right. Climb batch 44's run had the kept answers in the tree, on both libraries. The sentence "So something new ..." follows from the code, and a worker who gives the check something to remember needs it. Checked: `GraphRepository.namesOpenedType`, `refreshGraph`; both tests; `rung-store-of-components/SKEPTIC.md`, "My programs", 1, and "What stays"; `climb-batch-44/RECORD.md`, "The review's runs"; `rung-loader-first-error-array-witness/SKEPTIC.md`, section 5.
- **F-591: apply.** The optimizer "failed on the one class that it was run on" is F-502's. `SimpleClassLoader.loadEnvironment` is what reads `environment_cache`, and `CUWrapper` calls it only where the switch is on. Walk uses the same class for closures too (`ClosureMaker`), but no call there reads the folder. The optimizer's tests, which would run it, are off in `default_repository/configuration` (F-185). Checked: `PhaseOrder.java`, `ProjectProperties.java`, `CUWrapper.java`, `ByteCodeOptimizer.java`, the scripts of `bin/`, `grammar-parser-reuse-2026-11-30.md`; both caches folders here, where the first three are empty and the fourth is not there.
- **F-596: apply.** The old text is wrong today in two places, the four checks in a gate and the trait table made once for each file, and its node counts are from before two landed repairs. Five classes make a trait table, so "helps only within one of these stages" holds. No split: how often a gate checks the library, and the checker's share of a compile, change no decision that `gate.md` and PLAN's item on the checker's speed do not already carry. **The one sentence that is a little too wide:** "a subtype or exclusion answer ... lies in the trait table where it read no static parameter in scope". `TraitTable.ground` shares such an answer only where it is a plain yes or no, and an answer that is a condition on inference variables stays in its analyzer. The report's section 5 and F-65 leave this out too. Whoever adds a memo goes through `TypeAnalyzer.kept`, for which the sentence is exact, so it changes no action. Checked: `TypeAnalyzer.scala`, `TraitTable.scala`; `new TraitTable` in the five classes; `checker-explained-2026-12-22.md`, sections 5 and 6; F-235, F-586, F-633.
- **F-619: apply.** The contradiction on a field's type is gone. "Take" is back in the opening. That a native operation needs no new kind of fact, and a value type's layout does, is the report's section 3. The 63 bodies are bounded to those that can be published and have both reasons. `CodeGen` hands the facts to `NumeralCoercionFold` alone. The publisher of today is the probe's: 247 of the 256 longer lines of the probe's patch stand in it. Checked: `component-summary/REPORT.md`, "Where it stands", sections 0, 1 and 3; `PhaseOrder.java`; `FactsPublisher.java`; patch 0005 of `component-store-design-2026-12-23/`.
- **F-621: apply.** The false limit is replaced: the generic pairs were measured in the overloading check (27 of 120.5 million nodes), and not in the code that runs for every call. The `where` clause is rightly left out, since `makeDomainWithSelfFromArrow` carries over the static parameters alone. The new warning agrees with `reachedOverloadings`, which asks the oracle only where one of the two has static parameters, after its shortcut for the common call. The removed times measured plain pairs in a checker that is gone. The library that the second reader missed is the one library, as in F-586. Checked: `OverloadingOracle.lteq`; `TypeSchemaAnalyzer.scala`, from `subtypeED` to `subEDsolution`; `STypesUtil.reachedOverloadings`; `checker-library-growth/REPORT.md`, section 7; `dispatch-functional-methods/REPORT.md`, section 1; F-65, F-586.
- **F-626: apply.** `lifted` is marked for a static parameter and for a static argument, and `syntacticEqGeneric` compares the parameters' mark alone, as the text now says. F-657 is a pointer with the case in a few words. Both readings of "by itself" lead to the same action. Checked: each `ignoreForEquals` of `Fortress.ast`; `syntacticEqGeneric`; `CoercionOracle.numberConversions`; `NodeEq.java`; `rung-void-and-lone-pair-parameters/REPORT.md`, section 2.

**The second cold read.** It read each entry with the right consequence. What it still raises is terms of the skill (loose and tight juxtaposition, the opened type, the store, the trait table, the type analyzer, normal form and reduction), all in `concepts.md`, and small wordings that change no action: "in the probe's design" before the probe is named (F-619), "a judgement on two types" beside "a subtype or exclusion answer" (F-596, with F-586 beside it).

**Removals.** Seven claims go whole, and each passes the test: F-588's C7 (the scripts, which the report names), F-596's C6 to C9, and F-621's C6 and C7. That walk and `fortress run` check nothing is F-7's and F-589's. No live file cites one of them for what was removed. No word that says whose a decision is was cut.

## The scratch run

On a detached worktree of `main` at `617b7d1891`, under `tmp/`, removed afterwards, with `--root`:

- `record.py apply final.apply --by 'the re-sort, chunk checker'`: the eight lines "rewritten", exit 0. Afterwards `unpassed.py` lists none of the eight.
- `record.py check --base HEAD`: "FACTS.md 526 entries, POSITIONS.md 136 entries; 0 failures", exit 0. Against the check before, it reports three lines more, none a failure: words "from `repository/GraphRepository.java`" and two like it in the notes of F-590, F-596 and F-621 are read as provenance paths.
- `ledger-clarity/apply.py`: "0 changes", since the chunk changes no row. `ledger.py check`: "1798 rows, 0 fail the template".
- The two mechanical checks on `final.apply`: nothing printed. No line number stands in the eight entries.

Nothing on `main` was changed.

## Measures

- **Entries:** 8 at the base, 8 after.
- **Characters:** 10,981 become 12,747. **Openings:** 1,080 become 930.
- **Claims** (61 in `plan.md`): kept 53, some corrected or shortened; moved to another entry 0; cut to a pointer 1 (F-596's C5 to F-630); sent to a row 0; kept for a receiver's chunk 0; removed 7; held 0.
- **Rows:** 0 rewritten, 0 added.
- **Entries over 600 characters:** 8 old, 8 new.
- **Tokens that the writer stream wrote:** 117,345 (`writer-1.log`) and 178,995 (`writer-2.log`, a new session), 296,340 in all.
- **Each entry's length.** "Check" is the checker's table, on the text before the fix round; "New" is the final text. "Bytes" is `wc -c` of the new line with its newline.

| Entry | Old | Check | New | Bytes | Opening old | Opening new |
|---|---|---|---|---|---|---|
| F-587 | 908 | 1,001 | 1,092 | 1,093 | 123 | 132 |
| F-588 | 1,327 | 1,196 | 1,268 | 1,269 | 182 | 114 |
| F-590 | 1,727 | 1,988 | 2,329 | 2,330 | 85 | 85 |
| F-591 | 1,209 | 1,440 | 1,496 | 1,497 | 127 | 117 |
| F-596 | 1,821 | 1,303 | 1,469 | 1,470 | 116 | 86 |
| F-619 | 1,588 | 1,751 | 1,922 | 1,923 | 169 | 169 |
| F-621 | 1,667 | 1,785 | 2,043 | 2,044 | 182 | 131 |
| F-626 | 734 | 1,093 | 1,128 | 1,129 | 96 | 96 |
| Total | 10,981 | 11,557 | 12,747 | 12,755 | 1,080 | 930 |

## For the coordinator

- **F-619, once climb batch 46 has landed:** there the checker writes a native operation's helper into the tree (`NativeOperation`, its `helper`, on `origin/wip/46-m-hand`). Two passages then want a new look: "Until the phase OVERLOADREWRITE, a call of a native operation names an import's alias ..." and, in the warning, "reading a native helper's name from the tree that `fortress typecheck` or `fortress desugar` leaves". If this chunk lands after that batch, settle them in the same step. The code names that I looked up for F-588, F-590, F-591, F-596, F-621 and F-626 still stand on that branch.
- **F-444, a pointer outside the chunk:** its sentence "The choice a later worker would get wrong: comparing plain declarations by `OverloadingOracle.lteq` on arrow types in this function, which every call reaches (F-621, what the oracle costs)" warns against what F-621 shows to be cheap. By F-621 the choice is to ask the oracle there about a pair with a generic declaration where the answer is not needed. It was at odds with F-621 before this chunk too.
- **F-586:** "two generic declarations are still compared each time" holds of the steps below the pair; the pair's own answer is kept in its scope (`TypeSchemaAnalyzer.subtypeED`, `answered`).
- **F-596 and F-65, optional:** both could say that a subtype or exclusion answer is shared through the trait table only where it is a plain yes or no (`TraitTable.ground`).
- **For the skill writer,** in `concepts.md`: `build-and-caches.md`, `environment_cache/` "another cache of walk's" is false; `compiler.md`, the list of the phases lacks PUBLISH.

## For the chunks that follow

None. No claim of this chunk waits for another chunk, none came in from one, and the chunk makes no pointer outside it wrong that was right before.
