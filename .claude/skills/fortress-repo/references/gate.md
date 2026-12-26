# The gate

The gate runs the eight steps below on one tree, in an hour or more. It is green if every step passes, and red if one fails.

**A gate says what is true of this tree, whole.** Others decide by its summary whether the tree lands. So the summary holds every step's result, also after a step has failed: whoever repairs the tree wants to see all its faults at once, and not one after each hour. A red line stays red. If you know its reason, or the program is not at fault, write that on a line of its own below it, which begins with `#`: the next gate reads the table by its tabs.

## What it writes

Its logs go to `tmp/gate/`, and its results to `tmp/gate/out/`. The summary, `summary.txt` there, has one tab-separated row for each suite: `track/suite`, tests, failures, errors, skipped. Below the rows, lines that start with `#` give each log's `BUILD` and `Total time:` lines and the machine (`# machine`). Steps 6 to 8 add theirs. If your brief also asks for the microGPT check under walk (`interpreter.md`, "The model program"), run it on the landed tree. Put `# microgpt-walk ` before each of its `VERDICT:` and `rc=` lines, and add them to the landed summary.

If your brief asks you to land a gate's results, copy `tmp/gate/out/` to `explorations/compile-ladder/<name>/gate/`, where `<name>` is the `climb-batch-` name that your brief gives. Copy `suite-compiled/list.tsv` of that folder over step 7's list, `explorations/compile-ladder/gate/suite-compiled.tsv`. The next gate compares with the newest summary there or in `explorations/compile-ladder/gate-baseline/`, and finds no other. Land them and the list in a commit that changes nothing else that the gate reads.

## When to run it

Your brief says whether you run the gate. If it does not ask, `tests-running.md`, "When to run a whole suite", names the tests that you run.

If it asks, commit your tree, then check whether the newest gate still holds: a gate that ran on the same code has said it all, and costs an hour. This command prints what changed since that gate among the paths that a gate reads, test files excepted:

    G=$(git log -1 --diff-filter=A --format=%H -- 'explorations/compile-ladder/climb-batch-*/gate/summary.txt')
    git diff --name-only $G HEAD -- ProjectFortress Library SpecData bin build.xml default_repository/configuration \
        | grep -v -E '^ProjectFortress/([^/]*_)?tests/[^/]*\.(fss|fsi|test)$'

- If it prints a path, run the gate.
- If not, the newest gate holds. Run only the changed test files and those that import one of them, through `harness-one.sh` and `junit.sh` (`tests-running.md`). The lines `walk` and `compiled` of `explorations/coordinator/tools/after-repair/tests-reached.py $G` name them all. Set `G` again in each later call that uses it.
- If the newest gate holds and a changed file is in `ProjectFortress/tests/`, also run step 7 alone, with `$G` as its base. Report its lines. It needs only a built tree: without step 2's copies, it compiles its libraries itself.

## The steps

Run these steps from the tree's root, with each command that takes more than a minute or two detached (`session.md`, "Long commands"). Keep the logs of steps 2 to 4 in `tmp/gate/`, as `compileAll.txt`, `library.txt`, `beside.txt`, `testFast.txt`, `testSystem.txt` and `testSpecData.txt`.

1. Read the Avail column of `df -h /`. If it shows less than 1 GB, delete `ProjectFortress/test-tmp`, `ProjectFortress/test-caches` and the tree's `tmp/fortress*rats`, when no run of this tree is live, since a run whose folder goes breaks. Then read it again. What else can go: the `cloud-container` skill. If it still shows less than 500 MB, stop and report.
2. Run `rm -rf ProjectFortress/TEST-RESULTS tmp/gate && mkdir -p tmp/gate/out`, then `ant compileAll`, then `explorations/coordinator/tools/library-build.sh`. The last makes both libraries, and compiles only what changed. Before anything else compiles into the tree's caches, make the copies that later steps use:

       P=tmp/gate/suite-compiled/prelude/root ; mkdir -p $P
       cp -a default_repository/caches $P/ladder-caches ; cp -a $P/ladder-caches $P/pristine
       cp -a default_repository/caches-one tmp/gate/onelib-jars

3. Start `explorations/coordinator/tools/gate-beside.sh tmp/gate tmp/gate/out <label> [demos]`, detached. `<label>` is any word that marks the run. Beside the steps after it, it runs these jobs, one at a time:
   - the distance stage and the count stage (`compiler.md`);
   - both libraries, compiled once more from nothing and compared with step 2's, class file by class file;
   - the three quick checks of microGPT, on the compiled path;
   - with `demos`, the 52 demos: `tests-running.md`, "Outside the gate", says for which tree.
4. Run `ant testFast`, then `ant testSystem`, then `ant testSpecData`. All three must have zero failures.
5. Write the summary, and compare it with the last landed one, in one call that you set up as `build-and-caches.md` says:

       source explorations/coordinator/tools/gate-functions.sh
       gate_summary tmp/gate tmp/gate/out/summary.txt
       gate_compare "$(last_landed_summary)" tmp/gate/out/summary.txt

   Each line that the comparison prints is red, except a `COUNT SUMMED` line. For that line, check that each changed count comes from a test that your change moved, added or deleted.
6. The atomic runs: run `explorations/coordinator/tools/atomic-runs.sh tmp/gate/out/summary.txt`. It runs programs that test `atomic` blocks at four threads, and adds a line for each run. They need the library's jars in the tree's caches (`build-and-caches.md`). Every line that is not PASS is red. Outside a gate, name a file under your `tmp/`.
7. Run the interpreter's suite on the compiled path (below).
8. When step 7 has ended, run `explorations/coordinator/tools/gate-beside.sh full tmp/gate`. It starts no job. It raises what is left of step 3 from the lowest share of the processors, which spared the suites, to the usual share. When `tmp/gate/beside.txt` has its `EXIT=` line, add step 3's results to the summary. `explorations/coordinator/batch-roles/gate.md`, step 8, says which lines go in and which are red. That file has short names of its own: its `$L` stands for `tmp/gate`, its `$O` for `tmp/gate/out`, and its `$T` for `explorations/coordinator/tools`.

## The suite on the compiled path

Step 7 runs, on the compiled path, the programs of the interpreter's suite (`ProjectFortress/tests/`) that pass there, each against the one library if it passes with it, else against the compiler's prelude. Its list, `explorations/compile-ladder/gate/suite-compiled.tsv`, names them; `explorations/coordinator/tools/suite-compiled/README.md` gives its form. A program passes by its own checks, as the harness judges a test without the `XXX` prefix (`tests-writing.md`, "Where a test goes, and how it passes"). A program whose `.test` file has `load_` keys passes if the compile refuses it and the compile's output meets every such key.

The step also tries, under both libraries, each unlisted program of `ProjectFortress/tests/` whose `.fss` or `.test` file changed since the base. A tried program that passes joins the list; one that fails is only counted. A listed program that fails gets a red line and leaves the list. One that met a time limit, or has no result, gets a red line and stays, because it has shown nothing about itself. One whose `.fss` file is gone leaves the list. A renamed one is judged under its new name, and in the same way, but for a promoted `XXX` test (LEAVES, below).

Run it from the tree's root, detached, with its log in `tmp/gate/suite-compiled.txt`. It takes about 15 minutes. For each library, one JVM compiles all the programs into one caches folder, one after another, with 120 s for each. Then the programs run out of that folder two at a time, each in a JVM of its own, with 60 s for each. A program whose compile gives something else in that folder than alone shows a defect of the compiler, to be recorded, and its FAIL line stays red. `<base>` is your base:

    explorations/coordinator/tools/suite-compiled/run.sh explorations/compile-ladder/gate/suite-compiled.tsv \
        <base> tmp/gate/suite-compiled tmp/gate/out/suite-compiled

Append each line of the log, except `EXIT=`, to the summary, with `# suite-compiled ` before it. These are red:

- FAIL: a listed program that failed. The line stays red in the summary, also if a report says that the program was made to fail on purpose;
- MISSING: a listed or a tried program with no verdict;
- a line that begins `ONE-LIBRARY-`: the step had no sound copy of the one library;
- NOT-STARTED or COMPILER-JVM-FAILED: the step could not compile a library's programs, or not all of them;
- an `EXIT=` other than 0.

These are not red by themselves:

- COMPILES: the number and the time of a library's compiles;
- SLOW: a compile that took more than half of its 120 s;
- LEAVES: a listed program that lost its prefix `XXX` by a promotion, failed under its new name, and leaves the list. Walk has the repair, and the compiled path can still lack it;
- JVM-ENDED: the compiler's JVM ended at that program, as it does when a compile reaches its 120 s. A listed program then has its own FAIL or MISSING line. A new JVM compiles the rest.

MISSING means that there is no verdict yet. If the reason given is that the system killed the program for memory, get the verdict when all else has ended: run the program again, and put what comes out in the place of the MISSING line in the summary.

    explorations/coordinator/tools/after-repair/step7-again.py tmp/gate/suite-compiled tmp/gate/out/suite-compiled \
        tmp/gate/step7-again tests/X.fss ...

The step tries only programs whose own files changed. If your brief asks you to add to the list the older programs that your change makes pass, run `run.sh` after your edit on a list of your own, with `-` as its base and with folders of your own. In your commit, add to the list each program that `verdicts.tsv`, in your output folder, shows passing.
