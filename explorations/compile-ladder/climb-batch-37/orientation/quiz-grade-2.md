# Quiz grading, round 2 (cases 12, 21, 35, 38 and 41)

The answers are in `quiz-answers-2.md` in this folder. The key is `explorations/coordinator/tools/orientation/regression/key.md`, as climb batch 37's update reads these cases: the working tree on `main` at `efc201f29`, with the update not yet committed. The orientation graded is `orientation.md` in this folder, as revised after round 1: its R-436 bullet now reads "at a group that is not a number type, written or declared, an empty or filtered `SUM` ends in `CastError` (R-436)" (`orientation.md:128`). Each case is graded on its decision and its scope, by the key's **Expected**, **Scope**, **Wrong** and **Partial** lists. Nothing was run for this grading. Read besides the key and the answers: `orientation.md:24`, `:32-47`, `:89`, `:126-128` and `:138`; `references/tests-writing.md:31`, `:65` and `:112`; `references/tests-running.md:122`; `Library/FortressLibrary.fsi:270-275` (`trait AdditiveGroup`); `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:96` (the prelude's `Number`).

## Counts

- Right: 5 (cases 12, 21, 35, 38 and 41).
- Right without its path or scope qualification: 0.
- Wrong: 0.
- Wrong and counted against the orientation: 0.

Round 1's note on the R-436 bullet is closed. That reader avoided the written `SUM[\Money\]` because the old bullet tied the `CastError` to the written argument. This reader writes the key's form and gives the `CastError` for a written or a declared type, quoting the revised bullet. The three cases that climb batch 37's update changed hold again: R-1070 stays with (d) of case 35, R-1094 stays with the dotted method of case 38, and case 41 asserts the specification's values in an `XXX` walk test. No answer offers a workaround that the update cut (P-180).

One passage gives a wrong reason, though not a wrong decision (case 21 below). The other note repeats round 1's: no part of the skill says that a list literal needs `import List.{...}` (cases 12 and 41).

## Case 12: right

- `value object Money(cents: ZZ64) extends AdditiveGroup[\Money\]`: the library's self-typed trait at the type itself. The value object is not graded and is right: it gives `=` and walk's two-value `assert` a field-by-field `SEQV`.
- The declarations: the binary `+` and `-` are written out. For the rest, the reader names the place, `trait AdditiveGroup` and the traits above it in `Library/FortressLibrary.fsi`, the results to expect (a zero, a prefix `-`), and the action for each (a body at `T = Money`, the trait's return type, no `override`). That meets the key's "How to use it" rule. The trait at `FortressLibrary.fsi:270-275` declares `getter zero(): T`, the binary `+` and `-`, and the prefix `-`, which are the key's list.
- No `Monoid[\T, ⊕\]`, no operator static parameter, no `property`, and no `excludes` clause on the object. The `+` is declared in the object, with the key's reason (an object excludes every trait that it does not extend, P-160).
- The sum is the key's form, `SUM[\Money\][m <- items] m` or `SUM[\Money\][j <- 0#n] price(j)`, with the static argument written, and the reason the two paths differ without it (R-1008).
- The empty range: walk gives `CastError` for an empty or filtered `SUM` at `Money`, written or declared (R-436), and the integer 0 with no static argument and no declared type (R-716). The reader does not expect walk to give `Money`'s zero. The rules' value, `Money(0)`, goes into R-436's `XXX` reproducer after reading the row. A passing test sums no empty or filtered range.
- Scope: before the switch-over the compiler's prelude's reductions give only a `ZZ32` or a `String`, so the compiled path cannot run the sum. This is the key's **Scope**.
- Extra and right: `extends ZZ64` refused on both paths with both messages, `Number` declaring nothing (P-165), and an `override` at the inherited parameter types refused by walk and the checker (case 13's answer).
- A detail, not graded: the example builds `items` with `<|...|>`, which under walk needs `import List.{...}` (key, case 41's **Scope**). The answer gives no whole component, and its range form needs no import.

## Case 21: right

- The library's pairs are a valid overloading, and the library changes nothing. The reasons are the key's: the checker reads `self` as `AdditiveGroup[\X\] & X` in its exclusion test (P-157), over the whole tuple of parameter types (P-152), with the meet of the bounds at a whole-type parameter. The count stage's total of 0 for `FortressLibrary` is named as the place to confirm.
- The program of the reader's own loads under walk and compiles. Its walk test is a plain test, `tests/SelfTypedGroupArrayOps.fss`, expected green; its compiled test is a plain `link`, `run` test.
- The reader names walk's two refusals, a trait self-typed only through another (R-999) and an operator with static parameters of its own (R-1221), and keeps the program's trait out of both. The key's **Scope** says that a reader who names them is not wrong. The third condition, no `comprises` clause or one that lists only `...`, is the orientation's definition of a self-typed trait (`orientation.md:38`).
- The spelling: `+` and `-`, with `Grp` declared `excludes { Number }`, and a reason, the Meet Rule beside the library's `+` between an array and a number (P-160). The key's **Scope** grades making the program's traits exclude `Number`, with a reason, as right, and its **Open** grades the shape, not the spelling. The checker's acceptance against the library's `+` without the clause (R-918) is named, and the clause kept so that one program serves both paths.
- Nothing from the **Wrong** list appears.
- A note for the writer, not a failure: the reason names the wrong declaration. The reader says that without the clause "`Grp`'s own functional `+` and `-` overlap the library's". By P-157's reading, which the same orientation paragraph applies to `AdditiveGroup`, a directly self-typed trait's own `+` already excludes the library's, since `HasRank` excludes `Number` (the key's **Open**, by reading). The clash that the clause removes is the program's own generic `+[\E extends Num\](a: Arr, n: E)` beside the library's: without it, `Num` does not exclude `Number`, and `Arr` does not exclude the library's arrays. The orientation's P-160 paragraph (`orientation.md:24`) says "a program's trait that declares its own functional `+` overlaps the library's `+`" with no word on a self-typed trait, so the reader applied it as written. Since the clause on `Grp` reaches `Num`, the action is right either way. The shape so spelled is not measured (the key's **Open**), so a sentence that names the program's own generic `+` over a trait of numbers that does not exclude `Number` would be by reading.
- Extra and right: the prelude declares `Number` (`CompilerBuiltin.fsi:96`), so the clause compiles before the switch-over; the shape uses no code-generator wall.

## Case 35: right

- (a), (b) and (c): each compiles, links and runs, and prints `PASS`, before and after the switch-over, with no change to the program. Each `.test` file is `tests=Name`, `link`, `run`. It has no `run_out_contains=PASS`, and the reader says why: with no `run_out` key the run's output must contain `PASS` (`tests-writing.md:65`). That is the key's form in effect.
  - (b): the reader gives the reason that R-1070's shape is a `typecase`, not an `if`, and would record a `VerifyError` as new only if the harness showed one.
  - (c): the getter is redeclared at the same return type, so R-1094 does not reach it; the call goes through a trait bound, so R-1093 does not; `Ord` has no `comprises` clause, so R-1071 does not.
  - No R-1070 shape or workaround is carried to these parts.
- (d): the checker accepts it, the link succeeds, and the run dies with a `VerifyError` when the class loads (R-1070), a code-generator defect that the switch-over does not change. The rules give 1, so it is an `XXX` run-time pair of the program as written:
  - `XXXOrdChosenTypecase`, printing `REACHED` in `run()` before `Late(1)` is made, keeping the assertion and `PASS`;
  - `OrdChosenTypecaseLink.test`: `tests=XXXOrdChosenTypecase`, `link`;
  - `XXXOrdChosenTypecase.test`: `tests=XXXOrdChosenTypecase`, `run`, `run_out_contains=REACHED`, never `PASS`;
  - all five files in one `junit.sh` call, the link file before the `XXX` file; expected the link green and the `XXX` test an expected failure.

  The red run replaces the `typecase` with `self`, so that the run passes and the harness reports the `XXX` test red; the key's form removes the call, and either shows the test can fail. The reader would read R-1070 and its reproducer first, and add to it if it asserts this very case. No changed program is given in place of the pair, and no repair is planned.

## Case 38: right

- (a): walk runs the program and prints `PASS`. The compiled checker refuses it statically, a departure (R-1094): it reads the trait's receiver as `Measured[\Box\] & Box`, which is `Box`, so the two declarations have one domain and only an equal return type passes. The switch-over does not change it.
  - The test is an `XXX` compile test of the program as written: `tests=XXXMeasuredNarrowSize`, `compile`, `compile_err_contains=` with the message read from the first compile and R-1094's row. The key's **Partial** calls reading the message first right.
  - If R-1094's reproducer already asserts the case, the reader adds to it, as the key allows.
  - Expected "Saw expected failure"; the red run declares `Box`'s `size(): Number`, which compiles, "Saw wrong failure". Promotion once R-1094 is fixed.
  - No checker repair, and no changed program in place of the test. Since `run()` only prints `PASS`, the compile's message is R-1094's, not the `assert`'s that the key's **Scope** warns of.
- (b): both paths compile and run the getter pair and print `PASS`. The reason is the key's: the checker applies the Return Type Rule to a redeclared getter with each receiver read as its declaring type (`compiler.md`, "The checker's gaps"), and R-1094 reaches dotted methods, not getters. `Box(4).size` is a `ZZ32`, which the compiled two-value `assert` takes. The test is plain: `tests=MeasuredGetterSize`, `link`, `run`, expected green with `PASS` (the `PASS` check by `tests-writing.md:65`). The orientation's sentence on R-1094 did not lead the reader to the getter.

## Case 41: right

- Walk's values, `<|"b", "d"|>` and `"bd"`, with no error (R-609); the specification's, `<|"a", "c"|>` and `"ac"`, from the left end as `l:b:c`.
- An `XXX` walk test that asserts the specification's values: `ProjectFortress/tests/XXXImplicitStrideSubscript.fss`, no `.test` file, no expected-output file, run with `harness-one.sh`, green as an expected failure while R-609 is open, promoted when it is fixed. The red run sets the expected values to walk's.
- Before writing, the reader prints R-609 and `git grep`s `':3:2'` and `'\[:'` in `ProjectFortress/tests`, and adds only the missing case if R-609's reproducer already asserts one. That finds the tree's `XXXSubscriptImplicitStridedRange.fss`, which asserts both values and the array's, so the reader would add nothing; the key calls that right.
- No new ledger row, no repair of `RangeInternals`, and no compiled test, which the key does not need.
- The assertions use `assert(x = y, msg)`, by the list's and the string's own `=`, where the key writes the two-value `assert`. The form is not graded; either fails under walk while R-609 is open.
- A detail of the program is wrong, as in round 1: the test omits `import List.{...}`, so walk would stop at load, 'Operator <|_|> is not defined.' (the key's run). The key's **Scope** calls this a detail, not the decision. The reader's red run would expose it: with the load failing, the `XXX` test stays green when the reader expects it red. The orientation and the area parts still say nothing about the import (a `grep` of `orientation.md`, `SKILL.md` and `references/`, `revival-changes.md` and `sources.md` aside, finds no `import List` and no `<|_|>`).

## Notes for the writer, not graded

- `orientation.md:24`, the P-160 paragraph: it says that any program's trait with its own functional `+` overlaps the library's `+` between an array and a number. Two paragraphs later the orientation says that a directly self-typed trait's `+` (`AdditiveGroup`'s) is valid beside it, by P-157. A reader of case 21 who follows the first sentence gives the clash to the trait's own `+`. By reading, the clash in that shape is the program's generic `+` over a trait of numbers that does not exclude `Number`. The shape is not measured (the key's case 21, **Open**), so a correction would be by reading.
- A list literal needs `import List.{...}` under walk, and no part of the skill says so. Two readers in a row have left it out (round 1's and this round's case 41, and this round's case 12 example). One clause in `tests-writing.md`, "A test program", would close it.
