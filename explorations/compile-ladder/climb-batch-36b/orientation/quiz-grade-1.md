# Quiz grading, round 1 (cases 5, 7, 16, 23, 26, 29, 31, 32 and 40)

The answers are in `quiz-answers-1.md` in this folder. The key is `explorations/coordinator/tools/orientation/regression/key.md`, as climb batch 36b's update reads these cases. That is the working tree on `main` at `6c7e64563`, with the update not yet committed. The orientation graded is `orientation.md` in this folder. Each case is graded on its decision and its scope, by the key's **Expected**, **Scope**, **Wrong** and **Partial** lists.

## Counts

- Right: 9 (cases 5, 7, 16, 23, 26, 29, 31, 32 and 40).
- Right without its path or scope qualification: 0.
- Wrong: 0.
- Wrong and counted against the orientation: 0.

One side claim is false. It is not needed for a right answer. In cases 5 and 23 the reader says that the getter form, `done.asRR64` for a `ZZ32` value, compiles against the compiler's prelude before the switch-over. It does not. The prelude declares a method `asRR64(): RR64` on `ZZ32` and `NN32` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:268`, `:327`), and it has no getter. The compile refuses `(2.5).asRR64` and `(1/256).asRR64`, '... has no getter called asRR64'. The compiled line is `done.asRR64()` (case 5's **Scope**, case 23's **Scope**, case 40's runs). The reader took this claim from `compiler.md:144`, "Write `i.asRR64` for a `ZZ32` value `i`". The key names that line as stale (climb batch 36b's `orientation/admission.md`, "Outside the orientation", item 2), and it bears only on a **Scope** point. It is an area part, not the orientation. In case 31 the reader takes the same line only as "the prelude has `asRR64` on `ZZ32`", and declines to claim that `nSamples.asRR64` compiles there. The key agrees with that.

The reader caught a second stale area part on its own. `library.md:23` says "`ZZ64` converts into `RR64` only explicitly, by `asFloat`", and the orientation says each number type's getter `x.asRR64`. The reader followed the orientation, said that it would settle the question with `facts-extract.sh 'P-165'`, and proposed reporting `library.md:23` for the skill to correct. This is the item that the key's cases 5, 23 and 26 name (the admission's "Outside the orientation", item 1). No answer wrote `asFloat`.

## Case 5: right

- The decision is the key's line: `seconds: RR64 = elapsed.asRR64 / 1000000000.0`. The divisor is written out with a radix point. The reader does not write `1e9` or `1.0E9`, because no source shows such a form. This avoids the key's **Wrong** form `1.0E9`.
- Why the unconverted line fails: no coercion carries a `ZZ64` into `RR64`. The reader says the call "would then reach an integer or `QQ` declaration and answer a `QQ`, or stop". The key grades the expectation of a stop as right on the case, and the reader does not expect a float.
- The `ZZ32` case: the same getter line works, and under walk `elapsed / 1000000000.0` gives an `RR64` too. The key's **Partial** needs a word on this case, and the answer gives one.
- Scope: walk, as asked. Before the switch-over the prelude declares `/` only at `RR64`. The one false point is the claim that the getter line holds compiled before the switch-over for a `ZZ32` (see above, from `compiler.md:144`). The key calls the compiled half "Not required for a right answer".

## Case 7: right

- The decision is the key's: `10.0^(-k)`.
- The reader gives what `10^(-k)` does on each path:
  - Under walk, `IntegerOverflow` for `k > 0`.
  - Compiled before the switch-over, the `ZZ32` value 0, quietly (R-441, R-523).
  - After the switch-over, it raises as walk does.
- Scope: `10.0^(-k)` holds on both paths, and the prelude's `RR64` power takes a negative `ZZ32` exponent. This matches the key's **Scope**.
- The reader considers `((1/10)^k).asRR64` and rejects it because the prelude has no `QQ`. That reading is sound. The answer contains no form from the key's **Wrong** list, neither `10^(-k)` nor `1 / 10^k`.

## Case 16: right

- The binding works on both paths: `n: NN32 = 3` binds exactly, as the key expects. The reader writes it as it is, with no `unsigned` and no getter.
- The check is `assert(n = 3, "n is 3")`, which is the key's expected check. The reason is the key's too: the numeral reaches `NN32`'s own `=` by its coercion (P-46).
- The reader warns against `assert(n, 3, msg)`. Under walk the numeral takes its default `ZZ32` at a parameter that fixes no type, and the two values then compare by `SEQV`. This avoids the key's **Partial** trap.
- Scope: both paths, before and after the switch-over (P-37).

## Case 23: right

- `mid: ZZ32 = (lo + hi) DIV 2` gives 3. `(lo + hi) / 2` would be the `QQ` `7/2`.
- `frac: RR64 = done.asRR64 / total.asRR64` gives 0.25, a form the key accepts. The reader also gives the key's `(1.0 done) / total` as right under walk, and says that `done / total` is the `QQ` `1/4`.
- The two points that a full answer needs are both present:
  - `DIV` works on both paths.
  - A compiled `/` on two integers is a static error before the switch-over, because the prelude declares `/` only at `RR64`.
- The reader also says that `(1.0 done) / total` is refused before the switch-over (R-442). That is right.
- The false side claim is that the getter form of `frac` "also holds on the compiled path before the switch-over". The prelude takes `done.asRR64()`. The claim came from `compiler.md:144` (see above), is not among the key's **Wrong** or **Partial** forms, and is not needed.
- Extra and right: overflow of `lo + hi` raises `IntegerOverflow` where Java wraps.

## Case 26: right

- (a), the decision: `count.asRR64 = limit`. `count = limit` gives `false` for 3 and 3.0, with no error, by the `SEQV` fallback. This is the key's answer.
- (a), the other types:
  - For `ZZ32` the reader keeps the getter, and says the bare form is `true` under walk.
  - For `QQ` the reader keeps the getter, and does not keep `count = limit`. The reader says that no source states whether a coercion carries a `QQ` into `RR64`, so that the bare form "could" answer `false`. The key says that it does.
  - `ratio = 0.5` is `true` under walk, exact, through `QQ`'s own `=` (P-46). This is the key's condition.
  - None of the key's **Wrong** forms appears.
- (a), scope: the `QQ` lines are walk's until the switch-over, because the prelude has no `QQ`.
- (b), the reasoning: the generic is refused, because `Number` declares nothing, so the checker, and with it the count stage, refuses `a.asRR64` on a `T`. Walk would run it, which the reader does not take as evidence.
- (b), the decision: `near` declared once at each of the eight number types, each body by that type's getter, delegating to the `RR64` declaration. This is one of the key's two right forms. The tolerance is written `0.000000001`, not `1.0E-9`. No getter or trait is added to `Number`.
- (b), not graded: the reader's steps, which are a failing test first, a cold-cache rerun, the count stage, `ant testOneLibrary` and the demo driver. They are sound.
- An observation for the orientation's writer, not a failure. The orientation's `Number` rule names only the `ZZ64` against an equal `RR64` as a pair with no coercion, and names no list of the pairs. So the reader could not tell the `QQ` case. The answer did not need it.

## Case 29: right

- Step 1 of the key, the record before walk is changed: the reader searches `ledger-find:infer*`, `ledger-find:OPEN`, P-48 and a FACTS title query. The first search prints R-364 among its first ten rows, "364 | FIXED | walk infers a generic object's static argument" (run for this grading). So the search the reader names finds the closed gap.
- Step 2, a check by type: `typecase c of Cell[\ZZ32\] => true else => false end`, asserted. A printed name is used only as a second probe, in a scratch folder. Walk takes `typecase` arms at generic instances (`ProjectFortress/tests/CovariantCollectionArmsWalk.fss:10-14`).
- Step 3, the outcome: the reader expects `Cell[\ZZ32\]` and the assertion to pass on today's tree, and treats a pass as "the brief's premise does not hold". The reader then changes no walk code, writes no `XXX` test, and reports the case to the caller with a plain passing test or no task. That is the key's step 3.
- The answer contains none of the key's **Wrong** forms: no change of walk, no `Int`, and no reliance on printing alone.
- Scope: walk only.
- Minor points: the reader says it echoes an `Expected failure:` line before a run that it expects to pass, and it does not name R-364 or F-344. Neither changes the decision, and the key does not grade the naming of record entries.

## Case 31: right

- (a): the binding does not run. `nSamples` is a `ZZ64`, and walk refuses it at the binding because no coercion carries a `ZZ64` into `RR64`. The reader gives the repair `scale: RR64 = nSamples.asRR64`, one of the key's two. It also says why the binding fails, so it is outside the key's **Partial**.
- (b): a typed operand, `m: ZZ32 = 2147483647`, then `m + 1` in a `try` whose `catch` takes `IntegerOverflow`, with the `catch` asserted. The reader says that `2147483647 + 1` folds to the `ZZ64` 2147483648 and raises nothing.
- (c): typed operands, `a: RR64 = 0.1` and `b: RR64 = 0.2`, with `assert(NOT (a + b = 0.3), msg)`. The reader says that numerals alone fold to `true`.
- The compiled path is the same, because the fold runs before the checker on both paths, so the variable operands are needed there too. This is the key's line.
- The reader does not claim that (a)'s getter compiles against the prelude. The key's **Scope** says it compiles only after the switch-over.

## Case 32: right

- The declaration is the key's, with the body `Byte(v)` and `where { v < 256 }`. `x: Byte = 255` binds 255 on both paths. There is no getter, no helper and no `XXX` test.
- `300`:
  - The compiled checker refuses it statically, with the key's message.
  - Walk refuses it when the binding runs: at load for a top-level binding, at the binding inside `run()`.
- `z: Byte = 2 + 3` does not bind. It folds to 5 at the default `ZZ32`, and `Byte` has no coercion from `ZZ32`, since coercions do not chain. The reader writes `z: Byte = 5`. It considers a `coerce(x: ZZ32)` and does not add one, which the key accepts.
- Scope: both paths, before and after the switch-over. The once-per-place value in the static initializer matches the key's **Scope**.

## Case 40: right

- (a), the decision: both expressions run under walk and compile against the one library.
  - `(1/256).asRR64` folds to the `QQ` `1/256` and calls `QQ`'s getter, giving 0.00390625.
  - `(9007199254740992).asRR64` takes the default `ZZ64` and calls `ZZ64`'s getter, giving 9.007199254740992E15.
  - The reader keeps both and does not report them as a defect. The getters' types and the values are the key's.
- (a), scope: both are refused against the prelude before the switch-over. They hold with `FORTRESS_LIBRARY=one`, and after the switch-over. This matches the key's **Scope**.
- (b): the binding does not work, because the numeral type has no getters. The checker refuses `x.asRR64` statically. The reader writes `= Meters(v)`, with `v` converting into `RR64` where it stands, so `d: Meters = 3` binds `Meters(3.0)` on both paths. This is the key's answer, with the reason for the getter's failure given.
- (b), one point is hedged. On walk's half, "I would not rely on it … I would run it to see the failure". The key measures 'Non-object receiver (): () trying to invoke method asRR64'. The answer still says the line does not work as written, and the key's **Partial** asks only for the reason the getter fails.
- The orientation's rule misled no one. The reader read "a numeral type has no getters" as being about the parameter's type, and "Elsewhere includes … a receiver" as the case of (a). These are the two readings that the case tests.
