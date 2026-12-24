<!-- The climb batch workflow as rebuilt on 2026-12-23: its first page says what the workflow is now, what was measured and what is left. Behind it the study that the rebuilding rests on: how the workflow came to its shape, the constraints that hold it, once each with reason and source (section 2, which still binds), what was only order, the defects of the old workflow, where its time went, what was tried before, the decisions (section 8), and what climb batch 43 and the day added (section 10). The seven reports under it, the notes of the build and the study of step 7 in one JVM lie in evidence/ beside it. -->

# The climb batch workflow: rebuilt on 23 December, and what holds it in its shape

## Where it stands

**The rebuilt workflow is on `main`** (`4d3242c945`, 2026-12-23). Climb batch 44 is its first batch. Its manual is `coordinator/climb-batch-workflow.md`; how it was built, step by step, is `evidence/10-build/NOTES.md`.

**What it is now.** The order of the work is the old one: changes side by side, each with a worker and a skeptic, then the merge, the gate, the landing. What changed:

- **The record is written beside the gate,** no longer before it, and the review of the whole change follows it there. Neither waits for a test.
- **Each role's instructions are a file,** in `coordinator/batch-roles/`. A corrected file reaches every agent that starts later, also in a run under way.
- **The gate trusts the incremental build and checks it once:** both libraries are compiled again from nothing, beside the suites, and the class files compared byte for byte. A difference is red (P-211).
- **The count, the distance and the compiled microGPT check run beside step 7,** no longer after one another at the end.
- **A repair repeats only what it can change.** If only test files changed, those tests run again.
- **The gate's judge may clear a red line** that it can show to be no fault. Then nothing changes and nothing runs again.
- **A program of the batch that never ran is red.** Code that changed after the gate, and that no run answers for, holds the push.
- **A wait is one script,** `coordinator/tools/wait.sh`, which refuses a second wait in one message.

**What was measured.**

- What an agent reads as its instructions: a worker's from 26,400 characters to 15,700, a skeptic's from 27,900 to 13,800. The script went from 288,700 to 88,700, the manual from 107,700 to 30,100.
- **Step 7 in one JVM:** 16 minutes for all 496 programs, at a load of 15 to 20, where the gates before took 52 (`../../coordinator/evidence/climb-batch-44-rehearsal.md`). That is with the store of components and the checker's kept answers under it. The driver landed with climb batch 44's run 1.
- **Four agents at once fit** the memory (section 7; climb batch 43's run 1).
- **A stopped run goes on** without repeating a finished agent, as long as no message changes; the number of lanes may differ. Five trials (`evidence/10-build/NOTES.md`, section 9).
- **The new tools on a real tree:** all ran in the rehearsal. The library from nothing equals the incremental one after an edit, 0 of 4,061 class files different. One defect was mended: three tools took the container's old JDK (`e2f37189e0`).

**What is left.**

- The first whole gate by the new `gate.md` is climb batch 44's. How long `testFast` takes with the other jobs beside it is not measured.
- With run 1 of climb batch 44 landed the driver of step 7, the store that tells a stale entry, so that the gather's `touch` is gone, and `testFast`'s longest track first. The places that still empty a caches folder go one by one (`evidence/10-build/NOTES.md`, section 6), the build's own only once `run` checks that a program's parts fit together.
- The work between two runs is measured after climb batch 44 (8.15).
- What the study did not look at is section 9.

**How to read the rest.** Section 2, the constraints, still binds whoever changes the workflow. Sections 1 and 3 to 7 describe the workflow as it stood on the morning of 23 December; what became of its defects (section 4) is in `evidence/10-build/NOTES.md`, sections 1 and 6. Section 8 holds the decisions, section 10 what the day added.

## 1. The answer, as the study gave it on the morning of 23 December

A climb batch is a set of changes that agents make side by side and that land together. One such change is called a rung. The gate is the one full run of the tests on the merged code, before it lands. The record is the project's written memory: the facts, the list of known defects, the plans.

**How it got its shape.** On 17 September eight rungs ran one after another, each with its own full test run. That took 8 hours 37 minutes. In the afternoon the coordinator proposed one test run for several rungs. The curator agreed, because each rung still brings its test. In the next two days the coordinator wrote the rest into one script: merge, review, gate, landing, in a row. No text says why all of it must be a row. One place in it has a written reason: the two large test suites delete the same folder.

Then the end of the batch grew. Each new check answered a real gap. Nobody asked what a check would cost once it had grown. The clearest case is the gate's step 7, which compiles and runs the interpreter's test programs. In November it ran 197 programs in 8 minutes, in two queues side by side, one for each of our two libraries. The curator asked that it grow, and it did. On 19 December a rung moved 107 programs from one queue to the other. Now one queue holds all but three programs. They run one at a time, and the step takes an hour. Nobody decided that.

**Where the time goes.** Making and checking the rungs took about three quarters of each of the last five runs. That part is as long as the agents' work divided by the number of agents at once. For three months that number was two. Now it is four, and rung workers have never run at four.

The end of the last batch took 168 minutes, against about 65 in early October. The merge with the record took 53, the gate 105, the landing 10. For most of the gate one test process ran, and it used less than half of the machine. In each of the last five runs, one to two hours went to work that waited only because it stood in a row. The machine sets a floor: this gate's work, spread perfectly, would still need about 50 to 57 minutes. That is an estimate.

**What holds the parts in place.**

- The tests must run on the code that lands. So the code is merged and committed first, and nobody changes it before the push.
- Compiled results lie in folders that have no lock, the caches. Two programs in one folder can spoil it. A result from before a repair can pass for one from after it. Mostly nothing shows.
- In the main copy of the repository one agent at a time may write and commit. A stopped agent starts again with its first instructions, and takes every unfinished change that it finds for its own.
- All programs together may use 13.35 GB of memory. On 20 December eight agents at once passed that. The system killed at least 18 programs, and in more than two hours no rung finished.
- Agents get cut. In 27 of 74 runs at least one had to start again. So each long step must be able to go on from where it was.

**What is free to move.**

- The record can be written while the gate runs. No test reads it. Three conditions: one agent commits at a time, each knows its own unfinished work after a stop, and the few pieces that belong to the code, such as a defect's number inside a test, are done first.
- The programs of step 7 can run several at once, each group in a folder of its own.
- Step 7 compiles the large library again, 8 minutes, though the first test suite has just done so. Seven such builds were compared, in two states of the code, and each state gave the same classes every time. What a shared build gives up is a second chance to see a compiler fault that comes and goes by chance. That mattered twice. Both causes are repaired.
- Three checks at the end stand alone for no reason that still holds, or for a weak one: the count of the type checker's errors, and two runs of microGPT, our model program. The microGPT runs hold nothing back, yet the push waits for them.
- The two large suites cannot overlap as they are built.

**What is broken today.** One hole can pass a wrong result as green. If a repair changes the compiler in the middle of a batch, the second gate works in the first one's folder. Step 7 then takes the library that the old compiler made, and tests the repair on it. Three times the agent cleared the folder by its own care. No instruction says so. A run launched tonight has this hole. A second one bites tonight too: if step 7 stops among the batch's own new test programs, the gate stays green and nobody is told. Section 4 has these and the others.

**What we do not know.** How much faster step 7 gets with several programs at once, and how near its slowest program then comes to its time limit, was measured since: a third, and half the limit (section 10, 7). Whether the memory holds four workers. Each has a small test, in section 7.

## 2. The constraints

How to read. The first part holds what cannot be otherwise as things are built. The second holds costs to weigh. The third holds rules whose reason is gone. "Held by" says whether a tool enforces it or only a sentence. "By reading" means that the code says so and no run shows it.

The sources. `01` to `07` are the seven reports in `evidence/`, by their first numbers; `evidence/README.md` says what each holds and gives the curator's words. "Script" is `explorations/coordinator/climb-batch-workflow.js` at `b81a4e33d7`, and "manual" the `.md` beside it. "`run.sh`" and "`judge.py`" are those of `explorations/coordinator/tools/suite-compiled/`. "Driver" is `explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh`, which `run.sh` copies and runs. "The coordinator's skill" is `.claude/skills/coordinator/`. `R-`, `F-` and `P-` numbers are rows of the gap ledger, facts and the curator's decisions. Paths that begin with `coordinator/`, `compile-ladder/`, `reviews/` or `perf-probes/` lie under `explorations/`. `tools/` is `explorations/coordinator/tools/`, where the batch records, `CLIMB-BATCH-<N>.md`, lie one folder up. `evidence/` is beside this file. The path of a Java file starts at `ProjectFortress/src/com/sun/fortress/`. Times are of climb batch 42d, on 4 CPUs at 2.10 GHz, unless a line says otherwise.

Some words. A wrong green is a gate that passes code that it should refuse. The one library is the interpreter's large library, which compiled programs will all use one day. The prelude is the compiler's own small library, which that day removes; the project calls that day the switch-over. The fourteen are the one library's compiled components. The gather is the stage that merges the rungs and writes the record. The landing is the last stage, which the script calls the commit stage. A skeptic is the agent that checks a rung after its worker. The checker count and the distance are two stages of the gate that count the type checker's errors on the one library.

**Settled by the curator on 2026-12-23**, so not open below: the one full gate at the end of a batch stays, with every test in it. Slow serial parts are to be shared, "But not compromise integrity". Writing the record never changes code. A batch's rungs are fixed at its planning. The roles' texts move out of the script into files (`explorations/coordinator/PLAN.md`, "The roles' texts out of the batch script").

### 2.1 What must hold

#### The code that is tested is the code that lands

**1. The merged code is committed before the gate starts.**

- Why: step 7 finds the batch's own programs by `git diff <base> HEAD` (`run.sh:57`, `:69`), while the suites read the files on disk. Two states would be judged as one.
- If broken: a changed program is not tried, or two steps judge two texts of it. Nothing shows.
- Held by: the order of the script, in which the gate waits for the gather (script:2450, 2479).
- What it does not ask: the gate's instructions take nothing from the gather's result. They are built from the plan and the list of approved rungs (script:2479).
- Source: `03`, 10; `02`, 8.

**2. From then to the push nobody changes what the gate reads.**

- What it reads: `ProjectFortress/`, `Library/`, `build.xml`, `bin/` and `default_repository/configuration`. Under `explorations/`: step 7's list, its runner and its driver, the tools of the count and the distance, `gate-functions.sh`, the machine script, and the last landed tables. No suite and no unit test names a file under `explorations/` (searched again for this report).
- Why: on 28 September a probe's measurement in the main copy was stopped when the gather's commit changed the library and the gate rebuilt the tree (`evidence/04/main-tree-commits-beside-the-gather.md`).
- If broken: a green gate of a tree that is not the one that lands.
- Held by: for the review and the repairs, the script. Each returns the paths that it changed, and the script starts the gate again for a path that a step reads (script:1399-1406, 1685, 2507-2513). Its list lacks `bin/` (defect 8). For everyone else, a sentence.
- Source: `04`, 6 and 8; `03`, 18; the build's list, `build.xml:405-430`.

**3. Step 7's list stays one text from the step's start to the landing.**

- Why: `run.sh` reads the list at its start (`run.sh:62`, `:80`), and `judge.py` reads it again at the end (`run.sh:105`, `judge.py:122`). Then the commit stage writes step 7's new list over the file (script:1946).
- If broken: a program added in between is "MISSING", red. An edit made after the step is lost without a word. By reading.
- Held by: nothing. None of the seven reports names it. It binds whoever writes beside the gate, since the list lies under `explorations/`, among the record's files.
- Source: the code, read for this report.

**4. No step uses a result that was made before the last change of the code.**

- Why: compiling a program never rebuilds a library component that changed under it, so an edited library would be tested as its old self, and pass (F-449; `coordinator/process-engineering/build-efficiency.md`, 8.1). Climb batch 38 paid 71 minutes for a stage that measured an old copy (`reviews/batch-38-review.md`, process finding 2).
- What follows: after a repair of code, each step that reads the changed part runs again and starts with nothing of the old code. Within one gate nobody edits code, so there a result may pass from one step to the next.
- If broken: a wrong green, with no sign.
- Held by: tools, in the build's folders and the two suites, which start empty (F-100; `build.xml:1287`, `:1544`). By nothing in step 7's folder and the count's folder (defects 1 and 2).
- Source: `07`, 3 and 9; `02`, 10 and 15; `04`, 14 and 15.

**5. The results of a gate are emptied first and read last, and compared with the last landed ones.**

- Why: a suite that dies leaves no file, and an old file would stand in its place (script:1332, 1340). Both gates of climb batch 38 compared with batch 10's table, since a later edit had touched every table. Climb batch 2 was red falsely, because two new files moved others between the parts of a suite.
- What follows: the summary is written anew at step 5, and steps 6 to 9 add to it. A stage that runs beside others must not write to it before that. A suite that is cut in another way needs its counts summed over its parts. A stage that writes its table elsewhere must be found by the comparison.
- If broken: a false red, or a loss that reads as a gain.
- Held by: tools (`tools/gate-functions.sh:50-125`).
- Source: `02`, 7 and 19; `04`, 12.

**6. The push comes last, in one command, as written.**

- Why: a lost container is rebuilt from the branch `blinded-fable`, so what is pushed must have passed. At climb batch 33b one of three single pushes printed an error and still went through. With a real failure the three branches would have parted. The project's settings allow this one spelling only.
- If broken: untested code on `origin`, or branches that differ.
- Held by: the script (script:1903, 1953). It also holds the push back for a step that cannot be undone.
- Source: `03`, 26 and 27; `04`, 19; commit `594909d625`.

#### The main copy has one writer at a time

**7. From the gather's first commit to the push, only the batch's agents write in the main copy, and nobody else pushes `main`.**

- Why: on 20 October the coordinator's note took a rung's staged change along and pushed it 31 minutes before the gate had passed it (`compile-ladder/climb-batch-20/RECORD.md:19`). On 10 November its push sent four merged commits out, 35 minutes before the gate began. On 10 December two of its edits landed inside a rung's commit.
- If broken: untested code on `origin`, or foreign lines in a commit. Nothing turns red. Reviews found it afterwards.
- Held by: a sentence of the coordinator's skill (`references/batch.md`, "While it runs"). The gather looks once, at its start (script:1116).
- On 7 November the curator cut a wider ban back to this span.
- Source: `03`, 9; `04`, 7; `evidence/03/main-tree-commits.txt`; `reviews/batch-30-review.md`, section 6; `reviews/batch-40-review.md`, finding 3.

**8. Beside the gate, one agent commits at a time.**

- Why: the review returns the commits before and after its own, and the script reads from that range which files it changed. A second committer's files in the range are charged to the review, and can start a second whole gate (script:1230, 2507-2513). Also, a gate that takes a stage's result from a repair compares the commit by its name, and runs the stage again if any other commit came between (script:1322-1323).
- If broken: a second gate for nothing, or a wrong answer to the question whether the gate must run again.
- Held by: the order. The gate commits nothing (script:1328). Only the review and its judge commit beside it, one after the other.
- The reports differed: `04` calls two committers of different files a soft matter, `03` a hard one. For git `04` is right. As the script is built `03` is.
- Source: `03`, 16; `04`, 7.

**9. A restarted agent can tell its own unfinished work from anyone else's.**

- Why: a cut agent starts again with its first instructions and no word of the stop. The gather's text says that every uncommitted change is "the earlier attempt's work in progress" (script:2136). The review's says it of everything uncommitted under `explorations/` (script:2146), and the repair's of the whole tree (script:2152).
- What follows: two agents that write in the main copy at once would each finish or throw away the other's work after a stop. Each agent there needs a sign that an earlier launch of it ran, and one that no other agent can make. Today that is a file for the gather and for each gate, and the title of a commit for the review and the landing (script:1116, 1316, 2145, 2189).
- If broken: lost or doubled record entries. No stop has met this, because one agent writes at a time.
- Held by: the instructions.
- Source: `03`, 17 and 30.

#### What the record needs, and what needs the record

**10. One agent numbers the new rows and folds the shared record files.**

- Why: replayed on eight real commits, every pair collided in the file of facts, and more than half in the ledger (`coordinator/batched-climb-review.md:49`). Two branches would also give one number to two rows.
- If broken: conflicts, or a number that means two things.
- Held by: the workers' instructions, which send each rung's record text to its own file (script:1128).
- It does not say that this agent must be the one that merges the code.
- Source: `03`, 12.

**11. A few pieces of the record's work belong to the code, and come before the gate.**

- Which: a new row's number where a gated test cites it; of 264 rung branches one has such a place, `rung-walk-method-sargs`. A gated test for a rung's text and another rung's code that disagree (script:1132). Each rung's lines in step 7's list. And the count's copy of `StaticChecker.java` with its checksum, and the lines by which the distance finds eight source files (script:1444-1446).
- Why: each is an edit of something that a step of the gate reads. A stale copy turned climb batch 38 red.
- If broken: a whole gate again for a line in a test, as at climb batch 4 (`b5acbe5912`), or a stale table.
- Held by: a sentence, for the row numbers (script:1128). The count's checksum turns the gate red. The distance gives no table, and is never red.
- Source: `03`, 13; `06`, section 4.

**12. The rest of the record comes after the last merge of code.**

- Why: a row is closed by a commit that is already in the tree (`ledger.py close`), and facts cite lines that a later rung moves; at climb batch 37 the lines of 18 facts had moved. The tool cannot reopen a row: where a repair takes back a fix, a new row must be written (script:1629).
- If broken: the citations are done twice, or the ledger refuses the close.
- Held by: the tool for the close, a sentence for the citations.
- Source: `03`, 14; `reviews/batch-37-review.md`, process finding 3.

**13. The review of the merged change starts from the finished record. The landing starts from the results of the gate and the review.**

- Why: the review checks the folded record and runs `ledger.py landing-check`. On a half-written record that check prints findings that are none, and the review is told to repair each (script:1217). It also reads the batch's new programs that failed in step 7, since they turn nothing red; at climb batch 36 nobody read eight of them, and two were findings (R-1139, R-1140). The landing copies the gate's final tables, and closes the rows that a repair fixed.
- If broken: false repairs, or findings that nobody reads.
- Held by: the order, and the data: the review's instructions carry the gather's result, the landing's carry the gate's.
- Source: `03`, 20 and 21; `02`, 11; commit `5521aca6db`.

#### Compiled results

**14. One caches folder has one user at a time.**

- Why: an entry is written in place, with no lock (`nodes_util/ASTIO.java:115-120`). A program that only means to read also writes there. A half-written entry counts as whole, and stops every later run (R-1616). Two programs of one name in one folder run each other's code (R-1612). At climb batch 35 two commands made the main copy's folder at once, and one failed.
- If broken: mostly loud, "bug! Error reading node type". Once shown silent: with one tree cut in half, a compile ends well and writes other code.
- Held by: tools, for the suites' parts and step 7's queues, each with its own folder. By a sentence, for the main copy's own folder (defect 6).
- What it allows: a finished folder may be copied to any number of users. 131 MB take seconds.
- Source: `02`, 2; `04`, 4; `07`, 1 and 17; `compile-ladder/climb-batch-35/RECORD.md:40`; `reviews/disk-caches-2026-12-22/REPORT.md`, 3.4.

**15. A copied folder is good only for the same place, the same compiler, the same choice of library and the same sources, with its dates kept.**

- Why: an entry's name and text hold the source's path. It counts as current if no source that it depends on is dated later. Nothing checks the compiler, the library or the content (F-589; `repository/GraphRepository.java:576-640`).
- If broken: with older dates the library is compiled again, which costs time only. With another compiler or library, a green result on the wrong code, in silence.
- Held by: `tools/seed-worktree.sh` for a rung's copy of the repository, and the build's stamp for the tree's own folders. Nothing for the private folders of step 7, of the compiled microGPT check and of the old code.
- It will change: rung S of climb batch 43's second run gives each entry a record of what it was made from. A design that rests on dates would be overtaken by it.
- Source: `07`, 2, 11 and 12; `CLIMB-BATCH-43.md`, rung S.

**16. No build runs in a tree while something reads that tree's build.**

- Why: a build after a changed source empties both caches folders and writes new classes under whatever runs. Every `ant` test target builds first. Even with nothing changed it takes the build's stamp away for 3 to 4 seconds, and a second `ant` that starts in that time takes the build for changed (`build.xml:529-583`, `:840-902`; by reading).
- What follows: a repair in the main copy waits for the gate (script:2504).
- If broken: a step dies, or its table mixes two states.
- Held by: the order of the script.
- Source: `04`, 6; `06`, section 1, 12; `02`, 1; `03`, 22.

**17. `testFast`, `testSystem` and `testSpecData` never overlap in one tree.**

- These are the two large suites and the specification's examples.
- Why: the first two delete the whole of `ProjectFortress/test-caches` at their start. All three delete `ProjectFortress/test-tmp`, everyone's temporary files, at their end (`build.xml:1287`, `:1325`, `:1496`, `:1544`, `:1551`). Known since 21 August. Nobody has tried it.
- If broken: red lines of missing files.
- Held by: a sentence (script:1337).
- What binds them is two folder names, not the tests. No text says why `testSystem` deletes the other suite's folders, which it does not use.
- Source: `02`, 1; `04`, 3; `06`, section 1, 11; `07`, 8.

**18. The gate takes its two copies at their moments.**

- The prelude's folder is copied twice for step 7 before anything else compiles in the main copy's folder. The folder of `testFast`'s one-library part is copied before `testSystem` deletes it; the compiled microGPT check lives on it (script:1336-1337).
- Why: at climb batch 28 a test's result was in the first copy. At climb batch 34b a skeptic compiled the fourteen again, since `testSystem` had deleted them.
- If broken: a program's verdict that depends on what lay in the folder, or 3 to 8 minutes of building.
- Held by: a sentence.
- Source: `02`, 3 and 4; `04`, 5; `07`, 7 and 8; `evidence/04/what-one-stage-leaves-in-the-caches.md`.

**19. Each program of step 7 starts in fresh processes, from the same clean folder.**

- Why: on 24 November one program passed or failed by what had been compiled before it (R-1130). It no longer shows, but nobody traced what cured it, and rows of its kind are open (R-1540, R-1576, R-1604). Tests side by side in one process are ruled out twice: the harness swaps the process's one output stream, and the class loader refuses a second one of itself (`runtimeSystem/InstantiatingClassloader.java:124`).
- What follows: programs that run at once each need their own caches folder, temporary folder and results file. The driver deletes after each program every file that the clean copy lacks (driver:73-79), so in a shared folder one queue would delete the other's program between its compile and its run.
- If broken: a red or a green that nobody can repeat.
- Held by: `run.sh:86`. It deletes what a program added. It does not restore what a program changed: after the last run 21 small wrapper files had been written again, with the same bytes (`evidence/06/step7-shared-state-42d.txt`). A compile killed while it writes one would harm every later program.
- Source: `02`, 2 and 9; `04`, 9; `07`, 6; `06`, section 1, 5.

**20. Two processes never read one faulty test source at the same moment.**

- Why: the parser writes some errors to a file beside the source, reads it back and deletes it, whatever caches folder it uses (`compiler/Parser.java:349-374`; `parser/Fortress.rats:167`). A second process can delete the file in between. The error is then gone, and a test that expects it goes wrong. Only the errors found by the grammar's own actions and by the syntax checker go this way.
- There is a second danger. Each of `testSystem`'s four parts lists the folder `ProjectFortress/tests/` for itself, once, at its start, and takes every fourth name (`tests/unit_tests/FileTests.java:918-936`). A file that is there only for a moment, as the parser's are, shifts the names after it in one of the four lists. Some tests then run twice and others not at all, and the sum of the tests can stay the same.
- What follows: `testSystem` does not overlap step 7, which reads the same folder. Several queues of step 7 must not hold the same program under both libraries at one time.
- If broken: a test of a refusal turns red, or tests are lost in silence. By reading; nobody has seen it.
- Held by: the order, for no written reason.
- The reports differed: `04` lists step 7 as free beside either suite, since they share no caches. It missed these files. `02` is right.
- Source: `02`, 5; `reviews/disk-caches-2026-12-22/REPORT.md`, section 9.

**21. The fourteen compile in one order, before anything else in their process.**

- Why: on 21 November, shuffled among other tests, they came out wrong and every run died (`reviews/batch-34b-review.md`, section 2). That cause is repaired. Two weaker ones stand: the order still changes some classes (R-1540, R-1667), though they run alike.
- What follows: this build is one chain in one process. No splitting makes it shorter.
- If broken: other classes than those of the last build, so no comparison holds.
- Held by: a test file that `testFast`, step 7 and the byte comparison all use (`one_library_tests/OneLibraryComponents.test`).
- Source: `07`, 4.

**22. A batch has one base build, and nobody runs anything in it.**

- Why: 245 of 425 builds up to climb batch 9 repeated one that existed (`coordinator/process-engineering/cache-sharing.md`). On 2 October the curator asked for one build that every rung copies. Any run writes into the folder that all copies come from.
- If broken: every rung starts from a spoiled folder.
- Held by: `tools/seed-worktree.sh` refuses a base that is not built or not clean. The old code runs through `tools/old-fortress.sh` in a private folder.
- Source: `07`, 10 and 11.

#### The machine

**23. All commands together stay under 13.35 GiB.**

- Why: at that line the system kills the largest program. On 20 December eight agents passed it: at least 18 killed, no rung done in 2 hours 22 minutes. The victims held 2.6 to 4.2 GB each. The count, the distance and step 7's build of the library each start with up to 4 GB, step 7's programs with 2 GB each, a compiled test's run in `testFast` with up to 4 GB. `testFast` and the distance together come to about 12 GB by their sizes, an estimate of `04`.
- If broken: a loop of commands can still end well. The distance is never red, so its loss is only a missing number. Step 7 reports a killed compile as "compile timed out".
- Held by: a limit on the number of agents (script:427, 2270-2281). Nothing counts the programs, and nothing in the gate limits them.
- The reports differed: `07` says two programs of 4 GB at once and not more. That is a proposal with room for the suites' smaller ones, not a measured line (`coordinator/process-engineering/parallel-lanes-2026-12-22.md`, last section). The line is the sum.
- Source: `04`, 1; `02`, 6; `06`, section 1, 10; `07`, 15; `evidence/06/memory-limit.txt`.

**24. The four processors are shared by command, and priority does not help.**

- Why: the system gives each command of an agent an equal share first. A lower priority (`nice`) orders only the programs inside one command (measured on 23 December, `evidence/00-start/nice-between-commands.md`). On 11 December seven other workers ran beside a gate, and its step 7 took 125 minutes instead of 29.
- What follows: a step moved beside another slows both once the processors are full. A command can lower itself with `echo 19 > /proc/self/autogroup`.
- Held by: nothing. The skill still says `nice -n 19` (`fortress-repo`, `references/session.md:48`).
- Source: `04`, 2; `05`, constraint 8.

**25. A time limit that is reached is a red gate, and step 7 stands close to one.**

- Why: step 7 gives a compile 120 seconds and does not try again (driver:37, `judge.py:104-111`). `RationalTest` took 88, 108 and 78 seconds in its last three runs. The next slowest took 53. On the same code the machine alone moved the step's compiles by a fifth.
- The other limits: 900 seconds for the build of the library, which took 478 to 524, and for the count, which took 180. The distance has 5,400 and took 362.
- If broken: red for no fault of the code. If the library's build is cut, all of the nearly 500 programs under it are red.
- Held by: the tools. No landed gate has met a limit. Step 7 once ran two hours at a load of 15 to 24 without a timeout, when the library was smaller (`evidence/05/loads.tsv`; `04` gives 15 to 18, the agent's own words).
- That a timeout is red is fixed. The numbers have no recorded reason.
- Source: `02`, 13; `04`, 10; `06`, section 1, 8; `evidence/04/step7-margins.txt`.

**26. The disk holds what the run will write.**

- Why: at climb batch 27 it ran full. Two rungs never started, and the gate stopped.
- Held by: the script reads it once, before the first worker, and asks for 1.5 GB a rung and 4 for the main copy (script:453, 2222-2232). A copy of a caches folder takes 75 to 131 MB.
- Source: `03`, 2; `04`, 16; `evidence/04/2026-11-07-disk-full-batch-27.md`.

**27. A time compares only with one taken on the same machine, close to it.**

- Why: the container moves between machines, and the processor's name does not tell the speed. The same code ran the same program in 49 seconds on 20 December and in 33 on 22 December.
- If broken: a saving that was the machine's, or a loss that was. Count the processor's seconds, or run two versions in turn. P-206 asks for no quiet machine.
- Source: `05`, section 2 and constraint 7.

#### Stops

**28. The script, its arguments and the agents' instructions stay the same to the letter, from the launch to the push.**

- Why: after a stop the tool finds a finished agent again by its instructions and options. At climb batch 6.5 the base was given in a shorter form, and finished workers started again.
- What follows: no instruction may hold something that depends on which of two agents ended first. A repair of the script waits for the next run. What an instruction only points to can change during a run: at climb batch 42, 28 agents read a rule of the skill that had changed after the launch.
- If broken: finished work runs again, or the run mixes two briefs.
- Held by: the tool.
- One doubt. The tool's own text says that everything after the first unfinished agent runs again. In four runs it kept agents that had started later (`evidence/03/resumes-runs.txt`; checked for climb batches 7R and 40b). So work beside other work seems safe for a resume. For two agents in the main copy nobody has seen it.
- Source: `03`, 1, 3 and 29.

**29. Each long step runs detached, with its own log that ends in `EXIT=`.**

- Why: a stop of the session does not stop such a step. At climb batch 42 a suite ran on and was taken over whole. A restart of the machine kills it. The next launch goes on from the first step whose log has no end.
- What follows: two steps joined in one command are lost together. Step 7 is one such unit of an hour (defect 9).
- If broken: a verdict lost, and the step again.
- Held by: the instructions (script:2166-2175). A spelling other than the literal `nohup bash -c '( ... )'` was refused by the permission check nine times at climb batch 11.
- Source: `03`, 31; `04`, 11; `evidence/03/stops.txt`; `reviews/batch-11-review.md`, section 3.

**30. An agent that returns nothing decides nothing.**

- Why: at climb batch 6 a filter cut an agent after its verdict, and the rung was dropped. At 7b the weekly limit was read as refusals.
- Held by: the script, which tries a role three times and stops on a usage limit (script:1997-2069). A new stage must go through the same function, `callAgent`, with its own lines for a restart.
- Source: `03`, 32; commits `9ca37fcf48` and `7438dc0db6`.

**31. Work goes to a pushed branch as it is made, and the rungs' trees go only after the push.**

- Why: on 17 September the container died with four agents' work on its disk alone.
- The exception: from the gather to the push the merged commits stand on one disk, by constraint 7. The longer that span, the more a lost machine costs.
- Held by: the instructions (script:1955-1956).
- Source: `04`, 18; `03`, 28; `evidence/04/2026-09-17-container-lost.md`.

**32. An agent stops only its own programs, by their process number.**

- Why: on 29 September one rung stopped another's two runs by their name. On 7 December the coordinator stopped a working run that looked hung.
- If broken: a run that ends with no `EXIT=` line and no cause.
- Held by: a sentence.
- Source: `04`, 17; `fortress-repo`, `references/session.md`, "Stopping processes".

#### The rungs, and the time between two runs

**33. Each rung has its own copy of the repository, and the merge waits for the last rung.**

- Why: one tree's caches and tests cannot serve two changes. A rung can be held back because another failed (script:2365-2386), and the order of the commits is worked out from all branches (script:1123).
- If broken: a rung lands without the one that it needs.
- Held by: the script. In climb batch 43 no rung names another, so there only the order of the commits ties them.
- Source: `03`, 4 and 8.

**34. A rung's skeptic is another agent than its worker, and comes after it.**

- Why: a worker does not see its own fault. The skeptic's instructions carry the worker's result.
- Held by: the script.
- Source: `03`, 7; `coordinator/process-engineering/checking-roles-cost.md`.

**35. The next launch needs the landed record.**

- Why: the next plan and its base rest on it. At the end of September a batch was launched first and the record brought in line behind it.
- The work after a landing runs in a tree of its own and puts its commits on `main` by itself. That is the one pattern we have for record work beside other work (`tools/record-landing/README.md`). It is one run with one owner: cut in two on 29 November, its second half never started, and three landings went without it.
- Held by: a sentence (manual, "After the landing").
- Source: `03`, 33 and 34; `evidence/03/between-runs.txt`.

### 2.2 What is a cost to weigh

**36. One rung is one commit, with its record in it.** The skill asks to commit a ledger row with the work that it records (`fortress-repo`, `references/committing.md`). The tools that read the commits work as well if the code comes first and the record later. What breaks is the skill's sentence, and that one commit takes a rung out whole. (script:1133; `03`, 11)

**37. The review happens once, beside the gate, and ends after step 7.** It is the only reading of the changes together, and it stays by an old decision (now in the coordinator's skill, "Reserved points and repairs"). Until November it mostly ended before the gate, so a judge could rule early. Since it waits for step 7's new programs it has ended after the gate in each of 18 gates, by 1 to 10 minutes. That one agent both reads the changes and reads those programs is a choice. (script:1221)

**38. Step 7 compiles the library that `testFast` has compiled.** The written reasons of 24 November were two. The copy must be taken between the two suites: the gate takes it there since 12 December. And that folder also holds the suite's own programs: true, 902 files against the 69 that step 7 has, so the files must be chosen by name. The reason that nobody wrote down: two builds are two chances to see a fault that comes by chance. At climb batch 35 the suite's build was bad while other builds were good. At 39b step 7's build was the bad one. Both causes are repaired (R-1100, R-996), and seven builds since then agree in every class. With one build, a bad one would fail in both places, and a rare one would have one chance fewer to show. (`run.sh:91-100`; `evidence/07/compare-more-builds.txt`)

**39. The programs of step 7 run one at a time.** No decision. The driver is a loop over a list from a script of 17 September. The two libraries were its parallel part, until `ad11144a60` turned 326 and 110 programs into 433 and 3. The limits, the 2 GB and the one thread have no recorded reason either. (`evidence/02/list-by-library.tsv`)

**40. The order and the cut of the suites.** `testFast` starts four parts and then the fifth, the one library's, which is now the longest. It waited 225 seconds for a place. Its place last is only its age. Each part has its own folder, so by reading any order works. Inside a part the tests are shuffled at each run, and that is worth keeping: it brought out real faults at climb batches 6.5 and 31. A new cut of a suite is allowed, but its first run can show old faults. Two tests fail today when `testSystem`'s folder runs in one process (R-745), and the four parts hide it.

**41. Two steps run at one thread.** The suites and the atomic runs have four threads, by P-125. Step 7 and `testSpecData` have one, and no decision says so. Four would test more and could turn something red.

**42. The count and the distance check the library again.** In one gate the largest component is checked four times. P-39 keeps both stages until the switch-over. Its reason, that a fault in another component shows in the distance alone, was written three weeks before the suite began to compile all fourteen. By reading it is weaker now. The decision is the curator's.

**43. The walk check of microGPT runs alone, and the push waits for both checks.** P-30 compares each program with its own last run, and P-206 says that no measurement may need a quiet machine. The next batch needs the checks' lines before its own landing, not before this push. In September the landing did not wait for them. They took 8 of the last 9 minutes before the push. Two things tie them. The compiled check lives on constraint 18's copy. And the script of the revival page stops where the summary names one program twice (`tools/revival-page/update.py:285-298`), so a check that runs again must replace its old lines.

**44. After any repair of code the whole gate runs again.** At climb batch 42c the repair changed only the interpreter. About 70 of the second gate's 112 minutes went to steps that read nothing of it. To run less, the script needs a list of what each step reads, and that list must be right: a hole in it is a wrong green. Defect 8 is such a hole.

**45. The 52 demo programs of the team run once, on the merged code.** No suite holds them, and P-79 keeps them running. In the gather they took about half an hour a batch, one at a time. They caught two real faults, at climb batches 27 and 39d. A driver for two at a time exists since 22 December, each with its own folder. For climb batch 43 they ran on the merged patches before the launch. A demo that stops holds the push.

**46. The number of agents at once.** Four, the curator's choice of 21 December, which the script takes if the launch names none. The coordinator's skill says three for a run with workers. Neither has been run with workers. Their order hardly matters: two replays gave 0.3 and 1.8 minutes.

**47. An agent waits less than 240 seconds at a time, and sends each wait alone.** After 312 seconds, from sending to sending, it pays for its whole context again. Over all 75 runs that was 90.6M of 479.0M tokens written: 65.8M to climb batch 6.5b, 20.0M in 42d, 1.4M in 43. Both halves of the rule stood in every brief since 6 November, and at 42d four of eleven skeptics sent several waits in one message all the same: Opus 5.6 does so, Opus 5.5 did not. So the sentence does not hold. A refusal of the second wait inside the waiting function held, on one agent, once. The more steps one waiting agent holds, the more it waits. The one place on the prompt cache is `evidence/08-tokens-and-waits.md`; section 10 has its findings for a design.

**48. The build empties both caches folders after any change of the compiler, also one that cannot matter.** A finer rule would need a proof for each folder, and none exists (`coordinator/process-engineering/build-efficiency.md`, section 2).

**49. The skill's update, the pages and the review after a batch come before the next launch.** After a landing the record is on `main` in 80 to 120 minutes, the skill in up to 209. Agents read the skill live when they start. Three runs started before it was updated, and no fault is known from that. But its writer commits in the main copy, so it must end before the next gather.

**50. The gate writes under `tmp/`, and the landing copies.** One of its two reasons is gone, a hook that is switched off. The other is constraint 8.

**51. A stage that grows must be priced again.** The demos had no price. Step 7 had one, for 197 programs. Nobody asked again at 477. At the switch-over every program of the interpreter's suite is to run compiled (P-103), and its folder holds 1,121 files. At today's pace, one at a time, that is about two hours.

### 2.3 What is left over

**52. The gate's wait for the record.** No source gives a reason (`evidence/00-start/rules-of-the-workflow.md`, section 5).

**53. The count's wait for step 7.** It keeps the count's recorded seconds clean. The script cites a sentence of the skill that was cut on 18 December. The table is a number of errors, which load does not change. Memory still binds it (23).

**54. The place of the specification's examples, the atomic runs and step 7 in the row.** They stand as they were added.

**55. The first reason of the atomic runs.** They came because the suites ran at one thread. Since October the suites run at four, and `testFast` holds all 24 of those programs. What is left is three runs in place of one, and a time limit.

**56. The queue of the prelude in step 7.** Three listed programs and the batch's new ones, 69 seconds.

**57. `nice -n 19` beside a batch** (24), and the rule that a session stops after 12 hours 58 minutes. Since 9 December the longest session lasted 12 hours 30 minutes, and most stops came earlier (`evidence/03/stops.txt`).

**58. The wrapper that puts agents in their old order after a stop** (`references/delegating.md:92`), if the tool stays as it was seen (28).

**59. Sentences in the script that are no longer true.** "two agents running at a time" (script:547); "about 8 minutes" for step 7 (script:1350); "about 70 MB" for a copy of 131 (script:1337); the name of batch 42d on a script for batch 43 (script:36).

## 3. What only the order kept apart

*The old workflow.*

Each pair with its evidence, and the constraints that a change would have to meet, by number.

- **The gate and the writing of the record.** No step reads a record file (2). To meet: 3, 8, 9, 10, 11, 12, 13. And defect 3, whose window this order would widen from a few minutes to the whole gate.
- **The programs of step 7 among themselves.** Their verdicts do not hang on each other, by design. No listed program writes a file, by two searches for the names of file writers. To meet: 14, 19, 20, 23, 25, and defects 4 and 5.
- **Step 7 and `testFast`.** Own folders on both sides, once step 3 of the gate is done. To meet: 16, 18, 23, 24, 25. `testFast`'s first minutes are the gate's fullest, with four suites and the distance.
- **Step 7 and the specification's examples or the atomic runs.** Own folders, by reading. To meet: 16, 23, 24, 25.
- **Step 7's build of the library and everything after the gate's own build.** It reads the build and the library's sources, and writes only its own folder. To meet: 21, 23, 24. Or it is not made at all: 38, 4.
- **The count and every other step.** It writes only its own folder. Its total is reported and never red, but a crash of the checker in it is, so the gate's result waits for it. It ran beside step 7 once, at climb batch 36b, with the same result. To meet: 23, 24, 25 and the words that F-240 keeps with its seconds. The distance has run beside the suites in 71 gates.
- **The compiled microGPT check and the rest of the gate,** once the library's copy is taken. To meet: 18, 23, 43. If a repair changes the code, it is stale.
- **The push and both microGPT checks.** Nothing reads their result but the next batch's own check. To meet: 6, 43.
- **The specification's examples and the atomic runs.** Both work in the main copy's caches. By reading they write different folders inside it: the interpreter's trees, and the compiled path's trees and jars. The reports differed: `04` calls them dependent because the outer folder is one, `02` independent. The code bears `02` out (`repository/ProjectProperties.java:304-316`, `Shell.java:74-76`). No run shows it.
- **The parts of `testFast` in another order.** To meet: 40. Written, landed and taken back on 23 December, with no fault found.
- **The review's reading and its wait for step 7.** Two tasks of one agent (37). To meet: 8, 13.
- **The demos and the gate.** The gate reads no demo, and the driver uses its own folders. To meet: 16, 23, 24, and defect 10.
- **The landing's figures, its PDF and its checks of the commits, and the microGPT checks.** Only one commit joins them (43).
- **The next batch's base build and the work after a landing.** The last two before climb batch 43's ended three minutes after a landing. Its library is the one that the gate has just compiled, class for class, but in another place on disk (15).
- **The skill's update and the next run's rungs,** until that run's gather (49).

What looks independent and is not:

- The two large suites (17).
- `testSystem` and step 7 (20).
- A repair in the main copy and the running gate (16).
- A second agent that commits beside the review (8).
- The gather and the last rungs, wherever a rung may land only with another (33).

## 4. The defects of the workflow as it stood

*The old workflow, before the rebuilding of 23 December. What became of each: 8.13 and 8.15, and `evidence/10-build/NOTES.md`, section 1.*

Marked **tonight**: a run launched now can meet it. That run would be climb batch 43's first: six rungs, among them changes of the checker and the code generator, and 18 changed test programs.

**1. A second whole gate keeps the first one's library. Tonight.** `run.sh:93` returns at once where the work folder holds the compiled library, and asks no question about its compiler. The gate's instructions remove other folders, not this one (script:1332-1337). After a repair of the compiler or the library, step 7 tests on the old library: a wrong green, by reading. *Caught by:* the agent's care, three times of three, at climb batches 38, 40b and 42c. *Beside it:* step 3's copies would land inside the old ones.

**2. The checker count keeps its folder too. Tonight.** `tools/checker-count/run.sh:82` makes the folder and never empties it. After a repair of the checker alone the library looks checked. The run then prints no total, ends with 1 and writes no table. The first gate's table still stands, and the comparison says "SAME". By reading. *Caught by:* the exit status, if the agent looks at it.

**3. A commit to the specification makes a cut gate start over.** A restarted gate trusts a log only if it is newer than the last commit outside `explorations/` and `.claude/` (script:2171). The review commits sentences of the specification beside the gate: it did in 6 of the last 11 runs that landed. *Tonight:* only if a stop falls into the few minutes between that commit and the gate's end. *Caught by:* nothing; it costs the gate's hours. With the record written beside the gate the window becomes the whole gate.

**4. If step 7 stops among the batch's own new programs, the gate is green. Tonight.** They run last. A listed program with no result is red. A new one is only counted, as "MISSING" in a table (`evidence/06/judge-blind-spots.txt`). The gate and the review are both told to look for "FAIL" in that table, not for "MISSING" (script:1221, 1350). In climb batch 43 the whole of rung T is 18 such programs, whose purpose is that step 7 takes them. *Caught by:* nobody.

**5. Step 7's limit is near, and a killed compile gives a false reason. Tonight.** `RationalTest` against its 120 seconds: constraint 25. A slower machine or other work beside the gate can turn it red. A compile that the system killed for memory is called "compile timed out" (`judge.py:104-111`). *Caught by:* the judge of the red gate, if it reads the log.

**6. The review may run programs in the caches that the gate is using. Tonight.** Its instructions keep it out of the gate's logs, not out of the main copy's caches folder, which the specification's examples and the atomic runs use (script:1199-1230). It happened at climb batch 29. No verdict changed. *Caught by:* nothing.

**7. Four workers at once have never been tried. Tonight.** The batch's record launches with four places (`CLIMB-BATCH-43.md:73`). The coordinator's skill says three for such a run. Nothing limits the number of 4 GB programs. *Caught by:* a killed program, if the agent sees it. On 20 December they saw it and told nobody.

**8. A repair under `bin/` does not run the gate again.** The build counts `bin/` as part of the implementation (`build.xml:405-430`, `:455-468`). The script's rule knows `ProjectFortress/`, `Library/` and `build.xml` only (script:1403-1404). A changed start script or JVM setting would land on the old gate's word. By reading; `06` names it in passing. *Tonight:* only if a repair goes there. *Caught by:* nothing.

**9. A restart of the machine loses all of step 7. Tonight.** `run.sh:82` empties its results at each start, and the verdicts are written only at the end. At climb batch 38b that was 8 minutes. Today it is up to an hour. *Caught by:* it is seen, and paid.

**10. A demo counts as something that the gate reads.** A repair that respells one after the gate runs the whole gate again (script:1404), though no step reads demos. *Tonight:* unlikely, since the demos ran before the launch.

**11. The main copy is looked at once.** The gather checks for foreign changes at its start only (script:1116). *Tonight:* yes, if the coordinator writes there. *Caught by:* the review after the batch.

**12. A resumed run reads the disk from its notes.** The first reading comes back from the journal (script:2227). On 22 December it said 26.5 GB where 9.8 were free. *Tonight:* little danger: 21 GB were free at 04:40, and the floor is 13.

**13. Two tools know one library where there are two. Tonight, in the rungs.** `compile-ladder/climb-batch-N/merged-tests/junit.sh:25` cleans the prelude's folder and not the one library's. At climb batch 41 a test passed on a stale program so, and only the worker's surprise showed it. `tools/old-fortress.sh` fills a private folder from the prelude's, whichever library is asked for. *Caught by:* the gate, for a landed test.

**14. The base build holds no compiled one library.** The manual does not ask for it. At climb batch 42d four of the first eight workers began to compile it on code that nobody had changed. It costs time, not truth. *Tonight:* yes: `/home/user/fortress-base43`, made at 04:37, holds none.

**15. After a repair, step 3 may skip the library order. Tonight.** It runs only where the gate's own build says that it emptied the caches, and the repair's build may have emptied them before (script:1336). `06` calls this a defect beside the wrong greens. By reading, it is a loud one: the first program of each step finds no library, and the gate is red. The agent of climb batch 42c saw it in time.

**16. A second run of the specification's examples reads back the first one's results.** They use the main copy's folder, which stays filled if only the library changed (`build.xml:1474-1497`). The interpreter refuses some operators only at the first reading (R-342), so such a refusal would not be seen. By reading.

**17. The script's own checker does not see what a new order would change.** `tools/workflow-scenarios.js` replaces every agent by a fixed answer. It compares the order of the calls, not what runs beside what. It runs one rung at a time. It has no case for a stop that cuts the gate and the review together, which is the stop that hit the main copy most since December. Its memory of finished agents counts an agent's place in the row, as the tool's no longer does. 66 of its lines name the order "gather, gate, review".

## 5. Where the time went

*The old workflow.*

The figures are in `evidence/times.tsv` and `evidence/05/`. An agent's start and end are exact. The suites' times are `ant`'s own. The other steps end when the agent first looked, seconds to a few minutes late.

**A run.** From the launch to the push, without pauses, the last five took between 9 and 19 hours. The first half, making and checking the rungs, took 71 to 85 %. An agent that could have started waited for a free place for 70 to 81 % of the working time. That holds for two places; for climb batch 42d it is a mix of eight, two and four. What more places would win is the least sure figure here: two agents used 2.0 to 2.9 of the 4 processors, so at best 28 to 50 % of that waiting, and less where the memory ends first.

**The merge and the record,** 53 minutes at the last batch. Merging and building was done after 18. The rest was the rungs' tests again, the demos and the record, three things that ran partly beside each other. The tests went on 22 December, the demos for climb batch 43. So nobody knows how long this stage takes now. About 20 to 25 minutes of record work is an estimate from file times.

**The gate,** 105 minutes.

- `testFast`, 28. Four parts and the distance fill the machine for the first minutes. For the last 14 only the one library's part runs. That part takes 24 minutes: 9 for compiling the library, 15 for its 885 other tests, one after another in one process. It is the next longest line once step 7 is shorter.
- `testSystem`, 8. Four processes from start to end, the one step that nearly fills the machine.
- The specification's examples and the atomic runs, 4 together, one process.
- Step 7, 59. The library 8, then 489 programs: 40 minutes of compiling, 9 of running, 2 of the driver. One process uses 1.6 to 1.8 processors, and the one reading of the memory showed most of it free.
- The count, 3, alone.
- Between the steps, 2 to 4, while the agent reads and starts the next.

**The landing,** 10 minutes, 8 of them the two microGPT checks. The push came at the ninth.

**After the landing.** The record is on `main` after 80 to 120 minutes, the skill after up to 209. Three times in December the next run started within ten minutes of that. At the other landings its planning took longer.

**The floor.** The gate's work spread over four processors without loss: 49 to 57 minutes for the last gate, about 26 to 37 for those of 12 to 19 December, on faster days. This is an estimate. Half of its inputs are measured. Nobody has recorded the processor time of `testFast`, of step 7 or of a whole gate.

**The machine's own share.** At climb batch 42c everything ran about one and a half times slower than the day before. So the jump of the gate from 68 minutes to 104 was mostly the machine, and the longer queue of step 7 a small part.

**What only the order costs.** 67 to 112 minutes in each of the last five runs, about a tenth of the working time. The part outside the gate is measured. The part inside it, 27 to 55 minutes, is good to about 5 minutes either way.

**What earlier changes brought.** One gate for a batch saved what it promised, and new stages ate the gain until batches grew. The largest saving in the gate was not a change of the workflow: in October three repairs of the type checker took the count from 571 to 83 seconds, and the whole gate from 38 minutes to about 20.

## 6. What was tried or weighed before

**Kept**

- 21 August: the suites cut into parts, each with its own empty folder. `testFast` fell from 11 minutes to 5.
- 17 September: one gate for a batch, and rungs side by side. The shape of today.
- 19 September: the review beside the gate, about 15 minutes a batch until November.
- 27 September: the distance beside the suites.
- 2 October: one base build copied to every rung in 3 seconds. Until then a warm copy was called impossible, because nobody had tried to rewrite the paths in it.
- 8 October: four threads in the suites. No test failed, and both got faster. The same day the skeptic began to repair what it finds. That ended the second round of checks.
- 24 November: step 7's two libraries at once, 8 minutes against 15.
- 22 December: no whole suites in the rungs, no second run of the rungs' tests in the gather, two demos at a time. No batch has landed with these yet.

**Refused, with the reason**

- **The two suites at once,** 17 September. The gain was 29 seconds, since both filled the machine, and they share folders (`coordinator/iteration-cost.md`, D-T5). The first half of the reason is gone: `testFast` now leaves the machine half empty for 14 minutes. The second stands.
- **Suites from filled caches,** 8 October. It halved both. Refused because an edited library could pass as its old self (`coordinator/process-engineering/build-efficiency.md`, 8.1). It speaks of folders filled before an edit, not of one step's result used by the next. A library built once for all parts of `testFast` was priced there too: 20 seconds.
- **Tests side by side in one process,** August. Constraint 19.
- **A compiler that stays running,** 16 October, P-150. It would save too little of the workers' time. The measurement says of itself that it did not look inside the suites (F-234). The decision stands until something significant changes.
- **For step 7,** 24 November, all priced for about 230 programs: every program under both libraries; every program of the suite at each gate, 45 minutes more; the library from `testFast` (38). More than one program at a time in a library was not among them.
- **One lock for all timed runs,** 16 October. Taken back the next day at the curator's word.
- **A tests-only choice by what changed,** 17 September. Answered that day by one gate for the batch, and settled again on 23 December: the full gate stays.

**Tried and taken back**

- The landing in two parts, 29 September, for eleven hours. No run used it.
- The three walk checks of microGPT at once, until 10 December. At once took 57 to 95 seconds, one after another 80 to 94, and only the second way gives each program a time of its own.
- The count beside step 7, once, 29 November, for its seconds only.
- Eight agents at once, 20 December (23).
- The work after a landing in two runs, 29 November to 4 December (35).

**Drawn and never built**

- A lock that lets two 4 GB programs run at once, drawn twice, last in `coordinator/process-engineering/parallel-lanes-2026-12-22.md`.
- A push that refuses while a gather is open, proposed after climb batch 30.
- **Five changes of 23 December,** held for this study, in `evidence/patches/`. The minutes are their author's estimates.
  - `D`, `testFast` starts its longest part first: 4 minutes. Finished, landed and taken back within a quarter of an hour, with nothing found wrong.
  - `B`, step 7 takes the library from `testFast`: 8 minutes. Written. It copies 68 files by name, and builds the library itself where the copy bears another stamp, is older than a source or lacks a file. It also empties step 7's folder once for each gate, which closes defect 1. Step 7 has not run whole with it.
  - `C`, the count beside step 7: 3 minutes. Written. It empties the count's folder, which closes defect 2. No gate ran with it.
  - `E`, the compiled microGPT check inside the gate: 4 minutes. Written, on top of `C`. It rests on a list of the paths that the check reads, which nobody else has checked.
  - `A`, step 7 with three programs at once: 36 minutes in place of 52, as measured since (section 10, 7). Only a stub exists. It would run the batch's new programs first. Without a change of the judge that moves defect 4 to the front, and it could set one faulty program before two queues at once (20).
- **The gather in two,** a design in `06`, section 4: one agent for the code, one for the record beside the gate. It meets constraints 3 and 9 to 13 by name, but for the edit of step 7's list. About 20 to 25 minutes, an estimate.

## 7. What only a measurement settles

*As asked on the morning of 23 December. What was measured since: "Where it stands", and section 10, points 7 and 10.*

**Before several programs run at once in step 7**

- Does 120 seconds hold? It is to stay as the check on the compiler's speed (8.3). `RationalTest` took 34 seconds and `NumberMixedEqualityWalk` 13 at climb batch 43's second gate, so the room is larger now. `RationalTest`, `NumberMixedEqualityWalk` and `SmallIntegerTypes` compiled at the same time, each in its own copy of the clean folder. About 3 minutes.
- What does it gain, and what memory does it take? Forty listed programs in one queue and then in three, in one session. The verdicts must equal the landed ones.
- Can two processes lose an error? Two loops that parse one faulty file, 50 times each, and a count of the runs that end well. About 2 minutes. This also decides `testSystem` beside step 7.

**Before step 7 takes the library from `testFast`**

- Twenty listed programs on the chosen files and on step 7's own build, verdicts and classes compared. About 5 minutes. Both folders of climb batch 42d are still on disk.
- How long does the library take after climb batch 43's repair of the checker? The fourteen once on the base and once on the merged code. About 15 minutes. The count stage fell from 202 to 84 seconds with it in one pair of runs. If the library's build falls likewise, sharing it saves less.

**Before the record is written beside the gate**

- Does the tool keep a finished agent when the one beside it is cut? A script with two small agents side by side and a third after them. Stop it when one has finished, resume it, and read the journal.
- How long does the gather take without tests and demos? Read its commits' times in climb batch 43's first run. No extra run.

**Before anything else moves beside the gate**

- What does each step cost in processor time, and how near is the gate to the memory's end? One background line in the next gate that writes load and memory every 30 seconds, and `time` before each step. No extra run. It turns the floor of section 5 into a figure.
- How much does step 7 slow beside `testSystem`? Only if constraint 20 is met first: forty programs alone, then beside the suite.
- Can the two suites run at once with folders of their own? One run of both on a scratch tree, with its own names for the two folders.

**Before the number of agents changes again**

- Do four workers fit? Answered by climb batch 43's run 1: yes. Six rungs and their skeptics took about 1 h 50 min, the programs' memory peaked at 12,169 MiB of 13,670, and nothing was killed.
- What does a base build with the fourteen save? The next batch with it, and a count of how many workers start that build.

**For their own sake**

- What do the specification's examples say at four threads? One run, 2 minutes.
- Do three atomic runs see more than one? One known fault put back, and `AtomicTopLevelVar` run ten times.
- How fast is today's machine? The 130 examples at a launch, about a minute. A planned length could then be corrected before the run.

## 8. Decisions

Decided in the talk of 2026-12-23, 16:35 to 18:05 UTC, built the same day on the branch `wip/workflow-2026-12-23`, and landed on `main` that evening, but for the one change of the build file (8.16). What was built, step by step, and what is still to be shown: `evidence/10-build/NOTES.md`. What has to be true before the first launch: the manual, `coordinator/climb-batch-workflow.md`, "Before the launch".

### 8.1 The defects to repair before the next launch

See 8.13 and 8.15: all of section 4 is with the worker.

### 8.2 The record and the gate

Decided by the curator's words of the night (section 2): writing the record never changes code. The coordinator told them on 2026-12-23, 16:55 UTC, that the record will be written while the gate runs, and they did not object. It needs the conditions 3 and 8 to 13, and the small trial of section 7 on a cut agent.

### 8.3 Step 7: how many programs at once, its limits, its threads

The limit of 120 seconds for a compile stays, as the check on the compiler's speed, by the curator's word of 2026-12-23, 09:0x UTC: "You know we have the 120s gate to catch regressions in the compiler speed." So the design of `A`, which raises it to about 600 seconds, does not stand in that point: a guard against a hang may be longer, but a compile beyond 120 seconds must be reported. A program that comes near the limit is told to him as a point of its own; nobody had told him of `RationalTest` at 108. For later he wants a stress suite of the compiler in place of "winging it with that smoke test of 120s gate" (`explorations/coordinator/PLAN.md`).

How many programs at once is settled by section 10, point 10: the compiles in one JVM, the runs two at a time, by the curator's word of 2026-12-23, 16:4x UTC: "Yes, we want". Not taken: clearing the compiler's memory between programs, and a second compile of a failed program in a fresh JVM. A leak between two compiles is a bug of the compiler and is repaired as one. Built on the branch `wip/step7-one-jvm`.

### 8.4 The library that is compiled twice

See 8.13: the gate runs on the incremental build, and one build from nothing beside it is compared with it.

### 8.5 The count, the distance and the two microGPT checks

See 8.15.

### 8.6 What the push waits for

See 8.15.

### 8.7 The demos

See 8.15.

### 8.8 What runs again after a repair

Decided on 2026-12-23, 16:57 to 17:04 UTC, in the talk. (1) No loss of a test is declared up front: the coordinator had proposed it, and the curator does not want it. A count that fell stays a sign, and the gate's judge reads its reason where it stands already, in the report of the rung and of its skeptic: "The whole reasoning is there, so the judge can just read it." (2) A repair repeats only what it can change. The curator narrowed the coordinator's form at 17:00 UTC, "I disagree that we need to run whole suite. If one test broke, it just repairs that part": if only test files changed, the changed tests run again, with the tests that import one of them, and not their suite; if anything else changed, such as the compiler or the library, the whole gate. The script decides by the changed files, and where it isn't sure, everything runs. (3) The gate's judge may rule that a red line is no fault, with its proof, and the batch lands with nothing changed and nothing run again: the script gave the judge of a red gate only `repair`, `drop` and `stop` (`climb-batch-workflow.js:766`), where the review's judge has `land` too (`:759`). Climb batch 43's judge proved that the lost file was no lost test and that no code was at fault, and then ordered a test that was owed anyway, which put the count back; in the curator's words, "That's some pretty brain dead logic. How to fool a judge." His word on the third, 17:04 UTC: "And yes, allow the judge to apply common sense reasoning." So the judge's text says what the gate is for, and that a rule of form gives way to it where he can prove that nothing is wrong. Section 10, points 2 and 3.

### 8.9 The number of agents, and the memory

Four at once, the rung workers too, by the curator's word of 2026-12-23: "Now we'll run at four parallel workers, since recent change to Workflow tool". Climb batch 43's run 1 is the first to do so; its load, its memory and its kills were recorded: four fit (section 7).

### 8.10 The roles' texts out of the script

Confirmed at 17:04 UTC: the instructions of all the agent types of the workflow go to files of their own.

The curator, 2026-12-23: the rewrite of the workflow is the opportunity to do it. The design is in `explorations/coordinator/PLAN.md`, "The roles' texts out of the batch script". No agent reports which version of a file it read, by his word: "In extremely rare event that it would matter, git holds the answer."

### 8.13 Small ones, told him at 16:58 UTC, with no objection but the one of 8.8

The holes toward a false green of section 4 are closed: a program of the batch that never ran is red. The old library after a repair is no matter of the gate, by the curator's word of 17:24 UTC (P-211, incremental builds right by design): step 7 empties nothing and asks the compiler for the library each time, and the repaired caches, whichever design lands, know that another build of the compiler made it. The same goes for the count's folder. The waiting function becomes a script file of ours, `explorations/coordinator/tools/wait.sh`, which refuses a second wait in one message and which no agent copies or shortens (the curator, 17:3x UTC: "are we telling workers in skill or in the workflow prompt how to run it, that they have a freedom to fuck it up?"; twelve agents of climb batch 43's run 1 had pasted its text, ten of them in a form of their own). Each run says at its end whether the system killed programs, where the system tells; the log of load and memory every 30 seconds is dropped, since the curator doubted at 17:17 UTC that it pays for itself, and its one question, whether four workers fit, is answered. The gate runs on the incremental build, and beside it the library is compiled once from nothing, in an empty folder of its own, in the idle stretch of `testFast`; the class files of the two are compared, byte for byte, and a difference is red (the curator's form of it, 17:4x UTC: "the default build is incremental, but on the side in the gate, we will run one more build and then compare them bytewise"). It replaces the second compile that the gate makes today.

### 8.15 The rest, settled by the coordinator at 17:52 UTC and told to the curator

The smaller defects of section 4 (3, 5, 6, 8 to 16) are with the worker that rebuilds the workflow, each to be judged and repaired if small. Of the patches in `evidence/patches/`, `D` (`testFast`'s longest part first), `C` (the count beside step 7) and `E` (the compiled microGPT check inside the gate) are taken, `A` and `B` are overtaken by the one JVM and by P-211. The push waits for both microGPT checks. No gate step reads a demo, so a respelled demo re-runs itself alone. The work between two runs is measured after the next batch. Beside a run, planning and reading go on, and no builds during the gate. The launch message lists what the batch decides and deletes. The sentences of the old instructions that carry a rule of the curator's and that go are shown to them.

### 8.14 A rung whose patch is finished

Its worker and its skeptic stay in the run, by the curator's word of 17:21 UTC: the test first, seen to fail, the patch, the test seen to pass, and the skeptic's attack. What goes is the repeats: whole suites, the probe's own runs, a library compiled on the old code (`explorations/reviews/prebuilt-rungs-2026-12-23/REPORT.md`). A rehearsal, all patches on one tree before the launch, is made where the pieces may interact, as for the caches, the checker's kept answers and the one JVM.

### 8.11 The work between two runs

See 8.15: measured after the next batch.

### 8.12 What stays as it is, and why

The one full gate at the end of a batch, with every test in it; the limit of 120 seconds for a compile (8.3); a worker and a skeptic for each rung, also for a finished patch (8.14); four agents at once (8.9). The phone gets no second file: a launch writes the batch and its number of rungs into the state file that the curator's widget reads (review-queue item 674, answered at 17:57 UTC).

### 8.16 The four rules that leave, and the judge's text

The coordinator put the four into the chat at 19:00 UTC on 2026-12-23, each with what does its work now, and the curator answered at 19:01 UTC: "Yes, those four can go". Three of them stand elsewhere: no test's output is compared with an earlier run (P-103, in the `fortress-repo` skill); a decision record for a change of the text (the skill's `specification.md`); the suites at four threads (P-125, in `build.xml`). The fourth, each rung's line for the handover file, goes whole, since the file was retired in October. The same message gave the core of the gate judge's new text, in its own words: a red line is a sign and no proof, a line that is shown to be no fault is cleared and the batch lands, and no change is ordered only to turn the gate green. The curator raised no objection to it. The whole text of the judge and the rules that change are on the page `coordinator/pages/batch-workflow-rules.html`.

By the coordinator's order, only what no gate has to prove landed that evening: the script, the roles' files, the tools with their tests, the manual and these notes. The patch `D`, `testFast`'s longest track first, changes `build.xml`. It waits on the branch `wip/testfast-longest-track-first` for the rehearsal of the next batch, which puts all patches on one tree.

## 9. What was not studied

- **The one library's part of `testFast`:** what its 885 tests need of each other, and what a cut of it into parts would have to keep. It becomes the longest line of the gate once step 7 is shorter.
- **The inside of the first half.** It is about three quarters of a run. The reports explain its length by the number of agents, and not what a worker's minutes go to, beyond the split into thinking and waiting for commands in `coordinator/process-engineering/parallel-lanes-2026-12-22.md`.
- **The time that preparing a batch takes,** from the landing of one to the launch of the next, where the plan and not the landing sets it.
- **The price in tokens of a second agent** that reads the rungs' reports again, if the gather is cut in two.
- **The roles' files.** `PLAN.md` holds what that design must meet. No report asked which of the constraints above live only in those texts and would move with them: by section 2, numbers 9, 11, 17, 18, 29 and 31 are held by sentences in those instructions.
- **What rung S changes** for each place that copies a caches folder. Its section in `CLIMB-BATCH-43.md` was still open.

## 10. What climb batch 43's run and the day of 23 December added

Written for the talk with the curator, before anything of it was built. What was decided on each point is in section 8; what is built, in "Where it stands".

1. **What waiting costs,** counted over all 75 runs, `evidence/08-tokens-and-waits.md`. A wait kept in steps of four minutes writes 8K to 12K tokens an hour; one lost context writes 136K for the gate's agent, about 420K for a skeptic and up to 690K for the review. A second agent writes 100K to 200K before its own first step. So a design cares about who waits: the gate's agent and the commit stage wait with small contexts, and the review waits up to 86 minutes for step 7 with the largest. An answer of about 35K tokens also outlasts the cache.
2. **A repair should repeat only what it can change.** Climb batch 43's repair added one expected failure for walk, and the second gate ran `testSystem` and all 500 programs of step 7 again, 55 minutes, from 08:42 to 09:37. The script ties step 7 to `testSystem` (script:1407-1410, :1739). The library, the compiler and the listed programs were the same: only the new file's own trial was new (`explorations/compile-ladder/climb-batch-43/JUDGE-gate.md`, judge-gate.2).
3. **The count of tests takes no declared loss.** The same gate was red on one line, `testSystem` 1122 to 1121, because a rung had moved an expected failure's assertion into another test and deleted its file, as the batch's record foresaw. It cost a judge, a repair and the second gate. Two ways are open (judge-gate.1): the comparison takes losses that the manifest declares, as step 7 and the checker's count do, or the planner names for each deleted test the one that keeps the count.
4. **A run should record its own load, memory and kills,** every 30 seconds. For climb batch 43 a script of the coordinator's did it from outside.
5. **The refusal of a second wait belongs into the waiting function.** It exists only in the copy that climb batch 43's review read from a file. Most agents paste the function's text, so it must be in the script's own text, and in a form that holds for the whole run: the copy of that day held a fixed window of time. Whether run 2 (climb batch 43b) gets it before the talk is the curator's to say.
6. **A correction can reach an agent at work** only through a file that the agent runs at each call. A brief or a role file reaches the agents that start later. The curator finds this worth formalizing, with tooling, and wants to talk about it first.
7. **Step 7 with two or three programs at a time gains a third, not more.** Measured on 46 programs (`evidence/09-queues/RESULT.md`): the whole step takes 52 minutes with one queue, 38 with two and 36 with three. One program keeps 2.7 of the four processors busy, since Java compiles its own code on threads beside it, so the 20 to 25 minutes of design `A` do not hold. No verdict changed, memory is no obstacle. Slow compiles take 1.6 to 1.9 times as long with three queues, 1.3 to 1.4 times with two, so the limit of 120 seconds, the check on the compiler's speed, would then depend on what runs beside a program. What the step pays 500 times is a cold JVM: an empty program takes 1.9 seconds to compile. Two ways there (the second is measured since, point 10): a JVM that starts from a cache of loaded classes (2.4 to 1.2 seconds for the empty program, one run each: `perf-probes/rational-compile/REPORT.md` way H), and many programs in one JVM, as the harness of `testFast` compiles them. The searches found no earlier investigation of more than the step's two queues; the ones that the curator remembered were the `ant` suites (21 August) and the three microGPT checks (10 December): `evidence/00-start/tests-at-once.md`.
8. **Climb batch 43 made the compiles of step 7 shorter.** Its slowest, `RationalTest`, went from 78 to 108 seconds down to 34. So the measurement of section 7 starts from the new numbers.
9. **The number of lanes stands in every brief** since `f39d660f13` (`climb-batch-workflow.js:295`). A finished agent is found again on a resume by its brief, so a resume with another number of lanes would run every finished agent again; in climb batch 42d, whose brief did not hold the number, a resume went from two lanes to four and ran none again. The number belongs out of the briefs.
10. **One JVM for all the compiles of step 7 takes the step from 52 minutes to about 15.** Measured on the step's whole one-library list, 501 programs (`evidence/09-queues/one-jvm/RESULT.md`): their compiles take 222 seconds in one JVM, where this morning's gate took 2,341 with a fresh JVM for each; the 430 runs, each in its own JVM as today but two at a time, take 469; the library's build before them stays, 207. Every verdict and message is the gate's, and the class files are equal, byte for byte: for 46 programs against a fresh JVM each, for all 501 between two orders. A second compiling JVM saves 43 seconds and doubles the memory. What a program could still see of its neighbours: the compiler remembers an api by its name alone, so two programs with an api of one name in two folders gave a wrong refusal; clearing that memory between programs cures it, at no cost that could be measured. A time limit or a death of the JVM costs its own program alone, since the driver starts a new JVM and goes on; an overflowing stack and a full heap inside the compiler were not tried. The limit of 120 seconds then measures the compiler without its start: `RationalTest` took 24 to 31 seconds. The step needs a driver of about 100 lines in place of the compile in `run-subset.sh`; the harness of `testFast` cannot carry the step as it is, since it has no time limits, no start after a death and other verdict rules. This is the resident compiler that P-150 set aside in October, as one step's own long-lived JVM; that count left the suites and stages out, and step 7 came after it. The decision is the curator's.
