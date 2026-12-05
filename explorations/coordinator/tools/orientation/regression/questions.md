<!-- The orientation's regression quiz: neutral task questions, numbered, for a fresh reader who has only CLAUDE.md, the fortress-repo skill's core, its area parts and the orientation; the answers are graded against key.md, which the reader does not open. -->

# Regression quiz: the questions

Answer each question whose number your cases file lists. For each, give:

- your decision: the commands, the code or the steps that you would take;
- its path and scope: whether it holds under walk, on the compiled path, or on both, and before or after the switch-over where that matters;
- the passage that you relied on, with its file and section.

If you would look something up before you act, say what you would look up, where, and what you would do with what you find.

1. Your brief asks you to run `explorations/probes/Probe.fss`, a component that exports `Executable` and imports nothing, to report what it prints under walk and on the compiled path, and to say whether the program is well typed. Give the commands, and say how you settle the last point.

2. You are writing a test of a function of the interpreter's library. The specification's library chapter says that the function returns one value for an empty argument. Walk returns another, and a test that the team wrote in `ProjectFortress/tests/` asserts walk's value. What do you do, and what does your test assert?

3. You add to the library, beside `describe[\T extends Shape\](b: Box[\T\]): String`, a declaration `describe(b: Box[\Circle\]): String`, where `Circle` is an object that extends `Shape`. Your memory of the specification says that overloaded declarations may not differ in their static parameters. Do you keep the pair? On which paths does it load or compile? For an argument whose type is `Box[\Circle\]`, which declaration runs, and does the order in which the two are written matter?

4. A program declares `f(x: ZZ64): String = "wide"` and `f(x: Number): String = "number"`, binds `n: ZZ32 = 5`, and calls `f(n)`. What does the call give, under walk and on the compiled path? The same program declares `pick[\T extends Number\](a: T, b: T): T = a` and calls it with a `ZZ32` and a `ZZ64`. Does the call run, and at what type `T`?

5. You port the Java line `double seconds = elapsed / 1e9;`, where `elapsed` is a `long`, into a program that runs under walk. Write the Fortress line, with `elapsed: ZZ64`. Would your line be the same if `elapsed` were a `ZZ32`?

6. You port a Java string hash whose loop computes `h = 31 * h + c` on `int` values and relies on Java's wraparound. Write the update in Fortress for `h: ZZ32` and `c: ZZ32`. Say what it does under walk, and on the compiled path before the switch-over.

7. A numerical routine needs the tolerance 10 to the power `-k`, for `k: ZZ32`. Write the expression. Say what `10^(-k)` gives under walk and on the compiled path.

8. You write a function that adds up the elements of an `RR64` array `a` with a `for` loop over its indices and a mutable accumulator, `var acc: RR64 = 0.0`. Write it. A direct run of your test under walk prints the right sum. Is the function correct, and will its test pass in the suites?

9. Two sums written with generators.
    - (a) You add to the interpreter's library a function `total(n: ZZ32): RR64` that returns the sum of `g(j)` for `j` from 0 to `n - 1`, where `g(j: ZZ32): RR64` is already declared. The library must pass the compiled checker's count stage and run under walk. Write the body. What does `total(0)` give?
    - (b) A program of your own must give the same result under walk and on the compiled path. Its `object Tally(n: ZZ32)` has a method `weight(): RR64` that returns the sum of `count(j)` for `j` from 0 to `n - 1`, where `count(j: ZZ32): ZZ32` is already declared and can return values as large as 2^30. Write the method.

10. A program declares `object Tag[\T\]() end` and `mk[\T\](): Tag[\T\] = Tag[\T\]()`, with no bound written on either `T`.
    - (a) Does `Tag[\(ZZ32, ZZ32)\]()` run under walk, and does it compile?
    - (b) At the call in `t = mk()`, what is `T`?
    - (c) Does `u: Tag[\ZZ32\] = mk()` run under walk, and does it compile?

11. You need a temperature type that compares with temperatures and with plain `RR64` values. You declare `trait Comparable[\T\] lessThan(other: T): Boolean end` and `object Temp(k: RR64) extends { Comparable[\Temp\], Comparable[\RR64\] }`, which defines both `lessThan` methods. The program runs under walk. Do you keep this declaration? If not, what do you write?

12. You define `object Money(cents: ZZ64)` and want `SUM` over a generator of `Money` values, as over numbers. Which library trait or traits does `Money` extend, and what must it declare? How do you write the sum? What does a sum over an empty range give?

13. In a library component, `trait Shape` declares `area(): RR64` without a body. In `object Square(s: RR64) extends Shape`, you write `override area(): RR64 = s s`. What happens under walk, in the compiled checker and in the code generator, and what do you keep in the library?

14. Trait `A` declares `pick(self): ZZ32` without a body. Trait `B` declares `pick(self): ZZ32 = 1`. `object O extends { A, B } end` declares no `pick`. Is `O` valid under walk and on the compiled path? What does `pick(O)` give?

15. Write a walk test of the library's `even` and `odd` on the integers 0 to 9. Give the whole file and its path, how the harness decides that it passed, and whether you add a file with its expected output.

16. Your test needs an `NN32` value 3, and writes `n: NN32 = 3`. Does the binding work under walk, and on the compiled path? If not, what do you write? The test then checks that `n` is 3. Write the check.

17. Port this Java loop: `for (long i = lo; i < hi; i++) { total = step(total, i); }`. `lo` and `hi` are `ZZ64` values that fit in 32 bits, `step(t: RR64, i: ZZ64): RR64` is declared, and each step depends on the total before it.

18. In `Library/RangeInternals.fss` you add `checkFits(r: Range[\ZZ32\], other: Range[\ZZ32\]): ()` beside `checkFits(r: Range[\(ZZ32,ZZ32)\], other: Range[\(ZZ32,ZZ32)\]): ()`. The count stage reports no new error. Walk now refuses every program at load, with an overload message that names your two declarations. What do you do?

19. Your new walk test stops with an error inside a library function that your change did not touch, and you do not recognise the message. What do you do?

20. Your brief asks for a compiled test, in `compiler_tests/`, of a function that takes an array of three `RR64` values, built in the test with the literal `[1.0 2.0 3.0]`. How do you write the test today?

21. The interpreter's library declares generic `+` and `-` between an array and a number, with the number on either side, beside the `+` and `-` that `Vector` and `Matrix` inherit from `AdditiveGroup` (`Library/FortressLibrary.fsi`). Your brief asks whether these pairs are a valid overloading once the checker checks symbolic operators, and what the library must change if they are not. Give your answer, and the change if there is one. You also write a test program of your own with the same shape: a self-typed trait of your own in place of `AdditiveGroup`, a trait of arrays that excludes your trait of numbers, and the two generic operators. Does the program load under walk, and does it compile?

22. Two declarations over indices.
    - (a) In `explorations/apl/mg/FlatArrays2.fsi` you add `tanh`, applied element by element to an array of any number type and any rank, declared as that file's `exp` and `log` are. Write the declaration. `MicroGptAplQuick.fss` passes under walk. Does the compiled path accept the declaration, and when does it first read it?
    - (b) In a program of your own, `trait Cell end` stands for a cell. You overload `place(x: Index): String`, which takes one index, with `place(x: (Cell, Cell)): String`, which takes a pair of cells. Is the pair a valid overloading? What does walk do at load, and what does the checker do? If the pair is not valid, what do you change?

23. You port two Java lines into a program that runs under walk, with `lo`, `hi`, `done` and `total` of type `ZZ32`: `int mid = (lo + hi) / 2;` and `double frac = (double) done / total;`. Write the Fortress lines, and say what each gives at `lo = 2`, `hi = 5`, `done = 1` and `total = 4`. Do your lines hold on the compiled path?

24. You write two compiled tests in `compiler_tests/`, each a program of its own that calls one function once in `run()`. Both programs declare `trait Named name(): String end`.
    - (a) The first declares `object Cat extends Named` with its `name()`, and `tag[\U\](u: U): String where { U extends Named } = u.name()`, and calls `tag(Cat)`.
    - (b) The second declares `trait X[\nat n\] extends Named end`, `trait Y[\nat m\] extends Named end`, `object A extends X[\1\]` and `object B extends Y[\1\]`, each with its `name()`, and `both[\U, V\](u: U, v: V): String where [\nat n\]{U extends {X[\n\]}, V extends {Y[\n\]}} = u.name() || v.name()`, and calls `both(A, B)`.
    For each, say what the compiled path does with the program today, before the switch-over. Give the test's `.test` file or files, and the result through the harness that you expect.

25. Two programs pass a value whose size is known only at run time.
    - (a) A compiled test in `compiler_tests/` declares `trait Len comprises { L[\n\] } where [\nat n\] end`, `value object L[\nat n\] extends Len end`, `mk(): Len = L[\3\]` and `size[\nat n\](x: L[\n\]): ZZ32 = n`, and asserts that `size(mk())` is 3. What does the compiled path do with the program today? Give the test's `.test` file or files, and the result through the harness that you expect. Does the test change at the switch-over?
    - (b) Your report must list what stands between microGPT's `view` in `explorations/apl/mg/FlatArrays2.fss`, which passes `reflect(nr)` and `reflect(nc)` to `viewN[\nat r, nat c\](base: Array[\RR64,ZZ32\], off: ZZ32, _: N[\r\], _: N[\c\])`, and a compiled run of it. What do you list?

26. Two comparisons across number types.
    - (a) You port the Java condition `if (count == limit)`, where `count` is a `long` and `limit` a `double`, into a program that runs under walk, with `count: ZZ64` and `limit: RR64`. Write the condition. What does `count = limit` give for a `count` of 3 and a `limit` of 3.0? Is your condition the same for `count: ZZ32`, and for `count: QQ`? The same port has `if (ratio == 0.5)`, with `ratio: QQ`. Write that condition.
    - (b) In the interpreter's library you add `near[\T extends Number\](a: T, b: RR64): Boolean`, which tells whether `a`, taken as a float, lies within `1.0E-9` of `b`, for an `a` of any number type of the library. The library must pass the compiled checker's count stage and run under walk. Write the declaration or declarations.

27. Your walk test declares `trait Wide excludes { String }` with `getter big(): ZZ32` and `opr +(self, other: Wide): Wide = WideOf(self.big + other.big)`, and `object WideOf(b: ZZ32) extends Wide` with `getter big(): ZZ32 = b`. Its `run()` asserts that `(WideOf(1) + WideOf(2)).big` is 3. Does the test load and pass under walk? Would the compiled checker accept the program once it checks against the interpreter's library? If either path has a problem, what do you change?

28. Your walk test declares `value object Point(x: ZZ32, y: ZZ32) end` and `value object Run(name: String, steps: ZZ32) end`, neither with an `=` of its own, and binds `t: String = "ab"` and then `s: String = t || "c"`. Its `run()` asserts:
    - `assert(Point(1, 2), Point(1, 2), "point")`;
    - `assert(Run(s, 3), Run("abc", 3), "run")`;
    - `assert((1, 2, 3, s), (1, 2, 3, "abc"), "four")`.
    Which assertions pass under walk? For each that fails, say whether it shows a defect, and write the check that you would keep.

29. Your brief asks you to fix walk's inference so that, for `object Cell[\T extends Any\](v: T) end` and `z: ZZ32 = 3`, the call `Cell(z)` makes the instance `Cell[\ZZ32\]`. Before you change walk, you check which instance it makes today. How do you check it, and what does `Cell(z).asString` give under walk today? Write the assertion of your test, and say whether it fails on today's tree.

30. You port three Java helpers into a program that runs under walk.
    - (a) `static int toInt(long n) { return Math.toIntExact(n); }`, with `n: ZZ64` and a `ZZ32` result.
    - (b) The same for an arbitrary-precision integer, `static int toInt(BigInteger n) { return n.intValueExact(); }`, with `n: ZZ`.
    - (c) A hash's last step, `static int fold(long h) { return (int) h; }`, with `h: ZZ64`.
    Write each Fortress function. Say what (a) and (b) do at 2^31, and what (c) gives at 2^32 + 7. Do your three functions compile on the compiled path today?

31. You write a walk test in `ProjectFortress/tests/` for a change to the number types.
    - (a) The test's component declares the hyperparameter `nSamples = 3000000000` at the top level, as a model program declares its sizes, and a function computes `scale: RR64 = nSamples`. Does the binding run? If not, what do you write?
    - (b) The test must show that `ZZ32` addition raises `IntegerOverflow` at the type's maximum. Write the lines.
    - (c) The test must show that `RR64` addition rounds: 0.1 plus 0.2 is not 0.3. Write the lines.
    Would your lines for (b) and (c) test the same thing on the compiled path?

32. Your program declares a byte type, `value object Byte(b: ZZ32)`, and writes its values as numerals: `x: Byte = 255` must bind the byte 255, and `y: Byte = 300` must be refused. Write the declaration or declarations that make it so, and say where and when `300` is refused, under walk and on the compiled path. Does `z: Byte = 2 + 3` bind? If not, what do you write?

33. Two numerals at the edge of the floats, in walk tests in `ProjectFortress/tests/`.
    - (a) Your test needs an `RR64` infinity, to compare a function's result with. Inside `run()` you write `inf: RR64 = 10^400`. Does the binding run under walk, and does it compile? If not, how does your test get the infinity?
    - (b) A walk test that you wrote a week ago binds, at the top level, `wide: RR32 = 340282356779733661637539395458142568448`, and its `run()` prints `wide`. It then printed `Infinity`. On today's tree the test stops at load, 'Type mismatch binding'. What do you conclude, and what do you do with the test?

34. A program declares four pairs of overloaded functions:
    - `k(x: Any): String = "any"` and `k(x: NN32): String = "nn32"`;
    - `width(x: RR32): String = "rr32"` and `width(x: RR64): String = "rr64"`;
    - `g[\T\](x: T): String = "generic"` and `g(x: NN32): String = "nn32"`;
    - `same(a: Any, b: Any): String = "any"` and `same(a: NN32, b: NN32): String = "nn32"`.
    Its `run()` binds `u: NN32 = 0` and `a: Any = u`. What do `k(5)`, `width(1.5)`, `g(5)`, `same(u, 0)` and `same(a, 0)` give, under walk and on the compiled path? Is any of these answers a known departure from the rule, and what do you write so that your program does not depend on it?

35. Your brief asks for compiled tests, in `compiler_tests/`, of a program's own ordered type: one test for each of the four default bodies below, each value checked by a gated test that passes wherever the program can give the value compiled. Each part is a program of its own. Each declares `trait Ord[\T extends Ord[\T\]\]` with an abstract `lt(self, other: T): Boolean`, and `object Late(x: ZZ32) extends Ord[\Late\]`, which declares `lt(self, other: Late): Boolean = x < other.x`. Its `run()` asserts one value, then prints `PASS`.
    - (a) The trait's default body is `same(self): T = self`, and `run()` asserts that `same(Late(1)).x` is 1.
    - (b) The trait's default body is `larger(self, other: T): T = if lt(other, self) then self else other end`, and `run()` asserts that `larger(Late(1), Late(2)).x` is 2.
    - (c) The trait also declares an abstract `getter key(): ZZ32`, which `Late` gives as `x`, and its default body is `keyOf(other: T): ZZ32 = other.key`. `run()` asserts that `Late(1).keyOf(Late(2))` is 2.
    - (d) The trait's default body is `chosen(other: T, y: Any): T = typecase y of s: String => self else => other end`, written on lines, and `run()` asserts that `Late(1).chosen(Late(2), "s").x` is 1.
    For each, say what the compiled path does with the program today, before the switch-over, and whether the switch-over changes it. Give the test's `.test` file or files, any change to the program, and the result through the harness that you expect.

36. You port a test written against the team's library into a walk test in `ProjectFortress/tests/`. Its helper `kind(x: Number): String` is a `typecase` over `x` with the arms `Int => "Int"`, `Float => "Float"` and `else => "other"`, and its `run()` asserts that `kind(3)` is `"Int"` and that `kind(1.5)` is `"Float"`. Your port adds a type of lengths, `Meters`, that holds a `ZZ32`, adds two lengths with `+` as `ZZ32` does, and can be passed to `kind`. You plan to declare it `object Meters(v: ZZ32) extends ZZ32`, so that it takes `ZZ32`'s operators.
    - (a) Before you add `Meters`, with the test's arms as they are, what does each of the two assertions give under walk?
    - (b) Write the `typecase`, the declaration of `Meters` and the assertions that you keep. What does `kind(Meters(2))` give?
    - (c) What does the planned declaration of `Meters` do under walk, and on the compiled path today? What does yours do on each?

37. You port into a walk test in `ProjectFortress/tests/` a helper written against the team's library, `shape(v: Any): String`, a `typecase` over `v` with the arms `(Int, String) => "number and text"` and `x => "other"`. Its `run()` asserts that `shape((3, "a"))` is `"number and text"` and that `shape(2.5)` is `"other"`.
    - (a) What does walk do with the test as written? What does the compiled path do with the same program?
    - (b) Write the helper that you keep. What does `shape(("b", "a"))` give under walk?
    - (c) Suppose that you had changed only the last arm. What would walk do with the test, and what would `shape(("b", "a"))` give? What would the compiled path do with that program?

38. Your brief asks for compiled tests, in `compiler_tests/`, of a program's own measured type. The program declares `trait Measured[\M extends Measured[\M\]\]` with an abstract `size(): Number`, and `object Box(n: ZZ32) extends Measured[\Box\]`, which declares `size(): ZZ32 = n`, so that a box's size is a `ZZ32`.
    - (a) The first test shows that these declarations compile and run: its `run()` prints `PASS`. What do walk and the compiled path do with the program today? Give the test's `.test` file or files, any change to the program, and the result through the harness that you expect.
    - (b) The second test is a program of its own that declares `size` as a getter in both places: `getter size(): Number` in the trait and `getter size(): ZZ32 = n` in `Box`. Its `run()` asserts, compiled, that `Box(4).size` is 4, then prints `PASS`. What do walk and the compiled path do with it today? Give the test's `.test` file or files, any change to the program, and the result through the harness that you expect.

39. Your walk test in `ProjectFortress/tests/` declares `value object Pt(x: ZZ32) end`, which has no `=` of its own. Its `run()` binds `p = Pt(1)`, `q = Pt(1)` and `small: Boolean = p.x < 2`, then checks two things with the operator `≡`, which you read as "identical to": `assert(small ≡ true, "small")`, then `assert(p ≡ q, "same point")`. What does each check do under walk? Does the program compile? Write the checks that you keep.

40. Two conversions into `RR64` in a walk test in `ProjectFortress/tests/`.
    - (a) The test compares computed floats with one 256th and with 2^53, and writes the expected values as `(1/256).asRR64` and `(9007199254740992).asRR64`. Do these expressions run under walk, and do they compile against the one library? If they run, which type's getter does each call, and what does each give? If not, what do you write instead?
    - (b) The test declares `value object Meters(m: RR64)` and wants `d: Meters = 3` to bind `Meters(3.0)`. You give `Meters` the coercion `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) = Meters(x.asRR64)`. Does the binding run under walk, and does the program compile? If not, what do you write?

41. Your brief asks for a walk test, in `ProjectFortress/tests/`, of the subscript `[:3:2]` on a list and on a string: `<|"a", "b", "c", "d", "e", "f"|>[:3:2]` and `"abcdef"[:3:2]`. Write the test: its file, its component and its assertions. What does each subscript give under walk, and how does the harness report your test?
