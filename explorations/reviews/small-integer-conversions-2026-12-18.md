<!-- The judgement on how a program converts into and out of the 8- and 16-bit integer types (the specified-types inventory's Q-A), by a Fable 5 reader on the material in its evidence folder, with the coordinator's check; for the curator's yes. -->

# Conversions on the 8- and 16-bit integer types

Asked by the curator at about 01:3x UTC on 2026-12-18: a Fable 5 reader, reading only, judges the question from the material that Sonnet scouts had dug up (`small-integer-conversions-2026-12-18/evidence/package.md`), by his recorded positions and decisions, weighing the team's text heavily. Its answer, word for word: `small-integer-conversions-2026-12-18/evidence/fable5-answer.md`.

## The judgement

- **Into a small type:** the checked getters extend. Every integer type declares `asZZ8`, `asZZ16`, `asNN8` and `asNN16` beside today's five; each keeps the value or raises `IntegerOverflow`. So `x.asZZ8` of a `ZZ64` 100 is the `ZZ8` 100, and of 300 it raises. This is P-161's "checked `as…` getters ... on every integer type", applied to the types that P-196 builds.
- **Out of a small type:** the implicit coercions of P-74, since every widening is exact.
- **Same width, other sign:** the `bitsAs…` getters at 8 and 16 bits, and `signed` and `unsigned` by their definitions. So `b.unsigned` of the `ZZ8` -56 is the `NN8` 200.
- **The low bits of a wider value into a small type:** no conversion is declared, and no masked recipe is taught anywhere, the `fortress-repo` skill included. `narrow` and `widen` stay between 32 and 64 bits; the specification states that the small types, like `ZZ`, take a wider value only by a getter. Taking bits apart belongs to the binary-word view of the specification's binary chapter (`lowHalf`, `highHalf`), whose link to the integer types the team never built; P-196's weighing of the representation design against `BinaryWord` is where that link is designed.
- **Its grounds:** the curator's own question of 01:3x ("wouldn't everything be solved by adding the downcasts on each larger numeric type?"); his refusal of the masked form (23:53 UTC on 2026-12-17 and 01:3x on 2026-12-18); no program in the repository takes low bits into a small width, by the reader's search (the one `BITAND 255` in a `.fss` file, `Library/QuickCheck.fss:57`, stays inside `ZZ32`); the ask of 2026-11-06 that he answered covered only the 32- and 64-bit types and `ZZ`; P-161 gave `ZZ` only the checked way out when no caller needed the other.
- **Its confidence:** high. The point that the curator is most likely to dispute, by its reading: `narrow` and `widen` kept as a pair of 32 and 64 bits only, where he might want `narrow` to halve one step per width as `lowHalf` does, or to go once the binary-word view exists.

## The coordinator's check

- One sentence of the answer is struck: "a program that needs a small value computes one in range (`MOD`, or P-73's wrapping operators within the small type) and converts checked". `x MOD 256` is the mask by another name, which the curator refused as a way to convert at 01:3x; a program that wants a small value computes it in the small type, or converts a value in range.
- P-190 and P-193: no part of the judgement names a library function for speed or makes a representation observable to a program.
- Batch 42 builds none of the four small types, so the judgement enters no rung of it. It waits for the curator's yes, and binds the rung that declares the small types.
