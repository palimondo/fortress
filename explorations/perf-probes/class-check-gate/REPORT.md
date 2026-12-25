<!-- The class check as a step of the gate: "Before the batch" of the clean-up batch, finished. What reads which classes at which place of the gate, what is red, what the step adds to the gate's length, the proof that a planted fault makes it red though the test passes, the two known defects that its first reading of step 7's programs found, known.tsv as it is right for the tree, how a gather resolves the branches beside it, and the drafts for the skills. -->

# The class check in the gate

"Before the batch" of `explorations/reviews/cleanup-batch-candidates-2026-12-24.md`, section 1, with finding 8 and item 7 of "Ready" of `explorations/reviews/batch-44-review.md`. Base: `edd573470`. Base build: `/home/user/fortress-base-main`. `T` is `explorations/coordinator/tools`.

## 1. What the branch brings, and how it is taken

**It is finished.** Merge the branch as it is. It changes no file of the original tree and no test, so it needs no build, and it can land between two batches. A batch whose gate runs at that moment keeps its own copy of the scripts in its worktree.

The class check reads class files, called or not, and lists each call, field or method that the JVM would refuse if a program came to it. It is now a step of the gate with three parts, one command each:

| part | what it reads | where in the gate | log |
|---|---|---|---|
| `$T/class-check.py $L suites` | both libraries as step 2 built them, and the programs of the four compiled tracks of `testFast` | step 4, between `testFast` and `testSystem`, which deletes the tracks' jars | `$L/class-check.txt` |
| `$T/class-check.py $L models` | microGPT's three quick programs, each run once more for the classes that a run makes | step 3, by `gate-beside.sh`, after `mg-compiled.sh` | `$L/class-check-models.txt` |
| `$T/class-check.py $L step7` | the programs of the interpreter's suite that step 7 compiled | step 7, after it, which now runs with `SUITE_KEEP=1` | `$L/class-check-step7.txt` |

**What is red.** A line `NEW`: a finding that `$T/link-check/known.tsv` does not hold, with the folders that have it and its first case. A line `NOT CHECKED`: a folder that is missing, holds no program, or could not be read. The rest is told: `CHECKED` for each folder, `NOT RUN` for a model program that does not run in `mg-compiled.sh` either (that job turns nothing red by itself), and `NOT MET` for a line of `known.tsv` that nothing read has any longer.

| file | what changes |
|---|---|
| `$T/class-check.py`, new | the step |
| `$T/test_class_check.py`, new | its tests (section 3) |
| `$T/link-check/LinkCheck.java` | each case is looked up in `known.tsv` for itself. Before, the first case of a finding decided for all of them, so an expected failure hid a real fault of the same member. `-o` writes four columns: `new` or the row, the finding, the case in words, the case in the JVM's names |
| `$T/link-check/link-check.sh` | says with which exit the reader stopped, and hands on 137, a kill for memory |
| `$T/link-check/known.tsv` | section 4 |
| `$T/link-check/README.md` | the gate's step in the place of "What a batch's gate keeps", and "A new finding", the steps from a red line to its row or its repair |
| `$T/link-check/HandMade.java`, `test_link_check.py` | the hidden case as a test. It fails on the old reader |
| `$T/gate-beside.sh`, `test_gate_beside.py` | the job `class-check-models`, before the demos |
| `batch-roles/gate.md` | steps 3, 4, 7 and 8 |
| `batch-roles/judge-tree.md` | how to rule on a line `NEW`. Cleared alone it would make the next gate red, so it gets its row and its line |
| `batch-roles/repair.md`, `climb-batch-workflow.js` (`STAGE_TOOLS`) | a repair of the check's tools, or of `known.tsv`, runs the three parts again and not the whole gate |
| `batch-roles/rung.md`, `rung-new.md`, `gather.md` | a rung that repairs a row of `known.tsv` takes its line out in the same commit; a rung on the code generator, the loader or a library runs the check on what it compiled; a placeholder row in `known.tsv` gets its number at the gather |
| `climb-batch-workflow.md`, `tools/workflow-scenarios.js`, `tools/suite-compiled/README.md` | the manual, three scenarios of the script, one sentence |

**What a later rung must not repeat.** The four tracks and step 7's 533 programs were compiled and read on this tree, with nothing new left (section 2).

**What is left open.**
- A repair that changes test files alone runs those tests and no class check (`runsAgain`). A fault that only such a test shows comes out at the next gate.
- A line of `known.tsv` takes a finding by its member. Some go by the trait's member alone, as R-339's `getDefault of Condition` and those of R-1695 and R-1697. A new object with the same gap counts as known until the row is repaired and its line goes.
- What the check cannot see is in its README, "What it does not see". The largest part: instances that only a run makes are read for the model programs, and for no program of the suites.

## 2. What the step reads, and how long it takes

One run of each part alone, on the tree's own jars. The four tracks were compiled by `build.xml`'s macro `fastTrack`, one after another instead of side by side, since four workers shared the machine. The test JVMs of the tracks `onelibrary` and `compiler` were stopped once everything was compiled and linked, in the middle of their runs; so nothing here says that these tests pass. Step 7's programs were compiled by `run.sh`'s own function `compile_all`, and not run. 78 of the 533 give no jar, since the compiler refuses them.

    $ explorations/coordinator/tools/class-check.py tmp/gate suites
    CHECKED	one-library	2,355 classes	new 0	known none
    CHECKED	prelude	495 classes	new 0	known R-1698 6
    CHECKED	fast-onelibrary	5,661 classes	new 0	known an-XXX-test 1
    CHECKED	fast-compiler	6,381 classes	new 0	known R-1698 6, an-XXX-test 19, covered 1
    CHECKED	fast-othercompiler	788 classes	new 0	known R-1698 6
    CHECKED	fast-library	656 classes	new 0	known R-1698 6
    class check of the suites: 6 folders, 0 not checked, 0 new, in 56 s

| part | wall time | processor time | adds to the gate |
|---|---|---|---|
| `suites` | 56 s (three other runs: 64, 68 and 72 s) | 61 s | its wall time, between two suites |
| `step7` | 26 s (four other runs: 18 to 33 s) | not taken | its wall time, after step 7 |
| `models` | 96 s | 75 s | nothing, unless the jobs beside the suites are what the gate waits for |

So the gate gets about a minute and a half longer on a machine as loaded as this one. These are upper bounds: the load was 12 to 18 on four processors, the other workers' builds. `suites` reads four folders at a time, and its 61 s of processor time would then be some 20 s on a quiet machine (inferred, not measured).

- Memory: the four readings together held at most 1.3 GB.
- Disk: 22 MB of jars stay in `$L/class-check/`. Step 7 with `SUITE_KEEP=1` leaves 268 MB, and the class check deletes them.

Machine: `nproc` 4; Intel(R) Xeon(R) Processor @ 2.10GHz, cpu family 6, model 207, 2100.000 MHz; `uptime -s` 2026-12-24 13:41:43; load as given; OpenJDK 25.0.5.1; `FORTRESS_THREADS=1` for the model programs' runs.

## 3. The proof that a fault makes it red

**On the tree's own library, and no test sees it.** `Plant.java`, beside this report, takes a method out of a compiled class. It took `fail` out of `fortress.CompilerLibrary`, which `assert` calls when it fails:

    $ java -cp <asm> Plant.java <the prelude's CompilerLibrary jar> fortress/CompilerLibrary fail
    1 method(s) fail taken out of fortress/CompilerLibrary
    $ explorations/coordinator/tools/class-check.py tmp/gate suites ; echo $?
    CHECKED	prelude	495 classes	new 1	known R-1698 6
    NEW	NO METHOD: fail of fortress/CompilerLibrary	prelude 10	fail(String): java/lang/Object of fortress/CompilerLibrary, in assert of fortress/CompilerLibrary
    class check of the suites: 6 folders, 0 not checked, 1 new, in 72 s
    1

With that same library `library_tests/AverageTest.fss` compiles, runs, prints PASS and ends with 0. With the method back, the step is green, 0 new.

**On two real faults.** The first reading of step 7's programs was red, with two findings in programs that pass there. Section 5 has them.

**In the tests, which stay.** `python3 -B $T/test_class_check.py`, about two minutes on the loaded machine: 26 checks. 22 of them use a stand-in for the reader: which folders are read, a known finding, a new one, a second gate in the same folder, a missing track, a reading that stops or is killed, model programs that do not run, the jars of step 7. Two use the reader itself, on classes made by hand in the places of the six folders: green, then red with a call of a method that is not there. The last two compare the step with the tree: its tracks are those of `build.xml`'s `testFast`, and each line of `known.tsv` has an open row of the gap ledger. That last check was red before `known.tsv` was cleaned: `R-1603 FIXED`, `R-1495 FIXED`.

Also run after the last edit, with no problem: `$T/link-check/test_link_check.py` (3 tests), `$T/test_gate_beside.py`, `$T/workflow-scenarios.js`.

## 4. `known.tsv`

- **Gone, their rows closed:** R-1603 (`211f87a30`) and R-1495 (`d1fffa28d`). The check meets nothing of either.
- **Gone, their rows open:** R-1694 and R-498. No class that the gate reads has them: R-1694's is in `$T/link-check/programs/NumeralInBranchPair.fss`, and R-498's in `compiler_tests/Compiled7.PatternMatching.d.fss`, which the suite checks and does not compile. With them in the file, every gate would print two lines `NOT MET`, and nobody would read a third.
- **New:** R-1507, for `overloadTest6`. The pattern of R-1696 takes `GenericMethodBoundSameNameWalk` too (section 5).
- **Left:** R-339, R-1507, R-1623, R-1695, R-1696, R-1697, R-1698, each open, and the two words `an-XXX-test` and `covered`. The three parts together met each of them.

## 5. Defects

Both are rows of the ledger already. Neither needs a new row; each can take a note.

- **R-1507**, a call of a method of two parameters that no declaration emits. `tests/overloadTest6.fss` has it in `run`, at `a(2, 1)`, behind the team's flag `restImplemented`, which is false, so the program passes. The shape is one that the row does not name: the varargs declaration stands beside one with as many parameters whose second is a function. `VarargsExpandedCallNoMethod.fss`, beside this report, comes to the call:

      a(x: ZZ32, y: ZZ32, z: ZZ32...): ZZ32 = 2
      a(x: ZZ32, f: ZZ32 -> ZZ32): ZZ32 = 3

  Compiled against the one library, `a(2, 1)` dies with `java.lang.NoSuchMethodError`, after `a(2, fn …)` and `a(2, 1, 5)` have run. Walk prints 3, 2, 2. Beside a declaration of one parameter, `a(x: ZZ32)`, the same call runs. Draft note: "So too beside a second parameter of a function type: `a(2, 1)` for `a(x: ZZ32, y: ZZ32, z: ZZ32...)` and `a(x: ZZ32, f: ZZ32 -> ZZ32)` (`explorations/perf-probes/class-check-gate/VarargsExpandedCallNoMethod.fss`); `tests/overloadTest6.fss` has the call behind a flag."
- **R-1696**, an arm of a dispatch method that names the inherited trait as one of the program's own component. `tests/GenericMethodBoundSameNameWalk.fss` has it in `m` of `Obj`, as `GenericMethodBoundSameNameWalk$Wd$DefaultTraitMethods`, where `Wd` is `BoundSameNameTrait`'s. The program passes, since its calls do not come through that arm. `probe/class-plan-switch` repairs it: compiled by that branch's build, the program has no such finding.

**Sentences of the specification made false.** None.

## 6. Decisions

None is covered by a decision of the curator. Each is mine, on the evidence named.

1. **Three parts, at three places of the gate.** The suites' jars stand only between `testFast` and `testSystem`, so that part has to wait there. The model programs' jars are ready later: in climb batch 44b's gate `testFast` took 18 min, and the jobs up to and with microGPT's 31. To compile the programs a second time for one step would cost the gate up to four minutes. So their part runs beside the suites.
2. **Step 7's programs are read too.** The brief names the compiled suites, and the review that it cites names step 7 as well. They paid at once: both findings of section 5 are theirs. The alternative, to leave them out, saves half a minute.
3. **`NEW` is red, not only told.** `CLIMB-BATCH-44.md` planned the step as report only. The brief of this work asks for red. It can be, since nothing is new on this tree, and each line of `known.tsv` has its row or its reason.
4. **Each case is judged for itself.** The alternative, the finding's first case, let an expected failure of an `XXX` test hide a real fault.
5. **A closed row in `known.tsv` turns the check's own test red, not the gate.** The record's writer closes rows beside the running gate, so a gate that asked the ledger could change its answer in the middle. The gate says `NOT MET` instead.
6. **A model program that fails in `mg-compiled.sh` is told, not red.** That job is reported and never red by the gate's rules, and a second step must not decide otherwise. What the program compiled is still read.
7. **The jars are copied to the gate's logs, 22 MB.** The first form moved the tracks' whole folders, 440 MB, most of it syntax trees that nobody reads after the gate.

## 7. The branches beside this one

Tried in a scratch merge with `probe/all-errors` and `probe/class-plan-switch`, with `workflow-scenarios.js` and `test_gate_beside.py` green after it.

- **`probe/class-plan-switch`** (and `probe/together`, which holds it) deletes the lines R-1623, R-1695, R-1696 and R-1697 of `known.tsv`. The hunk conflicts, since this branch deletes the lines beside them. Both deletions hold. What is left:

      an-XXX-test, covered, R-339, R-1507, R-1698

  If a line `NEW` then names one of the four rows' findings, the repair misses a case.
- **`probe/all-errors`** at `4c9bc0727e` conflicts in three places, each two neighbouring lines that two branches changed. `batch-roles/gate.md`, step 8: this branch's line `# class-check ` and that branch's line `# checker `. `batch-roles/repair.md`: that branch's bullet "The compiler, the library, …", without `stages-fit.sh`, and this branch's bullet "The tools of step 7, …". `tools/workflow-scenarios.js`: that branch's `COUNT_RED` and `COUNT_TOOLS`, then this branch's `CLASS_NEW`, `CLASS_KNOWN` and `CLASS_RUN_OK`.
- **`probe/tree-check`** and **`probe/runtime-alone`** merge without a conflict.
- **The reader uses `Naming` and `Flatten` of the run time.** It compiled and ran against the builds of `probe/runtime-alone`, `probe/class-plan-switch`, `probe/one-evaluator` and `probe/place-and-form-build`.
- **A branch that adds tests** can bring a new program with an old defect. Then the gate is red, and `$T/link-check/README.md`, "A new finding", says what to do.

## 8. Points to report

None was named beyond the brief's list. No test of the team changed, no line of the checker, none of the model program.

## 9. For FACTS

None. The step is a tool of the project and no property of the original tree. The two defects have their rows.

## 10. Commands

- One compiled track of `testFast` alone: `ant testOneLibrary`, `ant testCompiler`, `ant testLibrary` leave their jars in `ProjectFortress/test-caches/`.
- A program's classes against another tree's run time: `LINK_TREE=<built tree> $T/link-check/link-check.sh <caches folder>`.

## 11. Rules for the skills, as drafts

**`fortress-repo`, `references/gate.md`.** The opening of "The steps" stays at eight steps.

Step 3, one more item, after the quick checks of microGPT:

> - the class check of these three programs (step 4), each run once more for the classes that a run makes;

Step 4, in the place of its two sentences:

> 4. Run `ant testFast`, then `explorations/coordinator/tools/class-check.py tmp/gate suites`, with its log in `tmp/gate/class-check.txt`, then `ant testSystem`, then `ant testSpecData`. The three suites must have zero failures. The class check reads the classes of both libraries and of every program that `testFast` compiled, and names each call, field or method that the JVM would refuse if a program came to it. Run it whether `testFast` passed or not, and before `testSystem`, which deletes what it reads.

Step 7:

> 7. Run the interpreter's suite on the compiled path (below), then `explorations/coordinator/tools/class-check.py tmp/gate step7`, with its log in `tmp/gate/class-check-step7.txt`.

"The suite on the compiled path", the command: `SUITE_KEEP=1` before `explorations/coordinator/tools/suite-compiled/run.sh`, and one sentence:

> `SUITE_KEEP=1` keeps the programs' jars until the class check has read them.

A new section, after "The suite on the compiled path":

> ## The class check
>
> Its lines go into the summary with `# class-check ` before each (step 8). These are red:
>
> - NEW: a class of this tree calls what is not there, or lacks a method that it must have. A program that comes to that place dies, also when every test passes. `explorations/coordinator/tools/link-check/README.md`, "A new finding", leads from the line to the class, to its row, or to the repair;
> - NOT CHECKED: a folder that the check could not read. With "the system stopped it" or "it met its limit", run that part again once all else has ended;
> - an `EXIT=` other than 0.
>
> A finding that a row of the gap ledger holds is in `known.tsv` beside that README, and is not red. A change that repairs the row takes its line out in the same commit. A line NOT MET names one that no class has any longer.

**`fortress-repo`, `references/compiler.md`, "Testing an edit here".**

> After an edit of the code generator, the class loader or a library, run `explorations/coordinator/tools/link-check/link-check.sh <caches folder>` on what you compiled with it. A class that calls a method that is not there fails only when a program comes to the call, so your tests can pass over it. The gate runs the same check, and is red on a new finding.

Evidence: section 3, where a library without `fail` passes its test.

**`coordinator`.** Whoever plans a batch: a rung that repairs a row of `known.tsv` names that file among its files.

## 12. Questions for the curator

None.
