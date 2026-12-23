**Task: which parts of the climb batch's tail can run beside each other. Read only; nothing changed.**

**1. Timeline, run 4 (12-22, UTC, 168 min to the push)**
- Gather 16:15–17:08, 53 min. The merges, code and rows together, were done by 16:31 and the merged build by 16:33. The rest was tests, demos and record. Demos and repeated tests are already out for run 1.
- Gate 17:08–18:53, 105 min, with the review beside it (own work about 14 min, then it waits for step 7's candidates):
  - testFast 28 min, distance (6) beside it
  - testSystem 8, specification examples 2, atomic runs 2.5
  - step 7, the interpreter's suite compiled: **59 min**
  - checker count 3, alone
- Commit 18:54 to the push at 19:03: walk microGPT 4 min, then compiled microGPT 4, PDF beside.

**2. Critical path**
Gather, testFast, testSystem, step 7, count, two microGPT checks. Independent but in series:
- Step 7's 489 one-library programs run one at a time (49 min), after an 8-minute build of the one library. testFast had already built that library from the same build.
- testFast's one-library track (24 min) starts only when another track ends, about 4 min late. For testFast's last 14 min it is the only test JVM.
- Count and compiled microGPT each wait alone.
- The gate reads only code, yet waits for the gather's record work.

**3. What limits them**
- **CPU, not memory.** In step 7 the load was 2.2 to 2.8 of 4, one JVM used 1.8 cores, and 13.5 GB was free (2 GB heap each). So three lanes give about 1.6 to 2 times, not 3 (estimate).
- Beside other tracks the big library file compiled in 229 s, against 218 s with only step 7's short prelude lane for company (measured).
- Step 7 uses private folders. testFast and testSystem share and delete `test-caches`, so those two stay in series.
- Count alone: only to keep its recorded seconds clean.

**4. Changes worth making (savings are estimates)**
- **A. Step 7 in three lanes, candidates first: 20 to 25 min.** About 20 lines in `tools/suite-compiled/run.sh`. The risk is the 120 s compile limit: RationalTest took 78 s, and 108 s at the gate before. Raise the limit to 300 s. Prove it on a short list against the landed verdicts. The gate reads this file from the main tree, so it can land after the launch, before the gather starts.
- **B. Step 7's library build in the background after the distance stage: 8 min.** Same commands. A small prepare mode in `run.sh` and one sentence in the gate's prompt. Copying testFast's jars instead is not safe as is: 16 of 69 files differ, cause not checked.
- **C. Count beside step 7: 3 min.** One sentence. No risk to the verdict; its seconds get noisier.
- **D. testFast's one-library track first: 3 to 4 min.** Move one block in `build.xml`. It must land before the base build.
- **E. Compiled microGPT inside the gate, beside step 7: 4 min.** Report-only. Prompt edits in two roles. If a repair changes code, it must run again.
- **F. Gate starts at the merged build while the gather writes the record: about 20 min.** The biggest edit: the gather splits into two calls, with new resume cases. Not before run 1, and little gain for run 2's single rung. For the next batch.

A to E: about 40 min in all. A and B matter most, and both could be ready for run 1. B, C and E change prompts, so they go in before the launch. The floor is CPU: by the load figures the gate holds about 240 CPU-minutes, so about 60 min at best on this machine (rough estimate).

**5. Earlier words**
- testFast beside testSystem: priced in September and refused (`iteration-cost.md`, D-T5), since both filled four cores and share folders. testFast now leaves cores free at its end, but the shared folders remain.
- Count alone: climb batch 36b's review, for the timing only. His P-206 says that measurements must not need a quiet machine, which weakens that reason.
- Walk microGPT: P-30 times each program against its own last run, so I leave it alone.
- I found no word of his that rules out A to F.

---

**Task: what in the climb batch's tail can run side by side, with the curator's two ideas answered by name. Read only; nothing changed.**

**(a) The gather's test runs that the gate repeats: they're already gone**
- In run 4 the gather ran the rungs' own walk and compiled tests from 16:32 to 16:41, about 9 min. The gate ran them all again. None failed in the gather.
- `d63af182e9`, landed 12-22 at 19:10, takes them out, so run 1 is the first run without them.
- What stays is the merged build (1 min) and any program that a skeptic leaves.
- Without them, a broken build shows in the gate's first minute, and a failing test inside testFast. The price is rare: a repair and a second gate or its affected stages.
- Running them beside the gate would only do the work twice.
- The 52 demos were about 32 min one at a time, about 13 of them pure waiting. No gate step repeats them. Run 1's gather runs none, since the planner runs them on the merged patches.

**(b) The record update beside the suites: yes, about 20 to 25 min (estimate)**
- **What the gate reads.** Code and tests, step 7's list and the last landed tables. By its role text it never reads FACTS, POSITIONS, INDEX, PLAN or the ledger.
- **Clean tree.** The gate's text asks for no clean tree. It needs the code committed, since step 7 finds its new programs with `git diff <base> HEAD -- ProjectFortress/tests`. The review already commits while the gate runs, so the pattern exists.
- **The merged-diff review and the landing check** need the finished record, so they start after it. The review's own work took 14 min in run 4, and then it waited for step 7. So it stays off the critical path even with a 60 to 70 min gate.
- **When folding finds a source or test edit.** The script already has a rule for the review's late edits: a path that the gate reads makes the gate stale, and the gate or only its affected stages run again. The record step would return its changed paths and go through the same rule. Sentences under `Specification/` don't count, since no gate stage reads them.
- **Run 4's times.** Code and rows were folded together from 16:15 to 16:31. Code first and then the build would have started the gate at about 16:20. With tests, demos and a 3-min compaction gone, about 28 min of gather remain, and 20 to 25 of those move beside the gate.
- **The edit.** One agent call becomes two, a code gather and a record gather. "One commit per rung" becomes a code commit, then a record commit. The second agent reads the rungs' reports again, which costs tokens.
- **The scenario checker** covers the order of the stages: 33 scenarios name "gather, gate, review, commit", so they'd need the new order. It has no case for a record gather that dies, resumes, or edits source, so about three new ones are needed.
- I'd do it for the next batch, not run 1. Run 2 has one rung and gains little.

**Run 4's tail: 168 min to the push**
- Gather 53. Gate 105: testFast 28 with distance beside it, testSystem 8, specification examples 2, atomic runs 2.5, step 7 (the interpreter's suite compiled) **59**, checker count 3. Commit 9, of which 8 are the two microGPT checks, one after the other.

**Other changes worth making (savings are estimates)**
- **A. Step 7 in three lanes: 20 to 25 min.** Today 489 programs run one at a time for 49 min, at a load of 2.2 to 2.8 of 4 CPUs with 13.5 GB free. CPU is the limit, so three lanes give 1.6 to 2 times, not 3. The edit is about 20 lines in `tools/suite-compiled/run.sh`. Raise its 120 s compile limit, since RationalTest took 78 and 108 s in the last two gates, and prove it on a short list against landed verdicts. It can land even after the launch, before the gather starts.
- **B. Step 7's library build in the background after the distance stage: 8 min.** testFast has one test JVM left for its last 14 min. Copying testFast's jars isn't safe as is: 16 of 69 files differ, cause not checked.
- **C. Checker count beside step 7: 3 min.** It runs alone only to keep its seconds clean.
- **D. testFast's longest track first: 3 to 4 min.** It waited 4 min for a slot. One block moves in `build.xml`, before the base build.
- **E. Compiled microGPT inside the gate: 4 min.** Report-only. It runs again if a repair changes code.
- B, C and E change prompts, so they go in before the launch.
- **Together:** A to E save about 40 min, and (b) about 20 more. CPU sets the floor: about 60 min for the gate on this machine (rough estimate).

**Earlier words**
- testFast beside testSystem was priced in September and refused (`iteration-cost.md`, D-T5). They still share and delete one caches folder.
- Count alone comes from climb batch 36b's review, for the timing only. His P-206 says that measurements must not need a quiet machine.
- P-30 times each walk microGPT program against its own last run, so that check stays alone.
- I found no word of his against any of this.