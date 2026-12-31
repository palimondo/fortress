<!-- The assessment of the chunk "check" of the re-sort (F-665, F-42, F-111, F-295, F-100, F-673, F-348, F-233, F-261, F-663): each entry read at its sources, what in it would have a reader act or decide wrongly with the words of the source, each check that fails with its passage, and what the writer is to settle. Read on `main` between `a390230655` and `d31c10c0f8`; the ten lines did not change between the two. -->

# Assessment of the chunk "check"

Java and Scala paths without a folder are under `ProjectFortress/src/com/sun/fortress/`, reports under `explorations/`, tools under `explorations/coordinator/tools/`. Nothing was run. "C5" is the claim's number in `plan.md`.

`plan.md` says that each entry is "rewritten in place, split, merged or removed, as the test finds", so none is a `keep`, and all ten go to rewrite. The map's section 8 and `remains.md` raise nothing on these entries that still stands. The checks of 2026-11-24 raise three points on F-100, two on F-111 and one on F-42: the texts of 2026-12-25 have mended all six (three folders, three test classes, `cleanCache` deletes the three; no phase order of `WorldFlip`; no pointer to F-53).

`FACTS.md` changed while I read (`680e900510`): F-589 has a new text and a new opening, "The disk caches are a store: ...". Read it, F-629, F-630, F-640, F-53 and F-43 in the file as it stands.

| Entry | Disposition | Would a sentence mislead? | The six checks that fail |
|---|---|---|---|
| F-665 | reword | yes, twice | scope, present meaning, evidence, comprehension |
| F-42 | reword | yes, twice | scope, comprehension |
| F-111 | reorganize | yes, once | scope, evidence, ownership, consistency (with F-43) |
| F-295 | reorganize: removal proposed | no | ownership |
| F-100 | reorganize | once, a missing exception | scope, evidence, ownership |
| F-673 | reword | no | evidence, comprehension; consistency unresolved (F-449, outside the chunk) |
| F-348 | reword | no, but it leaves out the reason that a changer needs | present meaning, evidence, comprehension |
| F-233 | reorganize: removal proposed | no; its report pointer is wrong | evidence |
| F-261 | reorganize: removal proposed | yes, once | scope, evidence, ownership |
| F-663 | reword | no; one scope is wider than its run | scope, comprehension |

## F-665: reword

**Would mislead.**

1. C6 names three factories that leave the type out, and no sentence says that `TreeCheck` lets exactly these through. `TreeCheck.OPEN` holds "CHECKED TYPED Block", "DESUGARED TYPED Block", "CHECKED TYPED TupleExpr", "DESUGARED TYPED TupleExpr" and "DESUGARED TYPED VarRef". `TreeCheckJUTest.testAnOpenKindIsToldAndNotRefused` holds it for a block: "An open kind stops no compile". So whoever makes a node with one of the three and sees the compile pass takes the tree for right. Say beside C6 that the check does not refuse an untyped block or tuple at either stage, nor an untyped variable reference after the desugaring.
2. C2, "called by `compiler/phases/DesugarPhase.java`", is half of it. `STypesUtil.assertAfterTypeChecking` calls `TreeCheck.refuseLeftNodes` too, from the check's own step `leftover` (`StaticChecker.STAGES`, `noneOpen`), for an api and a component; F-492 says so. The command `typecheck` ends after the type check (`PhaseOrder.typecheckPhaseOrder`), so it, the checker count and the distance ask for left-over nodes alone (rule `GONE`). A count of 0 says nothing of the other rules; a compile does. This changes what a worker on the checker runs. Read in the code.

**Checks that fail.**

- *Scope.* C4, "The rules: an expression has a type, ...", reads as the whole list. `TreeCheck.Rule` has ten; `GONE`, `INSTANCE`, `ARGUED` and `CLOSED` are missing. Write "among its rules (`TreeCheck.Rule`)".
- *Scope, a limit that is missing.* The compiler's phases go on after the desugaring with `OVERLOADREWRITE` (`PhaseOrder.compilerPhaseOrder`), whose `OverloadRewriter` makes nodes of its own. No later walk asks these. Read in the code; put it among the limits if the writer's test keeps it (whoever changes that rewriter would count on the check).
- *Comprehension.* "unless its kind is in `TreeCheck.OPEN`": the entry never says what a kind is. The class comment: "the class of the node, with the part of it where the rule looks at one part, as If.arm". A line of `OPEN` names the stage and the rule too, so a kind is open for one rule at one stage. The term belongs to this entry alone, so the entry defines it.
- *Present meaning, the opening.* It holds the exception ("unless its kind is in ...") and is 41 words long. The main claim is the first half.
- *Evidence.* No kind is stated. The sources: read in the code; the programs that it must pass, observed in the four tests; the refusals, in the unit test's small trees.

**For the writer.** C7 is the ground of the third choice in C6. The value's side of it is F-640's, which C7 names; keep the ascription and the pointer. The report section that C9 gives for the ascription also describes `CodeGen.castResult`, `passedOn` and `leftAt`, which the code no longer has; F-640 has what took their place. A rule for the skill writer, from the probe's section 9: whoever repairs a cause takes its lines out of `OPEN`, and `tools/tree-check/run.sh` names the lines that no node needs. No skill names `TreeCheck`.

## F-42: reword

**Would mislead.**

1. The opening, "so an error of one step keeps no other from running", and C4, "A cycle in the type hierarchy still ends the check". `STAGES` has three needs that an error does stop: `hierarchy` needs `linking` clean, `apiextract` and `normalize` need `hierarchy` clean, and `leftover` needs `acyclic`, `wellformed1` and `typecheck` clean. `TypeHierarchyChecker.checkHierarchy` reports a cycle, an 'Invalid type in extends clause' and an 'Unknown type', so each of these ends the check, and so does an error in the linking of a compound api. Say it as the code has it: an error of the first two steps ends the check, and an error of any later step keeps only the look for left-over nodes from running.
2. C9, "an error of the parse, the name binding or the grammars still ends the command". For a component it ends the work on that component alone: `GraphRepository.refreshGraph` parses, binds and checks each component inside one `try`, notes its errors and goes on. The skeptic saw it: "Walk tells the unbound names of both components of a program now, where it stopped at the first" (`rung-every-error/SKEPTIC.md`, "The questions"). For an api it does end the command, since `parseApis` stands outside that `try` (read in the code).

**Checks that fail.**

- *Scope.* C7 begins "The type check's errors are shown, but for ... and a component's error where it uses a declaration that is refused in an api". The second exception holds for the errors of every step (`FollowUps.withoutThoseOf`), not for the type check's alone. Give it a sentence of its own.
- *Scope.* C5, "A step that dies is not over": the type check that dies on one declaration notes it, checks the others and is over (`STypeChecker.checkAlone`; `StaticChecker.Check.types`).
- *Comprehension.* The opening holds two claims, the list of steps and the follow-ups. The mechanism that all claims share: a check that goes on after an error. C12 lists 13 tests and does not say which rule each holds; group them by the claim, or name those that hold a rule that a changer would break.
- *A choice stated as a property.* What a follow-up is, that the type check's errors are shown, and that a death is hidden beside an error are the probe's decisions 2, 3 and 4 (`perf-probes/all-errors/REPORT.md`, "8. Decisions"). The curator was told that a compile "leaves out those that only follow from another" (`CLIMB-BATCH-46.md`) and has decided nothing. Mark them so.

**Settled as right.** C3; C6 (`Refused`: a contract refuses nothing, a return type or an untyped body only what the function returns, which the pointer to `FollowUps.scala` covers); C8 (`Refusals.report`; one refusal alone is thrown as it came); the last two limits of C9 (`Refused.uses`; the skeptic's "What is left"); C11 (`COMPARING`). C10 and C11 say how the code is to be changed and stay as facts; no skill has them.

## F-111: reorganize

**Would mislead.** The opening, "run the compiler as it is, ... with the settings of the command `typecheck`". Both `run.sh` files add `-Dfortress.analyzer.overload.cache=false`, and `distance/run.sh` says why: the overloading checker's memo "reuses a "valid" verdict only between contexts with the same key". A compile has the memo on. F-43 says that "the gate's count and distance stages run with it off", so the two entries disagree. Whoever sees a compile and a stage differ on an overloading error needs this exception. Add it with the pointer to F-43.

**Checks that fail.**

- *Evidence.* C11's two tests hold how the scripts read a run's output, on canned outputs with a stand-in for Java. They hold no claim of this entry; they are F-295's. C10, "on a library with errors put into it the stages gave the counts of the patched copies that they replace", is a comparison with deleted tools: the report keeps it.
- *Ownership.* C9, a parameter's bound `Any`, is F-296's subject and follows from C1. F-296 (outside the chunk) says it of the distance stage and points here for the stage's settings, which stay. Its words "The distance stage's default setting, `compile`" are out of date, since `CheckStages` has no such setting: list it for the applier.
- *Ownership.* The entry is about two tools of the revival. By `record.md`, "An entry of FACTS", such a fact belongs in a skill. But no skill holds C2, `coordinator/references/sources.md:210` cites the entry for it, and `batch-roles/rung-new.md` says only which edits can move the counts. So it stays, and `concepts.md` offers it to the skill writer (`fortress-repo`, `compiler.md`, "The count stage").

**What stays.** C2 with the folders of C3, since it tells a planner whether a rung needs the stages and a reviewer where a rise can come from; its ground, C1, C4, C5 in short, C6 and C7; and C8, turned into what it means: an edit of the string of a binding, or of the Java signature of a helper in `nativeHelpers/`, can move the counts, and an edit of a glue class cannot. I looked again after batch 46: under `compiler/` only `FortressClosure`, `codegen/Common` and `environments/` import walk's evaluator, and nothing under `scala_src/` does, so C7 holds. Name the kind of evidence, "read in the code", with `CheckStages`, `Shell.useSettingsOf` and `PhaseOrder.typecheckPhaseOrder`.

## F-295: reorganize, removal proposed

Every claim is right at its source (`CheckStages.java`; `distance/table.py`; the distinct error is counted once). But I found no decision that needs the entry:

- C1 is in F-53: "It counts what every step of the check finds, also the errors that are not shown because an earlier one can have made them", over fourteen components "and their apis", with the `#crash` row. C2 follows from it.
- C3, C4 and C5 restate the headers of `CheckStages.java`, `distance/table.py` and `distance/run.sh`, line by line. Whoever changes or reads the tool opens these.
- C6's tests are named by the tools. C7's report sections stay in the history.

*Ownership fails:* a tool's lines of output are a fact about the revival's own tools, not about the tree. The orientation pass of climb batch 22c refused it for this reason: "Tool internals ... No worker outside the gate reads the table's rows". No skill, test, tool, PLAN or queue line cites it; only finished reports do. If the writer finds a decision after all, C5 is the nearest one (a table with `none:` in place of a total is no measurement), and its owner is F-53, outside the chunk.

## F-100: reorganize

**A missing exception.** C1, "nothing takes what another build of the compiler made", and C4, "refuses a program with a part or a wrapper of another build". After a build that failed there is no stamp, and then a run compares no builds: "a program of the last good build ran over it" (`rung-parts-that-fit/SKEPTIC.md`, "4. Looked at and left"; `ProgramParts.judged`, `stamped`). F-673 has the limit; here a few words and that pointer.

**Checks that fail.**

- *Ownership.* The opening leads to one question, what becomes of the caches folders at a build. C11 (`global.map`, four zero bytes) and C12 (a file `implementation.stamp` that nothing reads) answer another and change nobody's work: a missing map is written again without a word, and `.gitignore` names it. C12 also goes out of date with the last old folder. C9 is F-589's (`StoreSweep`). I found no decision for any of the three.
- *Evidence.* C10 gives sizes "(measured once)" with no commit. The table is in `rung-parts-that-fit/REPORT.md`, "5. Points to report", 3, on that rung's own two builds. One size is enough for who plans disk for worktrees: two builds with both libraries took one worktree's two folders from 42 and 74 MB to 140 and 216. The probe has the bound, about 360 MB more for each worktree in which somebody builds (`perf-probes/facts-fields/REPORT.md`, "How much the caches grow").
- *The decision that it builds is not named.* P-211, no step rests on a clean build, cites this entry for "`ant compileAll` empties no folder". Write "It builds P-211", with that subject. That `library-build.sh` takes names away is a worker's choice (the probe's decision 7; the rung's decision 2 for `NAME.parts`).

**What stays.** C1 with C2; C3 and C4 as pointers to F-589 and F-673; C5; C6 to C8, since they say why a program is suddenly 'Could not load NAME' and what to do, and no skill has it (offer it to the skill writer); C13 and C14, what does empty a folder: `ant testOnly` names no caches folder of its own, so on `CompilerJUTest`, `LibraryJUTest` or `OneLibraryJUTest` it empties the tree's own. The words on `NightlyCompilerJUTest` can go: ant takes its `suite()`, which is `CompilerJUTest`'s, and only a start by hand comes to its `main`. Settled at `Shell.resetRepository`, the four test classes of C14, `build.xml` (`fastTrack` alone sets `fortress.junit.reset`) and `library-build.sh`, `others`.

## F-673: reword

No sentence is wrong at its source. `ProgramParts.java`, `NativeWrappers.fits` and `MainWrapper.main` say what the entry says, and each limit is there.

**Checks that fail.**

- *Comprehension.* C3 is one sentence of 106 words with a rule and an exception to the exception inside it: "is what the other part publishes now, where it was not nothing: code that was compiled while the other component was not written yet, or did not pass its check, rests on nothing of it and fits it". Split it; the exception is a limit of its own (`testAPartThatCameLater`).
- *Comprehension.* C5, "reads no source and no jar": where nothing lies beside a part's code, the run does read the jar for the classes that it names (`ProgramParts.names`; the report's section 6). C8's "code with nothing beside it, made by hand, is not judged" is that case; say it once.
- *Evidence.* C8 marks "the last four read in the code". That holds for three. The skeptic reports the run after a failed build as something that happened ("ran over it"). The weaker mark is safe if the writer does not find more.
- *A choice stated as a property.* That an api counts as another one where a comment alone differs is the probe's decision 4 (`facts-fields/REPORT.md`, "4. Decisions"), and the message's words are "the curator's to change" (its decision 3). He was told of the message and of the refusal before the launch (`CLIMB-BATCH-46.md`) and decided neither. Mark both.

**For the writer's test.** C6 with its reason: `ProgramParts.code` has it in its comment and `testAPartThatIsCompiledWhileTheProgramStarts` holds it, so it may go. C7 needs its owner: a linked program runs with the code of its link (F-629), which the entry does not name. "What a tool writes over a jar is not seen" stands in F-589's limits now. C9 stays: the step is `fortress link`, and a refusal after a link is a defect.

**A conflict outside the chunk, for `proposals.md`.** F-449 opens "a run of `P` dies at the first generic member of an imported api whose component has no jar", with the message 'Unable to read serialized data for'. By `ProgramParts.judged` such a run is refused before the first statement, 'P needs A, which is not compiled.', and `ProgramPartsJUTest.testAMissingPart` holds it. F-449 is false there today, by reading. A worker's run of a program with such a generic member settles it.

## F-348: reword

No sentence is false. Settled at `MainWrapper.main`, `FortressExecutable.initializeInRootTask` and the constructor of `ProgramParts` (the program's class first, then each component whose class the code names).

**Checks that fail.**

- *Present meaning.* The entry never says why the classes are initialized before `run`, and on one thread. C16 only points at it: "the program that stopped for good" names a program that the entry has not mentioned. The sources have it. The comment in `FortressExecutable`: another worker that took a forked task "would call into the class and wait for its initialization, while the initializer waits to join the task". Batch 45's review saw it: with the class initialized at its first use inside `run`, a program "started, and it never ends", at two threads and more (`reviews/batch-45-review.md`, 1.2). The choice that a later worker would get wrong is to initialize a component at its first use, or on the program's pool, to save the cost in C12. Add it; it is what the entry is for.
- *Comprehension.* C2 says the opening again. Keep of it "a pool made for it and shut down after", if at all.
- *Evidence.* C12 gives the cost without its commit: `821b054d02` (`facts-fields/evidence/start-time.txt`). The size stays, since it tempts to the choice above: about 30 ms of processor time on the prelude and 130 to 180 on the one library.
- *Evidence.* C7 is observed for an imported component; for the program's own, `compiler_tests/NumeralCoercionRaisesCompiled` holds it.
- *The decision that it builds is not named.* P-176, a numeral's value made once, "filled when the class loads". Whether the compiled path keeps this moment is before the curator: name P-176, and leave the queue out.

**For the writer's test.** C4 (the arguments are set first): the comment in `MainWrapper` has it. C5 and C9 are F-347's; they stay as the few words that C6 and its limit need. C15 stays, since it says which test not to trust. C10 and C11 stay.

**The queue, not ours.** Item 722 of `review-queue.md` still says that the compiled path converts in an imported component "at the component's first use, a defect that rung F ... repairs". It is repaired. For the coordinator.

## F-233: reorganize, removal proposed

*Evidence fails.* "Detail: `compile-ladder/rung-checker-bounds/REPORT.md` section 6" is that report's "The measures", on a code in which this change had been taken back ("R-680's line was not landed"). The change came with `e4dabaa0c` (`compile-ladder/climb-batch-15b/RECORD.md`, "What landed"); the ground in the specification is section 4 of the rung's report: the functions of one block may be mutually recursive (`Specification/basic/functions.tex`, "Local Function Declarations").

The claims hold in the code (`impls/Decls.scala`, `SLetFn`, primes the functions with the checker that knows the group) and in the three tests. But the entry says that something works now whose gap is closed. The tasks in which somebody would meet it: a change of `SLetFn`, which the three tests hold; and a local function written in the library or a test, where the compiler answers at once, by accepting it or with the words 'reference cycle'. In both the work is the same without the entry. No live file cites it, and the pointers that F-53 and F-54 once had are gone. If the writer keeps it, only the limit has any use: a local function that calls itself must have its return type written.

## F-261: reorganize, removal proposed

**Would mislead.** The opening, "a negative exponent converted for an unsigned power overflows at run time", holds for a base other than 0, 1 and -1. The comment at `powerCount32` in `Library/FortressLibrary.fss`: "Beyond the ZZ32 range only the bases 0, 1 and -1 have a power, so there an exponent keeps its parity". So `1^unsigned(-1)` is 1 (read in the code).

*Evidence fails.* No kind is stated: one probe in a scratchpad saw it once, on `3f463d3b5`, before the power was written anew.

*Ownership fails.* C1 is F-331's claim (`unsigned` keeps the bits). C2 follows from it with F-132 (`^` raises `IntegerOverflow` where the result does not fit) and F-263 (an exponent of any integer type). What C2 was for is gone: it priced a way, "X", in which each caller converts a signed exponent for an unsigned power, and that way was not built. P-153's power takes the signed exponent itself. So a worker who writes a power decides the same without the entry.

The re-sort of 2026-12-04 wanted to merge it into F-263, and that group was held for a fault in F-263's own words. No claim crosses a chunk by this plan, and none has to: remove it, or keep it with its base, its evidence and its limit. `tools/orientation/README.md:16` and `orientation.js:23` name `F-261` as an example of an argument; after a removal, give them F-263 in `repoint.md`.

## F-663: reword

**Checks that fail.**

- *Scope.* C1 and C7 say "on both paths" of a type and of an object without parameters. Compiled, that was run against the one library alone: "Compiled on the one library, each of the plain tests ... runs clean" (the report's section 3), and the gate's step 7 the same (`climb-batch-46/gate/suite-compiled/verdicts.tsv`: `tests/ImportAliasTypeWalk.fss one listed PASS`). The test imports `FortressLibrary`, the one library's api. Say so. I found no run against the prelude, for or against.
- *Comprehension, the opening.* Three claims and two limits in one sentence. What they share: for which kinds of declaration an import's alias works, and that these are fewer on the compiled path than under walk.

**For the writer.** C6's conclusion, "so each of these is a defect", is what the rows' class says; the pointer to the specification's sentence stays, and the few words with it. In C8 the heading's name carries three closed rows (R-1692, R-1731, R-1665); "section 1, on imports" does without them. C7's last clause restates R-1181 and R-1775, which hold both programs; what stays is that no test holds them. C2 to C5 are right against their rows as they stand, each a bare verdict with its row. F-429 and F-659 point here for what an alias binds and agree with it.

## Lines of the skills that these entries make false

For `concepts.md`, under `## For the skill writer`. Those of `fortress-repo` first; paths under `.claude/skills/fortress-repo/`.

- `references/compiler.md:240`: "The class of an imported component is initialized only at its first use inside `run()`, and its coercions run then (F-348; a defect, ledger R-1797)." False by F-348.
- `references/compiler.md:325` to `:331`: "The checker checks every api first, and the component only if no api has an error. In each api or component, it stops at the first of its stages that finds errors", the list of stages, and "So the count misses the errors of the later stages, and a fix of an early error can raise it." False by F-42. The lines of `references/sources.md` that cite F-42 for it, `:974` and `:1982`, go with the text.
- `references/build-and-caches.md:24`: "`fortress run` is different. It compares nothing." False by F-673.
- `references/build-and-caches.md:76`: "`fortress run` could join jars of two builds. For this reason, a build with a changed implementation empties the caches". False by F-673 and F-100.
- `references/build-and-caches.md:85`, `:97`, `:124`, `:125`: the caches folder's stamp, "started again, empty", "It decides by a stamp whether it deletes the caches", and "`ant cleanCache` deletes both folders". False by F-100; `cleanCache` deletes three.
- `references/tests-running.md:27` and `:117`: "that build empties `default_repository/caches`", "the build has emptied that folder". False by F-100. The step stays, since the library's entries are another build's.
- `references/worktrees.md:14`: "and empties the caches twice". `SKILL.md:198`: "and when the build empties the caches". False by F-100.
- `.claude/skills/coordinator/references/batch.md:68`: the checker count "stops in each unit at the first stage that fails", and the third red case, "an instrumented copy of the checker that no longer matches the source". False by F-42, F-53 and F-111.

## What no reading here settled

1. F-449: does a run of a program whose code names a generic member of a component without a jar still reach 'Unable to read serialized data for'? By the code it is refused before. A run settles it; the entry is outside the chunk.
2. F-663: does a type's alias work compiled against the prelude? A run of a program without `import FortressLibrary` settles it.
3. F-673: was the run after a failed build observed or read? The skeptic's sentence can be read both ways.
