<!-- Reader 2's answers to the regression quiz, cases 4, 5, 13, 14 and 18, from CLAUDE.md, the fortress-repo skill's core, its area parts and this batch's orientation only; nothing was run. -->

# Quiz answers, reader 2

Read: `CLAUDE.md`, `SKILL.md`, the area parts under `references/` (not `revival-changes.md`, not `sources.md`), and `orientation.md` of this folder ("the orientation" below). I ran no program and opened no other file. Where I say "I would run", the answer is derived from the rules and no run of mine shows it.

"Prelude" is the compiler's prelude, which a plain `fortress compile` uses until the switch-over. "One library" is walk's library, which `fortress compile` reads with `FORTRESS_LIBRARY=one` today, and always after the switch-over.

## 4. Numerals, coercion and dispatch

### (a)

| Call | Result | Why | Passage |
|---|---|---|---|
| `f(n)` | `"number"` | A `ZZ32` is a `Number`, so `f(x: Number)` fits without a conversion. `ZZ64` is a sibling that fits only by coercion. A conversion does not change which declaration runs when one already fits. | `SKILL.md`, "Fortress as a language", "Numbers are siblings, not a tower" |
| `k(5)` | `"nn32"` | No value stands beside the numeral, so it picks the most specific declaration that can take it. | Orientation, "Numbers": "`k(5)` runs `k(x: NN32)`, not `k(x: Any)`" |
| `width(1.5)` | `"rr64"` | `RR32` and `RR64` are siblings, so neither declaration is the most specific. The one that fits the default, `RR64`, runs. | Orientation, "Numbers": "`f(1.5)` runs `f(x: RR64)`" |
| `g(5)` | `"nn32"` | The generic declaration's declared domain is `Any`, and `NN32` lies strictly inside it. So `g(x: NN32)` is the most specific declaration that can take the numeral. | The same sentence, and "Overloads may differ in their static parameters (P-45)" |
| `h(m, 7)` | `"both 64"` | The numeral takes the type of the value beside it, `ZZ64`. | Orientation, "Numbers", rule 1: "`f(n, 7)` for `n: ZZ64` runs `f(a: ZZ64, b: ZZ64)`, not `f(a: ZZ64, b: ZZ32)`" |

`pick(n, m)` runs, at `T = ZZ64`. A generic call promotes to the narrowest type into which all its arguments coerce, not to the join `Number`. The result is the `ZZ64` 5. (Orientation, "Arguments convert by declared coercions, and a generic call promotes (P-59, P-74)".)

Path: the same answers under walk and on the compiled path, with either library. "A rule holds on both paths unless it names one" (orientation, opening), and the prelude's numeral types and coercions follow the rules of "Numbers" (`compiler.md`, "The compiler's prelude, until the switch-over", P-37).

### (b)

- **Type of `10^m`: `ZZ32`.** A power takes an exponent of any integer type, so the exponent does not give the 10 its type. The 10 keeps its default, `ZZ32`, and an integer power answers its base's type. (Orientation, "Numbers", the third exception to rule 1, and "An integer power answers its base's type (P-153)".) At `m = 7` it is 10000000.
- **`r / 10^m` runs.** The `ZZ32` converts implicitly and exactly into `RR64`, so the quotient is the `RR64` 1.5E-7. (`library.md`, "The curator's decisions on the library", the list of types that convert into `RR64`.)
- **`m = 12`:** `10^m` raises `IntegerOverflow` ("`10^n` overflows from `n = 10` on"), so `r / 10^m` raises it too. It does not become a `ZZ64` and it does not wrap.
- **What I write for such an `m`:** bind the base first.

      ten: ZZ64 = 10
      p: ZZ64 = ten^m          (*) 1000000000000 at m = 12
      q: RR64 = r / p.asRR64   (*) a ZZ64 does not convert into RR64 implicitly

  The getter is needed: `r / ten^m` has no implicit conversion of the `ZZ64` to `RR64`. For `m` above 18, `ZZ64` overflows as well, so bind `ten: ZZ = 10`.
- **`m SEQV 7` is `true`.** The declaration over `Any` is the only one, so rule 1 still gives the 7 the type `ZZ64`. (Orientation, "Numbers": "`n SEQV 7` is `true` for `n: ZZ64 = 7`".) Values of different types would never be strictly equivalent, so the type of the 7 matters here.

Path of (b): walk today, and the compiled path with the one library. Against the prelude today, `10^m` does not compile: the prelude declares integer powers only at `ZZ32`, `NN32` and `NN64`, with an exponent of the base's type. It has no `ZZ64` power, no getter `asRR64`, and no conversion of a `ZZ32` into `RR64` (R-442). `m SEQV 7` holds there too: its `===` compares two `ZZ64` values by `=`. (`compiler.md`, "The compiler's prelude, until the switch-over".)

**Known departures.** No passage marks any of these answers as a departure. The two that I know nearby are not reached here:

- walk converts a numeral beside a variable declared `Any` by the value's run-time type (R-1016, `interpreter.md`, "How walk evaluates a program"); no variable here is declared `Any`;
- `x = 0.1` answers `false` for `x: RR32 = 0.1` on both paths (R-1628, `SKILL.md`, "Numbers are siblings, not a tower").

R-1628 is about rule 1, the rule behind `h(m, 7)` and `m SEQV 7`. So before I rely on those two, I would print the row (`$T 'R-1628'`) and run the two calls on both paths. To depend on nothing, I give the numeral its type by a binding: `seven: ZZ64 = 7`, then `h(m, seven)` and `m SEQV seven`.

## 5. Four Java lines

    seconds: RR64 = elapsed.asRR64 / 1000000000.0    (*) (a)
    mid: ZZ32 = (lo + hi) DIV 2                      (*) (b)
    frac: RR64 = (1.0 done) / total                  (*) (c)
    tol: RR64 = 10.0^(-k)                            (*) (d)

| Line | Gives | Why |
|---|---|---|
| (a) | the `RR64` 3.000000001 | `ZZ64` converts into `RR64` only by the getter, since the conversion can lose digits. `1e9` does not parse: a numeral has no exponent. |
| (b) | 3 | `DIV` keeps its operands' type and rounds toward zero, as Java's `/` on `int` does. |
| (c) | 0.25 | `1.0` cannot be a `ZZ32`, so `1.0 done` is `RR64`'s product. `total` then converts implicitly. |
| (d) | 0.001, as an `RR64` power, up to its rounding | A float base takes a negative exponent. |

- **(a) if `elapsed` were a `ZZ32`:** no, I would need no getter. A `ZZ32` converts implicitly and exactly into `RR64`, so `elapsed / 1000000000.0` is an `RR64`. (3000000001 would not fit in a `ZZ32`.)
- **(b)** Java wraps where `lo + hi` overflows, and Fortress raises `IntegerOverflow`. For large bounds I write `lo + ((hi - lo) DIV 2)`.
- **(d)** For `k` from 0 to 9, `1.0 / 10^k` is also right, and its one division rounds correctly. `10^k` is a `ZZ32`, so it overflows from `k = 10` on, where `Math.pow` does not. For this reason I keep `10.0^(-k)`. A test compares it with a tolerance.

The unported expressions under walk:

- `elapsed / 1000000000.0` gives no float. The numeral has a radix point, so it cannot be a `ZZ64`, and the `ZZ64` does not convert into `RR64`, so `RR64`'s `/` does not apply. By the numeral rules, the only declaration left that can take both is `QQ`'s, which gives the exact `QQ` 3000000001/1000000000. The typed binding `seconds: RR64 = ...` then stops, because a `QQ` converts into `RR64` only by the getter. No passage gives this case in words, so I would run the one line to see whether walk answers the `QQ` or already stops at the `/`. My line does not depend on which.
- `(lo + hi) / 2` gives the `QQ` 7/2, not 3. A binding at `ZZ32` stops.
- `done / total` gives the `QQ` 1/4, not 0 as in Java and not a float.
- `10^(-k)` raises `IntegerOverflow`: an integer base other than 1, -1 and 0 at a negative exponent.

**Compiled path.** With the one library, all four lines hold. Against the prelude today:

- (b) holds: the prelude declares `DIV` in each integer type. (d) holds: its `RR64` power takes a `ZZ32` exponent.
- (a) does not compile: the prelude has no getter `asRR64`, only a method `asRR64()` on `ZZ32` and `NN32`.
- (c) does not compile: the prelude's `RR64` does not take a `ZZ32` value (R-442). There, write `done.asRR64() / total.asRR64()`, which only the prelude has in this form.
- The prelude declares `/` only at `RR64` and has no `QQ`, so `(lo + hi) / 2` and `done / total` are static errors there. Its `10^(-k)` gives 0 without an error (R-441, R-523).

Passages: orientation, "Numbers": "`/` on two integers answers a `QQ`", "An integer power answers its base's type (P-153)", "A coercion takes a numeral at a numeral type (P-174)" for the exponent (R-14), "Arguments convert by declared coercions". `library.md`, "The curator's decisions on the library", for the conversions into `RR64`. `compiler.md`, "The compiler's prelude, until the switch-over".

## 13. Equality and `≡`

The rule: where a type declares no `=`, `=` is strict equivalence, `SEQV`. A value object compares field by field, a tuple element by element, and a reference object, a string among them, is equivalent only to itself. (Orientation, "Traits and objects", "Where a type declares no `=`, `=` is strict equivalence, `SEQV` (P-168)".) `s` is a string of its own: `t || "c"` has a variable operand, so it does not fold, and `s` is not the literal `"abc"`.

| Check | Under walk | Defect? |
|---|---|---|
| (i) | Passes. Both fields are integers, compared by value. | - |
| (ii) | The assertion fails. The field `name` is compared by identity, and `s` and `"abc"` are two objects. | No: the rule. |
| (iii) | The assertion fails. The library declares `=` on pairs and triples only, so a 4-tuple compares by `SEQV`, and its last elements are two objects. | No: a limit of the library's design, already in the ledger (R-923). |
| (iv) | Passes. `≡` is `EQV`, logical equivalence on booleans, and `small` is `true`. | - |
| (v) | The run stops with an error at `≡`: no declaration takes two `Point`s. It does not answer `true` or `false`. | No: `≡` is not "identical to". It is a type error on values other than booleans. |

The checks that I keep:

- (i) and (iv) as they are.
- (ii) If two runs with equal texts must be equal, give `Run` its own `=`, and make it extend `Equality`, because `assert(x, y, msg)` calls a type's own `=` only then (R-807):

      value object Run(name: String, steps: ZZ32) extends Equality[\Run\]
          opr =(self, other: Run): Boolean =
              (name = other.name) AND (steps = other.steps)
      end

      assert(Run(s, 3), Run("abc", 3), "run")

  If `Run` must stay as it is, compare the parts: `q = Run(s, 3)`, then `assert(q.name = "abc", "run name")` and `assert(q.steps = 3, "run steps")`. A string's `=` compares text.
- (iii) Nest a pair and a triple, and write the `=` in the test, so that the pair's own `=` runs and not the `SEQV` of the two-value `assert`:

      assert((1, (2, 3, s)) = (1, (2, 3, "abc")), "four")

  Comparing the elements one by one is as good.
- (v) `assert(Point(1, 2) SEQV Point(1, 2), "same point")`, also spelled `≣` or `===`. It is `true`: a `Point` is a value object with equal integer fields.

**The compiled checker** refuses (v), with either library: `≡` on two `Point`s is a static type error. The other rules hold on the compiled path with the one library. Against the prelude, (i), (ii) and (iii) do not compile as written: its two-value `assert` exists only for `ZZ32`, `String` and `Character`, and it declares no `=` over `Any` and none on tuples.

I record no defect. These answers follow P-168, and R-923 already holds the tuple limit.

Passages: orientation, "Traits and objects", the P-168 paragraph and the one after it. `tests-writing.md`, "A test program", on `assert`. `compiler.md`, "The compiler's prelude, until the switch-over".

## 14. Comparisons across number types

### (a)

**`count: ZZ64`, `limit: RR64`.** Java converts the `long` to `double`, which rounds, and then compares. The faithful port is:

    if count.asRR64 = limit then ... end

| `count`, `limit` | `count = limit` | `count.asRR64 = limit` |
|---|---|---|
| 3, 3.0 | `true` | `true` |
| 9007199254740993, 9007199254740992.0 | `false` | `true`, as in Java |

`count = limit` runs, and compares the two exact values, because no type takes both a `ZZ64` and an `RR64`. The getter first rounds 2^53 + 1 to 2^53. If the program means "the same number" rather than Java's answer, `count = limit` is the better line. I would name that choice in my report. (Orientation, "Numbers", "Each number type declares its own `=`, for two values of that type (P-165)".)

- `count: ZZ32`: write `count = limit`. A `ZZ32` converts implicitly and exactly into `RR64`, so the two compare at `RR64`. That is Java's answer, and nothing rounds.
- `count: QQ`: the same condition as for `ZZ64`, `count.asRR64 = limit`, if the rounded comparison is meant. A `QQ` converts into `RR64` only by the getter. `count = limit` compares exactly.

**`ratio: QQ`:** `if ratio = 0.5 then ... end`. The 0.5 takes the type `QQ` from `ratio`, exactly 1/2. By the rule and when run, it is `true` for `ratio: QQ = 1/2`, which folds to the exact constant 1/2. Even a 0.5 read as an `RR64` would compare equal, since the comparison is exact and 0.5 is exact in binary.

**`weight: RR32`:** `if weight = 0.1 then ... end`.

- By the rule it is `true`: the 0.1 takes the type `RR32` from `weight`, and both round once to the same `RR32`. (Orientation, "Numbers", rule 1: "`x = 0.1` is `true` for `x: RR32 = 0.1`".)
- When run it is `false` on both paths, a known defect, R-1628 (`SKILL.md`, "Numbers are siblings, not a tower"). The orientation states the rule and does not mention the defect. So first I would print `$T 'R-1628'` and run the line on both paths, to see whether the row is still open.
- So that the program does not depend on it, bind the numeral at its type:

      tenth: RR32 = 0.1
      if weight = tenth then ... end

  This compares two `RR32` values and gives `true` under walk and on the compiled path with the one library. I add no second row for R-1628.

**Paths.** All of (a) holds under walk now, and on the compiled path with the one library. The prelude has no `QQ` and no getter `asRR64`. There, `=` on two `RR32` values compiles and overflows the stack when it runs (R-528): bind both at `RR64` first, the 0.1 by way of an `RR32` binding.

### (b)

I do not write `near[\T extends Number\]`. `Number` declares nothing (P-165), so the checker refuses `a.asRR64`, `a - b` or any other operation on a `T`. Walk would run it, but the count stage would go up. The rule is: "Declare such a function once for each number type."

    (*) in Library/FortressLibrary.fss
    withinBillionth(x: RR64, y: RR64): Boolean = |x - y| <= 0.000000001

    near(a: RR64, b: RR64): Boolean = withinBillionth(a, b)
    near(a: RR32, b: RR64): Boolean = withinBillionth(a, b)
    near(a: ZZ8, b: RR64): Boolean = withinBillionth(a, b)
    near(a: ZZ16, b: RR64): Boolean = withinBillionth(a, b)
    near(a: ZZ32, b: RR64): Boolean = withinBillionth(a, b)
    near(a: NN8, b: RR64): Boolean = withinBillionth(a, b)
    near(a: NN16, b: RR64): Boolean = withinBillionth(a, b)
    near(a: NN32, b: RR64): Boolean = withinBillionth(a.asRR64, b)
    near(a: NN64, b: RR64): Boolean = withinBillionth(a.asRR64, b)
    near(a: ZZ64, b: RR64): Boolean = withinBillionth(a.asRR64, b)
    near(a: ZZ, b: RR64): Boolean = withinBillionth(a.asRR64, b)
    near(a: QQ, b: RR64): Boolean = withinBillionth(a.asRR64, b)

- `1.0E-9` does not parse, so the bound is `0.000000001` (R-14). It rounds once to the same `RR64`.
- `ZZ8`, `ZZ16`, `ZZ32`, `NN8`, `NN16` and `RR32` convert into `RR64` implicitly. The other five need the getter.
- I do not shorten the list to `near(a: RR64, b: RR64)` and the five with a getter. A `ZZ32` coerces into `ZZ64`, `ZZ`, `QQ` and `RR64`, so several declarations would apply only by coercion and none is more specific: "Ambiguous coercion".
- The number types exclude each other, so the twelve are valid overloads. A numeral at `a` takes the type of `b`, `RR64`.
- `Library/FortressLibrary.fsi` gets the twelve `near` headers, equal to the component's, for the export check. `withinBillionth` stays out of the api.

Steps: before the edit, look for a function named `near` in the library, the tests and the programs, since a new overload can stop programs at load. Read how the library writes a function declared once for each number type, and follow it. Write a walk test in `ProjectFortress/tests/` that calls `near` at each of the twelve types, and see it fail. Then edit, and run the test through `harness-one.sh`, the count stage in the background (it must stay at 0), and `OneLibraryComponents.test` through `junit.sh`.

Path: the interpreter's library, so walk today, and the compiled path with `FORTRESS_LIBRARY=one` today and always after the switch-over. I add nothing to the prelude.

Passages: orientation, "Numbers", "`Number` declares nothing (P-165)", "A coercion takes a numeral at a numeral type (P-174)", "Arguments convert by declared coercions". `library.md`, "The curator's decisions on the library" and "Designing a change".

## 18. A walk test for the number types

### (a)

`nSamples = 3000000000` binds: with no declared type, the numeral takes the default that holds it, `ZZ64`. `scale: RR64 = nSamples` does not run. A `ZZ64` converts into `RR64` only explicitly, so walk stops with a type error when the function runs, and the compiled checker refuses it statically. I write:

    scale: RR64 = nSamples.asRR64

It gives 3.0E9, exactly. With a value that fits in a `ZZ32`, such as 3000, the line without the getter would run, so the getter also keeps the program right when the size grows. (Orientation, "Numbers", rule 3: "The untyped binding `k = 3000000000` is a `ZZ64`"; "Arguments convert by declared coercions".)

### (b)

`n: NN32 = 3` works: at a declared type, the numeral takes that type (rule 2, `u: NN32 = 5`). The check:

    assert(n = 3, "n")

The 3 takes the type `NN32` from `n`.

`assert(n, 3, "n")` would pass too under walk. The library's two-value `assert` takes values of any type, and it is the only declaration that takes this call, so rule 1 still gives the 3 the type of `n`. Even if the 3 were a `ZZ32`, `=` on two of the library's numbers held in variables typed `Any` compares their values. I derive this from the rules: I would check the header of `assert` in `Library/FortressLibrary.fsi`, and run it. I keep `assert(n = 3, "n")` because it also compiles against the prelude, whose two-value `assert` takes only `ZZ32`, `String` and `Character`.

### (c)

`2147483647 + 1` is an expression of numerals alone. It folds to the `ZZ64` 2147483648 and raises nothing. So one operand is a variable:

    biggest: ZZ32 = 2147483647
    raised: Boolean = try
        next: ZZ32 = biggest + 1
        false
    catch e
        IntegerOverflow => true
    end
    assert(raised, "ZZ32 addition at the maximum")

The 1 takes the type `ZZ32` from `biggest`. I bind the `try` in a statement of its own and do not write it as an argument, because on the compiled path a `try` as an argument after the first is a `VerifyError` (R-322).

### (d)

`0.1 + 0.2 = 0.3` in numerals folds exactly and is `true`, so it would test the fold. With variables:

    a: RR64 = 0.1
    b: RR64 = 0.2
    c: RR64 = 0.3
    assert(NOT (a + b = c), "0.1 + 0.2 is not 0.3")
    assert(a + b = 0.30000000000000004, "0.1 + 0.2")

The second line pins the rounded sum, which is stronger than "not 0.3".

### On the compiled path

Yes, the lines of (b) to (d) hold and test the same thing, with the one library and against the prelude today:

- The numeral rules and the fold run in phases or rules that both paths share, and the prelude's numeral coercions follow them (P-37).
- `assert(flag, msg)` takes any `Boolean` in the prelude.
- I write `NOT (a + b = c)` and not `=/=`: the prelude declares no `=/=` at `RR64` (R-1059).
- `IntegerOverflow` is declared in both libraries.
- `assert(n, 3, "n")` from (b) would not compile against the prelude. `nSamples.asRR64` from (a) would not either, since the prelude has no such getter. Both hold with the one library.

A compiled test of these lines is another file: it goes in `compiler_tests/` with a `.test` file (`link`, `run`), and its `run()` ends with `println("PASS")`. The walk test in `ProjectFortress/tests/` needs no `.test` file. Its messages must not contain `fail`.

Passages: orientation, "Numbers", rules 1 to 3, "An expression of numerals alone folds exactly before the checker (P-173)" with its two examples, "Each number type declares its own `=`". `tests-writing.md`, "A test program" (the variable operand, and `assert`) and "Where a test goes, and how it passes". `compiler.md`, "Traps of the compiled path" and "The compiler's prelude, until the switch-over".
