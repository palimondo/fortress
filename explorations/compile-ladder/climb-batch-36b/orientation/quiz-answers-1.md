# Quiz answers, reader 1

Cases: 5, 7, 16, 23, 26, 29, 31, 32, 40. Sources read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, its area parts under `references/` (all except `revival-changes.md` and `sources.md`), and the orientation `explorations/compile-ladder/climb-batch-36b/orientation/orientation.md` (cited below as "orientation"; its sections have the same names as those of `revival-changes.md`).

One disagreement between my sources affects several answers. `references/library.md`, "The curator's decisions on the library", says "`ZZ64` converts into `RR64` only explicitly, by `asFloat`". The orientation, "Numbers", says "Each of the eight number types converts into `RR64` by its own getter, `x.asRR64`" (P-165), and "convert each `ZZ64` operand with the one library's getter `asRR64`". `references/compiler.md` adds "The prelude has no `asFloat`". I follow the orientation, because it cites a POSITIONS entry and library.md's line cites none. Before I wrote the code, I would print `explorations/coordinator/tools/facts-extract.sh 'P-165'` to settle which name is correct, and report library.md's line as one for the skill to correct.

---

## 5. `double seconds = elapsed / 1e9;`

**Decision.**

    seconds: RR64 = elapsed.asRR64 / 1000000000.0

- `/` on two integers answers a `QQ`, so the divisor needs a radix point. `1000000000.0` defaults to `RR64`. I write the numeral out in full because none of my sources shows Fortress's form of `1e9`.
- `elapsed` needs `.asRR64` because no coercion carries a `ZZ64` into `RR64`. Without it, `RR64`'s `/` cannot take `elapsed`. The call would then reach an integer or `QQ` declaration and answer a `QQ`, or stop. So I do not write `elapsed / 1000000000.0`.

For `elapsed: ZZ32`, **the same line works unchanged**, because every number type has `asRR64` (P-165), and I would keep it. Under walk, the shorter `elapsed / 1000000000.0` would also give an `RR64`:
- `ZZ32` coerces into `RR64` implicitly in the interpreter's library;
- among the declarations that apply only by coercion, the one that takes the numeral at its default, `RR64`, runs, as for `1.0 s`.

I keep `.asRR64` anyway. It does not change if the variable's type changes, and it also holds on the compiled path before the switch-over, where a `ZZ32` value at an `RR64` place is refused (R-442).

**Path and scope.** Walk, as asked. The `ZZ64` line needs the getter on both paths. Before the switch-over, the compiled path's prelude declares `/` only at `RR64`.

**Passages.** Orientation, "Numbers": "`/` on two integers answers a `QQ`… For a float, make one operand a float, as `(1.0 s) / n` for `ZZ32` values… No coercion carries a `ZZ64` into `RR64`, so convert each `ZZ64` operand with the one library's getter `asRR64`, as `s.asRR64 / n.asRR64`". Also, from the same section, "Arguments convert by declared coercions…": "If one of them takes the call's numerals at their default, it runs instead: `1.0 s` for `s: ZZ32` is `RR64`'s product". `library.md`, "The curator's decisions on the library": "`ZZ32` and numerals convert into `RR64` implicitly". `compiler.md`, "Traps of the compiled path": "a `ZZ32` value where an `RR64` is expected is refused (ledger R-442). Write `i.asRR64`".

## 7. Tolerance 10^(-k), `k: ZZ32`

**Decision.**

    tol: RR64 = 10.0^(-k)

The base is an `RR64`, so the power is an `RR64` power with an integer exponent, and a negative exponent gives a float. If an exact value were wanted under walk, `((1/10)^k).asRR64` is a `QQ` power. It does not compile before the switch-over, because the prelude has no `QQ`, so I do not write it.

What `10^(-k)` gives (the base `10` takes its default, `ZZ32`, so this is the `ZZ32` power):
- **Under walk:** for `k > 0`, `IntegerOverflow`. A negative exponent of an integer base other than 1 and -1 raises it. For `k = 0`, it gives 1.
- **Compiled path, before the switch-over:** for `k > 0`, it silently gives the `ZZ32` value 0 (R-441, R-523). Bound as `tol: RR64 = 10^(-k)`, it is also a `ZZ32` at an `RR64` place, which the prelude refuses (R-442).
- **Compiled path, after the switch-over:** it uses the interpreter's library, so it raises `IntegerOverflow` as walk does.

**Path and scope.** `10.0^(-k)` holds on both paths, before and after the switch-over. Before it, the prelude's `RR64` power takes a `ZZ32` exponent, a negative one included.

**Passages.** Orientation, "Numbers", "An integer power answers its base's type (P-153)": "At a negative exponent, 1 and -1 give their power, 0 raises `DivisionByZero`, and other bases raise `IntegerOverflow`. For a result that is not an integer, write `2.0^(-1)`… not `10^(-k)`. Until the switch-over… its `RR64` power takes an `RR64` or a `ZZ32` exponent, a negative one included. Its `ZZ32` power gives 0 at a negative exponent for other bases… (R-441, R-523)". Also P-46 ("A numeral can run a more specific declaration…"): the numeral `10` runs the declaration that fits its default type. The sibling `RR64` declaration is not more specific.

## 16. `n: NN32 = 3`, then check that `n` is 3

**Decision.** The binding works on both paths. A typed binding is a place that fixes a type, and every number type has a coercion from the numeral type, so `3` converts exactly into `NN32`. I keep `n: NN32 = 3`.

The check:

    assert(n = 3, "n is 3")

- The numeral `3` reaches `NN32`'s own `=` through its coercion (P-46), so `n = 3` is `true` on both paths.
- I do not write `assert(n, 3, "n")`:
  - under walk, the two-value `assert` gets the numeral at a parameter that fixes no type, so it is a `ZZ32`. `assert` compares by `SEQV` unless the type extends a `FortressLibrary` trait that declares `=` (R-807), and values of different types are never `SEQV`.
  - the compiler's library declares the two-value `assert` only for `ZZ32`, `String` and `Character`.
- The one-value `assert(flag, msg)` takes any `Boolean` on both paths.

**Path and scope.** Both paths, before and after the switch-over. The prelude follows the orientation's numeral design (P-37).

**Passages.** Orientation, "Numbers", "A numeral converts where it stands (P-173)": "A place fixes a type when its declared type has a coercion from the numeral type… Such places are a typed binding… So `u: NN32 = 5` binds". "`Number` declares nothing (P-165)": "A numeral reaches a number type's own `=` by its coercion (P-46). So on both paths `u = 0` and `0 = u` are `true`… for a zero `u: NN32`". `tests-writing.md`, "A test program": the bullet on `assert` and `SEQV` (R-807), and the compiler's library's `assert` forms. `compiler.md`, "The compiler's prelude…": "its numeral types and coercions follow `revival-changes.md`, 'Numbers'" (P-37).

## 23. `int mid = (lo + hi) / 2;` and `double frac = (double) done / total;`

**Decision.**

    mid: ZZ32 = (lo + hi) DIV 2
    frac: RR64 = done.asRR64 / total.asRR64

- At `lo = 2` and `hi = 5`, `mid` is 3. `DIV` answers its operands' type and rounds toward zero, as Java's `int` `/` does, negative values included.
- `(lo + hi) / 2` would be the `QQ` `7/2`. Binding it at `ZZ32` would be refused.
- One difference from Java remains: if `lo + hi` overflows, Fortress raises `IntegerOverflow` where Java wraps.
- At `done = 1` and `total = 4`, `frac` is `0.25`.
- Under walk alone, the orientation's form `(1.0 done) / total` also gives 0.25. `1.0 done` is `RR64`'s product, and `total` then coerces into `RR64`.
- `done / total` would be the `QQ` `1/4`.

**Path and scope.**
- `mid` holds on both paths, since `DIV` works on both.
- I chose the `asRR64` form of `frac` because it also holds on the compiled path before the switch-over.
- Before the switch-over, the prelude converts into `RR64` only an `RR32` or a numeral, so `(1.0 done) / total` is refused there (R-442). After the switch-over, both forms hold.
- A compiled `/` on two integers is a static error before the switch-over: the prelude declares `/` only at `RR64`.

**Passages.** Orientation, "Numbers", "`/` on two integers answers a `QQ`": "So `7 / 2` is `7/2`, not 3. Truncate with `DIV`, on both paths. `DIV` answers its operands' type and rounds toward zero. For a float, make one operand a float, as `(1.0 s) / n`… Until the switch-over, the compiler's prelude declares `/` only at `RR64`". Also SKILL.md, "Fortress as a language": "Overflow raises `IntegerOverflow`". `compiler.md`, "Traps of the compiled path": "Until the switch-over, `RR64` converts only an `RR32` and a numeral… Write `i.asRR64` for a `ZZ32` value `i`" (R-442).

## 26. Comparisons across number types

**(a) Decision.**

    if count.asRR64 = limit then ... end

- `count = limit`, for a `count` of 3 and a `limit` of 3.0, gives **`false`**, with no error. No coercion carries a `ZZ64` into `RR64`, so no `=` is declared for the pair. `=` falls back to `SEQV`, and values of different types are never equivalent.
- `count.asRR64 = limit` rounds the `ZZ64` to a double first, as Java's `long == double` does.
- For `count: ZZ32` and for `count: QQ` I keep **the same condition**, because each of the eight number types has `asRR64`. For a `ZZ32`, bare `count = limit` would also answer `true` under walk: a coercion carries `ZZ32` into `RR64`, and the library declares `=` for each such pair. For a `QQ`, none of my sources says whether a coercion carries it into `RR64`, so the bare form could fall back to `SEQV` and answer `false`. The `asRR64` form does not depend on either.

The `ratio` condition:

    if ratio = 0.5 then ... end

The numeral `0.5` reaches `QQ`'s own `=` through its coercion, exactly as `1/2` (P-46, P-76, P-172). So for `ratio` = 1/2 it is `true` under walk. The comparison is exact, not a float comparison. The departure R-1016, a numeral beside a variable declared `Any`, does not apply, because `ratio` is declared `QQ`.

**(a) Path and scope.** Walk, as asked. The `QQ` lines are walk-only before the switch-over, because the prelude declares no `QQ`.

**(b) Decision.** I do not write the generic. `Number` declares nothing, so in `near[\T extends Number\](a: T, b: RR64)` the checker, and so the count stage, refuses `a.asRR64` on a `T`. Walk would run it, since it dispatches on the run-time value, but the count stage would not pass. I declare `near` once for each number type, in `Library/FortressLibrary.fsi` at these headers and in `Library/FortressLibrary.fss` with these bodies:

    near(a: RR64, b: RR64): Boolean = ((a - b) <= 0.000000001) AND ((b - a) <= 0.000000001)
    near(a: RR32, b: RR64): Boolean = near(a.asRR64, b)
    near(a: ZZ32, b: RR64): Boolean = near(a.asRR64, b)
    near(a: ZZ64, b: RR64): Boolean = near(a.asRR64, b)
    near(a: ZZ,   b: RR64): Boolean = near(a.asRR64, b)
    near(a: NN32, b: RR64): Boolean = near(a.asRR64, b)
    near(a: NN64, b: RR64): Boolean = near(a.asRR64, b)
    near(a: QQ,   b: RR64): Boolean = near(a.asRR64, b)

- I write the tolerance `0.000000001`, a numeral with a radix point that converts with one rounding at the `RR64` operand. None of my sources shows the `1.0E-9` form.
- I parenthesise each comparison, because precedence is partial.
- The parameter types are sibling number types, so the eight declarations exclude each other pairwise:
  - each of the seven value objects excludes every trait that it does not extend, `QQ` among them;
  - for the numeral case, a numeral argument runs its default type's declaration.

Steps:
1. Following `library.md`, "Designing a change", I would first look at how the library declares a per-type family, such as the low-bits functions on each fixed-width type, and follow its layout.
2. Look for ledger rows: `facts-extract.sh 'ledger-find:near'` and `python3 explorations/coordinator/tools/ledger.py find --cites Library/FortressLibrary.fss`.
3. Write the walk test `ProjectFortress/tests/NearNumberTypes.fss`. It asserts `near` at a value of each of the eight types, with `true` and `false` cases.
4. See the test fail through `harness-one.sh` with an `Expected failure:` line: `near` is undefined.
5. Make the edit, then see the test pass. Run it with `COLD_CACHE=1`, because a new overload can make walk refuse every program at load.
6. Run the count stage, in the background, for `#total 0`: `explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`. It also runs the export check on the `.fsi` header against the `.fss` header.
7. Run `ant testOneLibrary`, since `FortressLibrary` is one of the fourteen components.
8. Run the demo driver once, since the edit changes the interpreter's library.

**(b) Path and scope.** The interpreter's library. That means walk now and, through the count stage, the compiled checker against the one library. Compiled programs use it only after the switch-over.

**Passages.** Orientation, "Numbers", "`Number` declares nothing (P-165)": "Each of the eight number types converts into `RR64` by its own getter, `x.asRR64`. Generic code over `T extends Number` can call on a `T` no method or operator that the number types declare, this conversion among them. Two numbers of different types compare by `=` only where a coercion carries one into the other… Otherwise `=` is `SEQV`… and answers `false` without an error, as for a `ZZ64` against an equal `RR64`… Under walk, `h = 0.5` is `true` for `h: QQ = 1/2`. To compare values across types at known types, write `x.asRR64 = y`… In generic code over `T extends Number`, declare your function once for each number type instead." Also the orientation, "Where a type declares no `=`… (P-168)": values of different types are never equivalent. `library.md`, "Designing a change", on api headers, the export check and the step for `FortressLibrary`. `interpreter.md`, "What walk checks": a library edit that "adds an overload" can stop every program at load. `tests-running.md`, "Outside the gate": run the demo driver after an edit of the interpreter's library.

## 29. Does walk make `Cell[\ZZ32\]` for `Cell(z)` today?

**Decision.** I check by running before I explain or change anything.

1. Look in the record first:
   - `facts-extract.sh 'ledger-find:infer*'` and `'ledger-find:OPEN'`;
   - `'P-48'`, the rule that a type parameter which a call does not fix takes its bound;
   - a title query on generic inference in FACTS.
2. Write the test `ProjectFortress/tests/GenericObjectArgInstance.fss`:

       component GenericObjectArgInstance
       export Executable

       (* A generic object's constructor takes its static argument from its argument's type. *)
       object Cell[\T extends Any\](v: T) end

       run(): () = do
           z: ZZ32 = 3
           c = Cell(z)
           isZZ32: Boolean = typecase c of
               Cell[\ZZ32\] => true
               else => false
             end
           assert(isZZ32, "Cell(z) is a Cell[\ZZ32\]")
       end

       end

   I test the instance with a `typecase`, because generics are invariant. I do not use two overloads at `Cell[\ZZ32\]` and `Cell[\Any\]`: walk refuses overloads on two instantiations of one generic type (R-416). I do not use a string comparison of `asString`, whose printed form I would have to guess.
3. Run it through `harness-one.sh`, the first run of the program, in a Bash call that first echoes an `Expected failure:` line.
4. Then run a probe under `tmp/`, not in the original tree, that prints `Cell(z).asString` with `bin/fortress`, to see the instance as walk prints it.

What I expect today: from my passages, walk already makes **`Cell[\ZZ32\]`**.
- Walk infers a generic call's static arguments from the arguments' run-time types, and here `z` fixes `T` from below at `ZZ32`.
- The bound `Any` does not name `T`, so `T` does not stay `OPEN`.
- None of the cases where walk still gives `Bottom` applies: two unrelated bounds (R-591), a bound only from above that names another parameter (R-612), and a parameter that only a function expression's result fixes (R-587).
- The load check refuses `f[\T extends Any\](x: T)` only for an overloaded function, and `Cell` is not overloaded.

So I expect `Cell(z).asString` to print the instance with its static argument, as in the orientation's `BoxU[\OPEN\]`, that is `Cell[\ZZ32\]`, and I expect **the assertion to pass on today's tree**. If it passes:
- the brief's premise does not hold, and I do not change walk. "If the test passes… find out why and correct it before you make the fix."
- I report it to the caller with the harness's passing line and the probe's output, as a decision not taken: keep the test as a plain gated test with no fix, or drop the task.

If it fails, the run shows today's instance, which I then report. The fix belongs in walk's inference (`interpreter/evaluator/EvaluatorBase.java`, `inferAndInstantiateGenericFunction`), and the test then passes after the fix.

**Path and scope.** Walk only. The question and the fix are both walk's inference.

**Passages.** SKILL.md, "Rules for every task": "Reproduce a behaviour before you explain it", and look for ledger rows before you investigate. Orientation, "Static parameters…", "A type parameter that a call does not fix takes its bound… (P-48)": the `OPEN` case and the three `Bottom` cases (R-591, R-612, R-587). `interpreter.md`, "How walk evaluates a program": "At a call of a generic function, walk infers the static arguments from the run-time types of the arguments". `interpreter.md`, "What walk checks": the refusal of an overloaded `f[\T extends Any\](x: T)`, and R-416. `tests-writing.md`, "The order", step 2: "If the test passes, or fails another way, find out why and correct it before you make the fix", and "A test that comes with no fix has no failing run: see it pass through the harness."

## 31. A walk test for a change to the number types

**(a) Decision.** **The binding does not run.**
- `nSamples = 3000000000` is untyped, so the numeral takes its default. The value does not fit `ZZ32`, so `nSamples` is a `ZZ64`.
- No coercion carries a `ZZ64` into `RR64`, so walk refuses `scale: RR64 = nSamples` when the function runs, as a type mismatch at the binding.

I write:

    nSamples: ZZ64 = 3000000000          (* or leave it untyped: it is a ZZ64 either way *)
    ...
    scale: RR64 = nSamples.asRR64

I do not declare `nSamples: ZZ32`. The numeral is outside `ZZ32`'s range, and walk refuses a top-level binding so with 'Type mismatch binding'.

**(b) Decision.** The test needs a variable operand. `2147483647 + 1`, numerals alone, folds exactly to the `ZZ64` 2147483648 before the run, and raises nothing.

    m: ZZ32 = 2147483647
    raised: Boolean = try
        r: ZZ32 = m + 1
        false
      catch e IntegerOverflow => true
      end
    assert(raised, "ZZ32 addition at the maximum raises IntegerOverflow")

- The test identifies the exception by the type of the `catch` clause, not by `e SEQV IntegerOverflow`.
- The binding has a declared type, and its branches end in booleans, not numerals.

**(c) Decision.** Again a variable operand. `0.1 + 0.2 = 0.3` with numerals alone folds exactly and is `true`.

    a: RR64 = 0.1
    b: RR64 = 0.2
    assert(NOT (a + b = 0.3), "RR64 addition rounds: 0.1 + 0.2 is not 0.3")

**Compiled path.** Yes, (b) and (c) test the same thing there.
- The fold runs before the checker on both paths, so the variable operands are needed on both, and with them the arithmetic runs at run time in `ZZ32` and `RR64`.
- I chose forms that compile before the switch-over:
  - the one-value `assert(flag, msg)`, since the prelude's two-value `assert` takes only `ZZ32`, `String` and `Character`;
  - `NOT (… = …)` rather than `=/=`, since the prelude has no `=/=` at `RR64` (R-1059);
  - the `catch` clause's type to identify the exception, since compiled, `e SEQV IntegerOverflow` is `false` (R-1103);
  - a typed `try` binding, since R-1074 is a `try` ending in numerals at an untyped binding.
- In (a), `nSamples.asRR64` is the one library's getter (P-165). My sources say only that the prelude has `asRR64` on `ZZ32`. So I would not claim that line compiles before the switch-over without trying it.

**Path and scope.** The test is a walk test, gated in `ProjectFortress/tests/`. The compiled path reaches it only through the gate's step 7.

**Passages.** Orientation, "Numbers":
- "Elsewhere the numeral takes its default: `ZZ32`, or `ZZ64` or `ZZ` where its value does not fit… So `n = 3000000000` is a `ZZ64`… The default stays the value's type";
- "No coercion carries a `ZZ64` into `RR64`";
- "a top-level binding gives 'Type mismatch binding'";
- "An expression of numerals alone folds exactly before the checker, on both paths (P-173)… So `2147483647 + 1` is the `ZZ64` 2147483648, not an `IntegerOverflow`, `(0.1 + 0.2 = 0.3)` is `true`… A test of run-time arithmetic or concatenation needs a variable operand: write `m: ZZ32 = 2147483647`, then `m + 1`".

`tests-writing.md`, "A test program": the variable operand, and the forms of `assert`. `compiler.md`, "Traps of the compiled path": R-1059, R-1103 and R-1074.

## 32. `value object Byte(b: ZZ32)` written as numerals

**Decision.**

    value object Byte(b: ZZ32)
        coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v < 256 } = Byte(v)
    end

- `x: Byte = 255` binds the byte 255. `v` is the numeral's digits read as an integer in its radix, so its value. In the body, `v` converts where it stands, at `b: ZZ32`.
- Where and when `300` is refused:
  - **On the compiled path**, the checker refuses it statically, at compile time: 'The numeral 300 does not meet the where clause of the coercion to Byte.'
  - **Under walk**, it is refused when the binding runs: at the binding's first run, inside `run()`, or while the top-level variables are initialised if the binding is top-level. A walk test of a top-level refusal is a `.test` with `load_exception_contains`. A compiled test of it is a compile test with `compile_err_contains=The numeral 300 does not meet the where clause of the coercion to Byte`.
- Compiled, the coercion of `255` runs once for its place, in the component class's static initializer, before `run()`. Walk computes it at the place's first run and reuses it.

`z: Byte = 2 + 3` **does not bind**:
- `2 + 3` folds to one exact constant, 5, whose default type is `ZZ32`.
- A program's own type takes a folded constant only through a coercion from its default type, because coercions do not chain, and `Byte` declares only the numeral coercion.
- The checker refuses it statically, and walk refuses it when the binding runs: a `ZZ32` at a `Byte` binding, with no coercion.

I write `z: Byte = 5`. A `coerce(x: ZZ32)` would make it bind, but it would also take run-time `ZZ32` values, which the `where` clause cannot bound statically, so I do not add one.

**Path and scope.** Both paths, before and after the switch-over. The prelude follows the numeral design (P-37).

**Passages.** Orientation, "Numbers":
- the paragraph "Write a numeral type only as the parameter type of a coercion…", which gives exactly this declaration and these refusals: "So `Byte`'s body is `Byte(v)`… The checker refuses statically a numeral that breaks it, as `300` here… Walk refuses it when the binding runs… The coercion gives one value for each place where the numeral is written: walk computes it at the place's first run, the compiled path when the class loads, before `run()`… (P-176)";
- "An expression of numerals alone folds…": "a program's own type takes the constant only through a coercion from its default type, since coercions do not chain (P-174). So `h: Half = 10/20` needs `coerce(q: QQ)`; a numeral coercion is not enough."

`compiler.md`, "What the code generator does": the static initializer. `tests-writing.md`: `load_exception_contains`, and the `XXX` and compile-test keys.

## 40. Two conversions into `RR64`

**(a) Decision.** **Both expressions run under walk, and both compile against the one library.**
- `(1/256).asRR64`: `1/256` is numerals alone. It folds to the exact quotient `1/256`, which is not whole, so it defaults to a `QQ`. A receiver fixes no type, so it keeps that default, and `.asRR64` calls **`QQ`'s** getter. It gives `0.00390625`, which is exact, since 1/256 is a power of two.
- `(9007199254740992).asRR64`: the numeral does not fit `ZZ32` and fits `ZZ64`, so as a receiver it defaults to **`ZZ64`**, and `.asRR64` calls `ZZ64`'s getter. It gives `9007199254740992.0`, written `9.007199254740992E15`. That is exact, since 2^53 is representable.

I keep them. A plainer equivalent is a typed numeral, `x: RR64 = 0.00390625`, which converts with one rounding, here exact.

They do **not** compile against the compiler's prelude before the switch-over: it declares no `QQ`, and my sources do not show that its `ZZ64` has `asRR64`. That does not matter for a walk test.

**(b) Decision.** The binding **does not work as written**.
- A numeral type has no getters, because no numeral value exists when a program runs.
- So `x.asRR64` in the coercion's body is refused by the checker statically, and the program does not compile.
- Under walk, I would not rely on it: the rules give the numeral parameter no getter. If it mattered, I would run it to see the failure.

I write the body from the numeral's number, which converts where it stands:

    value object Meters(m: RR64)
        coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) = Meters(v)
    end

`v` at the parameter `m: RR64` converts into `RR64` from its exact value, so `d: Meters = 3` binds `Meters(3.0)`. This runs under walk and compiles, on both paths.

**Path and scope.** (a) Under walk and against the one library: before the switch-over with `FORTRESS_LIBRARY=one`, or after it. (b) Both paths.

**Passages.** Orientation, "Numbers":
- "A numeral converts where it stands (P-173)": "No numeral value exists when a program runs, so a numeral type has no getters, no `asString` and no `=` with a number type";
- "Elsewhere the numeral takes its default… Elsewhere includes… a receiver… `(2.5).asRR64` runs `RR64`'s getter";
- "A quotient that is not whole stays `n / d` in lowest terms and defaults to a `QQ`";
- "In the body, each converts where it stands, into the type that its place fixes… So `Byte`'s body is `Byte(v)`";
- "`Number` declares nothing (P-165)": "Each of the eight number types converts into `RR64` by its own getter, `x.asRR64`".

Also the orientation, "Numbers": "The compiler's prelude declares no `QQ`". On `asFloat` against `asRR64`, see the note at the top.
