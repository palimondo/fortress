# suite-compiled: the interpreter's suite on the compiled path

The gate's step 7, by the curator's decision P-103, "The suite's verdict is the check.": the gate runs the interpreter's suite on the compiled path, each program that compiles there runs, and its own asserts give the verdict; the list grows as more programs compile, and at the switch-over every program of the suite runs on both paths, except those that need walk's reflection. Nothing compares what a test prints with an earlier run.

- `run.sh` runs the step; its header gives its usage and what it needs. A batch's gate calls it (`../../batch-roles/gate.md`, step 7), and a rung on the compiled path runs it on a list of its own (`rung-new.md` there, point 5).
- `CompileSuite.java` compiles the programs of one library, all in one JVM ("The compiles in one JVM", below). `run.sh` starts it from its source.
- `judge.py` judges each program; its header gives the rules, read from the walk harness (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java`, `SourceFileTest.testFile` and `refusalVerdict`).
- `test_judge.py` checks the judge on made-up results and runs no Fortress: `python3 -B explorations/coordinator/tools/suite-compiled/test_judge.py` prints one line a check and "0 problem(s)".
- The list is `explorations/compile-ladder/gate/suite-compiled.tsv`. Its header says where its first form came from.

## The step

Each program of the list is compiled and run under its library, and one whose run then fails and that imports an api whose component has no jar in the library's caches, a helper component of `ProjectFortress/test_library/` or a library component outside the library built there (under the one library, any but the fourteen of `one_library_tests/OneLibraryComponents.test`, as `System`), is linked (`fortress link`), which builds that component first as `fortress compile` does not, and run again (ledger R-1284, R-1594; "A program that imports a library component outside the fourteen", below): the one library (`FORTRESS_LIBRARY=one`) where it passes there, else the compiler's prelude. Each program of `ProjectFortress/tests/` that the batch added or changed, its `.fss` or its `.test` alone, and that the list does not hold, is tried under both. A program passes as the harness judges it under walk: the compile and the run exit 0 and neither prints `fail` or `FAIL`, unless its name holds `QuickCheckTest`; a program whose `.test` names a refusal at load passes when the compile refuses it as the keys name. The `XXX` prefix is not turned round: it marks walk's expected failure, and the list holds the programs whose own asserts pass compiled.

A listed program that fails turns the gate red, unless a rung's manifest entry declares it leaving the list (`expectedMoves`, "path (library): reason"). A listed program that a judge of the batch rules leaving, where no manifest declared it, leaves by the list's edit in the repair's commit, since the gate's command takes its declared programs from the manifests alone (`climb-batch-workflow.js`, `expectedMoves`); climb batch 39b's `tests/Array2SliceAtNonzeroBase.fss` was the first, its pass on the rung's tree and its failure on the merged tree two draws of the identity-hash order of the code generator's bridge choice (`compile-ladder/climb-batch-39b/JUDGE-gate.md`). A listed program that the batch renamed, as a promotion renames a file, is judged under its new name: `run.sh` maps each rename since the base, git's own and a deleted program and an added one whose names differ by the `XXX` prefix alone, and the new name runs under both libraries as a tried program does. Its verdict at its listed library stands, after a `RENAMED` line: one that passes stays, under the one library where it passes there; one that fails prints `LEAVES` and leaves the list, declared or not, and is not red, since a rename is most often the promotion of an `XXX` walk test that the rung's fix made pass under walk, where the compiled path has no such fix yet, which is no regression of the compiled path. Climb batch 38b's promotion of the listed `tests/XXXOverrideKeepsOtherOverloadsWalk.fss`, its file rewritten past git's measure of a rename, left the list with no red line, its new name a tried program that failed (`reviews/batch-38b-review.md`, Part 1, finding 3). A listed program whose file is gone and that no rename maps leaves the list. A tried program that passes joins the list; the gate writes the new list into its outputs, and the commit stage lands it in the list's place.

The list grows in two ways. The gate tries the batch's new and changed programs of `tests/`, and each program whose `.test` alone the batch added or changed, so a new test that passes compiled joins at its landing, and so does a refusal program whose key a rung widened to the compiled checker's words. A rung whose change is on the compiled path runs, after its edit, the programs that its change can make pass, and adds to the list those that pass; this is the way an old program joins when a fix of the compiled path reaches it.

## The compiles in one JVM

Until 2026-12-23 each program was compiled in a JVM of its own, by `fortress compile`, and run, before the next one was compiled: 48 minutes for the 501 programs of climb batch 43's second gate. Most of a small program's compile was the JVM's start, the reading of the library and cold code. So `run.sh` now compiles all programs of a library first, one after another in one JVM, and then runs them, two at a time, each in a JVM of its own as before. On a quiet machine the 501 programs then took 4 minutes to compile and 8 to run, so the step takes about 15 with the one library's build. The compiling JVM needs up to 1.8 GB, and the prelude's few programs beside it 0.4. The measurements are in `../../../reviews/workflow-redesign-2026-12-23/evidence/09-queues/one-jvm/`.

- **A program's result does not depend on the programs before it.** Nothing is cleared in the JVM between two programs, and no program is compiled twice. What the compiler keeps from one compile to the next was looked through, and what a later compile could see of an earlier one was repaired in the compiler. `NeighbourCompilesJUTest` tests the repairs. A program that still passes here and fails alone, or the other way round, shows a defect of the compiler.
- **Nor on the files that they leave.** All programs of a library are compiled into one caches folder, a copy of the library's, and run out of it, as a user's programs lie together in one. Nothing is taken out between two programs. So two programs of one name, from two folders, cannot stand on one library's list: a name means the code that was compiled last. Until climb batch 45 each program's new files were moved away before the next one compiled, since what one program left was once able to change the next one's verdict (ledger R-1130, "The first run" below). That was a fault of the caches, and no longer holds: the name of an entry holds the hash of all that it was made from (`repository/Fingerprint.java`), so a compile finds an entry only where it would make the same. A verdict that does change with what lies in the folder shows a defect of the compiler or of the caches, and the step is there to show it (POSITIONS.md, P-211).
- **The limit stays 120 s for a program.** A JVM cannot stop one of its threads, so at the limit the program gets exit code 124, the JVM ends, and a new one goes on with the rest. The same happens after an overflow of the stack, a full heap, and any other death of the JVM: the program that was compiling fails, and a `JVM-ENDED` line names it. If the system killed the JVM for memory, the program gets no verdict but `MISSING`, as a run that it kills does.
- **A program past half the limit** gets a `SLOW` line. The seconds are now the compiler's own, without the JVM's start.
- **A link still has a JVM of its own.** A program whose run fails for want of a component is linked and run again, as before (`run.sh`'s header). That took about a fifth of the run stage's work, for twelve programs.

The step's log begins with these lines, then the judge's:

    COMPILES	<library>	<n> programs in <s> s, <j> JVM(s), at most <m> MiB
    SLOW	<library>	<program>	compiled in <s> s, past half of the limit of 120
    JVM-ENDED	<library>	<program>	<why>
    NOT-STARTED	<library>	<log>        the library's first program did not print PASS
    COMPILER-JVM-FAILED	<library>	<why>	<log>

The first three are not red by themselves: the judge's `FAIL` or `MISSING` line follows for the program where it is listed. After either of the last two the programs without a result are `MISSING`, which is red.

`SUITE_JAVA_FLAGS` adds options to the compiling JVM, as `-Dsuite.limit=10` for a limit of 10 s, and `SUITE_KEEP=1` keeps the folder with the programs' jars and trees, `<work-dir>/<library>/root/ladder-caches/`, as the gate does for its class check (`../class-check.py`), which takes the jars and deletes the rest.

## The microGPT compile

The ladder regression also compiled the eighteen components of microGPT's two programs, never linked or run, and compared each one's phase with its baseline. The step drops it. They are no program of the suite, they give no verdict of their own when only compiled, and the comparison with a baseline is the kind P-103 rules out. The measure could not move before the switch-over either: it compiled against the prelude, which lacks the names that microGPT uses, and all 18 stopped at disambiguate from 2026-09-19 to climb batch 35b's gate (`compile-ladder/climb-batch-35b/gate/ladder/microgpt-phase.md`; `process-engineering/output-comparisons-2026-11-23.md`, section 3.1). The model program keeps its check under walk at the commit stage (`../mg-run.sh`), whose verdict comes from the asserts inside its two quick programs.

## The gate's minutes

These are the numbers of 2026-11-24, when each compile had a JVM of its own; "The compiles in one JVM", above, has today's.

The ladder regression took about 235 s: 200 s for its 85 programs and 35 s for microGPT's eighteen components. This step took 8 min 19 s in its first whole run below, the two libraries side by side: the prelude's 136 programs in 6 min 28 s, about 2.9 s each; the one library's fourteen components in 167 s, then its 91 programs in 5 min 32 s, about 3.6 s each. So it adds about 4 minutes to the gate. The ways weighed, each against the gate's minutes:

- Each program under both libraries where it passes under both: 63 more runs on the prelude's side, about 3 minutes, and that side becomes the longer: about 1 minute more than this way.
- The two libraries one after the other: about 15 minutes, 11 more than the ladder.
- Every program of the suite tried at every gate, so that the list grows by itself: the count of 2026-11-24 took 31 and 21 minutes for its two libraries (`compile-ladder/suite-compiled-2026-11-24/REPORT.md`), about 45 minutes more.
- The one library's jars copied from `testFast`'s onelibrary track before `testSystem` deletes them, which saves the 167 s: the copy must come between the two suites, and that folder also holds the track's own programs. Not taken.
- No tried programs, the list grown by rungs alone: about 1 minute less, at batch 35b's size of 15 tried programs, and a new test that passes would wait for a rung to add it.

## The first run

On a scratch worktree seeded from `/home/user/fortress-wsuite` at `4b0e3abd6a` (the base of the count), after `ant compileAll`, the library order, and the gate's step 3 copies of the caches; 4 CPUs, Intel Xeon at 2.30 GHz, the load 0.5 at the start, OpenJDK 25.0.4.1, nothing else running. The base `295c215c2c`, climb batch 34b's landing, makes the 19 programs of `tests/` that batches 35 and 35b added or changed the tried set: 4 are listed, 15 tried.

    explorations/coordinator/tools/suite-compiled/run.sh explorations/compile-ladder/gate/suite-compiled.tsv 295c215c2c tmp/gate-p103/suite-compiled tmp/gate-p103/out/suite-compiled

Expected, stated before the run: every listed program passes, since the count found each passing on the same code; of the 15 tried, the count found none passing, but three carry a `.test` whose key names a refusal at load, and the count's compile output of each holds that message, so they join under the one library.

The first run, on the list of 198 that the count gave, printed one failure, the machine's restart having cut an earlier start:

    LISTED	198	PASS 197	FAIL 1	LEAVES 0	GONE 0
    CANDIDATES	15	JOINS 3
    FAIL	prelude	tests/OverloadSingleParamUnbounded.fss	run exit 1: FAIL:  1 =/= 2; f(a, b) on two ZZ32 values runs the declaration of two parameters, ...
    JOINS	one	tests/NotEquivShorthandWalk.fss
    JOINS	one	tests/XXXNumeralTypeReturnTypeWalk.fss
    JOINS	one	tests/XXXUndeclaredChainOperatorWalk.fss

The program fails in 8 of 8 compiles from the caches that the library order leaves, and passes once any other program's compile has written the api `Executable`'s analyzed entry there; the count had compiled it after `tests/OverloadConstructor1.fss`, the driver pruning only every tenth file (ledger R-1130). So the step then pruned after every file, and the list left the program out. The second run, on the list of 197, printed what was expected, with `EXIT=0`, in 8 min 19 s:

    LISTED	197	PASS 197	FAIL 0	LEAVES 0	GONE 0
    CANDIDATES	15	JOINS 3
    JOINS	one	tests/NotEquivShorthandWalk.fss
    JOINS	one	tests/XXXNumeralTypeReturnTypeWalk.fss
    JOINS	one	tests/XXXUndeclaredChainOperatorWalk.fss

The three that join are refused at compile with the message their `.test` names, as walk refuses them at load: `Operator NOTEQUIV is not defined.`, `NaturalNumeral cannot be written in a program except as a parameter's type.` and `Operator APPROX is not defined.` The count did not judge the 119 programs of `tests/` that carry such a key by it, so others of them may pass compiled by their own verdict; they join as the batches change them, or as a rung adds them.

## A program whose `.test` alone changed

Until climb batch 42's run 3, the step tried a program only where its `.fss` changed since the base, so a rung that widened a refusal program's key to the compiled checker's words, and left the program as it was, left it untried: climb batch 42b's rung W2 widened the key of `tests/ReturnRuleTupleInstanceRefused.test` (`ca0ddd1fcb`), and the program passed the driver under the one library and stayed off the list (`reviews/batch-42b-review.md`, process finding 5, and its list for run 3, item 16). The step now maps each `.test` of `tests/` that the batch added, changed or renamed to the `.fss` beside it, where that file exists, and tries the program as it tries a changed one.

The change shown on a scratch branch, `scratch-suite-test-only`, in a worktree of its own made at `39bd2b2d70` and built by `ant compileAll`: `6dedf9bb34` sets that `.test` to W1's key, the one before `ca0ddd1fcb`, and `dc411ab3a5` sets it back to W2's, so that between the two only the `.test` changes; the list is the gate's list's `#` lines alone, so that nothing else runs. The command, the same before and after:

    explorations/coordinator/tools/suite-compiled/run.sh tmp/sc/list.tsv 6dedf9bb34 tmp/sc/work tmp/sc/out-<before|after>

Expected, stated before the runs: before the change no candidate, since the program's `.fss` did not change; after it one, which joins under the one library, as the review found it passing the driver there. Before (`run.sh` as at `dc411ab3a5`), `EXIT=0`:

    LISTED	0	PASS 0	FAIL 0	LEAVES 0	GONE 0
    CANDIDATES	0	JOINS 0

After (`94f454208e`, the new `run.sh` on the same pair, its work folder's caches reused), `EXIT=0`:

    LISTED	0	PASS 0	FAIL 0	LEAVES 0	GONE 0
    CANDIDATES	1	JOINS 1
    JOINS	one	tests/ReturnRuleTupleInstanceRefused.fss

The compile refuses the program under both libraries with the words W2's key names, "should be a subtype of the" and, on the next line, "return type of", which W1's key, a single space between them, did not meet; `verdicts.tsv` gives "refused at compile as its .test names" for each.

## A program that imports a library component outside the fourteen

Until climb batch 42's run 4, the driver linked a program only where it imported a helper component of `test_library/`. Under the one library, the caches hold the jars of the fourteen components of `one_library_tests/OneLibraryComponents.test` alone, so a program of `tests/` that imports another component of the library, as `System` or `File`, compiled, and its run died at that component's first class, since `fortress compile` builds no component that a program imports: 'NoClassDefFoundError: System' (ledger R-1594, found by climb batch 42c's rung P on a probe since removed, `compile-ladder/rung-tests-pinning-programs/REPORT.md`, section 9, which counts 89 of the 1,092 programs of `tests/` importing such a component). The driver now reads, once its pristine caches are made, the components of the source path's folders (`default_repository/configuration`, `fortress.source.path`) that have no jar there, and a program whose run fails and that imports one of them is linked, as `fortress link` links it, and run again: the helpers of `test_library/` as before, and every library component outside the library that the caches hold (`run-subset.sh`, `unbuilt_components` and `imports_unbuilt`).

The change shown on a scratch worktree seeded from the base build of climb batch 42's run 4, `/home/user/fortress-base42d` at `8d7128af67`, with a list of the nine programs of `tests/` that import `System`, each listed under the one library: once with the driver as at `8d7128af67`, then with this one, the work folder's one-library caches reused. The command, the same both times:

    explorations/coordinator/tools/suite-compiled/run.sh tmp/r1594/list.tsv - tmp/r1594/work tmp/r1594/out-<before|after>

Before, `EXIT=1`; the two that compile die at their runs, 'Caused by: java.lang.NoClassDefFoundError: System' over 'Resource not found : System.class' (`SystemArgsWalk`'s run):

    LISTED	9	PASS 0	FAIL 9	LEAVES 0	GONE 0
    FAIL	one	tests/NativeHelperStringRopeWalk.fss	run exit 1: java.lang.NoClassDefFoundError
    FAIL	one	tests/SystemArgsWalk.fss	run exit 1: java.lang.NoClassDefFoundError

After, `EXIT=1`; the driver links the two, `System` built first, and both pass by their own asserts (`SystemArgsWalk` prints `|args| = 0`), its lines `tests/NativeHelperStringRopeWalk.fss link crc=0 rrc=0 11s` and `tests/SystemArgsWalk.fss link crc=0 rrc=0 13s`:

    LISTED	9	PASS 2	FAIL 7	LEAVES 0	GONE 0
    CANDIDATES	0	JOINS 0

The seven others fail as before, each at its compile under the one library (the checker's errors in `ArrayStoreWalk`, `LongStringTests`, `ParamRef` and `setMakerTest0`, and at `Library/Map.fsi`, which `FileConversion` and `WordCountSmall` import; `CovCollTest`'s compile crashes, 'java.util.NoSuchElementException: None.get'), so no run of theirs reaches a link. Neither of the two that pass is on the gate's list; they join it as a batch changes them, or as the list is edited.
