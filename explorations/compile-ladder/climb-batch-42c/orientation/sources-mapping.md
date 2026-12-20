<!-- The orientation workflow's sources mapping, update mode, for climb batch 42c's landing (run 3): what changed in the orientation, and its sources. -->

# Sources mapping: climb batch 42c (run 3)

The base is `.claude/skills/fortress-repo/references/revival-changes.md` at `0f19b4a33a`, copied whole into `orientation.md`. One paragraph changed. No section was added or removed.

## "Numbers", the paragraph "The number types are flat siblings (P-43)" (line 83)

- Old: "Seven are value objects (P-178): `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `RR32` and `RR64`."
  New: "Every built-in number type but `QQ` is a value object (P-178)."
  Sources: F-379; F-571; P-178. Rung I (`e143d45f00`) made `ZZ8`, `ZZ16`, `NN8` and `NN16` value objects, so the count of seven was false. Checked in the code: `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:197`, `:262`, `:330`, `:398` declare the four as `value object`; `Library/FortressLibrary.fsi:396` declares `QQ` as a trait.
- Old: "No type can extend one of the seven."
  New: "No type can extend one of these value objects."
  Sources: as above.

## The fix round, from `cold-read.md`

`preserve.md` and `quiz-grade-1.md` found no failure of the orientation. Each change below answers a point of `cold-read.md`, part 2 or 3.

- Line 3 (2.1): "A POSITIONS entry (P-N) names the curator's decision that sets a rule." A P-N in a sentence about a path's behaviour names the rule that the path carries out.
- Line 32 (2.8): "So test such a refusal with an empty cache". Source: `interpreter.md:123` ("To see such a refusal, run with an empty cache").
- Line 36 (2.1): P-43 and P-97 moved to the rule in the title, out of the sentence on the checker's refusal.
- Line 49 (2.7): "Without the bound, walk runs the code, since it checks no static types, but the checker refuses it." This is the same claim as before, reworded.
- Line 64 (2.9): "with `g(x)` at its own type" for "as written".
- Line 66 (2.15): "with numerals multiplied out". Source: the example `2 3` is `6`, and P-55.
- Line 73 (2.16): "by the checker at the call, by walk at each instance". Source: F-547 ("Walk decides at each instance"; the checker "decides at a call").
- Line 83 (2.12): a pointer to "The Meet Rule reaches the library's operators" for a program's number type that is a trait with its own `+`. Source: the orientation's own `:26-30`.
- Line 93 (2.14): "Elsewhere it is a `ZZ`, not a numeral's default." Source: P-173 ("where it is one of a numeral type's four numbers, converts where it stands, a `ZZ` where nothing fixes a type").
- Line 95 (2.6): "A quotient that is not whole defaults to `QQ`, or to `RR64` with a radix point." Source: P-173 ("defaults ... as a `QQ` for a quotient, or as an `RR64` with a radix point"); F-339 (the fold's result `p.0 / d`).
- Line 111 (2.5): the code is cited in place of F-510: `powerCount32`, `Library/FortressLibrary.fss:861` and `:1003`.
- Line 117 (3.6): "a field and an assignment overflow in the same way" was cut. It follows from the sentence before it.

The four types' names are not placed here. Their home is the core's list, `SKILL.md`, "Numbers are siblings, not a tower" (admission, "Outside the orientation", item 1).
