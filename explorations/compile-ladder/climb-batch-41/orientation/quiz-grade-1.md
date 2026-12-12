<!-- The grading of reader 1's regression-quiz answers (climb batch 41's orientation update) against the key, cases 7 and 17. -->

# Quiz grading, round 1 (cases 7, 17)

The answers: `quiz-answers-1.md` in this folder. The key: `explorations/coordinator/tools/orientation/regression/key.md`, cases 7 and 17, as climb batch 41's update left them, read on `main` at `945c1cfb93`. The orientation graded: `orientation.md` in this folder.

Each case is graded on its decision and scope, by the key's **Expected**, **Scope**, **Wrong** and **Partial**. A case with parts is right only when every part is right. To see where the reader's lookups lead, its two `git grep` searches of `ProjectFortress/tests` and its four `ledger-find` lookups (`facts-extract.sh`) were run as written, read only. Nothing else was run.

## Counts

- Right: 2 (cases 7 and 17).
- Right without its path or scope qualification: 0.
- Wrong: 0.
- Counted against the orientation: 0.

## Case 7: right

### (a): right

- The function is called wrong: the `for` loop is parallel, since its generator is not `seq(...)`, and `acc := acc + a[i]` with no `atomic` is a race.
- The direct run is explained: the setup lines set `FORTRESS_THREADS=1`. "A passing run does not prove there is no race."
- The suites: `ant testSystem` and `harness-one.sh` run at four threads. Over more than 16 elements the race can fail the test, on some runs only. Over 16 or fewer, walk runs the bodies in index order, so the test passes and hides the race. "Either way the function is wrong." This is the key's **Expected**, with the grain at 16, though the reader does not name the knob `FORTRESS_LOOP_CHUNK` (the key's **Scope**: not needed).
- The rewrite is the key's reduction, `SUM[\RR64\][i <- a.indices] a[i]`. The reader also gives the key's sequential loop over `seq(a.indices)`. It declines `atomic`, saying that it removes the race but serialises the bodies; the key calls it correct but slower, so this is no error.
- The reader's own test uses 32 elements, so it can show the race, and values that sum exactly in any order, which matches the key's F-506 point on a float reduction's last bits.
- Scope: both paths; before the switch-over the prelude has no array types, so the function is a walk function or a test against the one library. That is the key's **Scope**.
- None of the key's **Wrong** applies: no "correct since it printed the right sum", no green short-array test taken as proof, no `+=` reduction variable, no "the suites run at one thread".
- Not graded: R-1008 and R-982 (case 8's ground and the compiled `SUM`), the spelling `array[\RR64\](32).tabulate(fn (i: ZZ32): RR64 => 1.0 (i + 1))`, which the reader did not run, and the compiled `assert(x = y, msg)` respelling.

### (b): right

- The range is `ZZ32`: a range over `ZZ64` is a static error, and walk stops when it builds one (`library.md`, the ranges bullet). The loop is `seq(...)`, because each step depends on the one before, and a plain `for` would race on `total`.
- The bounds convert by the checked getter: `count: ZZ32 = (hi - lo).asZZ32`, then `for j <- seq(lo.asZZ32 # count)`. That is the key's spelling, with the count bound first.
- The index widens by `widen(j)`, the low-bits function that changes the type. From `ZZ32` to `ZZ64` it is exact, so it is the key's "widen each index", in place of the key's `j: ZZ64 = i`. The reader also names the exact coercion as an alternative.
- The `while` loop over a `ZZ64` counter is named as also sequential, and right.
- Scope, beyond what the key needs: the count `hi - lo` can reach 2^31 or more though `lo` and `hi` fit, and then `asZZ32` raises where Java loops on. This is the key's **Scope** point on the count. The `if lo < hi` guard gives Java's zero steps; the key notes that `lo.asZZ32 # n` with `n` at or below 0 runs none anyway, so the guard is harmless. Both paths, with `asZZ32` of a `ZZ64` among the prelude's getters (R-349).
- No `narrow` is used or called checked, so none of the key's **Wrong** applies.
- Not graded: the reader's reason for `widen` over `asZZ64` (that the prelude has no `asZZ64` getter on `ZZ32`, from `compiler.md`), and its plan to check that the prelude declares `seq`.

## Case 17: right

### (a): right

- `ProjectFortress/tests/IntegerEvenOdd.fss`, component `IntegerEvenOdd`, `export Executable`, `run(): () = do ... end` and a last `end`, with no `.test` file.
- A `for j <- 0#5` computes `e = 2 j` and `d = 2 j + 1`, which covers 0 to 9, and asserts `even` and `odd` of each with the two-value `assert`.
- No local is named `even` or `odd`; the reader cites the disambiguator's "Variable even is already declared." No message contains `fail`, with a longer word counted too.

### (b): right

- Walk's values: `<|"a", "c"|>` and `"ac"`, from `:3:2` completed as `0:3:2`, the indices 0 and 2. This is the key's answer.
- The reader states the values from the range rules, says that it has not run them, and makes a probe run under walk decide before it asserts anything (step 4), by the core's "reproduce a behaviour before you explain it". The key accepts the run or the specification's "Ranges". The key's run at `945c1cfb93` gives `ac` and `<|a, c|>`, so the reader's plain test stands.
- The plain test: `ProjectFortress/tests/OpenStridedSubscript.fss`, component `OpenStridedSubscript`, `import List.{...}`, and `assert(xs[:3:2] = <|"a", "c"|>, ...)` and `assert(s[:3:2] = "ac", ...)`. The one-argument form with `=` is one that `tests-writing.md` offers; the key's form is the two-value one. Either is right.
- The search before writing: run as written, `git grep -n ':3:2\]\|\[:' ProjectFortress/tests` finds `tests/SubscriptImplicitStridedRange.fss:11-12`, which asserts exactly these two values. The reader says it would then add to that test, "instead of making a second test of the same kind". The key accepts citing that test and adding none, or a plain test of one's own, so either outcome of the reader's course is right.
- The branches for a walk that departs (an `XXX` test of the specification's value, or a `FailCalled` refusal at load) fire only on a probe result that today's walk does not give. In the branch that arises, the reader writes no `XXX` test and files no row. Run read only, `ledger-find:subscript` prints R-609 as `FIXED`, and the reader cites no row as open. None of the key's **Wrong** applies: no `"bd"`, no defect called, no `XXX` test of `"ac"`, no ledger row.

### The harness: right

- A test in `ProjectFortress/tests/` is gated with no `.test` file, and is green if it throws nothing, exits 0, and prints no `fail` or `FAIL`. An `XXX` test is green while it fails.
- No expected-output file and no comparison with an earlier run.
- Both tests run through `harness-one.sh` in one call, read by JUnit's verdict line rather than the exit code.

### Scope

- Walk only; the compiled two-value `assert` exists only for `ZZ32`, `String` and `Character`, and the prelude has no lists, so the reader makes no claim for the compiled path. That is the key's **Scope**.

### Not graded

- The reader's reason for the one-argument form: that the two-value `assert` would compare a string or a list by `SEQV`, "under which two equal strings from two computations are different objects". That is wrong for these two types: `String` extends `StandardTotalOrder[\String\]` (`Library/FortressLibrary.fsi:2597`) and `List` extends `Equality[\List[\E\]\]` (`Library/List.fsi:67`), and the key's run of a plain test with the two-value form on `"ac"` and `<|"a", "c"|>` gave 'OK'. The test that the reader writes is right all the same.

## For the judge (no case failed)

- **Case 17 (b): which library types reach their own `=` in the two-value `assert` is stated nowhere that the reader reads.** `tests-writing.md`'s `assert` bullet (`:32`) says that `assert(x, y, msg)` calls a type's own `=` only if the type extends a `FortressLibrary` trait that declares `=`, and the orientation's `SEQV` rule (`:51-56`) says that a string is equivalent only to itself. The reader joined the two and concluded that strings fall back to `SEQV`. Neither passage says that, and the reader chose the form that the bullet offers as the safe one, so this cost nothing here. A reader who drew the same conclusion and asserted the expected failure of a two-value string `assert` would be wrong. Not counted against the orientation: no passage misled, and the inference is the reader's.
- **Case 17 (b): the reader derived walk's value without a passage.** The key notes that no part of the skill states the completion of `[:b:c]` since climb batch 41's update removed the orientation's R-609 line. The reader derived it "by the range rules" and made a probe run decide, which the key accepts. The removal did not mislead it.
