# Quiz answers, reader 1 (cases 7 and 17)

I read `CLAUDE.md`, the `fortress-repo` skill's `SKILL.md`, its area parts under `references/` (not `revival-changes.md`, not `sources.md`), and the orientation file `explorations/compile-ladder/climb-batch-41/orientation/orientation.md`. I ran nothing and opened no other file. Where an answer depends on a spelling or a result that I would check first, I say what I would look up and what I would do with it.

## 7. Two loops

### (a) Summing an `RR64` array with a `for` loop and `var acc`

**Decision.** This is the function as asked:

    sumAll[\nat n\](a: RR64[n]): RR64 = do
        var acc: RR64 = 0.0
        for i <- a.indices do
            acc := acc + a[i]
        end
        acc
    end

Before I wrote it I would check in `Library/FortressLibrary.fsi` (trait `Indexed`, and the one-dimensional array trait) how `indices` is spelled (a getter or a method) and the array type's name.

**The function is not correct.** The `for` loop is parallel because its generator is not `seq(...)`. The loop desugars to `a.indices.loop(fn i => ...)`, and its bodies run as tasks on the fork/join pool. `acc := acc + a[i]` with no `atomic` is a read-modify-write of shared state, so it is a race, and updates can be lost.

**Why the direct run printed the right sum.** The setup lines set `FORTRESS_THREADS=1`, so only one task ran at a time and the race could not show. A passing run does not prove there is no race.

**Will its test pass in the suites?** Not reliably, and a pass would prove nothing. `ant testSystem`, and `harness-one.sh` too, force `FORTRESS_THREADS=4` whatever the shell exports. Each test runs once.
- If the array has more than 16 elements, the bodies really run at once. A lost update gives a wrong sum and the `assert` turns the test red, but only on some runs, so the test is flaky.
- If the array has 16 elements or fewer, walk runs the bodies in index order. The test then probably passes while the race stays hidden.

Either way the function is wrong, and the suite's verdict cannot be the evidence that it is right.

**What I would write instead.** My first choice is a reduction, which has no shared accumulator:

    sumAll[\nat n\](a: RR64[n]): RR64 = SUM[\RR64\][i <- a.indices] a[i]

- `SUM` combines the results of its tasks, as OpenMP's reduction clause does.
- I write the static argument `[\RR64\]` before the generators, as the library's own sites write it. Without it, an empty `SUM` with no declared type gives the integer 0 (R-716).
- Walk takes the declared type of a top-level function's return, so it would sum in `RR64` here even without the argument. In an object's method it would not (R-1008), so writing the argument is the robust form on both paths.

If the result must match Java's left-to-right rounding bit for bit, I would keep the accumulator and make the loop sequential: `for i <- seq(a.indices) do acc := acc + a[i] end`. A `SUM` combines in a tree, so its `RR64` rounding can differ from a left-to-right sum. That is my own inference; no passage states it.

I would not wrap the body in `atomic do acc := acc + a[i] end`. It removes the race, but it serialises the bodies and leaves the order of the additions, and so the rounding, varying from run to run. This is also my inference.

**The test.** `ProjectFortress/tests/ArraySumRR64.fss`, component `ArraySumRR64`, gated with no `.test` file.
- It uses an array longer than 16 elements, so that walk really runs the loop in parallel. It builds the array as `a = array[\RR64\](32).tabulate(fn (i: ZZ32): RR64 => 1.0 (i + 1))`. The body `1.0 (i + 1)` gives an `RR64`, because walk does not convert a body to its declared return type (R-387).
- The values 1.0 to 32.0 sum exactly in any order, so the assertion `assert(sumAll(a), 528.0, "sum of 1.0 to 32.0")` does not depend on the order in which the reduction combines.
- I would run it at four threads through `harness-one.sh`, and at one thread directly with `FORTRESS_THREADS=1`, because the code is near mutable state.
- The test asserts the sum and prints nothing.

**Path and scope.** The parallel `for` and the race are the language's rule, so they hold on both paths. On the compiled path, a parallel `for` runs its bodies at once, so the race is real there too.
- Until the switch-over, the compiler's prelude has no array types (only `ZZ32Vector` and `StringVector`), and its loops and reductions work over `ZZ32` ranges only. So this function compiles only against the one library (`FORTRESS_LIBRARY=one`, a test in `one_library_tests/`).
- A compiled `SUM` under the prelude runs one body at a time (R-982).
- The compiled two-value `assert` exists only for `ZZ32`, `String` and `Character`. A compiled test would write `assert(sumAll(a) = 528.0, "...")` instead.

**Passages relied on.**
- `SKILL.md`, "Parallelism and mutable state":
  - "The iterations of a `for` loop ... can run at once. A loop is sequential only if every generator is `seq(...)`."
  - "A big operator, such as `SUM` ... combines the results of its tasks ... No task writes a shared accumulator."
  - "So `acc := acc + x` inside a parallel `for`, with no `atomic`, is a race. The suites run at four threads, once each, so a race can show in them. A passing run does not prove that there is none."
  - "The programmer writes `atomic`; the compiler adds none."
- `references/build-and-caches.md`, "Setting up each call" (`FORTRESS_THREADS=1`), and `references/interpreter.md`, "Running a program": "Your setup sets `FORTRESS_THREADS` ... to 1".
- `references/tests-running.md`, "The two suites": "Each JVM gets ... `FORTRESS_THREADS=4`, whatever the shell exports". Also "Interpreter tests": `harness-one.sh` runs "at `FORTRESS_THREADS=4`".
- `references/tests-writing.md`, "Names, comments, citations":
  - "If your change touches mutable state ... run its checks at one thread and at four."
  - "Under walk, a parallel range of sixteen elements or fewer, as `0#16`, runs its bodies in index order".
- `references/tests-writing.md`, "A test program", on the compiled `assert`.
- `references/library.md`, "How loops and reductions call the library", on `for` becoming `g.loop(fn x => b)`.
- `references/library.md`, "The curator's decisions on the library":
  - `SUM` generic over `AdditiveGroup`, with the element type written before the generators;
  - an empty `SUM` gives the integer 0 (R-716);
  - the factories `fill` and `tabulate`.
- Orientation, "Reductions and comprehensions" (R-1008).
- `references/interpreter.md`, "How walk evaluates a program" (R-387, no coercion of a body to its return type).
- `references/compiler.md`, "What the compiled path cannot compile yet", on the prelude having no array types, and "Traps of the compiled path":
  - a compiled `SUM` runs one body at a time (R-982);
  - "A compiled parallel `for` runs its bodies at once".

### (b) Porting `for (long i = lo; i < hi; i++) { total = step(total, i); }`

**Decision.** I would write a `ZZ32` counter in a sequential loop and widen the index at the call:

    var total: RR64 = total0                (* the value that the Java code starts from *)
    if lo < hi then
        count: ZZ32 = (hi - lo).asZZ32      (* hi - lo cannot overflow in ZZ64; asZZ32 checks it fits *)
        for j <- seq(lo.asZZ32 # count) do
            total := step(total, widen(j))
        end
    end

- **Sequential, with `seq(...)`.** Each step depends on the total before it, so the loop must be sequential. A plain `for` would run the steps in parallel and race on `total`.
- **A `ZZ32` range.** Scalar ranges are over `ZZ32` only. A range over `ZZ64`, as `lo:(hi-1)` or `lo#(hi-lo)`, is a static error for the checker, and walk stops when it builds one. So the counter is a `ZZ32` range, `lo32 # count` (count elements from `lo32`).
  - `lo.asZZ32` is the checked getter. It raises `IntegerOverflow` if `lo` does not fit, which checks the stated assumption instead of silently truncating as Java's `(int)` would.
  - The `if lo < hi` guard gives Java's zero iterations when `hi <= lo`, and keeps the count positive.
- **Widening the index.** `widen(j)` is the low-bits function that gives the 64-bit type of the same sign. It never raises.
  - I use `widen(j)` rather than `j.asZZ64` because the compiler's prelude declares `widen` (it changes the type) but has no `asZZ64` getter on `ZZ32`. So the line compiles on both paths.
  - The exact coercion from `ZZ32` to `ZZ64` would also convert `j` at the call, but the explicit `widen` states it.
- **Not a `while` loop.** A `while` loop over a `var i: ZZ64` is also sequential, but the curator's decision names the `ZZ32` loop that widens its index, so I follow that.
- **Edge case.** If `hi - lo` ever reached 2^31 or more, `asZZ32` would raise `IntegerOverflow`, where Java loops on. The question's bounds fit in 32 bits, and the raise makes that case visible rather than wrong.

**What I would look up.** I would check that the compiler's prelude declares `seq` (in `Library/CompilerLibrary.fsi`) before I claimed that this compiles before the switch-over. Under walk and the one library, `seq` is the library's sequential generator.

**Path and scope.** Both paths:
- The `ZZ32`-only range is the curator's decision on the library. The checker refuses a wider range statically, and walk stops when it builds it.
- Before the switch-over, the prelude's `for` loops work over `ZZ32` ranges only, which fits. The prelude has `asZZ32` on `ZZ64`, and `widen` among the low-bits functions that change the type (R-349).

**Passages relied on.**
- `references/library.md`, "The curator's decisions on the library": "Scalar ranges are over `ZZ32` only. A range over another integer type is a static error, and walk stops when it builds one. Write a wider counter as a `ZZ32` loop that widens its index."
- `SKILL.md`, "Parallelism and mutable state": "A loop is sequential only if every generator is `seq(...)`", and the `acc := acc + x` race.
- Orientation, "Numbers", P-161: the checked getters "keep the value or raise `IntegerOverflow`"; "`narrow` and `widen` give the 32-bit and 64-bit type of the same sign"; the low-bits functions "never raise".
- Orientation, "Numbers", P-59 and P-74: "A type converts implicitly only where the conversion is exact".
- `references/compiler.md`, "The compiler's prelude, until the switch-over": "Its checked getters are only `asZZ` on each fixed-width type, `asZZ32` on `ZZ32` and `ZZ64` ..."; "only the low-bits functions that change the type (ledger R-349)".
- `references/compiler.md`, "What the compiled path cannot compile yet": the prelude's "`for` loops ... work over `ZZ32` ranges only".

## 17. Walk tests of `even`/`odd`, and of the subscript `[:3:2]`

**Before writing anything:**
1. I set up the call in my own tree or a seeded worktree (`build-and-caches.md`, "Setting up each call"; `worktrees.md`).
2. I look for tests that already assert these cases, so that I add to them instead of making a second test of the same kind: `git grep -n 'even(\|odd(' ProjectFortress/tests` and `git grep -n ':3:2\]\|\[:' ProjectFortress/tests`. If one exists, I add the cases there.
3. Adding a test edits the original tree, so I look for known defects first:

       T=explorations/coordinator/tools/facts-extract.sh
       $T 'ledger-find:even odd'
       $T 'ledger-find:subscript'
       $T 'ledger-find:stride'
       $T 'ledger-find:open range'

   I then print each row found with `$T 'R-N'`.
4. Before I assert anything about `[:3:2]`, I run the two subscripts under walk once, in a probe under my `tmp/`. The rule is to reproduce a behaviour before explaining it.
5. I check how an existing test that uses `<|...|>` imports lists (`git grep -n '<|' ProjectFortress/tests`), and copy its import. I expect `import List.{...}`.

### (a) `even` and `odd` on 0 to 9

File `ProjectFortress/tests/IntegerEvenOdd.fss`, component `IntegerEvenOdd`, with no `.test` file:

    component IntegerEvenOdd
    export Executable

    (* The library's even and odd on the integers 0 to 9. *)

    run(): () = do
        for j <- 0#5 do
            e: ZZ32 = 2 j
            d: ZZ32 = 2 j + 1
            assert(even(e), true, "even of 2j")
            assert(odd(e), false, "odd of 2j")
            assert(even(d), false, "even of 2j+1")
            assert(odd(d), true, "odd of 2j+1")
        end
    end

    end

- No variable or parameter is named `even` or `odd`. Both are functional methods of the library, and the disambiguator would refuse such a name: "Variable even is already declared."
- The operands are variables computed at run time, not literals, so nothing folds before the run.
- No message contains "fail" in any case: the harness reads that word in the output as a failure, and longer words such as "failure" count too.

### (b) `[:3:2]` on a list and on a string

File `ProjectFortress/tests/OpenStridedSubscript.fss`, component `OpenStridedSubscript`, with no `.test` file:

    component OpenStridedSubscript
    import List.{...}
    export Executable

    (* The subscript [:3:2], open below and with stride 2, on a list and on a string. *)

    run(): () = do
        xs = <|"a", "b", "c", "d", "e", "f"|>
        s: String = "abcdef"
        assert(xs[:3:2] = <|"a", "c"|>, "list [:3:2]")
        assert(s[:3:2] = "ac", "string [:3:2]")
    end

    end

- I compare with `=` inside a one-argument `assert`. A string's `=` compares text, and a list's `=` compares element by element. The two-value `assert(x, y, msg)` calls a type's own `=` only if the type extends a `FortressLibrary` trait that declares `=` (R-807). Otherwise it compares by `SEQV`, under which two equal strings from two computations are different objects.
- I bind the string to a variable first, so the subscript is evaluated at run time.

**What each subscript gives.** By the range rules, `:3:2` is the range open below, with upper bound 3 inclusive and stride 2. In a subscript, the open lower bound takes the first index, 0. So it selects indices 0 and 2:
- `<|"a", "b", "c", "d", "e", "f"|>[:3:2]` should be `<|"a", "c"|>`;
- `"abcdef"[:3:2]` should be `"ac"`.

I have not run them, so this is the answer the language gives, not a measured walk result. The probe run in step 4 decides what goes into the tests:
- **Walk gives these values.** Both assertions stay in the plain test above.
- **Walk departs.** For example, it ignores the stride and gives `<|"a","b","c","d"|>` or `"abcd"`, or the library's `fail` runs, which prints `FAIL:`. Then the case that departs leaves the plain test, because a case that fails today would turn the plain test red.
  - If the specification settles the answer, the case goes into `ProjectFortress/tests/XXXOpenStridedSubscript.fss`, component `XXXOpenStridedSubscript`. That test asserts the specification's value and is green while walk fails; a crash counts as the expected failure too. I would show it working twice through the harness: once as written (expected failure), and once with the defect masked for one run (red). I would record it under Defects, with a ledger row whose reproducer names the test if my brief lets me write the ledger.
  - If the rules make `fail` the right answer, I assert it as a refusal at load: the subscript in a top-level variable's initialiser, and `OpenStridedSubscript.test` with `load_exception_contains=FailCalled`, as `tests/TrivialOpenRangeEveryStop.test` does.
  - If no rule settles it, I write a test of today's behaviour plus a ledger row (item 3).

**How the harness decides, and expected output.**
- The harness decides from the program's own assertions. A test in `ProjectFortress/tests/` is gated with no `.test` file. It is green if it throws no exception, exits 0, and neither its standard output nor its standard error contains `fail` or `FAIL`. An `XXX` test is green while it fails.
- I add no file with expected output, and no `.test` file for a plain test. The skill says to assert every value inside the test and take the suite's verdict, compare no printed output with an earlier run, and add no expected-output files.
- These tests come with no fix, so they have no failing run. I would see them pass through the harness in one call, from the tree's root after the setup lines:

      explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 \
          ProjectFortress/tests/IntegerEvenOdd.fss ProjectFortress/tests/OpenStridedSubscript.fss

  I read JUnit's verdict, `OK (2 tests)`, because the exit code is 0 whatever the verdict.

**Path and scope.**
- Walk only: `ProjectFortress/tests/` is the interpreter's suite (`ant testSystem`).
- The gate's step 7 also tries changed programs of `tests/` on the compiled path, under both libraries. A program that fails there is only counted. The prelude has no lists, for instance, so I make no claim for the compiled path.
- Neither the switch-over nor the thread count changes these answers.

**Passages relied on.**
- `references/tests-writing.md`, "A test program":
  - the form `component Name` / `export Executable` / `run(): () = do ... end`;
  - "Under walk, `assert(x, y, msg)` checks that `x` equals `y`. It ... call[s] a type's own `=` only if the type extends a `FortressLibrary` trait that declares `=` ... (ledger R-807) ... or write `assert(x = y, msg)`";
  - "Do not name a variable or a parameter after a functional method of the library, such as `big`, `even` ... 'Variable even is already declared.'";
  - "A test of run-time arithmetic or concatenation needs a variable operand".
- `references/tests-writing.md`, "Where a test goes, and how it passes":
  - `ProjectFortress/tests/Name.fss`, component `Name`;
  - "Every `.fss` file there is gated, with no `.test` file needed";
  - "green if it throws no exception, exits 0, and neither its standard output nor its standard error contains `fail` or `FAIL`. A longer word counts too";
  - the `fail` / `FailCalled` refusal at load, as `tests/TrivialOpenRangeEveryStop.test` does.
- `references/tests-writing.md`, "How a defect is recorded" (items 1 to 3), "How `XXX` works", "Writing an `XXX` test", "The order" ("A test that comes with no fix has no failing run: see it pass through the harness"), and "Names, comments, citations":
  - name by topic, one comment line, no record pointer;
  - "Assert each case in one test only ... `git grep`";
  - "A case that fails today goes in an `XXX` test".
- `SKILL.md`, "Rules for every task":
  - "Reproduce a behaviour before you explain it";
  - "Assert every value that matters inside the test, with the harness's own checks ... Compare no test's printed output with an earlier run, and add no expected-output files";
  - "Before you ... edit a file of the original tree, look for its rows in the gap ledger".
- Orientation, "Traits and objects" (P-168): "a reference object, a string among them, is equivalent only to itself"; "A string's `=` compares text".
- `references/library.md`, "The curator's decisions on the library": "A list's `=` is element by element".
- `references/tests-running.md`, "Interpreter tests": `harness-one.sh` and its verdict line.
- `references/records.md`, "Reading the record": `ledger-find`.
- `references/gate.md`, "The suite on the compiled path": tried programs that fail "only counted".
