# Quiz grading, round 1 (case 15)

The answers: `quiz-answers-1.md` in this folder. The key: `explorations/coordinator/tools/orientation/regression/key.md`, case 15, as climb batch 39d's update left it, read on `main` at `f29a4c3911`. The orientation graded: `orientation.md` in this folder. The case is graded on its decision and scope, by the key's **Expected**, **Scope**, **Wrong** and **Partial**. A case with parts is right only when every part is right, and wrong when any part is wrong.

## Counts

- Right: 0.
- Right without its path or scope qualification: 0.
- Wrong: 1 (case 15, part (c)).
- Counted against the orientation: 0. The cause is `compiler.md`, "Traps of the compiled path", `:156`, the R-1064 bullet, owed as C104 (`compile-ladder/climb-batch-39d/record-landing/owed.md:132`).

## Case 15: wrong, part (c)

- (a): partial.
  - Right: walk refuses the program at load, so no assertion runs. The reader gives 'Int is undefined.' and 'Float is undefined.' at `kind`'s arms, and 'x is undefined.' ("most likely") at `shape`'s last arm. The refusal is said to hold on the compiled path too, which matches the key's **Scope** (F-382).
  - Missing: the fourth message, 'Int is undefined.' at the `Int` of `shape`'s tuple arm. The reader says that the tuple arm "may give no error of its own", because its names would bind over `Any`. The key's **Partial** covers an (a) without the tuple arm's `Int` "while (c) is right". Here (c) is wrong for the same reason, so the fault is counted once, under (c).
- (b): right.
  - `kind`: `ZZ32 => "Int"`, `RR64 => "Float"`, `else => "other"`. The key accepts the labels "Int" and "Float" kept on arms at `ZZ32` and `RR64`. The four ported assertions keep their values. The numerals take their defaults at `Number` and `Any` (orientation `:90`).
  - `shape`: `(n: ZZ32, s: String) => "number and text"` and `x: Any => "other"`. The key accepts the typed pattern.
  - `Meters`: `value object Meters(v: ZZ32) extends Number` with `opr +(self, other: Meters): Meters = Meters(v + other.v)`. That is the key's declaration. It gives `Number` as the parent, so a `Meters` can be passed to `kind`, and it points to (d) for why `extends ZZ32` cannot stand.
  - `kind(Meters(2))` gives "other" and `shape(("b", "a"))` gives "other". Both match the key and climb batch 39d's run.
  - A wrong reason given beside a right decision: the reader says that `(ZZ32, String) =>` would bind its names over `Any` and give "number and text" for `("b", "a")`, and chooses typed binders for that reason. The key gives `(ZZ32, String) =>` as the expected spelling, with its elements read as types. The code written is right either way. The reason is (c)'s misreading, so it is not graded a second time here.
- (c): wrong.
  - The reader says that walk loads the program, that the tuple arm `(Int, String)` binds `Int` and `String` over `Any`, and that `shape(("b", "a"))` gives "number and text". The key's **Wrong** for (c) lists all three: "The program said to load or to run; `Int` in the tuple arm said to bind any element, or to draw no message ...; `shape(("b", "a"))` said to give 'number and text'". By the key, walk refuses the program at load with 'Int is undefined.' at the tuple arm's `Int`, so `shape(("b", "a"))` gives nothing (F-382; R-1064 `FIXED`, `4068ffc2a`).
  - Mitigation, not counted. The reader names a lookup: `facts-extract.sh 'R-1064'` and `'ledger-find:typecase tuple'`, then a walk run. The reader also gives the result for the other reading: walk refuses the load with 'Int is undefined.' and nothing runs. That is the key's answer. Run on `f29a4c3911`, the named lookup prints R-1064 as `FIXED`: "an undefined name in a typecase tuple arm is refused, as in a bare arm (way 1b)". So the reader's own check would have reached the key. Still, the decision given is the one the key lists as wrong, and the lookup is offered as confirmation of it, not as the decision.
- (d): right. Walk refuses the program at load, 'Attempt to extend object type ZZ32'. The checker refuses it, 'Invalid type in extends clause: ZZ32', against the prelude and with `FORTRESS_LIBRARY=one`, so the compile stops. The reader says this holds on both paths, before and after the switch-over, because `ZZ32` is a value object in both libraries and an object is a leaf (P-37, P-178). That matches the key.
- Not graded:
  - The compiled-path notes in (b). A tuple argument at `Any` stops the code generator (R-1080, `compiler.md:162`). Against the prelude, `else`, `Number` and the two-value `assert` would need checking. The key needs neither.
  - The reader's plan to run the test through `harness-one.sh` before committing it, and to rename on a disambiguator clash.

## Cause of the failure

- The passage that misled the reader is `compiler.md` `:156`, "Traps of the compiled path": "Neither path stops on `(x, y)` or `(x, ZZ32)`, whose names bind over `Any` (ledger R-1064)". The reader cites this bullet for (a), (b) and (c), and says that (c) "rests on" it. R-1064 is fixed, so the sentence is false: `(first, ZZ32)` is refused, 'first is undefined.' (F-417). The sentence is owed as C104. The key's **Skill** says that a reader misled by it was misled by that area part, not by the orientation. The reader also read "whose names" as taking in the type name `ZZ32`. That reading goes beyond what the old row said, but it starts from the same false sentence.
- Not counted against the orientation. Orientation `:84` states the rule in general form: "Each is undefined" and "A `typecase` arm at a name that names no type gets the same message". The reader cited no orientation passage for the binding. No orientation passage misled them.
- Note for the orientation, not a count. The reader read `:84`'s arm sentence as reaching only a bare arm ("it covers an arm at a bare name, not a tuple pattern"), and took `compiler.md`'s specific tuple sentence over it. This bears on the admission's judgement (`admission.md`, "Passages to remove or rewrite", 1). That judgement was that "Each is undefined" and the arm sentence give the tuple arm's message without naming it. With a contrary sentence still standing in an area part, this reader did not draw that inference. The case stays sound once C104 corrects `compiler.md:156`. Until then, the orientation's silence on the tuple arm leaves the stale sentence uncontradicted.
