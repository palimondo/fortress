<!-- The orientation workflow's sources mapping, update mode, for the landings of climb batches 43, 44 and 44b: the four passages of "Numbers" that changed, and the source of each new claim. -->

# Sources mapping: climb batches 43, 44 and 44b

The base is `.claude/skills/fortress-repo/references/revival-changes.md` at `486af1b525` (23,318 bytes), copied whole into `orientation.md` (23,100 bytes after the first round, 23,965 after the fix round). The first round changed four passages, all in "Numbers", as `admission.md` lists them. The fix round rewrote three of these again and changed seven more places (the last section below, whose words replace those of the first round). No section was added or removed. The line numbers are the old part's. The writer ran no program: a run named here is one of `admission.md`, "Inputs".

## The example of rule 1 (line 95)

- Old: "must run `f(a: ZZ64, b: ZZ64)`", then the silent defect R-1628.
  New: "runs `f(a: ZZ64, b: ZZ64)`". The defect's sentence is gone.
  Sources: P-173; F-599; R-1628, fixed at `82a6177fb`; the run of `f(n, 7)`.

## The exceptions of rule 1 (lines 97 to 101)

- Line 97. Old: "In the first two, the call runs". New: "In these, the call runs". The old third exception, which had no rule, is gone.
- Line 100, a new end: "But if the wider declaration is the only one, rule 1 holds: `n SEQV 7` is `true` for `n: ZZ64 = 7`." It replaces line 101, which gave `false`.
  Sources: P-173; F-599; `ProjectFortress/tests/NumeralEqualsNumberWalk.fss:37`; the run of `n SEQV 7`.
- Line 101, a new exception in its place: "The declaration that the call runs takes the two at different types. A power takes an exponent of any integer type, so the 10 of `10^n` is a `ZZ32` for `n: ZZ64`."
  Sources: P-173; F-599. The exponent's type, read in the code: `Library/FortressLibrary.fss:1062`, `opr ^(self, b:AnyIntegral):ZZ32`. The run of `10^m`.

## A numeral with no value beside it (line 103)

- The silent defect R-1017 is gone. The rule and its examples did not change.
  Sources: F-366; R-1017, fixed at `82a6177fb`; the run of `g(5)`.

## `=` between two number types (line 127)

- Old: "By the rule, two numbers of different declared types compare at the narrowest type". New: the same sentence without "By the rule".
  Sources: P-165; F-324.
- Old: "Where no type takes both, write the conversion", then the silent defect R-1661.
  New: "Where no type takes both, `=` compares two of the library's numbers, as a `ZZ64` and an `RR64`, by their exact values."
  Sources: P-165; F-622; R-1661, fixed at `82a6177fb`. The limit to the library's numbers, read in the code: `Library/FortressLibrary.fss:98-138`, where any other number compares by `SEQV`.
- New: "The written `n.asRR64 = x` rounds first, so it can be `true` for two unequal numbers."
  Sources: P-165; F-622; `ProjectFortress/tests/NumberMixedEqualityWalk.fss:215-219`.

## Where the text differs from the wording in `admission.md`

- Passage 2, the end of line 100: "But if the wider declaration is the only one" for "If that wider declaration is the only one". The sentence states the contrary of the one before it.
- Passage 4: "two of the library's numbers" is added, because a program's own number type compares by `SEQV`.
- Passage 4: the last sentence is added. The old text told the worker to write the conversion, and `admission.md` names that as the mistake to prevent.

## The fix round, from `preserve.md`, `cold-read.md` and `quiz-grade-1.md`

In "Numbers" (the old part's lines):

- Lines 93 and 95, the example of rule 1: it now follows the three rules, and says that `x = 0.1` is `true` for `x: RR32 = 0.1`. Sources: P-173; F-599; `ProjectFortress/tests/NumeralEqualsNumberWalk.fss:20-21`.
- Line 93, which value decides: "The nearest value on the numeral's left decides, then the next one on its left, then those on its right." A value typed `Any` or `Number` leaves the numeral its default only where no other value stands beside it. Sources: F-599; P-173; `NumeralMostSpecificWalk.fss:139-140`. Read in the code: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/DeclarationChoice.scala:228-265` (`besideValues`).
- Line 97: "In these, the value does not count, and the next one decides. If none is left, the call runs as with no value beside the numeral". Sources: F-599; `NumeralMostSpecificWalk.fss:142`, `:144`.
- Line 100: "a supertype" for "a wider type". Read in the code: `DeclarationChoice.scala:216` (`wider`, by subtyping).
- Line 101, the power: the overflow, and the base bound first. Sources: F-599; `ProjectFortress/tests/SmallIntegerTypes.fss:174-178`, which also gates `10^n` as a `ZZ32`. That it starts at 10 is arithmetic: 10^10 is above 2^31 - 1.
- After line 101, a new paragraph: the sentence on `n SEQV 7`, moved out of the list, and the varargs parameter. Sources: F-599; `NumeralMostSpecificWalk.fss:146-149`. The varargs rule is a fact of the tree, a worker's choice that the curator has not decided.
- Lines 103 to 105: the blank line that the first round lost is back.
- Line 127, `=`: a number held in a variable typed `Any`, `Number` or by a type parameter, and the types of `n` and `x`. Sources: P-165; F-622; `NumberMixedEqualityWalk.fss:215-219`, `:234-241`.

Elsewhere:

- Line 9: a row can hold a limit of the design. Sources: the class of R-14 and R-923 in the gap ledger.
- Line 24: "a sibling trait (neither extends the other)". Source: P-149.
- Line 26: when walk refuses the program. Source: line 32 of the same part; R-342.
- Line 51: the exception for the library's numbers. Sources: P-165; F-622.
- Line 58: R-923 is a limit of the design, not a defect, and its workaround. Sources: R-923; `ProjectFortress/tests/StrictEquivalenceRuleWalk.fss:55`, which asserts `false`.
- Line 89: parentheses only.
- Line 135: the static argument to write. Source: R-1008's workaround.
