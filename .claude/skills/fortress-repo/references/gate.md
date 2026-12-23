# The gate

This part is for a gate that a brief asks for outside a climb batch. The gate runs the eight steps below on one tree, in an hour or more. It is green if every step passes, and red if one fails. If a step fails, run the rest, so that the summary holds every step's result.

## What it writes

Its logs go to `tmp/gate/`, and its results to `tmp/gate/out/`. The summary, `summary.txt` there, has one tab-separated row for each suite: `track/suite`, tests, failures, errors, skipped. Below the rows, lines that start with `#` give each log's `BUILD` and `Total time:` lines and the machine (`# machine`). Steps 6 to 8 add theirs. If your brief also asks for the microGPT check under walk (`interpreter.md`, "The model program"), run it on the landed tree. Put `# microgpt-walk ` before each of its `VERDICT:` and `rc=` lines, and add them to the landed summary.

If your brief asks you to land a gate's results, copy `tmp/gate/out/` to `explorations/compile-ladder/<name>/gate/`, where `<name>` is the `climb-batch-` name that your brief gives. Copy `suite-compiled/list.tsv` of that folder over step 7's list, `explorations/compile-ladder/gate/suite-compiled.tsv`. The next gate compares with the newest summary there or in `explorations/compile-ladder/gate-baseline/`, and finds no other. Land them and the list in a commit that changes nothing else that the gate reads.

`explorations/coordinator/tools/gate-functions.sh` defines the gate's shell functions, and runs nothing. In each Bash call that uses a function, set up the call as `build-and-caches.md` says, which sets `FORTRESS_HOME` to the tree's root. Then source the file, from the root:

    source explorations/coordinator/tools/gate-functions.sh

## When to run it

Your brief says whether you run the gate. If it does not ask, run only the tests that `tests-running.md`, "When to run a whole suite", asks of you.

If it asks, first check whether the newest gate still holds for your tree. A gate's tables stay valid until a path that the command below names changes, outside the test files. A test file is a `.fss`, `.fsi` or `.test` file directly in `ProjectFortress/tests/` or a `ProjectFortress/*_tests/` directory. The commit that landed the newest summary changed nothing that the gate reads. Commit your tree, then run this command. It prints each path, test files excepted, changed since that commit:

    G=$(git log -1 --diff-filter=A --format=%H -- 'explorations/compile-ladder/climb-batch-*/gate/summary.txt')
    git diff --name-only $G HEAD -- ProjectFortress Library SpecData bin build.xml default_repository/configuration \
        | grep -v -E '^ProjectFortress/([^/]*_)?tests/[^/]*\.(fss|fsi|test)$'

- If it prints a path, run the gate.
- If not, the newest gate holds. Run only the changed test files and those that import one of them, through `harness-one.sh` and `junit.sh` (`tests-running.md`). The lines `walk` and `compiled` of `explorations/coordinator/tools/after-repair/tests-reached.py $G` name them all. If one of the changed files is in `ProjectFortress/tests/`, also run step 7 alone, with that commit as its base, and report its lines.

## The steps

Run these steps from the tree's root. Keep the logs of steps 2 to 4 in `tmp/gate/`, as `compileAll.txt`, `library.txt`, `beside.txt`, `testFast.txt`, `testSystem.txt` and `testSpecData.txt`.

1. Read the Avail column of `df -h /`. Warning: deleting `/tmp/fortress*rats` can break other live runs. If the column shows less than 1 GB, delete `/tmp/fortress*rats`, `ProjectFortress/test-tmp` and `ProjectFortress/test-caches`, and read it again. If it still shows less than 500 MB, stop and report.
2. Run `rm -rf ProjectFortress/TEST-RESULTS`, then `mkdir -p tmp/gate/out && touch tmp/gate/started-gate`. By that file, step 3 tells an old log from one of this gate. Run `ant compileAll`, then `explorations/coordinator/tools/library-build.sh`. The second asks the compiler for both libraries in the tree's own caches: what still holds stays, and the rest is made. Then make the copies that later steps use, before anything else compiles into these caches. Step 7 and microGPT's compiled check find the one library in `tmp/gate/onelib-jars`:

       P=tmp/gate/suite-compiled/prelude/root ; mkdir -p $P
       for d in $P/ladder-caches $P/pristine tmp/gate/onelib-jars ; do rm -rf $d ; done
       cp -a default_repository/caches $P/ladder-caches ; cp -a $P/ladder-caches $P/pristine
       cp -a default_repository/caches-one tmp/gate/onelib-jars

3. Start `explorations/coordinator/tools/gate-beside.sh tmp/gate tmp/gate/out <name> [demos]`, detached (`session.md`, "Long commands"). `<name>` is any word that marks the run. Beside the steps after it, it runs these jobs, one at a time:
   - the distance;
   - both libraries, compiled once more from nothing and compared with step 2's, class file by class file;
   - the checker count;
   - the three quick programs of microGPT, compiled;
   - with `demos`, the 52 demos. Give it if `tests-running.md`, "Outside the gate", asks for them.
4. Run `ant testFast`, then `ant testSystem`, then `ant testSpecData`. All three must have zero failures.
5. Write the summary: `gate_summary tmp/gate tmp/gate/out/summary.txt`. Compare it: `gate_compare "$(last_landed_summary)" tmp/gate/out/summary.txt`. It prints a line for a suite with failures or errors, a suite with no tests, a suite whose count of tests fell, and a suite that is gone. Each such line makes the gate red. For the count of tests only, it compares two groups of rows by their sum, since a test can move from one row to another. One group is the shards of testSystem, rows `system-<i>`. The other is the four compiled tracks: `fast-compiler`, `fast-othercompiler`, `fast-library` and `fast-onelibrary`. It judges failures, errors and an empty suite row by row. If a compiled track's count changed and the tracks' sum did not fall, it prints a `COUNT SUMMED` line. The line gives each row's old and new count. That line is not red. Check that each changed count on it comes from a test that your change moved, added or deleted.
6. Do the atomic runs on `tmp/gate/out/summary.txt` (below).
7. Run the interpreter's suite on the compiled path (below).
8. When `tmp/gate/beside.txt` has its `EXIT=` line, add step 3's results to the summary. `explorations/coordinator/batch-roles/gate.md`, step 8, says which lines go in and which are red. There, `$L` is `tmp/gate`, `$O` is `tmp/gate/out` and `$T` is `explorations/coordinator/tools`.

## The atomic runs

`explorations/coordinator/tools/atomic-runs.sh <summary>` compiles the programs that test `atomic` blocks, and runs each one three times at four threads. It adds a line for each run to the file that you name. It needs the library's jars in the tree's caches (`build-and-caches.md`). Run it from the tree's root. Every line that is not PASS is red.

## The suite on the compiled path

Step 7 runs, on the compiled path, the programs of the interpreter's suite (`ProjectFortress/tests/`) that pass there. Its list, `explorations/compile-ladder/gate/suite-compiled.tsv`, names them; `explorations/coordinator/tools/suite-compiled/README.md` gives its form. A program passes by its own checks, as the harness judges a test without the `XXX` prefix (`tests-writing.md`, "Where a test goes, and how it passes"). A program whose `.test` file has `load_` keys passes if the compile refuses it and the compile's output meets every such key.

The step also tries, under both libraries, each unlisted program of `ProjectFortress/tests/` whose `.fss` or `.test` file changed since the base. A tried program that passes joins the list; one that fails is only counted. A listed program leaves the list if its `.fss` file is gone, or if it fails and your brief declares that it leaves.

Run it from the tree's root, in the background, with its log in `tmp/gate/suite-compiled.txt` (`session.md`, "Long commands"). It takes about 30 to 65 minutes, depending on the machine. `<base>` is your base. After the four arguments, name each program that your brief declares leaving the list:

    explorations/coordinator/tools/suite-compiled/run.sh explorations/compile-ladder/gate/suite-compiled.tsv \
        <base> tmp/gate/suite-compiled tmp/gate/out/suite-compiled [tests/X.fss ...]

Append each line of the log, except `EXIT=`, to the summary, with `# suite-compiled ` before it. These are red:

- FAIL: a listed program that failed;
- MISSING: a listed or a tried program with no verdict;
- `ONE-LIBRARY-NOT-BUILT` or `ONE-LIBRARY-STALE`;
- an `EXIT=` other than 0.

A MISSING line can give as its reason that the system killed the program for memory. That says nothing about the program. When all else has ended, run it again, and take that verdict:

    explorations/coordinator/tools/after-repair/step7-again.py tmp/gate/suite-compiled tmp/gate/out/suite-compiled \
        tmp/gate/step7-again tests/X.fss ...

If your brief asks you to add to the list the programs that your change makes pass, run the script after your edit on a list of your own, with `-` as its base and with folders of your own. In your commit, add to the list each program that `verdicts.tsv`, in your output folder, shows passing.
