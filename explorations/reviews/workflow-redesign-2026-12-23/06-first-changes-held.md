<!-- Five changes to the end of the climb batch, drawn on 2026-12-23 before the study of the workflow began, and held: what each changes, what it rests on in the code, what was assumed and not checked, and what a proof must show; first of all, the dependencies that the brief and the scripts do not state; last, the design of a sixth, the gather split in two. -->

# The first changes, held

Written 2026-12-23 for the coordinating session, then the curator. No Fortress program ran for it. The five changes are patches in `patches/`; none is on `main`. D was pushed as `80d2a9b806` and taken back by `2268fffcaa`, with nothing found wrong. Where a reason below comes from another report of this study, this one only names it. The first reading of climb batch 42d's end is `evidence/00-start/tail-of-climb-batch-42d.md`.

"Red" means that the gate fails. "The track" is `testFast`'s onelibrary track, which compiles the one library and runs `one_library_tests/`. "Step 7" runs the interpreter's suite on the compiled path. "The driver" is `compile-ladder/repair-r1-atomic-static/run-subset.sh`, which step 7 copies and runs.

## 1. What the workflow rests on and does not say

Each line was read in the code or in a run's files today. Those marked **defect** are faults of the workflow as it runs now, whatever is decided on A to F.

### Between one gate and the next

1. **Defect. A second whole gate works in the first one's folder, and nothing tells it to empty step 7's caches.** Step 7 takes the one library that it finds there (`suite-compiled/run.sh`, `one_library`), so after a repair of code it would test the repair on the library of the code before it, a false green. Step 3's `cp -a` would also land inside the old copies. At climb batch 42c the second gate's agent saw this and moved 17 outputs aside by itself. In its words, that "stopped step 7 from reusing an old pristine copy of the one library" (`evidence/06/second-gate-42c.txt`). The guard is that agent's care. B's patch puts it into the brief.
2. **Defect. Step 3 runs the library order only where the gate's own build says that it emptied the caches.** After a repair, the repair's build has emptied them, and the gate's build says "kept". The same agent noticed that the folder was empty and ran the order anyway (same file).
3. **The count has the same trap.** Its scratch folder keeps its caches. By the code, after a repair of the checker alone its run would find the library already checked, print no total, exit 1 and write no table (`checker-count/run.sh`). The first gate's `checker-count.txt` would then still stand, and the comparison would say SAME: only the exit would tell. No run shows it. C's patch empties both.
4. **Defect. On a resume, the gate trusts a log only if it is newer than the last commit outside `explorations/` and `.claude/`** (`recoverGate`). A commit under `Specification/`, which the review may make beside the gate, makes every good log look old, and hours run again. No run shows it. F would make it common.

### In step 7

5. **Its programs share state.** The driver deletes the files that a program added to the caches, and never restores one that a program changed. After 42d's 489 programs, the 21 helper wrappers and one entry had been written again (`evidence/06/step7-shared-state-42d.txt`). The wrappers' bytes were the same. A compile killed while it writes a wrapper would leave half a file for every later program. The prune after each program, not after ten, is there because `OverloadSingleParamUnbounded` passed or failed by what ran before it (R-1130).
6. **Defect. A driver that stops among the tried programs leaves the gate green.** It runs the batch's own programs last. A listed program with no result is red; a tried one is only counted (`evidence/06/judge-blind-spots.txt`, part 1). If A runs them first, as the review wants, the hole moves to the front unless the judge changes.
7. **A compile that the kernel kills for memory is reported as "compile timed out"** (same file, part 2), so it is red with a false reason.
8. **The 120 s limit on a compile is nearly met.** `RationalTest` took 78 s at 42d and 108 s at 42c's second gate, with one compile at a time. The next slowest took 40 s. No run came near its 60 s: the longest was 4 s (`evidence/06/step7-times-42d.txt`).
9. **Step 7's own build of the library is a second, independent compile, and once that mattered.** At climb batch 39b two compiles of one source differed by the JVM's hash order; a program passed on one and failed on the other (`reviews/batch-39b-review.md`; R-996). R-996 is fixed, and in the two gates whose files are left the two builds hold the same classes (section 3). B gives up this second draw.

### On the machine

10. **The shell's commands share 13.35 GiB, not the 15 GB that `free` shows** (`evidence/06/memory-limit.txt`). Past it the kernel kills the largest process. JVMs of `-Xmx4g` grew to 2.6 to 4.2 GB, and 18 processes died so when eight agents ran at once (`process-engineering/parallel-lanes-2026-12-22.md`). A, C and E together ask for 10 GB of heap. One worker's 4 GB JVM beside that gate could turn it red.
11. **`testFast` and `testSystem` cannot overlap.** Each deletes all of `test-caches/` when it starts and `test-tmp/` when it ends (`build.xml`). It was priced and refused before (`iteration-cost.md`, D-T5).
12. **Each `ant` test target builds first.** If a file under `ProjectFortress/src`, `src-one`, `astgen`, `third_party`, `bin`, or `build.xml` changed since the last build, that build empties `default_repository/caches` and compiles beside whatever is running. The build also deletes `implementation.stamp` and writes it again each time, so its date says nothing about the build's age; only its content does.
13. **Few tests have a time limit that a loaded machine could trip.** `ArrayStoreJUTest` waits 60 s at a barrier. It timed out at two gates, by the pool's schedule and not the load, and is fixed since 2026-12-22 (R-1069). The atomic runs have 120 s and one retry. I found no other limit in the unit tests, by a search for Java's timing calls.

### For readers of the results

14. **The revival page's script stops where the summary names a microGPT program twice** (`tools/revival-page/update.py`, `quick_checks`), so whoever runs the compiled check again must take the old lines out.
15. **The count runs alone for one reason, its recorded seconds.** Climb batch 36b ran it beside step 7, and 140 s went into F-240 with no word of that (`reviews/batch-36b-review.md`, process finding 1). The commit stage already writes the words where step 7's log is the later one. P-206 says that a measurement must not need a quiet machine.
16. **The walk check of microGPT runs alone** because P-30 times each program against its own last run. No change here touches that.
17. **The review ends only after step 7**, since its check 7 reads what the tried programs did. In 42d its own work took about 14 minutes and it then waited. It is not the slowest part, but a repair that it orders starts later for it.

## 2. The five changes

| | what it changes | state | minutes it should save | how sure |
|---|---|---|---|---|
| D | `testFast` starts its longest track first | finished, reverted | 3.7 | high: the track waited 225 s for a slot |
| B | step 7 takes the library from the track | written, tried alone | 8 | high for the time: its own build took 478 s |
| C | the count runs beside step 7 | written | 3 | high: it took 180 s alone |
| E | the compiled microGPT check runs in the gate | written | 4 | high: 230 s in the commit stage |
| A | step 7 runs several programs at once | a stub | 20 to 25 | low: an estimate from the load, not a run |

The scenario checker reports 0 problems for each patch on the script (`evidence/06/scenarios-per-patch.txt`). It checks the order of the stages and the words of the briefs, not a gate. The manual has none of the changes.

### D, the order of testFast's tracks (`patches/D.patch`)

- **Rests on:** Ant's `parallel` starts its tracks in the order written, four at a time (seen on a small build file). Each track has its own caches and results. The one library's track also runs alone, from empty caches, in `testOneLibrary`. Its times at 42d are in `evidence/06/testfast-tracks-42d.txt`.
- **Assumed:** no test of the misc track minds starting four minutes later, beside other neighbours. The distance stage, a JVM of 4 GB, would also overlap the start of the track's compile of `FortressLibrary`; at 42d it ended 25 s before that compile began.
- **A proof:** one gate with the same counts, and `testFast` near 24 minutes.

### B, the library from the track (`patches/B.patch`)

- **It replaces an earlier form,** a build of the library beside the end of `testFast`, at the coordinator's word, once the difference between the two builds was explained.
- **What it does:** the gate already copies the track's folder for the compiled microGPT check. It now copies the build's stamp with it. Step 7 takes 68 files by name: for each of the fourteen components its jar, its two analyzed entries and its record of helpers, then the wrappers that those records name, and the linker's map. It leaves out the track's own programs and `com.sun.fortress.nativeHelpers-*.tfi`, which is written and never read (F-591). It builds the library itself, and says why, where the folder is missing, bears another build's stamp, is older than a library source, lacks a file, or where the track did not pass a component. Each refusal but the last was seen to work (`evidence/06/take-library-42d.txt`).
- **It was weighed and refused once.** On 2026-11-24 step 7's README gave two reasons: the copy must come between the two suites, and the folder also holds the track's programs. Climb batch 41 added that copy for the microGPT check. The choice by name answers the second.
- **Rests on:** an entry is valid where no source is dated later than its file (F-589), so the copy keeps the dates. A later test in the track wrote the wrappers again, at 17:28:06, six minutes after the library's last compile, with the same bytes.
- **Assumed:** the same bytes every time. If a test ever makes the track write another wrapper, step 7 gets it.
- **A proof:** step 7 whole on the taken library, with the verdicts of a run on its own build of the same code.

### C, the count beside step 7 (`patches/C.patch`)

- **Rests on:** the count writes only into its scratch folder. It reads `default_repository/caches` on its class path; step 7 writes no such file, since its caches are its own. The atomic runs do write there, and end before step 7 starts. `checker_compare` finds a missing table red.
- **What it adds:** a line in the summary that the seconds were taken beside step 7; the rule that a background command counts only by its log's `EXIT=` line; and the emptying of the old table and caches.
- **Assumed:** 900 s is enough. It took 180 s alone, about twice that beside step 7 at 36b, and slower hosts take up to 1.9 times as long, so near 700 s at worst, and more beside A's lanes.
- **A proof:** one gate with the same total.

### E, the compiled microGPT check in the gate (`patches/E.patch`, on top of C's)

- **What it does:** one command runs the count and then this check, so that only one JVM of 4 GB stands beside step 7. The gate's line names the commit that it ran on. The commit stage lists what changed since then among the paths that the check reads, and runs it again, after the walk check, only where something did. That test ran on a repository of its own, five cases (scenario MC4, in the patch).
- **Rests on:** the jars that the gate keeps at `<work folder>/../onelib-jars`. `bin/` is on the list of paths because the script's own rule for a second gate does not hold it (`gateReads`).
- **Assumed:** the list of paths is whole. I made it from the layouts in `mg-compiled.sh` and the file names in the programs. Its times will look slower than the last landing's.
- **A proof:** one gate with 7 of 7 three times, and one repair that makes the commit stage run it again.

### A, several programs at once (`patches/A.patch`, a stub: only the gate's command names three lanes)

- **The design:** each lane gets its own copy of the caches, its own temporary folder, results and logs. The lanes take the next program from one list, each by making a numbered folder, which only one can make. The batch's own programs come first. At the end the results are joined, and each lane's exit is checked. The first lane runs the 19 prelude programs before it helps the others. A rung's own run keeps two programs at a time, as today.
- **It must also change:** a tried program with no result becomes red (6). The compile limit rises to about 600 s. A killed compile is named as such (7). Every lane starts from a whole pristine copy, and wrappers are put back after a compile that was cut off (5).
- **Not checked:** the gain; whether 2 GB is enough beside the count; whether two programs may run in `ProjectFortress/` at once. For the last, no listed program's source names a file writer, by a search for eight words.
- **A proof:** the short list of the first brief: `RationalTest`, some that fail and some whose names share a beginning, in three lanes with the count beside them. The verdicts equal 42d's landed ones, none is lost, a lane killed on purpose turns the step red, and the peak memory is written down.

## 3. The two builds of the one library

`evidence/00-start/` holds the comparison for 42d with its script. I ran the script on 42c's second gate too, the only other whose files are left (`evidence/06/compare-library-builds-42c.txt`). Both give the same answer over the 69 files of step 7's build: 53 are the same byte for byte; the 14 jars hold the same classes in the same order and differ only in stored dates; the checked tree of `FortressLibrary` differs only in source positions, on 31 lines at 42d and 287 at 42c; and the entry of the helpers differs, which nothing reads. So the positions vary from build to build. They could reach a compiled program only through a message that quotes one; I did not look for such a path.

## 4. F: the gate starts while the record is written

Designed on the curator's word that writing the record never changes code, so nothing runs again.

**The code half, today's gather cut short:**

1. Orders and applies the patches, resolves conflicts, and commits each rung: its source, its tests, its lines in step 7's list, its reports.
2. Puts right what a gate stage reads outside the code: the distance stage's anchors (respelled at 42c), and the count's copy and checksum.
3. Numbers a row whose placeholder stands in a test or a source, since that is an edit of a test. One rung branch of all those on origin has one, `rung-walk-method-sargs`; the rest are in the specification or the record.
4. Runs any program that a skeptic left for the merged tree, since it would write into the caches that the gate copies.
5. Builds, and returns its commits. The gate starts.

**The record half, beside the gate:** the ledger, FACTS, the sentences of the specification, the map, PLAN and `RECORD.md`; it closes the rows by the rungs' commits, which are there already.

**Its rule:** it writes record, specification and map files only. A defect that it sees becomes a row or a line for the next planning, never an edit. Before each commit it lists what it staged and takes out any other path.

**Then** the review, which needs the whole record, beside the rest of the gate. Its own work took about 14 minutes at 42d, so it should still end before step 7.

**What must change with it:**

- Today's brief has the gather write a gated test where one rung's text and another's code disagree. Under the rule, the test becomes a line for the next planning, unless the code half sees the mismatch.
- `recoverGate`'s rule on logs (item 4 above) must leave out `Specification/`.
- Each half makes its own `historical:` line, since the specification is the team's file. The commit stage reads both halves' commits.
- Only one agent beside the gate commits at a time. That holds if the review waits for the record half.

**The size.** In the script: `gatherRole`, 55 lines and 18.7 KB, cut into two roles with a shared head; its take-over lines, 8, cut into two; its result's 15 fields shared out; about 25 lines of the flow. I expect 150 to 200 changed lines, and a section of the manual. No rule for running tests again. In the scenario checker: 66 of the 68 scenarios that give an order name "gather, gate, review", one replacement for all. Three are new: the record half dies three times, and the run stops with its code committed and nothing pushed; it is stopped in the middle and resumed, and takes over what it left; it returns a path outside its rule, and the run stops. A21, the stopped gather, stays for the code half.

**The gain,** about 20 to 25 minutes of a gather of 53, is an estimate from 42d's file times (`evidence/00-start/tail-of-climb-batch-42d.md`).

**Not checked:** whether the record half's own checks, such as the specification's build, slow the gate; and what it costs in tokens that a second agent reads the rungs' reports.

## 5. Words elsewhere that these changes would make false

- `fortress-repo`, `references/gate.md`: that step 7 takes 30 to 65 minutes and compiles its library; that the gate runs its steps one after another.
- `fortress-repo`, `references/records.md`, "Timings and citations": that a kept timing runs with nothing beside it (C).
- The manual `climb-batch-workflow.md`, "Gate" steps 3, 4, 7 and 8, "The checker count", and "Commit, and the push held", step 0b; step 7's README, "The gate's minutes"; and the header of `mg-compiled.sh` (B, C and E).
