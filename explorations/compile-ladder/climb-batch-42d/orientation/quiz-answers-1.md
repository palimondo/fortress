# Quiz answers, reader 1

Read: `CLAUDE.md`; the `fortress-repo` core (`SKILL.md`); its parts `interpreter.md`, `compiler.md`, `library.md`, `tests-writing.md`, `tests-running.md`, `build-and-caches.md`, `records.md`, `exploring.md`, `gate.md`, `session.md`, `specification.md`, `worktrees.md`, `toolchain.md`, `committing.md`; and `climb-batch-42d/orientation/orientation.md` ("the orientation" below). I ran nothing. "The prelude" is the compiler's prelude, which `fortress compile` uses until the switch-over; "one library" is a compile with `FORTRESS_LIBRARY=one`, and every compile after the switch-over.

## Question 4

**Decision.**

| Call | What runs today, walk and compiled | The rule's answer | Departure? |
|---|---|---|---|
| `f(n)` | `"number"` | `"number"` | no |
| `k(5)` | `"nn32"` | `"nn32"` | no |
| `width(1.5)` | `"rr64"` | `"rr64"` | no |
| `g(5)` | `"generic"` | `"nn32"` | yes, silent, R-1017 |
| `h(m, 7)` | `"64 and 32"` | `"both 64"` | yes, silent, R-1628 |

- `f(n)`: `ZZ32` lies below `Number`, so `f(x: Number)` fits without a conversion. A conversion does not change which declaration runs when one already fits, so the coercion `ZZ32` to `ZZ64` is not tried.
- `k(5)`: the default type `ZZ32` fits only `k(x: Any)`, and the numeral's coercion reaches `NN32`, a strict subtype of `Any`. So the more specific declaration runs. This is the rule, not a defect.
- `width(1.5)`: the default `RR64` fits, and `RR32` is a sibling of `RR64`, not a subtype.
- `g(5)`: the generic's declared domain is `Any`, so by the same rule as `k` the `NN32` declaration should run. Both paths run the generic one.
- `h(m, 7)`: beside `m: ZZ64`, the numeral should take `ZZ64`. Both paths give it its default, `ZZ32`.
- `pick(n, m)` runs, at `T = ZZ64`: promotion takes the narrowest type into which both arguments coerce, not the join `Number`. It answers 5 as a `ZZ64`.

To depend on neither defect, fix the numeral's type by a typed binding, which converts exactly on both paths:

    five: NN32 = 5
    g(five)            (*) "nn32"; for the generic one: i: ZZ32 = 5, then g(i)
    seven: ZZ64 = 7
    h(m, seven)        (*) "both 64"; for the other: j: ZZ32 = 7, then h(m, j)

I would file no new row, since both rows exist. I would print them with `facts-extract.sh 'R-1017' 'R-1628'`. If a test must show either case, it asserts the rule's answer as an `XXX` test, unless the row's reproducer already names one.

**Path and scope.** Both paths, before and after the switch-over. Walk chooses the conversion of a value by its run-time type and the checker chooses it statically; here the two agree.

**Passages.** Orientation, "Numbers": "Arguments convert by declared coercions, and a generic call promotes (P-59, P-74)"; "Beside a value of a known type, a numeral at a call takes the value's type (P-46)" with "Silent defect (R-1628)"; "Without such a value, a numeral can run a more specific declaration ..." with "Silent defect (R-1017)". `SKILL.md`, "Fortress as a language", "Numbers are siblings, not a tower".

## Question 5

**Decision.** The lines:

    seconds: RR64 = elapsed.asRR64 / 1000000000.0     (*) (a)
    mid: ZZ32 = (lo + hi) DIV 2                       (*) (b)
    frac: RR64 = (1.0 done) / total                   (*) (c); done.asRR64 / total is the same
    tol: RR64 = 10.0^(-k)                             (*) (d)

| Line | Value of my line | The naive form under walk |
|---|---|---|
| (a) | 3.000000001 | `elapsed / 1000000000.0` is the exact `QQ` 3000000001/1000000000, not a float |
| (b) | 3 | `(lo + hi) / 2` is the `QQ` 7/2 |
| (c) | 0.25 | `done / total` is the `QQ` 1/4 |
| (d) | 0.001 | `10^(-k)` raises `IntegerOverflow` |

- (a) `1e9` does not parse: a numeral has no exponent, by design (R-14, so no row to file). A `ZZ64` converts into `RR64` only by `asRR64`. In `elapsed / 1000000000.0`, `RR64`'s `/` therefore does not apply. `ZZ64` and the numeral both convert exactly into `QQ`, so `QQ`'s `/` is the one that I derive. The passages do not state this case word for word, so I would confirm it with a one-line walk run. In any case the line does not bind to an `RR64`: a `QQ` does not convert into one implicitly, and walk stops when the binding runs.
- (a) with a `ZZ32`: the line need not be the same. `elapsed / 1000000000.0` is then an `RR64` division, because `ZZ32` converts implicitly and the numeral, which cannot be a `ZZ32`, takes its default. The line with `asRR64` also works, so I would keep it for both. (3000000001 itself does not fit a `ZZ32`.)
- (b) `DIV` truncates toward zero, as Java's `/` does. `mid: ZZ32 = (lo + hi) / 2` stops, since a `QQ` does not convert into a `ZZ32`. One difference from Java stays: `lo + hi` raises `IntegerOverflow` where Java wraps.
- (d) At a negative exponent, an integer base other than 1, -1 and 0 raises. The base must be a float.

**Path and scope.** All four hold under walk, and on the compiled path against the one library (with `FORTRESS_LIBRARY=one` now, by default after the switch-over). Against the prelude today:

- (a) is refused: the prelude has no getter `asRR64`, only a method `asRR64()` on `ZZ32` and `NN32`, and none on `ZZ64`.
- (b) holds: `DIV` is declared in each integer type.
- (c) is refused in both spellings: the prelude's `RR64` takes no `ZZ32` value (R-442).
- (d) holds: its `RR64` power takes a `ZZ32` exponent.
- Of the naive forms, `/` on integers is a static error there, and `10^(-k)` gives 0 with no error (R-441, R-523).

I would not add anything to the prelude for this. I would compile with the one library.

**Passages.** Orientation, "Numbers": "A numeral converts where it stands" (no exponent), "Arguments convert by declared coercions" (`x.asRR64`; `1.0 s`), "An integer power answers its base's type (P-153)", "`/` on two integers answers a `QQ`". `library.md`, "The curator's decisions on the library" (`ZZ64` into `RR64` only by its getter). `compiler.md`, "The compiler's prelude, until the switch-over".

## Question 12

**(a) Decision.** The test loads and passes under walk, with an empty or a filled cache, and the compiled checker would accept the program against the one library too. The program is invalid all the same, so I change it.

- Why it is invalid: `FortressLibrary` declares `+` between an array and a number. `Wide` excludes only `String`, so a type could extend both `Wide` and `Number`, and an operand pair could fit both the library's `+` and `Wide`'s with nothing covering the meet. That breaks the Meet Rule (P-160).
- Why walk does not say so: it checks a program's declarations of a name against the library's only where the program itself declares the name two or more times, and then only on a run that analyses the library. Here `opr +` is declared once. The orientation says in general that walk refuses such a program, "fails the Meet Rule"; `interpreter.md` gives the narrower condition, which this program does not meet. A pass here proves nothing about validity (R-342).
- Why the checker does not say so: it accepts such a pair against an operator of `FortressLibrary` (R-918).
- The change:

      trait Wide excludes { String, Number }
          getter big(): ZZ32
          opr +(self, other: Wide): Wide = WideOf(self.big + other.big)
      end

  The assertion that `(WideOf(1) + WideOf(2)).big` is 3 stays. Declaring the operator in the object `WideOf` would also do. The getter's name `big` is also the name of a library functional method. That reserves it for variables and parameters, not for a getter of an unrelated type, so I leave it. I file no new row: R-342 and R-918 hold the two silent acceptances.

**(b) Decision.** The program is not valid. I go by the first run, the refusal.

- `Bag`'s method, over `(Bag, ZZ32)`, is strictly more specific than the top-level one, over `(Any, ZZ32)`, so its result `ZZ32` would have to be a subtype of `String`. It is not: the Return Type Rule is broken. (That the top-level function is the less specific of the two is allowed. Only the result type is wrong.)
- The runs differ because walk checks these operators only on the run that analyses them. The first run left the analysed component in `interpreter_cache/`. The second loaded that entry and skipped the check: the silent defect R-342. Exit 0 with no output is just what a run whose assertions hold looks like.
- The compiled checker refuses the program, on either library, because both declarations are in one component.
- What I do: repair the program, not the cache or walk. Either give the general declaration a result type above `ZZ32`, `opr OTIMES(a: Any, b: ZZ32): Any = "any"`, or give it another name. `Sack OTIMES 3` is 3 stays as the assertion. If the refusal itself is the subject, I put `Name.test` beside the program with `load_exception_matches=(?s).*(<walk's words>|<the checker's words>).*`.
- I judge the test by a run with an empty cache: `COLD_CACHE=1 explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/X.fss`. That also makes walk check the program's two `OTIMES` against any that the library declares. I file no new row.

**Path and scope.** (a) Silent on both paths; the checker's part is about the one library. (b) Walk refuses on the analysing run only; the checker refuses at every compile that checks the program.

**Passages.** Orientation, "Dispatch and overloading": "The Meet Rule reaches the library's operators (P-160)" and its "Silent defects" (R-342, R-918). `interpreter.md`, "What walk checks": "Walk checks a program's declarations of a name against the library's only where the program itself declares the name two or more times ...". `SKILL.md`, "Fortress as a language", "Dispatch is on every argument" (the Return Type Rule). `tests-writing.md`, "Where a test goes, and how it passes". `tests-running.md`, "Interpreter tests" (`COLD_CACHE=1`).

## Question 14

**(a) Decision.**

    if count.asRR64 = limit then ... end

- `count = limit` for a `ZZ64` 3 and an `RR64` 3.0 gives `false`, with no error. No coercion carries either type into the other, so `=` is `SEQV`, and values of different types are never equivalent.
- `count: ZZ32`: `count = limit` is right as it stands, `true` for 3 and 3.0, because `ZZ32` converts into `RR64`. `count.asRR64 = limit` is right too, so one condition can serve.
- `count: QQ`: `asRR64` is needed. Between `QQ` and `RR64` there is no implicit conversion, since neither is exact, so `count = limit` is silently `false`.

The other two:

    if ratio = 0.5 then ... end

    tenth: RR32 = 0.1
    if weight = tenth then ... end

| Condition | By the rule | When run |
|---|---|---|
| `ratio = 0.5`, `ratio: QQ = 1/2` | `true` | `true` |
| `weight = 0.1`, `weight: RR32 = 0.1` | `true` | `false` (R-1628, silent, both paths) |
| `weight = tenth` | `true` | `true` |

- `ratio = 0.5`: the numeral converts exactly into `QQ`, as 1/2. It reaches `QQ`'s own `=`, which is more specific than the `=` over `Any` that would take the default `RR64`. The defect does not show here, because `ratio` has no conversion into `RR64`.
- `weight = 0.1`: the numeral should take `RR32` from the value beside it. Today it takes its default, `RR64`; `weight` is widened, and the `RR32` rounding of 0.1 is not the `RR64` one. The typed binding `tenth` fixes the type.

**Path and scope of (a).** Walk, and the compiled path against the one library. Against the prelude: `ZZ64` has no `asRR64`, there is no `QQ`, and `=` on two `RR32` values overflows the stack at run time (R-528). There I would bind both `RR32` values at `RR64` first (`w: RR64 = weight`, `t: RR64 = tenth`) and compare `w = t`. That widening is exact, so it is right under walk too.

**(b) Decision.** Not the generic form. `Number` declares nothing, so in `near[\T extends Number\]` the checker refuses `a.asRR64`, though walk would run it. Also, `1.0E-9` does not parse. I declare the function once for each number type:

    near(a: RR64, b: RR64): Boolean = |a - b| <= 0.000000001
    near(a: RR32, b: RR64): Boolean = near(a.asRR64, b)
    near(a: QQ, b: RR64): Boolean = near(a.asRR64, b)
    near(a: ZZ, b: RR64): Boolean = near(a.asRR64, b)
    near(a: ZZ64, b: RR64): Boolean = near(a.asRR64, b)
    near(a: ZZ32, b: RR64): Boolean = near(a.asRR64, b)
    near(a: ZZ16, b: RR64): Boolean = near(a.asRR64, b)
    near(a: ZZ8, b: RR64): Boolean = near(a.asRR64, b)
    near(a: NN64, b: RR64): Boolean = near(a.asRR64, b)
    near(a: NN32, b: RR64): Boolean = near(a.asRR64, b)
    near(a: NN16, b: RR64): Boolean = near(a.asRR64, b)
    near(a: NN8, b: RR64): Boolean = near(a.asRR64, b)

- I write all twelve, also for `ZZ32` and `RR32`, which convert into `RR64` by themselves. With the `ZZ64`, `ZZ` and `QQ` declarations present, a `ZZ32` without its own declaration would fit several by coercion alone, and the call could be ambiguous.
- The types are siblings that exclude each other, and every result is `Boolean`, so the overloading rules hold.
- I put the same twelve headers in the api, `Library/FortressLibrary.fsi`, for the export check.
- Before writing, I would grep `Library/` for the name `near`, for how the library writes a family over the number types, and for the getter `asRR64` on each of these types. If the library has a pattern for such a family, I follow it.
- Checks: one walk test in `ProjectFortress/tests/` with a value of each type inside and outside the bound, through `harness-one.sh`; the count stage in the background, `explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`, which must end `#total 0`.

**Path and scope of (b).** The one library: walk now, the checker's count stage now, the compiled path by default after the switch-over. No edit of the prelude.

**Passages.** Orientation, "Numbers": "`Number` declares nothing (P-165)", "Beside a value of a known type ..." with R-1628, "Without such a value ...", "A numeral converts where it stands" (no exponent; `q: QQ = 0.1` is 1/10), "Arguments convert by declared coercions" ("Ambiguous coercion"); "Traits and objects": `SEQV` (P-168). `library.md`, "The curator's decisions on the library" and "Designing a change". `compiler.md`, "Traps of the compiled path" (R-528) and "The compiler's prelude, until the switch-over".

## Question 18

**(a) Decision.** The binding does not run. `nSamples = 3000000000` has no declared type, so the numeral takes its default, `ZZ64`, and the default stays the value's type. A `ZZ64` does not convert into `RR64` implicitly. Walk stops when the binding runs, with a type mismatch, and the checker refuses it statically. I write:

    scale: RR64 = nSamples.asRR64

It gives 3000000000.0 exactly. (With `nSamples = 1000`, a `ZZ32`, the unconverted line would run.)

**(b) Decision.** `n: NN32 = 3` works as written: the declared type fixes the numeral's type, and no cast is needed. The check:

    assert(n = 3, "n is 3")

`3` reaches `NN32`'s own `=` by its coercion. I do not write `assert(n, 3, "n is 3")`. There the numeral stands at a general parameter of `assert`, where it can take its default `ZZ32`, and an `NN32` and a `ZZ32` have no coercion between them, so equal numbers would compare `false`. Also, the prelude declares the two-value `assert` only for `ZZ32`, `String` and `Character`.

**(c) Decision.** Not `2147483647 + 1`: an expression of numerals alone folds exactly and gives the `ZZ64` 2147483648. One operand must be a variable:

    top: ZZ32 = 2147483647
    raised: Boolean = try
            s: ZZ32 = top + 1
            false
        catch e
            IntegerOverflow => true
        end
    assert(raised, "ZZ32 + raises IntegerOverflow at the maximum")

I bind the `try` in a statement of its own, because a `try` as a call's later argument is a `VerifyError` on the compiled path (R-322).

**(d) Decision.** Not `0.1 + 0.2 =/= 0.3`: `(0.1 + 0.2 = 0.3)` folds to `true`. With variables:

    a: RR64 = 0.1
    b: RR64 = 0.2
    assert(NOT ((a + b) = 0.3), "0.1 + 0.2 rounds away from 0.3")
    assert((a + b) = 0.30000000000000004, "0.1 + 0.2")

Beside the `RR64` value, `0.3` takes `RR64`. I use `NOT (... = ...)`, because the prelude has no `=/=` at `RR64` (R-1059).

**Path and scope.** The lines of (b), (c) and (d) hold and test the same thing on the compiled path, against the one library and against the prelude, because:

- the prelude's numeral coercions follow the same rules;
- the fold runs before the checker on both paths, and a variable operand keeps it out;
- I avoided the forms that the prelude lacks: `assert(n, 3, ...)` on an `NN32`, and `=/=` on `RR64`.

(a)'s line holds under walk and against the one library, but not against the prelude, whose `ZZ64` has no `asRR64`. A file in `ProjectFortress/tests/` is a walk test only. For the compiled path I would put the program in `compiler_tests/` with a `.test` file (`tests=`, `link`, `run`) and end `run()` with `println("PASS")`. No assertion message contains "fail", which would turn the walk test red.

**Passages.** Orientation, "Numbers": "A numeral converts where it stands" (`n = 3000000000` is a `ZZ64`; `u: NN32 = 5` needs no cast), "An expression of numerals alone folds exactly before the checker (P-173)" ("A test of run-time arithmetic needs a variable operand"), "`Number` declares nothing" (`u = 0`), and R-1628. `library.md`, "The curator's decisions on the library" (`ZZ64` into `RR64` only by its getter). `tests-writing.md`, "A test program" (`assert`) and "Where a test goes, and how it passes". `compiler.md`, "The compiler's prelude, until the switch-over" and "Traps of the compiled path" (R-1059, R-322).

## Question 23

**(a) Decision.** The test does not load, and the program is invalid. A top-level function must not be more specific than a functional method of its name, also within one component, and `(Circle, Circle)` lies strictly inside `(Shape, Shape)`.

- Walk refuses it at load: 'the top-level function is more specific than the functional method'.
- The compiled checker refuses it too: '... is more specific than the declaration of the functional method'.
- I write the body as a functional method of the subtype, and drop the top-level function:

      object Circle(r: RR64) extends Shape
          blend(self, other: Circle): String = "circles"
      end

  There is no `override`: it adds a narrower overload and replaces nothing, and an `override` that overrides nothing is refused.
- The test asserts:

      assert(blend(Circle(1.0), Circle(2.0)), "circles", "two circles")
      assert(blend(Circle(1.0), Sq), "shapes", "a circle and a square")
      assert(blend(Sq, Circle(1.0)), "shapes", "a square and a circle")

  This is valid and holds on both paths.

**(b) Decision.** Valid. Here the top-level function is the less specific of the two, `(Any, Any)` around `(Shape, Shape)`, and both return `String`, so the Return Type Rule holds. It loads under walk, and it compiles on the compiled path with either library. The test passes: `blend(Circle(1.0), 3)` fits only the top-level one, since 3 is a `ZZ32` and no `Shape`, and gives `"anything"`; `blend(Circle(1.0), Sq)` fits both, and the more specific functional method gives `"shapes"`.

**(c) Decision.** The refusal is right, and I do not touch walk.

- `Special[\T\]` extends `Group[\T\]`. So for each `T`, the function's domain `(Special[\T\], T)` lies strictly inside that of `Group`'s method, `(Group[\T\], T)`.
- Reading `self` as `Group[\T\]` met with `T` (P-146) does not save the pair: `Group` is self-typed, so every value of `Special[\T\]`, which extends `Group[\T\]`, is a `T` already.
- That `Group`'s method is abstract, and that `Ring` has a more specific `blend` of its own, change nothing: the rule is on the pair of the function and `Group`'s method.
- This is not walk's known false refusal (R-999, R-1221). That one needs the trait that declares the method to be self-typed only through another trait, or the method to have static parameters of its own. `Group` declares the method, is self-typed directly, and the method has no static parameters.
- The compiled checker refuses the program with the same rule: '... is more specific than the declaration of the functional method'.
- What I do: make the body a functional method of `Special`. It redeclares the abstract method at its own parameter types, so without `override`:

      trait Special[\T extends Group[\T\]\] extends Group[\T\]
          blend(self, other: T): String = "special"
      end

  `Ring`'s own method then answers `blend(Ring(1), Ring(2))` with `"ring"`. For `"special"`, the test adds `object Band extends Special[\Band\] end` and asserts that `blend(Band, Band)` is `"special"`. If the general function must stay at the top level, it gets a name of its own.
- If the refusal is what the test is for, `Name.test` beside the program holds `load_exception_matches=(?s).*(the top-level function is more specific than the functional method|is more specific than the declaration of the functional method).*`.

**Path and scope.** (a), (b) and (c) are the same on both paths, before and after the switch-over, because each trait is the program's own. Only beside a functional method of `FortressLibrary` do walk and the checker let such a function through (R-1425).

**Passages.** Orientation, "Dispatch and overloading": "A top-level function must not be more specific than a functional method of its name, also within one component"; "Traits and objects": "`override` widens" and "In a self-typed trait, `self` is the trait met with its parameter (P-146)". `interpreter.md`, "What walk checks" (R-999, R-1221, R-1425). `compiler.md`, "The checker's gaps", "Overloads:" and "Inheritance:" (a trait can declare a self-typed trait's method again at the same parameter types). `SKILL.md`, "Fortress as a language", "Dispatch is on every argument" and "Functional methods". `tests-writing.md`, "Where a test goes, and how it passes" (`load_exception_matches`).
