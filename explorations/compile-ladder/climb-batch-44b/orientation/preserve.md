<!-- The orientation workflow's preservation check, update mode, for the landings of climb batches 43, 44 and 44b (run 1): whether the four rewritten passages of "Numbers" in orientation.md keep the six admitted entries (P-165, P-173, F-324, F-366, F-599, F-622) with their conditions, exceptions and path differences, and say no more than their sources. Five failures: two sentences of rule 1's exceptions that a gated test contradicts, a dropped case of `=`, a lost paragraph break, and a destination that still says the opposite. -->

# Preservation check: climb batches 43, 44 and 44b, run 1

**Inputs.** The new text is `orientation.md` (23,100 bytes). The old part is `.claude/skills/fortress-repo/references/revival-changes.md` (23,318 bytes, at `486af1b525`). A diff shows five changed spots, all in "Numbers": old lines 95, 97, 100-101, 103-104 and 127. Every other line is identical.

I checked them against `admission.md`, `sources-mapping.md`, the six entries, F-131, F-280, F-571, F-597, the rows R-1016, R-1017, R-1277, R-1558, R-1628, R-1661, R-1705, R-1736 and R-1737, `Library/FortressLibrary.fss`, and the gated tests that the entries name. I ran no program: the answers below are assertions of gated tests, or runs that `admission.md` gives.

## Failures

### 1. Rule 1's exceptions: a value that does not count becomes a call without a value

- **Old** (`revival-changes.md:97`): "Rule 1 has exceptions. In the first two, the call runs as with no value beside the numeral (below):". It did not cover a value taken at another type.
- **New** (`orientation.md:97`, `:101`): "Rule 1 has exceptions. In these, the call runs as with no value beside the numeral (below):" and "The declaration that the call runs takes the two at different types."
- **Sources.** They speak of one value, not of the call.
  - P-173: "A value counts as beside a numeral only where the declaration takes both at one type".
  - F-599: "The nearest value on the numeral's left whose type takes it decides, then the next, then those on its right".
  - `admission.md`, first correction: "A value counts only where the declaration takes both at one type."
- **A gated test contradicts the new text**, `ProjectFortress/tests/NumeralMostSpecificWalk.fss`:
  - `:144`, `after(w, z, 7)` for `w: ZZ64` and `z: ZZ32`, with `after(a: ZZ64, n: AnyIntegral, c: ZZ64)` beside `after(a: ZZ64, n: AnyIntegral, c: ZZ32)` (`:74-75`), runs the `ZZ64` declaration: "nor does the nearest of two values, and the next one decides". By the new text, `z` is the value on the left and is taken at another type. So the call runs as with no value, and the 7 takes its default: the `ZZ32` declaration.
  - `:142`, `holds(b8, 300, w)` for `b8: NN8` and `w: ZZ64` (`:68-69`), runs the `ZZ64` declaration, not the default's `ZZ32` one. This is the first bullet, whose lead-in was as wrong before this update.
- **Consequence.** In a call with two values, a worker predicts the default's declaration. He then writes that answer into a test, or "repairs" `DeclarationChoice` or walk's `Numerals.besideValues` to it.
- **Repair.** "Rule 1 has exceptions. In these, the value does not count: the next value decides. If none is left, the call runs as with no value beside the numeral (below):"

### 2. "If the wider declaration is the only one, rule 1 holds" drops the varargs exception

- **Old** (`:101`): "That wider declaration is the only one, as at `n SEQV 7`. ... Both paths take the default". For a varargs parameter of type `Any`, that answer was right, and it still is.
- **New** (`:100`): "But if the wider declaration is the only one, rule 1 holds: `n SEQV 7` is `true` for `n: ZZ64 = 7`." It has no exception.
- **Source.** F-599: "the arguments of a varargs parameter of such a type stand each by itself, as `format`'s, a worker's choice, which the curator has not decided". Gated on both paths, `NumeralMostSpecificWalk.fss:148-149`: for `w: ZZ64`, the 7 of `ofMany(w, 7)` with `ofMany(xs: Any...)` is a "zz32", and so is that of `ofBoth(w, 7)` with `ofBoth(a: Any, xs: Any...)`.
- **Destination.** `admission.md` sends the exception to `library.md` ("Outside the orientation", item 5). `library.md` does not hold it: it never names varargs. No other part of the skill holds it either. The writer reports it as not placed (`writer-1.log`).
- **Consequence.** By the new text, the 7 of `ofMany(w, 7)` is a `ZZ64`. The tree gives a `ZZ32`, and the orientation's `:7` says that a path that departs from a rule here has a defect. So a worker records or repairs a defect where the tree does what a gated test asserts and the curator has decided nothing.
- **Repair.** One sentence after the new one: "But each argument of a varargs parameter of such a type stands by itself, so a numeral there keeps its default." If the exception stays out of the orientation, install the note in `library.md` in the same step.

### 3. `=` on a number held in a variable typed `Any`, `Number` or by a type parameter is in no part of the skill

- **Old** (`:127`): "Where no type takes both, write the conversion", and the silent defect R-1661. Neither named this case.
- **New** (`:126`): "Where no type takes both, `=` compares two of the library's numbers, as a `ZZ64` and an `RR64`, by their exact values." The condition limits the comparison by value to pairs with no common type.
- **Sources.**
  - P-165, the admitted entry: "A number held in a variable typed `Any` or `Number` is not converted, since its static type fixes no conversion, and compares by its value". "Between two of the library's numbers `=` gives one answer on both paths all the same".
  - F-622: "whatever their types and however they are held". "So a generic Euclid's `if b = 0` ends at `ZZ`, `ZZ64` and `ZZ32` compiled."
  - Gated on both paths, `tests/NumberMixedEqualityWalk.fss:237-241`: `anyL = 3` for `anyL: Any` holding a `ZZ64` 3, and `isThree[\T\](a: T) = a = 3` at a `ZZ64`, are `true`.
- **What the skill says instead.**
  - The orientation, `:51-53`: "Where a type declares no `=`, `=` is strict equivalence, `SEQV`", and "values of different types are never equivalent". `Any`, `Number` and a type parameter declare no `=`.
  - The orientation, `:93`: "A value typed `Any` or `Number` has no known type, so the numeral beside it keeps its default." Together, these give `false` for `a = 3`, a `ZZ64` against a `ZZ32`.
  - `interpreter.md:44`: "So `a = 0` is `true` for `a: Any` that holds a zero `NN32`, where the rules' answer is `false` (ledger R-1016)." `owed.md`, C277, owes its repair.
- **`admission.md` left the case out on purpose**: "A worker expects it, and the runs show it." The three passages above teach the opposite, so a worker who has read the skill does not expect it.
- **Consequence.** A worker takes `if b = 0` in a generic body for broken, and writes a conversion or a `typecase`. Or he pins `false` in a test, or records walk's `true` as a departure. The evidence for the second correction in `admission.md` names the same case, a compiled generic Euclid.
- **Repair.** "Where no type takes both, as a `ZZ64` and an `RR64`, or where one is held in a variable typed `Any`, `Number` or by a type parameter, `=` compares two of the library's numbers by their exact values." Correct `interpreter.md:44` in the same installation.

### 4. The blank line before "A coercion takes a numeral at a numeral type" is gone

- **Old** (`:103-105`): the paragraph "But in a call with no value beside it, ...", a blank line, then "**A coercion takes a numeral at a numeral type (P-174):** ...".
- **New** (`:103-104`): the two stand on consecutive lines, so Markdown joins them into one paragraph. `sources-mapping.md` and `admission.md` (passage 3) name no such change.
- **Consequence.** The rule on numeral types loses its place as a paragraph with its own heading sentence, and reads as part of the rule on a call with no value beside the numeral. No word is lost.
- **Repair.** Put the blank line back.

### 5. The destination of the example `x = 0.1` still says the opposite

- **Old** (`:95`): "**Silent defect (R-1628):** both paths run the second, and `x = 0.1` is `false` for `x: RR32 = 0.1`."
- **New** (`:95`): the example is absent. `admission.md`, passage 1, gives its home: "the core has the example".
- **The destination, opened.** `SKILL.md:137`: "`x = 0.1` must be `true` for `x: RR32 = 0.1`, but both paths answer `false` (R-1628)". R-1628 is `FIXED` (`82a6177fb`), and `x = 0.1` is `true` on both paths (F-599).
- **Consequence.** Every worker reads the core first. With the orientation installed alone, he reads there that a numeral beside a value takes the wrong type on both paths, and in the orientation that rule 1 holds. He works around a defect that is gone.
- **Repair.** Not in `orientation.md`. Correct `SKILL.md:137` in the same installation (`owed.md`, C266; `admission.md`, "Outside the orientation", item 1).

## Notes, not failures

- `orientation.md:126`, "The written `n.asRR64 = x` rounds first", gives no types for `n` and `x`. The old sentence had "for `n: ZZ64`". The conversion rounds only from `ZZ64`, `NN64`, `ZZ` and `QQ`: from `ZZ32`, for example, it is exact. "For `n: ZZ64`" would restore the condition.
- `sources-mapping.md` rests `10^n` on a run, and `writer-1.log` says that no gated test was found. There is one: `tests/SmallIntegerTypes.fss:174-178`, which F-599 names (`10^n2`, "100 : ZZ32"; `threeHalves / 10^n2`, "0.015 : RR64").

## Rows checked

Six admitted entries, over the four rewritten passages:

| Entry | Its rule is in | Kept whole |
|---|---|---|
| P-173 | `:97-101` | no: failures 1 and 2. The exponent, `10^n` and `n SEQV 7` are right. |
| P-165 | `:126` | no: failure 3. No `=` between two number types, the narrowest common type, the exact values and the rounding of the written conversion are right. |
| F-599 (ground) | `:95`, `:97-101` | no: failures 1, 2 and 5 |
| F-622 (ground) | `:126` | no: failure 3. The limit to the library's numbers is right (`FortressLibrary.fss:98-138`). |
| F-324 (ground) | `:126` | yes |
| F-366 (ground of a line removed) | `:103` | its rule and both examples, yes; the paragraph's break, no: failure 4 |

The three silent defects' lines that went rest on closed rows: R-1628, R-1017 and R-1661 are `FIXED` at `82a6177fb`, which is in `HEAD`. The new text needs no path difference beyond failure 3's: both paths give the answers of the four passages (F-599, F-622, and the runs in `admission.md`).
