# Writing a test

**gated test**
: Test that the gate's suites run.

**green**
: Harness's report on a test that JUnit counts as passed.

**red**
: Harness's report on a test that JUnit counts as failed.

**`XXX` test**
: Gated expected failure. The harness reports it green while its program fails, and red when it no longer does. Most assert the answer that the specification gives and that a defect withholds today. Some assert that a wrong program is refused.

**compiled test folder**
: One of the five folders with `.test` files for the compiled path: `compiler_tests/`, `library_tests/`, `parser_tests/`, `one_library_tests/` and `other_compiler_tests/`, all under `ProjectFortress/`.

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
- In the body of an object, its own field can be named bare, as `v`. A getter, a setter, an inherited field and a trait's own field need a receiver, as `self.v`: both paths refuse the bare name (F-638, F-650).
- A superscript is `^` and what follows it, as the exponent in `x^2` or the transpose `^T`. It can follow a dotted access or a subscript: `p.wq^T` is `(p.wq)^T`, and `x[5]^2` is `(x[5])^2`. After a call, parenthesise first, as `(f(x))^T`: `f(x)^T` is a static error.
- Put each arm of a `typecase` on its own line, the first arm and `else` too. On one line, the `typecase` is a syntax error.

      typecase x of
          T => a
          else => b
      end
- A test of run-time arithmetic or concatenation needs a variable operand, not a literal, because an expression of literals alone folds before the run (`revival-changes.md`, "Numbers").

## Where a test goes, and how it passes

A test goes into a folder that the suites run, because only there it is asked again at every gate.

**A new case goes into the file where its like already are** (P-203). There one sees what is tested and what is missing. Where each case has a file of its own, nobody sees that, and the same case is written twice. So when you have your assertion and are about to name a file, look for its family:

- Search for the construct, the operator or the function in the test folders of the path that your case is to ask. For walk, that is `git grep -l -F 'asif' -- ProjectFortress/tests`. For the compiled path, name the compiled test folders in its place, as `ProjectFortress/compiler_tests ProjectFortress/one_library_tests`.
- Look at the tests that the facts and the ledger rows on the subject name (`records.md`, "Reading the record").

Add your case to that file. If a file asks that path the same thing already, do not write it again. Make a new file only if no file holds tests of this kind, and name it for the family, not for your case.

Not every case can join its family's file:

- Walk stops at its first refusal at load, and a run stops at the first exception that nothing catches. So a program holds one such case. The checker goes on after an error, so one compiled test can hold several refusals, if its keys check for each message.
- A case that fails today would turn a plain test red. It goes into an `XXX` test, which holds one defect alone: with two, the repair of one would not turn it red.
- Step 7 of the gate runs the walk tests of its list on the compiled path too, each as a whole (`gate.md`, "The suite on the compiled path"). So a case that runs only under walk turns a listed test red. Put it into a file that is not on that list. The case shows a defect of the compiled path, and is recorded as one ("How a defect is recorded"), but for the one difference that the curator accepts (`SKILL.md`, "How a program runs").

If the name of the file that takes your case does not tell its family, rename that file with `git mv`. `git grep -l -w OLDNAME` finds what else holds the name: the `component` line, the `tests=` key of a `.test` file, a script that lists tests, a ledger row, an entry of FACTS. Change it wherever the text says how things are now, and name in your report the places that your brief does not let you write. A finished report keeps the old name. The list of step 7 follows by itself at the next gate.

### Interpreter tests (walk)

A test is `ProjectFortress/tests/Name.fss`, whose component is `Name`.

- Every `.fss` file there is gated, with no `.test` file needed.
- It is green if it throws no exception, exits 0, and neither its standard output nor its standard error contains `fail` or `FAIL`. A longer word counts too: `failure` fails the test. Only a file whose name contains `QuickCheckTest` is exempt.
- An api that it imports, and the component that implements it, go in `ProjectFortress/test_library/`. In `tests/`, that component would run as a test.
- The harness skips files whose names end in `Syntax.fss`, `DynamicSemantics.fss` or `Satisfiability.fss`, or contain `GenomeUtil`.

### A refusal at load

If walk is to refuse the program when it loads it, put `Name.test` beside `tests/Name.fss`, with `load_exception_contains=<message>`. A plain test is green if walk refuses the program at load as named. A failure while the top-level variables are initialised, or a static error of the parse or of a later phase before the run, such as the disambiguator's, counts as a refusal. An `XXX` test with such a key records a refusal that walk misses: it is green while the program loads and runs clean, and red once walk refuses it.

Walk stops at the first declared name whose overloads break a rule. Within one name, it stops at the pair that its own order finds first. So in a program with several refused pairs, give each pair a name of its own, and match the message for the pair whose name is declared first in the source text.

Step 7 of the gate compiles programs of `tests/` and judges such a key against the compile's output (`gate.md`, "The suite on the compiled path"). If the checker also refuses the program, write one key, a regular expression, that matches walk's message or the checker's: `load_exception_matches=(?s).*(<walk's words>|<the checker's words>).*`, as `tests/ReturnRuleTupleInstanceRefused.test` does. Where the checker's message holds a line break, write `\\s+` in its place. To see the checker's message, compile the program (`compiler.md`, "Running").

The library's `fail` prints `FAIL:`, so a plain test in which it runs is red. Assert such a failure as a refusal at load: raise it in a top-level variable's initialiser, not in a `do` block, with `load_exception_contains=FailCalled`, as `tests/TrivialOpenRangeEveryStop.test` does.

### Compiled tests

A test is `Name.fss` and `Name.test`, in the compiled test folder that holds tests of its kind:

- `library_tests/`: the compiler's library. A test of the interpreter's library is an interpreter test (above).
- `parser_tests/`: the parser.
- `compiler_tests/`: the rest, beside most of the team's numbered `CompiledN` tests.
- `one_library_tests/`: a test whose program compiles against the one library: a test of a binding of the one library, or of a defect that only that library shows. Its tests compile with `FORTRESS_LIBRARY=one`, and `testFast` runs them in its onelibrary track. A plain run test there runs against the one library's jars, as `OneLibraryRunHello.test` does. Some of the team's compiled tests, such as `Compiled10`, are in this folder, not in `compiler_tests/`, and compile only against the one library. A test file here can name a program of another folder, as `tests=../tests/X`. Such a test compiles or links that program, but cannot run it. An `XXX` test of this form records a gap that the one library shows in a program of another folder. `compiler.md`, "What the compiled path cannot compile yet", lists what it cannot run, and `tests-running.md`, "Compiled tests", says how to run it.
- `other_compiler_tests/`: the team's compiled tests that do not fit the `CompiledN` series. No new test goes there.

In these folders, the `.test` files are the whole list of tests: a `.fss` that no `.test` file names never runs. A `.test` file names the commands to run and the checks on their output, as lit's RUN and CHECK lines do. It is a Java property file, so write every backslash of a value twice: `has 4 errors\\.` reads as `has 4 errors\.`, and `BoxT[\\Any\\]` as `BoxT[\Any\]`. A `matches` check takes a regular expression.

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

Under walk, an `XXX` test is `tests/XXXName.fss`, whose component is `XXXName`. It is green when a plain test with the same program would be red: at any exception, any `fail` in the output, and any exit code but 0. No key can name the failure: the `load_` keys mean something else ("A refusal at load").

In the compiled test folders, the harness asks two things: whether the `.test` file's name begins with `XXX`, and whether the name of the component that it drives contains `XXX`.

| | The command succeeds | It reports static errors | It ends in an exception |
|---|---|---|---|
| `compile`, `link` or `typecheck`, `XXX` in both names | red | green | green |
| the same, `XXX` in the file's name only | red | green | red |
| the same, `XXX` in the component's name only | green | red | green |
| `run`, `XXX` in the file's name | red | | green, if the exit code is not 0 |

- The file's name counts for every command that the file drives. So a defect at run time, whose link succeeds, needs two `.test` files ("Writing an `XXX` test").
- A key that is not met makes the test red in every case. An `XXX` compile test with a `compile_err_contains` key, whose program compiles, reports "Saw wrong failure".
- A green `XXX` test prints `Saw expected failure` or `OK Saw expected exception`.

## How a defect is recorded

**A defect that you have seen leaves a test in the suite for good: the program that shows it.** What broke once can break again, also a small fault that you mended in passing. The test asks at every gate, so the defect can't come back unseen.

**Ask first whether the team meant it** (`records.md`, "The gap ledger"). A comment, a commit, or the way the library does it elsewhere can show it. The team's native arrays check no bounds, because the library checks them above. That was once filed as a defect. Five agents read the row, each took its proposed fix as the task, and correct code was changed.

**Then write the program while you have the case before you, see it fail, and mend the defect.** The curator wants defects mended as the work goes on (P-180). A defect that stays for later gets its ledger row now, beside its test. Told only in a report, it is forgotten. By the row, a later worker and the planner find it. The test of a defect that stays is green while the defect is there. On the day on which somebody mends the defect, perhaps without knowing it, that test turns red and says so.

There are three ways to record a defect that a run has shown:

1. Your change repairs it: the program that shows the defect stays, as an assertion in the plain gated test of its family. You saw it fail before the repair ("The order", below). It needs no `XXX` stage and no new row.
2. It is deferred, and a source or a decision settles what is right (`records.md`, "The gap ledger"): a gated `XXX` test that asserts the right answer, and a ledger row whose reproducer is this test. A crash is a failure too, so this works also if walk crashes on the program. A deferred defect of a program that the checker accepts and that then fails the JVM's verification (`VerifyError`), linkage or a range check at run time is one of these.
3. It is deferred, and nothing settles it, or a conflict leaves it open (`exploring.md`): a test that asserts today's behaviour, so that a change is noticed, and a row in the gap ledger, which holds the question (`records.md`).

If no program can observe the defect, or no gated test can pass while it shows, as under 3 when walk crashes on the program, the ledger row stands alone. Its reproducer, the row's cell that names the test, is `none`, and its notes give the command and its output.

Where a brief does not allow an edit of the original tree, the ledger row holds what the test would. The change that next works there writes the test, and your report says which of the three ways the defect needs.

## The order: the test, its failure, the fix, the pass

**Test the defect itself, and not the program in which you met it.** That program was about something else. So ask what the core of the problem is, and write that, as small and clean as you can. Such a test still says something when the first program has long changed.

**A failure proves something only if you wrote it down before you saw it.** A test that fails as foreseen, and then passes, shows that the change did it. So the order is this (P-102):

1. Write the test as a plain one, in the file of its family ("Where a test goes, and how it passes"). If a test of the suite asks for your goal already, take that one.
2. Run it through the harness, by `harness-one.sh` or `junit.sh` (`tests-running.md`), before you run its program in any other way. In that Bash call, echo before the command a line that starts `Expected failure:`. It says how the harness will report the failure, or, for a walk run on the old code, what the run will print and its exit code. A reviewer looks for the line in the call that first ran the test. If the test fails in another way, or passes, find out why before you go on.
3. Make the change. The last run comes after your last edit of code, and passes.

- Step 2 needs the code as it was before the repair. A run shows that only if it ends before you first build or compile the edit that repairs the defect. Under walk it also ends before you make that edit in a library source that the test reads. If your tree already holds the fix, `worktrees.md`, "Running the old code", says how to run the test on the old code.
- The test needs no commit of its own. A test that comes with no fix has no failing run: it only has to pass through the harness.
- If your goal holds already on the base, or no Fortress program can observe it, there is no test to write first. Your report says what shows that the goal is met.

Your report shows the failure that you expected, the failing run and the passing one, with the commit that each ran on, where that code is committed. If a run failed in another way, it gives the cause.

A check that no Fortress program can make, and a task that only measures, may use a script. Assert a value with `assert` (above). A compiled test can instead print it and check it with a `run_out_equals` key.

An edit of prose in `Specification/` or `Documentation/` has no test (P-102). `specification.md`, "Changing the text: the revision form", says how it is checked.

## Writing an `XXX` test

**An `XXX` test fails because of its defect, and because of nothing else.** Green says only that it failed. A slip in your program fails just as well, and then the test stays green for ever, also after the repair. So a compiled test names what it waits for: the message of the refusal, the text of the exception, and that the program came as far as the part that fails. Under walk nothing can name it, so only a run with the defect taken away shows that the test can turn red (below).

In a compiled test folder, name the component `XXXName`, in its file `XXXName.fss` and in its `component` line.

- For a refusal at compile time, write one `XXX` compile test, with `compile` and `compile_err_contains=<the refusal's message>`.
- For a code-generator wall (`compiler.md`, "What the compiled path cannot compile yet"), write `XXXName.test` with `tests=XXXName`, `compile` and `compile_exception_contains=<text of the exception>`.
- For a program that compiles and fails at run time, write a run-time pair, two `.test` files over the component:
  - `NameLink.test`, a plain name, with `tests=XXXName` and `link`. It is red if the link reports static errors, but green on an exception, so look once that the link succeeds.
  - `XXXName.test`, with `tests=XXXName` and `run`, and no `link`. Its run uses the plain file's link, so run the two files in one call of `junit.sh` or `fortress junit`, the plain one first.
  - The program prints `REACHED` in `run()` before the part that fails. The `XXX` file checks it with `run_out_contains=REACHED`, or with `run_out_does_not_contain=REACHED` if the run dies before `run()` prints. Never use `run_out_contains=PASS`. A second key names the failure in the run's error output, as `run_err_contains=NoClassDefFoundError: java/lang/Object` in `compiler_tests/XXXThrowInFunctionResultTuple.test`.
  - Example: `compiler_tests/XXXIntersectionClosureResult.test` and `IntersectionClosureResultLink.test`.

Two runs through the harness (`harness-one.sh`, `junit.sh` or `fortress junit`), from the test's place in a gated test folder, show that an `XXX` test works. The first `XXX` test of your change gets both, since the second shows that your way of writing them is right:

1. As it is: the harness must report an expected failure.
2. Changed for one run so that the defect does not show, then restored: the harness must report it red. For example, add the missing declaration to the test program, set the expected string to what the run prints, or, in a run-time pair, remove the part that fails.

## Promoting an `XXX` test

**A red `XXX` test says that a program which used to fail now runs. Ask first whether it should.** Read the test: its comment, its assertions and its keys show what it holds to be right. If it asserts that a wrong program is refused, as `compiler_tests/XXXNatRangeChecker.test` does, your change has lost the refusal, and to rename the test would hide that. A test that no ledger row names still says in its own text what it holds to be right. If the test waited for your repair, it is your failing test. So look for it before the edit. Give it its plain name first, see it fail under that name, and then make the change. Nothing new has to be written.

If your change fixes a defect that has a gated `XXX` test, the fix turns that test red. To find such a test, list the `XXX` files, `git ls-files 'ProjectFortress/*XXX*'`. Also search the gap ledger (`records.md`): the reproducer of a row names its test. To promote it is to make it a plain test:

- The prefix goes: the test gets a plain name by its topic. Rename each file with `git mv` (`committing.md` gives the commit), or with `mv` if the file is not committed yet. Rename each `XXX` name inside: the `component` line, and in a compiled test the `tests=` lines and keys. Change a run-time pair as below.
- On the base's code, the plain-named test fails.

A run-time pair keeps its three files, renamed without `XXX`. For example, `compiler_tests/NatRtTask` was promoted so in `fd5cb4864`:

- `Name.fss`, with `component Name`. The program asserts its values, then prints `PASS` last.
- `NameLink.test`: `tests=Name` and `link`.
- `Name.test`, in place of `XXXName.test`: `tests=Name`, `link`, `run` and `run_out_contains=PASS`.

## A test of the team's that turns red

**A test of the team's goes on asking what the team wanted to know.** If your change turns one red, your change and their intent differ, so find out first which is right. The line may have to be written differently, where the language is stricter now. What it checks stays: the same value, and every assertion. Your report shows each such line before and after, or nobody notices that a check has grown weaker.

If your change makes a program of step 7's list fail on purpose, your report says why. The gate shows the program red, and whoever judges the gate looks for the reason there.

## What runs in parallel

**What runs in parallel is tried at four threads, and once at one.** That is for a change of what several tasks write or load at once, as a mutable variable, a field, an `atomic` block, library code that writes shared state, or the Java of tasks, transactions or the class loader. At four threads a race can show. At one it can't, but code that waits for a second thread hangs there. So a wrong answer at one thread too is no race. A test that fails only now and then has found something: either it lacks an `atomic`, or the tree has a defect. To run it at one thread only hides that (P-125).

- `harness-one.sh`, `junit.sh` and the suites force four threads. For one thread, run the program directly with the prefix `FORTRESS_THREADS=1` (a compiled program: `compiler.md`, "Running"), and check its exit code and output.
- The environment variable `FORTRESS_LOOP_CHUNK` sets the length up to which a parallel `for` over a range runs its bodies in index order. Where it is unset, the length is 16. So a test of parallelism needs a range of at least 17 elements. A program compiled against the compiler's prelude needs 18, as `0#18`.
- If N tasks of a JUnit test must run at once on a pool of N threads, start one task in the pool. Let that task fork N - 1 of the N, and run the last one itself. If it forks all N, its join can block the thread that the last one needs. `ArrayStoreJUTest` shows the form.

## Names, comments, citations

**A test is read by somebody whose change has just turned it red.** So the name gives the family, one comment line says what is checked, and the message of an assertion is short. A reason that several assertions share stands once, above them. The record's numbers stay out, because they belong to the revival and the test to the language.

A citation of the specification in a test names the file and the section or entry, and no line: `opr-overview.tex, subsection "GCD, LCM, and CHOOSE Operators"`. In the library chapters, name the entry too: `basic-integers.tex, section "Integers", opr CHOOSE`.
