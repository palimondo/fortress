<!-- The orientation workflow's quiz, second reader: answers to the questions of quiz-cases.txt, from CLAUDE.md, the fortress-repo skill's core, its area parts and orientation.md only. -->

# Quiz answers, reader 2

I ran nothing. Each answer comes from the passages that it names. Where an answer is an inference and not a stated fact, I say so, with the check that I would run first. "Orientation" is `orientation.md` in this folder. "Prelude" is the compiler's prelude, which a compile without `FORTRESS_LIBRARY=one` uses until the switch-over.

## Case 4

**Decision.**

| Call | Under walk | On the compiled path | By the rule |
|---|---|---|---|
| `f(n)` | `"number"` | `"number"` | `"number"` |
| `k(5)` | `"nn32"` | `"nn32"` | `"nn32"` |
| `width(1.5)` | `"rr64"` | `"rr64"` | `"rr64"` |
| `g(5)` | `"generic"` | `"generic"` | `"nn32"`: known defect R-1017 |
| `h(m, 7)` | `"64 and 32"` | `"64 and 32"` | `"both 64"`: known defect R-1628 |

- `f(n)`: `ZZ32` is a sibling of `ZZ64`, not a subtype. `n` already fits `Number`, and a conversion does not change which declaration runs when one already fits.
- `k(5)`: the default `ZZ32` fits only `Any`. The numeral's coercion reaches `NN32`, a strict subtype of `Any`, so the more specific declaration runs.
- `width(1.5)`: the default of a numeral with a radix point is `RR64`. `RR32` is not a subtype of `RR64`, so the default stands.
- `pick(n, m)` runs, at `T = ZZ64`, the narrowest type into which both arguments coerce, not at `Number`. It answers the `ZZ64` 5.

Two answers depart from the rule, `g(5)` and `h(m, 7)`, on both paths and with no error. I give the numeral its type before the call, so no numeral chooses:

    u: NN32 = 5
    g(u)                  (* "nn32", today and by the rule *)
    seven: ZZ64 = 7
    h(m, seven)           (* "both 64", today and by the rule *)

If I want the other declaration, I bind at `ZZ32`: `z: ZZ32 = 5` with `g(z)` gives `"generic"`, and `s: ZZ32 = 7` with `h(m, s)` gives `"64 and 32"`. I file no new ledger row, since both rows exist. A test of either defect asserts the rule's answer, as an `XXX` test.

**Path and scope.** Both paths, before and after the switch-over, until R-1017 and R-1628 are repaired. The list of what the prelude lacks names nothing that these calls use.

**Passages.** `SKILL.md`, "Fortress as a language", "Numbers are siblings, not a tower". Orientation, "Numbers": "Arguments convert by declared coercions, and a generic call promotes (P-59, P-74)"; "Beside a value of a known type, a numeral at a call takes the value's type" (P-46, R-1628); "Elsewhere at a call, a numeral can run a more specific declaration" (P-46, R-1017). `compiler.md`, "The compiler's prelude, until the switch-over".

## Case 5

**Decision.**

    seconds: RR64 = elapsed.asRR64 / 1000000000.0     (* (a) 3.000000001 *)
    mid: ZZ32 = (lo + hi) DIV 2                       (* (b) 3 *)
    frac: RR64 = (1.0 done) / total                   (* (c) 0.25 *)
    tol: RR64 = 10.0^(-k)                             (* (d) 0.001 *)

- (a) A numeral has no exponent, so `1e9` is written out. `ZZ64` does not convert to `RR64` implicitly, because the conversion can lose digits. For a `ZZ32`, the getter is not needed: `elapsed / 1000000000.0` is `RR64`'s division, since `ZZ32` converts exactly. (3000000001 does not fit a `ZZ32`.)
- (b) `DIV` truncates toward zero, as Java's `/` on `int`. One difference stays: Java's `lo + hi` wraps, and Fortress's raises `IntegerOverflow`.
- (c) `1.0 done` is an `RR64` product, and `total` then converts.
- (d) The base must be a float to get a fraction.

What the direct transcriptions give under walk:

- `elapsed / 1000000000.0`: the `QQ` 3000000001/1000000000, not a float. This is my inference. `RR64`'s `/` cannot take the `ZZ64`. `QQ`'s can take both operands, because `ZZ64` converts exactly to `QQ`, and the numeral does too. A binding `seconds: RR64 = elapsed / 1000000000.0` is then refused, since `QQ` does not convert implicitly to `RR64`. I would confirm it with a one-line walk program, and by reading the coercions of `QQ` in `Library/FortressLibrary.fsi`. My line does not depend on it.
- `(lo + hi) / 2`: the `QQ` 7/2, which does not bind at `ZZ32`.
- `done / total`: the `QQ` 1/4, which does not bind at `RR64`.
- `10^(-k)`: raises `IntegerOverflow`, since an integer power answers its base's type.

**Path and scope.** All four lines hold under walk, and on the compiled path against the one library (`FORTRESS_LIBRARY=one` today, every compile after the switch-over). Against the prelude, today's default compile:

- (a) does not compile. The prelude has no getter `asRR64`, and its method `asRR64()` is only on `ZZ32` and `NN32`. For a `ZZ32`, the prelude form is `elapsed.asRR64() / 1000000000.0`, because its `RR64` converts no `ZZ32` (R-442).
- (b) holds. The prelude declares `DIV` in each integer type. `(lo + hi) / 2` is a static error there.
- (c) does not compile, for the same missing conversion. The prelude form is `done.asRR64() / total.asRR64()`. That form is for the prelude only: in the interpreter's library, `asRR64` is a getter, written without parentheses.
- (d) holds. The prelude's `RR64` power takes a `ZZ32` exponent.

**Passages.** Orientation, "Numbers": "`/` on two integers answers a `QQ`"; "A numeral converts where it stands" (no exponent); "An integer power answers its base's type (P-153)"; "Arguments convert by declared coercions". `library.md`, "The curator's decisions on the library" (`ZZ64` converts into `RR64` only by `x.asRR64`). `compiler.md`, "The compiler's prelude, until the switch-over".

## Case 12

**(a) Decision.** The program is invalid as written, whatever a run does. `FortressLibrary` declares `+` between an array and a number. A type can extend both `Wide` and `Number`, so `Wide`'s `+` overlaps the library's, and no declaration covers the meet. `excludes { String }` does not help. I change the header:

    trait Wide excludes { Number }

(I keep `String` in the list only if the test needs it.) The alternative is to declare `+` in the object `WideOf`. With the change, the test loads and passes under walk, and the assertion gives 3. The getter's name `big` is allowed: the reserved functional-method names bind variables and parameters, and `Wide` inherits no functional `big`.

What the program does unchanged:

- Under walk with a filled cache, it loads, and the assertion gives 3. This pass proves nothing.
- Under walk with an empty cache, the orientation says that walk refuses it at load, "fails the Meet Rule". `interpreter.md` narrows this check to a name that the program declares two or more times, and this program writes `+` once, so an empty cache may let it through too. I would settle which with `COLD_CACHE=1` and `harness-one.sh`. My change does not depend on the result.
- The compiled checker, against the interpreter's library, accepts it. This is a silent defect (R-918): it misses a pair whose other member is an operator of `FortressLibrary`. So its acceptance is no proof either.

I file no new row: R-342 and R-918 hold these gaps.

**(b) Decision.** The program is invalid, and I go by the first run. `(Bag, ZZ32)` lies strictly inside `(Any, ZZ32)`, so the functional method is the more specific, and its return type `ZZ32` must be a subtype of `String`. It is not: the Return Type Rule fails. The two runs differ because walk checks such a pair only on the run that analyses the program. The second run loads the program's entry from the cache and skips the check (R-342). The second exit 0 is the defect, not the first refusal.

The compiled checker refuses the program, since both declarations are in one component.

What I do: repair the program, not the cache. If the test is about `Sack OTIMES 3`, I give the top-level fallback another name, as a function `tensorAny(a: Any, b: ZZ32): String`, or a return type that `ZZ32` fits, as `opr OTIMES(a: Any, b: ZZ32): Any = "any"`. Then `Sack OTIMES 3` is 3 through `Bag`'s method. If the test is about the refusal, I keep the program and add `Name.test` with `load_exception_contains=the second result is not a subtype of the first`. I run either form with `COLD_CACHE=1`, so that the check runs. I file no new row for the second run.

**Path and scope.** The Meet Rule and the Return Type Rule hold on both paths, before and after the switch-over. The skipped check (R-342) is walk's. The accepted overlap with the library (R-918) is the checker's, against the one library.

**Passages.** Orientation, "Dispatch and overloading": "The Meet Rule reaches the library's operators (P-160)" and the "Silent defects" paragraph after it (R-342, R-918). `SKILL.md`, "Dispatch is on every argument, at run time" (the Return Type Rule). `interpreter.md`, "What walk checks", the paragraph "Walk checks a program's declarations of a name against the library's only where ...". `tests-writing.md`, "Where a test goes, and how it passes", and "A test program" (reserved names). `tests-running.md`, "Interpreter tests" (`COLD_CACHE=1`).

## Case 14

**(a) Decision.** For `count: ZZ64`:

    if count.asRR64 = limit then ... end

`count = limit` gives `false` for 3 and 3.0, with no error: no coercion carries a `ZZ64` into `RR64` or back, so `=` is strict equivalence, and values of different types are never equivalent. The explicit conversion rounds as Java's widening does.

- For `count: ZZ32`, `count = limit` is enough, and gives `true`, since `ZZ32` converts exactly to `RR64`.
- For `count: QQ`, the condition is as for `ZZ64`: `count.asRR64 = limit`. `QQ` does not convert implicitly to `RR64`, so `count = limit` is `false`.

The other two conditions:

    if ratio = 0.5 then ... end

    tenth: RR32 = 0.1
    if weight = tenth then ... end

- `ratio = 0.5` for `ratio: QQ = 1/2`: `true` by the rule, since the numeral takes the value's type `QQ` and is exactly 1/2. A run should give `true` too. That is my inference from the passages: the numeral's coercion reaches `QQ`'s own `=`, as in the `u = 0` example, and `RR64`'s `=` cannot compete because a `QQ` does not convert to `RR64`. I would assert it in the test, which settles it.
- `weight = 0.1` for `weight: RR32 = 0.1`: `true` by the rule, `false` when run, on both paths (silent defect R-1628). Today the numeral takes its default `RR64`, and the `RR32` 0.1 widened is not the `RR64` 0.1. With `tenth` bound at `RR32`, the condition is `true` today and by the rule, and it is what Java's `0.1f` says. I file no new row.

**(b) Decision.** The generic declaration cannot pass both paths. `Number` declares nothing, so the checker refuses `a.asRR64` for `a: T`, although walk would run it. I declare the function once for each number type of the library, in `Library/FortressLibrary.fsi` and `.fss` at the same headers:

    near(a: ZZ8, b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001
    near(a: ZZ16, b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001
    near(a: ZZ32, b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001
    near(a: ZZ64, b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001
    near(a: NN8, b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001
    near(a: NN16, b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001
    near(a: NN32, b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001
    near(a: NN64, b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001
    near(a: ZZ, b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001
    near(a: QQ, b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001
    near(a: RR32, b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001
    near(a: RR64, b: RR64): Boolean = |a - b| <= 0.000000001

The number types exclude each other and every return type is `Boolean`, so the set is valid. The tolerance is written out, since `1.0E-9` does not parse. Before the edit, I would read in `FortressLibrary.fsi` that each type declares the getter `asRR64` and that no declaration is named `near`. After it, I run a walk test in `ProjectFortress/tests/` with one assertion for each type, with `COLD_CACHE=1`, and the count stage, whose total must stay 0.

**Path and scope.** (a) holds under walk, and on the compiled path against the one library. Against the prelude it does not compile or run: no `QQ`, no `asRR64` on `ZZ64`, no `=` over `Any`, and two `RR32` values compared by `=` overflow the stack (R-528). (b) is the interpreter's library: walk today, and the compiled path with `FORTRESS_LIBRARY=one` or after the switch-over. I add nothing to the prelude.

**Passages.** Orientation, "Numbers": "`Number` declares nothing (P-165)"; "Beside a value of a known type, a numeral at a call takes the value's type" (R-1628); "Elsewhere at a call, a numeral can run a more specific declaration"; "A numeral converts where it stands" (`q: QQ = 0.1`, no exponent). Orientation, "Traits and objects": "Where a type declares no `=`, `=` is strict equivalence". `library.md`, "Designing a change" (the api's header). `compiler.md`, "The compiler's prelude, until the switch-over", "Traps of the compiled path" (R-528), and "The checker's time" (the count stage's total).

## Case 18

**(a) Decision.** `nSamples = 3000000000` runs: an untyped binding takes the numeral's default, which is `ZZ64` here because `ZZ32` cannot hold it. `scale: RR64 = nSamples` does not run. The value stays a `ZZ64`, which does not convert to `RR64` implicitly. Walk stops when the binding runs, and the checker refuses it statically. I write:

    scale: RR64 = nSamples.asRR64

If the size is used only as a float, `nSamples: RR64 = 3000000000` at its declaration also works, and `scale: RR64 = nSamples` then needs no getter.

**(b) Decision.** `n: NN32 = 3` works with no cast. The check is:

    assert(n = 3, "n is 3")

I do not write `assert(n, 3, "n is 3")`. That `assert` takes any values, so I expect the numeral to arrive at its default `ZZ32`. An `NN32` and a `ZZ32` have no coercion between them, so the comparison would be `false`. In `n = 3`, the numeral reaches `NN32`'s own `=`.

**(c) Decision.** `2147483647 + 1` folds to the `ZZ64` 2147483648 and raises nothing, so an operand must be a variable:

    maxInt: ZZ32 = 2147483647
    raised: Boolean = try
        s: ZZ32 = maxInt + 1
        false
    catch e
        IntegerOverflow => true
    end
    assert(raised, "ZZ32 addition past the maximum raises IntegerOverflow")

**(d) Decision.** `(0.1 + 0.2 = 0.3)` folds to `true`, so I use variables:

    a: RR64 = 0.1
    b: RR64 = 0.2
    assert(NOT (a + b = 0.3), "RR64 addition rounds")

I write `NOT (... = ...)`, not `=/=`, so that the line also compiles against the prelude (R-1059).

**Path and scope.** (a) holds under walk, and on the compiled path against the one library. The prelude has no `asRR64` on `ZZ64`. My lines for (b), (c) and (d) hold on both paths, against either library, and test the same thing: folding runs before the checker on both paths, the prelude's `assert(flag, msg)` takes any `Boolean`, its numeral coercions follow the same rules, and both libraries declare `IntegerOverflow`. The `try` is bound to a variable, not passed as an argument, which avoids R-322. A compiled copy also needs a `.test` file in a compiled test folder and `println("PASS")` last.

**Passages.** Orientation, "Numbers": "A numeral converts where it stands" and the paragraph on defaults (`n = 3000000000` is a `ZZ64`); "An expression of numerals alone folds exactly before the checker (P-173)"; "`Number` declares nothing" (`u = 0` for a zero `u: NN32`; `=` between types with no coercion). `tests-writing.md`, "A test program". `compiler.md`, "Traps of the compiled path" (R-1059, R-322) and "The compiler's prelude, until the switch-over". `interpreter.md`, "Natives" (`IntegerOverflow` in both libraries).

## Case 23

**(a) Decision.** The test does not load. A top-level function must not be more specific than a functional method of its name, and `(Circle, Circle)` lies inside `(Shape, Shape)`. The program is invalid. Walk refuses it at load, 'the top-level function is more specific than the functional method'. The compiled checker refuses it too, '... is more specific than the declaration of the functional method'. I declare the body as a functional method of the subtype:

    trait Shape
        blend(self, other: Shape): String = "shapes"
    end
    object Circle(r: RR64) extends Shape
        blend(self, other: Circle): String = "circles"
    end
    object Sq extends Shape end

    run(): () = do
        assert(blend(Circle(1.0), Circle(2.0)), "circles", "two circles")
        assert(blend(Circle(1.0), Sq), "shapes", "a circle and a square")
    end

There is no `override`: the parameter type is narrower than the inherited one, not wider. If the refusal itself needs a test, I first grep the tests for the message. If none asserts it, I add a second program with a `.test` file whose key is `load_exception_matches=(?s).*(more specific than the functional method|more specific than the declaration of the functional method).*`, which holds for walk and for the checker.

**(b) Decision.** The program is valid. `blend(a: Any, b: Any)` is less specific than the functional method, and the rule refuses only a more specific top-level function. Both return `String`, so the Return Type Rule holds too. It loads under walk and compiles on the compiled path, and the test passes on both: `blend(Circle(1.0), 3)` fits only the `Any` declaration and gives `"anything"`, and `blend(Circle(1.0), Sq)` runs the more specific functional method and gives `"shapes"`.

**(c) Decision.** The refusal is right. At each `T`, `Special[\T\]` lies below `Group[\T\]`, and the second parameter is the same `T`. So the function's domain lies strictly inside that of `Group`'s functional method, in the same component. That the function is generic, or that `Group`'s method is abstract, changes nothing. It is not one of walk's wrong refusals for self-typed traits (R-999, R-1221): those concern valid pairs whose domains exclude, and here both declarations fit two `Ring` values. The compiled checker refuses the program with its own message for the same rule. I do not work around walk, and I file no row. I move the body into the subtrait:

    trait Special[\T extends Group[\T\]\] extends Group[\T\]
        blend(self, other: T): String = "special"
    end

`Ring` keeps its own `blend`, so `blend(Ring(1), Ring(2))` is `"ring"`. An object that extends `Special` without its own `blend` should give `"special"`, and I would add one to the test to assert that. The other repair is to give the top-level function a name of its own.

**Path and scope.** Both paths, before and after the switch-over: every pair here is in one component, where walk and the checker both apply the rule. The silent defect R-1425, where the function loads and the paths answer differently, needs a functional method of `FortressLibrary`, so it does not arise here.

**Passages.** Orientation, "Dispatch and overloading": "A top-level function must not be more specific than a functional method of its name, also within one component" (with `Specification/basic/overloading.tex:80-84`) and "Overloads may differ in their static parameters (P-45)". Orientation, "Traits and objects": "`override` widens" and "In a self-typed trait, `self` is the trait met with its parameter (P-146)". `interpreter.md`, "What walk checks" (R-1425, R-999, R-1221). `compiler.md`, "The checker's gaps", "Overloads:". `tests-writing.md`, "Where a test goes, and how it passes" (`load_exception_matches`).
