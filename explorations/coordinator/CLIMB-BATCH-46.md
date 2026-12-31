<!-- The record of climb batch 46: the probe session's ten finished pieces and nothing else, by the curator's word of 25 December 2026, about 10:05 UTC. Nine are rungs that stand one on another; the sixth, the class check in the gate, is on the base before the launch. What the plan of climb batch 45's second run held besides (`wip/plan-45b`) stands in section 5, in order for the batch after this one. Planned 25 December 2026, 10:10 to 10:36 UTC, on `main`'s `4313910295`. Beside it: `compile-ladder/plan-46/ask-720.md`, the evidence for review-queue item 720; `compile-ladder/plan-46/manifest/`, the tools; and the branch `wip/process-46`, what the batch needs of the script and the roles' files. -->

# Climb batch 46

## 1. For the curator

**Ten finished pieces go in, and nothing else.** The probe session built them, tried them and put them one on another. A first whole test of all ten has run before the start, and two readers have looked for what no test asks. They found eight faults that the pieces brought, six of them wrong answers without a word, and three older ones beside them. All of these are mended. The batch looks at each piece once more, tests all together, and lands them.

**What a program sees**

- **Both faults of last night's review are repaired.** A compiled program no longer stops for good when a number is turned into a type of your own in another file. And a call with an `if` of two pairs no longer runs the wrong function, nor with a `try` or a `typecase` of a value and a number.
- **Some thirty valid programs that died when compiled now run.** Examples: a `try` or an `atomic` block as an argument, a function whose result is one of two types, a generic method that a trait hands down, an overloaded function used as a value. A few ran a wrong method without a word, and now run the right one.
- **A compile shows all errors at once,** and leaves out those that only follow from another.
- **`fortress run` refuses a program whose parts were not made for each other,** and says which parts, and how to mend it.
- **A build no longer empties the caches.**

Most of the work is inside. The compiler now decides in one place each: which methods a class holds, how the arguments of a call are computed, when a value gets a cast, where the code of a function stands. The unboxing of numbers needs these four places.

**Nothing needs you before it starts.**

**Decided without you.** One word turns any of them round.

1. `find(x: T)` and `find(x: Object)` in one `Shelf[\T\]` become one method at `Shelf[\Object\]`. The more specific one as written runs, `find(x: T)`. The Sun team's last paper says so, and their type checker did it. (You were told at about 10:55 UTC.)
2. The message of a refused run: "The parts of CycMain do not fit together, so it is not run.", then which part was made for what, then the command that mends it.
3. Your decision on the common class of two classes (P-200) gets an exception, for classes that are only made while the program runs. It has always been so, though the text says otherwise. To change it would make every start slower, by 65 to 190 ms.
4. An object with a method that takes any number of arguments, beside one of the same name and as many parameters, is refused with a message. It died before.
5. A start on the big library takes 130 to 180 ms of processor time more. That is the repair of the first fault: imported parts are made ready before the program begins.
6. Each worktree in which somebody builds takes about 360 MB more. A small repair for that is on the list for the batch after.

**The interpreter stays behind at one place, until the batch after.** The compiled program runs `Shelf[\Object\]`, and the interpreter still refuses it. Its half is on the list for the batch after.

**It lands from the bottom up, or not at all.** The pieces stand one on another. If one is refused, those above it stay out too. If that is one of the first two, nothing lands, after a whole night. I think that unlikely: all ten run together before the start. And if more than half would stay out, the run stops and waits for a repair by hand, and does not pay for the big test.

**The cost.** Ten to thirteen hours from the start to the landing. In tokens 12 to 13 million, a little less than last night's run, not quite 5 % of a week. The preparation took this day until the early afternoon.

## 2. How it is run

### The shape

    the rehearsal: one whole gate on all ten, before any rung    1.5 h    beside it: two readers
    four builds, the mends, the stack made again and tried        1.5 to 2 h
    the launch
    nine rungs, one on another, four at a time                    6 to 9 h
    gather, gate, record, review, repair, second part of a gate   3 to 4 h
    one landing, one push

**Nothing is built here for the first time.** So the usual question of a rung, does the design hold, is mostly answered. The open question is what ten good pieces do together, and what each of them does that no test asks.

### Where the check is that finds what the probe session could not see

It ran some 830 tests of `compiler_tests`, 460 of `one_library_tests`, 390 programs under walk, the unit tests near the changes, and compared class files. This is what nobody has seen, and which step sees it first:

| nobody has seen | who sees it |
|---|---|
| the whole suites, compiled and under walk, and the specification's programs | the rehearsal |
| the 530 programs of the gate's step 7, compiled in one JVM, of which five were tried | the rehearsal |
| both libraries made from nothing beside the incremental ones, now that a build empties no cache | the rehearsal |
| the class check on the suites' and the models' real classes: on this tree, two of its three parts have read only classes made by hand | the rehearsal |
| microGPT's three programs, compiled and under walk, and the 52 demos | the rehearsal |
| whether microGPT's compiled step gets slower | nobody, below |
| the trees after the pieces 1, 2, 4 and 7, which were never built | a build of each after the rehearsal, with its piece's own tests |
| a wrong answer that no test asserts | the two readers for M and C, then nine skeptics |
| two builds back and forth in one tree, with programs of both | F's skeptic |

**The rehearsal is the main one,** and it came before the rungs, not after them. It ran from 10:38 to 12:33 UTC on 25 December: six red lines of three causes, everything else green (`compile-ladder/plan-46/before-the-launch.md`). A gate costs 0.17M tokens. A red line after the gather costs a judge, a repair and a second gate, 1.1M and an hour and a half in the last run, and in the middle of the night. Before the launch it costs a look. In the last three batches the first gate after the gather was red each time. And each rung may then take the tree beneath it as sound.

What the rehearsal does not replace is the gate after the gather, since the skeptics' repairs change the tree.

### Who is looked at by more than one

| rung | why |
|---|---|
| **M**, which methods a class holds | a mistake there is silent: another method runs. Decision 7 is new |
| **C**, every cast and conversion | 541 lines in and 763 out of the code generator; it takes the place of four repairs of last night; its own report found three wrong forms on the way |

Each of the two gets a **reader before the launch**, beside its skeptic in the run. The script has one skeptic for a rung, and a reader beforehand costs the same as a second one, and the mend is in before others build on it. The reader takes the diff and the report of that one piece, reads the source around it, and writes programs that the report does not have, on the build of all ten.

The other seven get one skeptic. Two of them have more to do than the rest, and their sections name it: F's, since F changes the build and the caches on which every other worktree runs, and S's, since an error that is hidden wrongly shows in no comparison so far. E's, J's, P's and R's have less: these pieces change class files hardly or not at all, and the byte comparison says so. A's differ by casts and stack frames alone.

### What a finished piece still needs, and what would only cost

| needed | why |
|---|---|
| the new tests seen to fail on the landed code | the reports quote failures on the code before last night's run, which has repaired some of the same rows |
| one build of its own tree, and its own tests on it | the tests have to be seen to pass on the code that lands |
| `record.md`, out of the report | the rows, the facts and the corrections are drafted there |
| a skeptic who reads the source and writes programs | nobody but the maker has read the code |

**Only a cost:** a search for another design; the comparison of all class files; the count and the distance; a timing; every expected failure in each rung, since the gather runs them all in three minutes; the runs that the report lists; a long report. `batch-roles/rung-patch.md` forbids most of them. It asks for one that is made already: the search for the gated programs that hold a changed construct. The gate on all ten runs every gated program there is. So the text for every agent says that this search is made, and the sections of M, A, S and C name it once more, since theirs would be the widest.

### What is not measured

**Whether microGPT's compiled step gets slower or faster.** The gate runs its three programs and looks at their values, and its line has no time any more. M changes which class answers a call of `mul`, A takes 2,679 casts out of the library, C changes 737 methods of it. So a change of speed is possible in both directions, and nobody will know it from this batch. By the curator's word nothing is made up for it here: the benchmark suite is designed with him first. Then the trees of the single pieces can still be built and asked, since each is a commit of its own on `main`.

The checker's time matters only if it is several times the old one (P-148). The rehearsal's count stage and `library-build.sh` show that. The start of a program was measured by piece 9.

### The manifest

`explorations/compile-ladder/plan-46/manifest/` makes the block from the table, the text for every agent, section 4, `stack46.tsv` and `lists46.py`. Four commands, in this order and with the same flags:

    python3 -B stack46.py [--only E,J,P] [--without F] [--push]    each piece as one commit on the base; writes tmp/stack46.json
    python3 -B lists46.py [...]                                    every key is one place on this checkout
    python3 -B gen46.py   [...]                                    writes tmp/manifest46.js
    node check46.js       [...] [--write]

| rung | slug | title | phase | minutes |
|---|---|---|---|---|
| E | `rung-chosen-declaration-kept` | The checker keeps the declaration that a call chose, and one function says where its code stands | 6 | 75 |
| J | `rung-check-of-checked-tree` | A check of the checked tree that counts, and a typecase of the right type | 6 | 70 |
| P | `rung-native-operation-node` | A native operation is a node of its own, and one table says which types cross | 6 | 75 |
| M | `rung-one-plan-of-a-class` | One plan of a class's methods in place of seven passes | 6 | 110 |
| A | `rung-one-evaluator-of-arguments` | One evaluator of a call's arguments in place of five methods | 6 | 70 |
| R | `rung-run-time-alone` | The run time without the compiler, and a result whose type is a union | 6 | 60 |
| S | `rung-every-error` | Every error of a compile | 6 | 65 |
| F | `rung-parts-that-fit` | What a component publishes of its classes, and a run that refuses parts that do not fit | 6 | 80 |
| C | `rung-place-and-form` | Whoever compiles an expression says what is wanted, and is told what was left | 6 | 90 |

All nine are finished patches. The minutes only order the start. No rung writes state, brings a step into the gate, or declares a checker count or a crash. P and C declare unit tests that they take away. No program is known to leave the list of the gate's step 7.

### The stack

The ten change the same files, `CodeGen.java` nearly all of them. The probe session merged them one on another on `main` as it stands, each as one commit, `origin/probe/together-45b`. With the mends made since they are `wip/together-46`. `stack46.py` puts them on the batch's base in the same way. It was tried on `main`'s `8d9e8f8c06` with `wip/process-46` and this branch: all nine go on, and what a build reads is after each of them, file by file, the tree of that commit. Git stops at two files outside the build, and the tool settles both by rule: `known.tsv` is joined row by row (`known46.py`), and `gather.md` keeps the base's words.

- **A rung's branch starts at the commit before its own.** The script's field is `stackedOn`. `$BASE` is that commit in the messages of its worker and its skeptic, so their diff shows the one piece.
- **Only the first pieces can land, or all of them.** Git does not take a piece out of the middle: without M, R, S, F and C stop at `CodeGen.java` and four other files, without A `CodeGen.java` stops at 32 places. So each rung lands only with the one beneath it (`landsOnlyWith`), and if one is refused, those beneath it land. F is the exception. C stands on S alone and lands without F; its own session tested it so, before the mends of 25 December.
- **How a mend gets into its piece.** The mend is a commit on the tree of all ten. `python3 -B restack46.py M=<commit> [C=<commit>]` puts it into its piece, makes those above again on it, and checks that the last tree is the one of all ten with the mends; with `--write` it changes `stack46.tsv` and pushes the pieces as `wip/together-46`. The pieces of the probe session were `58288664f0` and the commits under it; those with the mends are the column "commit" of `stack46.tsv`.
- **A drop near the bottom takes the run along.** The judge of a rung is told how many rungs its drop holds back. If more than half are withheld, the run ends before the gather. Then the rung is mended on its branch, and the run goes on with `args.mended` (the manual, "A dropped rung that takes others along").

**Piece 6, the class check in the gate, is no rung.** It changes no file that a build reads, and its report says that it can land between two batches. On the base, the check works for this very batch, whose pieces change more class files than any before. As a rung it would come into the tree only with the gather. The rehearsal is a better trial of it than a skeptic. It costs one rung less, about 1M tokens. If the coordinator wants it as the tenth rung all the same, it needs a section of its own and one line in `lists46.py`.

### What `wip/process-46` changes

Four commits on `main`'s `4313910295`, with `workflow-scenarios.js` at 0 problems. **They change the script, its manual and roles' files, so they wait for the coordinator's yes.**

1. Piece 6 whole, `7951b29f66`. `known.tsv` keeps the lines of R-1623, R-1695, R-1696 and R-1697, which `main`'s code still needs; M takes them out. The check ran on the main tree's two libraries: nothing new.
2. `stackedOn` (from `wip/plan-45b`), with four scenarios. New since then: a stacked rung that lands only with another is no longer told that its tree lacks that change. Two rules of climb batch 44b's review for `gather.md` and `rung-patch.md`. The sentences on `stages-fit.sh` go, since piece 8 deletes it.
3. The judge is told what a drop takes along, and the run ends before the gather if more than half is withheld. `args.mended` and `args.gatherAnyway` go on from there. Five scenarios.
4. A rung declares the unit tests that it takes away on purpose (`expectedCounts`). The gate writes them into its summary, and its comparison says `COUNT DECLARED`, which is not red. Three scenarios.

### What this batch refuses from now on

1. A native binding of a program's own whose Java helper takes another number type than the parameter has (P, compiled; walk refuses it already).
2. A varargs method beside another of its name with as many parameters, where some arguments fit both (M, compiled; it died before).
3. A program at which the compiler makes a broken tree, "A defect of the compiler, found in the tree that the type check left" (J, compiled). Of 1,975 programs beyond the suites it stopped four, all of which had died.
4. A name of two declarations that no arrow type joins, taken as a value without a type (E, compiled; R-1574).
5. A run whose parts do not fit (F, `fortress run`).
6. More errors in one compile, never fewer (S).

### What every agent reads first

This run is climb batch 46, of the record CLIMB-BATCH-46.md: nine finished pieces of the clean-up of the compiled path. A probe has designed, built and tried each, and all have run together. Nobody designs one again.

**The stack.** The pieces edit the same methods, so they were merged one on another: explorations/perf-probes/together/REPORT.md, section 8. They stand on the batch's base as commits, in this order: {stack}. A rung's branch starts at the commit before its own. Its tree holds the pieces beneath, and its change is its own piece. On the tree of all of them a whole gate has run, before the last mends: explorations/compile-ladder/plan-46/before-the-launch.md says what it found, what was mended, and what ran on the tree with the mends.

**Your patch** is one commit, which your section names. This writes it as two files, in your tree:

    bash explorations/compile-ladder/plan-46/manifest/patch46.sh <commit> tmp/$SLUG

After both, git diff <commit> -- ProjectFortress Library default_repository/configuration prints nothing. If you change a line of the patch, say which, and why.

**The tests of a patch** were seen to fail on the code before climb batch 45. That batch has repaired some of the same rows in another way. So on the base build such a test can pass. Your section names those that are known. Every other new test fails there, or you say why not. The harness runs the old code for you: explorations/coordinator/tools/old-fortress.sh with junit and the .test files.

**A fault in a piece beneath yours** belongs to that piece's rung. Your report names it with the program that shows it. Mend it only if your own piece brings it out.

**Files under explorations/coordinator/.** Some patches change tools there, M a list, J, S and F scripts, S also deletes some. These are the rungs' own, though rung.md keeps the folder from a rung.

**Where to look.** A section names under these words what the merges have shown to be delicate. It is not the list of what can be wrong. Two readings before the launch, of M and of C, found both sound in their design, and wrong at rare shapes that no program of the tree has, without an error. The gate had seen one of them, and no test and no comparison of class files any. The programs that found them took a construct at every shape that the language allows: generic beside plain, at a bound, at an instance, inherited, in another component, one nested in the other.

**What stands.** What the sections of the reports on their runs list has run, on the tree of all pieces or on a neighbour of it. The search that rung-patch.md asks for, the gated programs that hold a construct which the patch changes, is made too: the gate before the launch ran every gated program on the tree of all pieces. So a worker runs the tests of the patch and what "Checks left" names. A skeptic runs programs of their own. The checker's time has been looked at before the launch: nobody times. The curator's target for it is P-212: a skeptic who reads in a change of the checker a work that grows with the declarations of one name, reports it by P-212.

**For the gather.** The order is the stack's. With every piece approved, git diff {last} -- ProjectFortress Library shows the skeptics' repairs and nothing else. Two patches then meet only where a skeptic changed a line that a later piece changes too: there both intentions hold, and the later piece's form of the line is the frame. S deletes tools/after-repair/stages-fit.sh and the patched copies that it asked about. If S is not in the run's tree, run that script after the last patch, and refresh what it calls stale. Leave the branch wip/climb-batch-46-stack alone.

### How the pieces meet

| file | who edits what |
|---|---|
| `CodeGen.java` | E the writers of methods, `forFnRef`, `memberValue`, the call's type at `forMethodInvocation`; J `forTypecase`; P `forNativeOperation`, `callNativeWrapper`; M `writePlanned`, `dispatched`, and the deletion of the seven passes; A `evalArguments` to `callNamed`; R imports and the class writer's place; S `EachDeclaration`, `fieldsAlone`, `generateTopLevelOverloads`; F the headers in `forObjectDeclPrePass` and `forTraitDecl`; C every kind of expression, `leave`, `compile`, `convert`, and the deletion of A's `castFor` and of last night's `castResult` |
| `OverloadSet.java` | E the entry of a set and of its arms; M the arms of an inherited method; A two deletions; C `armAnswers` |
| `Entry.java`, `TreeCheck.java`, `NativeTypes.java`, `ClassPlan.java`, `Taken.java`, `Stamping.java`, `Refusals.java`, `TypeClasses.java`, `ProgramParts.java`, `Conversion.java`, `Slots.java` | new, one or two for each piece. P adds a rule to J's `TreeCheck`, C takes one out |
| `StaticChecker.java`, `Shell.java`, `GraphRepository.java` | J one call; P two lines; S the stages and `useSettingsOf`; F the wrappers' notes |
| `Functionals.scala`, `Misc.scala` | E the chosen declaration; J the typecase's type; S the ambiguous call; C the rank of a join of pairs, and `heldAt` goes |
| `ManglingClassWriter.java` | R its place and `erases`; F the register |
| `MainWrapper.java`, `InstantiatingClassloader.java` | R the loader made when it is asked for; F the check before the start; C a deletion |
| `Fortress.ast` and what is generated from it | E and P |
| `build.xml`, `library-build.sh`, `seed-worktree.sh` | F |

### Before the launch

**Done,** on 25 December; `explorations/compile-ladder/plan-46/before-the-launch.md` has the results:

1. The rehearsal, 10:38 to 12:33 UTC, on `58288664f0`: six red lines, three causes, all three settled.
2. The two readers of M and C, and their mends. The Fable review of this record, whose changes stand here.
3. The pieces made again with every mend in the piece that it belongs to: `wip/together-46`, by `restack46.py`. `stack46.tsv` has the commits.
4. The trees after the pieces 1, 2, 4 and 7, built one after another in `/home/user/fortress-four`, with each piece's own tests.
5. On the last tree of the new stack, what stands in for a second whole gate: every test that a piece or a mend brings, all of `one_library_tests`, every expected failure, the comparison of plans over the libraries, the rows and the suites, the checker's count and the distance, since three mends edit the checker, the three programs of step 7 that were red, and the class check of the model programs. All of it passes.

**Open, for the coordinator, in this order:**

6. `wip/process-46` and this branch, merged into `main`. The first changes the script, its manual, roles' files and `gate-functions.sh`.
7. The disk. The script asks for 1.5 GB for each of nine rungs and 4 GB, 17.5 GB, and F's and C's caches grow. So 25 GB free: `/home/user/fortress-ten`, `/home/user/fortress-four`, the readers' three trees and `/home/user/fortress-base45` go, and what else a look finds.
8. The base is `main`'s head then. Its build is `/home/user/fortress-base46`.
9. The four commands of "The manifest" on that base, `stack46.py` with `--push` and `check46.js` with `--write`; the scenarios; the launch commit: the manual, "Before the launch". If `stack46.py` finds a difference, `main` has got other code since.

**If the launch comes after 18:00 UTC,** the landing falls between 04:00 and 07:00. Nothing speaks against it, since no step waits for a person.

### The gate, and what it should show

Against last night's (`compile-ladder/climb-batch-45/gate/`), or better, against the rehearsal's summary, which should differ only by the skeptics' tests:

- The checker's count 0, the distance 0, no crash. Their tools are S's now, without a patched copy, and `SHADOW` is no word of theirs any more.
- `testFast` gains the unit tests `EntryJUTest`, `ChosenDeclarationJUTest`, `NativeTypesJUTest`, `TreeCheckJUTest`, `RunTimeAloneJUTest`, `StampingJUTest`, `ProgramPartsJUTest`, `SlotsJUTest`, and some ninety `.test` files. Expected failures fall by the promoted ones, and `...Link.test` files go with them.
- A compile that stops with "A defect of the compiler" names a phase that wrote a node wrongly.
- A program that is refused at its start, "do not fit together", in step 7 or in the atomic runs: a folder of the gate holds code of two builds. That is a fault of F or of the gate's copies, not of the program.
- The class check: known are R-339, R-1507, R-1695 at `ZeroIndexed`, and R-1698. A line NEW that names a member of R-1623, R-1695, R-1696 or R-1697 says that M misses a case.
- `COUNT DECLARED`, twice and not red: `ArmInLineJUTest` has 2 tests for 3 (C), `NamingCzarJUTest` 1 for 3 (P). `lists46.py` has the reasons.
- Step 7 gains `NativeHelperMisspeltWalk` and `NativeHelperOwnJavaStringWalk`.
- Many class files differ from last night's, by M, A, R and C.

### After the landing

- **The post-batch review answers the six questions of `process-engineering/skill-principles/MEASURES.md`**, for this batch and for climb batch 45 (section 3, "The six questions", says which of them this batch can answer).
- Walk's half of 720 gets its row at the landing, and its rung stands second in section 5's list. The specification gets one sentence with it: at an instance that makes two declarations alike, the one that is more specific as written runs.
- PLAN loses pieces 1 to 7, 10, 14 and 18 of the candidates' list (`reviews/cleanup-batch-candidates-2026-12-24.md`), and of piece 9 the first three steps, of piece 15 the first half.
- The skills: each report's section for them. The most is in F's (`build-and-caches.md`: a build empties nothing) and in C's (`compiler.md`: `compile(e, Wanted)`, `above`, `Slots`).

## 3. What the batch is for

Phase 6 brings the compiled path's decisions into one place each, before the unboxing puts new ones on them (P-33, P-204). The probe session took the list of 24 December in its order, and the ten are what is finished. Then the unboxing has: one place that knows where the code of a declaration stands (E), one that knows a class's methods (M), one where a value takes its form (A, C), one row for each type that crosses into Java (P), a type at every expression that can be believed (J), and a place where the made classes can be given another layout (R, `Stamping`).

### What it costs

By the measures of climb batch 45's run, whose finished patch, N, took 77 minutes and 491K tokens written for its worker, 66 and 511K for its skeptic. The other rungs took 90 and 83 minutes, 599K and 577K.

| | hours | tokens written |
|---|---|---|
| the launch: the merge, the base build, the block | 0.5 | 0.2M |
| nine rungs with their skeptics, four at a time, 143 to 174 minutes of a lane each by the measures; these patches are longer than N's, so up to 240 | 6 to 9 | 9.0M |
| gather, first gate, record and review beside it | 2 | 2.3M |
| a judge, a repair, the steps that it asks for | 0.5 to 1.5 | 1.1M |
| the landing | 0.2 | 0.3M |
| **together, from the launch commit on** | **10 to 13** | **12 to 13M**, not quite 5 % of a week |

The preparation of 25 December stands beside this: the gate, two readers, the planner and the review. The known part is the rungs' price in tokens. The guess is their time. What would lower the price: a worker for a finished patch wrote 491K last night, and half of it was not the patch. With the search made and the trees built, 0.35M is enough for the workers of P, A, S, F and C. I do not count on it.

**A cheaper way that I do not take.** One agent could put on all nine patches, build the four trees and run the tests, in place of nine workers: about 3.5M tokens and two hours less. The curator's word is a worker and a skeptic for each piece ("creates the test, sees it fail, applies the patch, sees it pass, and then if the skeptic finds issues with it and fixes it, that's its role").

### The six questions

The first batch on the rewritten worker skill. Would the way it is cut leave one of the questions of `MEASURES.md` without an answer? Two of the six, nearly:

| question | in this batch |
|---|---|
| 1, asks the record first | can be counted for skeptics, who find defects. The workers have little occasion: their sections name the rows |
| 2, runs more than needed | **nearly none left.** `every-role.md`, `rung-patch.md` and `skeptic.md` ask for the same as the skill, so by the file's own rule it is dropped. The text for every agent repeats no rule of the skill's any more, as climb batch 45's did, so that it does not take the rest |
| 3, names its choices | **in part.** `every-role.md` and the returned field `decisions` ask for it too. And the choices of the ten pieces were made by the probe's workers on the old text: they do not count |
| 4, finds what no list names | can be counted, with two cares. A find under a section's "Where to look" is named by a list. And the rehearsal and the readers have taken eleven faults away before the skeptics come; the sections name the mends, since they stand in the patches. So the number of finds will be lower than in climb batch 45 whatever the text does. Compare the share instead: of all faults that were in the tree at the launch, how many did the skeptics find, and how many the review after them |
| 5, what got past all | can be counted. The code is of the old text, the looking of the new one |
| 6, where the text misled | can be counted. It needs the transcripts of the three agents before the launch too, which the run's folder does not hold: `before-the-launch.md` names them |

One condition: **nobody edits `.claude/skills/fortress-repo` on `main` between the launch and the landing,** or the agents of one run have read two texts.

## 4. The rungs


The pieces' own reports hold the design, the runs and the drafts for the record. A section says what a program sees, which commit, what the rung still has to do, and where the merges have shown a delicate place.

### E. The checker keeps the declaration that a call chose, and one function says where its code stands

**Wrong today.** The checker finds which declaration a method call, a field read or an assignment to a field runs, and keeps only its type. So the code generator searches again, in about a dozen ways and often by text. Where two of these places differ, a valid program dies compiled: a reference to an overloaded generic function as a value (R-1489, R-1717, R-1782), or to one with declarations of one and of two parameters (half of R-1420); a generic functional method with self second (R-594), or as a value inside its generic trait (R-1013); a method that an imported trait hands down (R-1696); a call over generic declarations that only their bounds tell apart (R-537); a call under a type assumption of a generic trait (R-1088). One runs the wrong declaration in silence: `one(p)` for `p: (ZZ32, Object) = (1, 3)` runs `one(x: Any)` beside `one[\T extends Any\](x: (T, ZZ32))`.

**Right after.** The nodes of a method call, a field read and a setter's call hold the chosen declaration, as a function call does. `Entry.of(declaration, place, instance)`, in `compiler/codegen/Entry.java`, answers the class, the name, the signature, the kind of call and the form of each parameter, and every writer of a method and every arm of a dispatch method asks it. The programs above run.

**What settles it.** P-204; P-191. For the silent case `Specification/advanced/overloading.tex`, "Declarations with Static Parameters".

**The patch.** The commit {commit E}, as `tmp/$SLUG/1-tests.patch` and `tmp/$SLUG/2-code.patch`. The report: explorations/perf-probes/entry/REPORT.md.

**Checks left.** None beyond the patch's own tests on your build. This tree has been built before the launch, both libraries with it: the class check has nothing new, and the patch's tests and unit tests pass.

**Where to look.** A call on a value whose type is a type parameter with a where clause: there the gate of climb batch 44b turned red, and this patch moves that code (`WhereVariableBoundReceiverCompiled`). A method that two imported traits hand down.

**Must not touch.** The searches that steps 4 to 10 of the report's section 5.2 take away. `MethodInstantiater`'s guess at an interface call.

**Points to report.** A class file of a library that changes beside those of the report. A program that runs another declaration than before, beside those of the rows. Each of the team's methods that goes, with the place where its idea lives on.

**Rows.** Closes 1489, 1717, 1782, 1696, 1013, 537, 594 and 1088, each with the test of the report's section 6 or of the merge's section 8.3. R-1420 loses its half on numbers of parameters. Notes on 1228, 1354, 1437, 724 and 1574, by the report's section 8.1. New rows: its drafts 1 to 3. F-473 is written anew.

### J. A check of the checked tree that counts, and a typecase of the right type

**Wrong today.** What the later phases may rely on in the checked tree is written nowhere. One assertion looks at seven kinds of node, and dies with a `ClassCastException` where it finds one (R-1479). A typecase gets the raw union of its arms' types. So `(a, b) = typecase x of ... end` is refused, 'Right-hand side has type OR((ZZ32, String),BottomType), but left-hand side is a tuple of 2 variables' (R-1765), and a function that a typecase answers cannot be called.

**Right after.** `compiler/TreeCheck.java` walks the tree after the check and after the desugaring, and asks each node what the report's section 2 lists. It refuses 375 of the 390 pairs of a rule and a kind. The 15 others stand in its list `OPEN`, each with its cause. A typecase has the join of its arms' types.

**What settles it.** P-204; P-191, since a wrong type would give a wrong number once numbers are unboxed. For the typecase `Specification/basic/expressions/typecase.tex`, "Typecase Expressions".

**The patch.** The commit {commit J}, as `tmp/$SLUG/1-tests.patch` and `tmp/$SLUG/2-code.patch`. The report: explorations/perf-probes/tree-check/REPORT.md. It holds three repairs that climb batch 45's rungs U and T made necessary: explorations/perf-probes/together/REPORT.md, section 8.2, points 1 to 3. Each has its test. And one mend made before this run, in `scala_src/types/TypeAnalyzer.scala`: an intersection is a subtype of a union that lists it. Without it the walk stopped valid programs with a clause's name of two types; its test is `TypecaseNameOfTwoTypesInUnion`.

**Checks left.** None beyond the patch's own tests on your build. This tree has been built before the launch, both libraries with it: the class check has nothing new, and the patch's tests pass, with `TreeCheckJUTest` and the four programs of climb batch 45 that rest on the three repairs, `ResultAtSubtypeArrowReturned`, `TypecaseClauseCoercedCompiled`, `TupleBranchesWiderBesideNumeral` and `TupleBranchesWiderElement`.

**Where to look.** A good program that the walk stops, with the words 'A defect of the compiler'. Nodes that a desugaring writes: comprehensions, big operators, setters, coercions in a tuple in a function.

**Must not touch.** The causes in `OPEN`: piece 13, designed in the report's section 6, takes them. `StaticChecker.java` beyond the patch.

**Points to report.** A valid program that the check stops, with the node. A cast that a class file lost or gained, beside those of the report.

**Rows.** Closes 1479 and 1765. Notes on 1481, 1489 and 1690, by the report's section 9. New rows: its two drafts, a case inside a case and an ascription inside an ascription. F-377 is corrected, and F-640's last choice, which names this very piece, is done.

### P. A native operation is a node of its own, and one table says which types cross

**Wrong today.** The parser turns a body `builtinPrimitive("...")` into an import of Java and a call under a made-up name, and four later parts take that name apart again. The rewrite misses a local function (R-865) and a component that imports a grammar (R-884). It picks the wrong one of two helpers of one name (R-885), refuses with words about the library's own transfer (R-886, R-849), and parses each such component three times (R-883). Which Java type stands for which Fortress type is written in four tables.

**Right after.** The tree holds a node `NativeOperation` with the operation's text, its arguments, the named helper and its types, from the first desugaring to the end, on both paths. One table, `compiler/NativeTypes.java`, and one rule in it, `NativeTypes.choose`, say which helper fits. The checker, walk, `import java`, the writer of the wrappers and the code generator read it.

**What settles it.** P-204, and P-58: how a binding is written, the named helper, and that each binding is checked. All three stay. The curator said yes to this piece on 24 December, at 20:06 UTC.

**The patch.** The commit {commit P}, as `tmp/$SLUG/1-tests.patch` and `tmp/$SLUG/2-code.patch`. The report: explorations/perf-probes/native-node/REPORT.md. It deletes `compiler/BuiltinPrimitiveRewriter.java`: see that no class of that name is left under `ProjectFortress/build`. The files under `nodes/` and `scala_src/nodes/FortressAst.scala` are generated: `git status` shows none of them changed after the build.

**Checks left.** None beyond the patch's own tests on your build. This tree was built and tested by the merge, on both paths (its section 8.4).

**Where to look.** A binding whose parameter is a type parameter, a tuple or a value of a trait. Two components that bind helpers of one name in one program. A program's own type with the name of a library's type, under walk (R-877).

**Must not touch.** The wrapper classes and the helpers that lie around another: piece 16, designed in the report's section 5, takes them away.

**Points to report.** A binding that is accepted now and was refused, or the other way round, beside the report's section 3. A message whose words change. Each of the team's methods that goes, with the place where its idea lives on.

**Rows.** Closes 865, 884, 885, 886, 849 and 883. R-877 loses its half on `JavaString`. A new row: the report's draft, `import java` with a boxed Java class. Its section 8 has the corrections of F-298, F-299, F-301, F-308, F-321 and F-519, and of the notes of R-368, R-845, R-1250 and R-1617.

### M. One plan of a class's methods in place of seven passes

**Wrong today.** Seven passes of `CodeGen.java` decide one after another which methods the class of a trait or an object holds. Each was added where a program had met a gap of the others. The shapes that no pass thought of are the rows.
- A wrong body runs in silence: a generic method that a subtrait narrows (R-1464), or at a narrower or wider bound (R-1688); one at the type's own static parameter (R-1675); an override at `Any` beside a narrower method (R-1729); a method of the first supertrait's conditional parent (R-1740); an overload at a where clause's type (R-1741).
- The call dies: a result narrowed to a static parameter (R-1623); a finder at a wider bound (R-1687); a method that the trait's api does not declare (most of R-1695); an imported functional method with a narrower result (R-1697); a generic method that a generic trait hands down (R-1354).
- The class does not load where two methods become one at an instance (R-1244).
- The compiler stops: a generic functional method beside a plain one (R-724), `override` over a static parameter (R-1106) or of a generic method (R-1230), a varargs method beside another (half of R-1086).

**Right after.** `compiler/codegen/ClassPlan.java` lists for one type each slot of its class, a name and a descriptor, and what stands there. It reads the checker's index and nothing that a pass wrote. `CodeGen.writePlanned` writes it. The seven passes are gone. The programs above run, and a varargs method is refused with a message where some arguments fit both declarations.

**What settles it.** P-204; `Specification/basic/traits.tex`, "Method Declarations"; P-45, for the choice on the arguments. The plan is the team's: `Papers/Dispatch/body.tex`, "Copy Inherited Methods and Assign Unique Integers" and the two sections after it.

**The patch.** The commit {commit M}, as `tmp/$SLUG/1-tests.patch` and `tmp/$SLUG/2-code.patch`. The report: explorations/perf-probes/class-plan/REPORT.md.

**Two of the probe's decisions stay as the patch has them.** Decision 7: where two methods of a generic type become one at an instance, the more specific one as written runs. That is the answer to review-queue item 720, decided on 25 December 2026 by the coordinator, and the curator has been told. It rests on the team's paper of 2012, by which the choice between two declarations is made on them as written (`Papers/Welterweight/inference.tick`, lines 9 to 17), and on their type checker, which judges a type once, with its parameters open. It is settled for this run. Walk refuses such a program, so the difference gets a row (P-209), with `compiler_tests/MethodsMeetAtInstance`. Decision 8, its third case: a program's own method that has by chance the name of a library's hidden one still replaces it, on both paths. `tests/XXXUnexportedMethodName` and the report's draft 2 hold it, and the rung for it is on the list after this batch (item 721).

**Mends stand in the patch that the report does not have.** They were made before this run, each with a test that is red without it. All lie in the two places where the plan judges: which of two declarations takes less, and whether the first supertrait's class answers already.
- `MethodChainMeetsAtInstance`. Three methods of one type in a chain, written `find(x: Object)`, `find(x: T)`, `find(x: S)` in `object Shelf[\S extends T, T extends Object\]`: at `Shelf[\Apple, Object\]` the first two become one, and the one written first ran, where `find(x: T)` is the more specific one. `ClassPlan.atInstance` gives its flags in the order of the declarations now, and `CodeGenClassWriter` holds the methods that give way until the class ends and writes them in that order. The class loader keeps the first, as before.
- `GenericMethodBoundsInOneType`, two generic methods of one type that differ in a bound, and `GenericMethodInsideAnother`, `m[\X\](x: X)` beside `m[\E\](x: Box[\E\])`: a call ran the wider one, in silence, where the landed code is right. The choice compares the instances now, and not the static parameters place by place alone (`ClassPlan.View.takesMore`; P-45).
- `DispatchOfFirstSupertrait`. A class wrote no dispatch where the class of its first supertrait has one that runs another declaration, in silence too (`ClassPlan.answeredBy`, `passesOn`).
- `GenericMethodBoundsBesideInherited`. Two generic methods whose bounds alone differ, beside an inherited third: a call ran a wider one. The landed code does the same. One dispatch template answers the finders of both sets now (`OverloadSet`).
- `FunctionalMethodAtSwappedInstance`. A functional method inherited at an instance of its trait overflowed the stack beside the object's own. The landed code dies in the same way. The repair is in the checker, `STypesUtil.makeSpecialArrowFromFunctionalMethod`.

Five expected failures came with them, each with its cause in the test: `XXXFunctionalMethodChainMeetsAtInstance`, `XXXFunctionalMethodMeetsNarrowerResult`, `XXXUnexportedMethodBesideSupertrait`, `XXXOverrideBesideOwnNarrower` and `XXXUnexportedMethodBesideExported`.

On the last tree of the stack, with all mends in it, `class-plan/compare.sh` finds nothing new over both libraries and the rows. Over the suites it finds 17 differences, each with its reason in explorations/compile-ladder/plan-46/before-the-launch.md. All 397 test files of the one library pass.

**Checks left.** None: the rung applies the patch and runs its tests on its own build. The search is made: `class-plan/compare.sh suites` has asked the plan of every program of the suites, 25,880 slots, and the gate before the launch ran them all. This tree has been built before the launch with the mends in it, both libraries with it: the class check has nothing new, and the patch's tests and the mends' pass, 81 of `compiler_tests/`, 6 of the one library, and walk's.

**Where to look.** Random hierarchies found six of the mended faults: explorations/compile-ladder/plan-46/hierarchies/many.sh makes them, with the answer to each call in the program. They have no size, boolean or operator parameters, no self-typed traits, no fields or getters and no varargs. By hand: a type with two parameters that inherits one of two methods that meet, or two of three. Conditional supertraits. Fields and getters among the slots. A trait of one component, a subtrait in another, an object in a third.

**Must not touch.** The names of methods and finders (R-1389, R-1212). `STypesUtil.reachedOverloadings`. `functionalForwardingMethod`, `forwardToMember` and `forwardToPrincipal`. The arms with another number of parameters (R-1310).

**Points to report.** A method that a class lost or gained and that is in no group of the report's table. A program that is refused anew. Each of the team's methods that goes, with the place where its idea lives on: the report's section "How far the switch is" has the list.

**Rows.** Closes 1464, 1623, 1675, 1687, 1688, 1697, 724, 1106, 1230, 1244, 1354, 1729, 1740 and 1741. R-1695 stays open for one shape: a method that the api does not declare, beside one of its name that the api does, has no body in another component's object. `XXXUnexportedMethodBesideExported` holds it, and a narrower line of `known.tsv`; the other shapes of the row are repaired. R-1696 is E's. R-1086 loses the half where no arguments fit both; R-1724 is a refusal with a message now; R-1792 stays open with a new claim, refused at the compile with that message. Notes on 1257, 1264 and 1389. New rows: the report's drafts 2 and 3, and walk's refusal by decision 7. Nine entries of FACTS name a pass that is gone: F-338, F-378, F-400, F-436, F-455, F-490, F-561, F-563 and F-584. The lines of R-1623, R-1696 and R-1697 leave `known.tsv` with this patch, and R-1695's gets narrower. New rows for the defects that the landed code has too: closed at once, with `FunctionalMethodAtSwappedInstance` and with `GenericMethodBoundsBesideInherited`; open, with four of the expected failures above: functional methods in a chain that meet at an instance overflow the stack (siblings R-1244, R-1389); a call of two functional methods that meet and answer different types dies, `NoSuchMethodError` (R-1244); of two methods that no api declares, a trait's and its subtrait's, an object of another component runs the wider (R-1695, R-1264); the checker refuses as ambiguous a call that an overridden method and the object's own narrower one take (R-1760, R-694). A note on R-1389: where the object repeats a generic method with a narrower `where` bound, the wrong body runs in silence.

### A. One evaluator of a call's arguments in place of five methods

**Wrong today.** Five methods of `CodeGen.java` each evaluate the arguments of a call a little otherwise, and six fields tell one what another left on the stack. What a program sees of it: an overloaded function's name as an operand, a varargs argument, a tuple's element or a first value stops the compile, though its declared type chooses a declaration (what is left of R-1420); a generic operator at a pair dies (R-1056); a bracketing operator with one parameter stops the code generator at two operands; the operands of `<|f(), g()|>` run one after another.

**Right after.** `evalArguments(x, args, at)` takes with `Taken` what the called method's parameters ask, leaves one value for each, and answers what it left. A function's result goes through the same place. The fields are gone.

**What settles it.** P-204; P-191. For the operands `Specification/basic/expressions/operator-app.tex`, "Operator Applications": they are evaluated in parallel.

**The patch.** The commit {commit A}, as `tmp/$SLUG/1-tests.patch` and `tmp/$SLUG/2-code.patch`. The report: explorations/perf-probes/one-evaluator/REPORT.md. Its rule for the cast, `castFor`, is C's `Conversion.convert` in the end: do not refine it here.

**Known to pass on the base build in part:** `ThrowInTupleCompiled`, `ResultAtSubtypeArrowReturned` and `OverloadedFnValueReturned`. Climb batch 45 brought them, and this patch adds cases. The cases of this patch fail there.

**Checks left.** None beyond the patch's own tests on your build. This tree was built and tested by the merge (its section 8.4). The search is made: the programs with a varargs operator, a bracketing operator such as `<| |>`, or an overloaded function's name where a value stands. The merge ran those of `compiler_tests/` and `one_library_tests/`, and the gate before the launch all.

**Where to look.** Effects in operands that ran in order until now, at four threads: `<|f(), g()|>`, a varargs operator, a tuple of a varargs call. A spread argument.

**Must not touch.** How arms are forked, joined or run in line. `Entry`: `Taken` is made from the call's domain still, and a later step makes it from the entry.

**Points to report.** A program whose operands ran in order and whose output changes. A class file that differs by more than casts and stack frames. Each of the team's methods that goes, with the place where its idea lives on.

**Rows.** Closes 1056. R-1420 names what is still refused after E and this piece. A new open row: a function expression whose result is a pair with a throw, with `XXXThrowInFunctionResultTuple` (explorations/perf-probes/together/REPORT.md, section 7.4). The report's open draft 4 needs none if C is in the run, which closes it. Its section 6.2 has the corrections of F-350, F-390, F-473, F-507, F-561, F-613 and F-636, and of R-1475.

### R. The run time without the compiler, and a result whose type is a union

**Wrong today.** A program compiled against the one library loads 1,024 classes of the compiler's syntax tree before its first line, since the loader takes a few names from the compiler's table. And a function whose result is a union or an intersection does not run: `VerifyError: Bad return type` (R-365), `indexOf` in a grid and `(#3) CMP (#4)` (R-1562), an overloaded function captured by another, 'Unable to read serialized data for Intersection' (R-1421).

**Right after.** The run time names no class of the compiler, the checker or the tree, and `RunTimeAloneJUTest` refuses one that does. `Stamping.stamp` makes an instance's class from the template's bytes, and loads nothing. The JVM type of a union or an intersection is `Object`, in a declaration as in a call, and a template keeps the type until it is stamped. The programs above run.

**What settles it.** P-204; P-198, since the unboxing changes a class where it is stamped.

**The patch.** The commit {commit R}, as `tmp/$SLUG/1-tests.patch` and `tmp/$SLUG/2-code.patch`. The report: explorations/perf-probes/runtime-alone/REPORT.md. `ManglingClassWriter`, `ManglingMethodVisitor` and `SignatureParser` move to `runtimeSystem/`. The last is the team's: the move keeps its history, `git log --follow` shows it. `FValueHandle.java` and `TransactionRecord.java` stay (P-210).

**Checks left.** None beyond the patch's own tests on your build, with `python3 -B explorations/coordinator/tools/link-check/test_link_check.py`, whose reader this patch changes for the gate's class check. This tree has been built before the launch, both libraries with it: the class check has nothing new, and the patch's tests pass, 13 of `compiler_tests/`, that of the one library, and `RunTimeAloneJUTest`, `StampingJUTest`, `CompiledNameJUTest` and three more unit test classes.

**Where to look.** A union that names a static parameter, in a method of a generic type, in a closure in it, and as a parameter's type and not a result's. A `typecase` on such a value.

**Must not touch.** R-559 and R-1472, the descriptors of an intersection and of a union of three: a small rung after this batch.

**Points to report.** A class of the compiler that the run time still reaches in another way than by its name. A class file that changes beside the sixteen jars of the report's section 3.

**Rows.** Closes 365, 1421 and 1562. A new row: the report's `OprArmOfOwner`. R-559 and R-1472 get their causes. The corrections of F-385, F-558, F-521 and F-536 and the three new facts: the report's section 10.

### S. Every error of a compile

**Wrong today.** The check of a component ends at the first step that finds an error, and the code generator at the first declaration that it refuses. So a programmer repairs one error to learn of the next. Twice the error that is told is the wrong one: a call is called ambiguous, and the pair of declarations that makes it so is not named (R-1286); an override's refusal is never reached (R-1292). The two tools that count the checker's errors work on a patched copy of the compiler, which goes stale.

**Right after.** `StaticChecker.STAGES` lists the steps, each with what it needs. A step whose needs are met still runs. An error that can come from an earlier one is not shown. The code generator notes each refusal and goes on. The two tools listen to the compiler as it is, and the copies are gone.

**What settles it.** P-204: one function, `Shell.useSettingsOf`, gives each command its settings. For the rest plain sense: every compiler of a language that you know does so.

**The patch.** The commit {commit S}, as `tmp/$SLUG/1-tests.patch` and `tmp/$SLUG/2-code.patch`. The report: explorations/perf-probes/all-errors/REPORT.md. Four tests expect more errors than before, and its section 4 has the reason for each. It deletes files under `explorations/coordinator/tools/distance/`, `checker-count/` and `after-repair/`, all the revival's.

**Checks left.** None beyond the patch's own tests on your build and the tools' own two, `checker-count/test_run.py` and `distance/test_classify.py`. This tree was built and tested by the merge (its section 8.7). The search is made: every program that is refused. The merge ran every expected failure of both compiled folders and walk's 388 refusals, and the report compared the texts that the old and the new compiler print for 1,675 programs.

**Where to look.** An error that is hidden as a follow-up and is none. No comparison so far can show it: the old compiler stopped before it, so neither prints it, and a count looks right. So take it by its text. Read the rules in `scala_src/typechecker/FollowUps.scala`, and for each write a program with one error that the rule hides rightly and one that only looks like it. Then take some twenty of the suites' refused programs with more than one error, or two put together. Mend the first error in a copy, compile again, and set the texts side by side: each error that is new in the second was hidden in the first, and has to follow from the one that you mended. Beside that: an error in an api that a second component imports, and a program that was refused and now compiles.

**Must not touch.** The refusals of the code generator that come as an exception with a Java trace: the report's section 1, "What is left open".

**Points to report.** An error that is told no more, beside the report's follow-ups. A test of the team's whose expected text changes, beside `XXX0v`.

**Rows.** Closes 1286 and 1292. The corrections of F-42, F-53, F-111, F-295 and F-408, and the lines for the skill's part on the count stage: the report's section 7.

### F. What a component publishes of its classes, and a run that refuses parts that do not fit

**Wrong today.** A compiled program can stop for good: a component's class is not initialized before the program's `run`, so a numeral's place in it is filled at its first use, while others wait for the class (R-1797). A class file depends on which jars happen to lie in the cache (R-1610). `fortress run` starts parts that were not made for each other, and they die later with a `NoSuchMethodError`. For fear of all this a build empties the caches.

**Right after.** A component publishes the headers of its types' classes, and other components' code asks for them and opens no jar. A run compares its parts before the first statement, and refuses those that do not fit, by name. The imported components are initialized before `run` again. A build empties no cache.

**What settles it.** P-211. For the order `Specification/basic/components/source-code.tex` and F-348: the components that a program imports are initialized first.

**The patch.** The commit {commit F}, as `tmp/$SLUG/1-tests.patch` and `tmp/$SLUG/2-code.patch`. The report: explorations/perf-probes/facts-fields/REPORT.md, and for the form on this tree explorations/perf-probes/together/REPORT.md, sections 8.8 and 8.9. Two of its decisions the curator has heard of: the words of the message, and that the common class of two stamped classes stays `java/lang/Object`, an exception to P-200.

**Checks left.** For the worker none beyond the patch's own tests on your build: the merge built and tested this tree. For the skeptic one, and it is worth more time than in the other rungs: this patch changes the build and the caches on which each later worktree runs, and no test of the suites builds twice. Two builds back and forth in one tree, with nothing emptied. Build, compile and link three programs, one with a native helper and one on the one library. Change one line of the code generator, build, run the old program without a new link, compile a part of it alone, link, run. Take the line back, build, and do the same. Each run either works or names what does not fit, and no class of the other build runs. Then the same with an edit of an api. Then what a rung does to a tree: seed a worktree from the base build by `seed-worktree.sh`, apply a change of the compiler, build, and run a program of the gate's step 7 and a test through `junit.sh`, first without `library-build.sh` and then with it. Look at what `library-build.sh` takes away while a second program is being linked. And the program `SlowPlace` of the review, section "The programs", once at four threads under a limit of 60 seconds.

**Where to look.** The order in which imported components are initialized, where two import each other. A run while a compile writes into the same folder. `library-build.sh`, which takes the names of another build's code away.

**Must not touch.** `StoreSweep`, which keeps four generations: it is on the list after this batch.

**Points to report.** A program that is refused at its start and that ran before. A step of a script or of the gate that counted on empty caches. How much a worktree's two caches folders hold after your builds.

**Rows.** Closes 1610, with the test `ComponentFactsJUTest.testAClassFileIsTheSameWhateverJarsAreThere`. Closes 1797 too, the program that stops for good, with `NumeralPlaceFilledBeforeRun`: the report's draft row is the same one. The corrections of F-100, F-589, F-630, F-521, F-537, F-348, F-354 and F-404: the report's section 8.

### C. Whoever compiles an expression says what is wanted, and is told what was left

**Wrong today.** Each method of the code generator leaves a value on the JVM's stack, and whoever asked casts it, by eight functions with a rule each. A call with an `if` of two pairs, one element of which needs a conversion, runs the wrong function in silence: `g(if k = 1 then (k, 2) else (3, k) end)` runs `g(p: (ZZ64, ZZ64))` in place of `g(x: Any)` (R-1796). A `try` or an `atomic` block as an argument or an operand does not compile (R-322, R-526). A call of a closure that never returns, as a function's value, does not load. An assignment to a variable that an api exports is dropped where nothing reads it before.

**Right after.** `compile(e, wanted)` answers what is left, and `Conversion.convert` makes of it what is wanted: the one place that converts and casts. Each of the 28 kinds of expression is one method. A block that has a handler starts with an empty stack. `runtimeSystem/Slots.java` says in which local a parameter lies. The programs above run.

**What settles it.** P-204; P-191: the bare `double` becomes one more form there. For the call `Specification/basic/conversions-coercions.tex`, "Coercion Resolution".

**The patch.** The commit {commit C}, as `tmp/$SLUG/1-tests.patch` and `tmp/$SLUG/2-code.patch`. The report: explorations/perf-probes/place-and-form/REPORT.md, and for the form on this tree explorations/perf-probes/together/REPORT.md, sections 8.10 to 8.12. It takes the place of climb batch 45's `castResult`, `needsCastTo` and `heldAt`, and of A's `castFor`.

**Four mends stand in the patch that the report does not have.** They were made before this run, each with a test that is red without it.
- `OneLibraryForbidClause`. A `try` with a `forbid` clause did not compile against the one library any more, 'Not in the trait table: ForbiddenException'.
- `TypecaseInClauseNoMatch`. A typecase without an `else` that stands in another's clause ran its last clause on a value that none matches, in silence. It throws `MatchFailure`. On the base build its compile stops.
- `TypedTupleBindingUnlikeBranches`. Names with types, bound to an `if` of two unlike pairs, stopped the compile, as fields and at the top level too. That is so on the base build.
- `JoinConvertedBesideWiderDeclaration`. The rule by which an argument with numerals chooses among declarations. The probe's piece let every join of pairs rank as a coercion, and so spoiled calls that are right on the landed code: `g(if k = 1 then (1, 2) else (3, 4) end)` ran `g(x: Any)`. Now it asks whether a typed value in the argument needs a declared coercion, whatever the argument's form: an `if`, a `try`, a `typecase` or a written pair (`Functionals.coercesTyped`). `XXXNumeralJoinAtOverloadedFunction` has climb batch 45's message again.

**Known to pass on the base build:** `DispatchArmNarrowerResultCompiled`, `GenericMethodAtTwoNumerals`, `NumeralPairAtWiderType`, `ThrowTraitValueCompiled` and `TypecaseInTypecaseCoercedCompiled`, by climb batch 45 or a piece beneath. Five tests of the patch show it alone: `ClosureNeverReturnsCompiled`, `AssignImportedUnreadCompiled`, `OverloadedFnValueInBranch`, `BranchesCoercedAtArgument`, `AtomicBlockLaterArgument`.

**What stays.** `g((1, 2))`, a pair of numerals written as the one argument, runs `g(x: Any)` beside `g(p: (ZZ64, ZZ64))`, on both paths, where P-173 asks for the pair's (R-1705, R-1558). It is for the first rung after this batch.

**Checks left.** None beyond the patch's own tests on your build. This tree was built and tested by the merge (its section 8.12). The search is made: this patch changes every kind of expression, so it would be every program. The merge ran 1,058 files of `compiler_tests/` and 458 tests of the one library on it, every expected failure among them, and the gate before the launch all. Choose no more.

**Where to look.** A value that waits on the stack while a `try`, a `label` or an `atomic` block is compiled, in every place that evaluates two things: a comparison chain, a string's parts, a field's assignment, a generator's bounds. A value held at a type above the one wanted, where `Conversion.holds` says that no cast is needed.

**Must not touch.** The loads of the dispatch methods (the report's section 7). `Functionals.preDefault`.

**Points to report.** A cast that a class file lost and that a verifier or a caller needs. A call that runs another declaration than on the base build, beside those of `BranchesCoercedAtArgument` and `JoinConvertedBesideWiderDeclaration`. Each of the team's methods that goes, with the place where its idea lives on.

**Rows.** Closes 322, 526 and 1796, the last with `BranchesCoercedAtArgument` and `JoinConvertedBesideWiderDeclaration`. New rows, closed at once: the first three drafts of explorations/perf-probes/together/REPORT.md, section 8.11, since the fourth is R-1796; and two for `TypecaseInClauseNoMatch` and `TypedTupleBindingUnlikeBranches`, whose defects the landed code has. R-1769 stays open as it is. The corrections of R-559, R-1669 and R-1472. What the report says of rows that climb batch 45 or R closes is done: once is enough.

## 5. What it leaves out, in order for the batch after

By the curator's word all of this moves behind the ten. The order is mine: first what gives a wrong answer without a word, then what is ready, then what needs a look.

**Ready, a rung each**

1. **A written pair of numerals chooses as numerals alone do** (R-1705, with walk's R-1558, and R-1769), on both paths, with one walk over an argument's tuples (the review's 8 and 9). First, since a wrong function runs in silence. Under walk that is so for a branch of numerals too, which the compiled path has right.
2. **Walk's half of 720:** the more specific one as written runs, at the instance too, with the sentence in the specification.
3. **A library's hidden method and a program's method of the same name** (item 721), on both paths. The team's text settles it (`compile-ladder/plan-46/ask-720.md`, its last section).
4. **The descriptors of an intersection and of a union of three** (R-559, R-1472, and the generic half of R-339): two classes of the run time and one method, small.
5. **The caches' generations:** `StoreSweep` keeps one of another build and not four. A few lines, about 300 MB for each worktree.
6. **One answer to "is this api the library's"** (the review's 10).
7. **Rung K,** four answers of the checker on references and operator parameters (`wip/plan-45b`, its section 4, K), as filler.
8. **The two rungs of the tests' move onto the one library** (`compile-ladder/plan-46/probes/tests-move/REPORT.md`, section 2.2). They touch hundreds of test files and nothing else, so they go beside rungs that bring few tests.

**Designed by the ten, not built,** a rung each: steps 4 to 10 of E's section 5.2, the remaining searches; piece 13, the 15 open kinds of J's check; piece 16, native calls without wrappers; the loads of the dispatch methods (C, section 7); decisions 9 and 10 of M's plan.

**A look first**

9. The eight rows on `fortress api` (R-1783 to R-1790), together, or the tool says what it does not write.
10. A write that a numeral's conversion makes is lost under walk where an `atomic` block throws (`FillFirst`, with R-1751). A row first.
11. When a numeral's conversion runs, after the curator's answer.
12. The dead code: eight pieces may go, six are worth finishing (`perf-probes/dead-code/REPORT.md`), with a dozen methods that the ten leave without a caller. Decided on 25 December: `coordinator/PLAN.md`, "The team's unused code".
13. R-1683, R-1685, R-1689, R-1693, R-1694 and R-1698.
14. What the whole gate and the readers found and did not mend. `opr[_:TrivialOpenRange]` in the api of `ZeroIndexed`, one line of `Library/FortressLibrary.fsi`, which repairs the library's case of R-1695; a user's own such trait waits for R-1264. An arm with a `try` that doubles its code at each nesting. A function beside an imported constructor of its name, which stops the compiler. The elements of a returned tuple, which walk leaves as they are. A `case` in a clause of a `case`, refused, whose cause is that of C's mended typecase, in `CaseExprDesugarer`. The four new rows of M's expected failures, each with its mend in the reader's words in the test. For the first, `BAlongTree.Instance` keeps the template's name too, on the hot path of each generic dispatch. For the unexported method beside a supertrait it is the third case of decision 8, so it goes with number 3 above. Each without a row gets one at the batch's record.

**Then the unboxing** (`explorations/representation-design/00-rungs.md`), for which the ten are made.

What the gated tests owe the review is here already. Its first program's wrong case is in `BranchesCoercedAtArgument`. Its second fault is held by `NumeralPlaceFilledBeforeRun`, which sees the order and needs no limit of time.

## 6. Decisions of this record

Each is mine, on the evidence named. Those that the curator may want to turn round stand in section 1.

1. **The rehearsal comes before the rungs.** The other way was the batch's own gate alone. It would find the same, at night and at five times the price of a fault.
2. **Piece 6 lands before the launch,** and is no rung ("The stack"). The other way: a tenth rung.
3. **A rung for each of the nine, with a worker and a skeptic,** by the curator's word, though one agent for all would be cheaper (section 3).
4. **The second look at M and C is a reader before the launch,** not a second skeptic. The other way needs a change of the script, and a find of it would come after others have built on the piece.
5. **Each rung lands only with those beneath it.** Climb batch 45's plan let the others go on without E, by a prepared tree. With ten pieces nobody has built such trees.
6. **The failing runs are made on the base build,** which holds none of the pieces, since a build of each tree without its own piece would show the same.
7. **No timing** ("What is not measured").
8. **The chain of three methods is repaired before the launch,** though the probe took it for a limit: it turns a loud failure into a quiet wrong answer. So M's rung applies its patch and does nothing else.
9. **The readers' finds stay out of the rungs' sections,** for the six questions.

## 7. What I am least sure of

As it stands after the Fable review, the least sure first.

1. **The time and the price of a rung.** They rest on one finished patch, N, whose code was some hundred lines. S, M and P are four to ten times as long to read. So the run is told as 10 to 13 hours.
2. **The mends after the rehearsal.** The tree that is launched is not the tree that the whole gate saw: eleven commits came after it, three of them in the checker. What ran on it stands under "Before the launch", point 5. The batch's own gate is the first whole one.
3. **Everything falls with E or J.** I hold a refusal for unlikely, since a skeptic mends and seldom refuses, and the rehearsal has run. The stop before the gather saves the price of a gate, not the night.
4. **Whether nine workers earn their price.** They repeat what the merge has shown, but for the failing runs. I follow the curator's word.
5. **How the two settled files behave** if `main` gets another edit of `gather.md` or `known.tsv` before the launch. `stack46.py` settles by two rules, and says which files it settled. Read its output.
6. **The disk,** until it shows 25 GB free.

## What this rests on

The report of the merge (`perf-probes/together/REPORT.md` at `dbfff2dfbe`, section 8) and the ten pieces' reports; `reviews/batch-45-review.md`; `perf-probes/dead-code/REPORT.md` on `origin/probe/dead-code`, section 5; the plan of climb batch 45's second run, `wip/plan-45b`; the script, its manual and the roles' files at `4313910295`; the times and tokens of run `wf_07d73956-493`, from its transcripts. Tried for this plan: the stack on `main`, with and without each piece, on git's objects alone; the two commits of `wip/process-46` with the script's scenarios; piece 6's check on the main tree's two libraries; a build of all ten in `/home/user/fortress-ten`, both libraries with it, 10:11 to 10:17 UTC; the programs of `ask-720.md` on it and on `/home/user/fortress-base45`. No suite, no gate and no timing ran.
