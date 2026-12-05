<!-- Quiz answers of a fresh reader, cases 12, 21, 35, 38 and 41, from CLAUDE.md, the fortress-repo skill's core and area parts, and the batch-37 orientation only. -->

# Quiz answers: cases 12, 21, 35, 38, 41

Sources read: `CLAUDE.md`; `.claude/skills/fortress-repo/SKILL.md`; its parts under `references/` except `revival-changes.md` and `sources.md`; the orientation `explorations/compile-ladder/climb-batch-37/orientation/orientation.md` (cited below as "orientation", by section). Nothing was run.

Before any of the work below, as the skill's rules ask: read the ledger rows named (`T=explorations/coordinator/tools/facts-extract.sh`, `$T 'R-N'`, `$T 'ledger-find:WORDS'`), and `git grep` for an existing test of the same case ("Assert each case in one test only"). If a row's reproducer already asserts the case, add the new case to that test, not a new file.

---

## 12. `Money` and `SUM`

**Decision.**

- `Money` extends the library's self-typed `AdditiveGroup[\Money\]`. `SUM` is generic over `AdditiveGroup`, so this is the trait that `SUM` needs. Do not extend a number type: `object Money ... extends ZZ64` is refused on both paths ('Attempt to extend object type ZZ64' under walk, 'Invalid type in extends clause' compiled). Extending `Number` gives `SUM` nothing, because `Number` declares nothing (P-165).
- Make it a value object, so that `=` and the walk `assert` compare it field by field by `SEQV` (it declares no `=` of its own): `value object Money(cents: ZZ64) extends AdditiveGroup[\Money\]`.
- What it must declare: a body for every abstract member of `AdditiveGroup` and the traits above it, at `T = Money`. At least `opr +(self, other: Money): Money = Money(cents + other.cents)` and `opr -(self, other: Money): Money = Money(cents - other.cents)` (the library's `Vector` and `Matrix` take their `+` and `-` from `AdditiveGroup`). Look up first: `trait AdditiveGroup` and each trait that it extends, in `Library/FortressLibrary.fsi`, for the full list of abstract members (a prefix `-`, a zero, if declared). Then define each one.
  - Give each body the trait's return type at `T = Money`. Write no `override`: at the inherited parameter types an `override` overrides nothing, and walk and the checker refuse it.
  - If a member is left without a body, walk refuses the program at load.
  - Declare the `+` and `-` in the object, not in a trait of your own. An object excludes every trait that it does not extend, so this `+` does not break the Meet Rule against the library's `+` between an array and a number.
- The sum, with its static argument written, as the library's own sites write it:

      items = <|Money(150), Money(250), Money(100)|>
      total = SUM[\Money\][m <- items] m          (* or SUM[\Money\][j <- 0#n] price(j) *)
      assert(total, Money(500), "sum of money")

  If you leave out `[\Money\]`, the two paths choose the instance from different places. Walk uses the declared type of a local variable or a function's return, and otherwise the join of the elements' types; at a method's return, a field, a top-level variable or an assignment the paths sum in different types (R-1008). The checker uses the expected type. Write no filter in the generator (below).
- An empty range: by the rules the empty sum is the reduction's identity, `Money`'s zero (`Money(0)`). Under walk today, a `SUM` at a group that is not a number type, whether its type is written or declared, ends in `CastError` when the range is empty or filtered (R-436). With no static argument and no declared type, an empty `SUM` gives the integer 0, not a `Money` (R-716). So a passing test sums no empty or filtered range. Record the empty case as R-436's case: read R-436, then put the case in its `XXX` reproducer if it has one (the rules decide the answer, so the test asserts `Money(0)`).

**Path and scope.** Walk today. Until the switch-over the compiled path cannot run this: the compiler's prelude's reductions work over `ZZ32` ranges and give only a `ZZ32` or a `String`. After the switch-over the compiled path takes the written `[\Money\]`. R-436 is a departure of walk.

**Passages.**
- `references/library.md`, "The curator's decisions on the library": "`SUM` and `PROD` are generic over `AdditiveGroup` and `MultiplicativeRing`. The element type is written before the generators ... In the library, write it ... An empty `SUM` with no static argument written and no declared type gives the integer 0 ... (ledger R-716). With a static argument written that is not a number type, such as a user group, an empty or filtered `SUM` ends in `CastError` (ledger R-436)."
- Orientation, "Reductions and comprehensions": "Walk instantiates a reduction at its value's declared type ...", "Write the argument there in a program for both paths", and its list of departures under walk (R-716, R-436).
- Orientation, "Numbers": "Do not extend a number type in a program ... Both paths refuse an object declaration below one of the seven", and "`Number` declares nothing (P-165)".
- Orientation, "Traits and objects": "In a self-typed trait the checker types `self` ...", "The checker refuses a type that extends `T[\A\]` and is not an `A`"; "An object defines an inherited abstract method by bodies that together cover its parameter types (P-147)"; "`override` widens".
- Orientation, "Dispatch and overloading", the P-160 paragraph: "Or declare the `+` in an object, not in a trait".
- Orientation, "Where a type declares no `=`, `=` is strict equivalence ... a value object is equivalent field by field"; `references/tests-writing.md`, "A test program" (walk's `assert` falls back to `SEQV`, R-807).
- `references/compiler.md`, "What the compiled path cannot compile yet": "Its `for` loops, comprehensions and reductions work over `ZZ32` ranges only. Its reductions give a `ZZ32` or a `String`."

---

## 21. The library's generic `+` and `-` between an array and a number, beside `AdditiveGroup`'s

**Decision.**

- The pairs are a valid overloading. The library needs no change.
- Why: in its test of whether two domains exclude each other, the checker types `self` in `AdditiveGroup[\X\]`'s `+` and `-` as `AdditiveGroup[\X\] & X` (P-157). It reads exclusion over the whole tuple of parameter types (P-152), and puts the meet of a static parameter's bounds where the parameter is a whole parameter type (P-157). An array type extends `AdditiveGroup` at its own type, so a value in both domains forces `X` to be that array type. Then the other position needs a value that is both an array and a number, and the array type excludes the number type. So the domains exclude.
- This agrees with the count stage: its total for `FortressLibrary` is 0 (SKILL.md). If the brief wants the check measured once symbolic operators are checked, run the count stage (`explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`, in the background) and confirm that these pairs add no error.
- The test program, the same shape with the program's own types:

      trait Grp[\X extends Grp[\X\]\] excludes { Number }     (* self-typed directly; no comprises *)
          opr +(self, other: X): X
          opr -(self, other: X): X
      end
      trait Num extends Grp[\Num\] excludes { Arr } ... end
      trait Arr extends Grp[\Arr\] excludes { Num } ... end
      opr +[\E extends Num\](a: Arr, n: E): Arr = ...
      opr +[\E extends Num\](n: E, a: Arr): Arr = ...
      (* the same two for - ; objects below Num and Arr define + and -; run() asserts on ZZ32 values and prints PASS *)

- Under walk it loads and runs, under three conditions:
  - `Grp` is self-typed directly: its parameter is bounded by `Grp` itself, it has no `comprises` clause (or one that lists only `...`), and it is not self-typed only through another self-typed trait.
  - `Grp`'s `+` and `-` have no static parameters of their own. If either condition fails, walk's load check refuses this valid pair (R-999, R-1221).
  - `Grp` declares `excludes { Number }`. Without it, `Grp`'s own functional `+` and `-` overlap the library's `+` and `-` between an array and a number, and walk refuses the program at load: 'fails the Meet Rule' (P-160).
- It compiles: the checker reads the exclusion test as above and accepts the pair. Against the library's `+` the checker would accept even without the `excludes` (R-918), but keep the `excludes` so that one program serves both paths. The prelude declares `Number`: its numeral types lie below `Number`, as in the interpreter's library (P-37). The shape uses no code-generator wall (no array literal, no object expression, no `spawn`).
- To show it: a walk test, `ProjectFortress/tests/SelfTypedGroupArrayOps.fss`, run with `harness-one.sh`, expected green. A compiled test, `compiler_tests/SelfTypedGroupArrayOpsCompiled.fss` with a `.test` file of `tests=...`, `link` and `run`, run with `junit.sh`, expected green with `PASS`. If either fails, find the case in `interpreter.md`, "What walk checks", or in `compiler.md`, "The checker's gaps", before you call it new.

**Path and scope.** The validity verdict holds on both paths; it is a rule of the checker and of walk's load check. The test program loads under walk and compiles, today and after the switch-over, with the three conditions above.

**Passages.**
- Orientation, "Traits and objects", second paragraph on self-typed traits: "When the checker applies the overloading rules to a method of `T`, `self` has the type `T[\X\]`, except in its test of whether two domains exclude each other. There `self` has the intersection type of `T[\X\]` and `X` (P-157) ... the library's generic `+` and `-` between an array and a number are valid beside `AdditiveGroup`'s own. Walk reads `self` in the same way, so it loads such a pair in the library and in a program's own component. In two cases walk does not read `self` so ... (R-999, R-1221)".
- Orientation, "Dispatch and overloading": P-152 (exclusion over the whole tuple) and P-157 (the meet of bounds); the P-160 paragraph ("Declare the trait `excludes { Number }` ... Otherwise walk refuses the program at load: 'fails the Meet Rule'. The checker refuses such a pair in one component, but accepts it against the library's `+` (R-918)").
- Orientation, the definition of a self-typed trait (P-146).
- SKILL.md, "How a program runs": "The compiled checker already finds no error in the interpreter's library ... a total of 0".
- Orientation, "Numbers": "The compiler's prelude follows the same design (P-37)."

---

## 35. `Ord[\T extends Ord[\T\]\]` and `Late`: four compiled tests

`Ord` is self-typed: `T` is bounded by `Ord[\T\]` itself, and `Ord` has no `comprises` clause. So in `Ord`'s bodies the checker types `self` as `Ord[\T\] & T`. `Late`'s `lt(self, other: Late)` defines the inherited abstract `lt` at `T = Late`, with the same return type, and needs no `override`. Each program is its own component in `compiler_tests/`. Its `run()` asserts with the compiled two-value `assert`, which takes `ZZ32`, then runs `println("PASS")`.

**(a) `same(self): T = self`; `assert(same(Late(1)).x, 1, "same")`.**
- Today it compiles, links and runs, and prints `PASS`. The checker accepts `self` at `T` without a cast. Plain `self` is not the shape that fails verification (that shape is a `typecase`, below).
- The switch-over changes nothing: no prelude limit is involved, and `println` of a `String` is fine under the one library (R-1098 is only for numbers and booleans).
- No change to the program. `OrdSameCompiled.test`:

      tests=OrdSameCompiled
      link
      run

- Expected through `junit.sh`: green. With no `run_out` key, the run must print `PASS`.

**(b) `larger(self, other: T): T = if lt(other, self) then self else other end`; `assert(larger(Late(1), Late(2)).x, 2, "larger")`.**
- Today it compiles and runs, and prints `PASS`. `self` passes at `other: T` because it is typed `Ord[\T\] & T`. `lt(Late(2), Late(1))` is `false`, so the result is `Late(2)`.
- The known verification failure needs a `typecase`. An `if` with `self` in one branch is not that shape. If the harness shows a `VerifyError` anyway, that is a new finding: record it with a ledger row and an `XXX` pair, as in (d).
- The switch-over changes nothing.
- `OrdLargerCompiled.test`: `tests=OrdLargerCompiled`, `link`, `run`. Expected: green, `PASS`.

**(c) Abstract `getter key(): ZZ32`, `Late`'s `getter key(): ZZ32 = x`, `keyOf(other: T): ZZ32 = other.key`; `assert(Late(1).keyOf(Late(2)), 2, "keyOf")`.**
- Today it compiles and runs, and prints `PASS`.
- `Late` redeclares the abstract getter at the same return type. The checker refuses only a narrower return type in such a redeclaration (R-1094), and applies the Return Type Rule to getters with each receiver read as its declaring type. Either way, an equal return type passes.
- `other.key` reads a getter through `T`'s bound `Ord[\T\]`, a trait, not another type variable, so R-1093 does not apply. `Ord` has no `comprises` clause, so R-1071 does not apply.
- The switch-over changes nothing.
- `OrdKeyOfCompiled.test`: `tests=OrdKeyOfCompiled`, `link`, `run`. Expected: green, `PASS`.

**(d) `chosen(other: T, y: Any): T`, a `typecase` written on lines; `assert(Late(1).chosen(Late(2), "s").x, 1, "chosen")`.**

    chosen(other: T, y: Any): T =
        typecase y of
            s: String => self
            else => other
        end

- Today the checker accepts it and the link succeeds. The run dies with a `VerifyError` when the class that holds the body loads. This is the known shape of R-1070: a `typecase` that gives `self` in one arm and another value in the other.
- The switch-over does not change it: R-1070 is a defect of the code generator, not a limit of the compiler's library.
- The rules give 1. A program that the checker accepts and that then fails verification is recorded as an `XXX` run-time pair asserting the rules' answer.
- Changes to the program:
  - name the component `XXXOrdChosenTypecase`, in its file and its `component` line;
  - print `REACHED` first in `run()`, before `Late(1)` is made;
  - keep the assertion of 1 and the final `PASS`, for a later promotion.
- `OrdChosenTypecaseLink.test`:

      tests=XXXOrdChosenTypecase
      link

- `XXXOrdChosenTypecase.test`:

      tests=XXXOrdChosenTypecase
      run
      run_out_contains=REACHED

- If the class loads before `run()` prints, use `run_out_does_not_contain=REACHED` in place of `run_out_contains=REACHED`. Read R-1070 and its reproducer first to see which: `$T 'R-1070'`. If that reproducer already asserts this very case, add to it instead of writing a new pair. Never key on `PASS`.
- Run all the new files in one call, the plain link file before the `XXX` file:

      ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh ord ProjectFortress/compiler_tests OrdSameCompiled.test OrdLargerCompiled.test OrdKeyOfCompiled.test OrdChosenTypecaseLink.test XXXOrdChosenTypecase.test > <tree>/tmp/junit-ord.txt 2>&1

- Expected: the link test green. The `XXX` test green with "Saw expected failure" or "OK Saw expected exception", and its output contains `REACHED`.
- Show the `XXX` test once more, changed so that the defect does not show: for example, replace `chosen`'s `typecase` with `self` for one run. The harness must then report it red. Then restore it.
- (a) to (c) come with no fix, so each is only seen to pass through the harness.

**Path and scope.** The compiled path, before the switch-over: compiled against the compiler's prelude. All four answers stay the same after the switch-over.

**Passages.**
- Orientation, "Traits and objects": the definition of a self-typed trait (P-146), and "In `T`'s bodies, `self` has the intersection type of `T[\X\]` and `X`. So `floor(self): I = self` ... is valid without a cast ... One shape of a compiled body that returns `self` at `X` fails the JVM's verification when its class loads: a `typecase` that gives `self` in one arm and another value in the other (R-1070)."
- Orientation, the same section: "In a departure, the checker also reads the intersection where an object redeclares an abstract dotted method of `T` at the same parameter types (R-1094) ... accepts them only with the same return type."
- Orientation, preamble: "A sentence that opens 'Until the switch-over' states a limit of the compiler's library", and "Where the rules decide the case, assert their answer in an `XXX` test."
- `references/compiler.md`, "The checker's gaps" (the Return Type Rule for getters; R-1093) and "Traps of the compiled path" (R-1071).
- `references/tests-writing.md`: "How a defect is recorded", item 2 ("a program that the checker accepts and that then fails the JVM's verification (`VerifyError`) ... is one of these"); "Writing an `XXX` test" (the two `.test` files, `REACHED`, "Never use `run_out_contains=PASS`", the run twice); "Where a test goes, and how it passes"; "A test program" (the compiled `assert` takes `ZZ32`).
- `references/tests-running.md`, "Compiled tests" (`junit.sh`, `ONE_JVM=1`).

---

## 38. `Measured[\M extends Measured[\M\]\]` and `Box`: two compiled tests

`Measured` is self-typed (P-146).

**(a) Abstract `size(): Number`, and `Box`'s `size(): ZZ32 = n`.**
- Walk today: loads and runs the program, and prints `PASS`.
- Compiled today: the checker refuses it statically. Where an object redeclares an abstract dotted method of a self-typed trait at the same parameter types, the checker reads the trait's receiver as `Measured[\M\] & M`. At `Box` that is `Box`, so the two declarations have one domain, and the checker accepts only an equal return type. `ZZ32` is narrower than `Number`, so it refuses. The Return Type Rule accepts the pair. This is a departure of the checker (R-1094).
- The rules decide the case (compiles and prints `PASS`), so the test is an `XXX` compile test. The switch-over does not change it: it is the checker's departure, not a prelude limit.
- Change to the program: the component is `XXXMeasuredNarrowSize`, in its file and `component` line. Its `run()` still prints `PASS`.
- `XXXMeasuredNarrowSize.test`:

      tests=XXXMeasuredNarrowSize
      compile
      compile_err_contains=<the checker's message>

- Take the message from the first compile's output and from R-1094's row (`$T 'R-1094'`). If R-1094's reproducer already asserts this case, add to it rather than duplicate.
- Expected through `junit.sh`: green, "Saw expected failure".
- Run it once with the defect removed, then restore it. For example, declare `Box`'s `size(): Number` for one run: the program then compiles, the key is unmet ("Saw wrong failure"), and the test is red.
- Once R-1094 is fixed, promote the test: plain name, `link`, `run`.

**(b) `getter size(): Number` in the trait and `getter size(): ZZ32 = n` in `Box`; `run()` asserts `assert(Box(4).size, 4, "getter size")`, then prints `PASS`.**
- Walk today: loads and runs, and prints `PASS`.
- Compiled today: the checker accepts it. For a redeclared inherited getter, the checker applies the Return Type Rule with each getter's receiver read as the type that declares it: `Box` below `Measured[\M\]`, and `ZZ32` below `Number`. So the rule holds. R-1094 covers abstract dotted methods, not getters.
- It compiles, links and runs, and prints `PASS`. `Box(4).size` has the static type `ZZ32`, which the compiled two-value `assert` takes. The switch-over does not change it.
- No change to the program. `MeasuredGetterSize.test`:

      tests=MeasuredGetterSize
      link
      run

- Expected: green, with `PASS` in the run's output. It comes with no fix, so see it pass through the harness. If the checker refuses it after all, that is a finding beyond R-1094: read the row, then record it.

**Path and scope.** Walk runs both programs today. On the compiled path, before and after the switch-over, (a) is refused statically (R-1094) and (b) compiles and runs.

**Passages.**
- Orientation, "Traits and objects": "When the checker applies the overloading rules to a method of `T` ... In a departure, the checker also reads the intersection where an object redeclares an abstract dotted method of `T` at the same parameter types (R-1094). There the intersection is the object's own type, so the two declarations have one domain, and the checker accepts them only with the same return type. So it refuses a narrower return type in the object, which the rule accepts and walk runs."
- `references/compiler.md`, "The checker's gaps", the Return Type Rule item: "The checker also applies the rule where a type redeclares an inherited getter, with each getter's receiver read as the type that declares it ... The checker refuses a narrower return type where an object redeclares an abstract dotted method of a self-typed trait at the same parameter types (ledger R-1094)".
- Orientation, preamble ("Where the rules decide the case, assert their answer in an `XXX` test").
- `references/tests-writing.md`, "Writing an `XXX` test" ("For a refusal at compile time, write one `XXX` compile test, with `compile` and `compile_err_contains`"), "How `XXX` works" ("Saw wrong failure"), and "Promoting an `XXX` test".

---

## 41. The subscript `[:3:2]` on a list and a string

**Decision.**

- By the rules, an implicit strided subscript `[:b:c]` counts from the left end of the axis, as `l:b:c`. So `[:3:2]` takes indices 0 and 2: `"abcdef"[:3:2]` is `"ac"`, and the list gives `<|"a", "c"|>`.
- Walk today counts back from 3 in steps of 2, with no error (R-609). It takes indices 1 and 3: `"bd"`, and `<|"b", "d"|>`.
- The rules decide the case, so the test is an `XXX` walk test that asserts the rules' answers.
- First read R-609 (`$T 'R-609'`) and `git grep ':3:2'` and `git grep '\[:'` in `ProjectFortress/tests`. If R-609's reproducer already asserts one of these cases, add only the missing case to it. Otherwise write a new file.
- File `ProjectFortress/tests/XXXImplicitStrideSubscript.fss`, component `XXXImplicitStrideSubscript`. Cite the specification by file and section, not by line: the section that defines a subscript by a range with an omitted lower bound, which I would find with `grep -rn` in `Specification/`.

      component XXXImplicitStrideSubscript
      export Executable

      (* A subscript [:b:c] on a list and on a string counts from the left end, as l:b:c (spec: <file>, section "<...>") *)
      run(): () = do
          letters = <|"a", "b", "c", "d", "e", "f"|>
          word: String = "abcdef"
          assert(letters[:3:2] = <|"a", "c"|>, "list [:3:2]")
          assert(word[:3:2] = "ac", "string [:3:2]")
      end

      end

- I use `assert(x = y, msg)` so that the check compares by the type's own `=`: a string's `=` compares text, and a list's `=` compares element by element. The two-value `assert` would fall back to `SEQV` for a type that does not extend `Equality`, and a computed string is a reference object (R-807).
- No `.test` file and no expected-output file.
- The harness: run `explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/XXXImplicitStrideSubscript.fss`. The first `assert` fails under walk, so the test fails as a plain test would. The harness reports it green as an expected failure ("Saw expected failure" or "OK Saw expected exception"; JUnit `OK (1 test)`).
- Run it once more with the expected values set to walk's (`<|"b", "d"|>` and `"bd"`): the test then passes, so the harness reports it red. Then restore the rules' values.
- When R-609 is fixed, the test turns red and is promoted to a plain name.

**Path and scope.** Walk, the interpreter's library: today. R-609 is walk's departure on arrays, lists and strings.

**Passages.**
- Orientation, "Implementation limits": "An implicit strided subscript `[:b:c]` takes the wrong elements under walk, with no error (R-609). On an array, a list or a string, the interpreter's library completes `:b:c` by counting back from `b` in steps of `c`. The specification counts from the left end of the subscripted axis, as `l:b:c`. So `"abcdef"[:3:2]` is `"bd"`, not `"ac"`."
- Orientation, preamble: "Where the rules decide the case, assert their answer in an `XXX` test."
- Orientation, "Traits and objects": "A string's `=` compares text", "A list's `=` stays element by element".
- `references/tests-writing.md`:
  - "A test program": `assert(x = y, msg)`, R-807, and the `(* *)` comments;
  - "Where a test goes, and how it passes": gated with no `.test` file, and green if no `fail` is printed;
  - "How `XXX` works": "Under walk, an `XXX` test is `tests/XXXName.fss` ... green when it fails as a plain test would"; "A green `XXX` test prints `Saw expected failure` or `OK Saw expected exception`";
  - "Writing an `XXX` test": the run twice;
  - "Names, comments, citations": one test per case, and citing the specification by file and section;
  - the rule: no expected-output files.
- `references/tests-running.md`, "Interpreter tests" (`harness-one.sh`).
