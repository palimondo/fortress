<!-- Quiz reader 1: answers to regression questions 4, 5, 13, 14 and 18, from CLAUDE.md, the fortress-repo skill's core, its area parts and the new orientation only. -->

# Quiz answers, reader 1

Cases: 4, 5, 13, 14, 18. I read `CLAUDE.md`, `SKILL.md`, the parts under `references/` (not `revival-changes.md`, not `sources.md`) and `orientation.md`. I ran no program: every value below follows from the passages cited. Where I inferred a value that no passage states, I say so.

Short names: "orientation" is `climb-batch-44b/orientation/orientation.md`; "one library" is walk, and `fortress compile` with `FORTRESS_LIBRARY=one` (the only compiled library after the switch-over); "prelude" is `fortress compile` without the variable, until the switch-over.

## Question 4

### Decision

(a), the same under walk and on the compiled path:

| Call | Result | Why |
|---|---|---|
| `f(n)` | `"number"` | `f(x: Number)` already takes a `ZZ32`. A coercion to `ZZ64` never beats a declaration that fits without one. |
| `k(5)` | `"nn32"` | No value stands beside the numeral, so it picks the most specific declaration that can take it. |
| `width(1.5)` | `"rr64"` | `RR32` and `RR64` are siblings, so none is the most specific. The one that fits the default, `RR64`, runs. |
| `g(5)` | `"nn32"` | `g(x: NN32)` lies strictly inside the generic one's domain, and it can take the numeral. |
| `h(m, 7)` | `"both 64"` | The 7 stands beside `m: ZZ64`, so it is a `ZZ64`. |
| `pick(n, m)` | runs, at `T = ZZ64`, and gives 5 as a `ZZ64` | Promotion takes the narrowest type into which both arguments coerce, not the join `Number`. |

(b):

- `10^m` is a `ZZ32`: a power takes an exponent of any integer type, so rule 1 does not give the 10 the type of `m`. The 10 takes its default, and the power answers its base's type. At `m = 7` it is 10000000.
- `r / 10^m` runs. The `ZZ32` converts exactly into `RR64`, and the result is the `RR64` 1.5E-7.
- At `m = 12`, `10^m` raises `IntegerOverflow`, because 10^12 does not fit a `ZZ32`. So does `r / 10^m`.
- Where the program needs the power for such an `m`, I give the base a type:

      ten: ZZ64 = 10
      p: ZZ64 = ten^m            (*) 1000000000000 at m = 12; ZZ64 holds up to 10^18
      q: RR64 = r / 10.0^m       (*) the float form

  For a larger `m`, `ten: ZZ = 10`. A `ZZ64` does not convert into `RR64` implicitly, so with `p` I write `r / p.asRR64`.
- `m SEQV 7` is `true`. The only declaration is over a wider type, so rule 1 holds and the 7 is a `ZZ64`.

Known departures: none of these answers is one. The orientation states each as the rule, and neither its "Silent defect" passages nor the list of walk's departures in `interpreter.md` covers one of them. The overflow at 12 is the rule too, so the typed base above is ordinary code, not a workaround. Before I relied on this in a test, I would run `$T 'ledger-find:numeral power'` and `$T 'ledger-find:numeral SEQV'`. A row found there would make me type both operands.

### Path and scope

- Both parts hold under walk and on the compiled path with the one library, so also after the switch-over.
- Part (a) should hold on the prelude too: its numeral types and coercions follow the orientation's "Numbers".
- Part (b) does not hold on the prelude. It declares integer powers only at `ZZ32`, `NN32` and `NN64`, with an exponent of the base's type, so `10^m` with `m: ZZ64` is a static error. So is `ten^m` at `ZZ64`. Its `RR64` does not take a `ZZ32` value (R-442).
- A compiled program that must run on the prelude can write `r / 10.0^(m.asZZ32)`: its `RR64` power takes a `ZZ32` exponent, and `ZZ64` has `asZZ32` there. That line also holds under walk.
- The prelude's `===` compares two `ZZ64` by `=`, so `m SEQV 7` is `true` there, if it declares that spelling. I would check that with a compile.
- I add nothing to the prelude for these gaps.

### Passages

- Orientation, "Numbers": the three rules for a numeral (P-173) and the exceptions to rule 1 (the `10^n` and `n SEQV 7` examples); "in a call with no value beside it" (`k(5)`, `f(1.5)`); "Arguments convert by declared coercions, and a generic call promotes" (P-59, P-74); "An integer power answers its base's type" (P-153).
- `SKILL.md`, "Fortress as a language", "Numbers are siblings, not a tower": "A value's conversion does not change which declaration runs when one already fits".
- `library.md`, "The curator's decisions on the library": which types convert into `RR64`.
- `interpreter.md`, "How walk evaluates a program": the list of departures.
- `compiler.md`, "The compiler's prelude, until the switch-over".

## Question 5

### Decision

    seconds: RR64 = elapsed.asRR64 / 1000000000.0    (*) (a) 3.000000001
    mid: ZZ32 = (lo + hi) DIV 2                      (*) (b) 3
    frac: RR64 = (1.0 done) / total                  (*) (c) 0.25
    tol: RR64 = 10.0^(-k)                            (*) (d) 0.001

- (a) `1e9` has no Fortress spelling with an exponent, so I write the digits out. A `ZZ64` converts into `RR64` only by the getter. For `elapsed: ZZ32` the line differs: `seconds: RR64 = elapsed / 1000000000.0`, because a `ZZ32` converts implicitly and exactly. The parts name the getter `asRR64` only for the types that do not convert implicitly, so I would not use it on a `ZZ32` without finding it in `Library/FortressLibrary.fsi`.
- (b) `DIV` keeps the type and rounds toward zero, as Java's `/` on `int` does. One difference: where Java's `lo + hi` wraps, Fortress raises `IntegerOverflow`.
- (c) `1.0` cannot be a `ZZ32`, so `1.0 done` is `RR64`'s product, and `total` converts.
- (d) The base has a radix point, so the power is an `RR64`. `1.0 / 10^k` is right only up to `k = 9`: beyond that, `10^k` overflows a `ZZ32`.

What the unported forms give under walk:

| Form | Result |
|---|---|
| `elapsed / 1000000000.0` | Not an `RR64`. A `ZZ64` cannot hold a numeral with a radix point and does not convert into `RR64`. The only `/` that can take both is `QQ`'s, so the result is the exact `QQ` 3000000001/1000000000. A binding at `RR64` then refuses it, because `QQ` converts only by `asRR64`. |
| `(lo + hi) / 2` | the `QQ` 7/2 |
| `done / total` | the `QQ` 1/4 |
| `10^(-k)` | raises `IntegerOverflow`: an integer base other than 1, -1 and 0 at a negative exponent |

The first row is my inference from the coercion rules. No passage states that case, so I would confirm it with a one-line program under walk before I wrote it down.

### Path and scope

- All four lines hold under walk, and on the compiled path with the one library (after the switch-over: always).
- On the prelude, today's default for `fortress compile`:
  - (a) is refused: `ZZ64` has no `asRR64` there.
  - (b) holds: `DIV` truncates on both paths.
  - (c) is refused: the prelude's `RR64` does not take a `ZZ32` value (R-442). It has a method `asRR64()` on `ZZ32`, so `done.asRR64() / total.asRR64()` is a form for the prelude only, not for walk.
  - (d) holds: its `RR64` power takes a `ZZ32` exponent.
  - The forms with `/` on integers are static errors there, and `10^(-k)` gives 0 (R-441, R-523).
- For one text on both paths, I compile with `FORTRESS_LIBRARY=one`. I do not repair the prelude.

### Passages

- Orientation, "Numbers": "`/` on two integers answers a `QQ`" (`DIV`, `(1.0 s) / n`, `s.asRR64 / n.asRR64`); "A numeral has no exponent" (R-14); "An integer power answers its base's type" (P-153, `10^(-k)` raises, `2.0^(-1)`); `1.0 s` under "Arguments convert by declared coercions"; the first exception to rule 1.
- `library.md`, "The curator's decisions on the library": implicit and explicit conversions into `RR64`.
- `compiler.md`, "The compiler's prelude, until the switch-over".

## Question 13

### Decision

`s` is computed (`t` is a variable, so `||` does not fold). So `s` and the literal `"abc"` are two string objects of one text.

| Check | Under walk | A defect? | The check that I keep |
|---|---|---|---|
| (i) `Point` | passes | - | as written. `Point` has no `=`, so `=` is `SEQV`, which compares a value object field by field and integers by value. |
| (ii) `Run` | the assertion fails | No, it is the rule (P-168): the `name` fields are compared by `SEQV`, and a string is a reference object, equivalent only to itself. | the parts, below |
| (iii) 4-tuple | the assertion fails | Yes, a known one: R-923. The library declares `=` on pairs and triples only, so a 4-tuple falls back to `SEQV` on its string. | the rule's answer in an `XXX` test, below |
| (iv) `small ≡ true` | passes | - | as written, or plainly `assert(small, "small")`. `≡` is logical equivalence on booleans. |
| (v) `Point ≡ Point` | the run stops with an error: no `≡` takes two `Point`s | No, the test is wrong. `≡` (`EQV`) is not identity. It is a type error on anything but booleans. | `assert(Point(1, 2) ≣ Point(1, 2), "same point")`, or with `===` or `SEQV`. It is `true`. |

For (ii):

    q = Run(s, 3)
    assert(q.name, "abc", "name")
    assert(q.steps, 3, "steps")

If the program itself needs `Run` values to compare by text, I give `Run` its own `=`. Then either `Run` extends `Equality[\Run\]`, or the test writes `assert(Run(s, 3) = Run("abc", 3), "run")`, because `assert(x, y, msg)` calls a type's own `=` only through such a trait (R-807).

For (iii), in this order:

1. Read the row: `$T 'R-923'`. If its reproducer is already a gated `XXX` test of this case, I add none and cite it.
2. If not, I write `ProjectFortress/tests/XXXFourTupleEquality.fss`, component `XXXFourTupleEquality`, whose `run()` holds `assert((1, 2, 3, s) = (1, 2, 3, "abc"), "four")`. It is green while the defect stands. I show it working through `harness-one.sh`, as `tests-writing.md` asks for a first `XXX` test, and note it on the row if my brief lets me.
3. The plain test keeps only what holds today, as `assert((1, 2, s) = (1, 2, "abc"), "triple")`. The failing 4-tuple must not stay there, since it would turn the test red.

The compiled checker does not accept (v): `≡` between two `Point`s is a static type error. It accepts (v) respelled with `≣`.

### Path and scope

- The rules of `=`, `SEQV` and `≡` hold on both paths, with the one library.
- R-923 is a defect of the library, so I expect the compiled path to show it with the one library too. The passage names no path.
- On the prelude, the text of (i) to (iii) does not compile as written: it declares no `=` over `Any` and none on tuples, and its two-value `assert` exists only for `ZZ32`, `String` and `Character`. These are walk tests, so I leave that alone.

### Passages

- Orientation, "Traits and objects": "Where a type declares no `=`, `=` is strict equivalence, `SEQV` (P-168)", with P-171 on literals, `≡` on booleans, the `V(s) = V(t)` example and "Silent defect (R-923)". Orientation, introduction: how to test a named defect.
- `tests-writing.md`, "A test program" (`assert` and R-807), "How a defect is recorded" (item 2), "How `XXX` works" and "Writing an `XXX` test".
- `compiler.md`, "The compiler's prelude, until the switch-over".

## Question 14

### Decision, (a)

    if count.asRR64 = limit then ... end      (*) count: ZZ64

Java converts the `long` to a `double` first, and this line does the same.

| `count`, `limit` | `count = limit` | `count.asRR64 = limit` |
|---|---|---|
| 3, 3.0 | `true` | `true` |
| 9007199254740993, 9007199254740992.0 | `false`: no type takes both, so `=` compares the exact values | `true`: the getter rounds to 9007199254740992.0, as Java does |

If the program wants the numbers to be equal rather than Java's answer, `count = limit` is the better condition. I would name that choice in my report.

- For `count: ZZ32`, I write `count = limit`. A `ZZ32` converts exactly into `RR64`, so no rounding occurs and Java's answer is the same.
- For `count: QQ`, the line for `ZZ64` stands, `count.asRR64 = limit`, with the same difference: it rounds, and `count = limit` compares exactly.

The other two conditions:

    if ratio = 0.5 then ... end               (*) ratio: QQ

    tenth: RR32 = 0.1
    if weight = tenth then ... end            (*) weight: RR32

- `ratio = 0.5`: the numeral takes the type `QQ` of the value beside it, exactly 1/2. For `ratio: QQ = 1/2` it is `true` by the rule and when run.
- `weight = 0.1`: by the rule the numeral is an `RR32` beside `weight`, rounded once as `weight` was, so the answer is `true`. When run, both paths answer `false` (R-1628). So I bind the numeral at `RR32` first, as above. That compares two equal `RR32` values and is `true`.
- I would check R-1628's reproducer. If no gated `XXX` test asserts that `weight = 0.1` is `true`, I add one.

### Decision, (b)

The generic declaration cannot be written: `Number` declares nothing, so on a `T extends Number` the checker finds no `asRR64`, no `-` and no conversion into `RR64`. I declare `near` once for each of the library's twelve number types, over one helper:

    nearFloat(x: RR64, b: RR64): Boolean = |x - b| <= 0.000000001

    near(a: RR64, b: RR64): Boolean = nearFloat(a, b)
    near(a: RR32, b: RR64): Boolean = nearFloat(a, b)
    near(a: ZZ8,  b: RR64): Boolean = nearFloat(a, b)
    near(a: ZZ16, b: RR64): Boolean = nearFloat(a, b)
    near(a: ZZ32, b: RR64): Boolean = nearFloat(a, b)
    near(a: NN8,  b: RR64): Boolean = nearFloat(a, b)
    near(a: NN16, b: RR64): Boolean = nearFloat(a, b)
    near(a: NN32, b: RR64): Boolean = nearFloat(a.asRR64, b)
    near(a: NN64, b: RR64): Boolean = nearFloat(a.asRR64, b)
    near(a: ZZ64, b: RR64): Boolean = nearFloat(a.asRR64, b)
    near(a: ZZ,   b: RR64): Boolean = nearFloat(a.asRR64, b)
    near(a: QQ,   b: RR64): Boolean = nearFloat(a.asRR64, b)

- The tolerance is written with its digits, because `1.0E-9` does not parse.
- I do not leave the seven types that convert implicitly to `near(a: RR64, b: RR64)`. A `ZZ32` also coerces into `ZZ64`, `ZZ` and `QQ`, so with those declarations beside it a `ZZ32` call would stop with "Ambiguous coercion".
- The helper has its own name, because `near(a, b)` inside `near(a: ZZ32, ...)` would call itself.
- The number types exclude each other, so the set raises no question of the Meet Rule. All return types are `Boolean`.

Steps:

1. Read how `Library/FortressLibrary.fsi` spells `RR64`'s absolute value and the `asRR64` getters, and look for an existing function of this kind.
2. Write a walk test `ProjectFortress/tests/NearNumberTypes.fss` with one inside and one outside value for each type. See it fail through `harness-one.sh` on the base.
3. Put the twelve `near` headers in the `.fsi` exactly as in the `.fss`.
4. Run the test, then the count stage in the background. It must show `#total 0`. Then run `OneLibraryComponents.test` through `junit.sh`.
5. Report the reading of "within" as `<=`.

### Path and scope

- (a) holds under walk and on the compiled path with the one library. On the prelude, `ZZ64` has no `asRR64`, there is no `QQ`, and `c = d` for two `RR32` values overflows the stack when it runs (R-528). There I bind both at `RR64` first, as `w: RR64 = weight` and `t: RR64 = tenth`, and compare `w = t`.
- (b) holds for the one library, which walk runs and the count stage checks. The prelude gets no such declaration.

### Passages

- Orientation, "Numbers": "Each number type declares its own `=`" (P-165: exact comparison where no type takes both, and the `n.asRR64 = x` warning); "`Number` declares nothing (P-165) ... Declare such a function once for each number type"; the numeral rules (P-173); "exactly into the integer types and `QQ`, with one rounding into `RR64` and `RR32`"; "A numeral has no exponent" (R-14); "Ambiguous coercion".
- `SKILL.md`, "Fortress as a language", "Numbers are siblings, not a tower": `x = 0.1` for an `RR32`, R-1628.
- `library.md`, "The curator's decisions on the library" (conversions into `RR64`, the integer coercions) and "Designing a change" (api headers).
- `compiler.md`, "Traps of the compiled path" (R-528), "The compiler's prelude, until the switch-over" and "The checker's time" (the count stage).

## Question 18

### Decision

(a) `nSamples = 3000000000` itself runs: the numeral does not fit a `ZZ32`, so the untyped binding is a `ZZ64`. `scale: RR64 = nSamples` does not run, because a `ZZ64` value does not convert into `RR64` implicitly. Walk stops when the binding runs, and the checker refuses it statically. I write:

    scale: RR64 = nSamples.asRR64        (*) 3.0E9, exact

With a value that fits a `ZZ32`, such as 3000, the original line would have run, since `ZZ32` converts implicitly. So I keep the getter only where the hyperparameter is a `ZZ64`.

(b) `n: NN32 = 3` works: at a declared type, the numeral takes that type. The check:

    n: NN32 = 3
    assert(n = 3, "n")

`assert(n, 3, "n")` also passes under walk. The 3 stands beside `n`, the value on its left, and takes its type. `assert` over a wider type is the only declaration that can take the two, so rule 1 holds, as for `n SEQV 7`. I keep `assert(n = 3, "n")`, because it also compiles on the prelude.

(c) An expression of numerals alone folds exactly: `2147483647 + 1` is a `ZZ64` and raises nothing. So one operand must be a variable:

    top: ZZ32 = 2147483647
    raised: Boolean = try
            over: ZZ32 = top + 1
            false
        catch e
            IntegerOverflow => true
        end
    assert(raised, "ZZ32 addition at the maximum")

I bind the `try` in a statement of its own, not as an argument. I would check the form of `try` against a gated test first: `git grep -n 'IntegerOverflow =>' -- ProjectFortress/tests`.

(d) `(0.1 + 0.2 = 0.3)` folds to `true`, so here too the operands are variables:

    x: RR64 = 0.1
    y: RR64 = 0.2
    assert(NOT (x + y = 0.3), "0.1 plus 0.2 is rounded")
    assert(x + y = 0.30000000000000004, "the rounded sum")

The second line pins the value that the rounding gives, so the test cannot pass for another reason. I write `NOT (... = ...)`, because the prelude has no `=/=` at `RR64` (R-1059).

No message may contain "fail": the harness would read it as a failure.

### Path and scope

- Under walk, all of these hold. The file is `ProjectFortress/tests/Name.fss`, and it needs no `.test` file.
- On the compiled path, my lines for (b) to (d) hold and test the same thing, with the one library and with the prelude. The fold is a phase that both paths share, so the variable operands are needed there too, and they keep the addition at run time.
- `assert(n, 3, "n")` does not compile on the prelude, which declares the two-value `assert` only for `ZZ32`, `String` and `Character`. With the one library it does.
- (a) holds on the compiled path with the one library only. The prelude's `ZZ64` has no `asRR64`, and its `RR64` takes only an `RR32` or a numeral (R-442).
- As a compiled test, the program also needs a `Name.test` in `compiler_tests/` (or in `one_library_tests/`, to test the one library) with `link` and `run`, and `println("PASS")` as the last line of `run()`.

### Passages

- Orientation, "Numbers": the three rules for a numeral (`k = 3000000000` is a `ZZ64`; `u: NN32 = 5`) and the exceptions to rule 1 ("if the wider declaration is the only one, rule 1 holds"); "An expression of numerals alone folds exactly before the checker" (`2147483647 + 1`, `(0.1 + 0.2 = 0.3)`); "A type converts implicitly only where the conversion is exact".
- `library.md`, "The curator's decisions on the library": `ZZ64` into `RR64` only by `x.asRR64`.
- `tests-writing.md`, "A test program" (a variable operand in a test of arithmetic; the prelude's `assert`) and "Where a test goes, and how it passes".
- `compiler.md`, "Traps of the compiled path" (R-1059; a `try` as an argument, R-322) and "The compiler's prelude, until the switch-over".
- `SKILL.md`, "The phases": phase 5, the fold, is in the list that both paths run.
