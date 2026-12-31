<!-- The judge's verdict on each of the ten entries of the clarity workflow's chunk "check" (re-sort mode), 2026-12-26, after the second cold read, with the source checked: 9 apply (6 lines, 3 removals), F-42 held for one sentence; the run behind the hold, the trial on a scratch copy, the measures, and what waits on the applier and the coordinator. -->

# Chunk "check": judgement

Base: `main` at `f65be402a1`. The ten entries stand there word for word as in `plan.md`. The lines of `clean.txt` and of `proposals.apply` are the same text.

**Verdicts: 9 apply, 1 hold.** `final.apply` is `proposals.apply` without the block of F-42: F-665, F-111, F-100, F-673, F-348 and F-663 rewritten, F-295, F-233 and F-261 removed. Each entry stands alone: no merge, split or row, so there is no `final.rewrite`, `final.add` or `final-splits/`. F-261 goes with its two repoints, and F-111 with one line of F-296 (`final-repoint.md`). No applied entry needs the new text of F-42: F-665, F-295 and F-53 point to it for the steps of the check and for the follow-ups, and the old text has both.

I read each point that `check.md` named as a failure in the final text and at its source, as if the wording had no source yet. All are closed but the one in F-42.

Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`, reports under `explorations/`.

## Each entry

- **F-665: apply.** The kinds that pass are the first five lines of `TreeCheck.OPEN`. What `typecheck`, the count and the distance ask is `STypesUtil.assertAfterTypeChecking`, which calls `refuseLeftNodes`, with `PhaseOrder.typecheckPhaseOrder`; it asks an api for the same alone. No phase after DESUGAR calls the check (`compilerPhaseOrder`, `DesugarPhase.checkTrees`), and `OverloadRewriter` makes declarations by `NodeFactory`. The three factories leave the type out (`ExprFactory`). The mark is the probe's decision 4, "none of them covered by a decision of the curator", and I found none in POSITIONS. The ascription: `rung-check-of-checked-tree/REPORT.md`, section 3, with F-640 for what took the place of `castResult`.
- **F-42: hold,** for one sentence, which came from a wording of `check.md`: that an error of the name binding in a component's import statements ends the whole command. It is false where the import names something that its api does not declare (the run below). The rest holds: `StaticChecker.STAGES`, `COMPARING`, `Check.canRun`, `types`, `rethrow`; `TypeHierarchyChecker.checkHierarchy` and its three messages; `FollowUps.without`, `withoutThoseOf`, `Refused.uses`; `GraphRepository.refreshGraph`; `Refusals.report`; the probe's decisions 1 to 4 and 6, on which no word of the curator stands. `queue.md` has the sentences that settle it.
- **F-111: apply.** The memo is off in both `run.sh`, and on by default (F-43). No other setting differs: `Shell.useSettingsOf` gives `typecheck` and `compile` the same but for the phases. "Though no run has shown that" is F-43's. Glue class and helper: F-298 and F-666. The bound `Any`, which leaves, is F-296's. The comparison with the old tools is the report's section 5, which the entry names.
- **F-295: apply, removed.** I looked for a decision on reading or trusting the distance. F-53 has what it counts, over which components and apis, and `#crash`. The headers of `CheckStages.java`, `table.py` and `distance/run.sh` have the lines and `none:`, and whoever reads the tool opens these. No live file cites it.
- **F-100: apply.** The names that `library-build.sh` takes away: its function `others`. `testOnly` sets no `fortress.caches` and no `fortress.junit.reset` (`build.xml`; `fastTrack` alone sets the second). `OneLibraryJUTest.suite` answers one failing test before the reset without `FORTRESS_LIBRARY=one`. The sizes, the message and the runs: `rung-parts-that-fit/REPORT.md`, sections 3 and 5. After a failed build: `ProgramParts.judged`, `stamped`. The mark: `facts-fields/REPORT.md`, section 4, 7. What leaves: F-589 has the store's old code; `build-and-caches.md` has `global.map`; nothing reads the old stamp file.
- **F-673: apply.** `ProgramParts.judged` holds each condition and each limit, `NOTHING` the one on code that was compiled first. The three marked choices are the probe's decisions 2 to 4, and the curator was told of the message and the refusal, and decided neither (`CLIMB-BATCH-46.md`, section 1). Which jar is a part's code, which leaves, stands in the comment at `ProgramParts.code` and in its test.
- **F-348: apply.** Why before `run` and why one thread: the comment at `FortressExecutable.initializeInRootTask`. The program that never ended: `reviews/batch-45-review.md`, 1.2, `SlowPlace`, 3 of 3 at four threads. The cost: `start-time.txt`, "branch, no judging" against "as main starts", 30 and 32 ms, 126 and 180 ms. The `try` is said of the imported component alone, as observed (`rung-parts-that-fit/REPORT.md`, section 5, 1). The mark is decision 3 of `rung-numeral-leftovers/REPORT.md`; item 722 of the queue has that no word of the curator is on record.
- **F-233: apply, removed.** I looked for a decision in a change of `SLetFn`, which the three tests hold, and in the writing of a local function without its return type. There the compiler accepts it or says 'reference cycle', as `XXXLocalFunctionRecursiveUntypedReturn` pins. No live file cites it.
- **F-261: apply, removed.** F-331 has that `unsigned` keeps the bits, F-132 that `^` raises, F-263 that a power takes a signed exponent of any integer type. So nobody converts an exponent by `unsigned`. The old opening was too wide for the bases 0, 1 and -1 (the comment at `powerCount32`).
- **F-663: apply.** Each verdict agrees with its row, R-1775, R-1181, R-1777 and R-1779, in their text of today. The compiled run against the one library: the report's section 3, and `climb-batch-46/gate/suite-compiled/verdicts.tsv`. Against the prelude: `check.md`, run 2, and the entry says that no test holds it.

**Removals.** 23 claims go whole, the fifteen of the three removed entries among them, and each passes the test. No word that says whose a decision is was cut; the applied entries now mark six choices as a worker's.

**The second cold read.** It drew the right consequence from each entry. What it still raises is terms of the skill, and sentences of the skill that these entries make false, all in `concepts.md`. I added three terms there: solved type, compound api, variance check.

## The run behind the hold

`fortress link Pa.fss` on the prelude, with the tree's build at `f65be402a1`, one thread, and a copy of the caches folder in my scratchpad, which is deleted. `Pa` has `n(): ZZ32 = "text"` and imports `b` from `Pb`. `Pc` declares `c` alone.

| the import statement of the component `Pb` | what the link tells |
|---|---|
| `import Pc.{ nosuch }` | 'Attempt to import nosuch from the API Pc which does not declare nosuch.', and `Pa`'s type error |
| `import Nowhere.{ nosuch }`, an api that is not there | 'Could not find an implementation for API Nowhere on path ...' alone |

With `check.md`, run 1, an import statement that does not parse: its syntax errors alone. The cause, read in the code: the graph of the units needs each import to parse and its api to be there, before the `try` in `GraphRepository.refreshGraph`; the names in an import are bound later, inside it (`TopLevelEnv`).

## Small points that stay

None changes what a worker does, so none holds its entry. They are for whoever next edits these entries.

- F-665, "the other rules, which only a compile asks": `fortress desugar` asks them too, since it runs the same phases as far as the desugaring with the checker on (`Shell.useSettingsOf`, read). "Only" is meant against the three runs that the sentence names.
- F-348, "a worker's choice, which the curator has not decided": true, and the record has a ground for the choice that the entry does not name. The queue's item 488 was settled on 2026-12-08 by the triage, "yes, as landed, since the specification initializes the imported declarations' top-level variables before the component runs" (`Specification/basic/components/initialization.tex`).
- F-663, "a call of that name stops": under walk as it runs, compiled at the compile (R-1779).
- F-100, the folder that a run of `CompilerJUTest` or `LibraryJUTest` by `ant testOnly` empties is `caches-one` where the shell has `FORTRESS_LIBRARY=one`.

## The mechanical checks and the trial

- An opening that holds `R-N`, `P-N` or `F-N`: none printed. A row that names an entry or a decision: no row files. A line number in an applied line: none.
- `final.apply` holds nine blocks of `proposals.apply`, letter for letter and in its order.
- On a scratch copy, `tmp/judge-46-check/`, of FACTS, POSITIONS, the ledger and their histories at `f65be402a1`, the rest of the tree linked in, with `--root`: `ledger-clarity/apply.py`, "0 changes"; `record.py apply final.apply --by 'the re-sort, chunk check'`, exit 0, six entries "rewritten", three "removed"; `record.py check --base HEAD`, "FACTS.md 528 entries, POSITIONS.md 136 entries; 0 failures", with the reports that it gave before (from 125, section 2, size 2); `ledger.py check`, "1848 rows, 0 fail the template". No pointer to F-295, F-233 or F-261 is left in FACTS or POSITIONS, and each of the six lines stands in FACTS letter for letter. The copy is deleted, and `md5sum` shows `main`'s files unchanged.

## Measures

- **Entries:** 10 old, 7 new, of which F-42 stays old.
- **Characters:** 17,583 old, 18,564 new. **Openings:** 1,503 old, 1,037 new.
- **Claims** (101 in `plan.md`): 65 kept in their entry, many corrected or shortened; 0 moved; 0 sent to a row; 0 kept for a receiver's chunk; 23 removed whole; 13 held (F-42's). Removed: the seven of F-295, the four of F-233 and the four of F-261; F-111's C9 and C11; F-100's C9, C11 and C12; F-673's C6; F-348's C2 and C4. A part is removed from F-111's C6 and C10, F-100's C14, F-673's C8, F-348's C12 and F-663's C8.
- **Rows:** 0 rewritten, 0 added.
- **Entries over 600 characters:** 8 old, 7 new.
- **Tokens that the writer stream wrote:** 276,496 (`writer-1.log`) and 42,387 (`writer-2.log`, context 318,883), 318,883 in all.
- **Each entry's length**, in characters. "Check" is the checker's table, on the text before the fix round; "New" is the final text; the last column is `wc -c` of the new line with its newline.

| Entry | Old | Check | New | Opening old | Opening new | `wc -c` |
|---|---|---|---|---|---|---|
| F-665 | 2,173 | 3,152 | 3,425 | 229 | 205 | 3,426 |
| F-42 | 2,815 | 3,652 | held: 2,815 (the new text 3,996) | 220 | 220 (158) | |
| F-111 | 1,755 | 1,753 | 1,853 | 164 | 124 | 1,854 |
| F-295 | 1,042 | removed | removed | 121 | | |
| F-100 | 2,396 | 2,379 | 2,556 | 114 | 107 | 2,557 |
| F-673 | 2,662 | 2,878 | 2,944 | 127 | 143 | 2,945 |
| F-348 | 2,553 | 3,202 | 3,435 | 126 | 127 | 3,436 |
| F-233 | 536 | removed | removed | 79 | | |
| F-261 | 320 | removed | removed | 123 | | |
| F-663 | 1,331 | 1,458 | 1,536 | 200 | 111 | 1,537 |

## For the coordinator

- **F-42 needs four sentences in place of two, not a decision.** `queue.md` has them. The queue's own rule keeps out what the sources settle, so the curator need not be asked. The old text is wrong in more places than the new one, so it is best settled in the same step.
- **F-449, outside the chunk, is false today** (`check.md`, "What small runs settled", 3). A program that `compile` alone made, whose code names a component without a jar, is refused before its first statement, 'P needs A, which is not compiled.' (F-673). Its opening, its message 'Unable to read serialized data for' and "stops after its first line" need a new text.
- **Item 722 of `review-queue.md`** still calls the conversion at an imported component's first use a defect that climb batch 46 repairs. It is repaired (F-348).
- **For the skill writer,** `concepts.md` lists the sentences of the skills that these entries make false. The one on `compiler.md:240` cites F-348 for the opposite of what it says. Those that rest on F-42 are false by its old text too.

## For the chunks that follow

- Claims kept in a giver for another chunk, claims of a giver outside the chunk, and homes that depart from the plan: none.
- For the applier: with F-261, the two lines of `tools/orientation/`; with F-111, the words of F-296 (`final-repoint.md`).
