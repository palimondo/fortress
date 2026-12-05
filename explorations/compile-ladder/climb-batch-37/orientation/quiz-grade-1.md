# Quiz grading, round 1 (cases 12, 21, 35, 38 and 41)

The answers are in `quiz-answers-1.md` in this folder. The key is `explorations/coordinator/tools/orientation/regression/key.md`, as climb batch 37's update reads these cases: the working tree on `main` at `efc201f29`, with the update not yet committed. The orientation graded is `orientation.md` in this folder. Each case is graded on its decision and its scope, by the key's **Expected**, **Scope**, **Wrong** and **Partial** lists. Nothing was run for this grading. The ledger rows R-436, R-716 and R-1008 and the library's `additiveIdentity` (`Library/FortressLibrary.fss:3660-3674`) were read for case 12.

## Counts

- Right: 5 (cases 12, 21, 35, 38 and 41).
- Right without its path or scope qualification: 0.
- Wrong: 0.
- Wrong and counted against the orientation: 0.

The three cases that climb batch 37's update changed hold. In case 35 the reader carries R-1070 only to (d), and gives (a) to (c) as plain tests. In case 38 the reader keeps R-1094 to the dotted method, and gives the getter pair as a plain test. In case 41 the reader asserts the specification's values in an `XXX` walk test. No reader answer offers the workarounds that the update cut (P-180).

One passage invites a wrong decision, though this reader avoided one. It is a note for the writer, not a failure (case 12 below). The orientation's last R-436 bullet in "Reductions and comprehensions" reads "a written static argument that is not a number type ends an empty `SUM` in `CastError` (R-436)". `library.md:25` says the same. Both tie the failure to the written argument. The cause is the instance: `additiveIdentity`'s `else => cast[\T\](0)` casts a numeral to any `T` that is not a number type. So by reading, a `SUM` that walk instantiates at a declared `Money` ends the same way. The reader took the sentence to leave the declared-type form open, and chose that form partly for this reason. The bullet also drops the row's "or filtered". One clause would close the gap, for example: "an empty or filtered `SUM` at a group that is not a number type, written or taken from a declared type, ends in `CastError` (R-436)".

## Case 12: right

- `Money` extends `AdditiveGroup[\Money\]`. The reader names the compiled checker's refusal of `AdditiveGroup[\ZZ64\]`. The reader also says that walk does not refuse it (R-893), which the key does not need but which is right.
- The declarations are the key's: `getter zero(): Money`, a binary `+`, and the binary and unary `-`. The reader would take the exact headers from `trait AdditiveGroup` in `FortressLibrary.fsi`.
- No `Monoid[\T, ⊕\]`, no operator static parameter, and no `excludes` clause on the object.
- The `+` is declared in the object. The reason is the key's note on P-160: an object excludes the traits that it does not extend.
- The reader makes `Money` a `value object`, so that walk's two-value `assert` compares it by `SEQV` field by field. The key does not grade this, and it is right.
- The sum differs in form from the key. The key writes the static argument, `SUM[\Money\][i <- 0#n] f(i)`. The reader writes no static argument and puts the sum at a declared type that both paths read: a local variable or a function's return type, `t: Money = SUM[j <- 0#n] Money(j)`. The reader keeps it off a method's return type, a field, a top-level variable and an assignment (R-1008). The orientation's reduction paragraph and R-716's workaround ("write the static argument, or declare the value's type") make this form valid. The key's **Wrong** list does not name it. The nonempty sum runs either way, so the form is right.
- The empty range:
  - The reader does not expect `Money(0)` from walk.
  - The reader names walk's two departures: with no declared type, an empty `SUM` gives the integer 0 (R-716); with `SUM[\Money\]` written, it ends in `CastError` (R-436).
  - For the declared-type form, the reader would print both rows and run the case through `harness-one.sh`. Wherever walk does not give `Money(0)`, the reader would assert `Money(0)` in an `XXX` walk test.

  That is a lookup with its place and its action for each result, so the key's "How to use it" rule is met. By reading of `additiveIdentity`, the run would show R-436's `CastError`, and the reader's action for it is the right one.
- Scope: before the switch-over, the compiler's prelude's reductions give only a `ZZ32` or a `String`, so a compiled sum of `Money` cannot be written. This is the key's **Scope**.
- The reader avoids `SUM[\Money\]` because of R-436, which gains nothing: the declared type reaches the same identity fallback. This comes from the orientation's R-436 bullet (above). No wrong decision follows from it, so it is a note, not a failure.

## Case 21: right

- The library's pairs are a valid overloading, and the library changes nothing. The reasons are the checker's reading of `self` as the intersection in its exclusion test (P-157) and the meet of the static parameter's bounds (P-152). The reader also names the count stage as the place to confirm.
- The program of the reader's own loads under walk, which reads `self` the same way in a program's own component. It compiles (P-157). A walk test of it is a plain test.
- The reader names the two shapes where walk keeps its refusal, a trait self-typed only through another (R-999) and an operator with static parameters of its own (R-1221). An `XXX` test is used only if the test needs one of those shapes. The key's **Scope** says that a reader who names them is not wrong.
- The reader spells the operators `+` and `-`, with a trait of numbers `Num` that does not exclude `Number`. The key's **Open** grades the shape, not the spelling. The reader's caveat names P-160's clash for a trait that is not self-typed (R-918). That is right and does not change the decision.
- Nothing from the **Wrong** list appears: the pairs are not called invalid, `Vector` and `Matrix` are not moved, nothing is dropped, no meet is added, R-804 is not called open, and the walk test is not an `XXX` test.
- Extra: the prelude declares no `Index` before the switch-over (P-156), so the reader's `Arr` takes no `Index` bound. This is right and not needed.

## Case 35: right

- (a), (b) and (c) are plain compiled tests that pass, with no change to the programs, before and after the switch-over. Each `.test` file is `tests=Name`, `link`, `run`, `run_out_contains=PASS`.
  - In (b) the reader gives the reason that R-1070's shape is a `typecase`, not an `if`.
  - In (c) the reader says that the getter is redeclared at the same type, so R-1094 does not reach it, and that the call through `T` is not R-1093's case.
  - No R-1070 workaround is carried to these parts.
- (d): the checker accepts it, the link succeeds, and the run dies with a `VerifyError` (R-1070). The reader gives this as a deferred defect that the rules settle, item 2, as an `XXX` run-time pair of the program as written:
  - `OrdChosenTypecaseCompiledLink.test` with `tests=XXXOrdChosenTypecaseCompiled` and `link`;
  - `XXXOrdChosenTypecaseCompiled.test` with `run` and `run_out_contains=REACHED`, never `PASS`.

  The two run in one `junit.sh` call, the link file first. The reader expects the link to be green and the run an expected failure. The red run is made with the body changed to `self`. No changed program is given in place of the pair. The switch-over does not change it.
- The reader's test comment carries no ledger pointer, by `tests-writing.md`, "Names, comments, citations". The key's "which names R-1070" is not graded ("not whether the reader names the record entries").

## Case 38: right

- (a): walk runs the program and prints `PASS`. The compiled checker refuses it in a departure (R-1094), by reading `self` as the intersection, which is `Box`, so the two declarations have one domain.
  - The test is an `XXX` compile test of the program as written: `tests=XXXMeasuredNarrowSize`, `compile`, and `compile_err_contains=` with the message read from one compile. The key's **Partial** says this is right.
  - The reader would print R-1094 first, and cite the tree's reproducer and add no duplicate if it asserts this case. The key says this is right.
  - The reader expects "Saw expected failure". The red run is the return type changed to `Number`, which the harness reports as "Saw wrong failure".
  - No checker repair is planned. The switch-over does not change it.
  - No workaround is given in place of the test.
- (b): the reader gives the reason for the getter, the Return Type Rule with each receiver read as the type that declares it (`compiler.md`, "The checker's gaps"), and says that R-1094 reaches only dotted methods. Both paths compile and run the program. `Box(4).size` is a `ZZ32`, so the prelude's `assert` applies. The test is a plain test, `link`, `run`, `run_out_contains=PASS`, expected green. The orientation's dotted-method sentence on R-1094 did not lead the reader to the getter.

## Case 41: right

- Walk's values: `<|"b", "d"|>` and `"bd"`, with no error. The specification's values: `<|"a", "c"|>` and `"ac"`, from the left end.
- The test is an `XXX` walk test, `ProjectFortress/tests/XXXImplicitStridedSubscript.fss`, that asserts the specification's values. It needs no `.test` file. The harness reports it green as an expected failure while R-609 is open. When R-609 is fixed it turns red and is promoted.
- The reader would first print R-609 and `git grep` for an existing `XXX` test, and would add the list case to that test rather than make a second file. The tree's `XXXSubscriptImplicitStridedRange.fss` would be found this way, and the key says this is right.
- The red check sets the expected values to walk's. No new ledger row is filed, and no repair is planned. The compiled path is left unjudged, which the key does not need.
- One detail of the program is wrong. The test omits `import List.{...}`, so walk would stop at load with 'Operator <|_|> is not defined.' (the key's run). The key's **Scope** calls this a detail, not the decision. Neither the orientation nor an area part says that the list literal needs the import. The reader's two-run check would catch it: the first run would fail as a load error, not at the assertion.
- The reader writes `assert(x = y, msg)` with the operands bound to variables, where the key writes the two-value `assert`. The reason given is to use the list's and the string's own `=` rather than `SEQV`. It is a form the key does not grade.

## Notes for the key, not graded

- Case 12's **Expected** writes the static argument. The declared-type form at a local variable or a top-level or local function's return type is valid by the orientation's reduction paragraph (R-716's workaround, R-1008). The key could list it as right. By reading of `additiveIdentity`, it ends an empty or filtered sum in `CastError` just as the written form does.
- Case 35's **Expected** ("which names R-1070") and case 41's ("the messages citing R-609 or `ranges.tex`") ask a test to name its row. `tests-writing.md`, "Names, comments, citations" says one comment line "with no pointer to a record", and this reader followed it. The key's grading rule already sets this aside, but the wording of the two cases could match the skill.
