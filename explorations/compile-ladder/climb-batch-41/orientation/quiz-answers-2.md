# Quiz answers, reader 2 (cases 7 and 17)

Read before answering: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, every area part under `references/` except `revival-changes.md` and `sources.md`, and `explorations/compile-ladder/climb-batch-41/orientation/orientation.md` (cited below as "orientation"). I ran nothing and opened no other file. Where an answer depends on something that these files do not give, I say what I would look up or run.

---

## 7. Two loops

### 7(a) Summing an `RR64` array with a `for` loop and `var acc`

**Decision.** The function as the question frames it has a race:

    sumAll(a: Array[\RR64, ZZ32\]): RR64 = do
        var acc: RR64 = 0.0
        for i <- a.indices do        (* parallel by default *)
            acc := acc + a[i]        (* race: no atomic, shared accumulator *)
        end
        acc
    end

It is **not correct**. A `for` loop is parallel unless every generator is `seq(...)`, so its iterations can run at once. Two of them can then read the same `acc` and one update is lost. The direct run printed the right sum because the setup lines export `FORTRESS_THREADS=1`, so walk's pool had one thread and the race could not happen. That run proves nothing.

I write it as a reduction instead, which is how the library avoids a shared accumulator:

    (* Sum of the elements, combined by the reduction; no task writes shared state *)
    sumAll(a: Array[\RR64, ZZ32\]): RR64 = SUM[\RR64\][i <- a.indices] a[i]

- I write the static argument `[\RR64\]`. Without it, walk takes the type from the function's declared return type, and an empty `SUM` with neither gives the integer 0 (R-716). Writing it removes the R-1008 kind of disagreement between walk and the checker over the type that the sum runs at.
- A correct but slower alternative is `for i <- seq(a.indices) do acc := acc + a[i] end`. Wrapping the update in `atomic do ... end` would also be correct, but it serialises every write through the transaction. The reduction is the library's way.
- Lookup: the skill does not give the spelling of the array trait or its index generator. Before I write the code, I would check `Library/FortressLibrary.fsi` for the 1-D array trait (`Array[\E, I\]` with `I extends Index`, P-156) and for its `indices` getter, or else use `0#n` over the size. I would then use what it declares.

**Will its test pass in the suites?** The answer cannot be known in advance, and neither outcome shows the code is correct:

- The suites, `harness-one.sh` and `junit.sh` run every JVM at `FORTRESS_THREADS=4`, once each. With the racy loop, a test over a long array can lose updates and go red at random, so the test is flaky.
- Under walk, a parallel range of 16 elements or fewer runs its bodies in index order. So a test over a short array always passes, even with the race, and proves nothing.
- "A passing run does not prove that there is none."

The test for the reduction version goes in `ProjectFortress/tests/SumRR64Array.fss`, component `SumRR64Array`:

- It uses more than 16 elements, for example `array[\RR64\](1000).tabulate(fn (i: ZZ32): RR64 => 1.0 i)`.
- Its values make every partial sum exact, so the order in which the reduction combines does not change the result.
- It asserts `assert(sumAll(a), 499500.0, "sum of 0 to 999")`.
- It touches mutable state, so I run it at four threads through `harness-one.sh`, and at one thread directly with `FORTRESS_THREADS=1`.

**Path and scope.** The rule holds on both paths. The parallel `for` and the race are language semantics, and a compiled parallel `for` runs its bodies at once.

- Before the switch-over, the compiler's prelude has no array types (only `ZZ32Vector` and `StringVector`), its reductions give only `ZZ32` or `String`, and its `SUM` runs one body at a time (R-982). So a compiled version of this test is possible only with `FORTRESS_LIBRARY=one`, in `one_library_tests/`.
- From the switch-over, the compiled `atomic` also tracks array elements. That does not touch the reduction form.

**Passages relied on.**

- `SKILL.md`, "Parallelism and mutable state": the iterations of a `for` run at once, and a loop is sequential only if every generator is `seq(...)`; a big operator combines its tasks' results and no task writes a shared accumulator; "`acc := acc + x` inside a parallel `for`, with no `atomic`, is a race. The suites run at four threads, once each … A passing run does not prove that there is none."
- `references/build-and-caches.md`, "Setting up each call": `FORTRESS_THREADS=1` in the setup lines. `references/interpreter.md`, "Running a program": the setup sets the pool to 1, and when it is unset the pool has half the CPUs.
- `references/tests-running.md`, "The two suites": each JVM runs at `FORTRESS_THREADS=4`. "One test, or a few": `harness-one.sh` runs at four threads.
- `references/tests-writing.md`, "Names, comments, citations": a parallel range of 16 elements or fewer runs in index order under walk; a change that touches mutable state is checked at one thread and at four.
- `references/library.md`, "The curator's decisions on the library": `SUM` is generic over `AdditiveGroup`, with the element type written before the generators; an empty `SUM` with no static argument and no declared type gives the integer 0 (R-716). Orientation, "Reductions and comprehensions": R-1008.
- `references/compiler.md`, "What the compiled path cannot compile yet": the prelude has no array types and its reductions give `ZZ32` or `String`. "Traps of the compiled path": a compiled parallel `for` runs its bodies at once, and the prelude's `SUM` runs one body at a time (R-982).

### 7(b) Porting `for (long i = lo; i < hi; i++) { total = step(total, i); }`

**Decision.** I write a sequential loop over a `ZZ32` range and widen the index at each step:

    (* Java: for (long i = lo; i < hi; i++) total = step(total, i); *)
    lo32: ZZ32 = lo.asZZ32              (* checked: raises IntegerOverflow if it does not fit *)
    n: ZZ32 = (hi - lo).asZZ32          (* the count; hi - lo is exact in ZZ64 *)
    if n > 0 then                       (* Java runs no iteration when hi <= lo *)
        for k <- seq(lo32 # n) do       (* seq: each step needs the total before it *)
            total := step(total, widen(k))
        end
    end

Here `total` is the program's mutable variable (`var total: RR64 = ...`). Each part of the port does one job:

- **`seq(...)`.** Each step depends on the total before it. Without `seq`, the iterations run at once: they race on `total`, and the steps lose their order. `atomic` would only stop lost updates. It would not restore the order, and `step` depends on that order, so only `seq` is correct.
- **A `ZZ32` range.** Scalar ranges are over `ZZ32` only. Walk stops when it builds a `ZZ64` range such as `lo#(hi-lo)`, and the checker refuses one statically. That is why I convert `lo` and the count with the checked getter `asZZ32`, and widen the index back with `widen(k)` (or `k.asZZ64`, which is also exact) before I pass it to `step`'s `ZZ64` parameter.
- **`lo32 # n`.** This range starts at `lo32` and has `n` elements, so it matches Java's half-open `lo <= i < hi`.
- **The guard.** It keeps the zero-iteration case explicit. Lookup: I would check in `Library/RangeInternals.fss` how `#` treats a count of 0 or below. If an empty range comes out, the guard is redundant but harmless.
- **A `while` loop.** A `while` over a `ZZ64` counter would also be sequential. But the curator's stated form for a wider counter is "a `ZZ32` loop that widens its index", so I write that.

**Test.** I write a walk test, `ProjectFortress/tests/WideCounterSeqLoop.fss`, whose step depends on the order and that runs more than 16 iterations. With 16 or fewer, walk runs a parallel range in index order, so a missing `seq` would go unnoticed.

- `step(t: RR64, i: ZZ64): RR64 = 2.0 t + i.asRR64`, with `lo: ZZ64 = 5` and `hi: ZZ64 = 25`, starting from `total = 0.0`.
- The result is the sum, for i from 5 to 24, of i·2^(24−i). That is 5·(2^20 − 1) + (2^20 − 21) = 6291430, which a `double` holds exactly.
- It asserts `assert(total, 6291430.0, "wide counter loop, order kept")`.
- I run it at four threads through `harness-one.sh`, and at one thread directly.

**Path and scope.**

- Both paths. The `ZZ32`-only range is a decision of the curator on the library: walk stops at run time, and the checker refuses statically.
- The getters `asZZ32` and `asRR64` and the function `widen` are the one library's (P-161). Before the switch-over, the compiler's prelude has `asZZ32` on `ZZ64` and the low-bits functions that change the type, so it has `widen`. It has no getter `asRR64`, so the test's `step` runs under walk only. Its `for` works over `ZZ32` ranges only too.
- Lookup: I would check `Library/CompilerLibrary.fsi` for `seq` before I compile this against the prelude. If it is missing, I would compile with `FORTRESS_LIBRARY=one`.

**Passages relied on.**

- `references/library.md`, "The curator's decisions on the library": "Scalar ranges are over `ZZ32` only. A range over another integer type is a static error, and walk stops when it builds one. Write a wider counter as a `ZZ32` loop that widens its index."
- `SKILL.md`, "Parallelism and mutable state": a loop is sequential only if every generator is `seq(...)`; the race on a shared variable without `atomic`.
- Orientation, "Numbers": the checked getters `asZZ32` and the others raise `IntegerOverflow` (P-161); `widen` gives the 64-bit type of the same sign; a lossy conversion is written out, as `x.asRR64` for a `ZZ64` (P-59, P-74).
- `references/compiler.md`, "The compiler's prelude, until the switch-over": its checked getters, its low-bits functions, and no getter `asRR64`. "What the compiled path cannot compile yet": the prelude's `for` loops work over `ZZ32` ranges only.
- `references/tests-writing.md`, "Names, comments, citations": walk runs a parallel range of 16 or fewer in index order, and mutable state is checked at one thread and at four.

---

## 17. Walk tests of `even`/`odd` and of `[:3:2]`

**Before writing (lookups):**

1. Look for existing cases. "Assert each case in one test only. Add a new case to the test that already asserts cases of its kind." I would run `git grep -n 'even(\|odd(' ProjectFortress/tests/` and `git grep -n ':3:2\]\|\[:' ProjectFortress/tests/`. If a test already asserts `even`/`odd` or strided subscripts, I add these cases to it instead of making a new file.
2. Look for ledger rows, since these tests edit the original tree. I would run `T=explorations/coordinator/tools/facts-extract.sh`, then `$T 'ledger-find:even'`, `$T 'ledger-find:stride'`, `$T 'ledger-find:subscript'`, and read each row that they find.
3. Find where `<|...|>` is declared: `grep -n 'opr <|' Library/*.fsi`. If it is in an api other than `FortressLibrary`, such as `List`, the test imports that api.
4. Find out what walk gives for each subscript before I explain or assert it ("Reproduce a behaviour before you explain it"). I would put a scratch probe, `tmp/probe/SubscriptProbe.fss`, in my tree's `tmp/`. It prints `<|"a", "b", "c", "d", "e", "f"|>[:3:2]` and `"abcdef"[:3:2]`, and I run it with `bin/fortress tmp/probe/SubscriptProbe.fss` after the setup lines. The probe is a measurement and is not committed. Its printed output is only for me to read, never something a test compares.

**What each subscript gives under walk.** None of the files I read states it, and I do not claim it from memory. My reading of the subscript is as follows. `:3:2` is a range with an open lower bound, an upper bound of 3 and a stride of 2. On a 0-based index set it selects indices 0 and 2. So the expected answers are:

- the list: `<|"a", "c"|>`;
- the string: `"ac"`.

Lookup: I would confirm this reading against the specification's section on ranges and on subscripting lists and strings, under `Specification/`. The probe in step 4 then shows whether walk gives it:

- If both give the specification's answer, one plain test asserts both.
- If one departs, the departure is a defect, recorded as `tests-writing.md`, "How a defect is recorded", says:
  - If the specification settles the answer (item 2), the failing case goes in an `XXX` test that asserts the specification's answer, even if walk crashes on it. The passing case stays in the plain test, because each case is asserted in one test only.
  - If no rule settles it (item 3), the test asserts today's behaviour, and the case gets a ledger row.

**The tests.**

(a) `ProjectFortress/tests/IntegerEvenOdd.fss`:

    component IntegerEvenOdd
    export Executable

    (* even and odd on the integers 0 to 9 *)

    run(): () = do
        var expectEven: Boolean = true
        for k <- seq(0#10) do
            assert(even(k), expectEven, "even(k), k from 0 to 9")
            assert(odd(k), NOT expectEven, "odd(k), k from 0 to 9")
            expectEven := NOT expectEven
        end
    end

    end

- `even` and `odd` are functional methods, so I call them `even(k)`, not `k.even`. I name no variable or parameter `even` or `odd`, which the disambiguator would refuse: "Variable even is already declared."
- The operand is the loop variable `k`, a `ZZ32` at run time, not a literal. The expectation comes from a toggle, not from `REM`, so the test does not check the library against itself. The toggle is mutable, so the loop is `seq`.
- No message or output contains "fail".

(b) `ProjectFortress/tests/StridedSubscript.fss` (with the import from lookup 3, if one is needed):

    component StridedSubscript
    export Executable

    (* the subscript [:3:2] on a list and on a string *)

    run(): () = do
        xs = <|"a", "b", "c", "d", "e", "f"|>
        assert(xs[:3:2] = <|"a", "c"|>, "list [:3:2]")
        s: String = "abcdef"
        assert(s[:3:2] = "ac", "string [:3:2]")
    end

    end

- I use `assert(x = y, msg)`, not `assert(x, y, msg)`. The three-argument `assert` calls a type's own `=` only if the type extends a `FortressLibrary` trait that declares `=` (R-807). Otherwise it compares by `SEQV`, and a list or a string is a reference object, equivalent only to itself. A computed `"ac"` and the literal `"ac"` would then be unequal although their text is equal. A string's `=` compares text, and a list's `=` compares element by element, so writing `=` asserts the value that matters.
- In each file, a citation of the specification gives its file and section, never a line.
- If step 4 shows that one case departs, that case moves to `ProjectFortress/tests/XXXStridedSubscript.fss`, component `XXXStridedSubscript`, which asserts the specification's answer. I would then show it working through the harness twice: as it is, which must report an expected failure, and changed for one run so that the defect does not show, which must report red.

**How the harness decides, and expected output.**

- Every `.fss` file in `ProjectFortress/tests/` is gated with no `.test` file. A test is green if it throws no exception, exits 0, and neither its standard output nor its standard error contains `fail` or `FAIL`, longer words such as `failure` included. A failed `assert` makes it red.
- An `XXX` test there is green while it fails as a plain test would.
- I run both files in one call, after the setup lines:

      explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/IntegerEvenOdd.fss ProjectFortress/tests/StridedSubscript.fss

  I read the verdict `OK (2 tests)` or `FAILURES!!!`. The exit code is 0 whatever the verdict. These tests come with no fix, so they have no failing run: I see them pass through the harness.
- **I add no expected-output file.** The result is the harness's pass or fail on the test's own `assert`s, and no test's printed output is compared with an earlier run.

**Path and scope.** These are walk tests, of the interpreter's library, in `ProjectFortress/tests/`. The one library's checker reads `even`, `odd` and subscripts too, but the brief asks only for walk tests, so I make no compiled test. A compiled version against the prelude would not fit these assertions anyway. The prelude declares the two-value `assert` only for `ZZ32`, `String` and `Character`, and the files I read do not say that it declares lists.

**Passages relied on.**

- `references/tests-writing.md`:
  - "A test program": the form; the three-argument `assert` uses `SEQV` unless the type extends a trait that declares `=` (R-807), so write `assert(x = y, msg)`; do not name a variable after `even` and the like.
  - "Where a test goes, and how it passes": file and component names; gated with no `.test` file; the green criteria; `XXX` under walk.
  - "How a defect is recorded", items 2 and 3.
  - "Writing an `XXX` test": show the first one twice.
  - "Names, comments, citations": name by topic, one comment line, one case in one test only, short messages, cite the specification by file and section.
- `SKILL.md`, "Rules for every task": reproduce a behaviour before you explain it; assert with the harness's own checks; "Compare no test's printed output with an earlier run, and add no expected-output files"; look for ledger rows before editing the original tree. "Fortress as a language": a functional method is called `f(x)`, and its name is reserved.
- Orientation, "Traits and objects": where a type declares no `=`, `=` is `SEQV`; a reference object, a string among them, is equivalent only to itself; a string's `=` compares text. `references/library.md`, "The curator's decisions on the library": a list's `=` compares element by element.
- `references/tests-running.md`, "Interpreter tests": the `harness-one.sh` command, the verdict line, and the exit code that is always 0.
- `references/records.md`, "Reading the record": `ledger-find`.
- `references/compiler.md`, "The compiler's prelude, until the switch-over": the two-value `assert` exists only for `ZZ32`, `String` and `Character` (also in `tests-writing.md`, "A test program").
