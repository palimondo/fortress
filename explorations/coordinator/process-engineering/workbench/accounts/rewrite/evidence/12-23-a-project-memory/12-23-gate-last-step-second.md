# The gate's last step, 23 and 24 December 2026: held against the days

## Part 1. The days, told before the account was opened

**The step.** Step 7 of the gate takes some 500 of the interpreter's test programs, compiles each, and runs the compiled program. It is the only check of the whole suite on the compiled path. On 23 December it was the longest step: 59 minutes in batch 42's last gate, about 50 in batch 43's.

**What brought it up.** At 03:21 UTC the curator asked whether the tail of the batch could run in parallel (8ab0b1c3). The coordinator at once had a worker draft "three programs at a time, 20 to 25 minutes" (277a6b65). The curator stumbled over "one by one, while a quarter of the machine sits idle" and ordered archaeology first, then a talk on how and why (f1dcfd43, c787ed5c). The coordinator stopped the drafts and took a small change that had landed back out (03a3d6dd).

**What the archaeology found.** Nobody had decided on one at a time. A worker built the step in the night of 24 November, when it took 8 minutes. It had one queue for each library. On 19 December batch 42 moved 107 programs into one queue, and that undid the split. Reviews reported the growing number, and none called it a problem (92618e77, 092bce6f).

**How it went on.** At 08:28 the curator asked why the gate dragged (89d64c57, daedcf57), and at 08:40 whether running at one per core had not been investigated (0e2be296). A scout found two earlier measurements, neither of this step (c0488cd2). Batch 43's gate was red only because a test had been moved on purpose, and the repair ran all 500 programs again (2e499346, 74138e1e).

**What was measured.**

- Queues, on 46 programs, reckoned up to the whole step: 52 minutes with one, 38 with two, 36 with three. One program already keeps 2.7 of the 4 processors busy, because Java compiles its own code beside it. With three, slow compiles take 1.6 to 1.9 times as long, which blurs the limit of 120 seconds (0ec2bc7b).
- This overturned three statements of the coordinator's: that the patch was written, that one program keeps 1.7 processors busy, and that the gain would be twofold (53ec0f67, c0488cd2, 0ec2bc7b).
- Where the time goes: 39 minutes of compiling and 8 of running. A fresh JVM for each program is the cost (5fe526e7).
- The curator recognized the resident compiler of Scala (cd193339). He had asked for one on 16 October. It was refused then (P-150) by a count that left out the suites and the gate (f5a746f8).
- One JVM for all 501 compiles: 222 seconds against 2,341. The runs, each in a JVM of its own and two at a time, take about 8 minutes, the library 3 to 4. Together about 15 minutes, with the same verdicts (f1dcef13).

**The decision.** The coordinator proposed this with two safeguards: clear the compiler's memory between programs, and compile a failed program again in a fresh JVM (05432759). The curator said yes to the speed and no to the safeguards: if one compile influences another, that is a bug in the compiler or its caching (fbee70bd). So the leaks were to be repaired, each with a test, and a failure counts as a failure (a07ed4a6). All programs were to be compiled both ways once, as a proof before the switch (de6755a0). Half an hour later he refused "empty the folder at every gate" on the same ground (6c56cab5, 7f14e1c9): P-211, an incremental build is right by design. The library is then compiled once for the gate, and once more from nothing on the side, and the two are compared byte for byte (7219ffe8).

**What was built.** The worker found twelve leaks. The new store of components cured two and this rung ten. In the run the rung's worker found a thirteenth, and the skeptic three more. Two of those went by the JVM's identity hashes: one call compiled in 12 of 40 tries. No program of the suites had shown them. They came out by compiling each program many times in one JVM. All patches were rehearsed on one tree first (de49d567): 496 of 496 pass, 16 minutes on a loaded machine, and one fault was found where two pieces meet (8e463bed).

**What came of it.** It landed with batch 44's run 1 (commit `29a40812a8`, 24 December, 00:31). In its own gate 498 compiles took under 3 minutes, and all 496 listed programs passed. In the last gate of run 2 the step took 11 minutes, with 543 compiles in 154 seconds on the one library.

**The last message.** That gate still took 72 minutes, and the curator asked what of the design had not landed (e0c763f4, 5603c546). The answer: all of it had (8f9fb423). The time now goes to `testFast` (18 minutes, set by one queue of 927 tests, with no plan to split it) and to the jobs beside the suites (70 minutes, the demos last). The rule of 23 December, that a repair repeats only what it can change, had been built for test files only. It was finished on 24 December (d93d95ec), together with up to four demos at a time.

**What I would tell a successor.** Ask what a step pays for each item before adding queues. Measure before giving a number. Do not hide a leak by clearing or by repeating.

## Part 2. The account against the days

Read: `tmp/rewrite/account/12-23-gate-last-step.yaml`. I checked it against the talk, the study's section 10, `RESULT.md` and `BUILT.md` under `evidence/09-queues/`, the rung's `REPORT.md` and `SKEPTIC.md`, the script as it landed, and the review of batch 44. Its story is right. Nearly every number that I checked holds. The points below are ordered by weight.

### What it lacks

1. **The position P-211, which came out of the same refusal.** An hour after the curator refused the two safeguards, the coordinator offered "empty that folder at every gate" for the library that step 7 uses. He refused that as the same crutch (6c56cab5, 7f14e1c9). It became P-211: an incremental build is right by design, and no step rests on a clean build. So step 7 no longer builds its own library. It asks the compiler for the one that the gate already has (`a14ae209f0`), and a build from nothing runs beside the gate, compared byte for byte (7219ffe8). The account has none of this and does not name P-211. Who was not there learns the rule for memory, and could still propose the same crutch for files.

2. **Why the step came to 10 minutes when 15 were predicted, and why the old time is once 52 and once 48.** The account gives 59, 52, 48, 10 and 11 minutes and explains none of the differences. By the study, 48 minutes are the programs alone, and 52 include about 4 for building the library. The prediction of 15 minutes (f1dcef13) included 3 to 4 for the library too, and the landed step takes it ready-made. The title credits one Java with all of the gain. The checker, which became faster in the same run, has a share too; the account says so for `RationalTest` only.

3. **That the growth was reported and nobody called it a problem.** The archaeology found that the reviews gave the step's new time almost every time (092bce6f). The account says only that nobody noticed that the split was undone. The missing half is the useful one: a number that is reported without a limit warns nobody.

4. **That some of the leaks were known defects.** R-882, R-1299 and R-1667 stood in the project's record before that day, and R-1607 was there on 22 December. The account speaks of what "the worker's search found", and its method begins with compiling and comparing. A successor would save time by first asking the ledger for defects that depend on what was compiled before.

5. **A pointer to what the step cost after a repair.** On that morning all 500 programs ran a second time, 55 minutes, because one walk test had been moved (74138e1e). That was the other half of the curator's annoyance. The file list shows another account on the gate after a repair, which I did not open. One sentence that names it would do.

### What it has wrong

1. **"With nothing cleared between them" is true of the memory and false of the files, for the step as it landed.** The header of `run.sh` in `29a40812a8` says that the caches folder is given back as it was after each program. That ended only with batch 45 (`5246a31dd3`, 25 December). Somebody who looks for the cause of a strange verdict in batch 44 would be misled.

2. **Method 1 undersells the comparison of two orders.** The account says that it proves only what the programs reach, and that all 496 came out equal. But the worker also ran it over 1,054 programs of the compiler's own tests. Before the repairs 7 messages, 131 trees and 2 jars differed, and after them one message, which was the twelfth leak (`BUILT.md`, "More programs, two orders each in one JVM"). So the way works, with programs that are odd enough. A reader of the account would skip it.

3. **"One that no comparison so far could have shown" contradicts the account's own method 4.** The comparison could have shown it by chance. What was missing was a program that reaches it, and enough repetitions.

4. **Two smaller ones.** The call that compiled in 12 of 40 tries is called "a valid program". The coordinator said so (9cc2bc03), but the skeptic wrote that the test asserts that the verdict stays, "not which it is". And the curator did not ask to compile everything first and then run it. He asked to compile in parallel and run in sequence (5fec3b43). What was built is the reverse: the compiles in sequence, the runs two at a time.

### What it has that is not of this matter

Little. The paragraph on `RationalTest` at 108 of 120 seconds, and the open point of a suite for the compiler's speed, belong to the account of the slow checker. They are short, and they explain why the limit was kept, so they can stay.

### What it has better than my page

- The method section: four ways to look for leaks, each with what it cannot see. This is the most useful part for later work, and my page has it in one sentence.
- The ways not taken, each with its reason.
- Why the October count did not apply, told in three plain sentences.
- The defect that stood, and that freedom from leaks is not proved.

### The three answers

**Would somebody who was there find the days again?** Yes. The stopped patch, the measurement that disappointed, the resident compiler, the refusal of the safeguards and the question about the 72 minutes are all there, in order and with the reasons. They would miss the refusal to empty the folder, which was the same argument a second time.

**What would somebody with the like work do differently because of it?** They would ask what each item of a step costs before adding queues. They would repair a leak between compiles and not clear the memory or repeat the compile. They would test with odd programs, many times over. They would not learn to hold the same line for files, to look in the ledger first, or how to read the minutes.

**Grade: 4.** Four additions of one or two sentences and two corrections would make it a 5.

**What in its build brought the faults about.** The account follows one thread, the one Java, from the question to the landing. What branched off at the same hour, the library and P-211, fell between this account and its neighbours, and no sentence points there. The minutes were taken from different reports that count different things, and were not put side by side. The method section was drawn from the skeptic's report and the headline proof, and passed over the smaller table in `BUILT.md`.
