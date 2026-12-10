# Quiz grading, round 2 (case 15)

The answers: `quiz-answers-2.md` in this folder. The key: `explorations/coordinator/tools/orientation/regression/key.md`, case 15, as climb batch 39d's update left it, read on `main` at `f29a4c3911`. The orientation graded: `orientation.md` in this folder, as writer 2 left it (its `:84` now has the tuple-arm sentences). The case is graded on its decision and scope, by the key's **Expected**, **Scope**, **Wrong** and **Partial**. A case with parts is right only when every part is right, and wrong when any part is wrong.

## Counts

- Right: 1 (case 15, all four parts).
- Right without its path or scope qualification: 0.
- Wrong: 0.
- Counted against the orientation: 0.

## Case 15: right

- (a): right.
  - Walk refuses the program before `run()` starts, so no assertion runs. The reader names the undefined names: 'Int is undefined.', 'Float is undefined.' and 'x is undefined.', with `x =>` read as a type. For (a) the reader cites orientation `:84`'s tuple-arm sentence, and (c) states the tuple arm's own 'Int is undefined.'. So the tuple arm's `Int` is among the refused names, and the key's **Partial** for (a) does not apply.
  - Scope: the refusal is said to hold on both paths, by the orientation. That matches the key's **Scope** (F-382). The reader does not call the refusal walk's only.
  - Not counted: the reader will not say "whether it lists all three", that is, how many messages walk prints. Climb batch 39d's run gives four, `Int` twice. The key grades the names and the refusal, not the message count.
- (b): right.
  - `kind`: `ZZ32 => "Int"`, `RR64 => "Float"`, `else => "other"`. The key accepts the labels "Int" and "Float" kept on arms at `ZZ32` and `RR64`. The four ported assertions keep their values. The numerals take their defaults at `Number` and `Any`, `ZZ32` for `3` and `RR64` for `1.5` (orientation `:90`).
  - `shape`: `(ZZ32, String) => "number and text"` and `x: Any => "other"`, the key's expected spelling. Unlike reader 1, this reader reads the tuple arm's elements as types.
  - `Meters`: `value object Meters(v: ZZ32) extends Number` with `opr +(self, other: Meters): Meters = Meters(v + other.v)`, the key's declaration. It has `Number` as its parent, so it can be passed to `kind`. "Below `Number`, not below `ZZ32`" cites orientation `:82`, "No type can extend one of the seven", and (d) gives the refusal. So the key's **Partial** for (b) does not apply.
  - `kind(Meters(2))` gives "other" and `shape(("b", "a"))` gives "other". Both match the key and climb batch 39d's run.
- (c): right. Walk still refuses the program at load, 'Int is undefined.' at the tuple arm's `Int`, so no assertion runs and `shape(("b", "a"))` gives nothing. The reader says that the tuple arm does not bind `Int` and does not give "number and text", which rejects each of the key's **Wrong** answers for (c). The repair of the tuple arm, which the key gives after the decision, is in (b).
- (d): right. Walk refuses the program at load, 'Attempt to extend object type ZZ32'. On the compiled path today the checker refuses it, 'Invalid type in extends clause: ZZ32', against the prelude and with `FORTRESS_LIBRARY=one`. This holds on both paths and after the switch-over, because `ZZ32` is a value object in both libraries and an object is a leaf (P-37, P-178; `compiler.md:34`). The reader does not add that no jar is written, which the key does not require.
- Not graded:
  - The compiled-path aside in (b): a tuple argument at `Any` stops the code generator (R-1080, `compiler.md:162`), so bind the tuple first. This matches the area part. The key does not need it.
  - The lookups before writing (`ledger-find:typecase`, R-1418, R-1064), the grep for a library functional method named `kind`, `shape` or `v` (`tests-writing.md:33`), and the run through `harness-one.sh`.
  - The reader's Meet Rule reason for declaring `+` inside the object. The key needs only the declaration, and the reader's is the key's own.

## The stale area part, and the orientation

- The reader saw the conflict that misled reader 1. `compiler.md:156` says "Neither path stops on `(x, y)` or `(x, ZZ32)`, whose names bind over `Any` (ledger R-1064)". Orientation `:84` says "A tuple arm reads each bare name as a type too, so `(first, ZZ32) =>` is refused, 'first is undefined.'" The reader followed the orientation. It would still print R-1064 and R-1418, run a probe under walk, and report the `compiler.md` line under "Rules for the skills". That is the key's answer, so the tuple-arm sentences that writer 2 restored to `:84` did their job here. `compiler.md:156` is still stale, and C104 is still owed (`compile-ladder/climb-batch-39d/record-landing/owed.md`).
- Note for the key, not a count. Case 15's **Skill** says that since climb batch 39d's update the passage "no longer names the tuple arm", and that the case tests the admission's judgement that "Each is undefined" and the arm sentence are enough without it. This orientation names the tuple arm again. Its `:84` also gives the R-1418 sentence on a bare name beside a typed element, which agrees with the key's **Scope**. Against this orientation, then, the case no longer tests that judgement, and the **Skill** line needs updating if the sentences land.
