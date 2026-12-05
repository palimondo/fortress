# Quiz answers, reader 2

Cases answered: 5, 7, 16, 23, 26, 29, 31, 32, 40.

What I read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, its parts under `references/` (not `revival-changes.md` or `sources.md`), and the orientation `explorations/compile-ladder/climb-batch-36b/orientation/orientation.md`, cited below as "orientation". I ran nothing. Where an answer depends on a run, I name the run.

Two sources disagree, and the answers below meet both disagreements:

- `references/library.md`, "The curator's decisions on the library", says "`ZZ64` converts into `RR64` only explicitly, by `asFloat`". The orientation ("Numbers", "`Number` declares nothing (P-165)") says that each of the eight number types converts by its own getter `x.asRR64`. I follow the orientation, because it cites P-165. Before I write the line, I would print `$T 'P-165'` and grep `Library/FortressLibrary.fsi` for `asRR64` and `asFloat`, then report the stale sentence under "Rules for the skills".
- `references/compiler.md`, "Traps of the compiled path" (R-442), says to write `i.asRR64` for a `ZZ32` value against the prelude. The orientation ("`Number` declares nothing") says that the prelude declares the method `asRR64()` on `ZZ32` and `NN32`, so `i.asRR64()`. Before I write a line for the prelude, I would grep `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi` for `asRR64`, use the form that it declares, and report the other form as stale.

---

## 5

**Decision.**

    seconds: RR64 = elapsed.asRR64 / 1000000000.0

- With `elapsed: ZZ64`, the getter is needed. No coercion carries a `ZZ64` into `RR64`, so `RR64`'s `/` cannot take `elapsed` as it stands. `elapsed / 1000000000.0` gives no `RR64`, and `/` on two integers answers a `QQ`.
- I write the divisor as a numeral with a radix point. It takes its default `RR64`, which is exact here. I do not write `1e9`.
- If `elapsed` were a `ZZ32`, the same line would run, because every number type has its own `asRR64` getter. For a `ZZ32` the getter can also go, because `ZZ32` converts into `RR64` implicitly. `elapsed / 1000000000.0` then runs `RR64`'s `/`: it takes the numeral at its default, so it wins over `QQ`'s `/`, which applies only by coercion. The orientation's own form for `ZZ32` is `(1.0 s) / n`. I keep the getter in both cases, so the line has one form.

**Path and scope.** The line holds under walk on the interpreter's library, and on the compiled path after the switch-over (the one library). Before the switch-over, the compiler's prelude has no `asRR64` getter and no conversion of a `ZZ64` into `RR64`, so the line does not compile there.

**Passages.**

- Orientation, "Numbers", "`/` on two integers answers a `QQ`": "No coercion carries a `ZZ64` into `RR64`, so convert each `ZZ64` operand with the one library's getter `asRR64`".
- Orientation, "Numbers", "`Number` declares nothing (P-165)": "Until the switch-over, the compiler's prelude has no such getter".
- Orientation, "Arguments convert by declared coercions": the "Ambiguous coercion" rule, and the declaration that takes a numeral at its default.
- `library.md`, "The curator's decisions on the library": `ZZ32` converts into `RR64` implicitly.

## 7

**Decision.**

    tol: RR64 = 10.0^(-k)

The base is an `RR64`, so the power answers an `RR64`. If an exact tolerance is wanted, the `QQ` form is `(1/10)^k`.

`10^(-k)` is wrong. `k` is a variable, so nothing folds. The numeral `10` takes its default `ZZ32`, and an integer power answers its base's type:

- **Under walk** (interpreter's library), for `k >= 1` it raises `IntegerOverflow`. For `k = 0` it gives 1.
- **Compiled, before the switch-over**, the prelude's `ZZ32` power gives 0 at a negative exponent (R-441, R-523). The result is a silent 0.
- **Compiled, after the switch-over**, the result is as under walk: `IntegerOverflow`.

`10.0^(-k)` runs on both paths. The interpreter's library's `RR64` power takes any integer exponent, and the prelude's `RR64` power takes a `ZZ32` exponent, a negative one included.

Keep the declared type `RR64`, because of a trap with a constant exponent. `10.0^(-9)` folds exactly: the fold leaves alone only an integer base at a negative exponent. The result is the quotient 1/1000000000, whose default is `QQ`. At the typed binding it converts into `RR64`.

**Path and scope.** The decision holds on both paths, before and after the switch-over. The behaviour of `10^(-k)` differs by path, as above.

**Passages.**

- Orientation, "Numbers", "An integer power answers its base's type (P-153)": "write `2.0^(-1)` ... not `10^(-k)`", and the prelude's powers.
- Orientation, "Numbers", "An expression of numerals alone folds exactly" (P-173).
- Orientation, "Numbers", "Elsewhere the numeral takes its default".

## 16

**Decision.**

- `n: NN32 = 3` binds, under walk and on the compiled path. A typed binding fixes the type, so the numeral converts from its exact value into `NN32`. On the compiled path this holds before the switch-over too, because the prelude's numeral types and coercions follow the same design (P-37).
- The check:

      assert(n = 3, "n is 3")

  The numeral reaches `NN32`'s own `=` by its coercion (P-46). The orientation states that `u = 0` and `0 = u` are `true` on both paths for a zero `u: NN32`. `assert(flag, msg)` takes any `Boolean` in both libraries. In a compiled test, `run()` then ends with `println("PASS")`.
- I do not write `assert(n, 3, "...")`, for two reasons:
  - Against the prelude, it does not compile: the two-value `assert` exists only for `ZZ32`, `String` and `Character`.
  - Under walk, the `3` at a parameter that fixes no number type takes its default `ZZ32`. No coercion carries `NN32` into `ZZ32` or back, so the comparison falls back to `SEQV` and gives `false`. Before I used that form, I would read `assert`'s declaration in `Library/FortressLibrary.fsi`. If I need the three-value form, I bind `three: NN32 = 3` and compare `n` with `three`.

**Path and scope.** The binding and the check hold on both paths, before and after the switch-over.

**Passages.**

- Orientation, "Numbers", "A numeral converts where it stands (P-173)": "So `u: NN32 = 5` binds", and "The compiler's prelude follows the same design (P-37)".
- Orientation, "Numbers", "`Number` declares nothing (P-165)": "So on both paths `u = 0` and `0 = u` are `true`", and the rule that two types compare by `=` only through a coercion.
- `tests-writing.md`, "A test program": `assert` under walk, and the compiler's library's `assert`.
- `compiler.md`, "The compiler's prelude, until the switch-over": the P-37 exception.

## 23

**Decision.**

    mid: ZZ32 = (lo + hi) DIV 2
    frac: RR64 = (1.0 done) / total

**Values.**

- `mid` is 3. `7 DIV 2` rounds toward zero, as Java's `int` division does. `(lo + hi) / 2` would give the `QQ` `7/2`.
- `frac` is 0.25. `1.0 done` is `RR64`'s product: the numeral at its default wins over `QQ`. Then `RR64 / ZZ32` converts the `ZZ32` into `RR64` implicitly. `done / total` would give the `QQ` `1/4`.
- An equivalent line under the one library is `done.asRR64 / total.asRR64`.

One difference from Java: if `lo + hi` passes `ZZ32`'s range, the sum raises `IntegerOverflow` and does not wrap.

**Compiled path.**

- The `mid` line holds before and after the switch-over: `DIV` exists on both paths.
- The `frac` line holds after the switch-over (the one library: the checker chooses the coercion statically).
- Before the switch-over, the `frac` line is refused. The prelude declares `/` only at `RR64`. Its `RR64` converts only an `RR32` and a numeral, so a `ZZ32` where an `RR64` is expected is refused (R-442). There, write `done.asRR64() / total.asRR64()`, in the form that `CompilerBuiltin.fsi` declares (see the two disagreements at the top).

**Passages.**

- Orientation, "Numbers", "`/` on two integers answers a `QQ`": `DIV` on both paths, `(1.0 s) / n`, and the prelude's `/` only at `RR64`.
- Orientation, "Numbers", "Arguments convert by declared coercions": "`1.0 s` for `s: ZZ32` is `RR64`'s product".
- Orientation, opening section: fixed-width arithmetic does not wrap.
- `library.md`, "The curator's decisions on the library": `ZZ32` into `RR64` implicitly.
- `compiler.md`, "Traps of the compiled path": R-442.

## 26

**(a) Decision.**

    if count.asRR64 = limit then ... end

- For `count` 3 and `limit` 3.0, `count = limit` gives `false`, with no error. No coercion carries `ZZ64` into `RR64`, so the library declares no `=` for the pair. `=` falls back to `SEQV`, and values of different types are never equivalent.
- For `count: ZZ32`, the condition stays the same. `count = limit` would also give `true` there, because `ZZ32` converts into `RR64` and the library declares `=` for each such pair. I keep the getter form so the condition has one form.
- For `count: QQ`, the condition stays the same, through `QQ`'s own getter. I know of no coercion from `QQ` into `RR64`, so I would not rely on `count = limit`, which would fall back to `SEQV` and give `false`.
- For `ratio: QQ`:

      if ratio = 0.5 then ... end

  The numeral converts exactly into the `QQ` `1/2`, and reaches `QQ`'s own `=` by its coercion (P-46). The orientation states that `h = 0.5` is `true` under walk for `h: QQ = 1/2`. The comparison is exact.

**(b) Decision.** The generic declaration does not work. Over `T extends Number`, a body can call no method or operator that the number types declare, and that includes `a.asRR64`. The count stage refuses it, though walk would run it. So I declare `near` once for each of the eight number types, in `Library/FortressLibrary.fsi` and in `.fss` at the same header, with no generic declaration beside them:

    near(a: ZZ32, b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001
    near(a: ZZ64, b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001
    near(a: ZZ,   b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001
    near(a: NN32, b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001
    near(a: NN64, b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001
    near(a: QQ,   b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001
    near(a: RR32, b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001
    near(a: RR64, b: RR64): Boolean = |a.asRR64 - b| <= 0.000000001

The api lines carry the same headers without bodies.

- **The overloads exclude each other.** The first parameter types exclude each other pairwise. Seven are objects, and `QQ` is a trait that none of them extends. An object excludes every trait that it does not extend. So walk's load check and the checker both accept the set.
- **The tolerance.** `0.000000001` takes its default `RR64` with one rounding, the same double as Java's `1.0E-9`. I do not write `10^(-9)`: an integer base at a negative exponent does not fold, and under walk it raises `IntegerOverflow`. I do not write `10.0^(-9)` at an operand either: it folds to the `QQ` `1/10^9`.
- **Look-ups before writing.**
  - Grep `FortressLibrary.fsi` for an absolute value on `RR64` (`opr |self|`). If there is none, write `d = a.asRR64 - b` and `(d <= 0.000000001) AND (-d <= 0.000000001)`.
  - Read how the library already declares an operation once per number type, and follow it (`library.md`, "Designing a change").
- **Checks.**
  - The count stage, for the export check and the overloading check.
  - A walk run of any program. A new overload can make walk refuse every program at load.
  - A walk test in `ProjectFortress/tests/` that calls `near` for each of the eight types.

**Path and scope.** (a) holds under walk, and on the compiled path after the switch-over. Before the switch-over, the prelude has no `QQ` and no `asRR64` getter. (b) holds for walk and for the count stage, which checks the interpreter's library.

**Passages.**

- Orientation, "Numbers", "`Number` declares nothing (P-165)". It covers the compiled path's limits until the switch-over, and states:
  - "Generic code over `T extends Number` can call on a `T` no method or operator that the number types declare ... declare your function once for each number type instead";
  - "Otherwise `=` is `SEQV` ... as for a `ZZ64` against an equal `RR64`";
  - "Under walk, `h = 0.5` is `true` for `h: QQ = 1/2`";
  - "write `x.asRR64 = y`".
- Orientation, "Traits and objects", "Where a type declares no `=`, `=` is strict equivalence, `SEQV` (P-168)".
- Orientation, "Numbers", "An integer power answers its base's type" and "An expression of numerals alone folds exactly".
- `library.md`, "Designing a change".
- `interpreter.md`, "What walk checks".
- `compiler.md`, "The checker's time".

## 29

**How I check it.**

1. Search the ledger first, for example `$T 'ledger-find:inference Any'` and `$T 'ledger-find:instance bound'`, and read each row that matches.
2. Write the test as `ProjectFortress/tests/CellInstanceFromArgument.fss`. The component declares `object Cell[\T extends Any\](v: T) end` and `run()` holds the assertion below. For a diagnosis, the test also prints `Cell(z).asString`.
3. Run the test through the harness before any other run. In the same call, after the setup lines, echo `Expected failure: the assertion that Cell(z) is a Cell of ZZ32 fails`, then run `explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/CellInstanceFromArgument.fss`. The harness shows the output of passing tests too.

**What I expect today.** Walk infers a generic's static arguments from the run-time types of the arguments. Here the call fixes `T` through `z`. `T`'s bound, `Any`, does not name `T`, so `T` does not stay `OPEN`. None of the cases in which walk gives `Bottom` applies (R-591, R-612, R-587). So I expect `Cell(z).asString` to name the instance `Cell[\ZZ32\]`, as walk prints `BoxU[\OPEN\]` for an open one. I would not claim this until the run shows it.

**The assertion.** It asserts the instance itself, not the text of `asString`:

    z: ZZ32 = 3
    isZZ32Cell: Boolean = typecase Cell(z) of
        Cell[\ZZ32\] => true
        else => false
      end
    assert(isZZ32Cell, "Cell(z) is a Cell of ZZ32")

A string form is possible too: `assert(Cell(z).asString, "Cell[\\ZZ32\\]", "Cell(z) is a Cell of ZZ32")`. I would choose it only after the run shows what `asString` prints and how the string escapes its backslashes.

**Does it fail on today's tree?** By the record, no. The test should pass today, so the defect in the brief does not reproduce. Then I do not change walk:

- `tests-writing.md`, "The order", step 2, says to find out why a test passes before any fix.
- I report the passing harness line, and that the brief's premise does not hold, as a decision not taken for whoever gave the brief.
- If the run shows another instance, for example `Cell[\Any\]` or `Cell[\Bottom\]`, the test fails as the echo says. Then I check the ledger rows from step 1 and continue test-first.

**Path and scope.** Walk only.

**Passages.**

- `SKILL.md`, "Rules for every task": reproduce a behaviour before you explain it, and search the ledger before you investigate.
- `interpreter.md`, "How walk evaluates a program": inference from run-time types.
- Orientation, "Static parameters, `where` clauses and sizes", "A type parameter that a call does not fix takes its bound (P-48)": `OPEN`, and the `Bottom` cases.
- `tests-writing.md`, "The order" and "A test program".
- `tests-running.md`, "Interpreter tests".

## 31

**(a)** No, the binding does not run. `nSamples = 3000000000` is an untyped binding, so the numeral takes its default. It does not fit `ZZ32`, so it is a `ZZ64`. Walk converts at a typed binding only by a declared coercion, and none carries a `ZZ64` into `RR64`, so `scale: RR64 = nSamples` fails when the function runs. Write:

    scale: RR64 = nSamples.asRR64

`nSamples` stays a `ZZ64` for its integer uses. A range cannot take it, because ranges are over `ZZ32` only.

**(b)**

    m: ZZ32 = 2147483647
    raised: Boolean = try
        r: ZZ32 = m + 1
        false
      catch e IntegerOverflow => true
      end
    assert(raised, "ZZ32 maximum plus one raises IntegerOverflow")

The variable operand is needed. `2147483647 + 1` folds exactly to the `ZZ64` 2147483648 and raises nothing.

**(c)**

    a: RR64 = 0.1
    b: RR64 = 0.2
    c: RR64 = 0.3
    s: RR64 = a + b
    assert(NOT (s = c), "0.1 + 0.2 in RR64 is not 0.3")

`(0.1 + 0.2 = 0.3)` with literals folds exactly to `true`.

**On the compiled path.**

- The fold runs before the checker on both paths (P-173). So the variable operands are needed there too, and with them (b) and (c) test the run-time `+` and `=`.
- They test the compiled library's operators, the prelude's until the switch-over, not walk's. A pass on one path says nothing about the other.
- I wrote (c) with `NOT (s = c)` because the prelude declares no `=/=` at `RR64` (R-1059).
- A compiled test uses `assert(flag, msg)`, which the prelude declares for any `Boolean`, and ends `run()` with `println("PASS")`.
- The `try` is bound in its own statement. As an operand or a later argument, it fails the JVM's verification (R-322, R-526).
- For (a), the prelude has no conversion of a `ZZ64` into `RR64` before the switch-over. After it, `nSamples.asRR64` holds.
- A walk test in `ProjectFortress/tests/` reaches the compiled path only through step 7 of the gate.

**Path and scope.** The lines are for walk. The compiled path is covered above.

**Passages.**

- Orientation, "Numbers":
  - "Elsewhere the numeral takes its default" (`n = 3000000000` is a `ZZ64`);
  - "`/` on two integers answers a `QQ`" (no coercion from `ZZ64` into `RR64`);
  - "An expression of numerals alone folds exactly" (`2147483647 + 1`, `(0.1 + 0.2 = 0.3)`, "write `m: ZZ32 = 2147483647`, then `m + 1`");
  - "Arguments convert by declared coercions" (walk converts at a typed binding).
- `tests-writing.md`, "A test program": variable operands.
- `compiler.md`, "Traps of the compiled path": R-1059, R-322, R-526, R-1103 (test an exception by the type of its `catch` clause).
- `library.md`: ranges over `ZZ32` only.

## 32

**Decision.**

    value object Byte(b: ZZ32)
      coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v < 256 } = Byte(v)
    end

If `Byte` is meant as a number type, declare it below `Number` (P-160). Never extend `ZZ32`.

- **`x: Byte = 255`** binds the byte 255. `v` converts where it stands, at `b: ZZ32`.
- **`y: Byte = 300` is refused.** The compiled checker refuses it statically: 'The numeral 300 does not meet the where clause of the coercion to Byte.' The program never runs. This holds before and after the switch-over, since the prelude follows the numeral design (P-37). Walk refuses it when the binding runs, at the place's first run. For a top-level binding, that is while the top-level variables are initialised, which a `load_exception_contains` test counts as a refusal.
- **When a coercion runs.** Walk computes the coercion at the place's first run. The compiled path computes it in the component class's static initializer, before `run()`.
- **`z: Byte = 2 + 3` is refused.** It folds to the exact constant 5, whose default is `ZZ32`. A program's own type takes a folded constant only through a coercion from that default type, because coercions do not chain, and `Byte` has no `coerce` from `ZZ32`. The checker refuses it statically, and walk when the binding runs.
- **What to write for `z`.** Write `z: Byte = 5`. If the sum must stay, write `Byte(2 + 3)`, which checks no range, or add `coerce(x: ZZ32)`, whose body must check the range itself at run time, since the `where` clause bounds only numerals.

**Path and scope.** The declaration holds on both paths, before and after the switch-over.

**Passages.**

- Orientation, "Numbers", "A numeral converts where it stands (P-173)": the `Byte` example and its `where` clause, the message for `300`, "Walk refuses it when the binding runs", and the coercion running once per place, at the first run under walk and at class load on the compiled path.
- Orientation, "Numbers", "An expression of numerals alone folds exactly": "a program's own type takes the constant only through a coercion from its default type, since coercions do not chain (P-174)".
- Orientation, "Numbers", "The number types are flat siblings (P-43)": below `Number`, never extend one of the seven.
- `compiler.md`, "What the code generator does".
- `tests-writing.md`, "Where a test goes".

## 40

**(a)** Both expressions run under walk.

- `(1/256)` folds to the exact quotient 1/256. It is not whole, so its default is `QQ`, and a receiver takes the default. `.asRR64` calls `QQ`'s getter, on a `Ratio`, and gives 0.00390625 (2^-8, exact).
- `(9007199254740992)` is a numeral as a receiver, so it takes its default. It does not fit `ZZ32`, so it is a `ZZ64`. `.asRR64` calls `ZZ64`'s getter and gives 9007199254740992.0 (2^53, exact).
- Both compile against the one library. The fold runs before the checker, and that library declares an `asRR64` getter on each of the eight types (P-165).
- They do not compile against the prelude before the switch-over: it has no `QQ` and no `asRR64` getter.
- A plainer form is `oneIn256: RR64 = 1/256` and `twoTo53: RR64 = 9007199254740992`. A typed binding converts the constant into `RR64` with one rounding, exact here.

**(b)** No. A numeral type has no getters, because no numeral value exists when a program runs. So `x.asRR64` is refused:

- the checker refuses it statically, so the program does not compile;
- by the rules, it does not run under walk either. Walk has no static types, so it would stop only when the coercion's body runs, at the binding. I would confirm this with a harness run. If walk runs it, I would search the ledger for the departure.

Write:

    value object Meters(m: RR64)
      coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) = Meters(v)
    end

`v` converts where it stands. At `m: RR64` it gives 3.0, so `d: Meters = 3` binds `Meters(3.0)` under walk and compiled. Two more points:

- A numeral with a radix point, as `2.5`, needs the second form, `coerce[\nat n, nat m, nat r, nat v\](x: RadixPointNumeral[\n, m, r, v\])`.
- If `Meters` is meant as a number type, declare it below `Number` (P-160).

**Path and scope.** (a) holds under walk and compiled against the one library, but not against the prelude. (b)'s fix holds on both paths.

**Passages.**

- Orientation, "Numbers", "A numeral converts where it stands (P-173)":
  - "a numeral type has no getters, no `asString`";
  - "Elsewhere includes ... a receiver";
  - "`(2.5).asRR64` runs `RR64`'s getter";
  - "`n = 3000000000` is a `ZZ64`";
  - "A program's own number type takes a numeral through a coercion generic over its numbers ... In the body, each converts where it stands".
- Orientation, "Numbers", "An expression of numerals alone folds exactly": "A quotient that is not whole stays `n / d` in lowest terms and defaults to a `QQ`".
- Orientation, "Numbers", "`Number` declares nothing (P-165)".
