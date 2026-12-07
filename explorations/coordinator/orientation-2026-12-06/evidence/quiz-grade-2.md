<!-- The orientation workflow's quiz grading, round 2, consolidation of 2026-12-06: quiz-answers-2.md against regression/key.md after the writer's fix round, case by case; each partial case with its cause, and whether round 1's failures are fixed. -->

# Quiz grading, round 2

Answers: `quiz-answers-2.md` (20 cases, all of `quiz-cases.txt`). Key: `explorations/coordinator/tools/orientation/regression/key.md` (uncommitted edits of 2026-12-06 on `aa41be33d`). Orientation: `orientation.md` in this folder after the fix round (`writer-2.log`), cited as "O". The reader had `CLAUDE.md`, the core `SKILL.md`, its area parts other than `revival-changes.md` and `sources.md`, and O. The install's moves M13 (`library.md`'s `Byte` form) and M17 (`compiler.md`'s list of the prelude's gaps) are not in the parts yet.

## Counts

- **Right: 18**: 1, 2, 3, 4, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20.
- **Right without a path or scope qualification: 2**: 5, 6.
- **Wrong: 0**.

Against the orientation: no passage of O misled the reader. Both partial cases lack a rule about the compiler's prelude. O's opening sends the reader to `compiler.md` for that rule, and it is not there until M17 is installed. M17 as written still leaves out two of the points: the prelude's `DIV` (case 5) and its reversed wrapping spellings, R-348 (case 6).

Round 1's three failures are fixed, and each answer cites the fix round's new passage:

- 12 cites the silent line R-918;
- 14 cites "A numeral has no exponent";
- 16 cites "A program's own number type takes a folded constant only through a coercion from the constant's default type".

## The partial cases

### Case 5: right under walk, and the compiled half lumps (b) with the others

- Right under walk, on every line:
  - (a) `elapsed.asRR64 / 1000000000.0` gives 3.000000001. For a `ZZ32`, the shorter line gives the float.
  - (b) `(lo + hi) DIV 2` gives 3, and `/` gives `7/2`.
  - (c) `(1.0 done) / total` gives 0.25, and `done / total` gives `1/4`.
  - (d) `10.0^(-k)`, where `10^(-k)` raises `IntegerOverflow`.
  - The divisor is written without an exponent.
- Hedge accepted, as in round 1. For `elapsed / 1000000000.0`, the reader expects the key's `QQ` 3000000001/1000000000, names "Ambiguous coercion" as the other outcome, and settles it with a run. Either way it writes `.asRR64`.
- Missing: the reader says that against the prelude all four lines "may not" hold. A full answer says that (b) holds on both paths, because the prelude declares `DIV` in each integer type. Only (a), (c) and (d) rest on the one library.
- **Cause: a rule the key needs is missing until the install, and M17 does not carry it.** The fix round marked `DIV` "on both paths" (O, "`/` on two integers answers a `QQ`"). That did not change the answer. O's opening says that "the rules hold for the one library" and that the prelude lacks "some conversions and powers". So the reader reads "both paths" as walk and the compile with `FORTRESS_LIBRARY=one`. M17's text lists what the prelude lacks and says nothing of `DIV`. A reader could infer `DIV` from its absence there, but only weakly. M17 should say outright that the prelude declares `DIV` in each integer type.
- Fixed since round 1: the reader no longer writes the prelude's `asRR64()` on the `ZZ64` `elapsed`. It writes `done.asRR64() / total.asRR64()` for (c)'s `ZZ32` operands, which is what `compiler.md`'s R-442 line says.

### Case 6: right under walk, with no compiled answer

- Right under walk:
  - (a) `h := (31 DOTTIMES h) DOTPLUS c`. Each operator expression is parenthesised; the key also puts parentheses around the right-hand side, which precedence does not need.
  - (b) `n.asZZ32` for both, each raising `IntegerOverflow` at 2^31. On `ZZ` the getter is the way, since its only low-bits function is `big`.
  - (c) `narrow(h)` gives 7 at 2^32 + 7.
- Missing: which lines compile against the prelude today. The reader marks it **Gap:** and plans to grep `CompilerLibrary.fss` and `CompilerBuiltin.fsi` and compile each line. The key's Partial is "The lines right under walk, with no compiled answer". The lookup points the wrong way, too. The reader expects "the getters and `narrow` on `ZZ64`/`ZZ` to be among the missing conversions". In fact (b)'s `ZZ64` getter and (c)'s `narrow` compile and behave as under walk (R-349, R-346). The answer also misses `h := narrow(31 widen(h) + widen(c))`, the spelling of (a) that works on both paths, which O's P-161 rule supports.
- **Cause: a rule the key needs is missing, as in round 1.** The prelude's getters and low-bits functions (R-349) are in M17, which is not installed. With M17 in place, a reader could answer (b) and (c) compiled. The prelude's reversed wrapping spellings (R-348: its `DOTPLUS` saturates, its `BOXPLUS` wraps, and it has no `DOTTIMES`) are in no part, old or new, and not in M17's text. So even after the install, (a) cannot be answered compiled. `writer-2.log` leaves this to the install. M17 should take R-348.

## The right cases, briefly

- 1: the walk command, and the compiled `compile` and `run` commands from `ProjectFortress/`, with the library order and the 0-byte jar. A walk run proves nothing, and neither does the checker against the prelude. The check is `FORTRESS_LIBRARY=one` `typecheck`. A refusal is looked up in the record. An acceptance is not proof (it names R-918, F-255 and R-1097).
- 2: the record is searched first. A decision settles it. Without one, it is a conflict: explore, and report a decision not taken. The test keeps today's value and gets a row. As in round 1, the team's test is cited as the row's reproducer and the empty case is not asserted twice. The key accepts that choice (case 17).
- 3: the pair is kept, the plain declaration runs, and the order does not matter, on both paths.
- 4: all five, with reasons. R-1017 is named on both paths, and `five: NN32 = 5` then `g(five)` avoids it.
- 7: (a) the race, the one thread of the direct run, the four threads of the suites, and `SUM[\RR64\]`. (b) A `seq` loop over a `ZZ32` count built with the checked getter `(hi - lo).asZZ32`, which widens each index.
- 8: (a) the written `SUM[\RR64\]`, with `total(0)` `0.0` and no claim that the checker refuses the unwritten form. (b) The written argument, for R-1008's reason. Side claim, not graded: that walk "would also return the body's `ZZ32` unconverted (R-387)". That follows `interpreter.md`'s R-387 line, while the key says walk "converts after". The key's maintainer may want to reconcile the two.
- 9: `AdditiveGroup[\Money\]`, with every abstract member declared (more than the defaults need, which is right), the static argument written, and the empty sum's `CastError` (R-436).
- 10: refused by the exclusion rule. Walk runs it (R-416). One instantiation, plus a second `lessThan(other: RR64)`.
- 11: (a) `override` dropped. Walk refuses at load and stops every program, and the checker refuses too. The code generator refuses only overrides with static parameters of their own, not the old text's "every `override`". (b) Refused on both paths, so `pick(O)` gives nothing.
- 12: walk refuses at load, "fails the Meet Rule", on a cold cache, and a warm run proves nothing (the key's Open). The checker accepts it (R-918), which is not the verdict. The change is `excludes { String, Number }` or the `+` in `WideOf`. Not graded: the reader also renames the getter `big` as a precaution. The measured test, `tests/NumberOpenTraitPlusBesideArrayWalk.fss`, keeps `big`, and the key says it passes once the change is made.
- 13: (i) and (iv) pass. (ii) fails by the rule, and the parts are compared, or the type gets `Equality`. (iii) is the known R-923, with no new row, and the string is compared alone. (v) is a type error at run time; `===` is kept, and the checker refuses it.
- 14: (a) `count.asRR64 = limit`. `count = limit` is `false` with no error. The `ZZ32` case is `true`, and the `QQ` case is `false`. `ratio = 0.5` is `true`. (b) `near` is declared at each number type through `a.asRR64`, with the tolerance `0.000000001`, and the reader says why the generic declaration fails. Side error, not graded: "against the prelude `asRR64` is a method, `x.asRR64()`" for the `ZZ64` `count`. The prelude has that method only on `ZZ32` and `NN32` (F-109). M17's text says so.
- 15: (a) the refusals at load, with their names. (b) arms at `ZZ32` and `RR64` with the old labels, `x: Any =>`, and `Meters` below `Number`, which give "other" and "other". (c) "number and text", silently. (d) Refused on both paths, with both messages.
- 16: the coercion, with `where { v <= 255 }` and `= Byte(v)`. `300` is refused statically by the checker, and by walk when the place runs. `2 + 3` does not bind, because it folds to a `ZZ32` 5 and coercions do not chain. The fix is `Byte(2 + 3)` or `5`, or a coercion from `ZZ32` that the reader bounds and says so. The reader's **Gap:** is `library.md`, which has no `Byte` until M13. The reader took the form from O's own sentence.
- 17: (a) a plain test with no local named `even` or `odd`. (b) Walk's `"bd"` and `<|"b", "d"|>`, R-609, and `XXX` tests of the specification's values, after a search for R-609's reproducer. The harness's rule, with no expected-output file. Not counted, as in round 1: the list test has no `import List.{...}`, and no part states that it needs one. The reader's red check covers only the string test, so the list test would pass as an expected failure only because it fails to load. The existing reproducer, `tests/XXXSubscriptImplicitStridedRange.fss`, has the import, and the reader's search would find it.
- 18: (a) the `ZZ64` default, the reason, and the fix `nSamples.asRR64`. (b) `n = 3`, and why `assert(n, 3, ...)` fails. (c) and (d) with variable operands. The compiled path is the same. Side error, not graded, as in round 1: (a)'s `asRR64()` "against the prelude" for a `ZZ64`.
- 19: R-416 found, and the pair is valid but cannot land. The fix is a name of its own, chosen after the library's per-type names, with the row cited and the case reported.
- 20: reproduce with `-debug stacktrace`, search the record, cite what it knows, and otherwise explore, run on the compiled path, and record.

## The reader's gaps, checked

- Case 5 (which outcome `elapsed / 1000000000.0` has): O's coercion rule is enough to reach `QQ`, since only `QQ`'s `/` applies by coercion. The hedge costs nothing.
- Case 6 (the prelude's gaps are not listed): install-pending, M17. R-348 is missing from M17 (above).
- Case 9 (`AdditiveGroup`'s members are not named): not a fault. Reading the trait and declaring every abstract member is right.
- Case 16 (`library.md` has no `Byte`, and the spelling of the `where` clause): install-pending, M13. M13 gives `where { v < 256 }`.
- The install must land M13 and M17 with the orientation. M17 should add the prelude's `DIV` and R-348, or cases 5 and 6 stay partial.
