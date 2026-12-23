<!-- The gate of the climb batches, step by step: what each step reads, writes and shares, why it stands where it stands, which step alone found which fault, and what a wrong green would look like if a step lived on another step's products; the constraints for a redesign, hard, soft and left over, read on 2026-12-23. -->

# The gate

## The page to read alone

The gate checks the merged code of a batch once, before it lands. It builds, runs the test suites, runs the interpreter's tests again in compiled form, and measures the checker. In climb batch 42d it took 105 minutes.

**What it has caught.** 89 gates have run since September. 78 were green and 11 were red. Three of the reds were the gate's own fault: a wrong count, a rule since dropped, an old copy in one of its tools. Eight were real: faults of the code, or tests written wrong. Each of these was seen by one step only. So no step that has turned red for a real fault can go because another step covers it.

**What it has never caught.** Three steps have never turned red: the build, the interpreter's own suite, and the repeated runs of 24 programs that use `atomic`. For the interpreter's suite this says little. Until 22 December, workers ran that suite themselves before the merge. Now nobody does, and the gate is the first to run it.

**Why the longest step is long.** The gate's step 7 compiles and runs 476 of the interpreter's test programs. It took 59 minutes. I was asked why they run in one process. They do not. A shell script starts two fresh Java processes for each program, one after another, and nothing stays in memory between them. The script has two queues, one for each of our two libraries, and they run at the same time. In November the two were about equal. On 19 December one commit moved 107 programs to the queue of the one library. Now one queue holds 474 programs and the other 3. So the step lost its parallel half. No document says that anyone chose this.

**What truly holds steps apart.** Four things.
- Two `ant` commands must not run at once in one tree. Each deletes folders that the other uses.
- A folder of compiled results has one user at a time.
- The interpreter's suite and step 7 read the same test files. The parser writes a small file beside each source that it reads, and deletes it. Two processes that read one bad program at the same moment can lose its error message. A test of a refusal could then go wrong. Nobody has seen this happen. It is in the code.
- The machine kills the largest process when all commands together pass 13.35 GiB.

**What only looks fixed.** The checker's count runs alone so that its recorded seconds stay clean. The runs with `atomic` came because the suites once ran at one thread. They have run at four since October. Step 7's time limits, its memory and its one thread come from the first script of September, and no reason was written down.

**Where a saving could give a wrong green.** A step is safe with results made from the code as it stands now. It is not safe with results made before the last change. The worst case is silent: a program runs on an old library and passes. Today most steps make their own results from nothing. That is slow, and it is the guard. Within one gate the code does not change, so results may pass from one step to the next. After a repair they may not.

**One hole is open today.** When a repair changes the code, the second gate works in the first one's folder. Its instructions do not say to empty step 7's part. Three times the agent did it by its own care.

## The five questions, and where each is answered

1. What each step reads, writes and shares: `evidence/02/reads-and-writes.md`, at file:line; what happens when two steps meet: constraints 1 to 8.
2. Why each step stands where it stands: constraints 1 to 11 and 18 to 23; step 7: 2, 9 and 12 to 14.
3. Why these numbers: constraints 13 and 15 to 19.
4. The same work twice: "Work done twice".
5. What each step alone caught: "What each step alone has caught", and `evidence/02/red-gates.md`.

The two later questions, each step's caches folders and the wrong green that another step's products would give, are in "The steps, their folders, and the wrong green".

Three documents of this study are cited and not told again: "07, 5" is constraint 5 of `07-builds-and-caches.md`; "06, 1.6" is item 6 of section 1 of `06-first-changes-held.md`; "rules 2.6" is item 2.6 of `evidence/00-start/rules-of-the-gate-and-builds.md`, the source of each rule.

`S` is `explorations/coordinator/climb-batch-workflow.js`, `B` is `build.xml`, `R` is `explorations/coordinator/tools/suite-compiled/run.sh`, `D` is the driver that `R` copies, `explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh`, all at `6260266268`. "The tree's folder" is `default_repository/caches`. "The track" is testFast's onelibrary track. A "queue" of step 7 is what its files and 07 call a lane. Times are of climb batch 42d's gate, on 4 CPUs at 2.10 GHz, unless a line says otherwise. "By reading" means that no run shows it.

## The steps, their folders, and the wrong green

In the order of the gate. "Own folder" means a caches folder that no other step uses.

- **Step 2, `ant compileAll`, 3 s.** Keeps or empties the tree's folder and `caches-one`. It writes `ProjectFortress/build`, and every later step reads it. *Wrong green:* a build of other code; the stamp over the sources prevents it (F-100).
- **The distance stage, 362 s, beside steps 3 and 4.** Own folder, which it deletes at its start and end. *Wrong green:* on another step's folder it would find the library already checked, and count no errors. It is never red, so only its number would lie.
- **Step 3, two copies of the tree's folder for step 7's prelude queue.** Shares the tree's folder with testSpecData and the atomic runs, which write there later. *Wrong green:* the copies also take what the gather compiled there (07, 6).
- **`ant testFast`, 28 min.** Five own folders in `ProjectFortress/test-caches/`. It deletes the whole of `test-caches/` first. *Wrong green on a filled folder:* a compile of a program never rebuilds a library component that changed, so "the gate could pass a broken library" (`coordinator/process-engineering/build-efficiency.md`, section 8.1). That holds for a folder filled before an edit, not for one filled in the same gate.
- **The copy of the track's folder.** Read later by the compiled microGPT check. *Wrong green:* a copy from the gate before a repair; the step deletes the old copy first (S:1337).
- **`ant testSystem`, 8 min.** Four own folders in `test-caches/`, which it deletes whole first, testFast's among them. *Wrong green on a filled folder:* walk refuses some operator pairs only on the run that analyses them, and accepts them when it reads them back (R-342). A refusal that a test should show would be gone.
- **`ant testSpecData`, 101 s.** The tree's folder. It leaves the entries of its 130 examples there (`evidence/02/logs.txt`). *Wrong green:* a second run on the same build reads them back, so it does not check what the first one checked. This is open today.
- **The atomic runs, 155 s.** The tree's folder: they read the prelude's jars there and compile 24 programs into it. *Wrong green:* `fortress compile` does nothing where an entry looks current, and never looks at the jar (R-757). An old jar would run and print PASS.
- **Step 7, 59 min.** Two own folders, each with a pristine copy, in the gate's log folder. The prelude's come from step 3, the one library's from a build of its own. *Wrong green:* the library of the compiler before a repair (constraint 10). The track's library of the same gate is the same, class for class (`evidence/00-start/compare-library-builds.txt`). But the track's folder holds 373 more jars, its own tests', which step 7 would keep as if they were library.
- **The checker count, 3 min.** Own folder, which the script never empties. *Wrong green:* on a filled folder it checks only what an edit made stale. If that is nothing, it writes no table and exits 1 (06, 1.3). If it is the component alone, errors of the apis are missed, by reading.
- **The comparisons, seconds.** They find the last landed tables through git. *Wrong green:* the wrong table. Both gates of climb batch 38 compared the distance with climb batch 10's (`reviews/batch-38-review.md`, finding 3; repaired in `b9b61c2a2f`).
- **The two checks of microGPT, 4 min each, in the commit stage.** Own folder for each program: empty for walk, a copy of the track's folder for the compiled one.

## The constraints: hard

**1. Two `ant` targets never overlap in one tree.**
- *Today:* "never both at once" (S:1337). testFast and testSystem each delete `test-caches/` whole at their start (B:1287, :1544). These two and testSpecData each delete `test-tmp/`, the temporary folder of all their processes, at their end (B:1325, :1551, :1496). Each target first runs `compileAll`, which takes the build's stamp away and writes it again 3 to 4 s later (B:576-577, :840-902).
- *Why:* "The two targets share the same `test-caches` root, so they must run sequentially" (`explorations/test-suite-speedup.md`, 2026-08-21, `e0f550094e`).
- *Holds:* yes. The second reason, that both filled four CPUs and the gain was 29 s (`coordinator/iteration-cost.md`, D-T5), is gone in part: for testFast's last 14 minutes only one test process runs.
- *If broken:* a running suite loses its folder or its temporary files: mostly red. By reading, the stamp is the worse case: a second `ant` that starts while it is away takes the build for changed. It empties the tree's folder and compiles the Scala classes again under the running suites.

**2. One caches folder, one user** (07, 1).
- *Today:* each queue of step 7 has its own folder, pristine copy, temporary folder, `raw/` and `results.tsv` (R:81-88, D:26-35).
- *If two queues shared them:* after each program the driver deletes every file that the pristine copy lacks (D:73-79). So one queue would delete the other's program between its compile and its run: red. Each driver also empties `results.tsv` at its start (D:170). A listed program without a line is red; a tried one is lost without a word (06, 1.6).

**3. Step 3's copies come before anything writes into the tree's folder** (07, 7). The writers are testSpecData and the atomic runs. By reading, those two write different subfolders. testFast, testSystem, the distance, step 7 and the count do not touch the tree's folder.

**4. The library for the compiled microGPT check is copied between the two suites** (07, 8), since testSystem deletes it.

**5. testSystem and step 7 read the same sources, and the parser writes beside them.**
- *Today:* each parse makes `X.fss.syntaxError.log` beside the source, reads it back and deletes it, whatever caches folder the run uses (`compiler/Parser.java:352-370`, `useful/Useful.java:1018-1031`). The two steps do not overlap.
- *Why:* the team's code. The report on the disk caches read it first: "one can delete the other's errors before they are read" (`reviews/disk-caches-2026-12-22/REPORT.md`, section 9).
- *If they ran at once:* by reading, a program with an error of syntax can lose it in one of the two, so its refusal is not seen. 224 tests of the folder name a refusal, and 65 of step 7's programs pass by one; how many of these are errors of syntax I did not count.
- *A second form:* each of testSystem's four processes lists `ProjectFortress/tests/` for itself at its start, and takes every fourth name (`tests/unit_tests/FileTests.java:918-936`). If a file is there for one and not for another, all later names move. A test is then run twice or by nobody, and only a fallen total would show it. In the five gates whose logs are left, the four lists agree (`evidence/02/logs.txt`).
- *What it does not forbid:* sources without an error. In every gate the distance stage and testFast parse the library at the same time.

**6. The commands share 13.35 GiB** (07, 15; 06, 1.10). Heaps of 4 GB: the distance, the count, step 7's library build, the run steps of compiled tests. 2 GB: step 7's programs. 768 MB: the suites' processes. *If broken:* the kernel kills the largest. Step 7 then says "compile timed out": red, with a false reason (06, 1.7).

**7. Results are emptied first and read last.** `TEST-RESULTS` is deleted at step 2 and read at step 5 (S:1332, :1340; `tools/gate-functions.sh:50-66`). *Why:* inferred: a suite that dies leaves no file, and an old file would stand in its place, a wrong green. With the deletion the row is missing, which is red. Step 5 writes the summary anew and steps 6 to 9 append to it. So none of them may write to it before step 5.

**8. One state of the code, committed, from step 2 to the push.** Step 7 finds the programs to try by `git diff <base> HEAD` (R:57), while the suites read the files on disk. The review commits beside them, but only under `explorations/` and sometimes `Specification/`. If a later edit changes a test file, the script runs the steps that read it again (S:1393-1417). *If broken:* two steps judge two texts of one program.

**9. Each program of step 7 is judged in fresh processes, from a pristine folder** (07, 6).
- *Why:* one program passed or failed by what had been compiled before it (R:27-30, R-1130). The same kind came twice through a shared process: climb batches 6.5 and 31 turned red in testFast on tests that pass alone (`evidence/02/red-gates.md`, 3 and 5).
- *Holds:* R-1130 is closed; the kind is not extinct (07, 6). Two older bars stand against tests side by side in one process: the harness swaps the process's one output stream, and the class loader stops at a second one, 'Second classloader detected' (`explorations/test-suite-speedup.md`, "Dead ends"; `runtimeSystem/InstantiatingClassloader.java:124`).
- *If broken:* a verdict that depends on its neighbours.

**10. A second whole gate must not meet the first one's step 7** (07, 9; 06, 1.1 and 1.2). R:93 keeps the library that it finds. *If broken:* a wrong green. The guard today is the agent's care.

**11. The review and the commit stage wait for step 7.** The review reads the tried programs that failed (S:1221), since they turn nothing red. In climb batch 36 two such failures were findings that nobody in the run had read (R-1139, R-1140). The commit stage lands the new list.

## The constraints: soft

**12. Step 7's programs run one after another within a queue.**
- *Why:* no decision. The driver is a loop over a list, from the first ladder (`07345e5b62`, 2026-09-17). When it became step 7, the two queues were the parallel part: 136 programs in 6 min 28 s, beside a library build and 91 programs, in 8 min 19 s in all (`tools/suite-compiled/README.md`, "The gate's minutes"). That section weighs five other ways, and not more queues.
- *Holds?* No. `ad11144a60` turned 326 and 110 programs into 433 and 3 (`evidence/02/list-by-library.tsv`). In climb batch 42d the prelude's queue ended after 69 seconds of the 59 minutes.
- *What a further queue would share:* the CPUs and the memory, once it has its own folder. No listed program writes a file, by a search for the names of the file writers.
- *What would break first:* the time limit (13).

**13. 120 s for a compile, 60 s for a run** (D:37-38; rules 2.6: no reason found).
- *Today:* `RationalTest` took 88, 108 and 78 s in the last three runs; the next slowest took 53 s at most. Between the two gates of climb batch 42c, on the same code for this step, all compiles together took 2,170 s and then 2,627 s. So the machine alone moves it by a fifth (`evidence/02/logs.txt`).
- *Under more load:* climb batch 40b's second gate ran step 7 for two hours at a load of 15 to 24, with 395 listed programs. It was green, and nothing timed out. The library was smaller then.
- *If met:* red for no fault of the code. No landed `verdicts.tsv` holds a timeout.

**14. Step 7 builds the one library itself, 8 min** (07, 5; rules 2.4). One reason is not written in the tool: two builds are two draws. At climb batch 39b the draw of step 7's build was the bad one, and the program that failed on it had passed on a rung's build. That cause is repaired (R-996).

**15. Every track and shard starts from an empty folder** (07, 3; rules 3.3). *If changed:* a wrong green where the folder was filled before an edit. Within one gate, by reading, no wrong green from an edit; what is lost is the second draw (14).

**16. Threads.** The two suites run at four, pinned (B:1267, :1526; P-125; "we basically activated a blind spot", 2026-10-08T15:53:33). So do the atomic runs. Two steps do not. testSpecData takes its caller's count, 1 in the gate. Step 7's driver takes 1 from `env.sh`. No decision says either (rules 1.11, 2.6). P-125's reason, that Fortress is parallel by default, would fit both. Four threads there would test more, and could turn something red.

**17. Heaps and stacks.** 768 MB and 32 MB for the suites' processes are the team's (rules 3.7). 4 GB and 64 MB for the run steps are a repair: `TimingRungT` overflowed its stack in 8 of 12 runs at four threads without them (`840368f922`). Step 7's 2 GB has no recorded reason.

**18. testFast's order.** Four tracks at once, for four CPUs. The onelibrary track is fifth because it was added last, with 3 tests (rules 3.2). It is now the longest, and waited 225 s for a place. By reading, another order of the tracks breaks nothing, since each has its own folder. The order of the tests *inside* a track is shuffled at each run. That is worth keeping: it brought out the faults of climb batches 6.5 and 31.

**19. testSystem's four shards** saved no time in August and were kept because each has its own folder (rules 3.4). Their counts are compared by the sum, since climb batch 2's false red. So are the four compiled tracks. Any new way to split a suite needs the same care.

**20. The count runs alone; the distance does not.** The count ran beside step 7 once, at climb batch 36b: 140 s against 66 s at the gate before, on a slower machine, with the same verdict. It was moved behind step 7 only because F-240 keeps its seconds (`20b6332e9b`). P-206 now says that no measurement may need a quiet machine. The distance has run beside the suites since climb batch 7, in 71 gates. *If both run beside others:* only their seconds change.

**21. The other steps stand in the order in which they were written.** No source gives a reason for the place of testSpecData, the atomic runs or step 7 (rules 1.11, 2.10). By reading, step 7 shares nothing that moves with testFast, testSpecData or the atomic runs once step 3 is done. Only constraint 5 ties it to testSystem.

**22. The two checks of microGPT stand after the gate, one after the other.** They run on the tree that lands, since the next landing compares with it. The compiled one waits for the walk one, because P-30 times each walk program against its own last run (`compile-ladder/plan-41/gate-step.md`). The walk check failed once, at climb batch 39, where the gate was green and no other step had seen it. The check holds nothing, so that batch was pushed with the fault.

**23. The whole gate runs again after any repair of code** (S:1669-1723). At climb batch 42c the repair changed walk alone, and about 70 of the second gate's 112 minutes went to steps that read nothing of walk (`reviews/batch-42c-review.md`, section 6). To run less, the script would have to know what each step reads.

## The constraints: left over

- **The second queue of step 7** serves 3 listed programs and the tried ones.
- **The first reason of the atomic runs.** The suites ran at one thread, and `AtomicTopLevelVar` passed at one and lost updates at four (`coordinator/process-decisions-review-1.md`, decision 3). Since 2026-10-08 testFast runs all 24 programs at four threads. What is left is three runs in place of one, and a time limit, which the suites' run steps do not have (rules 1.15).
- **The count's number.** It has been 0 since climb batch 22, as has the distance. The track compiles the fourteen components whole at every gate (07, 16). P-39 is the curator's.
- **Words that are no longer true:** "about 8 minutes" and the passage on the ladder regression in the gate's brief (S:1350); "about 4 minutes" in step 7's README.

## Work done twice

- **The one library, compiled:** by the track and by step 7. Left so by the README's two reasons, one of them gone (14).
- **The one library, checked:** four times: the track, step 7, the count, the distance (07, 16).
- **The prelude, compiled:** by three tracks, and by step 3 if the build emptied the folder. Left so because a filled folder saved only 20 s in October (15).
- **Walk's library, analysed:** by four shards, and by testSpecData if the tree's folder is empty.
- **The 24 atomic programs:** once in testFast, three times in step 6.
- **`compileAll`:** four times, 3 s each.
- **Not a repeat:** testSystem and step 7 run the same programs on two different paths.

## What each step alone has caught

Each case with its message and source: `evidence/02/red-gates.md`. Every gate's result: `evidence/02/gates.tsv`.

- **testFast: six reds.** The compiler track: climb batches 6.5 and 31, both by the order of the tests in one process. The library track: 6.5b, a wrong key in a test. The onelibrary track: 35, the JVM refused the library's classes, and 42, a new rule refused a test. The misc track: 42c, a test written wrong. The othercompiler track: none.
- **Step 7: two reds.** 39b, a wrongly drawn method in the library's build; 40b, `RationalTest` no longer compiled. The ladder regression, which it replaced on 2026-11-24, showed nothing in 51 landed gates. It was given up because it compared printed output with a baseline (P-103).
- **testSpecData: one red.** 42c, a new check of walk refused a valid example.
- **The count: two reds.** 3, the total rose, which is no longer red. 38, its own copy of a source was old.
- **The comparison of test counts: one red,** false, at climb batch 2.
- **The build, testSystem and the atomic runs: none.** The distance cannot be red.

## What I looked for and did not find

- A gate turned red by load. testFast took 21 min 50 s at a load of 7 to 8 (climb batch 6.5b), and step 7 two hours at 15 to 24 (40b), both without a timeout. `ArrayStoreJUTest` timed out by the pool's schedule (R-1069).
- A reason for step 7's limits, heap and thread count, for three atomic runs, or for the order in 21. I looked in the first commits, `compile-ladder/REPORT.md`, the README, the sources of `gate.md` and the catalogue.
- A run or a proposal of more than one queue for one library before 2026-12-22.
- A case where the parser's files met.
- A gate in which testSystem ran beside any step but the distance.
- The gates of climb batches 13b and 15b in the journals. They ran by hand; both landed green.

## What only a measurement would settle

1. **Does 120 s hold with three compiles at once?** `RationalTest`, `NumberMixedEqualityWalk` and `SmallIntegerTypes` compiled at the same time, each in its own copy of the pristine folder, once: about 3 minutes.
2. **Can two processes lose an error of syntax?** Two loops of `fortress parse` on one bad file, 50 times each, counting the runs that exit 0: about 2 minutes. It decides constraint 5.
3. **What does testSpecData say at four threads?** One run with `FORTRESS_THREADS=4`: 2 minutes.
4. **Do three atomic runs see more than one?** On a build with one known lost update put back, `AtomicTopLevelVar` run ten times. Two of two runs failed on the old tree, which says that one run would do.

## Hand-overs

- **Defects, read in the code; no run shows them.** Constraint 5, both forms. testSpecData reads its own earlier entries (`build.xml:1474-1497`). A second `ant` within the 3 s without a stamp (constraint 1). Constraint 10 is in 06 and 07.
- **For FACTS.** Which step turned red in the 89 gates, with its limit: until 2026-12-22 workers ran the suites before the gate. Without it, a later worker could drop a step because another seems to cover it. Evidence: `evidence/02/gates.tsv`, by `gates.py` beside it.
- **For the skills.** `gate.md` should say that a second whole gate starts with step 7's folder empty. S:1350 should lose its old words.
- **Decisions, questions for the curator:** none.

## The evidence folder

`evidence/02/` holds: `reads-and-writes.md`, each step at file:line; `red-gates.md`, the cases; `gates.py` and `gates.tsv`, all 90 results of gate agents; `list-by-library.sh` and `list-by-library.tsv`, step 7's two queues at each commit; `extract-logs.sh` and `logs.txt`, lines of the gates' logs, which git does not hold; `his-words.md`, the curator's messages on the steps.
