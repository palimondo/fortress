<!-- What the climb batch workflow builds that is slow, who builds the same thing again, how built things are copied, what the second library added, what the switch-over will remove, and which wrong results a copied build can give: the constraints on sharing builds, each with its reason, read on 2026-12-23. -->

# The builds and the caches

## The page to read alone

Fortress has two libraries for compiled programs today. The compiler's own small one is called the prelude. The interpreter's large one is called the one library, because it will be the only one. A compiled program needs the library compiled first. The result goes into a folder, the caches folder.

**What is slow.** The one library takes about eight minutes to compile. The prelude takes about one. In climb batch 42d, between the merge and the end of the gate, the one library was compiled three times from nothing: by the gather, by `testFast`, and by step 7, which runs the interpreter's tests compiled. That is about 24 minutes, one after another. All three gave the same classes. So did all four builds in climb batch 42c's two gates. The gather's build is gone from the next run. Two are left, about 17 minutes.

**Why nobody shares it.** There were two good reasons, and neither fits this case.
- In August every test process got a folder of its own, because two processes that write one folder spoil it. That still holds. But a copy takes seconds.
- In October a filled folder for the test suites was measured and refused. The danger was that an edited library would be tested as its old self, and pass. The gain was about 20 seconds. Both were judged for the prelude, and for folders kept from an earlier run. Between two steps of one gate nobody edits code, and the gain is eight minutes.

**One thing is lost if step 7 takes the other build.** Today the library is compiled twice, by two separate processes. Twice, in climb batches 35 and 39b, a fault of the compiler made one build good and another bad from the same code, by chance. Two builds are two chances to see that. The known causes are repaired since 11 December. The seven builds since then that are still on disk agree in every class.

**What the second library changed.** It added a second folder, a second set of run-time classes, a fifth test track and a second lane in step 7. The doubling itself costs little now, because the prelude's lane is one minute beside an hour. The cost is that the one library is large, that it grew in December, and that a third of the compiled tests and nearly all of step 7's programs now stand on it.

**What the switch-over will take away.** The prelude, its folder, its lane, its three test tracks' own builds, and one report stage. It will not take away the eight minutes. After it, each place that builds the prelude today needs the one library instead. If each still builds its own, the gate gets slower, not faster. And step 7 will grow from 477 programs toward the 1,121 of the suite.

**What the copying tools forgot.** They were made for one library. The tool for the old code copies only the prelude's folder. The tool for single tests cleans only the prelude's folder, and a test once passed on a stale program because of it. The base build that every worktree is copied from holds no compiled one library. So four of the first eight workers of climb batch 42d each started to compile it again, on code that nobody had changed.

**A danger that no rule names.** Step 7 keeps the library that it finds in its work folder and never asks which compiler made it. When a repair changes the compiler, a second gate runs in the same folder. The script does not say to clear it. In the three cases that I read, the gate's agent moved the old folder away by its own care. Without that, step 7 would test the repair against the library of the broken compiler, and could be green.

**What will move soon.** The next batch's second run gives every entry in the folder a record of what it was made from. That changes the rules that all the copying tools rest on. A design that rests on file dates would be overtaken within a batch.

## The five questions, and where each is answered

1. Every slow build, with its cost, inputs, products and users: `evidence/07/slow-builds.md`. What is built twice: constraints 5, 10, 16 and 18 here.
2. The ways of sharing: constraints 1, 2, 6 to 8, and 10 to 13.
3. What the second library added: "What the second library added, by date", below.
4. What the switch-over removes: "What goes and what stays", below.
5. Wrong results: "Wrong results that a shared build can give", below.

The study's catalogue, `evidence/00-start/rules-of-the-gate-and-builds.md`, gives the source of each rule. It came after this report was written and agrees with it. Its item 2.4 is constraint 5 here, 2.5 is 6, 3.8 is 8.

An earlier study answers part of this, and I did not work it out again: `coordinator/process-engineering/cache-sharing.md` (how the seeding came about; 245 of 425 builds to climb batch 9 were repeats), `build-efficiency.md` beside it (the build's stamp; seeded suites refused), `coordinator/build-cache-exploration.md` (what a copy must change), `reviews/disk-caches-2026-12-22/REPORT.md` (when an entry is valid, and thirteen library builds in one gate). Where today's evidence differs from them, the constraint says so.

In what follows, "the fourteen" are the one library's components that `ProjectFortress/one_library_tests/OneLibraryComponents.test` names, and `run.sh` is `explorations/coordinator/tools/suite-compiled/run.sh`, step 7's runner. `workflow.js` is `explorations/coordinator/climb-batch-workflow.js`. Timings are of climb batch 42d's host unless a line says otherwise: 4 CPUs, Intel Xeon at 2.10 GHz, family 6, model 207, booted 2026-12-22 10:35 UTC, JDK 25.0.5.1.

## The constraints

### 1. A caches folder has one user at a time. Hard.

- **Today.** Each test track, each shard and each lane of step 7 has its own folder: `build.xml:1264-1265`, `:1524-1525`; `run.sh:82-86`. A user makes its own copy.
- **Why.** `explorations/test-suite-speedup.md`, 2026-08-21, on running the suites at once: "UNSAFE without cache isolation (mid-run wipes + no locking anywhere in the cache layer". Built in `e0f550094e`.
- **Does it hold?** Yes. An entry is written in place, with no lock and no temporary file (`nodes_util/ASTIO.java:115-120`). R-1616 shows a half-written entry that every later run takes as whole.
- **If broken.** Mostly loud: "bug! Error reading node type". Once silent: with `CompilerBuiltin`'s tree cut in half, a compile exits 0 and writes other bytecode (`reviews/disk-caches-2026-12-22/REPORT.md`, 3.4). A user that only means to read also writes: each compile rewrites the native wrappers and the helpers' entry.
- **What it does not forbid.** A finished folder may be copied to any number of users. The copy of 131 MB took seconds in climb batch 42d: `testFast` ended at 17:37:00, and at 17:37:12 the next suite had checked its build and made its folders.

### 2. A copy is good only for the same compiler, the same library sources, the same library, the same path, and with its dates kept. Hard.

- **Today.** The entry's name holds a hash of its source's absolute path, and its text holds the path. An entry counts as current if no source that it depends on is dated later. Nothing compares the compiler, the library chosen or the source's content (F-589). Within one tree a plain `cp -a` is enough. The first shared build of the workflow says so, in the gate of `a0fcf0a966`, 2026-09-19: "which is the same path in this same tree, so the copy is valid here and only here".
- **Why.** The team's code. The names: `compiler/NamingCzar.java:263-265`. The dates: `repository/GraphRepository.java:576-640`.
- **Does it hold?** Yes, until climb batch 43's second run, rung S (`coordinator/CLIMB-BATCH-43.md`, "S. Each cache entry with a record that one function judges").
- **If broken.** With older dates the library is compiled again, minutes and no harm. With the wrong compiler or library: a green result on the wrong code, in silence. With a link in place of a copy, the compiler reads and writes the main tree (`coordinator/batched-climb-review.md`, finding 2, measured).

### 3. A folder filled before an edit must not serve the tests after it. Hard across an edit; it says nothing against sharing between two steps on one code.

- **Today.** `testFast` and `testSystem` delete all test folders at their start (`build.xml:1287`, `:1544`), so each suite builds its libraries cold.
- **Why.** `build-efficiency.md`, 8.1: "a track seeded from an earlier run, or from `default_repository/caches`, would run a library edit's tests against the old library jars, with no warning, and the gate could pass a broken library." For a compile never builds the library under a program (F-449).
- **Two more reasons there, on the gain.** A library built first for all tracks saves "about 20 s of wall time", since three tracks fill at once. And "nothing here shows" that such jars equal what a track makes itself.
- **Do they hold for the one library?** The danger does, across an edit. The other two do not. Its two builds run one after the other, not at once, so the second is a whole loss of eight minutes. And the equality is now shown, seven builds in two code states (constraint 5).
- **Within one gate** no step edits code: "You change no source and commit nothing" (`workflow.js`, the gate's role). The review beside it commits under `explorations/`, and a commit of its that touches code makes the whole gate run again. So the two steps read one state of the code.

### 4. The fourteen compile in one order, first in their process. Hard for equal classes, soft for verdicts.

- **Today.** One `.test` file names them in the order of their dependences, and the track runs it before any other test (`tests/unit_tests/FileTests.java`, `compilerSuite` with a first file). Step 7 and the byte oracle run the same file.
- **Why.** Climb batch 34b: "Fourteen files, shuffled among the track's other compiles, made the one library's dispatch of `denominator` take `Ratio`, and every run test died" (`reviews/batch-34b-review.md`, section 2; R-1100).
- **Does it hold?** R-1100 is fixed (`da5f707779`). Two weaker reasons remain. The numerals: `FortressBuiltin` writes other classes after `FortressLibrary` than before it (R-1540). The names: `List`'s jar numbers two types by all that its process checked (R-1667). Both forms run alike.
- **What follows.** The build is one chain in one process. `FortressLibrary` is 218 of its 478 seconds and `RangeInternals` 119. The checks do not need the order, since a check reads apis alone (F-588). The code generation does. Climb batch 43's rung S is to end both weaker reasons.

### 5. Step 7 compiles the one library itself. One written reason is gone, the other is a choice of files, and one was never written. Soft.

- **Today.** `run.sh:91-100`, 478 s, before the first program of its long lane starts.
- **Why.** `suite-compiled/README.md`, "The gate's minutes", 2026-11-24, on taking `testFast`'s jars: "which saves the 167 s: the copy must come between the two suites, and that folder also holds the track's own programs. Not taken."
- **Do they hold?** The first does not. Since `7e315dfe7e`, 2026-12-12, the gate makes that very copy at every run, for the compiled microGPT check (`workflow.js:1337`). The second does as the copy stands, since the prune would keep the track's programs. It ends if the right files are picked: step 7's folder holds 69, the track's 902, and all 69 names are among them.
- **Are the two builds the same?** The comparison of climb batch 42d's gate found every class equal. I ran its script on four more pairs: the two builds of each gate of climb batch 42c, its first gate's against its second's, and the gather's of 42d. No class differs in any of the 14 jars. `FortressLibrary`'s tree differs in 36 to 287 lines, all positions in the source. The helpers' entry differs, and nothing reads it (F-591). `evidence/07/compare-more-builds.txt`.
- **The reason that nobody wrote down, inferred.** Two builds are two draws. In climb batch 35 one build of the compiler compiled `isFinite`'s call one way in the track's process and another way in every `fortress junit` run (`reviews/batch-35-review.md`, section 3). The track was red. Step 7's build has the form that was good. In climb batch 39b a listed program passed over one compile of the library and died over another, from the same code: "the bridge is a draw of the order" (`reviews/batch-39b-review.md`, section 6). With one shared build, one of the two is never seen. The causes are fixed, R-1100 by `da5f707779` and R-996 by `9c7b8e514e` of 2026-12-11. F-354 has the class files equal under three settings of the hashes, for the parts that it compared.
- **If shared.** A bad build would fail in both places, not one. A fault that depends on chance would have one chance fewer to show. Nothing else that I found breaks.
- **Independent parts, a finding.** Step 7's build reads `build/`, `build-one/`, the library sources and its test file, and writes only its own folder. `testSystem`, `testSpecData` and the atomic runs neither write what it reads nor read what it writes. What binds them is CPU and memory (constraint 15).

### 6. Each program of step 7 starts from the same folder, pruned after every program. Hard.

- **Today.** `run.sh:86` makes the driver prune after each file. The prune deletes what the pristine copy lacks (`run-subset.sh`, `prune_cache`).
- **Why.** `tests/OverloadSingleParamUnbounded.fss` "passed where an earlier compile had left the api Executable's analyzed entry in the caches and failed where none had" (`run.sh`, header; R-1130). It had entered the list by a run that pruned every tenth file. So a program's verdict hung on its neighbours.
- **Does it hold?** R-1130 no longer shows, in eight compiles of eight, and its row is closed. Nobody traced what cured it. The kind is not extinct: 290 of 404 programs get other classes by the folder's state (R-1576), a program is refused or runs by it under walk (R-342).
- **Does the prune do its work?** The library's files, yes. After 489 programs, step 7's folder in climb batch 42d differed from its pristine copy in the helpers' entry alone (extract 8).
- **A weak place.** The prelude's "pristine" folder is not what the library order leaves. It is a copy of the main tree's own folder, with all that the gather ran there. In 42d it held eleven jars of tests and the very entry of `Executable` that R-1130 turned on. In 42c's first gate it held one such jar and that entry, in its second gate neither (extract 7). No wrong verdict is known from it. Three listed programs and the tried ones use it.
- **If several programs run at once,** each lane needs its own folder and its own prune.

### 7. The prelude's copies for step 7 come before anything else compiles in the tree's folder. Hard in its place, one second long.

- **Today.** The gate's step 3 (`workflow.js:1336`), two copies, before the suites and the atomic runs, which compile 24 programs into that folder.
- **Why.** The copy "is what saves the 145 s" of the prelude's build (`a0fcf0a966`), and must hold no program's entry.
- **Holds?** Yes. Its worth fell: since 2026-12-19 the prelude's lane has 3 listed programs, and took 70 s in all.

### 8. The copy of `testFast`'s jars must come before `testSystem`. Hard only because `testSystem` deletes folders that it does not use.

- **Today.** `workflow.js:1337`. `testSystem` deletes the whole of `test-caches` (`build.xml:1544`) and uses only `system-0` to `system-3`.
- **Why.** I found no reason on record for deleting the other suite's folders. The line came with `e0f550094e`, so that each shard starts cold. The targets for single tracks delete only their own (`build.xml:1147`, `:1201`).
- **What it cost.** In climb batch 34b the skeptic compiled the fourteen again, "since no tree held their jars: `ant testSystem` had deleted `ProjectFortress/test-caches`" (its review, section 7).
- **If `testSystem` and `testFast` ran at once,** this line would delete the folders of the tracks that run.

### 9. A second whole gate must not meet the first one's folder of step 7. Hard, and no line of the script guards it.

- **Today.** `run.sh:93` returns at once if the work folder holds `fortress.FortressLibrary.jar`. It asks for no stamp. A whole gate after a repair uses the same `tmp/gate-batch-<N>/`. Its brief removes `TEST-RESULTS` and the copy of the track's jars, and not `suite-compiled/`. Its step 3 would copy the new prelude into the old folder as `ladder-caches/caches`, where nothing looks.
- **What saved it.** The agents. In climb batches 40b and 42c each read `run.sh` and moved the first gate's files aside, "Mark gate start, move an earlier gate's files aside" (`evidence/07/gate-caches-commands.txt`). Climb batch 38's review says the same of its second gate. That is three of three that I read. No instruction asked for it.
- **Why the guard in `run.sh` exists.** For a step 7 that was cut off, and for a gate that runs only some stages again on the same compiler (`workflow.js:1772`, `:2173`). There the reuse is right.
- **The reuse has been seen to matter once, on one code.** Climb batch 39b's second gate, meant for step 7 alone, "ran on the compile that kills the program", since the first gate's library was reused (its review, section 6).
- **If it fails.** Step 7 tests the repaired compiler over the library of the compiler before the repair. A false green, or a red that is not real. Read in the code. No run shows it.
- **In the rungs** the same guard is met by agents who give the runner a folder of theirs. In the four runs of climb batch 42, one of them used a folder again across a build, W2 in 42b, whose change was in walk, so its library was still right. The others removed the folder or named a new one (`evidence/07/step7-folders.txt`).

### 10. One base build for a batch, and nobody runs in it. Hard. That it lacks the one library is no decision.

- **Today.** `climb-batch-workflow.md`, "Before the launch", step 2: `ant compileAll`, the prelude's five compiles, one walk run. About 200 s. Every worktree is copied from it in 3 s.
- **Why.** The curator, 2026-10-02, 19:27 UTC: "We just mechanically take the latest uh, build and share it between each rung like fr from the same baseline. Like I want to eliminate all waste of this type." It ended 3 to 7 minutes of building for each worker and skeptic.
- **Nobody runs in it,** since any run writes into the folder that all copies come from. `old-fortress.sh` is the one way in.
- **The gap.** The manual's step 2 does not name the fourteen. The records of climb batches 39 to 41 did: "with the one library's fourteen jars compiled into its `caches-one`" (`CLIMB-BATCH-40.md:1053`). In climb batch 42's record I found no such line. The base build of 42d holds none (extract 10).
- **What that costs.** `seed-worktree.sh` copies and rewrites that folder too, and has nothing to copy. In 42d four of the first eight workers, W4, G3, C6 and A3, started a build of the one library before their first build of their own code, so on the base's code. Under those eight agents none of the seven builds that step 7's runner started came to its end (`parallel-lanes-2026-12-22.md`).
- **The same product elsewhere.** The gate before had built and compiled this code: no line under `ProjectFortress`, `Library`, `bin` or `build.xml` differs between climb batch 42c's landing and 42d's base. `cache-sharing.md` left this unchecked. It holds here.
- **Its limit.** After a worker's own edit of the compiler the seeded library is void, by constraint 14.

### 11. Seeding rewrites names, texts and dates. Hard while entries hold the tree's path.

- **Today.** `explorations/coordinator/tools/seed-worktree.sh`: names by the new path's hash, the path in every tree and jar, the base's dates on equal files, a later date on files that differ.
- **How it came.** From 17 September to 2 October a warm copy was called impossible, on one measured fact, "the file names differ" (`cache-sharing.md`, section 1). Then two faults of the tool itself. First, copies dated after the sources: "A branch whose Java differed from the base was seeded with the build dated after its sources, so `ant compileAll` never recompiled the differing `.java` files" (`build-cache-exploration.md`, section 6). A worker would have tested the base's classes. Found by a measurement, fixed in `5b0a82d97e`. Second, the second library's classes, `build-one`, were not copied, so the first build emptied the seeded folders (F-404, fixed `88f286dc30`).
- **What guards it now.** It refuses a base that is not built or not clean, and prints a warning where the branch changes the compiler. The manual has one trial seed before a launch. I found no wrong verdict from a seeded worktree after October 3.
- **Rung S and later S5 of the disk caches' plan** change the ground: records in place of dates, then entries without paths.

### 12. The old code beside the new needs a private folder, and for the one library a hand-made one. Hard, with a leftover.

- **Today.** `old-fortress.sh:39` fills a new private folder from the base's `default_repository/caches`. It does so under `FORTRESS_LIBRARY=one` too.
- **Why private.** Two agents must not write one folder. Measured in `build-cache-exploration.md`, section 6: 0.04 s and 36 MB, and nothing left in the base.
- **What the second library broke.** Three rungs found and wrote down the same detour, `caches-one` copied by hand first (`rung-library-scalar-float/REPORT.md:219`, `rung-compiled-pair-dispatch/REPORT.md:275`, `rung-grammar-templates-compiled/REPORT.md:213`), and a fourth another (`rung-library-saturating-operators/REPORT.md:427`), all under `compile-ladder/`. The fourth let the private folder hold both libraries, which R-1619 shows can keep the wrong jar. With an empty base there is nothing to copy either.

### 13. The tool for single compiled tests cleans one of the two folders. A defect, soft.

- **Today.** `climb-batch-N/merged-tests/junit.sh:25` removes a test's old entries from `default_repository/caches`, whatever library is chosen.
- **What it did.** In climb batch 41's grammar rung "its run case passed on the jar that step 1b's link had left in `caches-one`" (`rung-grammar-templates-compiled/REPORT.md:70`). The worker expected a failure and so noticed. The review filed it as "A tool that lets a stale jar pass" (`reviews/batch-41-review.md:384`). It stands.
- **It matters** because the compiled tests moved to the one library on 2026-12-19.

### 14. A changed implementation empties both folders of the tree. Hard as a rule, coarse by choice.

- **Today.** `build.xml`, "The caches and the implementation": a hash over the whole built implementation. If it changes, `caches` and `caches-one` go.
- **Why.** `build-efficiency.md`, section 2: "A rule finer than "the implementation as a whole" would need a proof per cache and per package, and the record has none." Before 2026-10-08 every build emptied them.
- **Does it hold?** Yes. Its price shows after a repair of walk alone. Climb batch 42c's second gate built both libraries again after an edit of walk's `Constructor.java`, and every class came out equal (constraint 5).
- **It does not reach private folders.** `harness-one.sh` has a key of its own, the stamp and a hash of the library sources. `run.sh`, `mg-compiled.sh` and the old code's folders have none.
- **If loosened.** Old entries stay in use with no word.

### 15. Two processes of 4 GB at once, not more. Hard on this machine.

- **Why.** Under eight agents the kernel killed at least 18 processes for memory. Seven were builds of the one library, 6 count stages, 5 distance stages (`parallel-lanes-2026-12-22.md`). The commands' limit is 13.35 GiB.
- **A finding against the size.** The track compiles the same fourteen in a heap of 768 MB (`build.xml:150`), `FortressLibrary` in 229 s beside other tracks, where step 7 gives it 4 GB (`run.sh:96`) and took 218 s. So the build does not need the 4 GB, at this library's size.
- **Holds?** It turns on the machine and the library's growth.

### 16. The count and distance stages check the same library again, with classes of their own. Soft, and one of the two reasons has weakened.

- **Today.** Each compiles changed copies of the checker, puts them before the build, and checks from an empty folder: 180 s and 362 s. In one gate `FortressLibrary` is checked four times: count, distance, track, step 7.
- **Why.** P-39: "the count checks only the `FortressLibrary` component (F-53), so a native binding moved onto a helper in another component is checked by the distance alone". Both run with the checker's memo off (F-43).
- **Does it hold?** By reading, in part. Since climb batch 34b the track compiles all fourteen whole at every gate, so an error of the checker in any of them turns the gate red (F-34). P-39's reason was written on 2026-10-31, three weeks before. What only the stages give: the number, the sites, the run with the memo off, the crash line. Both numbers have been 0 since climb batch 22.
- **Whose it is.** P-39 is the curator's. It keeps the distance "until the switch-over lands".
- **Their entries cannot be shared** with the others: another checker made them, and both have their own copy of its classes.

### 17. Each compiled microGPT program has its own copy of the library. Hard.

- **Why.** "two programs' components of one name (C4's `FlatArrays`, which C5's layout also holds) would share one `bytecode_cache/FlatArrays.jar`" (`compile-ladder/plan-41/gate-step.md`). R-1612 shows the wrong program run for that cause.
- **Today.** Three copies of 131 MB, 230 s in all, almost all of it compiling. No other step of the gate compiles these programs. The text still says "about 70 MB".

### 18. Walk's library is analysed anew by each process that starts empty. Soft.

- **Today.** The four shards of `testSystem` at once, 53 to 55 s with the first test, and six runs of the walk microGPT check one after another.
- **Why.** For the shards, `build-efficiency.md`, 8.1: a shared start would save "about 13 s of a 141 s suite", refused as "under a tenth of `testSystem` for one more mechanism".
- **Does it hold?** The share is about the same today, a first test of 55 s in 488. The microGPT check belongs to another report.

### 19. The prelude that the tracks test is not the prelude that step 7 uses. Soft, by reading.

- The tracks' first `link` builds it. The tree's folder gets it from the five commands. The two orders give `CompilerLibrary` 67 different classes of 213 (R-1540). They run alike.
- So one cannot stand for the other in a comparison of classes. I found no comparison of a track's own jars. `testSystem` deletes them.

## What the second library added, by date

The gate's minutes are from the landed summaries and the reviews. The two hosts differ by 1.3 to 1.8 times, so read them as sizes.

- **2026-11-17, climb batch 33, `c7ba100d14`.** `FORTRESS_LIBRARY=one`; the folder `caches-one`; the fifth track of `testFast`, with 3 tests. Added no visible time: `testFast` 8 min 53 s against 9 min 21 s before.
- **2026-11-21, climb batch 34b, `f6469d96ec`.** The second set of run-time classes, `src-one` and `build-one`; the fourteen compiled in the track, `FortressLibrary` alone 135 to 160 s. Still hidden, since the track ran beside longer ones: 11 min 5 s against 11 min 45 s.
- **2026-11-24, `0308671be8`, first at climb batch 36's gate.** Step 7 as it is now, two lanes side by side, in place of a comparison of about 4 minutes. 8 min 19 s in its trial, 167 s of it the fourteen; about 15 minutes at that gate, which took 33 minutes against 22.
- **2026-12-12, `7e315dfe7e`, first at climb batch 41's landing.** The compiled microGPT check and the copy of the track's jars. 143 s on the 2.30 GHz host.
- **2026-12-19, climb batch 42b, `cc3fbfa7bc` and `ad11144a60`.** 198 test files moved to the one library. The fifth track went from 250 to 892 tests and became the longest, 15 minutes. Step 7's list went from 326 and 110 programs to 433 and 3. That ended the balance of the two lanes: since then step 7 is one long lane. `testFast` 18 min 28 s against 13 min 11 s, step 7 about 36 minutes against 29.
- **2026-12-20, climb batch 42c, `e143d45f00`.** Four small integer types in the library. The checker's work over it rose by 57 % (`perf-probes/checker-library-growth/REPORT.md`). The fourteen now take 478 to 524 s. They took 167 s on 2026-11-24 at 2.30 GHz, and 166 s on 2026-12-12 in a run whose commit names no host.

**Ways of sharing that it broke or left behind.** `seed-worktree.sh` for a week (constraint 11). The base build since climb batch 42 (10). `old-fortress.sh` (12). `junit.sh` (13). The gate's copy of the libraries for step 7, which has the prelude's and not the one library's (5, 7).

## What goes and what stays at the switch-over

By P-37, P-39 and `PLAN.md`, "Phase 4. The switch-over", step 4.

**Goes, so temporary:**
- the prelude's files, and so the library order as it is; the prelude's lane of step 7 and its two copies;
- the two folders and the variable; `build-one` beside `build`, one of the two sets of run-time classes (PLAN's N5);
- the three tracks' builds of the prelude, 96 to 103 s each, as their tests move;
- the distance stage;
- every fault that needs two libraries in one place: constraints 12 and 13, R-1619.

On the clock of climb batch 42d's gate that is little: the prelude's work ran beside longer work. In the gather it was one minute.

**Stays:**
- the build of the fourteen, about eight minutes for each state of the compiler;
- everything about copying: one user a folder, paths, dates, the stamp;
- walk's own trees of the same library, until walk runs the checker (P-12) and the two paths can share one set (`disk-caches` report, S6).

**Grows, by reading:**
- Each place that builds the prelude today will need the one library: the base build, the gather, each worker after an edit of the compiler, the atomic runs, single compiled tests. Today a worker waits one to two minutes there. It would be eight.
- Step 7: "At the switch-over, every program of the suite runs on both paths" (P-103). 477 programs are listed. The suite has 1,121.

**May shrink for another reason:** the four patches of `perf-probes/checker-library-growth` took the count stage from 202 to 84 s in one pair of runs. They are in climb batch 43's first run. Nobody has timed the build of the fourteen with them.

## Wrong results that a shared build can give

**Caught today:**
- *A library that does not compile or that the checker refuses:* `OneLibraryComponents.test`, red.
- *A folder of another compiler in the tree's own folders:* the stamp empties it. In `harness-one.sh`: its key.
- *A base build that is unbuilt or edited:* `seed-worktree.sh` exits 2. `old-fortress.sh` refuses a private folder inside the base.
- *A copied folder that cannot run a program at all:* step 7's first program, `library_tests/Integer1`, must print PASS in each lane.
- *A missing library jar:* a loud stop at the first class. Exit codes do not show it (R-757, R-1242), the count of five jars does.
- *Run-time classes of the other library:* 'The type ZZ of the library that the compiled path reads is not compiled over ...' (F-404).
- *A half-written tree:* mostly loud.

**Caught only by an agent's care:**
- the first gate's library in the second gate's step 7 (constraint 9);
- a stale program in `caches-one` (constraint 13);
- a source replaced by an older file, which needs a `touch` (R-1613).

**Would pass unseen:**
- a private folder kept across a build of the compiler: `run.sh`, `mg-compiled.sh` and the old code's folder ask for no stamp;
- a library edited and not compiled again under a program: the old body runs (F-449);
- a program that keeps a constant of the library's old text (R-1611);
- an api of the library's root that is out of date (R-1615);
- two programs of one name in one folder: the other one runs (R-1612);
- a verdict that hangs on what the folder held before, of R-1130's kind, if a listed program ever meets one: the pristine folder makes the verdict repeat, not right. The prelude's differs from gate to gate (constraint 6);
- a fault that shows in one build and not in the next, if there is only one build (constraint 5);
- the native wrapper of a helper whose method was renamed, in a private folder: the compile says nothing and the run dies (R-1617).

Rung S of climb batch 43 is written to end R-757, R-1576, R-1611 to R-1619 and R-1667. Its section warns of "A command that now compiles again where it did not, in a use that a script or a test of ours relies on." Every copy in this report is such a use.

## What I looked for and did not find

- **A reason why `testSystem` deletes the tracks' folders.** Searched: `git log` of `build.xml`, `e0f550094e`, `test-suite-speedup.md`, `iteration-cost.md` D-T5, `build-efficiency.md`.
- **Who dropped the one library from the base build, or why.** Searched: `CLIMB-BATCH-42.md` for the base build, the manual, the coordinator skill. No decision. The manual never had it.
- **A gate where step 7's own build and the track's disagreed.** None found. Climb batch 35's case is from the week before step 7 existed. Climb batch 39b's review compares step 7's build with others, not with the track's, which was deleted.
- **A wrong verdict from a seeded worktree after 2026-10-03.** Searched the reviews of climb batches 11 to 42d for it.
- **A rule that a second gate clears step 7's folder.** Searched `workflow.js`, the manual, `gate.md`, the scenario checker. `gate.md` clears `tmp/gate` for a gate run by hand. The script's folder has another name.
- **The hours that workers lost to building the one library.** The transcripts give starts (`evidence/07/scan-builds.txt`), and ends only where an agent printed them.

## Questions that only a measurement settles

1. **Does step 7 give the same verdicts and classes from the track's jars?** Smallest: from `onelib-jars`, a folder of the 69 files that step 7's own holds; 20 listed programs from it and from step 7's; compare verdicts and jars with `tools/byte-oracle/jarcmp.py`. About 5 minutes. Both folders of climb batch 42d are on disk.
2. **How long do the fourteen take after climb batch 43's checker patches?** Smallest: `OneLibraryComponents.test` once on the base build and once on the patched tree, in one session. About 15 minutes.
3. **What does step 7's build cost beside `testSystem`, and what does it cost `testSystem`?** Smallest: one gate with the two side by side, against the last gate on the same host.
4. **Do the tracks' prelude jars equal the library order's?** Smallest: copy `test-caches/fast-compiler` when the track's third test starts, compare the five jars. Seconds, in any gate. It matters only for a design that gives the tracks a common prelude.
5. **What does a base build with the fourteen save?** Smallest: the next batch with them, and the count of starts by `scan-builds.py` before each worker's first own build.
6. **Does a second gate in an uncleared folder go green on a wrong library?** Smallest: a work folder with a library compiled by the build before a known fix of the code generator, step 7's runner on the fix's one program. It should fail, and would pass with a fresh folder. About 10 minutes. The code leaves little doubt.

## Hand-overs

**Defects of tools, none with a ledger row:** `run.sh:93` keeps a library without asking for its compiler (constraint 9; no run shows it); `junit.sh:25` cleans one folder (13); `old-fortress.sh:39` fills a one-library folder with the prelude (12).

**Texts that are out of date:** the `fortress-repo` skill's "Do not use `link` with `FORTRESS_LIBRARY=one`: nobody has tried it": step 7 linked 12 programs so in climb batch 42d and `mg-compiled.sh` links three at every landing. `workflow.js:1337`, "about 70 MB": 131. `workflow.js`, step 7, "about 8 minutes": 59. `run.sh`'s header, "about 170 s" for the fourteen: 478 to 524.

**For the curator, nothing.** If the redesign touches the count or the distance stage, constraint 16 is a new fact against the ground of P-39, and that decision is his.

**For FACTS:** one. Seven compiles of the one library's fourteen components, in climb batches 42c and 42d, by `testFast`'s track, by step 7 and by the gather, with two heap sizes and two thread counts, gave equal classes in all 14 jars within each code state. Limits: two code states, one host. It widens F-354. The wrong choice without it: compiling the library a second time to be sure that it is the same. Evidence: `evidence/00-start/compare-library-builds.txt`, `evidence/07/compare-more-builds.txt`.

## The evidence folder

`evidence/07/`: `slow-builds.md`, the list; `log-extracts.txt`, the log lines that git does not hold, cited here as "extract N"; `compare-more-builds.txt`; `scan-builds.py` and `.txt`, who started which build in climb batches 42b to 42d; `step7-folders.py` and `.txt`; `gate-caches-commands.py` and `.txt`; `step7-list-by-library.txt`; `words.md`, the curator's words with their times.
