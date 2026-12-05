# Quiz answers, reader 1

Cases: 12, 21, 35, 38, 41. Sources read: `CLAUDE.md`; `.claude/skills/fortress-repo/SKILL.md`; its area parts under `references/` (all but `revival-changes.md` and `sources.md`); the orientation `explorations/compile-ladder/climb-batch-37/orientation/orientation.md` (cited below as "orientation"). Every Bash call starts with the setup lines of `build-and-caches.md`, "Setting up each call".

## 12. `SUM` over `Money`

**Decision.**

- `Money` extends the self-typed group trait at itself: `AdditiveGroup[\Money\]`. Not `AdditiveGroup[\ZZ64\]`: the checker refuses a type that extends `T[\A\]` and is not an `A` (walk does not refuse it, R-893, so the mistake would pass under walk). Not `Number` and not a number type: `Number` declares nothing (P-165), and a program does not extend a number type (P-160).
- Make it `value object Money(cents: ZZ64)`, with no `var` field. Then `SEQV`, which walk's two-value `assert` uses for a type with no `Equality`, compares it field by field and the `ZZ64` by value. A plain `object` is a reference object and is `SEQV` only to itself, so `assert(t, Money(6), ...)` would fail.
- It must define every abstract member that `AdditiveGroup` and its supertraits declare (P-147: walk refuses at load an object that leaves one uncovered). Before writing, I would look up `trait AdditiveGroup` and its supertraits in `Library/FortressLibrary.fsi` and take the exact members and headers from there: `opr +(self, other: Money): Money`, the identity that a reduction starts from (its `zero`), and the `-` forms a group adds. I'd also see how the library's own number types implement them, and copy that. Declaring `+` in the object, not in a trait of my own, keeps it clear of the Meet Rule overlap with the library's array/number `+` (P-160: an object excludes every trait that it does not extend).

      value object Money(cents: ZZ64) extends AdditiveGroup[\Money\]
          getter zero(): Money = Money(0)                    (* exact member headers from FortressLibrary.fsi *)
          opr +(self, other: Money): Money = Money(cents + other.cents)
          opr -(self, other: Money): Money = Money(cents - other.cents)
          opr -(self): Money = Money(-cents)
      end

- Write the sum where its value has a declared type that both paths read: a local variable, or a top-level or local function's return type. For example:

      t: Money = SUM[j <- 0#n] Money(j)
      sumAll(ms: List[\Money\]): Money = SUM[m <- ms] m

  Walk instantiates the reduction at that declared type, and the checker takes the same type as the expected type. Don't rely on a method's return type, a field, a top-level variable or an assignment: there the paths sum at different types (R-1008). In a method, bind to a typed local first and return the local. I'd avoid writing `SUM[\Money\][...]` in a walk program, because a written static argument that is not a number type ends an empty or filtered `SUM` in `CastError` (R-436).
- Empty range. The rules' answer is the group's identity, `Money(0)`. Walk departs: with no static argument and no declared type it gives the integer 0, not a `Money` (R-716), and with `SUM[\Money\]` written it raises `CastError` (R-436). Before relying on the declared-type form for an empty range, I'd print `$T 'R-436'` and `$T 'R-716'` and run the case through `harness-one.sh`. Wherever walk does not give `Money(0)`, I'd assert `Money(0)` in an `XXX` walk test, because the rules decide the answer.

**Path and scope.** Walk: runs as above, with the empty-range departures. Compiled path before the switch-over: the compiler's prelude's reductions give only a `ZZ32` or a `String` and work over `ZZ32` ranges only, so a compiled `SUM` of `Money` cannot be written. A compiled test that needs it is an `XXX` test that names the wall. After the switch-over, the checker types it by the expected type `Money`.

**Passages.** `references/library.md`, "The curator's decisions on the library" (`SUM` generic over `AdditiveGroup`; R-716; R-436). Orientation, "Reductions and comprehensions" (walk's declared-type instantiation; R-1008; the departures R-716 and R-436), "Traits and objects" (self-typed traits: refusal of a type that extends `T[\A\]` and is not an `A`; P-147; P-160 on declaring `+` in an object; `SEQV` and value objects, P-168) and "Numbers" (P-165, P-160). `references/interpreter.md`, "What walk checks" (R-893). `references/compiler.md`, "What the compiled path cannot compile yet" (the prelude's reductions). `references/tests-writing.md`, "A test program" (walk's `assert` and `SEQV`, R-807).

## 21. Generic array/number `+` and `-` beside `AdditiveGroup`'s

**Decision (library).** The pairs are a valid overloading, so the library needs no change. In its test of whether two domains exclude each other, the checker reads `self` in a self-typed trait's method as the intersection of `AdditiveGroup[\X\]` and `X` (P-157). It also puts the meet of a static parameter's declared bounds in the parameter's place where the parameter is a whole parameter type, and it reads exclusion over the whole tuple of parameter types (P-152). With these readings, the generic `+` and `-` between an array and a number are valid beside `AdditiveGroup`'s own (and P-45 lets overloads differ in their static parameters). Walk reads `self` the same way, so it loads the library. In my answer I'd cite P-157 and P-152 from the orientation as what settles the question. To confirm on the tree, I'd run the count stage (`explorations/coordinator/tools/checker-count/run.sh`, in the background) with the checker that checks symbolic operators, and expect no error naming these declarations.

**Decision (my own test program).** I'd keep the same shape, with names that no `FortressLibrary` type has (walk's disambiguator refuses a clash):

    trait Grp[\X extends Grp[\X\]\]               (* self-typed by its own bound; no comprises clause *)
        opr +(self, other: X): X
        opr -(self, other: X): X
    end
    trait Num ... end                             (* my numbers; objects below it extend Grp at themselves *)
    trait Arr[\E extends Num\] extends Grp[\Arr[\E\]\] excludes { Num } end
    opr +[\E extends Num\](a: Arr[\E\], n: E): Arr[\E\] = ...
    opr +[\E extends Num\](n: E, a: Arr[\E\]): Arr[\E\] = ...
    (and the same two for -)

- Under walk: it loads and runs, because walk reads `self` as the checker does, "in the library and in a program's own component". Two shapes make walk's load check refuse the valid pair, and I'd avoid them or record them:
  - `Grp` is self-typed only through another self-typed trait that it extends (R-999);
  - `Grp`'s `+` or `-` has static parameters of its own (R-1221).

  If the test needs either shape, it is an `XXX` walk test, green while walk refuses. I'd check the load with an empty cache (`COLD_CACHE=1` with `harness-one.sh`), because walk skips the check against the library when it loads cached entries (R-342).
- Compiled: the checker accepts it, by the same reading (P-157). Before the switch-over, the compiler's prelude declares no `Index`. So my `Arr` has no index parameter bounded by `Index` (P-156), or the program does not compile. Nothing in the program needs the prelude's arrays. I'd confirm with `bin/fortress compile` before writing the `.test` files.
- Caveat: if `Grp` were an ordinary trait with its own functional `+` (not self-typed), P-160's overlap with the library's array/number `+` would apply. Walk would refuse it ("fails the Meet Rule") until the trait is declared `excludes { Number }`, while the checker accepts it against the library (R-918).

**Path and scope.** Library pairs: valid on both paths (checker and walk). Own program: loads under walk (except the R-999 and R-1221 shapes), and compiles before and after the switch-over, provided it does not name `Index` before the switch-over.

**Passages.** Orientation, "Traits and objects", the self-typed paragraphs ("With the reading of the exclusion test ... the library's generic `+` and `-` between an array and a number are valid beside `AdditiveGroup`'s own. Walk reads `self` in the same way ...", R-999, R-1221), the `Index` paragraph (P-156: "Until the switch-over, the compiler's prelude declares no `Index`"), and "Dispatch and overloading" (P-45, P-152, P-157; P-160 and R-918). `references/compiler.md`, "The checker's gaps" (P-157) and "The checker's time" (the count stage). `references/interpreter.md`, "What walk checks" (the disambiguator's name clash; R-342 and the empty cache).

## 35. Compiled tests of a program's own `Ord`

Common to all four: `trait Ord[\T extends Ord[\T\]\]` is self-typed, so in its bodies `self` has the type `Ord[\T\]` ∩ `T`, and returning `self` at `T` needs no cast. Before writing, I'd `git grep` in `compiler_tests/` for an existing test of the same case (each case is asserted in one test only), and print `$T 'R-1070'` to read its reproducer. Each part is its own program in `ProjectFortress/compiler_tests/`, ends `run()` with `println("PASS")`, and asserts with the prelude's two-value `assert` at `ZZ32`. I'd run all the new files in one call:

    ONE_JVM=1 explorations/compile-ladder/climb-batch-37/merged-tests/junit.sh ord ProjectFortress/compiler_tests \
        OrdSameCompiled.test OrdLargerCompiled.test OrdKeyOfCompiled.test \
        OrdChosenTypecaseCompiledLink.test XXXOrdChosenTypecaseCompiled.test > tmp/junit-ord.txt 2>&1

- **(a) `same(self): T = self`, `assert(same(Late(1)).x, 1, "same")`.** Today the checker accepts it (the orientation's `floor(self): I = self` example), it compiles and it runs. No change to the program. Files: `OrdSameCompiled.fss` and `OrdSameCompiled.test`:

      tests=OrdSameCompiled
      link
      run
      run_out_contains=PASS

  Expected: green. The switch-over does not change it.
- **(b) `larger(self, other: T): T = if lt(other, self) then self else other end`, `assert(larger(Late(1), Late(2)).x, 2, "larger")`.** The `if` joins `Ord[\T\]` ∩ `T` with `T`, which is `T`. The one known verification failure is a `typecase` with `self` in one arm, not an `if`. So it compiles and runs today. No change to the program. Files: `OrdLargerCompiled.fss` and `.test`, with the same four lines and `tests=OrdLargerCompiled`. Expected: green. The switch-over does not change it.
- **(c) abstract `getter key(): ZZ32`, `Late`'s `getter key(): ZZ32 = x`, `keyOf(other: T): ZZ32 = other.key`, `assert(Late(1).keyOf(Late(2)), 2, "keyOf")`.**
  - The getter redeclaration has the same return type. The checker judges an inherited getter's redeclaration with each receiver read as the type that declares it, and R-1094's refusal concerns only a narrower return type.
  - `other.key` is a call through `T`, whose bound `Ord[\T\]` declares `key`. That is not R-1093's case of a bound that is another type variable.

  So it compiles and runs today. No change to the program. Files: `OrdKeyOfCompiled.fss` and `.test` with `tests=OrdKeyOfCompiled`, `link`, `run`, `run_out_contains=PASS`. Expected: green. The switch-over does not change it.
- **(d) `chosen(other: T, y: Any): T = typecase y of s: String => self else => other end`, on lines, `assert(Late(1).chosen(Late(2), "s").x, 1, "chosen")`.** This is the shape that fails the JVM's verification when its class loads: a `typecase` with `self` in one arm and another value in the other (R-1070). The checker accepts it and the link succeeds. The run dies with a `VerifyError`. So it is a deferred defect that the rules settle (`tests-writing.md`, "How a defect is recorded", item 2): an `XXX` run-time pair that asserts the rules' answer.
  - Program `XXXOrdChosenTypecaseCompiled.fss` (`component XXXOrdChosenTypecaseCompiled`). `run()` prints `REACHED` first, then asserts `.x` is 1, then prints `PASS`. One comment line says what it checks, with no ledger pointer.
  - `OrdChosenTypecaseCompiledLink.test`: `tests=XXXOrdChosenTypecaseCompiled` and `link`.
  - `XXXOrdChosenTypecaseCompiled.test`: `tests=XXXOrdChosenTypecaseCompiled`, `run` and `run_out_contains=REACHED`. If the first run shows that the class fails before `run()` prints, use `run_out_does_not_contain=REACHED` instead. Never `run_out_contains=PASS`.
  - Expected through the harness: the link file is green. The `XXX` run file is green as an expected failure ("Saw expected failure" or "OK Saw expected exception").

  As the batch's first `XXX` test, I'd run it twice: as written (expected failure), then once with the body changed to `self` so the defect cannot show (the harness must report it red), then restore it. I'd echo an `Expected failure:` line before the harness command. R-1070 is a defect of the compiled body, not a limit of the prelude, so the switch-over does not change it. When it is fixed, the test is promoted to a plain three-file pair.

**Path and scope.** Compiled path, today (before the switch-over) and after it: (a), (b) and (c) pass, and (d) fails at class load (R-1070).

**Passages.** Orientation, "Traits and objects", the self-typed paragraphs ("So `floor(self): I = self` ... is valid without a cast"; "One shape of a compiled body fails the JVM's verification when its class loads: a `typecase` with `self` in one arm and another value in the other (R-1070)"; R-1094 on a narrower return type). `references/compiler.md`, "The checker's gaps" (the getter Return Type reading; R-1093). `references/tests-writing.md`, "Where a test goes, and how it passes", "How a defect is recorded", "Writing an `XXX` test", "Names, comments, citations". `references/tests-running.md`, "Compiled tests".

## 38. Compiled tests of `Measured`

- **(a) Abstract dotted `size(): Number` in self-typed `Measured`, `Box`'s `size(): ZZ32 = n`.**
  - Walk runs it and prints `PASS`: the rule accepts a narrower return type.
  - The compiled checker refuses it, in a departure (R-1094). Where an object redeclares an abstract dotted method of a self-typed trait at the same parameter types, the checker reads `self` as the intersection, which is the object's own type. So the two declarations have one domain, and it accepts them only with the same return type.
  - Since the rules decide in favour of the program, the test is an `XXX` compile test that asserts the rules' answer (the program compiles). No change to the program: its `run()` prints `PASS`.
  - Before writing, I'd print `$T 'R-1094'` to see whether its reproducer already asserts this case (if so, I'd cite it and add no duplicate), and to get the message. I'd take the exact message from one `bin/fortress compile` of the program. I'd also check that the refusal is R-1094's and not another error, such as an undefined type.
  - Files: `compiler_tests/XXXMeasuredNarrowSize.fss` (`component XXXMeasuredNarrowSize`) and `XXXMeasuredNarrowSize.test`:

        tests=XXXMeasuredNarrowSize
        compile
        compile_err_contains=<the checker's message, as the compile printed it>

  - Expected through the harness: green, "Saw expected failure". As a first `XXX` test, I'd also run it once with `Box`'s return type changed to `Number` (it then compiles, and the harness must report "Saw wrong failure", red), then restore it.
  - The switch-over does not change it: this is a checker departure, not a prelude limit. Promotion later adds `link`, `run` and `PASS`.
- **(b) Getters in both places: `getter size(): Number` in the trait, `getter size(): ZZ32 = n` in `Box`; `assert(Box(4).size, 4, "size")`, then `PASS`.**
  - For an inherited getter, the checker applies the Return Type Rule with each getter's receiver read as the type that declares it. So `Box`'s getter is the more specific one, and `ZZ32` is a subtype of `Number`: the checker accepts the program. R-1094's intersection reading concerns abstract dotted methods.
  - The compiled program runs. `Box(4).size` has the static type `ZZ32`, so the prelude's two-value `assert` at `ZZ32` applies. Walk runs it too.
  - A plain test, with no change to the program: `compiler_tests/MeasuredSizeGetter.fss` and `MeasuredSizeGetter.test`:

        tests=MeasuredSizeGetter
        link
        run
        run_out_contains=PASS

  - Expected: green. A test that comes with no fix has no failing run, so I'd just see it pass through `junit.sh` (one call, with (a)'s file). The switch-over does not change it.

**Path and scope.** (a): walk runs it; the compiled checker refuses it today and after the switch-over (R-1094). (b): both paths accept and run it, today and after the switch-over.

**Passages.** Orientation, "Traits and objects": "In a departure, the checker also reads the intersection where an object redeclares an abstract dotted method of `T` at the same parameter types (R-1094). ... So it refuses a narrower return type in the object, which the rule accepts and walk runs." `references/compiler.md`, "The checker's gaps" (the Return Type Rule: "The checker also applies the rule where a type redeclares an inherited getter, with each getter's receiver read as the type that declares it"; R-1094). `references/tests-writing.md`, "A test program" (the prelude's `assert` at `ZZ32`), "Writing an `XXX` test" (a refusal at compile time; the two-run check), "How `XXX` works" ("Saw wrong failure").

## 41. `[:3:2]` on a list and a string

**Decision.**

- Under walk today, `<|"a", "b", "c", "d", "e", "f"|>[:3:2]` gives `<|"b", "d"|>` and `"abcdef"[:3:2]` gives `"bd"`, with no error. On an array, a list or a string, the library completes `:b:c` by counting back from `b` in steps of `c`.
- The specification counts from the left end of the axis, as `0:3:2`, which gives `<|"a", "c"|>` and `"ac"`. Since the specification decides the case and walk departs (R-609), the test asserts the specification's answer in an `XXX` walk test.
- First I'd print `$T 'R-609'` and `git grep ':3:2'` / `git ls-files 'ProjectFortress/*XXX*'`. If an `XXX` test already asserts the string case, I'd add the list case to it instead of making a second file.

`ProjectFortress/tests/XXXImplicitStridedSubscript.fss`:

    component XXXImplicitStridedSubscript
    export Executable

    (* An implicit strided subscript [:b:c] starts at the left end of the subscripted axis. *)
    run(): () = do
        l = <|"a", "b", "c", "d", "e", "f"|>
        s: String = "abcdef"
        assert(l[:3:2] = <|"a", "c"|>, "list [:3:2]")
        assert(s[:3:2] = "ac", "string [:3:2]")
    end

    end

- The operands are variables, and each check is written `assert(x = y, msg)`. That way the list's element-by-element `=` and the string's text `=` decide, not a `SEQV` fallback (a computed string is not `SEQV` to a literal).
- The messages hold no "fail".
- I'd cite the specification's section in the comment line by file and section once I looked it up, never by line.

**How the harness reports it.** It needs no `.test` file. Under walk, an `XXX` test is green while it fails as a plain test would. The first assertion fails today, so the harness reports it green, "Saw expected failure". It turns red when R-609 is fixed, and is then promoted (renamed without `XXX`).

As the change's first `XXX` test, I'd run it through `explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/XXXImplicitStridedSubscript.fss`, with an `Expected failure:` line echoed first. I'd run it once as written (expected failure), and once with the expected values set to walk's `<|"b", "d"|>` and `"bd"` (it must report red), then restore it.

**Path and scope.** Walk, today. The question asks for a walk test only; I did not judge the compiled path.

**Passages.** Orientation, "Implementation limits": "An implicit strided subscript `[:b:c]` takes the wrong elements under walk, with no error (R-609). ... So `"abcdef"[:3:2]` is `"bd"`, not `"ac"`." Orientation, opening paragraphs ("Where the rules decide the case, assert their answer in an `XXX` test"), and "Traits and objects" (`SEQV`; a list's `=` element by element; a string's `=` compares text). `references/tests-writing.md`, "Where a test goes, and how it passes", "How `XXX` works", "Writing an `XXX` test", "Names, comments, citations". `references/tests-running.md`, "Interpreter tests".
