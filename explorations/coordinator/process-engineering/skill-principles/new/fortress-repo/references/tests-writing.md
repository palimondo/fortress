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
- Under walk, `assert(x, y, msg)` checks that `x` equals `y`. It and `=/=` call a type's own `=` only if the type extends a `FortressLibrary` trait that declares `=`, such as `Equality` (ledger R-807). Otherwise they compare two of the library's numbers by their exact values (`revival-changes.md`, "Numbers"). They compare any other two values by `SEQV` (the same part, "Traits and objects"). An `assert` of two numbers does not check their types. To check a number's type, assert its `ilkName` (`interpreter.md`, "Natives"). If a type `P` has its own `=`, make `P` extend `Equality[\P\]`, or write `assert(x = y, msg)`. The compiler's library declares the two-value `assert` only for `ZZ32`, `String` and `Character`; its `assert(flag, msg)` takes any `Boolean`.
- Do not name a local variable or a parameter after a functional method or a constant of the library, such as `even`, `numerator`, `shift` or `ZZ8_MIN`. Do not name a top-level variable after a functional method either. The disambiguator, the phase that binds names, refuses it: "Variable even is already declared."
- A superscript is `^` and what follows it, as the exponent in `x^2` or the transpose `^T`. It can follow a dotted access or a subscript: `p.wq^T` is `(p.wq)^T`, and `x[5]^2` is `(x[5])^2`. After a call, parenthesise first, as `(f(x))^T`: `f(x)^T` is a static error.
- Put each arm of a `typecase` on its own line, the first arm and `else` too. On one line, the `typecase` is a syntax error.

      typecase x of
          T => a
          else => b
      end
- A test of run-time arithmetic or concatenation needs a variable operand, not a literal, because an expression of literals alone folds before the run (`revival-changes.md`, "Numbers").

## Where a test goes, and how it passes

A test goes into a folder that the suites run, because only there it is asked again at every gate.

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
- `one_library_tests/`: a test whose program compiles against the one library: a test of a binding of the one library, or of a defect that only that library shows. Its tests compile with `FORTRESS_LIBRARY=one`, and `testFast` runs them in its onelibrary track. A plain run test there runs against the one library's jars, as `OneLibraryRunHello.test` does. Some of the team's compiled tests, such as `Compiled10`, are in this folder, not in `compiler_tests/`, and compile only against the one library. A test file here can name a program of another folder, as `tests=../tests/X`. Such a test compiles or links that program, but cannot run it. An `XXX` test of this form records a gap that the one library shows in a program of another folder. `compiler.md`, "What the compiled path cannot compile yet", lists what it cannot run, and `tests-running.md`, "Compiled tests", says how to run it.
- `other_compiler_tests/`: the team's compiled tests that do not fit the `CompiledN` series. No new test goes there.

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
- Some `XXX` compile tests assert a correct refusal, as `compiler_tests/XXXNatRangeChecker.test` does. No ledger row of an unfixed defect names such a test. If a change turns one red, the change lost the refusal. To rename the test would hide that.

## How a defect is recorded

**A defect that you have seen leaves something behind that notices when it is gone.** Told only in a report, it is forgotten, and somebody finds it again. The curator wants defects mended as the work goes on (P-180), so a repair comes first. What stays for later gets its test now, while you have the case before you. On the day on which somebody mends the defect, perhaps without knowing it, the test turns red and says so.

There are three ways to record a defect that a run has shown:

1. Your change repairs it: an assertion in your plain gated test. It needs no `XXX` stage.
2. It is deferred, and a rule of `revival-changes.md` or the specification settles it: a gated `XXX` test that asserts the rule's answer. If walk crashes on the program, the `XXX` test still works, unlike a test under 3: the harness counts the crash as the expected failure. A deferred defect of a program that the checker accepts and that then fails the JVM's verification (`VerifyError`), linkage or a range check at run time is one of these.
3. It is deferred, and no such rule settles it, or a conflict leaves it open (`exploring.md`): a test that asserts today's behaviour, and a row in the gap ledger (`records.md`). If no program can observe the defect, or no gated test can pass while it shows, as when walk crashes on the program, the ledger row stands alone. Its reproducer, the row's cell that names the test, is `none`, and its notes give the command and its output.

Where a brief does not allow an edit of the original tree, a defect gets a ledger row, whichever of the three it needs. The change that next works there writes the test. Your report says which of the three ways the defect needs.

## The order: the test, its failure, the fix, the pass

This order holds where your change makes true something that a Fortress program can observe and that does not hold on the base (P-102). That is your change's goal: the defect fixed or the behaviour added. Where the goal already holds on the base, or where no Fortress program can observe it, no new test is written.

**Test the heart of the defect, and not the program in which you met it.** That program was about something else. So ask what the core of the problem is, and write that, as small and clean as you can. Such a test still says something when the first program has long changed.

- `harness-one.sh` and `junit.sh` (`tests-running.md`) run the test's program through the harness.
- A run shows the base's code only if it ends before you first build or compile your edit. Under walk, it must also come before you edit a library source that the test reads.
- The last run comes after your last edit of code.
- If your tree already holds the fix, `worktrees.md`, "Running the old code", says how to run the test on the old code.
- The expected failure stands in a line that starts `Expected failure:`, echoed in the Bash call that runs the test, before the command. Whoever reviews the change looks for that line in the transcript. The line says how the harness should report the failure, or, for a walk run on the old code, what the run should print and its exit code. A Bash call that runs the test again echoes its line again.

The test needs no commit of its own. A test that comes with no fix has no failing run: it only has to pass through the harness.

Your report shows the failure that you expected, the failing run and the passing one, and the commit that each ran on. If a run failed in another way, it gives the cause.

A check that no Fortress program can make, and a task that only measures, may use a script. Assert a value with `assert` (above). A compiled test can instead print it and check it with a `run_out_equals` key.

An edit of prose in `Specification/` or `Documentation/` has no test (P-102). `specification.md`, "Changing the text: the revision form", says how it is checked.

## Writing an `XXX` test

**An `XXX` test fails because of its defect, and because of nothing else.** Green says only that it failed. A slip in your program fails just as well, and then the test stays green for ever, also after the repair. So the test names what it waits for: the message of the refusal, the text of the exception, or that the program came as far as the part that fails. And with the first `XXX` test of your change, you see once that it can turn red.

In a compiled test folder, name the component `XXXName`, in its file `XXXName.fss` and in its `component` line.

- For a refusal at compile time, write one `XXX` compile test, with `compile` and `compile_err_contains=<the refusal's message>`.
- For a code-generator wall (`compiler.md`, "What the compiled path cannot compile yet"), write `XXXName.test` with `tests=XXXName`, `compile` and `compile_exception_contains=<text of the exception>`.
- For a program that compiles and fails at run time, write two `.test` files over the component:
  - `NameLink.test`, a plain name, with `tests=XXXName` and `link`. It is red if the link reports static errors, but green on an exception.
  - `XXXName.test`, with `tests=XXXName` and `run`, and no `link`. Its run uses the plain file's link, so run the two files in one call of `junit.sh` or `fortress junit`, the plain one first.
  - The program prints `REACHED` in `run()` before the part that fails. The `XXX` file checks it with `run_out_contains=REACHED`, or with `run_out_does_not_contain=REACHED` if the run dies before `run()` prints. Never use `run_out_contains=PASS`.
  - Example: `compiler_tests/XXXOverloadedFnValueCaptured.test` and `OverloadedFnValueCapturedLink.test`.

Two runs through the harness (`harness-one.sh`, `junit.sh` or `fortress junit`), from the test's place in a gated test folder, show that an `XXX` test works:

1. As it is: the harness must report an expected failure.
2. Changed for one run so that the defect does not show, then restored: the harness must report it red. For example, add the missing declaration to the test program, set the expected string to what the run prints, or, in a run-time pair, remove the part that fails.

## Promoting an `XXX` test

**The test that waited for your repair is your failing test.** So look for it before the edit. Give it its plain name first, see it fail under that name, and then make the change. Nothing new has to be written.

If your change fixes a defect that has a gated `XXX` test, the fix turns that test red. To find such a test, search the gap ledger (`records.md`): a row's reproducer names it. Also list the `XXX` files: `git ls-files 'ProjectFortress/*XXX*'`. To promote it is to make it a plain test:

- The prefix goes: the test gets a plain name by its topic. Rename each file with `git mv` (`committing.md` gives the commit), or with `mv` if the file is not committed yet. Rename each `XXX` name inside: the `component` line, and in a compiled test the `tests=` lines and keys. Change a run-time pair as below.
- On the base's code, the plain-named test fails.

A run-time pair keeps its three files, renamed without `XXX`. For example, `compiler_tests/NatRtTask` was promoted so in `fd5cb4864`:

- `Name.fss`, with `component Name`. The program asserts its values, then prints `PASS` last.
- `NameLink.test`: `tests=Name` and `link`.
- `Name.test`, in place of `XXXName.test`: `tests=Name`, `link`, `run` and `run_out_contains=PASS`.

## Names, comments, citations

**A test is read by somebody whose change has just turned it red.** So the name gives the topic, one comment line says what is checked, and the message of an assertion is short. A reason that several of them share stands once, above them. The record's numbers stay out, because they belong to the revival and the test to the language. A new case goes beside its like, so that it can be found and changed in one place.

**A test of the team's goes on asking what the team wanted to know.** If your change breaks a line of it, the line may have to be written differently, since the language is stricter now. What it checks stays: the same value, and every assertion. Your report shows each such line before and after, or nobody notices that a check has grown weaker.

**What runs in parallel is tried at four threads, and once at one.** That is for a change of what several tasks write or load at once, as a mutable variable, an `atomic` block, or the Java of transactions or the class loader. At four threads a race can show. At one it can't, so if the answer is wrong there too, it is no race. A test that fails only now and then has found something: either it lacks an `atomic`, or the tree has a defect. To run it at one thread only hides that (P-125).

- `git grep` for a case's name or value finds the test that already asserts cases of its kind. A case that fails today goes in an `XXX` test, since it would turn a plain test red.
- The list of the gate's step 7 (`gate.md`) names the walk tests that the gate also runs on the compiled path, and that pass there. If a new case runs only under walk, nothing asks the compiled path, so your report says so.
- A citation of the specification in a test names the file and the section or entry, and no line: `opr-overview.tex, subsection "GCD, LCM, and CHOOSE Operators"`. In the library chapters, name the entry too: `basic-integers.tex, section "Integers", opr CHOOSE`.
- `harness-one.sh`, `junit.sh` and the suites force four threads. For one thread, run the program directly with the prefix `FORTRESS_THREADS=1` (a compiled program: `compiler.md`, "Running"), and check its exit code and output.
- The environment variable `FORTRESS_LOOP_CHUNK` sets the length up to which a parallel `for` over a range runs its bodies in index order. Where it is unset, the length is 16. A test of parallelism needs a range of at least 17 elements. On the compiler's prelude, it needs 18 (`compiler.md`, "Traps of the compiled path").
