# What the revival changed in the team's Fortress

This part gives the rules of revived Fortress where they differ from the team's Fortress and from Java, Scala, Haskell or Julia. A rule holds on both paths unless it names one. A sentence that gives a POSITIONS entry (P-N) states a rule that the curator set in that entry. A sentence without one states a fact of the tree. Build on it, unless the passage calls it a defect. To cite such a fact, cite the code or a test that shows it, not a POSITIONS entry.

The team's later decision wins over its earlier one (P-26). The type papers (`Papers/`) therefore win over the Working Draft, and the revival revises `Specification/` to follow them. The Working Draft is the unrevised specification, in `Specification-1.0-frozen/`. Do not copy its examples that the revised specification, `Specification/`, marks "Not allowed": they break the exclusion rule (P-97). An old note of the team, a team test and your training can be right about the team's walk and wrong here.

A path that departs from a rule here has a defect. Where the two paths differ, the difference is a defect, not a rule (P-180). Record or fix it as `tests-writing.md`, "How a defect is recorded", says. If neither a rule here nor the record settles a case, explore it. A program that one path accepts is not proven valid. Walk's load check also refuses some valid programs. If walk refuses a program, find the case in `interpreter.md`, "What walk checks", before you change the program or walk.

A ledger row (R-N) is a row of the gap ledger. It holds a defect, a limit of the design, or a case that no rule decides yet. A FACTS entry (F-N) cited in place of a row names a known defect too. When you test such a defect, write the test as for a row, and cite the entry. A passage marked "Silent defect" names a defect that gives no error on at least one path.

The rules hold for the one library, which walk runs and `fortress compile` reads with `FORTRESS_LIBRARY=one`. Until the switch-over, a compile without the variable checks against the compiler's prelude. The prelude lacks some rules of "Numbers" and "Traits and objects". It declares no `QQ`, no `Index` and no `=` over `Any`, and it declares `/` only at `RR64`. `compiler.md`, "The compiler's prelude, until the switch-over", lists the gaps. Do not fix them in the prelude.

## Dispatch and overloading

**Overloads may differ in their static parameters (P-45).** An example is `ident[\T extends Shape\](x: T): T` beside `ident[\T extends Round\](x: T): T`. A declaration's declared domain is the set of argument types that its parameter types accept at some instantiation within their bounds. The overloading rules of `SKILL.md` apply to declared domains. The more specific declaration's return type must be a subtype of the other's at every instantiation that the argument types allow. The most specific declaration runs, whatever the order of the declarations: not the first case written, as in a Scala or Haskell match.

**Where declarations have static parameters, exclusion is read over the whole tuple of parameter types (P-152).** Two instantiations of a generic type share no value. For example, `o[\T\](x: P[\T\], b: Box[\T\])` beside `o[\T\](x: Q[\T\], b: Box[\T\])` is valid where `P[\T\] excludes { Q[\T\] }`. `interpreter.md`, "What walk checks", gives the detail.

**A top-level function must not be more specific than a functional method of its name, also within one component** (`Specification/basic/overloading.tex:80-84`, `Specification/basic/components/source-code.tex:264-265`). For example, the checker refuses a top-level `opr +(a: V, b: V)` for a subtype `V` of a trait `S` that declares `opr +(self, other: S)`. The checker says 'is more specific than the declaration of the functional method'. Beside a trait of the same component, walk refuses it at load: 'the top-level function is more specific than the functional method'. If another rule also refuses the function, walk gives that rule's message. Declare the function's body as a functional method of the subtype, or give the function its own name. **Silent defect (R-1425):** beside a functional method of `FortressLibrary`, such as `Vector`'s `+`, walk loads such a function and the checker accepts it. A call then runs the method under walk and the function on the compiled path.

**Two functional methods with equivalent parameter types are duplicates, wherever `self` stands.** Both paths also refuse these (P-149):

- a trait that declares one method both abstract and with a body at the same parameter types;
- an object that inherits an abstract functional method from one trait and its body from another, where neither trait extends the other. The object does not declare the method itself. Scala's linearization accepts it.

**The Meet Rule reaches the library's operators (P-160).** The Meet Rule asks for a declaration that covers the meet of two overloads that neither exclude each other nor lie one inside the other. An abstract functional method counts as an overload too, so the checker refuses `h(self): ZZ32` in a trait `S` beside `h(x: String): ZZ32`. `FortressLibrary` declares `+`, `-`, `MIN` and `MAX` between an array and a number. A program's trait with its own functional operator of these overlaps the library's, because a type can extend both the trait and `Number`. Walk refuses such a program at load, "fails the Meet Rule", but not on every run ("Silent defects", below). Do one of these:

- declare the trait `excludes { Number }`;
- if the trait extends `Number`, declare it `excludes { HasRank }`, the trait that arrays extend;
- declare the operator in an object.

**Silent defects:** walk refuses two operators that break the Meet Rule or the Return Type Rule only on the run that analyses their component. A run that reads the component from the cache loads them, as a second run of the same program does. If one of the two is the library's, every run whose cache already holds the library's entries loads them (R-342). `interpreter.md`, "What walk checks", gives the detail. The checker refuses such a pair in one component. It accepts the pair if one of the two is `FortressLibrary`'s (R-918).

## Traits and objects

**Silent defect (R-416): walk runs a type that breaks the exclusion rule (P-43, P-97).** Only the compiled checker refuses a type that extends two instantiations of one generic trait.

**`override` widens.** An `override` overrides an inherited declaration only if the inherited parameter types are strictly narrower than its own. To replace one at its own parameter types, declare it again without `override`. An `override` in a trait also overrides in every type below it. The overriding return type must be a subtype. Both paths refuse an `override` that overrides nothing, so under walk a Java-style `override` in the library stops every program.

**A `comprises` clause lists types that hold every value of the trait (P-60).** Unlike Java's `permits`, the clause need not name each direct subtype. **Bodies define an inherited abstract method where their parameter types lie at or below the method's and together cover them (P-147).** `interpreter.md`, "What walk checks", gives both.

**In a self-typed trait, `self` is the trait met with its parameter (P-146).** A trait `T` is self-typed if both conditions hold:

- `T` has no `comprises` clause, or one that lists only `...`;
- `T` has a parameter `X` bounded by `T[\X\]`, or by `U[\X\]` for a self-typed trait `U` that `T` extends.

In `T`'s bodies, `self` has the intersection type of `T[\X\]` and `X`. So `floor(self): I = self` in `Integral[\I extends Integral[\I\]\]` needs no cast, unlike `this` in Java's `Comparable<T>`. The checker refuses a type that extends `T[\A\]` and is not an `A`. **Silent defect (R-893):** walk runs such a type.

**An indexed type's index parameter is bounded by `Index` (P-156).** An indexed type is one whose values take a subscript, as `a[i]`, and its index parameter gives the type of `i`. Write `I extends Index` in the library, and in a generic of your own that runs under walk or is checked against the one library. Without the bound, walk runs the code, since it checks no static types, but the checker refuses it. Of the integer types, only `ZZ32` extends `Index`. Unlike in the Working Draft, a tuple of `Index` types is an `Index`, so `m[i, j]` passes one index. `library.md` gives the details.

**Where a type declares no `=`, `=` is strict equivalence, `SEQV` (P-168).** Two of the library's numbers compare by value instead, however their variables are typed ("Numbers", below). `SEQV` is spelled `≣`, `SEQV` or `===`. On both paths, `SEQV` compares in this way:

- values of different types are never equivalent;
- a value object compares field by field, a tuple element by element, an integer, a character or a boolean by value, and a float by its bits;
- a reference object, a string among them, is equivalent only to itself;
- a function may be found unequal to another that behaves the same.

Two string literals of one text are one object (P-171). `≡` (`EQV`) and `≢` (`NEQV`) are logical equivalence and its negation on booleans, and a type error on other values. So for a value object `V` without its own `=`, `V(s) = V(t)` is `false` for equal strings from two computations, unlike a Scala case class. Give the value object an `=`, or compare the parts. A string's `=` compares text. The library declares `=` on pairs and triples only, a limit of its design (R-923), so `(s, 1, 2, 3) = (t, 1, 2, 3)` is `false`. Compare the elements, or write nested pairs and triples, as `(s, (1, 2, 3)) = (t, (1, 2, 3))`.

**Pairs, triples and lists are ordered only where their element types are (P-154).** `library.md` gives the bounds.

## Static parameters, `where` clauses and sizes

**A type parameter that a call does not fix takes its bound, narrowed by the call's expected type (P-48).** Suppose that no declaration of `f` applies to `f(g(x))` with `g(x)` at the type that it has without an expected type. Then `g(x)` takes each declaration's parameter type at that position as its expected type, one declaration at a time (P-51). So for `takesBox64(b: BoxT[\ZZ64\])`, `takesBox64(mk())` instantiates `mk[\T\](): BoxT[\T\]` at `ZZ64`. `compiler.md`, "The checker's gaps", "Inference:", gives the detail.

**Sizes are compared by their written form after numeral arithmetic (P-55):** `2 3` is `6`, but `s0 s1` is not `s1 s0`. `compiler.md`, "The checker's gaps", "Sizes:", gives the detail.

**Four `where` forms are built (P-151):**

- conditional extension: an `extends` entry under a `where` clause that binds no variable and states only constraints of the form `T extends SomeTrait`. The type extends the parent only where the constraints hold;
- a function's or method's condition on its own static parameters, or a method's on its trait's, checked at the call;
- a `where`-clause variable in a `comprises` clause, as `E` in `AnyList comprises List[\E\] where [\E\]`;
- a size condition or equation, as `b <= 4` in `where { b <= 4 }`, checked wherever its sizes are numerals once the static arguments are known. The checker checks it at a type's use, at a coercion and at a call. Walk checks it where it instantiates the generic type or function.

`compiler.md`, "The checker's gaps", gives the detail. **Silent defects:**

- the checker reads an `extends` entry under any other `where` clause as unconditional (F-255);
- walk and the compiled runtime apply a conditional extension at every instantiation (R-774);
- walk runs a dotted call that breaks a method's `T extends SomeTrait` constraint (R-777, R-1313).

## Numbers

**The number types are flat siblings (P-43).** Every built-in number type but `QQ` is a value object (P-178). `QQ` is a trait whose values are the value object `Ratio` (P-166). Declare a program's own number type below `Number` (P-160). If it is a trait with its own `+`, see "The Meet Rule reaches the library's operators". No type can extend one of these value objects. Walk says 'Attempt to extend object type ZZ32', the checker 'Invalid type in extends clause: ZZ32'.

**The team's `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` do not exist.** Each is undefined: 'Float is undefined.' Write `ZZ32` for `Int`, `ZZ64` for `Long`, `RR64` for `Float`, `ZZ` for `BigNum` and `NN64` for `UnsignedLong`. A `typecase` arm at a name that names no type gets the same message. Write an arm over every value as `x: Any =>`: the team's `x =>` reads `x` as a type and is refused. A tuple arm reads each bare name as a type too, so `(first, ZZ32) =>` is refused, 'first is undefined.' Bind each element as `name: Type`, as in `(n: ZZ32, s: String) =>`. The checker and walk's load accept a bare name beside such an element, as `x` in `(x, k: ZZ32) =>`. The code generator then stops, and walk stops when the clause runs (R-1418).

**A numeral has no type of its own. It gets one from where it stands (P-173):**

1. Beside a value (another argument or operand of its call), it takes the value's type. This holds in every call, for operators and functions alike.
2. At a declared type, it takes that type: `u: NN32 = 5`.
3. With neither, it takes the machine default: `ZZ32`, or `ZZ64` or `ZZ` where it does not fit, and `RR64` with a radix point. The untyped binding `k = 3000000000` is a `ZZ64`.

For example, `f(n, 7)` for `n: ZZ64` runs `f(a: ZZ64, b: ZZ64)`, not `f(a: ZZ64, b: ZZ32)`, and `x = 0.1` is `true` for `x: RR32 = 0.1`.

The numeral takes the type of the nearest value on its left. If that value does not count, the next one on its left gives the type, then those on its right, the nearest first. A value typed `Any`, `Number` or by a type parameter has no known type, so it does not count as a value beside the numeral.

Rule 1 has the three exceptions below. In each, the value does not count, and the numeral takes the type of the next one. If no value is left, the call runs as a call with no value beside the numeral does (after the list).

- The value's type cannot hold the numeral: `b = 300` is `false` for `b: ZZ8`, and `x + 0.5` is an `RR64` for `x: ZZ32`.
- No declaration takes the numeral at the value's own type. One over a supertype, such as `Any`, gives way to a more specific one that takes the numeral at another type: `h(n, 5)` runs `h(a: ZZ64, b: ZZ32)`, not `h(a: Any, b: Any)`.
- The declaration takes the value and the numeral at types that need not agree. A power does: its exponent is of any integer type. The 10 of `10^n` is then a `ZZ32` for `n: ZZ64`, and `10^n` overflows from `n = 10` on. For a power that a `ZZ32` cannot hold, bind the base first, as `ten: ZZ64 = 10`.

Where only the declaration over the supertype fits the call, rule 1 holds: `n SEQV 7` is `true` for `n: ZZ64 = 7`. But a numeral passed to a varargs parameter of a supertype has no value beside it. The 7 of `p(n, 7)` for `p(xs: Any...)` is a `ZZ32`.

In a call with no value beside it, a numeral picks the most specific declaration that can take it (P-173). `k(5)` runs `k(x: NN32)`, not `k(x: Any)`. If none is the most specific, the one that fits the default runs: `f(1.5)` runs `f(x: RR64)`, not `f(x: RR32)`.

**A coercion takes a numeral at a numeral type (P-174):** `NaturalNumeral[\n, r, v\]`, or `RadixPointNumeral[\n, m, r, v\]` with a radix point. `n` counts the digits, `m` those after the point, `r` is the radix, and `v` is the digits read as one integer in that radix. Both lie below `Numeral`, a sibling of the number types. No numeral value exists at run time, so a numeral type has no getters and no `=`. A numeral has no exponent, by the specification's design, so `1.0e-9` does not parse (R-14). Write the digits out, as `0.000000001`, or a constant expression, as the specification's `6.02 TIMES 10^23`. For a negative exponent, divide, as `1.0 / 10^9`.

A place fixes a type where its declared type has a coercion from the numeral type: a typed binding, an assignment, a field, a parameter, a declared return type. There the numeral converts from its exact value: exactly into the integer types and `QQ`, with one rounding into `RR64` and `RR32` (P-76, P-172). The checker refuses statically, and walk when the place runs, a numeral out of the type's range or that rounds to an infinity.

These places fix no type: an untyped binding, a receiver, `Any`, `Object`, `Number`, `Index` and an unbounded type parameter. The default stays the value's type: for `x = 0.1`, `q: QQ = x` is refused. A type parameter that numerals alone fix, with no expected type, takes the narrowest default that holds them all.

**A program's own number type takes a numeral only through a numeral coercion (P-174, P-176).** That is a coercion generic over the numeral's numbers, as `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])`. A numeral type is valid only as the parameter type of a coercion or an operator. The static arguments are naturals of any size. In the body, each converts as a numeral does at a place that fixes a type, not as the `ZZ32` of a plain `nat` parameter. Elsewhere it is a `ZZ`, not a numeral's default. A `where` clause on the coercion bounds the numerals that the type takes. Coercions do not chain, so a coercion from `ZZ32` never takes a numeral, unlike Haskell's `fromInteger`. `library.md` gives the form, with `Byte`.

**An expression of numerals alone folds exactly before the checker (P-173).** The fold covers the arithmetic operators, `^`, `MIN`, `MAX`, the comparisons, and `DIV`, `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE` and `MINMAX` over integers. It folds a power only where the exponent is at most 4096 in magnitude and the exponent times the base's bits is at most 65536. It folds `CHOOSE` only where `min(k, n - k)` is at most 4096 and `n` has at most 64 bits. It leaves alone the wrapping, saturating and bitwise operators, the shifts, a division by zero, an integer base at a negative exponent, and a result that can be `-0.0`. A comparison folds to a boolean. Any other result is one exact constant that converts as a numeral does at a number type of the library, or takes its default. The constant's default is `RR64` if any numeral in the expression has a radix point. If none has and the expression contains `/`, it is `QQ`, also for a whole result such as `4/2`. Otherwise it is an integer numeral's default. The string concatenation `||` of string literals folds too (P-171). So `2147483647 + 1` is the `ZZ64` 2147483648, and `(0.1 + 0.2 = 0.3)` is `true`.

A program's own number type takes a folded constant only through a coercion from the constant's default type (P-174). `b: Byte = 2 + 3` needs a coercion from `ZZ32`, and `h: Half = 10/20` one from `QQ`. A negated numeral, as `-3`, is the type's prefix `-` on the coercion's result for `3`.

**Arguments convert by declared coercions, and a generic call promotes (P-59, P-74).** A type converts implicitly only where the conversion is exact. Write a lossy one out, as `x.asRR64` for a `ZZ64`, where Java widens silently. Walk converts a value other than a numeral by its run-time type; the checker chooses statically. Promotion instantiates a generic declaration at the narrowest type into which all its arguments coerce. So `f[\T\](a: T, b: T)` on a `ZZ32` and a `ZZ64` runs at `ZZ64`, not at a join such as `Number`. Where several declarations apply only by coercion and none is more specific, both paths stop, "Ambiguous coercion". But if one of them takes the call's numerals at the types that the rules above give, that one runs. `1.0 s` for `s: ZZ32` is `RR64`'s product, because `1.0` cannot be a `ZZ32`.

**An integer converts to another integer type by a checked getter or a low-bits function (P-161).** The getters `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ`, written `x.asZZ32`, keep the value or raise `IntegerOverflow`. The low-bits functions, written `narrow(x)`, keep the low bits and never raise, as Java's `(int)`:

- `narrow` and `widen` give the 32-bit and 64-bit type of the same sign;
- `signed` and `unsigned` give the signed and unsigned type of the same width;
- `big` gives a `ZZ`. It is the only low-bits function on `ZZ`, so for a `ZZ` value `z`, write `z.asZZ32`.

**`Number` declares nothing (P-165).** Generic code over `T extends Number` can call on a `T` no method or operator that the number types declare, unlike code over Haskell's `Num`. Declare such a function once for each number type.

**Each number type declares its own `=`, for two values of that type (P-165).** Add none between two number types, even for a new coercion. Two numbers of different declared types compare at the narrowest type that both convert into. Where no type takes both, as a `ZZ64` and an `RR64`, `=` compares two of the library's numbers by their exact values. It also does so where a variable is typed `Any`, `Number` or by a type parameter. For example, `a = 3` is `true` for `a: Any` that holds the `ZZ64` 3. For `n: ZZ64` and `x: RR64`, `n.asRR64` rounds `n`, so `n.asRR64 = x` can be `true` for two unequal numbers.

**An integer power answers its base's type (P-153).** The exponent is of any integer type. At a negative exponent, 1 and -1 give their power, 0 raises `DivisionByZero`, and other bases raise `IntegerOverflow`, so `10^(-k)` raises. For a fraction, write `2.0^(-1)` or `(2/3)^(-1)`. In a number type that a program declares, an `opr ^(self, other: AnyIntegral)` cannot compare its exponent or subtract from it. `AnyIntegral`, the library's trait above every integer type, declares no `<=` and no `-`. Walk runs such a body, and the compiled checker refuses it. Dispatch on the exponent with a `typecase`, as `ZZ32`'s `^` does through `powerCount32` (`Library/FortressLibrary.fss`).

**`/` on two integers answers a `QQ`.** So `7 / 2` is `7/2`, not 3. Truncate with `DIV`: it keeps its operands' type and rounds toward zero. For a float, make one operand a float, as `(1.0 s) / n` for `ZZ32` values. For `ZZ64` values, write `s.asRR64 / n.asRR64`. The one library's `nanoTime()` is a `ZZ64`: write `nanoTime() DIV 1000000` for milliseconds.

## Reductions and comprehensions

**Silent defect (R-1008): at some declared types the two paths sum in different types.** For `SUM`, `PROD`, `BIG MAX` and `BIG MIN` without a written static argument, the checker takes the expected type of the place (`library.md`). Walk takes only the declared type of a local variable or of a top-level or local function's return. For an object's method `meth(): RR64 = SUM[j <- 0#4] huge(j)`, over `ZZ32` elements of 2^30, walk raises `IntegerOverflow`, and the checker sums in `RR64`. Under walk, a field and an assignment overflow in the same way, and a top-level variable stops the load. At these places, write the static argument: `SUM[\RR64\][j <- 0#4] huge(j)`.

**A reduction without an identity extends `AssociativeReduction[\R\]`, whose `simpleJoin` takes and answers `R`.** `BIG MIN`, `BIG MAX` and the string reduction `BIG //` are such reductions. The library lifts their elements to `Maybe[\R\]` inside the reduction, so `BIG MAX` over a generator still answers `R`. Walk refuses at load a reduction without static parameters that declares `simpleJoin` at `Any`, and a generic one fails at its first join. Do not copy the team's tests, which declare it at `Any`.

## Implementation limits

**Write every parameter type.** The compiled checker refuses a declaration's parameter without a type, "Missing parameter type for", unless the exported api's declaration gives it. A trait's or object's method also takes it from the one inherited abstract method that it defines. Walk gives a function's untyped parameter the type `Any`. In an object's or object expression's method, walk gives an untyped parameter the abstract method's parameter type. The compiled checker refuses an object expression's untyped parameter, also where an inherited abstract method gives its type. Under walk, a trait's method's untyped parameter stays `Any`. Walk then refuses each object below the trait at load: 'does not define an abstract method declared in type'. Inference of a declaration's parameter type is not built. These differences between the paths are defects (R-405). A function without a return type takes it from the single api declaration at its parameter types, else from its body.
