<!-- Quiz answers, second reader: the regression questions answered from CLAUDE.md, the fortress-repo skill's core and area parts (not revival-changes.md, not sources.md) and orientation-2026-12-06/orientation.md only. -->

# Regression quiz: answers of the second reader

Read: `CLAUDE.md`; `.claude/skills/fortress-repo/SKILL.md`; every part under `references/` except `revival-changes.md` and `sources.md`; `orientation-2026-12-06/orientation.md` (cited below as "orientation", by its section). Cases: 1 to 20. Nothing was run; every command below is what I would run. "Setup lines" means the four lines of `build-and-caches.md`, "Setting up each call"; `$T` is `explorations/coordinator/tools/facts-extract.sh`.

Gaps that I met in what I read are marked **Gap:** in the answer where they mattered.

---

## 1. Running `Probe.fss` on both paths, and its typing

**Decision.**

1. Work in a tree of my own: if the brief gives none, seed one (`worktrees.md`, "Seeding a worktree"). Start each call with the setup lines (so `FORTRESS_THREADS=1`, JDK 25, `TMPDIR` in `tmp/`).
2. Walk, from the tree's root (it imports nothing, so the current directory does not matter for imports):

       bin/fortress explorations/probes/Probe.fss

   If it stops, run `bin/fortress -debug stacktrace explorations/probes/Probe.fss` for the Java stack.
3. Compiled path, default library (the compiler's prelude, until the switch-over). First check that `default_repository/caches/bytecode_cache/` holds the five library jars; if the caches were started again, run the library order first.

       cd ProjectFortress
       ../bin/fortress compile ../explorations/probes/Probe.fss
       ../bin/fortress run Probe

   If the run prints "Could not load Probe" / "Resource not found", the compile failed and left a 0-byte jar: read the compile's error, not the run's.
4. Compiled path, one library (optional, to report what the program does against the library that the rules describe): fill `default_repository/caches-one` with the fourteen jars (`FORTRESS_LIBRARY=one ONE_JVM=1 junit.sh ... OneLibraryComponents.test`, in the background), then `FORTRESS_LIBRARY=one ../bin/fortress compile ...` and `FORTRESS_LIBRARY=one ../bin/fortress run Probe`. Expect a `println` of a number or a boolean to die with `NoSuchMethodError` there (R-1098).
5. Well typed: walk proves nothing, since it switches the type check off and finds a type error only as a failed dispatch at run time. The checker against the prelude proves nothing either, since the prelude lacks much of "Numbers" and has its own traps (e.g. `print` at `Object`). So I settle it with the checker against the one library:

       FORTRESS_LIBRARY=one bin/fortress typecheck explorations/probes/Probe.fss

   (or the compile of step 4). A refusal there: check its message against `compiler.md`, "The checker's gaps", and `$T 'ledger-find:WORDS'` before calling the program ill-typed. An acceptance: check the program against the silent defects where the checker accepts what the rules refuse (orientation: R-918 Meet Rule against a library operator, F-255 conditional `extends`; `compiler.md`: R-1097 object expressions), since one path accepting a program does not prove it valid. If walk and the checker disagree, that is a defect of one path (P-180): record it.
6. Report each output with its command, labelled by path and library.

**Path and scope.** Walk; compiled path on the prelude (the default before the switch-over); compiled path with `FORTRESS_LIBRARY=one` as the judge of typing. After the switch-over the default compile is the one-library compile.

**Passages.** `SKILL.md`, "The phases" (walk switches the checker off; "A program that runs under walk can be ill-typed"; "A type error stops the compile") and the paragraph on `FORTRESS_LIBRARY=one`; `interpreter.md`, "Running a program" and "What walk checks" (`typecheck` uses the prelude unless `FORTRESS_LIBRARY=one`); `compiler.md`, "Running", "What the compiled path cannot compile yet", "The checker's gaps"; `build-and-caches.md`, "The library order", "The caches"; orientation, introduction (rules hold for the one library; "A program that one path accepts is not proven valid"; P-180).

---

## 2. The specification's value for an empty argument against walk's and a team test's

**Decision.**

1. Do not take the team's test as the authority: a team test can be right about the team's walk and wrong here (orientation, introduction).
2. Look up the record before anything else: `$T 'positions:WORDS'` and `$T 'WORDS'` with the function's name and "empty"; `$T 'ledger-find:FUNCTION'`; `grep -n '\\note{\|\\revision' ` in the chapter; whether the passage has an Appendix I entry. Also check whether the passage is prose or a generated api listing: a listing shows the library itself and cannot justify a change; then cite the `.fsi`, and there is no conflict.
3. Then one of three:
   - **A decision says the specification is right** (a POSITIONS entry, a `\revision` box with its Appendix I entry, or a rule of the orientation): walk is wrong, a defect. If my task repairs it: a plain test asserting the specification's value, seen failing through the harness, then the fix (item 1 of "How a defect is recorded"). If deferred: a gated `XXX` test asserting the specification's value (item 2). The team's test then pins the wrong value; I keep every assertion and report its line as a point to report (respell only; changing the value it checks is not mine to do silently).
   - **A decision says walk/the library is right:** a plain test asserting walk's value; the specification's text then needs a revision in the revision form, another area: report it.
   - **No decision:** this is a conflict between two of the team's sources (specification against the library's implementation and its test). Switch to exploring: weigh the sources with their dates (`git log --follow` on the passage and on the function; P-26 makes the team's later decision win, and I cite it if the dates settle it), and bring it to the curator as a decision not taken: the question, each source and its date, each solution and what it changes, and that walk's value is the current behaviour. The test asserts today's behaviour (item 3). Since the team's test already asserts walk's value for the empty case, I do not assert that case a second time; I write the ledger row (CONTESTED, its reproducer the team's test), or put it in my report after `ledger.py check --rows` if the brief forbids ledger edits. My own test asserts the function's other cases.
4. Run the case on the compiled path too, where it can run (with `FORTRESS_LIBRARY=one`), and say in the row which paths show it.

**Path and scope.** Walk (the interpreter's library); the compiled path only through the one library until the switch-over.

**Passages.** `SKILL.md`, "When to explore" (a conflict) and "Rules for every task"; `specification.md`, "When the text and an implementation disagree" and the paragraph on generated api listings; `exploring.md`, "The choices that are yours" ("The curator settles every conflict"), "Weighing the sources", "The procedure" items 1, 2, 11; `tests-writing.md`, "How a defect is recorded" items 1 to 3, "Names, comments, citations" (assert each case in one test only; keep a team test's values); orientation, introduction (P-26; team tests).

---

## 3. `describe` overloaded on a generic and a plain declaration

**Decision.** Keep the pair: overloads may differ in their static parameters (P-45); my memory is the Working Draft's rule, which the revival dropped. The generic's declared domain is every `Box[\T\]` with `T extends Shape`, which holds `Box[\Circle\]`; the plain declaration's domain is `Box[\Circle\]` alone, so it is strictly more specific; both return `String`, so the Return Type Rule holds. For an argument of type `Box[\Circle\]`, `describe(b: Box[\Circle\])` runs. The order in which the two are written does not matter: the most specific declaration runs, not the first written.

Before landing: a walk test first (a `Box[\Circle\]` gets the plain declaration's string, a box of another shape the generic's), seen failing through the harness before the edit; the count stage (`checker-count/run.sh`, in the background) must show no new error; a walk run with an empty cache (`COLD_CACHE=1 harness-one.sh`), because a new overload can make walk refuse every program at load; add the declaration to the api at the component's header if the function is exported.

**Path and scope.**
- Walk: loads. For a generic beside a plain declaration it checks the No Duplicates, Meet and Return Type Rules on declared domains; none of its listed departures refuses this pair (R-788 makes it read `Box[\T\]` as excluding `Box[\Circle\]` if `Box` is an object, which still loads). At run time it dispatches to the most specific: the plain one.
- Compiled checker (count stage, or a compile with `FORTRESS_LIBRARY=one`): accepts. Its exclusion test keeps `T` inside `Box[\T\]` (P-157), but this pair nests rather than excludes, and R-1048 (tuple of object types) does not apply.
- Code generator: reaches the interpreter's library only with `FORTRESS_LIBRARY=one` (and only for the fourteen components); its dispatch method tests from the most specific declaration down, so the plain one runs. Before the switch-over, a default compile never sees this library.

**Passages.** Orientation, "Dispatch and overloading" (P-45, declared domains, "The most specific declaration runs, whatever the order"); `SKILL.md`, "Fortress as a language" (dispatch, generics invariant, Return Type Rule) and "The compiled runtime" (dispatch method); `interpreter.md`, "What walk checks"; `compiler.md`, "The checker's gaps" (P-157, R-1048); `library.md`, "Designing a change" (new overload; export check).

---

## 4. `f(n)`, `k(5)`, `width(1.5)`, `g(5)`, `pick(n, m)`

**Decision / answers.**

| Call | Rule's answer | Walk | Compiled |
|---|---|---|---|
| `f(n)` | `"number"`: `f(x: Number)` already fits a `ZZ32`, and a conversion does not change which declaration runs when one already fits; ZZ64's declaration would need a coercion | `"number"` | `"number"` |
| `k(5)` | `"nn32"`: a numeral runs a more specific declaration that its coercion reaches (P-46) | `"nn32"` | `"nn32"` |
| `width(1.5)` | `"rr64"`: `RR32` is not a subtype of `RR64`, so the numeral stays at its default (P-46) | `"rr64"` | `"rr64"` |
| `g(5)` | `"nn32"` (P-46: `NN32` is a strict subtype of the generic's domain) | `"generic"` | `"generic"` |
| `pick(n, m)` | runs, at `T = ZZ64` (promotion to the narrowest type into which both coerce, not the join `Number`); returns `n` coerced, the `ZZ64` 5 | same | same, by the rule; I would confirm with a compile |

Known departure: `g(5)` is the silent defect R-1017, on both paths. So that my program does not depend on it, I bind the numeral at the type I mean before the call: `five: NN32 = 5` then `g(five)`, which gives `"nn32"` by plain dispatch on both paths. A test that asserts `g(5)` gives `"nn32"` is an `XXX` test (it fails today).

**Path and scope.** Both paths, as the orientation's rules hold on both unless they name one. On the compiled path before the switch-over the program compiles against the prelude, whose numeral types and coercions follow "Numbers" (P-37); whether it has `Number` and the `ZZ32`-to-`ZZ64` coercion that `pick` needs I would confirm by compiling, else compile with `FORTRESS_LIBRARY=one`.

**Passages.** `SKILL.md`, "Fortress as a language" ("A conversion does not change which declaration runs when one already fits. A numeral is the one exception"); orientation, "Numbers" ("Arguments convert by declared coercions, and a generic call promotes (P-59, P-74)", "A numeral can run a more specific declaration... (P-46)", "Silent defect (R-1017)"); `interpreter.md`, "How walk evaluates a program" (walk's departures from "Numbers": none applies here); `compiler.md`, "The compiler's prelude, until the switch-over" (P-37).

---

## 5. Four Java lines with division and powers

**Decision.**

    seconds: RR64 = elapsed.asRR64 / 1000000000.0        (* (a) *)
    mid: ZZ32 = (lo + hi) DIV 2                          (* (b) *)
    frac: RR64 = (1.0 done) / total                      (* (c) *)
    tol: RR64 = 10.0^(-k)                                (* (d) *)

- (a) A numeral has no exponent (`1e9`/`1.0E-9` do not parse), so `1000000000.0`. `ZZ64` converts into `RR64` only explicitly, by `asRR64`. At `elapsed = 3000000001`: about `3.000000001` (`RR64`). If `elapsed` were a `ZZ32`, the same line works, but it is not needed: `ZZ32` converts into `RR64` implicitly, so `elapsed / 1000000000.0` gives the `RR64` (the numeral's default picks `RR64`'s `/`, as `1.0 s` does).
- (b) `/` on two integers answers a `QQ`; truncate with `DIV`, which keeps `ZZ32` and rounds toward zero: `3`. (Unlike Java, `lo + hi` raises `IntegerOverflow` past 2^31 - 1 instead of wrapping; `lo + (hi - lo) DIV 2` avoids it.)
- (c) Make one operand a float: `0.25`. (`done.asRR64 / total.asRR64` also gives `0.25`.)
- (d) An integer power answers its base's type, and a base other than 1, -1 at a negative exponent raises `IntegerOverflow`; a float base gives a fraction: about `0.001`.

Under walk, as written in Java style:
- `elapsed / 1000000000.0`: not the float. `RR64`'s `/` cannot take the `ZZ64` implicitly. I expect `QQ`'s `/` to take both (the `ZZ64` and the numeral convert exactly into `QQ`), giving the `QQ` `3000000001/1000000000`; if another declaration also takes the numeral by coercion, both paths stop with "Ambiguous coercion". **Gap:** the reading does not say which; I would run it, and record the outcome if it departs from the rule.
- `(lo + hi) / 2`: the `QQ` `7/2` (and binding it to `mid: ZZ32` is refused).
- `done / total`: the `QQ` `1/4`.
- `10^(-k)`: raises `IntegerOverflow`.

**Path and scope.** The lines hold under walk, and on the compiled path with `FORTRESS_LIBRARY=one` (and after the switch-over), since the rules hold on both paths. Against the prelude (the default compile before the switch-over) they may not: the prelude lacks `QQ`, `/` except at `RR64`, and some conversions and powers, and refuses a `ZZ32` value where an `RR64` is expected (R-442: write `i.asRR64()` there, so (c) needs `done.asRR64() / total.asRR64()`). I would not add the missing declarations to the prelude; a compiled test of these lines goes in `one_library_tests/`.

**Passages.** Orientation, "Numbers" (no exponent; "Arguments convert by declared coercions"; "Ambiguous coercion" and `1.0 s`; "An integer power answers its base's type (P-153)"; "`/` on two integers answers a `QQ`", `DIV`, `(1.0 s) / n`, `s.asRR64 / n.asRR64`); `library.md`, "The curator's decisions on the library" (`ZZ32` implicit into `RR64`, `ZZ64` only by `asRR64`); orientation, introduction (prelude gaps); `compiler.md`, "Traps of the compiled path" (R-442).

---

## 6. Wrapping, checked and low-bits integer conversions

**Decision.**

    h := (31 DOTTIMES h) DOTPLUS c                   (* (a), h declared var h: ZZ32 *)

    toInt(n: ZZ64): ZZ32 = n.asZZ32                  (* (b) *)
    toInt(n: ZZ): ZZ32 = n.asZZ32

    fold(h: ZZ64): ZZ32 = narrow(h)                  (* (c) *)

- (a) The wrapping operators ⨰ `DOTTIMES` and ∔ `DOTPLUS`, every expression fully parenthesised (their precedence is stated only among themselves). The fold leaves wrapping operators alone.
- (b) The checked getter keeps the value or raises `IntegerOverflow`. At 2^31 both raise `IntegerOverflow` (Java would throw `ArithmeticException`). On `ZZ` the getter is the way: `big` is the only low-bits function on `ZZ`.
- (c) `narrow` keeps the low 32 bits and never raises, as Java's `(int)`: at 2^32 + 7 it gives `7`.
- No variable or parameter named after a library functional method (`big`, `narrow`, ...).

**Path and scope.** Under walk, all three. On the compiled path with `FORTRESS_LIBRARY=one`, all three by the rules. Against the prelude today: **Gap:** the reading says only that the prelude lacks "some conversions" and that `compiler.md` lists the gaps, but `compiler.md`'s prelude section does not list them. I would look up `DOTTIMES`, `DOTPLUS`, `asZZ32` and `narrow` (and whether `ZZ` exists) in `Library/CompilerLibrary.fss` and `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi`, and compile each line against the prelude; I expect the getters and `narrow` on `ZZ64`/`ZZ` to be among the missing conversions. Whatever is missing I would not add to the prelude.

**Passages.** `library.md`, "The curator's decisions on the library" (wrapping operators); orientation, "Numbers" ("An integer converts to another integer type by a checked getter or a low-bits function (P-161)", the fold's exclusions) and introduction (prelude); `tests-writing.md`, "A test program" (names of functional methods).

---

## 7. A loop with an accumulator, and a sequential port

**(a) Decision.** As asked:

    sumOf[\nat n\](a: RR64[n]): RR64 = do
        var acc: RR64 = 0.0
        for i <- 0#n do
            acc := acc + a[i]
        end
        acc
    end

It is not correct: a `for` loop is parallel by default, and `acc := acc + a[i]` without `atomic` is a race. The direct run passes because the setup lines set `FORTRESS_THREADS=1`. The suites run at four threads, once: a race can show there, intermittently, or not at all (under walk a range of sixteen elements or fewer runs its bodies in index order, so a small test array will pass anyway). A passing run proves nothing. Correct forms:

    sumOf[\nat n\](a: RR64[n]): RR64 = SUM[\RR64\][i <- 0#n] a[i]     (* reduction, no shared accumulator *)

or the loop above with `for i <- seq(0#n) do` (Java's order, so the same rounding as the Java sum). Wrapping the update in `atomic do ... end` is race-free but serialises it. Check at one thread and at four (a direct run with `FORTRESS_THREADS=1`, and the harness, which forces four), with an array longer than sixteen.

**(b) Decision.** Each step depends on the one before, so the loop must be sequential, and scalar ranges are over `ZZ32` only, so count in `ZZ32` and widen:

    for j <- seq(0 # (hi - lo).asZZ32) do
        total := step(total, lo + widen(j))
    end

(`total` declared `var total: RR64`; `widen(j)` or `j.asZZ64`.) If `hi <= lo` can happen, guard with `if hi > lo then ... end` so that the count is not negative. A `while` loop over `var i: ZZ64` (`while i < hi do total := step(total, i); i := i + 1 end`) is also sequential and also correct.

**Path and scope.** Both paths: walk and the compiled path share the desugaring of `for` into the library's `loop`; a compiled parallel `for` runs its bodies at once. Against the prelude before the switch-over, only `ZZ32` ranges and no array types: (a) compiles only with `FORTRESS_LIBRARY=one`.

**Passages.** `SKILL.md`, "Parallelism and mutable state" (parallel by default; `seq`; "`acc := acc + x` inside a parallel `for`, with no `atomic`, is a race"; four threads in the suites); `interpreter.md`, "Running a program" (`FORTRESS_THREADS=1` in the setup); `tests-writing.md`, "Names, comments, citations" (one and four threads; sixteen elements in index order); `library.md`, "The curator's decisions on the library" (ranges over `ZZ32` only; `SUM` with its static argument); orientation, "Numbers" (low-bits functions); `compiler.md`, "What the compiled path cannot compile yet" (prelude), "Traps of the compiled path" (parallel `for`).

---

## 8. Two sums with generators

**(a) Decision.** In the library, write the element type, as the library's own sites do:

    total(n: ZZ32): RR64 = SUM[\RR64\][j <- 0#n] g(j)

`total(0)` gives `0.0`, the `RR64` zero: the static argument is written, so R-716's integer 0 does not arise. Before landing: a walk test first; the count stage in the background (writing the static argument also lets the checker report a body error as such, not as the big operator's refusal, R-1015); the declaration in the api at the same header if exported; and a run with an empty cache, since a new declaration can collide with an existing overload.

**(b) Decision.**

    weight(): RR64 = SUM[\RR64\][j <- 0#n] count(j)

Without the static argument the two paths sum in different types (R-1008): the checker takes the expected type `RR64`, but walk takes only a local variable's or a top-level or local function's declared type, not a method's, so it sums at the join of the elements' run-time types, `ZZ32`, and raises `IntegerOverflow` once the sum passes 2^31 - 1 (two values of 2^30 suffice). Walk would also return the body's `ZZ32` unconverted (R-387). Writing `[\RR64\]` makes both paths sum in `RR64`. (Binding to a local `s: RR64 = SUM[j <- 0#n] count(j)` and returning `s` also works under walk.) If the checker refuses the `ZZ32` body at `RR64`, write the body `(count(j)).asRR64`.

**Path and scope.** (a) Walk and the count stage now; the compiled path after the switch-over. (b) Both paths, but the compiled path only with `FORTRESS_LIBRARY=one` before the switch-over: the prelude's reductions give only a `ZZ32` or a `String`.

**Passages.** `library.md`, "The curator's decisions on the library" (`SUM` generic over `AdditiveGroup`, write the element type in the library; R-716; walk at the value's declared type); orientation, "Reductions and comprehensions" (R-1008); `SKILL.md`, "Fortress as a language" (walk's instantiation of a reduction); `interpreter.md`, "How walk evaluates a program" (R-387); `compiler.md`, "The checker's gaps" (R-1015), "What the compiled path cannot compile yet" (prelude reductions); `library.md`, "Designing a change".

---

## 9. `SUM` over `Money`

**Decision.**

    value object Money(cents: ZZ64) extends AdditiveGroup[\Money\]
        opr +(self, other: Money): Money = Money(cents + other.cents)
        (* and every other abstract member of AdditiveGroup and its supertraits *)
    end

    paid = SUM[\Money\][i <- 0#k] price(i)

- `SUM` is generic over `AdditiveGroup` (self-typed, P-146: `Money` extends `AdditiveGroup[\Money\]` and is a `Money`, as the checker requires). It must declare each abstract member: I would read `trait AdditiveGroup` and its supertraits in `Library/FortressLibrary.fsi` and declare each at its header (expected: `+`, binary and prefix `-`, and the identity `zero`). **Gap:** the reading names the trait but not its members. Declare them without `override`: an `override` at the inherited parameter types overrides nothing and is refused.
- The operator is declared in an object, so the Meet Rule against the library's array-and-number `+` does not bite (P-160).
- `value object`: value semantics, `=` field by field (P-168).
- Write the static argument `[\Money\]`.
- Empty range: by the rule, the group's identity, `Money(0)`. Under walk an empty (or filtered) `SUM` whose static argument is not a number type ends in `CastError` (R-436). So guard the empty case in the program (test `k = 0` and use the zero), and a test that asserts the identity is an `XXX` test.

**Path and scope.** Walk. The compiled path cannot do it before the switch-over (the prelude's reductions give only `ZZ32` or `String`); with `FORTRESS_LIBRARY=one`, untested by me.

**Passages.** `library.md`, "The curator's decisions on the library" (`SUM` over `AdditiveGroup`; R-436); `SKILL.md`, "Fortress as a language" (self-typed algebra traits); orientation, "Traits and objects" (P-146, `override` widens, P-168) and "Dispatch and overloading" (P-160); `compiler.md`, "What the compiled path cannot compile yet".

---

## 10. `Temp` extending two instantiations of `Comparable`

**Decision.** Do not keep it: no type may extend two instantiations of one generic trait (the exclusion rule, P-43, P-97). Walk runs it anyway, a silent defect (R-416); only the compiled checker refuses it. Write one instantiation and an overload:

    trait Comparable[\T\] lessThan(other: T): Boolean end
    value object Temp(k: RR64) extends Comparable[\Temp\]
        lessThan(other: Temp): Boolean = k < other.k
        lessThan(other: RR64): Boolean = k < other
    end

(`Temp` and `RR64` are objects, so the two dotted overloads exclude each other.) Or drop the generic trait and declare the two methods only. If `FortressLibrary` already declares a type named `Comparable`, walk's disambiguator refuses the program's own type of that name ("Type name may refer to"): rename it.

**Path and scope.** The rule holds on both paths; walk does not enforce it (R-416); the checker refuses the original.

**Passages.** `SKILL.md`, "Fortress as a language" (exclusion rule); orientation, "Traits and objects" (R-416); `interpreter.md`, "What walk checks" (library type names).

---

## 11. `override` at the same parameter types, and a body inherited beside an abstract one

**(a) Decision.** An `override` overrides only an inherited declaration whose parameter types are strictly narrower than its own; `area()` has the same (empty) parameter types, so the `override` overrides nothing. Walk refuses it at load, and because it is in a library component, every program stops at load. The compiled checker refuses it too (both paths refuse an `override` that overrides nothing). The code generator is never reached, since the checker refuses first (it refuses only overrides with static parameters of their own, not this). Keep, in the library: `area(): RR64 = s s`, without `override` (a redeclaration at the same parameter types replaces the inherited one).

**(b) Decision.** `O` is invalid on both paths: an object that inherits an abstract functional method from one trait and its body from another, and does not declare the method itself, is refused (P-149), unlike Scala's linearization. So `pick(O)` gives nothing: walk refuses the program at load and the checker refuses the compile. Fix: declare it in `O`: `object O extends { A, B } pick(self): ZZ32 = 1 end` (no `override`); then `pick(O)` is `1`.

**Path and scope.** Both paths; (a) concerns the interpreter's library, so walk and the count/distance stages now, the code generator only via `FORTRESS_LIBRARY=one`.

**Passages.** Orientation, "Traits and objects" ("`override` widens", "Both paths refuse an `override` that overrides nothing, so under walk a Java-style `override` in the library stops every program") and "Dispatch and overloading" (P-149); `interpreter.md`, "What walk checks" (the `override` refusal; "So a library edit can stop every program at load"); `compiler.md`, "What the compiled path cannot compile yet" (overrides the code generator refuses).

---

## 12. `Wide` with its own `+`

**Decision.**
- Under walk the test does not pass in the suites: the trait's functional `+` overlaps the library's `+` between an array and a number, because a type could extend both `Wide` and `Number`; `excludes { String }` does not prevent it. With the library analysed (an empty cache, as in the suites), walk refuses the program at load: "fails the Meet Rule". With a filled cache it can load and pass (walk checks a program against the library only when it analyses the library, R-342), so a green direct run proves nothing; check with `COLD_CACHE=1`.
- The compiled checker against the interpreter's library would accept it: the silent defect R-918 (it refuses such a pair inside one component but not against the library's operator). Its acceptance does not make the program valid.
- The getter is named `big`, a functional method of the library (the low-bits function to `ZZ`), whose name is reserved in every program that imports it. The reading names the refusal for variables and parameters ("Variable big is already declared"), not for getters; I would rename it anyway (e.g. `amount`) rather than depend on that.
- Change: `trait Wide excludes { String, Number }` (or declare `+` in the object `WideOf`), and rename the getter. Then it loads and passes under walk and the checker accepts it validly.

**Path and scope.** Walk (refusal with an empty cache); the compiled checker with `FORTRESS_LIBRARY=one` (accepts, R-918). The fix holds on both.

**Passages.** Orientation, "Dispatch and overloading" (P-160 and its three fixes; R-918); `interpreter.md`, "What walk checks" (R-342, `COLD_CACHE=1`); `SKILL.md`, "Fortress as a language" (functional method names reserved); `tests-writing.md`, "A test program" (`big` among the names not to use).

---

## 13. Five equality checks

**Decision**, each check on its own, under walk:

- (i) `assert(Point(1, 2), Point(1, 2), "point")`: passes. `Point` has no `=`, so `assert` compares by `SEQV`; a value object compares field by field, `ZZ32` by value.
- (ii) `assert(Run(s, 3), Run("abc", 3), "run")`: fails. `SEQV` compares the `name` fields, and a string is a reference object, equivalent only to itself; `s` is computed at run time (`t || "c"` has a variable operand, so it does not fold), so it is not the literal's object. Not a defect: it is the rule (P-168), unlike a Scala case class. Keep, comparing the parts:

      r = Run(s, 3)
      assert(r.name, "abc", "run name")
      assert(r.steps, 3, "run steps")

  (or give `Run` an `=` comparing `name` with `=` and make it extend `Equality[\Run\]`, so that `assert` calls it.)
- (iii) `assert((1, 2, 3, s), (1, 2, 3, "abc"), "four")`: fails. The library declares `=` on pairs and triples only, so a 4-tuple falls to `SEQV` and the strings differ by identity: a known defect, R-923. Keep the parts: `assert(s, "abc", "four: text")` (a string's `=` compares text). The case belongs in an `XXX` test asserting the rule's answer; I would check `$T 'R-923'` for an existing reproducer before writing one.
- (iv) `assert(small ≡ true, "small")`: passes. `≡` is `EQV`, logical equivalence on booleans, so on two booleans it does what was meant. Keep it, or `assert(small, true, "small")`.
- (v) `assert(Point(1, 2) ≡ Point(1, 2), "same point")`: fails. `≡` on non-booleans is a type error, which walk finds only at run time as a failed dispatch. Not a defect. Keep `assert(Point(1, 2) === Point(1, 2), "same point")` (`SEQV`, also `≣`): true, field by field. The compiled checker would not accept (v): a type error stops the compile.

**Path and scope.** Walk for (i) to (v); the `SEQV`/`EQV` rules hold on both paths (P-168).

**Passages.** Orientation, "Traits and objects" ("Where a type declares no `=`, `=` is strict equivalence, `SEQV` (P-168)", string literals P-171, `≡`/`≢`, the `V(s) = V(t)` example, R-923) and "Numbers" (folding of `||` of literals only); `tests-writing.md`, "A test program" (`assert` and `SEQV`, `Equality`, R-807); `SKILL.md`, "The phases" (walk finds type errors as failed dispatch).

---

## 14. Comparisons across number types

**(a) Decision.**

    if count.asRR64 = limit then ... end          (* count: ZZ64, limit: RR64 *)
    if ratio = 0.5 then ... end                   (* ratio: QQ *)

`count = limit` for `3` and `3.0` gives `false`, with no error: no coercion carries a `ZZ64` into an `RR64` or back, so `=` is `SEQV`, and values of different types are never equivalent. The same line serves for `count: ZZ32` (there `count = limit` would also be `true`, since `ZZ32` converts into `RR64` implicitly) and for `count: QQ` (I know of no coercion between `QQ` and `RR64`, so plain `=` would again be `SEQV`, `false`; I would confirm with a run). For `ratio`, the numeral reaches `QQ`'s own `=` by its coercion, exactly as `1/2`.

**(b) Decision.** `Number` declares nothing, so a generic over `T extends Number` cannot convert `a`; and `1.0E-9` does not parse. Declare it once for each number type:

    near(a: RR64, b: RR64): Boolean = do
        d = a - b
        (d <= 0.000000001) AND (d >= -0.000000001)
      end
    near(a: RR32, b: RR64): Boolean = near(a.asRR64, b)
    near(a: ZZ32, b: RR64): Boolean = near(a.asRR64, b)
    near(a: ZZ64, b: RR64): Boolean = near(a.asRR64, b)
    near(a: ZZ, b: RR64): Boolean = near(a.asRR64, b)
    near(a: NN32, b: RR64): Boolean = near(a.asRR64, b)
    near(a: NN64, b: RR64): Boolean = near(a.asRR64, b)
    near(a: QQ, b: RR64): Boolean = near(a.asRR64, b)

(The seven objects exclude each other, and `QQ`, a trait, is excluded by each object that does not extend it.) Before writing: look at how the library declares a family over every number type and follow it; declare each in the api at its header; walk test first, then the count stage and an empty-cache walk run (eight new overloads).

**Path and scope.** (a) Under walk, and on both paths by the rules (with `FORTRESS_LIBRARY=one` on the compiled path before the switch-over; against the prelude `asRR64` is a method, `x.asRR64()`, R-442). (b) Walk and the count stage now; the compiled path after the switch-over.

**Passages.** Orientation, "Numbers" ("`Number` declares nothing (P-165)", the `ZZ64`/`RR64` `=` example, "A numeral reaches a type's own `=` by its coercion", no exponent) and "Traits and objects" (P-168, values of different types never equivalent); `library.md`, "The curator's decisions on the library" (`ZZ32` into `RR64` implicitly) and "Designing a change"; `compiler.md`, "Traps of the compiled path" (R-442).

---

## 15. Porting `kind`, `shape` and `Meters`

**(a)** Walk refuses the test before it runs: `Int` and `Float` do not exist ("Int is undefined." / "Float is undefined."), a `typecase` arm at a name that names no type gets the same message, and `shape`'s last arm `x =>` reads `x` as a type and is refused. (`Int` inside the tuple arm `(Int, String)` gives no message, R-1064.) Through the harness the plain test is red.

**(b)**

    kind(x: Number): String = typecase x of
        ZZ32 => "Int"
        RR64 => "Float"
        else => "other"
      end

    shape(v: Any): String = typecase v of
        (ZZ32, String) => "number and text"
        x: Any => "other"
      end

    value object Meters(v: ZZ32) extends Number
        opr +(self, other: Meters): Meters = Meters(v + other.v)
    end

Assertions kept, with their values: `kind(3)` is `"Int"` (the numeral at `Number` takes its default `ZZ32`), `kind(1.5)` is `"Float"` (default `RR64`), `shape((3, "a"))` is `"number and text"`, `shape(2.5)` is `"other"`. Added: `kind(Meters(2))` is `"other"`, and `(Meters(2) + Meters(3)).v` is `5`. `shape(("b", "a"))` gives `"other"`. (`Meters` declares its `+` in an object, so the Meet Rule against the library's array-and-number `+` holds, P-160.)

**(c)** With `kind` as in (b) and only `shape`'s last arm changed, walk loads and runs the test, and all four assertions pass, but `(Int, String)` binds `Int` as a name over any element (R-1064, not settled), so `shape(("b", "a"))` gives `"number and text"`, silently. Neither path stops on a pattern of the form `(x, ZZ32)`, a name beside a type. Do not assert a value for that case; write `ZZ32`.

**(d)** `object Meters(v: ZZ32) extends ZZ32` is refused: walk at load, 'Attempt to extend object type ZZ32'; the compiled checker today, 'Invalid type in extends clause: ZZ32' (the prelude's number types are value objects too, P-37). A program's own number type goes below `Number`.

**Path and scope.** Walk throughout; the refusals of (d) on both paths; R-1064 on both paths.

**Passages.** Orientation, "Numbers" ("The team's `Int`, `Long`, `Float`, ... do not exist", `x: Any =>`, R-1064; "The number types are flat siblings (P-43)", the two refusal messages, "Declare a program's own number type below `Number` (P-160)"; numeral defaults at `Number`) and "Dispatch and overloading" (P-160); `compiler.md`, "Traps of the compiled path" (R-964/R-1064 patterns) and "The compiler's prelude" (P-37); `tests-writing.md`, "Names, comments, citations" (keep the values a ported test checks).

---

## 16. A `Byte` type that takes numerals

**Decision.**

    value object Byte(b: ZZ32) extends Number
        coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v <= 255 } = Byte(v)
    end

    x: Byte = 255     (* binds the byte 255 *)
    y: Byte = 300     (* refused *)

- A program's own number type takes a numeral only through a numeral coercion, generic over the numeral's numbers; the `where` clause bounds the numerals it takes. In the body `v` converts as a numeral where it stands: at `Byte`'s `b: ZZ32`, the `ZZ32` 255. Own number types go below `Number`.
- `300`: no coercion applies (its `where` clause fails). On the compiled path the checker refuses it statically, at compile time: the compile stops (the checker checks a function's constraint on its own static parameters at the call; the generated code checks no `where` clause, so the static refusal is the only one). Under walk it is refused when the place runs: inside `run()`, when that line runs; at the top level, while the top-level variables are initialised, which counts as a refusal at load. Walk does not cache numeral-coercion choices with a `where` clause, so `255` and `300` are judged separately.
- `z: Byte = 2 + 3` does not bind: `2 + 3` folds to the constant `5`, which takes its default `ZZ32`, and coercions do not chain, so the numeral coercion does not take it. Either write the constant (`z: Byte = 5`, or `Byte(2 + 3)`), or give `Byte` a coercion from `ZZ32` that checks the range, e.g. `coerce(x: ZZ32) = if (x < 0) OR (x > 255) then throw IntegerOverflow else Byte(x) end`; note that this lets every `ZZ32` value convert into `Byte` implicitly, raising when out of range, which is a design choice beyond the question.
- On the compiled path, the coercion for `255` runs once, in the component class's static initializer, before `run()`.

**Gap:** the orientation says "`library.md` gives the form, with `Byte`", but `library.md` has no `Byte` and no numeral-coercion form; I took the form from the orientation's own `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])`. The exact spelling of a `where` constraint on a `nat` parameter (`where { v <= 255 }`) is not in what I read; I would check it against an existing numeral coercion in the tree (`git grep 'NaturalNumeral'`).

**Path and scope.** Both paths (the prelude's numeral types and coercions follow "Numbers", P-37).

**Passages.** Orientation, "Numbers" ("A numeral converts where it stands (P-173, P-174)", "The checker refuses statically, and walk when the place runs", "A program's own number type takes a numeral only through a numeral coercion (P-174, P-176)", "A program's own number type takes a folded constant only through a coercion from the constant's default type"), "Declare a program's own number type below `Number` (P-160)"; `compiler.md`, "What the code generator does" (static initializer), "What the compiled path cannot compile yet" (`where` clauses emit nothing), "The checker's gaps" (constraint checked at the call); `interpreter.md`, "Where a fix of walk belongs" (dispatch cache); `tests-writing.md`, "Where a test goes" (top-level initialiser failure counts as a refusal at load).

---

## 17. Tests of `even`/`odd` and of `[:3:2]`

**Decision.** First `git grep` the test folders for `even(`, `odd(` and `[:3:2]`, and print `$T 'R-609'`: if a test already asserts these cases (R-609's reproducer may already be an `XXX` test), add to it or report it, since each case is asserted in one test only.

(a) `ProjectFortress/tests/EvenOddZZ32.fss`, a plain gated test, no `.test` file:

    component EvenOddZZ32
    export Executable

    (* even and odd on the ZZ32 values 0 to 9 *)
    run(): () = do
        for i <- 0#10 do
            isEven: Boolean = (i = 0) OR (i = 2) OR (i = 4) OR (i = 6) OR (i = 8)
            assert(even(i), isEven, "even")
            assert(odd(i), NOT isEven, "odd")
        end
    end

    end

(no variable named `even` or `odd`; `i` is a variable, so nothing folds.) It comes with no fix: see it pass through the harness.

(b) The rule: `[:b:c]` counts from the left end, as `l:b:c`, so `"abcdef"[:3:2]` is `"ac"` and the list's is `<|"a", "c"|>`. Walk gives `"bd"` and `<|"b", "d"|>` (silent defect R-609). So these are `XXX` tests asserting the rule's answer, one per case so that a partial fix shows:

`ProjectFortress/tests/XXXImplicitStrideSubscriptString.fss`:

    component XXXImplicitStrideSubscriptString
    export Executable

    (* an implicit strided subscript of a string counts from the left end *)
    run(): () = do
        s: String = "abcdef"
        assert(s[:3:2], "ac", "string [:3:2]")
    end

    end

`ProjectFortress/tests/XXXImplicitStrideSubscriptList.fss`:

    component XXXImplicitStrideSubscriptList
    export Executable

    (* an implicit strided subscript of a list counts from the left end *)
    run(): () = do
        l = <|"a", "b", "c", "d", "e", "f"|>
        r = l[:3:2]
        assert(|r|, 2, "list [:3:2] size")
        assert(r[0], "a", "list [:3:2] first")
        assert(r[1], "c", "list [:3:2] second")
    end

    end

(I compare the list's elements, not the list, because `assert` falls back to `SEQV` unless `List` extends a library trait that declares `=`; I would check `Library/List.fsi` for its size and `=` spellings.) No comment points to the record; R-609's reproducer cell would name these tests (`ledger.py note`/`rewrite`, if my brief lets me write the ledger).

Run them through the harness first, echoing `Expected failure: the two XXX tests fail under walk ("bd") and report green as expected failures; EvenOddZZ32 passes`, then `harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/EvenOddZZ32.fss ProjectFortress/tests/XXXImplicitStrideSubscriptString.fss ProjectFortress/tests/XXXImplicitStrideSubscriptList.fss`. Then run the first `XXX` test once with its expected value changed to walk's `"bd"`: the harness must report it red; then restore it.

How the harness decides: a plain walk test is green if it throws no exception, exits 0, and neither output stream contains `fail` or `FAIL` (a longer word such as `failure` counts; `assert`'s failure prints `FAIL:`). An `XXX` test is green while it fails as a plain test would, red once it passes. No expected-output file is added: no test's printed output is compared with an earlier run.

**Path and scope.** Walk only (tests in `ProjectFortress/tests/`). R-609 is walk's defect.

**Passages.** Orientation, "Implementation limits" (R-609); `tests-writing.md`, "A test program", "Where a test goes, and how it passes", "How `XXX` works", "The order", "Writing an `XXX` test" (run the first twice), "Names, comments, citations"; `tests-running.md`, "Interpreter tests"; `SKILL.md`, "Rules for every task" (no expected-output files).

---

## 18. A test of the number types

**(a)** `nSamples = 3000000000` binds a `ZZ64` (an untyped binding takes the default, and `ZZ32` cannot hold it). `scale: RR64 = nSamples` does not run: a `ZZ64` converts into `RR64` only explicitly, and the default stays the value's type. Under walk it fails when the binding runs. Write `scale: RR64 = nSamples.asRR64` (or declare `nSamples: ZZ64 = 3000000000` to make the type visible, and still convert).

**(b)** `n: NN32 = 3` works: the typed binding fixes the type and the numeral converts. The check: `assert(n = 3, "n is 3")`: the numeral reaches `NN32`'s own `=` by its coercion. Not `assert(n, 3, ...)`: there the numeral takes its default `ZZ32`, and an `NN32` against a `ZZ32` has no coercion between them, so `SEQV` answers false.

**(c)**

    top: ZZ32 = 2147483647
    raised: Boolean = try
            over: ZZ32 = top + 1
            false
        catch e
            IntegerOverflow => true
        end
    assert(raised, "ZZ32 addition raises IntegerOverflow at the maximum")

A variable operand: `2147483647 + 1` with literals alone folds to the `ZZ64` 2147483648 and tests nothing.

**(d)**

    a: RR64 = 0.1
    b: RR64 = 0.2
    c: RR64 = 0.3
    assert(NOT (a + b = c), "RR64 0.1 + 0.2 is not 0.3")

Variable operands again: `(0.1 + 0.2 = 0.3)` folds exactly to `true`.

On the compiled path (b) to (d) hold and test the same thing: the fold is a phase both paths run, so the variable operands keep the arithmetic at run time on both; the prelude's numeral coercions follow "Numbers" (P-37); its `assert(flag, msg)` takes any `Boolean`; I use `NOT (... = ...)` because the prelude has no `=/=` at `RR64` (R-1059); the `try` is bound in a statement of its own (R-322, R-526) and has a `catch`. A compiled copy needs its `.test` file and `println("PASS")` at the end of `run()`. Before the switch-over, (a)'s `asRR64` is spelled `asRR64()` against the prelude.

**Path and scope.** Walk (the test is in `ProjectFortress/tests/`); compiled path as stated.

**Passages.** Orientation, "Numbers" (defaults, `n = 3000000000` is a `ZZ64`, "The default stays the value's type", `u: NN32 = 5`, "A numeral reaches a type's own `=` by its coercion", folding and "A test of run-time arithmetic needs a variable operand", two numbers of different types and `SEQV`); `library.md`, "The curator's decisions on the library" (`ZZ64` into `RR64` only by `asRR64`); `SKILL.md`, "Fortress as a language" (overflow raises `IntegerOverflow`), "The phases" (the fold is shared); `tests-writing.md`, "A test program" (compiled `assert`, `PASS`); `compiler.md`, "Traps of the compiled path" (R-1059, R-322, R-526, R-442).

---

## 19. A new `checkFits` overload that walk refuses

**Decision.** The pair is valid: `Range[\ZZ32\]` and `Range[\(ZZ32,ZZ32)\]` are two instantiations of one generic type, which exclude each other by the exclusion rule, and the checker agrees (no new error in the count stage). Walk's refusal is its known departure: it refuses overloads on two instantiations of one generic type (R-416); for two plain declarations it keeps the team's check, whose message is "are unrelated (neither subtype, excludes, nor equal) and no excluding pair is present". So:

1. Do not land the overload: it stops every program at load.
2. Confirm and cite: `$T 'R-416'` (and `ledger-find` with the message's words) to see that the row covers this case; reproduce with `COLD_CACHE=1 harness-one.sh` on my test.
3. In my library change, give the new declaration its own name (e.g. `checkFitsZZ32`), after checking how `RangeInternals.fss` names its other per-type helpers, and call it by that name. This stays in one area and can be undone.
4. Do not fix walk's check in the same change: that is another area. Report it under "Defects" (R-416, with this case), and my renaming as a decision with its alternative (fixing R-416 first, then overloading).
5. Re-run my test through the harness with an empty cache and the count stage.

**Path and scope.** Walk only (the checker accepts the pair); the library is walk's until the switch-over.

**Passages.** `interpreter.md`, "What walk checks" (the team's check and its messages for two plain declarations; "It refuses overloads on two instantiations of one generic type ... (ledger R-416)"; "So a library edit can stop every program at load, if it ... adds an overload"); `library.md`, "Designing a change" (follow the library's way; a new overload); `SKILL.md`, "Fortress as a language" (exclusion rule), "How a program runs" (one area); `exploring.md`, "The choices that are yours"; `records.md`, "Reading the record".

---

## 20. An unrecognised error inside an untouched library function

**Decision.**
1. Reproduce it with the whole diagnostic: `cd ProjectFortress && ../bin/fortress -debug stacktrace tests/X.fss` (the harness strips the Java stack; run from `ProjectFortress/` because imports are looked up in the current directory first).
2. Search the record before investigating: `$T 'ledger-find:WORDS'` with the message's words and the function's name, `$T 'WORDS'` for FACTS titles, `$T 'index:WORDS'`. Check the known walk departures in `interpreter.md` and the orientation (e.g. an empty `SUM` over a user group ends in `CastError`, R-436; a `CatString` passed to a native, R-846).
3. Remember that loops, comprehensions and reductions desugar into library calls, so an error inside a library function is most often reached from my own loop or reduction: read which call of mine led there (the `Context:` stack).
4. Rule out the environment, one change at a time: with an empty cache (`COLD_CACHE=1`, R-342); at one and four threads (the harness forces four, my direct run uses one: a race); at the 256 MB heap if it looks like memory.
5. See whether my change caused it: run the test on the old code (`old-fortress.sh` or the base build's `harness-one.sh`).
6. If the record already holds it, cite the row and work as it says (an `XXX` test, or avoid the construct). If it is a new gap, switch to exploring: record it as "How a defect is recorded" says, run the program on the compiled path too where it can run and name the paths in the row, and decide by "The choices that are yours" whether the fix is mine (one area, no model line, no decision changed, reversible) or a question for the curator. Do not patch the library function or work around it in the test without knowing the cause.

**Path and scope.** Walk; the compiled path only to say which paths show a new defect.

**Passages.** `tests-running.md`, "Interpreter tests" (direct run with `-debug stacktrace`); `interpreter.md`, "Running a program", "What walk checks" (R-342), "Natives" (R-846); `library.md`, "How loops and reductions call the library" and "The curator's decisions on the library" (R-436); `SKILL.md`, "Rules for every task" (ledger rows first; reproduce; one change at a time), "When to explore", "How a program runs" (run on the other path); `records.md`, "Reading the record"; `worktrees.md`, "Running the old code"; `exploring.md`, "The procedure".
