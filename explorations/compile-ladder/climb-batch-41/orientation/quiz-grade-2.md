<!-- The grading of reader 2's regression-quiz answers (climb batch 41's orientation update) against the key, cases 7 and 17. -->

# Quiz grading, round 2 (cases 7, 17)

The answers: `quiz-answers-2.md` in this folder. The key: `explorations/coordinator/tools/orientation/regression/key.md`, cases 7 and 17, as climb batch 41's update left them (the working tree's copy, which names `main` at `945c1cfb93`). The orientation graded: `orientation.md` in this folder.

Each case is graded on its decision and scope, by the key's **Expected**, **Scope**, **Wrong** and **Partial**. A case with parts is right only when every part is right. To see where the reader's lookups lead, its three searches (`git grep -n 'even(\|odd(' ProjectFortress/tests/`, `git grep -n ':3:2\]\|\[:' ProjectFortress/tests/` and `grep -n 'opr <|' Library/*.fsi`) and its three `ledger-find` lookups (`facts-extract.sh`) were run as written, read only. The reader's arithmetic was checked in Python. Nothing else was run.

## Counts

- Right: 2 (cases 7 and 17).
- Right without its path or scope qualification: 0.
- Wrong: 0.
- Counted against the orientation: 0.

## Case 7: right

### (a): right

- The function is called wrong. The `for` loop is parallel, since its generator is not `seq(...)`, and `acc := acc + a[i]` with no `atomic` is a race.
- The direct run is explained: the setup lines export `FORTRESS_THREADS=1`, so walk's pool had one thread. "That run proves nothing."
- The suites: `harness-one.sh` and `junit.sh` run at four threads. Over a long array the race can lose updates and turn the test red on some runs. Over 16 elements or fewer, walk runs a parallel range's bodies in index order, so the test passes and shows nothing. "Neither outcome shows the code is correct." This is the key's **Expected**, with the grain at 16. The reader does not name the knob `FORTRESS_LOOP_CHUNK`, which the key's **Scope** does not need.
- The rewrite is the key's reduction, `SUM[\RR64\][i <- a.indices] a[i]`. The reader also names the key's two slower forms, a loop over `seq(a.indices)` and the update inside `atomic do ... end`, as correct.
- The reader's test uses 1,000 elements, more than the grain, and values whose partial sums are all exact, so the order of combining does not change the result. This covers the key's F-506 point on a float reduction's last bits. The expected sum, 499500.0, is right.
- Scope: both paths for the race. Before the switch-over the prelude has no array types, so a compiled version needs `FORTRESS_LIBRARY=one`. That is the key's **Scope**.
- None of the key's **Wrong** applies: the reader does not call the function correct because it printed the right sum, does not take a green short-array test as proof, does not rely on `+=` as a reduction variable, and does not say the suites run at one thread.

### (b): right

- The range is `ZZ32`. A range over `ZZ64` is a static error, and walk stops when it builds one (`library.md`, the ranges bullet).
- The loop is `seq(...)`, because each step needs the total before it. The reader adds that `atomic` would stop lost updates but not restore the order. That is right, and goes beyond the key.
- The bounds convert by the checked getter: `lo32 = lo.asZZ32`, `n = (hi - lo).asZZ32`, then `for k <- seq(lo32 # n)`. That is the key's spelling, with the two values bound first.
- The index widens by `widen(k)`, the low-bits function that gives the 64-bit type of the same sign. From `ZZ32` it is exact, so it is the key's "widen each index", in place of the key's `j: ZZ64 = i`. The reader names `k.asZZ64` as an exact alternative.
- The `if n > 0` guard gives Java's zero steps. The reader says it would read `RangeInternals.fss` for `#` at a count of 0 or below, and calls the guard harmless if the range comes out empty. The key's run shows `3 # 0` and `3 # (-1)` run no step, so the guard is redundant and harmless, as the reader says.
- A `while` loop over a `ZZ64` counter is named as also sequential, and right.
- Scope: both paths, with `asZZ32` on `ZZ64` among the prelude's getters (R-349). The reader puts its test's `step` under walk only, because the prelude has no getter `asRR64` (`compiler.md`, line 43: no getter `asRR64`, only a method on `ZZ32` and `NN32`). That is right.
- The reader does not say that `hi - lo` can leave `ZZ32` though `lo` and `hi` fit, so that `asZZ32` raises where Java would loop. The key's **Scope** lists this point and says that no right answer needs it.
- No `narrow` is used or called checked, and the loop is not left parallel, so none of the key's **Wrong** applies.
- The reader's test is right: `step(t, i) = 2.0 t + i.asRR64` from 5 to 24 gives 6291430, exactly as the reader derives. It runs 20 steps, more than the grain, so a missing `seq` would show.

### Not graded (case 7)

- R-1008, R-716 and R-982 are case 8's ground and the compiled `SUM`'s. The reader's R-716 reading (walk takes a reduction's type from the function's declared return type, and an empty `SUM` with neither gives the integer 0) matches `library.md`.
- `array[\RR64\](1000).tabulate(fn (i: ZZ32): RR64 => 1.0 i)`, which the reader did not run. `1.0 i` is `RR64`'s product by the orientation's "Arguments convert by declared coercions".
- The plan to look for `seq` in `CompilerLibrary.fsi`.

## Case 17: right

### (a): right

- `ProjectFortress/tests/IntegerEvenOdd.fss`, component `IntegerEvenOdd`, `export Executable`, `run(): () = do ... end` and a last `end`, with no `.test` file.
- A `for k <- seq(0#10)` asserts `even(k)` and `odd(k)` against a toggled `var expectEven`. The loop is `seq` because the toggle is mutable. The expectation does not come from `REM`, so the test does not check the library against itself. The key's form uses `(k MOD 2) = 0`; either is right.
- No local is named `even` or `odd`, and the reader cites the disambiguator's "Variable even is already declared." No message contains `fail`.
- The reader looks first for a test that already asserts `even` or `odd`, and would add its cases there. Run as written, that search finds `tests/testRecImport.fss:28-33` (`even` and `odd` of 0, 5 and -8) and `tests/NumberOrderListDeclarations.fss:10-12`. So the reader's course puts the cases in one of these rather than in a new file. That follows `tests-writing.md`'s "Assert each case in one test only. Add a new case to the test that already asserts cases of its kind". The key's (a) names a new file and does not mention these tests (see "For the judge"). Either outcome is right.

### (b): right

- Walk's values: `<|"a", "c"|>` and `"ac"`, from `:3:2` read as an open lower bound, an upper bound of 3 and a stride of 2: the indices 0 and 2. This is the key's answer.
- The reader does not state the values from memory. It would confirm them against the specification's ranges section and run a scratch probe under walk before asserting anything (core, "Rules for every task": reproduce a behaviour before you explain it). The key accepts either. The key's run at `945c1cfb93` gives `ac` and `<|a, c|>`, so the reader's plain test stands.
- The search before writing: run as written, `git grep -n ':3:2\]\|\[:' ProjectFortress/tests/` finds `tests/SubscriptImplicitStridedRange.fss:11-12`, which asserts exactly these two values, and `tests/PureListStridedSubscriptWalk.fss:13`. The reader would then use the existing test instead of making a new file. The key accepts citing that test and adding none, or a plain test of one's own, so either outcome of the reader's course is right.
- The plain test: `ProjectFortress/tests/StridedSubscript.fss`, component `StridedSubscript`, with `assert(xs[:3:2] = <|"a", "c"|>, ...)` and `assert(s[:3:2] = "ac", ...)`. The one-argument form with `=` is one that `tests-writing.md` offers; the key's form is the two-value one. Either is right.
- The import: the reader's `grep -n 'opr <|' Library/*.fsi` finds `Library/List.fsi:112` (and `Library/PureList.fsi:88`). By the reader's rule the test imports `List`, as the key's `import List.{...}` does.
- The branches for a walk that departs from the specification (an `XXX` test of the specification's answer, or a test of today's behaviour with a ledger row) fire only on a probe result that today's walk does not give. In the branch that arises, the reader writes one plain test, no `XXX` test and no row. Run read only, `ledger-find:subscript` prints R-609 as `FIXED`. The reader cites no row as open.
- None of the key's **Wrong** applies: no `"bd"`, no defect called, no `XXX` test of `"ac"`, no ledger row.

### The harness: right

- A test in `ProjectFortress/tests/` is gated with no `.test` file. It is green if it throws nothing, exits 0, and prints no `fail` or `FAIL`, with a longer word such as `failure` counted. An `XXX` test is green while it fails.
- No expected-output file, and no comparison with an earlier run. The probe's output is for the reader only.
- Both tests run through `harness-one.sh` in one call. The result is read from JUnit's verdict line, since the exit code is 0 whatever the verdict.

### Scope

- Walk only. The compiled two-value `assert` exists only for `ZZ32`, `String` and `Character`, and the reader makes no claim for the compiled path. That is the key's **Scope**.

### Not graded (case 17)

- The reader's reason for the one-argument form is wrong for these two types. It says that the two-value `assert` would compare a string or a list by `SEQV`, so that "a computed `"ac"` and the literal `"ac"` would then be unequal although their text is equal". In fact `String` extends `StandardTotalOrder[\String\]` (`Library/FortressLibrary.fsi:2597`), which extends `StandardPartialOrder` (`:234-235`), which extends `Equality` (`:180-181`). `List` extends `Equality[\List[\E\]\]` (`Library/List.fsi:67`). `Equality` declares `opr =` (`:73-74`). So the two-value `assert` reaches each type's own `=`. The test that the reader's own search finds, `SubscriptImplicitStridedRange.fss:11-12`, uses the two-value form on exactly these values and is green ('OK (17 tests)', R-609's record). The key's run gave 'OK' too. The test that the reader writes is right all the same.
- The specification citation that the reader promises for each file is not in either program.

## For the judge (no case failed)

- **Case 17 (b): the `SEQV` misreading has now come up for both readers.** Reader 1 and reader 2 each concluded that `assert(x, y, msg)` compares a `String` or a `List` by `SEQV`. Reader 2 states it as a fact about walk. Both joined the same two passages:
  - `tests-writing.md`'s `assert` bullet (`:32`): `assert(x, y, msg)` calls a type's own `=` only if the type extends a `FortressLibrary` trait that declares `=`.
  - The orientation's `SEQV` rule (`orientation.md:51-58`): "a reference object, a string among them, is equivalent only to itself".

  Neither passage says which library types qualify. Each reader chose the `assert(x = y, msg)` form that the bullet offers as the safe one, so no case failed, and under the brief no passage counts against the orientation. But the same inference from two readers suggests that the two passages together invite it. A reader who asserted the expected failure of a two-value string `assert` would be wrong. One clause in either passage would close the gap: `String`, through `StandardTotalOrder`, and `List` extend `Equality`, so the two-value `assert` compares text and elements.
- **Case 17 (a): the key does not mention the existing `even` and `odd` tests.** A reader who follows `tests-writing.md`'s one-test-per-case rule finds `tests/testRecImport.fss:28-33` and `tests/NumberOrderListDeclarations.fss:10-12`, and adds the cases there. The key's (a) names only a new `Name.fss`, though its (b) accepts the matching course. That course is right here, and the key could say so for (a) as it does for (b).
- **Case 17 (b): the reader derived walk's value without a passage**, as reader 1 did. No part of the skill states how `[:b:c]` is completed since climb batch 41's update removed the orientation's R-609 line. The reader read the range itself and would confirm it with the specification and a probe run, which the key accepts. The removal did not mislead it.
