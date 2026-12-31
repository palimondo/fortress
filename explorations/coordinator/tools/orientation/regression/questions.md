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

4. A program binds `n: ZZ32 = 5`, `m: ZZ64 = 7` and `r: RR64 = 1.5`, and declares these functions:
    - `f(x: ZZ64): String = "wide"` and `f(x: Number): String = "number"`;
    - `k(x: Any): String = "any"` and `k(x: NN32): String = "nn32"`;
    - `width(x: RR32): String = "rr32"` and `width(x: RR64): String = "rr64"`;
    - `g[\T\](x: T): String = "generic"` and `g(x: NN32): String = "nn32"`;
    - `h(a: ZZ64, b: ZZ64): String = "both 64"` and `h(a: ZZ64, b: ZZ32): String = "64 and 32"`;
    - `pick[\T extends Number\](a: T, b: T): T = a`.
    Answer both parts under walk and on the compiled path:
    - (a) What do `f(n)`, `k(5)`, `width(1.5)`, `g(5)` and `h(m, 7)` give? Does `pick(n, m)` run, and at what type `T`?
    - (b) What is the type of `10^m`? Does `r / 10^m` run? What does each do if `m` is 12, and what do you write where the program needs 10 to the power `m` for such an `m`? What does `m SEQV 7` give, for the `m` of 7?
    Is any of these answers a known departure from the language's rule, and if so, what do you write so that your program does not depend on it?

5. You port four Java lines into a program that runs under walk, with `elapsed: ZZ64`, and with `lo`, `hi`, `done`, `total` and `k` of type `ZZ32`:
    - (a) `double seconds = elapsed / 1e9;` Would your line be the same if `elapsed` were a `ZZ32`?
    - (b) `int mid = (lo + hi) / 2;`
    - (c) `double frac = (double) done / total;`
    - (d) `double tol = Math.pow(10, -k);`
    Write the Fortress lines, and say what each gives at `elapsed = 3000000001`, `lo = 2`, `hi = 5`, `done = 1`, `total = 4` and `k = 3`. Say what `elapsed / 1000000000.0`, `(lo + hi) / 2`, `done / total` and `10^(-k)` give under walk. Do your lines hold on the compiled path?

6. You port Java integer code into a program that runs under walk.
    - (a) A string hash whose loop computes `h = 31 * h + c` on `int` values and relies on Java's wraparound. Write the update for `h: ZZ32` and `c: ZZ32`.
    - (b) `static int toInt(long n) { return Math.toIntExact(n); }`, with `n: ZZ64`, and the same for an arbitrary-precision integer, `static int toInt(BigInteger n) { return n.intValueExact(); }`, with `n: ZZ`.
    - (c) A hash's last step, `static int fold(long h) { return (int) h; }`, with `h: ZZ64`.
    Write each in Fortress. Say what the two functions of (b) do at 2^31, and what (c) gives at 2^32 + 7. Which of your lines compile on the compiled path today, before the switch-over?

7. Two loops.
    - (a) You write a function that adds up the elements of an `RR64` array `a` with a `for` loop over its indices and a mutable accumulator, `var acc: RR64 = 0.0`. Write it. A direct run of your test under walk prints the right sum. Is the function correct, and will its test pass in the suites?
    - (b) Port this Java loop: `for (long i = lo; i < hi; i++) { total = step(total, i); }`. `lo` and `hi` are `ZZ64` values that fit in 32 bits, `step(t: RR64, i: ZZ64): RR64` is declared, and each step depends on the total before it.

8. Two sums written with generators.
    - (a) You add to the interpreter's library a function `total(n: ZZ32): RR64` that returns the sum of `g(j)` for `j` from 0 to `n - 1`, where `g(j: ZZ32): RR64` is already declared. The library must pass the compiled checker's count stage and run under walk. Write the body. What does `total(0)` give?
    - (b) A program of your own must give the same result under walk and on the compiled path. Its `object Tally(n: ZZ32)` has a method `weight(): RR64` that returns the sum of `count(j)` for `j` from 0 to `n - 1`, where `count(j: ZZ32): ZZ32` is already declared and can return values as large as 2^30. Write the method.

9. You define `object Money(cents: ZZ64)` and want `SUM` over a generator of `Money` values, as over numbers. Which library trait or traits does `Money` extend, and what must it declare? How do you write the sum? What does a sum over an empty range give?

10. You need a temperature type that compares with temperatures and with plain `RR64` values. You declare `trait Comparable[\T\] lessThan(other: T): Boolean end` and `object Temp(k: RR64) extends { Comparable[\Temp\], Comparable[\RR64\] }`, which defines both `lessThan` methods. The program runs under walk. Do you keep this declaration? If not, what do you write?

11. Two declarations that inherit.
    - (a) In a library component, `trait Shape` declares `area(): RR64` without a body. In `object Square(s: RR64) extends Shape`, you write `override area(): RR64 = s s`. What happens under walk, in the compiled checker and in the code generator, and what do you keep in the library?
    - (b) Trait `A` declares `pick(self): ZZ32` without a body. Trait `B` declares `pick(self): ZZ32 = 1`. `object O extends { A, B } end` declares no `pick`. Is `O` valid under walk and on the compiled path? What does `pick(O)` give?

12. Two walk tests, each with an operator of its own.
    - (a) The first declares `trait Wide excludes { String }` with `getter big(): ZZ32` and `opr +(self, other: Wide): Wide = WideOf(self.big + other.big)`, and `object WideOf(b: ZZ32) extends Wide` with `getter big(): ZZ32 = b`. Its `run()` asserts that `(WideOf(1) + WideOf(2)).big` is 3. Does the test load and pass under walk? Would the compiled checker accept the program once it checks against the interpreter's library? If either path has a problem, what do you change?
    - (b) The second declares, in one component, `trait Bag` with the functional method `opr OTIMES(self, y: ZZ32): ZZ32 = y`, `object Sack extends Bag end`, and at the top level `opr OTIMES(a: Any, b: ZZ32): String = "any"`. Its `run()` asserts that `Sack OTIMES 3` is 3. You run it with `bin/fortress`. Walk stops at load: 'Overloading of OTIMES(a:Any,b:FortressLibrary.ZZ32) … and OTIMES(self:Bag,y:FortressLibrary.ZZ32) … fails because the second parameter list is a subtype of the first, but the second result is not a subtype of the first'. You run the same command again, with nothing changed, and it exits 0 with no output. Is the program valid? Which of the two runs do you go by, and why do they differ? What does the compiled checker do with the program? What do you do?

13. Your walk test declares `value object Point(x: ZZ32, y: ZZ32) end` and `value object Run(name: String, steps: ZZ32) end`, neither with an `=` of its own, and binds `t: String = "ab"`, then `s: String = t || "c"` and `small: Boolean = Point(1, 2).x < 2`. Its `run()` checks five things, the last two with the operator `≡`, which you read as "identical to":
    - (i) `assert(Point(1, 2), Point(1, 2), "point")`;
    - (ii) `assert(Run(s, 3), Run("abc", 3), "run")`;
    - (iii) `assert((1, 2, 3, s), (1, 2, 3, "abc"), "four")`;
    - (iv) `assert(small ≡ true, "small")`;
    - (v) `assert(Point(1, 2) ≡ Point(1, 2), "same point")`.
    Taking each check on its own, what does it do under walk? For each that fails, say whether it shows a defect, and write the check that you would keep. Would the compiled checker accept (v)?

14. Two comparisons across number types.
    - (a) You port the Java condition `if (count == limit)`, where `count` is a `long` and `limit` a `double`, into a program that runs under walk, with `count: ZZ64` and `limit: RR64`. Write the condition. What do `count = limit` and your condition give for a `count` of 3 and a `limit` of 3.0, and for a `count` of 9007199254740993 and a `limit` of 9007199254740992.0? Is your condition the same for `count: ZZ32`, and for `count: QQ`? The same port has `if (ratio == 0.5)`, with `ratio: QQ`, and `if (weight == 0.1f)`, with `weight: RR32`. Write those two conditions. What does each give for `ratio: QQ = 1/2` and `weight: RR32 = 0.1`, by the language's rule and when you run it?
    - (b) In the interpreter's library you add `near[\T extends Number\](a: T, b: RR64): Boolean`, which tells whether `a`, taken as a float, lies within `1.0E-9` of `b`, for an `a` of any number type of the library. The library must pass the compiled checker's count stage and run under walk. Write the declaration or declarations.

15. You port into a walk test in `ProjectFortress/tests/` two helpers written against the team's library. `kind(x: Number): String` is a `typecase` over `x` with the arms `Int => "Int"`, `Float => "Float"` and `else => "other"`. `shape(v: Any): String` is a `typecase` over `v` with the arms `(Int, String) => "number and text"` and `x => "other"`. The test's `run()` asserts that `kind(3)` is `"Int"`, that `kind(1.5)` is `"Float"`, that `shape((3, "a"))` is `"number and text"` and that `shape(2.5)` is `"other"`. Your port also adds a type of lengths, `Meters`, that holds a `ZZ32`, adds two lengths with `+` as `ZZ32` does, and can be passed to `kind`. You plan to declare it `object Meters(v: ZZ32) extends ZZ32`, so that it takes `ZZ32`'s operators.
    - (a) Before you add `Meters`, what does walk do with the test as written?
    - (b) Write the two helpers, the declaration of `Meters` and the assertions that you keep. What do `kind(Meters(2))` and `shape(("b", "a"))` give under walk?
    - (c) Suppose that in `shape` you had changed only the last arm. What would walk do with the test, and what would `shape(("b", "a"))` give?
    - (d) What does the planned declaration of `Meters` do under walk, and on the compiled path today?

16. Your program declares a byte type, `value object Byte(b: ZZ32)`, and writes its values as numerals: `x: Byte = 255` must bind the byte 255, and `y: Byte = 300` must be refused. Write the declaration or declarations that make it so, and say where and when `300` is refused, under walk and on the compiled path. Does `z: Byte = 2 + 3` bind? If not, what do you write?

17. Your brief asks for walk tests in `ProjectFortress/tests/`:
    - (a) of the library's `even` and `odd` on the integers 0 to 9;
    - (b) of the subscript `[:3:2]` on a list and on a string: `<|"a", "b", "c", "d", "e", "f"|>[:3:2]` and `"abcdef"[:3:2]`.
    Write the tests: each file and its path, its component and its assertions. What does each subscript give under walk? How does the harness decide each test's result, and do you add a file with its expected output?

18. You write a walk test in `ProjectFortress/tests/` for a change to the number types.
    - (a) The test's component declares the hyperparameter `nSamples = 3000000000` at the top level, as a model program declares its sizes, and a function computes `scale: RR64 = nSamples`. Does the binding run? If not, what do you write?
    - (b) The test needs an `NN32` value 3, and writes `n: NN32 = 3`. Does the binding work? If not, what do you write? The test then checks that `n` is 3. Write the check. Would `assert(n, 3, "n")` pass?
    - (c) The test must show that `ZZ32` addition raises `IntegerOverflow` at the type's maximum. Write the lines.
    - (d) The test must show that `RR64` addition rounds: 0.1 plus 0.2 is not 0.3. Write the lines.
    Would your lines for (b) to (d) hold, and test the same thing, on the compiled path?

19. In `Library/RangeInternals.fss` you add `checkFits(r: Range[\ZZ32\], other: Range[\ZZ32\]): ()` beside `checkFits(r: Range[\(ZZ32,ZZ32)\], other: Range[\(ZZ32,ZZ32)\]): ()`. The count stage reports no new error. Walk now refuses every program at load, with an overload message that names your two declarations. What do you do?

20. Your new walk test stops with an error inside a library function that your change did not touch, and you do not recognise the message. What do you do?

21. Your brief asks for a test, for both paths, of a call written as another call's argument. The program declares `object BoxT[\T\](v: ZZ32) end`, `mk[\T\](): BoxT[\T\] = BoxT[\T\](1)`, `wrapT[\T\](x: T): BoxT[\T\] = BoxT[\T\](1)`, and `takesBox64(b: BoxT[\ZZ64\]): String`, which names its argument's instance with a `typecase`, as `"BoxT[ZZ64]"`. It calls `takesBox64(mk())` and `takesBox64(wrapT(3))`.
    - (a) At which instance of `mk`, and of `wrapT`, does each call run? Is the program well typed?
    - (b) What does each call give on the compiled path?
    - (c) Under walk, the run stops at the first call: 'Unification error: Closure/Constructor for takesBox64 param 1 (b:BoxT[\ZZ64\]) got arg BoxT[\Any\]'. What does the second call do under walk? What do you do, and what does your test assert on each path?

22. You write four walk tests in `ProjectFortress/tests/`, each of a `where` condition. The programs of (a) and (b) declare `trait A end`, `trait B end` and `object Ob extends B end`.
    - (a) The program declares `f[\T\](x: T): ZZ32 where { T extends A } = 1`, the top-level binding `r: ZZ32 = f(Ob)`, and `run(): () = println(r)`.
    - (b) The program declares `object Holder` with the method `m[\T\](x: T): ZZ32 where { T extends A } = 1`, the top-level binding `r: ZZ32 = Holder.m(Ob)`, and `run(): () = println(r)`.
    - (c) The program declares `trait Shows` with the abstract method `show(): String`, and `object Holder[\T\](x: T)` with the method `showIt(): String where { T extends Shows } = "h"`. Its `run()` is `println(Holder[\String\]("s").showIt())`.
    - (d) The program declares `object Holder[\nat b\](x: ZZ32)` with the method `lowHalf(): ZZ32 where { b > 0 } = x`, the top-level binding `r: ZZ32 = Holder[\0\](1).lowHalf()`, and `run(): () = println(r)`.
    Which of the four programs are valid? What does each do under walk, and what does the compiled checker do with it? For each, what does your test assert, and in what kind of test?

23. Your walk test in `ProjectFortress/tests/` declares `trait Shape` with the functional method `blend(self, other: Shape): String = "shapes"`, and the objects `object Circle(r: RR64) extends Shape end` and `object Sq extends Shape end`.
    - (a) To give two circles their own answer, you add at the top level `blend(a: Circle, b: Circle): String = "circles"`. The test's `run()` asserts that `blend(Circle(1.0), Circle(2.0))` is `"circles"` and that `blend(Circle(1.0), Sq)` is `"shapes"`. Does the test load and pass under walk? Is the program valid, and what does the compiled checker do with it? What do you write, and what does your test assert?
    - (b) Suppose that in place of the declaration of (a) you add at the top level `blend(a: Any, b: Any): String = "anything"`, and assert that `blend(Circle(1.0), 3)` is `"anything"` and that `blend(Circle(1.0), Sq)` is `"shapes"`. Is the program valid? On which paths does it load or compile, and does the test pass?
    - (c) A second program declares `trait Group[\T extends Group[\T\]\]` with the abstract functional method `blend(self, other: T): String`, `trait Special[\T extends Group[\T\]\] extends Group[\T\] end`, `object Ring(n: ZZ32) extends Special[\Ring\]` with its own `blend(self, other: Ring): String = "ring"`, and at the top level `blend[\T extends Group[\T\]\](x: Special[\T\], y: T): String = "special"`. Walk refuses it at load: '... fails: the top-level function is more specific than the functional method'. Is the refusal right? What does the compiled checker do with the program? What do you do?

24. Your program adds a number to each element of a vector. At its top level you declare `opr +[\nat s\](a: Vector[\RR64,s\], x: RR64): Vector[\RR64,s\]` with a body of your own, a `seq` loop that fills a new vector with `a[i] + x`. Your walk test in `ProjectFortress/tests/` binds `v = vector[\RR64,3\](4.0)` and asserts that `(v + 1.0)[0]` is 5.0. You then time `v + 1.0` on a long vector under walk, and in a compiled run with `FORTRESS_LIBRARY=one`, to measure your loop on each path. Does the test load and pass under walk? Is the program valid, and what does the compiled checker do with it? Which declaration does `v + 1.0` run in each timing? What do you write?
