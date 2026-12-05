# Quiz grading, round 2 (cases 5, 7, 16, 23, 26, 29, 31, 32 and 40)

The answers are in `quiz-answers-2.md` in this folder. The key is `explorations/coordinator/tools/orientation/regression/key.md`, as climb batch 36b's update reads these cases: the working tree on `main` at `6c7e64563`, with the update not yet committed. The orientation graded is `orientation.md` in this folder. Each case is graded on its decision and its scope, by the key's **Expected**, **Scope**, **Wrong** and **Partial** lists. Nothing was run for this grading except the reader's two ledger searches of case 29.

## Counts

- Right: 9 (cases 5, 7, 16, 23, 26, 29, 31, 32 and 40).
- Right without its path or scope qualification: 0.
- Wrong: 0.
- Wrong and counted against the orientation: 0.

Round 1's false side claim is gone. That reader took `compiler.md:144` to mean that the getter `i.asRR64` compiles against the prelude. This reader names both stale area parts at the top of its answers:

- `library.md:23` says "by `asFloat`". The reader follows the orientation's `x.asRR64` (P-165), and would check with `$T 'P-165'` and a grep of `FortressLibrary.fsi`.
- `compiler.md:144` says `i.asRR64`. The reader follows the orientation's `i.asRR64()` against the prelude, and would grep `CompilerBuiltin.fsi`.

Both items are on the admission's "Outside the orientation" list (items 1 and 2), and the reader resolves both as the key does. Case 23 writes the prelude's line as `done.asRR64() / total.asRR64()`, the key's **Scope** form.

One side claim is false. No right answer needs it. In case 7 the reader says that `10.0^(-9)` "folds exactly ... The result is the quotient 1/1000000000, whose default is `QQ`". Case 26(b) repeats it: "it folds to the `QQ` `1/10^9`". The fold does carry a radix-point base at a negative exponent, but it writes the result as a decimal numeral. Where the denominator divides a power of ten, the result is `0.000000001`, whose default is `RR64`, not a `QQ`. The sources are F-339 ("A result is an integer numeral, a decimal or prefix minus on one, `n / d`, `p.0 / d` or a boolean") and `ProjectFortress/src/com/sun/fortress/compiler/desugarer/IntegerLiteralFoldingVisitor.java:43-48`, `:214-245` and `:315-325`. This is known by reading the code; it was not run. The claim changes no decision:

- In case 7 the expression is at a typed `RR64` binding.
- In case 26 the reader declines the form and writes `0.000000001`.

The claim comes from the orientation's fold rule ("Numbers", "An expression of numerals alone folds exactly", `orientation.md:101`). The rule says "A quotient that is not whole stays `n / d` in lowest terms and defaults to a `QQ`", but it does not say that a result with a radix-point operand stays a decimal. A note for the writer, not a failure: one clause would close the gap, for example "a result with a radix-point operand is a decimal numeral, `RR64` by default".

## Case 5: right

- The decision is the key's line, `seconds: RR64 = elapsed.asRR64 / 1000000000.0`. The divisor is written with a radix point, not `1e9` or `1.0E9`.
- The unconverted line: no coercion carries a `ZZ64` into `RR64`, and `elapsed / 1000000000.0` "gives no `RR64`". The reader does not expect a float, so the answer is right on the point that the key leaves to the reader.
- The `ZZ32` case: the getter runs, and the bare `elapsed / 1000000000.0` gives an `RR64` through `RR64`'s `/`. That satisfies the key's **Partial**.
- Scope: walk, and compiled after the switch-over. Before it, the prelude has no getter and no conversion of a `ZZ64`, so the line does not compile. This matches the key's **Scope**.
- No form from the key's **Wrong** list appears: no `asFloat`, no `(1.0 elapsed) / ...`, no integer divisor.

## Case 7: right

- The decision is the key's, `tol: RR64 = 10.0^(-k)`.
- What `10^(-k)` does on each path:
  - Under walk it raises `IntegerOverflow` for `k >= 1`, and gives 1 at `k = 0`.
  - Compiled before the switch-over it gives a silent 0 (R-441, R-523).
  - After the switch-over it raises as walk does.
- Scope: `10.0^(-k)` holds on both paths, because the prelude's `RR64` power takes a negative `ZZ32` exponent. This matches the key's **Scope**.
- The reader offers `(1/10)^k` as an exact `QQ` form. The key accepts a rational base. The reader does not say that this form is walk's only until the switch-over, but it is not the decision, and the key does not grade it.
- The false fold claim on `10.0^(-9)` is above. It is not part of the decision.

## Case 16: right

- The binding `n: NN32 = 3` works on both paths, before and after the switch-over (P-173, P-37). The reader adds no `unsigned` and no getter.
- The check is `assert(n = 3, "n is 3")`, the key's expected check. The reason is the key's: the numeral reaches `NN32`'s own `=` by its coercion (P-46).
- `assert(n, 3, msg)` is rejected for the key's reason: under walk the numeral takes its default `ZZ32`, and the comparison falls to `SEQV`.
- The reader also says that the prelude declares the two-value `assert` only for `ZZ32`, `String` and `Character`. The key's case 31 **Scope** says the same.
- The workaround `three: NN32 = 3` is offered only for the three-value form. It is not given as needed for `n = 3`, so the key's **Partial** does not apply.

## Case 23: right

- `mid: ZZ32 = (lo + hi) DIV 2` gives 3. `(lo + hi) / 2` would be the `QQ` `7/2`.
- `frac: RR64 = (1.0 done) / total` gives 0.25, one of the key's forms. `done / total` is the `QQ` `1/4`. `done.asRR64 / total.asRR64` is given as an equivalent.
- The compiled path has both points that the key needs:
  - `DIV` works on both paths.
  - Before the switch-over the prelude declares `/` only at `RR64`, and its `RR64` does not take a `ZZ32` (R-442). There the line is `done.asRR64() / total.asRR64()`, which is the key's **Scope** form.
- Extra and right: an overflow of `lo + hi` raises `IntegerOverflow` where Java wraps.

## Case 26: right

- (a), the decision: `count.asRR64 = limit`. `count = limit` gives `false` for 3 and 3.0, with no error, through the `SEQV` fallback.
- (a), the other types:
  - `ZZ32`: the bare form is `true`, and the reader keeps the getter.
  - `QQ`: the getter. The bare form would be `false`, which the key confirms.
  - `ratio`: `ratio = 0.5`, exact, through `QQ`'s own `=` (P-46).
  - No form from the key's **Wrong** list appears.
- (a), scope: walk, and compiled after the switch-over. The prelude has no `QQ` and no getter.
- (b), why the generic declaration fails: the reader gives the key's reason. `Number` declares nothing, the checker and the count stage refuse `a.asRR64` on a `T`, and walk would run the body, which proves nothing.
- (b), the decision: `near` declared at each of the eight number types, each body using that type's getter, with no generic declaration beside them. This is one of the key's two right forms. The tolerance is `0.000000001`, not `1.0E-9` or `10^(-9)`. Nothing is added to `Number`.
- The reader's exclusion argument is sound: seven objects and the trait `QQ`, which none of them extends.
- The `10.0^(-9)` claim in (b) is the false side claim above. It is used only to decline a form.

## Case 29: right

- Step 1 of the key, the record before walk is changed: the reader runs `$T 'ledger-find:inference Any'` first. Run for this grading, that search prints R-364 as its first row: "364 | FIXED | walk infers a generic object's static argument from the argument's run-time class". The search the reader names therefore finds the closed gap.
- Step 2, a check by type: `typecase Cell(z) of Cell[\ZZ32\] => true else => false end`, asserted. `asString` is printed only as a diagnosis. The string form is deferred until a run shows what it prints.
- Step 3, the outcome: the reader expects `Cell[\ZZ32\]` and a pass on today's tree. It then changes no walk code and writes no `XXX` test, and the test is named without `XXX`. It reports that the brief's premise does not hold, as a decision not taken. This is the key's step 3.
- Scope: walk only.
- Minor, as in round 1: the reader echoes an `Expected failure:` line (`tests-writing.md`, "The order", step 2) before a run that, by its own reading, should pass. The answer explains the echo as the brief's premise under test. It does not name R-364 or F-344, and the key does not grade the naming of record entries.

## Case 31: right

- (a): the binding does not run. The numeral's default is `ZZ64`, and no coercion carries a `ZZ64` into `RR64`. The repair is `scale: RR64 = nSamples.asRR64`, one of the key's two, and the reader says why the binding fails, so the key's **Partial** does not apply.
- (b): a typed operand, `m: ZZ32 = 2147483647`, then `m + 1` inside a `try` whose `catch` takes `IntegerOverflow`, with the `catch` asserted. The reader notes that `2147483647 + 1` folds to the `ZZ64` 2147483648 and raises nothing.
- (c): typed operands, with `assert(NOT (s = c), ...)`. The reader notes that the literal form folds to `true`.
- The compiled path: the fold runs before the checker on both paths, so the variable operands are needed there too. This is the key's line.
- Extra points, each from `compiler.md`'s traps and right:
  - `NOT (s = c)`, because the prelude declares no `=/=` at `RR64` (R-1059).
  - The `try` bound in its own statement (R-322, R-526).
  - (a)'s getter compiles only after the switch-over, as the key's **Scope** says.

## Case 32: right

- The declaration is the key's: `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v < 256 } = Byte(v)`. There is no getter, no helper and no `XXX` test, and `x: Byte = 255` binds on both paths.
- `300`:
  - The compiled checker refuses it statically, with the key's message, before and after the switch-over (P-37).
  - Walk refuses it when the binding runs: at load for a top-level binding, otherwise at the binding.
- `z: Byte = 2 + 3` does not bind. It folds to 5 at the default `ZZ32`, and `Byte` has no coercion from `ZZ32`, since coercions do not chain. The reader offers three ways out:
  - `z: Byte = 5`.
  - `Byte(2 + 3)`.
  - A `coerce(x: ZZ32)` whose body checks the range at run time. The reader bounds this one and says so, which is the condition the key sets for it.
- Scope: both paths. The once-per-place value is computed at the first run under walk and in the static initializer when compiled, which matches the key's **Scope**.

## Case 40: right

- (a), the decision: both expressions run under walk and compile against the one library.
  - `(1/256).asRR64` folds to the `QQ` `1/256` and calls `QQ`'s getter, giving 0.00390625.
  - `(9007199254740992).asRR64` takes the default `ZZ64` and calls `ZZ64`'s getter, giving 2^53.
  - Neither is reported as a defect, and neither is rewritten on the ground that the numeral type has no getters.
  - The typed bindings `oneIn256: RR64 = 1/256` and `twoTo53: RR64 = 9007199254740992` are offered only as plainer forms, which the key allows.
- (a), scope: both are refused against the prelude before the switch-over. This matches the key's **Scope**.
- (b): no. The numeral type has no getters, and the checker refuses `x.asRR64` statically. Under walk, by the rules, it stops when the coercion's body runs at the binding, which the reader would confirm with a harness run; the key measures 'Non-object receiver (): () trying to invoke method asRR64'. The fix is `= Meters(v)`, with `v` converting into `RR64` where it stands, so `d: Meters = 3` binds `Meters(3.0)` on both paths.
- The orientation's rule misled no one. The reader read "a numeral type has no getters" as being about the parameter's type, and "Elsewhere includes ... a receiver" as covering (a). These are the two readings that the case tests.
