# Writing a test

**gated test**
: Test that the gate's suites run.

**green**
: Harness's report on a test that JUnit counts as passed.

**red**
: Harness's report on a test that JUnit counts as failed.

**`XXX` test**
: Gated expected failure. It asserts the answer that the specification gives, and fails today. The harness reports it green while it fails, and red when the defect is fixed.

## A test program

A test program has this form:

    component Name
    export Executable

    (* declarations *)

    run(): () = do
        assert(f(2), 4, "f(2)")
    end

    end

- `(*)` starts a comment to the end of the line. It cannot hold `*)`: the parser ends the comment there and refuses the program. `(* ... *)` comments nest.
- A compiled test with a `run` key ends `run()` with `println("PASS")`, unless a `run_out` key checks its output (below).
- Under walk, `assert(x, y, msg)` checks that `x` equals `y`. It and `=/=` call a type's own `=` only if the type extends a `FortressLibrary` trait that declares `=`, such as `Equality` (ledger R-807). Otherwise they compare by `SEQV` (`revival-changes.md`, "Traits and objects"). If a type `P` has its own `=`, make `P` extend `Equality[\P\]`, or write `assert(x = y, msg)`. The compiler's library declares the two-value `assert` only for `ZZ32`, `String` and `Character`; its `assert(flag, msg)` takes any `Boolean`.
- Do not name a local variable or a parameter after a functional method or a constant of the library, such as `even`, `numerator`, `shift` or `ZZ8_MIN`. Do not name a top-level variable after a functional method either. The disambiguator, the phase that binds names, refuses it: "Variable even is already declared."
- A superscript is `^` and what follows it, as the exponent in `x^2` or the transpose `^T`. It can follow a dotted access or a subscript: `p.wq^T` is `(p.wq)^T`, and `x[5]^2` is `(x[5])^2`. After a call, parenthesise first, as `(f(x))^T`: `f(x)^T` is a static error.
- Put each arm of a `typecase` on its own line, the first arm and `else` too. On one line, the `typecase` is a syntax error.

      typecase x of
          T => a
          else => b
      end
- A test of run-time arithmetic or concatenation needs a variable operand, not a literal, because an expression of literals alone folds before the run (`revival-changes.md`, "Numbers").

## Where a test goes, and how it passes

Interpreter (walk): write `ProjectFortress/tests/Name.fss`, whose component is `Name`.

- Every `.fss` file there is gated, with no `.test` file needed.
- It is green if it throws no exception, exits 0, and neither its standard output nor its standard error contains `fail` or `FAIL`. A longer word counts too: `failure` fails the test. Only a file whose name contains `QuickCheckTest` is exempt.
- An api that it imports, and a helper component, go in `ProjectFortress/test_library/`. In `tests/`, a helper would run as a test.
- The harness skips files whose names end in `Syntax.fss`, `DynamicSemantics.fss` or `Satisfiability.fss`, or contain `GenomeUtil`.
- For a refusal at load, put `Name.test` beside `tests/Name.fss`, with `load_exception_contains=<message>`. A plain test is green if walk refuses the program at load as named. A failure while the top-level variables are initialised, or a static error of the parse or of a later phase before the run, such as the disambiguator's, counts as a refusal. The library's `fail` prints `FAIL:`, so a plain test in which it runs is red. Assert such a failure as a refusal at load: raise it in a top-level variable's initialiser, not in a `do` block, with `load_exception_contains=FailCalled`, as `tests/TrivialOpenRangeEveryStop.test` does. Walk stops at the first declared name whose overloads break a rule. Within one name, it stops at the pair that its own order finds first. In a program with several refused pairs, give each pair a name of its own. In `load_exception_contains`, match the message for the pair whose name is declared first in the source text. Step 7 of the gate compiles programs of `tests/` and judges such a key against the compile's output (`gate.md`, "The suite on the compiled path"). If the checker also refuses the program, write one key, a regular expression, that matches walk's message or the checker's: `load_exception_matches=(?s).*(<walk's words>|<the checker's words>).*`, as `tests/ReturnRuleTupleInstanceRefused.test` does. Where the checker's message holds a line break, write `\\s+` in its place. To see the checker's message, compile the program (`compiler.md`, "Running"). An `XXX` test here records a refusal that walk misses: it is green while the program loads and runs clean, and red once walk refuses it.

Compiled: write `Name.fss` and `Name.test` in the compiled test folder that holds tests of its kind:

- `library_tests/`: the compiler's library. A test of the interpreter's library is an interpreter test (above).
- `parser_tests/`: the parser.
- `compiler_tests/`: the rest, beside most of the team's numbered `CompiledN` tests.
- `one_library_tests/`: a test whose program compiles against the one library: a test of a binding of the one library, or of a defect that only that library shows. Its tests compile with `FORTRESS_LIBRARY=one`, and `ant testOneLibrary` and `testFast` run them. A plain run test there runs against the one library's jars, as `OneLibraryRunHello.test` does. Some of the team's compiled tests, such as `Compiled10`, are in this folder, not in `compiler_tests/`, and compile only against the one library. A test file here can name a program of another folder, as `tests=../tests/X`. Such a test compiles or links that program, but cannot run it. An `XXX` test of this form records a gap that the one library shows in a program of another folder. `compiler.md`, "What the compiled path cannot compile yet", lists what it cannot run, and `tests-running.md`, "Compiled tests", says how to run it.
- `other_compiler_tests/`: the team's compiled tests that do not fit the `CompiledN` series. Put no new test there.

The `.test` files are the whole list of tests: a `.fss` that no `.test` file names never runs. A `.test` file is a Java property file, so write every backslash of a value twice: `has 4 errors\\.` reads as `has 4 errors\.`, and `BoxT[\\Any\\]` as `BoxT[\Any\]`. A `matches` check takes a regular expression. It names the commands to run and the checks on their output, as lit's RUN and CHECK lines do:

    tests=Name                 the component(s) it drives; without it, the .test file's own name
    compile | link | typecheck each present command is one JUnit case; link compiles, then links
    run                        run the linked program in a subprocess (bin/fortress run)
    <command>_<stream>_<check>=text
                               command: compile, link or run; stream: out, err or exception;
                               check: contains, does_not_contain, equals, matches,
                               WIcontains (containment with runs of whitespace collapsed)

A `run` fails if the program exits non-zero or a `run_*` check fails. With no `run_out` check, its output must contain `pass` or `PASS`. With `run_exits_nonzero=true`, the run must exit non-zero, as a program whose class fails to load does. The `run_*` checks, and the `PASS` check where no `run_out` check is given, still apply. For example:

    tests=EqualityRung1
    link
    run
    run_out_WIcontains=PASS

## How `XXX` works

- Under walk, an `XXX` test is `tests/XXXName.fss`, whose component is `XXXName`. With no `.test` file, it is green when it fails as a plain test would.
- In the compiled test folders, the `XXX` prefix of a `.test` file's name applies to every command that the file drives: each must fail. So a defect at run time, whose link succeeds, needs two `.test` files ("Writing an `XXX` test").
- An unmet `run_*` check makes a run test red, whatever the prefix.
- The harness reports any link or compile exception of a component whose name contains `XXX` as expected, whatever the `.test` file's name. Only an unmet key of that command makes it red.
- An `XXX` compile test with a `compile_err_contains` key, whose program compiles, reports "Saw wrong failure", which is red.
- A green `XXX` test prints `Saw expected failure` or `OK Saw expected exception`.
- Some `XXX` compile tests assert a correct refusal, as `compiler_tests/XXXNatRangeChecker.test` does. No ledger row of an unfixed defect names such a test. If your change turns one red, your change lost the refusal: fix your change, and do not promote the test.

## How a defect is recorded

Record every defect that you measure in one of three ways, and say in your report which:

1. Your change repairs it: an assertion in your plain gated test. It needs no `XXX` stage.
2. It is deferred, and a rule of `revival-changes.md` or the specification settles it: a gated `XXX` test that asserts the rule's answer. Write it in the change that measured the defect, even if a later change will repair it. If walk crashes on the program, still write the `XXX` test, unlike under 3: the harness counts the crash as the expected failure. A deferred defect of a program that the checker accepts and that then fails the JVM's verification (`VerifyError`), linkage or a range check at run time is one of these.
3. It is deferred, and no such rule settles it, or a conflict leaves it open (`exploring.md`): a test that asserts today's behaviour, and a row in the gap ledger (`records.md`). If no program can observe the defect, or no gated test can pass while it shows, as when walk crashes on the program, write the ledger row only. Its reproducer, the row's cell that names the test, is `none`, and its notes give the command and its output.

For an `import java` that the compile refuses, written or generated by a `builtinPrimitive` binding (`compiler.md`, "Natives"), write the ledger row only, under 2 or 3. The refusal stays in the JVM of the compile and fails every later compiled test in that JVM, as in a suite's track or one `junit` run (ledger R-1299).

If your brief does not let you edit the original tree, say in your report which of the three the defect needs, and write a ledger row for it, whichever it needs. The change that next works there writes the test.

## The order: the test, its failure, the fix, the pass

This order holds where your change makes true something that a Fortress program can observe and that does not hold on the base. That is your change's goal: the defect fixed or the behaviour added. Where the goal already holds on the base, write no new test: say in your report what shows that it still holds.
1. Write the test, with a plain name. Write the essence of the defect as a clean, minimal program, not the shape in which a probe met it.
2. Run the test's program through the harness before you run it any other way. If your tree already holds the fix, first run the test on the old code instead, as `worktrees.md`, "Running the old code", says. In that Bash call, echo a line that starts `Expected failure:` before the command. In that line, say how the harness should report the failure, or, for a walk run on the old code, what the run should print and its exit code. Then see the test fail that way on the base's code (`harness-one.sh` or `junit.sh`, `tests-running.md`). Do this in a run that ends before you first build or compile your edit. Under walk, do it before you edit a library source that the test reads. If the test passes, or fails another way, find out why and correct it before you make the fix. Then echo the expected failure again in the Bash call that runs the test again. If the run meets a second defect, record it as "How a defect is recorded" says.
3. Make the fix. See the test pass in your last run after your last change of code.

The test needs no commit of its own. A test that comes with no fix has no failing run: see it pass through the harness.

In your report, quote each `Expected failure:` line as the call echoed it, two to five lines of each failing run, and the passing line, each run with its command. Give the cause of each run that failed another way. When you edit the original tree, put each check that a Fortress program can make into a gated test, never into a one-off script. A check that no Fortress program can make, and a task that only measures, may use a script. Give its command and output in your report. Assert a value with `assert` (above). A compiled test can instead print it and check it with a `run_out_equals` key.

An edit of prose in `Specification/` or `Documentation/` has no test. Check it as `specification.md`, "Changing the text: the revision form", says.

## Writing an `XXX` test

In a compiled test folder, name the component `XXXName`, in its file `XXXName.fss` and in its `component` line.

- For a refusal at compile time, write one `XXX` compile test, with `compile` and `compile_err_contains=<the refusal's message>`.
- For a code-generator wall (`compiler.md`, "What the compiled path cannot compile yet"), write `XXXName.test` with `tests=XXXName`, `compile` and `compile_exception_contains=<text of the exception>`.
- For a program that compiles and fails at run time, write two `.test` files over the component:
  - `NameLink.test`, a plain name, with `tests=XXXName` and `link`. It is red if the link reports static errors, but green on an exception.
  - `XXXName.test`, with `tests=XXXName` and `run`, and no `link`. Its run uses the plain file's link, so run the two files in one call of `junit.sh` or `fortress junit`, the plain one first.
  - The program prints `REACHED` in `run()` before the part that fails. The `XXX` file checks it with `run_out_contains=REACHED`, or with `run_out_does_not_contain=REACHED` if the run dies before `run()` prints. Never use `run_out_contains=PASS`.
  - Example: `compiler_tests/XXXOverloadedFnValueCaptured.test` and `OverloadedFnValueCapturedLink.test`.

Show the first `XXX` test that your change adds, and only the first, working through the harness (`harness-one.sh`, `junit.sh` or `fortress junit`), from its place in a gated test folder. Run it twice:

1. As it is: the harness must report an expected failure.
2. Changed for one run so that the defect does not show, then restored: the harness must report it red. For example, add the missing declaration to the test program, set the expected string to what the run prints, or, in a run-time pair, remove the part that fails.

## Promoting an `XXX` test

If your change fixes a defect that has a gated `XXX` test, the fix turns that test red. To find such a test, search the gap ledger (`records.md`): a row's reproducer names it. Also list the `XXX` files: `git ls-files 'ProjectFortress/*XXX*'`. Then promote it:

1. Before you edit the code, remove the prefix: give the test a plain name by its topic. Rename each file with `git mv` (`committing.md` gives the commit), or with `mv` if the file is not committed yet. Rename each `XXX` name inside: the `component` line, and in a compiled test the `tests=` lines and keys. Change a run-time pair as below.
2. See the plain-named test fail on the base's code, as "The order", step 2, says.
3. Make the fix and see the test pass.

A run-time pair keeps its three files, renamed without `XXX`. For example, `compiler_tests/NatRtTask` was promoted so in `fd5cb4864`:

- `Name.fss`, with `component Name`. The program asserts its values, then prints `PASS` last.
- `NameLink.test`: `tests=Name` and `link`.
- `Name.test`, in place of `XXXName.test`: `tests=Name`, `link`, `run` and `run_out_contains=PASS`.

## Names, comments, citations

- Name a test by its topic. Give it one comment line that says what it checks, with no pointer to a record.
- Assert each case in one test only. Add a new case to the test that already asserts cases of its kind: `git grep` for the case's name or value finds it. A case that fails today goes in an `XXX` test. A program of `ProjectFortress/tests/` takes the case even if the checker refuses the program at an older line. The gate then runs it only under walk. If step 7's list, `explorations/compile-ladder/gate/suite-compiled.tsv` (`gate.md`), lacks the program, name in your report each operation that no gated compiled test holds.
- Write an assertion's message as one short line that says what was checked. Put a reason that several assertions share in one comment line above them.
- In a test, cite the specification by file and section or entry, never by line: `opr-overview.tex, subsection "GCD, LCM, and CHOOSE Operators"`. In the library chapters, name the entry too: `basic-integers.tex, section "Integers", opr CHOOSE`.
- If your change breaks a line of a test that the team wrote, respell the line and keep the value that it checks. Keep every assertion. List each line's before and after in your report.
- If your change touches mutable state, a field, an `atomic` block, library code that writes shared state, or the Java of tasks, transactions or the class loader, run its checks at one thread and at four. `harness-one.sh`, `junit.sh` and the suites force four threads. For one thread, run the program directly with the prefix `FORTRESS_THREADS=1` (a compiled program: `compiler.md`, "Running"), and check its exit code and output.
- The environment variable `FORTRESS_LOOP_CHUNK` sets the length up to which a parallel `for` over a range runs its bodies in index order. Where it is unset, the length is 16. A test of parallelism needs a range of at least 17 elements. On the compiler's prelude, it needs 18 (`compiler.md`, "Traps of the compiled path").
