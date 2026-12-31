<!-- The writer's proposals for the clarity workflow's chunk "check", 2026-12-26: for each of the ten entries, its meaning, where each claim of its old text stands by the numbers of plan.md, the source of what changed or was added, and the questions left; each new line stands whole in clean.txt. -->

# Proposals for the chunk "check"

Seven entries are rewritten in place, and three are removed: F-295, F-233 and F-261. No merge, no split, no row, so there is no `splits/`, `proposals.rewrite` or `proposals.add`. Each new line stands in `clean.txt`, at the line given, and in `proposals.apply`; it is not copied here. I ran no Fortress program, build or test: each settlement of mine is a read of the code, a test or a report. The chunk's checker ran three small sets of programs at `f65be402a1`; `check.md`, "What small runs settled", has them, and I cite them as "check.md, run 1" to "run 3". "Fix round" marks what the second round changed, after `check.md` and `cold-read.md`; each wording taken from there was read at the source given.

Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`, reports under `explorations/`. Where I give no source for a sentence, it is the old claim in other words. "C5" is the claim's number in `plan.md`. "Task" is the task in which I looked for a decision that a removed claim changes.

`plan.md` gives no fate for a single claim, so nothing here departs from a map. I followed the assessment in all its dispositions.

## F-665 (clean.txt line 1)

- **Meaning:** corrected by two conditions that were missing, below. The opening is the first half of the old one.
- **Claims:** C1: the opening, its exception in the limits. C2: "How it works", with the second caller. C3 kept. C4 kept, as some of the rules. C5 kept, spread over the limits; its cause of the exception stands with `OPEN`. C6 kept, with one clause more. C7 kept, under "How it works". C8 and C9 kept.
- **Removed:** nothing.
- **Added:**
  - What a kind is (`compiler/TreeCheck.java`, the class comment). Without it "`OPEN` lists the kinds" is misread as a list of classes.
  - The check lets a block or a tuple without a type pass at both stages, and a variable reference after the desugaring (`TreeCheck.OPEN`, its first five lines). Decision: whether a compile that passes shows that a new node is right.
  - `fortress typecheck`, the checker count and the distance ask only for nodes that are left (`STypesUtil.assertAfterTypeChecking` calls `TreeCheck.refuseLeftNodes`; `PhaseOrder.typecheckPhaseOrder` ends at TYPECHECK; `CheckStages` runs that command). Decision: what to run after a change of the checker.
  - Nothing asks what OVERLOADREWRITE makes (`PhaseOrder.compilerPhaseOrder`; `OverloadRewriter` makes declarations by `NodeFactory`). Decision: whether whoever changes that rewriter can count on the check.
  - The kinds of evidence.
- **Fix round:**
  - The mark that I had left out: every compile asks, by the probe's decision 4 (`perf-probes/tree-check/REPORT.md`, "10. Decisions"; "none of them covered by a decision of the curator"). Decision: whoever wants to shorten a compile needs to know whether the curator bound it.
  - The three wrong choices are said as three things that look right and are wrong, since the list read as advice. "Raw type" is now a type not in normal form: the probe's report uses it so (`Rule.NORMAL`, and "a raw union").
  - The sentence on the fault, and that on who calls the check, in shorter ones (`DesugarPhase.checkTrees`; `STypesUtil.assertAfterTypeChecking`).
  - "Which only a compile asks", for "and a compile does".

## F-42 (clean.txt line 2)

- **Meaning:** corrected in two places. Which errors end a check: the old opening said that none does, and C4 named only the cycle. And what an error of the parse, the name binding or the grammars ends.
- **Claims:** C1: the opening, and the needs in the first sentence. C2: "an api or a component" in the opening. C3 kept. C4 widened to the first two steps. C5 split into the step that dies and the declaration that dies. C6 kept, the first kind of follow-up. C7: the second and the third kind, and "All other errors are shown". C8 kept. C9: five limits, the first corrected. C10 and C11 kept. C12 grouped by what the tests hold. C13 kept.
- **Removed:** nothing.
- **Sources of the corrections:**
  - The first two steps: `StaticChecker.STAGES` (`hierarchy` needs `linking` without an error, `apiextract` and `normalize` need `hierarchy` so, and only `leftover` has such a need besides); the three messages, `scala_src/typechecker/TypeHierarchyChecker.scala`.
  - Dying: `Check.canRun`, `Check.types`, `STypeChecker.checkAlone`.
  - The parse, the names, the grammars: `GraphRepository.refreshGraph`, whose `try` stands inside the loop over the components, and `parseApis`, which stands before it. `DisambiguatePhase` and `GrammarPhase` throw. Observed: check.md, run 1, for the parse and the names; the grammars, read.
  - The third kind of follow-up holds for every step: `FollowUps.withoutThoseOf`.
- **Added:** the mark on five choices (`perf-probes/all-errors/REPORT.md`, "8. Decisions", 1 to 4 and 6). The curator was told that a compile "leaves out those that only follow from another" (`coordinator/CLIMB-BATCH-46.md`), and I found no decision of his on it.
- **Fix round:**
  - An error in a component's import statements ends the whole command too (check.md, run 1; `GraphRepository.addComponentGraph` and `readCUFor`, which read the imports before the `try` in `refreshGraph`).
  - Decisions 1 and 6 of the probe are marked too: the refusals come as one exception, and a link goes on after a refused component.
  - "Over" had two meanings within one line. A step now "comes to its end" (`Check.canRun`, `runs`).
  - "A declaration that it compares", for "at its place" (`Refused.remaining`, `reads`); the limit on members with the example `size` (`Refused.uses`); "an early return"; `StaticChecker.COMPARING`.

## F-111 (clean.txt line 3)

- **Meaning:** one exception added, the memo. The opening lost "with the settings of the command `typecheck`", since one setting differs; the body has the settings and the exception.
- **Claims:** C1: the opening and "How it works". C2 to C5 kept. C6 in short. C7 kept. C8 as what an edit of a binding or a helper can move. C10: the kind of evidence and the report's section.
- **Removed:**
  - C9, the bound `Any`. Task: explaining an error of the count at a type parameter without a bound. F-296 answers it, and that the stages run the compiler as it is stays here.
  - C10's comparison with the patched copies. Task: trusting the counts. The old tools are gone, and the report's section 5 has the comparison.
  - C11, the two tests. Task: changing the stages. They hold how the scripts read a run's output, and lie beside the scripts.
  - The name of walk's phase in C6. Task: judging whether an edit of it moves a count. "None of the phases is walk's own" decides it.
- **Added:** the memo (`tools/distance/run.sh` and `tools/checker-count/run.sh`, `-Dfortress.analyzer.overload.cache=false`; F-43). Decision: where to look when a compile and a stage differ. That it could be the reason is inferred from F-43, and the entry says that no run has shown it.
- **Fix round:**
  - "Though no run has shown that", since the sentence stood under "read in the code" (F-43: "no run has shown a hit that this makes wrong").
  - The opening: "as far as its static check", since F-42 calls one step alone the type check (`CheckStages.java`, its header: "the compiler's phases as far as its check").
  - "Those of a compile against the same library": the other differences that the cold reader met in the skill are of the library and of no setting, by F-298 for a glue class's name.
  - `compiler/environments/SimpleClassLoader.java` by its path, as the compiler's code that names walk's classes.

## F-295: removed

- **C1:** F-53: "It counts what every step of the check finds, also the errors that are not shown because an earlier one can have made them (F-42)", over fourteen components "and their apis", and its `#crash` row. **C2** follows from it.
- **C3, C4:** the headers of `tools/check-stages/CheckStages.java` and `tools/distance/table.py`. Task: changing or reading the tool; whoever does opens these.
- **C5:** task: reading a table with `none:` for a total. The row itself gives the reason, and the header of `tools/distance/run.sh` says what it means. (Fix round: the first form of this line cited F-53, which says so of the count stage alone. The note in `proposals.apply` is corrected.)
- **C6, C7:** named by the tools; the history keeps the report's sections.
- Cited by no skill, test, tool, PLAN or queue line. In FACTS and POSITIONS no other entry names it.

## F-100 (clean.txt line 4)

- **Meaning:** one exception added: after a build that failed, a run compares no builds.
- **Claims:** C1: the opening. Its second half stands in the body, where the exception can follow it. C2 to C8 kept. C10 kept, "measured once"; the report gives no commit. C13 kept. C14 kept but for its last clause. C15 to C17 kept.
- **Removed:**
  - C9, older code stays until the store drops it. Task: planning disk, or looking for an old entry. F-589 has it.
  - C11, `global.map`, and C12, the old file `implementation.stamp`. Task: finding one of them in a folder and asking what it is for. A missing map is written again without a word, `.gitignore` names it, and nothing reads the stamp.
  - The `main` of `NightlyCompilerJUTest` in C14. Task: running the tests. Ant takes its `suite()`, and only a start by hand comes to `main`.
- **Added:** "It builds P-211", which cites this entry; that `ant testOnly` on one of the three classes empties the tree's own folder (`build.xml`, target `testOnly`, sets no `fortress.caches`), which decides whether to run it so; the mark on `library-build.sh` (`perf-probes/facts-fields/REPORT.md`, "4. Decisions", 7).
- **Fix round:** `OneLibraryJUTest` empties a folder only with `FORTRESS_LIBRARY=one`, and then `caches-one` (`OneLibraryJUTest.suite`: without the selection it answers one failing test before the reset). The gate's class check is named by its script, `tools/class-check.py` (its header).

## F-673 (clean.txt line 5)

- **Meaning:** unchanged.
- **Claims:** C1: the opening. C2 kept. C3 in five sentences; its exception is a limit. C4 and C5 kept, C5 without "and no jar": where nothing lies beside a part's code, the run does read the jar for the classes that it names (`ProgramParts.names`). C7 kept, with F-629. C8 kept but for one limit. C9 to C12 kept.
- **Removed:**
  - C6, which jar is a part's code. Task: changing `ProgramParts`. The comment at `ProgramParts.code` gives the rule and its reason, and `testAPartThatIsCompiledWhileTheProgramStarts` holds it.
  - From C8, that what a tool writes over a jar is not seen. F-589's limits have it.
- **Added:** the mark on three choices (`perf-probes/facts-fields/REPORT.md`, "4. Decisions", 2 to 4); which limits are observed and which are read.
- **Fix round:** decision 2 joined the mark, that a missing component is refused also where the run would not come to it. The pointer to F-589 stands where the store is first named.
- **Not settled:** whether the run after a failed build was observed. `rung-parts-that-fit/SKEPTIC.md`, "4. Looked at and left", says "a program of the last good build ran over it". I kept the weaker mark, "read in the code".

## F-348 (clean.txt line 6)

- **Meaning:** unchanged; its reason is added.
- **Claims:** C1: the opening. C3 kept. C5 and C6 kept. C7 kept, with the test for the program's own component. C8 kept, with the reason. C9 to C11 kept. C12 kept, with its commit. C13 to C16 kept.
- **Removed:**
  - C2: it said the opening again. That the pool is made for the task stands in the code's comment; the choice that it matters for is the warning against the program's pool.
  - C4, the arguments are set first. Task: changing `MainWrapper.main`; its comment says it and why.
  - "The median and the least of 15 runs" in C12. Task: weighing the cost. The size decides it.
- **Added:**
  - Why before `run`, and why one thread (the comment at `FortressExecutable.initializeInRootTask`), with the choice that it warns of. This is what the entry is for.
  - The program that never ended (`reviews/batch-45-review.md`, 1.2, `SlowPlace`, "started, and it never ends", 3 of 3). The entry says "at four threads", as observed. The closed row R-1797 says "at two or more", which the review does not show a run for.
  - The commit of the cost (`perf-probes/facts-fields/evidence/start-time.txt`).
  - P-176, and the test `NumeralCoercionRaisesCompiled`. That test has no `try` around the numeral, so the `try` is said of the imported component alone.
- **Fix round:**
  - The mark beside P-176: that all classes load before `run` is decision 3 of `compile-ladder/rung-numeral-leftovers/REPORT.md`, "11. Decisions". P-176 says only that the field is filled when the class loads. Without the mark, the entry read as if the curator had decided the moment.
  - Which numerals a class initializer converts: those that stand in the component's source (`FortressExecutable.initializeInRootTask`, its comment: "fills each numeral's place by its coercion"; F-347).
  - The opening's words in another order, since "uses before `run`" could be read together; and that `NumeralCoercionSpawnImported` shows nothing here, in clearer words.

## F-233: removed

- **C1, C2:** the gap that they closed is gone. Tasks: changing `SLetFn` in `scala_src/typechecker/impls/Decls.scala`, which the three tests of C3 hold; and writing a local function without its return type, where the compiler accepts it or answers 'reference cycle' (`compiler_tests/XXXLocalFunctionRecursiveUntypedReturn.test`). In both the work is the same without the entry.
- **C3, C4:** the history. C4 pointed to a section on code in which this change had been taken back.
- Cited only by finished records of batches.

## F-261: removed

- **C1:** F-331 says that `unsigned` keeps the bits. As it stood it was too wide: 0, 1 and -1 have a power at such an exponent (`powerCount32`, `Library/FortressLibrary.fss`, its comment).
- **C2:** follows from F-331 and F-132. Task: writing an integer power, or calling one with a signed exponent. By F-263 the power takes a signed exponent of any integer type, so nobody needs `unsigned` for it.
- **C3, C4:** the history.
- Two tools name it as an example of an argument: `repoint.md`.

## F-663 (clean.txt line 7)

- **Meaning:** unchanged. The first round had narrowed the compiled claim to the one library; check.md, run 2, shows it against the prelude too, so the limit is gone, and the evidence says which run no test holds.
- **Claims:** C1: the opening, and a sentence for each kind of declaration. C2 to C6 kept. C7 kept. C8 kept, by the section's own name.
- **Removed:** the three closed rows in the heading's name in C8. Task: finding the section; its number and name do that.
- **Source for the one library:** `compile-ladder/rung-walk-imports-and-overloads/REPORT.md`, section 3, "Compiled on the one library"; `compile-ladder/climb-batch-46/gate/suite-compiled/verdicts.tsv`.
- **Fix round:** "The use of a type by its alias is refused", for "A type is refused by its alias". How the call of an aliased function's own name stops stays the row's (R-1779).

## For a worker to run

Nothing is left: the checker's runs settled both items of the first round.

## For the coordinator

- F-449, outside the chunk, is false today (check.md, run 3): `TwoGenericPostfixUse.fss`, compiled alone, is refused before its first line, 'TwoGenericPostfixUse needs TwoGenericPostfixApi, which is not compiled.' Its opening, its message 'Unable to read serialized data for' and "stops after its first line" are to be corrected.

- Item 722 of `review-queue.md` still says, by the assessment, that the compiled path converts a numeral in an imported component at the component's first use. That is repaired (F-348).
- Questions for the curator: none.
- `record.py apply` on a scratch copy was not run: the session's permission check stopped the command. The judge's trial has to show that `proposals.apply` parses.
