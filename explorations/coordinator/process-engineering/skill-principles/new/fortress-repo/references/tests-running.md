# Running tests

**track**
: One of the five JVMs of `ant testFast`.

**shard**
: One of the four JVMs of `ant testSystem`. Shard i of n takes every n-th file of the sorted list, from index i.

**climb batch**
: Several changes, called rungs, that are built at the same time and merged. One gate checks them all. If your work is part of one, your brief names it.

## The two suites

`ant testFast` runs its tests in five tracks, four at once, in about 13 to 32 minutes, depending on the machine:

- compiler: `CompilerJUTest` over `ProjectFortress/compiler_tests/` and `parser_tests/`.
- library: `LibraryJUTest` over `library_tests/`.
- othercompiler: `OtherCompilerJUTest` over `other_compiler_tests/`.
- misc: the unit `*JUTest` classes, except `OneLibraryJUTest`.
- onelibrary: `OneLibraryJUTest` over `one_library_tests/`, with `FORTRESS_LIBRARY=one`. It is the longest, so it sets the total time.

`ant testSystem` runs `SystemJUTest` over `ProjectFortress/tests/`, the interpreter's test folder. It runs its tests in four shards, in a few minutes.

`ant testSpecData` runs the specification's 130 extracted examples (`SpecData/examples/basic`, `preliminaries`, `advanced`) under walk, in about a minute. The gate runs it after the two suites.

The newest summary of a landed gate has the exact counts and times. This prints its path: `source explorations/coordinator/tools/gate-functions.sh ; last_landed_summary`.

The two suites work in the same way:

- Each suite runs `ant compileAll` first, as every `ant` test target does, so it never tests stale classes. After an edit of Java or Scala, that build empties `default_repository/caches` (`build-and-caches.md`, "Building"). Each analyses or compiles the Fortress code that it tests, in private caches.
- Each JVM gets 768 MB, a 32 MB stack and `FORTRESS_THREADS=4`, whatever the shell exports. The run steps of the compiled tests get `JAVA_FLAGS=-Xmx4g -Xss64m`, also whatever the shell exports.
- Each suite deletes `ProjectFortress/test-caches` when it starts. Each JVM keeps its caches in a folder of its own under it, so that the JVMs do not overwrite each other's entries. Temporary files go to `ProjectFortress/test-tmp/`.
- The results are in `ProjectFortress/TEST-RESULTS/fast-<track>/` and `system-<i>/`, as `TEST-<class>.txt`.

To run a suite:

- Run one suite at a time in a tree, because each suite deletes the `test-caches` that the other uses.
- Read the verdict in the line before `Total time:`: `BUILD SUCCESSFUL` means zero failures, and `BUILD FAILED` means at least one. Every `ant` test target ends with these lines, and exits non-zero when it failed.
- To compare test counts, compare the sum of the four shards. A file added to `tests/` moves every later file to another shard.
- If a suite's count fell, a `.test` file or a `tests=` line almost always went missing.

## The switches that the harness reads

Put a `-D` switch on the `java` line of a run by hand; the `java` line in `harness-one.sh` is a model. On the `ant` line, it does not reach the suites' JVMs.

- `-Dtests=<dir>`: the folder that `SystemJUTest` runs, in place of `tests/`.
- `-Dfortress.suite.shard=i/n`: run shard i of n only.
- `-Dfortress.unittests.count=N`: run N files at most.
- `-Dfortress.unittests.seed=<value>`: the order of the files. Each run prints its seed as `FORTRESS_UNITTESTS_SEED=...`.
- `FORTRESS_JUNIT_VERBOSE=1` for `SystemJUTest`, `-Dfortress.junit.verbose=true` for the compiled tests' classes: show the output of passing tests too.
- `-Dfortress.junit.reset=false`: `CompilerJUTest` and `LibraryJUTest` keep their caches folder. Without it, they empty it when they start.

## Outside the gate

- `ant testNotPassing` runs the interpreter programs of `ProjectFortress/not_passing_yet/`, which are expected to fail. It fails if one of them passes.
- No suite runs the team demos, the programs of `ProjectFortress/demos/`. Each of the 52 demos that `DemoTests` lists is kept reaching its end (P-79). The demo driver, `explorations/compile-ladder/rung-team-demos/run-demos.sh`, checks them. The test of the output in `ant testDemos` is weaker.
  - They are the programs with which the team showed its language, and nobody notices when one stops. They pin no value: a demo that reaches its end is well.
  - They are run once for each tree that lands, if something changed that walk runs: walk, the parser, a phase that both paths run, the interpreter's library, or a class under `nativeHelpers/` that this library binds. Whoever runs the gate gives it `demos` (`gate.md`, step 3), and in a climb batch that one run is for every change. Outside a batch, and if you run no gate, run the driver yourself, once, after your last edit of code. Allow half an hour.
  - From the tree's root, after you set up the call, run `<driver> tmp/demos` detached (`session.md`, "Long commands"). It runs the 52 demos under walk, two to four at a time. To run single demos, give another folder and then their names: `<driver> tmp/some trips mg`. The folder gets each demo's output, `<demo>.txt`, and `summary.tsv`, one line for each demo.
  - The driver's last line of output, before the log's `EXIT=` line, must read 'demos: 52 run, 52 reached their end'. For single demos, both numbers are theirs. A demo reaches its end if it exits 0 and its output holds no "fail" in upper or lower case.
  - A demo that a change breaks is repaired in the commit of the change, if the way to repair it is known (P-79). Otherwise it is a defect that the change makes or uncovers: the report names the demo, its output and the ledger row that holds the missing feature.
- Nothing runs these folders: `not_working_compiler_tests/`, `not_working_library_tests/`, `not_working_static_tests/`, `obsolete_interpreter_tests/`, `long_term_not_working/`, `linker_tests/`, `compiler_regressions/`. A test in them checks nothing any more. A test of a defect that fails today is an `XXX` test in a gated test folder (`tests-writing.md`).

## When to run a whole suite

A whole suite is what `ant testFast`, `ant testSystem` or `ant testSpecData` runs. So is a whole track, run by a target such as `ant testQuick` or `ant testOneLibrary`, or by its class through `ant testOnly`. So is a whole test folder run through the scripts below. The count and distance stages are not suites: `compiler.md` or your brief says when to run them.

The gate runs the suites, once, on the merged tree (`gate.md`). That one run checks every change in the tree. If a change lands on `main` by itself, the gate of the next climb batch checks it. If the change of a probe lands later, the gate of the batch that lands it runs the suites on it. So what landed since the last gate is not yet checked as a whole. A test that fails on your base too is a finding, and not your fault.

**Ask what your own change can have broken.** Which tests can show it is yours to judge. If they fill most of a folder, take those whose assertions depend on your change. Run them after your last edit of code, since an earlier run says nothing about the code that lands. A brief for such a change can name a whole suite by habit. Then ask what the suite would show that the gate won't. If the brief says it, run the suite. Otherwise leave it, and say so in your report. If a suite, or a gate, is what you were sent to run, it is your job, and you run it whole.

The tests nearest to a change are these:

- your own tests;
- the tests that use the mechanism that you changed. To find them, search the test folders for the construct, the declarations and the messages that your change touches;
- the examples of the specification that show what you changed (`SpecData/examples/`);
- `one_library_tests/OneLibraryComponents.test`, if you edited one of the fourteen components that its `tests` key names;
- the four-thread atomic runs (`gate.md`), if `compiler.md` asks for them;
- the demos ("Outside the gate").

Run interpreter tests through `harness-one.sh`, compiled tests through `junit.sh`, and a unit-test class through `ant testOnly` (all below). An example of the specification is run directly under walk.

The suites do not check these:

- the bytecode optimizer, which nothing in the compiler calls;
- DSL grammars, except one program whose phases the misc track runs: `syntax_abstraction_tests/ForUse.fss`;
- `fortress unparse`;
- that a tree read back from a `.tfi` or `.tfs` entry is the tree that was written. `TreeReadBackJUTest` checks it only for `syntax_abstraction_tests/For.fsi` and the apis that it depends on;
- a race that one run of each suite at four threads does not hit.

If your edit is in one of these, your own tests are its only check. Say so in your report, because a green gate will look like a check of it.

## One test, or a few

Each script and `fortress junit` below ends with the verdict of JUnit's text runner: `OK (n tests)`, or `FAILURES!!!` with the counts. Read the verdict there: the exit code is 0 whatever the verdict.

### Interpreter tests

Run interpreter tests (`ProjectFortress/tests/`) from the tree's root, after you set up the call:

    explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 \
        ProjectFortress/tests/X.fss [ProjectFortress/tests/X.test] [more files ...]

- It runs `SystemJUTest` with testSystem's JVM settings, at `FORTRESS_THREADS=4`, on a folder that holds only the files that you name.
- It keeps its cache in the folder `<scratch-dir>.cache`. Each call starts from that cache and makes only what changed. `COLD_CACHE=1` empties it first.
- It runs the classes in `ProjectFortress/build/` and builds nothing. After you edit Java, Scala or a parser grammar, run `ant compileAll` first. If your tree has no build, seed it or build it as `worktrees.md` says.
- Give it a scratch directory that holds nothing else. The script deletes the directory when it starts and when it ends.
- If a test has an `X.test` file (its keys for a refusal at load), name it beside its `X.fss`.
- It takes 15 to 25 s with an empty cache, mostly to analyse the library, and about 4 s with a filled one. The first call after a new build takes as long as with an empty cache. Name several files in one call to run them in one JVM.
- It shows the output of passing tests too, and removes the Java stack frames.

To see the whole diagnostic, with its Java stack, run the program directly, from `ProjectFortress/` as the harness does, because an import is looked up in the current directory first:

    cd ProjectFortress && ../bin/fortress -debug stacktrace tests/X.fss

The direct run and the harness use different heaps (`interpreter.md`, "Running a program").

### Compiled tests

Compiled tests are the `.test` files of the compiled test folders (`tests-writing.md`, "Where a test goes, and how it passes"). They link with the library's jars in the tree's `default_repository/caches`. After an edit of Java or Scala, the build has emptied that folder: run the library order first (`build-and-caches.md`, "After an edit"). The tests of `one_library_tests/` compile against the one library, and a run test there needs the jars of its fourteen components. To run them with `junit.sh`, first fill `default_repository/caches-one` with `library-build.sh` (`build-and-caches.md`, "The library order"). Then set `FORTRESS_LIBRARY=one ONE_JVM=1`.

`junit.sh` is `explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh`. `climb-batch-N` is the folder's real name, not a placeholder. Run your own tree's copy: it runs the tree that it is in.

    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh <label> \
        ProjectFortress/compiler_tests X.test Y.test > <tree>/tmp/junit-<label>.txt 2>&1

- `<label>` is any word. It marks the run's lines in the output. The script writes to standard output only, so redirect it to your `tmp/`.
- With `ONE_JVM=1`, the whole list runs in one `fortress junit` run, in one JVM. The compile and link tests run before the run tests, as in the suite. Without `ONE_JVM=1`, each file gets its own JVM.
- It removes from the caches the entries of the test programs that it runs, never the library's, before the whole list and after it. A link test and the run test that uses its jar pass in one call, with or without `ONE_JVM=1`.
- It runs the classes in `ProjectFortress/build/` and builds nothing, as `harness-one.sh` does.
- It removes the Java stack frames, and cuts each line at 240 characters.
- Its JVMs keep their temporary files in the tree's `tmp/`, and run at `FORTRESS_THREADS=4`.

To run the same list in one JVM without the script, and without its removal of cache entries:

    cd ProjectFortress && ../bin/fortress junit compiler_tests/X.test compiler_tests/Y.test

The suite runs all the files of one test folder in one JVM. A test can pass alone and fail beside others there, and that is a defect too: something reaches from one test into the next. So run your new tests together, as the suite will. If one fails only there, note which files ran, and record it. Look first whether the compiler gives another answer because of what it compiled before.

## One unit-test class, or one track

To run one unit-test class: `FORTRESS_THREADS=4 ant testOnly -DtestPattern=BitsJUTest`. It uses the tree's own caches and the shell's `FORTRESS_THREADS`. The suites set 4 too: at one thread, a test that needs a second thread fails.

`testOnly` runs every class whose name contains the pattern. `CompilerJUTest` also matches `OtherCompilerJUTest`, and `NightlyCompilerJUTest`, which repeats the compiler track.

To run a whole track, run its target, not `testOnly`. Each target runs its tracks as testFast does, with the same JVMs and private caches:

- `ant testCompiler`: the compiler and othercompiler tracks.
- `ant testOtherCompiler`: the othercompiler track.
- `ant testLibrary`: the library track.
- `ant testQuick`: the three tracks.
- `ant testOneLibrary`: the onelibrary track.
