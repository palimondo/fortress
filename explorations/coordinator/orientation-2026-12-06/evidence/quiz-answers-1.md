# Regression quiz: answers of reader 1

Read: `CLAUDE.md`; `.claude/skills/fortress-repo/SKILL.md`; under its `references/`: `build-and-caches.md`, `committing.md`, `compiler.md`, `exploring.md`, `gate.md`, `interpreter.md`, `library.md`, `records.md`, `session.md`, `specification.md`, `tests-running.md`, `tests-writing.md`, `toolchain.md`, `worktrees.md`; and the orientation, `explorations/coordinator/orientation-2026-12-06/orientation.md` (cited below as **O**). No other file was opened. `$T` is `explorations/coordinator/tools/facts-extract.sh`. Every command runs after the setup lines of `build-and-caches.md`, "Setting up each call", in a tree whose caches no other agent uses (`worktrees.md`, "Seeding a worktree").

---

## 1. Running `explorations/probes/Probe.fss` on both paths, and whether it is well typed

**Decision.**

1. Walk, from the tree's root: `bin/fortress explorations/probes/Probe.fss` (the same as `bin/fortress walk ...`). If it stops and I need the Java stack: `bin/fortress -debug stacktrace explorations/probes/Probe.fss`.
2. Compiled path, reported in two runs, each labelled with its library:
   - The compiler's prelude, the default today. Check that `default_repository/caches/bytecode_cache/` holds the five jars; if not, run the library order. Then `cd ProjectFortress && ../bin/fortress compile ../explorations/probes/Probe.fss`, and `../bin/fortress run Probe`.
   - The one library: `export FORTRESS_LIBRARY=one` (the variable, not only `-Dfortress.library=one`). Check that `default_repository/caches-one/bytecode_cache/` holds `fortress.FortressLibrary.jar`; if not, fill it first with `FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh` and `OneLibraryComponents.test` named first, in the background (135 to 160 s). Then the same `compile` and `run`.
   - If a compile fails, read its error: the 0-byte jar it leaves makes the run print "Could not load Probe", which is not the cause.
3. Well typed: walk's run is no evidence, because walk switches the type check off and finds a type error only as a failed dispatch. I settle it with the compiled checker against the one library: `FORTRESS_LIBRARY=one ../bin/fortress compile ../explorations/probes/Probe.fss` (a type error stops the compile), or `FORTRESS_LIBRARY=one ../bin/fortress typecheck ...`. A plain `fortress typecheck`, or a compile without the variable, checks against the prelude, which lacks much of "Numbers" (`QQ`, `Index`, `/` except at `RR64`, some conversions and powers), so a refusal there says nothing about the program.
   - If the checker refuses: I compare the error with `compiler.md`, "The checker's gaps", and the ledger (`$T 'ledger-find:WORDS OF THE MESSAGE'`). A refusal that is a known checker gap (for example R-1048, R-1093, R-786) does not make the program ill-typed. I say which it is.
   - If it accepts: acceptance is not proof either. I check the program against the forms the checker lets pass (an unchecked `where` constraint, a static argument against its bound (R-470), an object expression's getters (R-1097)), and report "accepted by the checker against the one library", naming what I checked.
4. If the outputs of the paths differ, one path has a defect: I search the ledger and record it as `tests-writing.md`, "How a defect is recorded", says, naming the paths that show it. A known case to rule out first: a compiled `println` of a number or a boolean fails under the one library with `NoSuchMethodError` (R-1098).

**Path and scope.** Walk runs the interpreter's library. The compiled path runs the prelude until the switch-over, and the one library with `FORTRESS_LIBRARY=one`, which is what both paths use after the switch-over. Well-typedness is judged against the one library.

**Passages.** SKILL.md, "The phases" ("Walk's phase list holds this phase, but walk switches it off"; "A program that runs under walk can be ill-typed"; `FORTRESS_LIBRARY=one`); `interpreter.md`, "What walk checks" (plain `typecheck` checks against the prelude; with the variable, against walk's library); `compiler.md`, "Running", "The checker's gaps", "What the compiled path cannot compile yet" (R-1098); `build-and-caches.md`, "The caches" and "The library order"; `tests-running.md`, "Compiled tests"; O, header ("A program that one path accepts is not proven valid"; the prelude "lacks much of 'Numbers'").

---

## 2. The specification's library chapter, walk and a team test disagree on a function's value for an empty argument

**Decision.**

1. Look for the construct in O first, then in the record: `$T 'positions:WORDS'`, `$T 'WORDS'` (FACTS titles), `$T 'ledger-find:FUNCTION empty'`, plus a grep of FACTS and POSITIONS for the function's name. Check whether the passage has an Appendix I entry or a `\revision` box, read the chapter's `\note{}` boxes, and check whether `Documentation/Specification/` covers it. I make sure the sentence is the chapter's prose, not a generated api listing, which shows the library itself and cannot justify a change.
2. If a decision of the curator, or O, settles which side is right, the other side is wrong:
   - If the specification is right and the fix is in my area and brief: plain gated test in `ProjectFortress/tests/` asserting the specification's value; see it fail through `harness-one.sh` on the base's code; fix the library; see it pass. The team's test pins the old value. Changing the value it checks goes past "respell the line and keep the value that it checks", so I list that line, before and after, as a point in my report.
   - If it is deferred: a gated `XXX` test that asserts the specification's value (item 2 of "How a defect is recorded"), plus the ledger row.
3. If nothing settles it, this is a conflict between two of the team's sources: the specification against the library and implementation, with the team's test on walk's side. I switch to exploring. A conflict is the curator's to settle, so I record it as item 3: a test that asserts today's behaviour plus a gap-ledger row. The team's test already asserts walk's value, and each case goes in one test only, so I name that test as the row's reproducer and do not assert the empty case again. My own test asserts the function's other cases. In my report I give a decision not taken: the question, each source with its date (which is a late position), the possible solutions and what each changes, and which keeps the current behaviour.

So my test asserts walk's value for the empty case only if no test asserts it yet. Here the team's test does, so mine leaves the case out, unless a decision settles it for the specification.

**Path and scope.** Walk, since the function belongs to the interpreter's library. On the compiled path it matters only after the switch-over, or with `FORTRESS_LIBRARY=one`.

**Passages.** SKILL.md, "When to explore" (a conflict: "The team's sources are the specification, the papers, the library and the implementations"); `exploring.md`, "The choices that are yours" ("The curator settles every conflict") and "The procedure", steps 1, 2, 7 and 11; `specification.md`, "When the text and an implementation disagree" and the paragraph on api listings; `tests-writing.md`, "How a defect is recorded" (items 1 to 3), "Names, comments, citations" (one case in one test; a team test's line keeps its value); O, header ("An old note, a team test and your training can be right about the team's walk and wrong here").

---

## 3. `describe[\T extends Shape\](b: Box[\T\])` beside `describe(b: Box[\Circle\])`

**Decision.** Keep the pair. My memory is the Working Draft's rule, which the revival dropped: overloads may differ only in their static parameters (P-45), and here they differ in more. The generic declaration's declared domain is every `Box[\T\]` with `T` within `Shape`, `Box[\Circle\]` among them (generics are invariant, so it is the instance `T = Circle`). The plain declaration's domain, `Box[\Circle\]`, lies strictly inside it, so the plain one is strictly more specific. Both return `String`, so the Return Type Rule holds.

For an argument of type `Box[\Circle\]`, the plain `describe(b: Box[\Circle\])` runs. The order in which the two are written does not matter: the most specific declaration runs.

Steps: declare it in the api too, at the component's header (export check). Then:
- run a walk test with an empty cache (`COLD_CACHE=1 harness-one.sh ...`), because a new library overload can stop every program at load and walk checks the library only when it analyses it (R-342);
- run the count stage, if the component is `FortressLibrary`.

One more check: `Shape` and `Circle` sound like one program's domain, which stays in the program (`library.md`, "Designing a change").

**Path and scope.**
- Walk loads it: for a pair with one generic declaration, walk checks the rules on declared domains. None of its listed departures covers a nested generic-and-plain pair. R-416 is two plain instantiations; R-788 is a pair that does not nest.
- The compiled checker accepts it: inside a static argument the parameter stays (P-157), so `Box[\Circle\]` is an instance of `Box[\T\]`.
- Compiled programs link the interpreter's library only with `FORTRESS_LIBRARY=one` until the switch-over. The compiled dispatch method tests the most specific declaration first, so the plain one runs there too.

**Passages.** O, "Dispatch and overloading" (P-45: declared domains; "The most specific declaration runs, whatever the order of the declarations"); SKILL.md, "Fortress as a language" (overloading rules, invariant generics), "The compiled runtime" (dispatch method order); `interpreter.md`, "What walk checks" (generic pairs checked on declared domains; departures R-416, R-788; R-342 cache); `compiler.md`, "The checker's gaps" (P-157); `library.md`, "Designing a change" (api header, new overload, the program's own domain); `build-and-caches.md`, "After an edit of the library".

---

## 4. `f(n)`, `k(5)`, `width(1.5)`, `g(5)` and `pick(n, m)`

**Decision and answers.**

- `f(n)` gives `"number"` on both paths. `n` is a `ZZ32` variable: `f(x: Number)` fits it directly, and a conversion (into `ZZ64`) does not change which declaration runs when one already fits. Only a numeral is the exception. The pair itself is valid: `ZZ64` is strictly below `Number`, and both return `String`.
- `k(5)` gives `"nn32"` on both paths. A numeral can run a more specific declaration that its coercion reaches (P-46). `NN32` is a strict subtype of `Any`.
- `width(1.5)` gives `"rr64"` on both paths. The numeral's default `RR64` fits, and `RR32` is a sibling, not a strict subtype, so the more specific rule does not apply.
- `g(5)`: the rule's answer is `"nn32"`, but the implementation gives `"generic"`. This is the known silent defect R-1017. O does not name the path, so it holds on both until the row says otherwise. I would print `$T 'R-1017'` to see which paths the row names.
- `pick(n, m)` runs, at `T = ZZ64`, and returns `5` as a `ZZ64`. Promotion instantiates a generic at the narrowest type into which all the arguments coerce, not at a join such as `Number` (P-59, P-74). The body calls nothing on `T`, so "`Number` declares nothing" does not matter here.

The known departure is `g(5)` (R-1017). So that my program does not depend on it, I pass the numeral at a typed place: `five: NN32 = 5` then `g(five)`, which gives `"nn32"` on both paths because `NN32` fits directly and is more specific. If I want the generic one, I write `g[\ZZ32\](5)`.

**Path and scope.** These are the rules, which hold on both paths for the one library. Against the prelude, before the switch-over, the numeral rules hold too (P-37), but I would compile to confirm `pick`'s promotion and `Number`.

**Passages.** O, "Numbers": "A numeral can run a more specific declaration ..." (P-46, with `k(5)`, `f(1.5)` and R-1017) and "Arguments convert by declared coercions, and a generic call promotes" (P-59, P-74); SKILL.md, "Fortress as a language" ("A conversion does not change which declaration runs when one already fits. A numeral is the one exception"); O, header ("A rule holds on both paths unless it names one"); `compiler.md`, "The compiler's prelude, until the switch-over" (P-37).

---

## 5. Four Java lines with `elapsed: ZZ64` and `lo`, `hi`, `done`, `total`, `k: ZZ32`

**Decision.**

    seconds: RR64 = elapsed.asRR64 / 1000000000.0    (* (a) *)
    mid: ZZ32 = (lo + hi) DIV 2                      (* (b) *)
    frac: RR64 = done.asRR64 / total.asRR64          (* (c) *)
    tol: RR64 = 10.0^(-k)                            (* (d) *)

At the given values:

- (a) gives `3.000000001` (one rounding).
- (b) gives `3`. `DIV` rounds toward zero, as Java's `/` does.
- (c) gives `0.25`. `(1.0 done) / total` also works, because `1.0 done` takes the numeral at its default, `RR64`.
- (d) gives the `RR64` nearest `0.001`.

(a) for `elapsed: ZZ32`: I keep the same line, since every number type converts by `x.asRR64`. For a `ZZ32`, the shorter `elapsed / 1000000000.0` would also be correct, because `ZZ32` and numerals convert into `RR64` implicitly. For a `ZZ64` it is not: `ZZ64` converts into `RR64` only explicitly.

The Java spellings under walk:

- `elapsed / 1000000000.0` (`ZZ64`) does not give an `RR64`. `RR64`'s `/` cannot take it, because `ZZ64` does not convert into `RR64` implicitly. By the rules, it would either reach `QQ`'s `/` by exact coercions (the `QQ` `3000000001/1000000000`) or stop with "Ambiguous coercion" if more than one declaration applies only by coercion. The passages do not settle which, so I would run a one-line probe before saying, and in either case I write `.asRR64`.
- `(lo + hi) / 2` gives the `QQ` `7/2`: `/` on two integers answers a `QQ`.
- `done / total` gives the `QQ` `1/4`.
- `10^(-k)` raises `IntegerOverflow`: an integer power answers its base's type, and a base other than 1, -1 or 0 at a negative exponent raises.

All operands are variables, so no fold hides the run-time arithmetic.

**Path and scope.** The lines hold on the compiled path against the one library (`FORTRESS_LIBRARY=one`), and after the switch-over. Today, against the prelude, they are not guaranteed:
- the prelude has no `QQ` and no `/` except at `RR64`;
- it lacks some conversions and powers;
- it spells the conversion as a method: R-442 says to write `i.asRR64()`.

So before the switch-over I would compile them with the variable, or respell them for the prelude.

**Passages.** O, "Numbers": "`/` on two integers answers a `QQ`" (`DIV`; "make one operand a float, as `(1.0 s) / n`, or convert a `ZZ64` with `asRR64`"); "An integer power answers its base's type (P-153)" ("so `10^(-k)` raises"; "write `2.0^(-1)`"); "Arguments convert by declared coercions" ("Write a lossy one out, as `x.asRR64` for a `ZZ64`"; "Ambiguous coercion"; the `1.0 s` exception); "`Number` declares nothing" ("Each number type converts into `RR64` by `x.asRR64`"); "An expression of numerals alone folds"; `library.md`, "The curator's decisions on the library" (`ZZ32` and numerals into `RR64` implicitly, `ZZ64` only by `x.asRR64`); O, header (prelude gaps); `compiler.md`, "Traps of the compiled path" (R-442).

---

## 6. Java integer code: wraparound hash, exact narrowing, low-bits narrowing

**Decision.**

(a) The update, inside a sequential loop, with `var h: ZZ32 = 0`:

    h := ((31 DOTTIMES h) DOTPLUS c)         (* or ((31 ⨰ h) ∔ c) *)

The wrapping operators are written fully parenthesised. The loop must be `for ... <- seq(...)`: each step reads the `h` of the step before, and a parallel `for` with `h :=` is a race.

(b)

    toInt(n: ZZ64): ZZ32 = n.asZZ32
    toInt(n: ZZ): ZZ32 = n.asZZ32

Both raise `IntegerOverflow` at 2^31, as Java's `toIntExact` and `intValueExact` throw. `big` is the only low-bits function on `ZZ`, and for a `ZZ` the checked getter is `z.asZZ32`. The two overloads are valid: `ZZ64` and `ZZ` are distinct objects, so their types exclude each other.

(c)

    fold(h: ZZ64): ZZ32 = narrow(h)

It keeps the low 32 bits and never raises, as Java's `(int)`. At 2^32 + 7 it gives `7`.

**Path and scope.** Under walk and on the compiled path with `FORTRESS_LIBRARY=one`, all of them compile and run as above. Today, before the switch-over, against the prelude: O says only that the prelude "lacks ... some conversions", and the parts I read do not say which. So I would not claim any. I would compile the three in a probe without the variable, and grep `LibraryBuiltin/CompilerBuiltin.fsi` and `Library/CompilerLibrary.fsi` for `DOTPLUS`/`∔`, `DOTTIMES`, `asZZ32` and `narrow`. Then I would report which compile. I do not add the missing ones to the prelude.

**Passages.** `library.md`, "The curator's decisions on the library" (wrapping operators; "Parenthesise every such expression fully"); O, "Numbers": "An integer converts to another integer type by a checked getter or a low-bits function (P-161)"; SKILL.md, "Parallelism and mutable state" ("A loop is sequential only if every generator is `seq(...)`"; the `acc :=` race); O, header (prelude); `compiler.md`, "The compiler's prelude, until the switch-over" ("Do not add a declaration to the three prelude files").

---

## 7. Two loops

**(a) Decision.** The function as asked:

    sumAll(a: Array[\RR64, ZZ32\]): RR64 = do
        var acc: RR64 = 0.0
        for i <- a.indices() do acc := acc + a[i] end
        acc
    end

The function is not correct. A `for` is parallel by default, and `acc := acc + a[i]` with no `atomic` is a race. A direct run printed the right sum only because my setup runs one thread (`FORTRESS_THREADS=1`).

The suites run it at four threads, once. Under walk, a range of 16 elements or fewer runs its bodies in index order, so with a small test array the test passes and hides the race. With a longer array it can lose updates, and pass or fail from run to run. Either way the passing run proves nothing.

I write instead:

    sumAll(a: Array[\RR64, ZZ32\]): RR64 = SUM[\RR64\][i <- a.indices()] a[i]

(or a `seq(...)` generator if the order of additions must be Java's). In the test I use elements whose sums are exact in `RR64`, such as small integers and halves, because a reduction's order of additions is not fixed. I also give the test an array longer than 16 elements, run at one thread and at four.

**(b) Decision.** Scalar ranges are over `ZZ32` only, so the counter is a `ZZ32` loop that widens its index, and it must be sequential:

    var total: RR64 = total0
    if hi > lo then
        for j <- seq(lo.asZZ32 # (hi - lo).asZZ32) do
            total := step(total, j.asZZ64)
        end
    end

`lo#n` is the `n` integers from `lo`. The `if` keeps Java's zero iterations when `hi <= lo`. A `while` loop over a `var i: ZZ64` is also sequential and also correct.

**Path and scope.** Both are walk programs. (a)'s `SUM[\RR64\]` with the declared return type gives the same type on both paths. Against the prelude, compiled reductions and `for` work over `ZZ32` ranges only, and it has no array types, so a compiled run needs the one library.

**Passages.** SKILL.md, "Parallelism and mutable state" ("So `acc := acc + x` inside a parallel `for`, with no `atomic`, is a race. The suites run at four threads, once each ... A passing run does not prove that there is none"; `seq`); `tests-writing.md`, "Names, comments, citations" ("Under walk, a parallel range of sixteen elements or fewer ... runs its bodies in index order"; one thread and four); `library.md`, "The curator's decisions on the library" (ranges over `ZZ32` only, "Write a wider counter as a `ZZ32` loop that widens its index"; `SUM[\ZZ32\][...]` form); `compiler.md`, "What the compiled path cannot compile yet" (prelude: no arrays, `ZZ32` ranges only).

---

## 8. Two sums written with generators

**(a) Decision.** In the library, with the element type written, as the library's own sites do:

    total(n: ZZ32): RR64 = SUM[\RR64\][j <- 0#n] g(j)

The api gets the same header (`total(n: ZZ32): RR64`). Before I add it, I check that no `total` is already in the library, since a new overload can stop every program at load. Then I run a walk test with an empty cache and the count stage.

`total(0)` gives `0.0`, the zero of `RR64`. The range is empty, and the static argument is written, so the integer-0 case of R-716 does not arise.

**(b) Decision.**

    object Tally(n: ZZ32)
        weight(): RR64 = SUM[\RR64\][j <- 0#n] (count(j)).asRR64
    end

Without the static argument, the two paths sum in different types (R-1008). The checker takes the expected type, `RR64`. Walk takes only a local variable's type or a top-level or local function's return type, not a method's. So walk would sum the `ZZ32` values at `ZZ32` and raise `IntegerOverflow` once two values of 2^30 meet. With `SUM[\RR64\]` written and each body converted by `.asRR64`, both paths sum at `RR64`. That is exact here while the sum stays below 2^53.

**Path and scope.** (a): walk, and the count stage that checks the interpreter's library for the compiled path. (b): both paths, against the one library. Against the prelude, compiled reductions give only a `ZZ32` or a `String`.

**Passages.** O, "Reductions and comprehensions" ("Silent defect (R-1008) ... So `meth(): RR64 = SUM[j <- 0#4] huge(j)` raises `IntegerOverflow` under walk only"); `library.md`, "The curator's decisions on the library" (`SUM` generic over `AdditiveGroup`; "In the library, write it"; R-716; R-436), "Designing a change" (api header; new overload; count stage); `compiler.md`, "What the compiled path cannot compile yet" (prelude reductions).

---

## 9. `SUM` over `Money`

**Decision.** `SUM` is generic over `AdditiveGroup`, a self-typed trait. So `Money` extends `AdditiveGroup[\Money\]` and is itself a `Money`, as a self-typed trait requires. I make it a value object, so that `=` (`SEQV`) compares the `cents`:

    value object Money(cents: ZZ64) extends AdditiveGroup[\Money\]
        opr +(self, other: Money): Money = Money(cents + other.cents)
        opr -(self, other: Money): Money = Money(cents - other.cents)
        opr -(self): Money = Money(-cents)
        (* and the identity, at the member name and header that AdditiveGroup's api gives it *)
    end

What it must declare is every member that `AdditiveGroup` and its supertraits leave abstract. Walk refuses at load an object that leaves an inherited abstract method uncovered. I would print `trait AdditiveGroup` and what it extends from `Library/FortressLibrary.fsi`, and copy how a library type implements them. Declaring `+` and `-` in an object, not a trait, meets P-160's Meet Rule against the library's array-and-number operators.

The sum is written with its static argument: `SUM[\Money\][j <- 0#n] Money(price(j))`.

A sum over an empty range should give the group's zero, `Money(0)`. Today it does not: an empty or filtered `SUM` whose static argument is a user group ends in `CastError` (R-436). Without the static argument and with no declared type, it gives the integer 0 (R-716). So:
- I do not let a `Money` sum meet an empty or filtered range (I guard it, or sum `cents` with `SUM[\ZZ64\]` and wrap the result in `Money`);
- a test of the empty case asserts the rule's answer as an `XXX` test that names R-436, unless one exists.

**Path and scope.** The `CastError` is R-436. The library's text does not name its path; I would print the row. Compiled: against the prelude, reductions give only a `ZZ32` or a `String`, so this needs the one library.

**Passages.** `library.md`, "The curator's decisions on the library" (`SUM` over `AdditiveGroup`; R-716; R-436); SKILL.md, "Fortress as a language" ("The algebra is self-typed traits, such as `AdditiveGroup[\T\]` with `+`"); O, "Dispatch and overloading" (P-160, "declare the operator in an object") and "Traits and objects" (self-typed traits; `SEQV` of a value object); `interpreter.md`, "What walk checks" (inherited abstract method; "Make each type that extends `T[\A\]` an `A`").

---

## 10. `Temp extends { Comparable[\Temp\], Comparable[\RR64\] }`

**Decision.** I do not keep it. A type may not extend two instantiations of one generic trait (the exclusion rule, P-43, P-97). Walk runs it anyway, the silent defect R-416, and only the compiled checker refuses it. I write one instantiation, plus a separate overload for `RR64`:

    trait Comparable[\T\] lessThan(other: T): Boolean end
    object Temp(k: RR64) extends Comparable[\Temp\]
        lessThan(other: Temp): Boolean = k < other.k
        lessThan(other: RR64): Boolean = k < other
    end

The two methods' parameter types, the objects `Temp` and `RR64`, exclude each other, so the overload is valid. The first implements the inherited abstract method, at its own parameter types, without `override`. If `FortressLibrary` declares a type named `Comparable`, walk's disambiguator refuses the program's own trait of that name, and I rename it.

**Path and scope.** Both paths: walk accepts the original only through R-416, and the compiled checker refuses it. The rewrite is valid on both.

**Passages.** SKILL.md, "Fortress as a language" ("No type may extend two instantiations of one generic trait"); O, "Traits and objects" ("Silent defect (R-416): walk runs a type that breaks the exclusion rule. Only the compiled checker refuses ..."; "`override` widens ... To replace one at its own parameter types, declare it again without `override`"); `interpreter.md`, "What walk checks" (a program's type with a `FortressLibrary` type's name).

---

## 11. Two declarations that inherit

**(a) Decision.** `override area(): RR64 = s s` overrides nothing. An `override` overrides only where the inherited parameter types are strictly narrower than its own, and an `override` at the inherited declaration's own parameter types overrides nothing.

- Walk refuses it at load. Because the declaration is in a library component, every program stops at load.
- The compiled checker refuses it too: both paths refuse an `override` that overrides nothing.
- The code generator itself accepts the `override` modifier (it refuses an override only with static parameters of a method's own, or in a generic type), but the checker stops the compile before the code generator runs.

In the library I keep `area(): RR64 = s s`, without `override`. It defines the abstract `area` at its own parameter types.

**(b) Decision.** `O` is invalid on both paths. Both refuse an object that inherits an abstract functional method from one trait and its body from another, and does not declare the method itself (P-149), though Scala's linearization accepts it. So `pick(O)` gives nothing: the program does not load under walk and does not compile. I write `object O extends { A, B } pick(self): ZZ32 = 1 end`, and then `pick(O)` is `1`.

**Path and scope.** Both paths, refused before any run.

**Passages.** O, "Traits and objects" ("`override` widens ... Both paths refuse an `override` that overrides nothing, so under walk a Java-style `override` in the library stops every program") and "Dispatch and overloading" (P-149, the second bullet); `interpreter.md`, "What walk checks" (the `override` item; "a library edit can stop every program at load, if it ... adds an `override` that overrides nothing"); `compiler.md`, "What the compiled path cannot compile yet" (the modifiers the code generator takes).

---

## 12. `trait Wide excludes { String }` with its own functional `+`

**Decision.** The test does not load under walk. `Wide` declares its own functional `+`, which overlaps the library's `+` between an array and a number, because a type could extend both `Wide` and `Number`. `excludes { String }` does not cover that overlap, so walk refuses the program at load with "fails the Meet Rule". The Meet Rule reaches the library's operators on both paths (P-160), so the compiled checker against the interpreter's library refuses it too.

I change the trait to `trait Wide excludes { String, Number }`, or declare the `+` in the object `WideOf`. Then `(WideOf(1) + WideOf(2)).big` is `3` and the test passes.

The getter's name `big` is also the name of a library functional method. The reservation that I read covers variables and parameters ("Variable even is already declared"), and a type must not have both a dotted and a functional method of one name. `Wide`'s `big` is a dotted getter of a type that declares no functional `big`. So I keep it, and would rename it only if the disambiguator refuses it.

**Path and scope.** Both paths: walk at load, and the checker once it checks against the interpreter's library.

**Passages.** O, "Dispatch and overloading": "The Meet Rule reaches the library's operators (P-160) ... Do one of these, or walk refuses the program at load, 'fails the Meet Rule': declare the trait `excludes { Number }` ...; declare the operator in an object"; `tests-writing.md`, "A test program" (functional-method names such as `big`); SKILL.md, "Fortress as a language" ("One type must not have a dotted and a functional method of the same name").

---

## 13. Five checks on value objects, strings, tuples and `≡`

**Decision, check by check, under walk.**

- **(i)** `assert(Point(1, 2), Point(1, 2), "point")` passes. `Point` has no `=` and extends no `Equality`, so `assert` compares by `SEQV`, and a value object compares field by field.
- **(ii)** `assert(Run(s, 3), Run("abc", 3), "run")` fails. This is the rule (P-168), not a defect. `s` is built at run time (`t || "c"` with `t` a variable, so no fold), and a string is a reference object, equivalent only to itself. So `SEQV` of the `name` fields is `false`. I keep: `r = Run(s, 3)`, `assert(r.name = "abc", "run name")`, `assert(r.steps = 3, "run steps")`. A string's `=` compares text. The alternative is to give `Run` its own `=` and make it extend `Equality[\Run\]`.
- **(iii)** `assert((1, 2, 3, s), (1, 2, 3, "abc"), "four")` fails. It shows the silent defect R-923: the library declares `=` on pairs and triples only, so a four-tuple falls back to `SEQV`, and `s` against `"abc"` is `false`. I keep `assert(s = "abc", "four: text")`, since the integer parts are literals. I would check R-923's reproducer and add no second test of the case if one exists.
- **(iv)** `assert(small ≡ true, "small")` passes. `≡` is `EQV`, logical equivalence on booleans only, not "identical to". Both operands are booleans and `small` is `true` (1 < 2). I keep it, or write `assert(small, "small")`.
- **(v)** `assert(Point(1, 2) ≡ Point(1, 2), "same point")` fails as a failed dispatch at run time: `≡` has no declaration for `Point`. It is not a defect, only the wrong operator. Strict equivalence is `≣`, `SEQV` or `===`: `assert(Point(1, 2) === Point(1, 2), "same point")` passes. Because (i) already asserts this case, I keep only one of the two.

The compiled checker would not accept (v): `≡` is declared on booleans only, so it is a static type error.

In every message I avoid the word "fail", which turns a walk test red.

**Path and scope.** Walk, as asked. The `SEQV` and `=` rules hold on both paths. R-923 is the library's, so on the compiled path it holds with the one library.

**Passages.** O, "Traits and objects": "Where a type declares no `=`, `=` is strict equivalence, `SEQV` (P-168)" (its bullets; "Two string literals of one text are one object (P-171). `≡` (`EQV`) is logical equivalence on booleans only. So for a value object `V` without its own `=`, `V(s) = V(t)` is `false` ... Give the value object an `=`, or compare the parts"; "Silent defect (R-923)"); `tests-writing.md`, "A test program" (`assert` calls a type's own `=` only through a library trait such as `Equality`, R-807; literals fold) and "Where a test goes, and how it passes" (`fail` in the output).

---

## 14. Comparisons across number types

**(a) Decision.** `if count.asRR64 = limit then ... end`. This is Java's comparison: Java converts the `long` to `double`.

`count = limit` with `3` and `3.0` gives `false`, with no error. No coercion carries a `ZZ64` into an `RR64` or the reverse, so `=` is `SEQV`, and values of different types are never equivalent.

- For `count: ZZ32`, the same line works. `count = limit` would also give `true` there, since `RR64` declares a coercion from `ZZ32`.
- For `count: QQ`, the same line works (every number type has `.asRR64`), and it rounds the rational as Java's `double` would. `count = limit` would be `SEQV`.

So I write the `.asRR64` form in all three cases.

For `ratio: QQ`: `if ratio = 0.5 then ... end`. The numeral reaches `QQ`'s own `=` through its coercion, exactly, as `1/2`. `ratio = 1/2` is the same.

**(b) Decision.** `Number` declares nothing, so a generic over `T extends Number` can call no method or operator on `a`, `.asRR64` included. I replace it with one declaration for each number type, in the component and, at the same headers, in its api:

    near(a: ZZ32, b: RR64): Boolean = |a.asRR64 - b| <= 1.0E-9
    near(a: ZZ64, b: RR64): Boolean = |a.asRR64 - b| <= 1.0E-9
    near(a: ZZ,   b: RR64): Boolean = |a.asRR64 - b| <= 1.0E-9
    near(a: NN32, b: RR64): Boolean = |a.asRR64 - b| <= 1.0E-9
    near(a: NN64, b: RR64): Boolean = |a.asRR64 - b| <= 1.0E-9
    near(a: QQ,   b: RR64): Boolean = |a.asRR64 - b| <= 1.0E-9
    near(a: RR32, b: RR64): Boolean = |a.asRR64 - b| <= 1.0E-9
    near(a: RR64, b: RR64): Boolean = |a - b| <= 1.0E-9

The parameter types exclude each other: seven objects, and `QQ`, whose values are the object `Ratio`. So walk and the checker accept the set. I check with a walk test on an empty cache and with the count stage, and I study how the library writes such a per-type family before I write it.

**Path and scope.** (a) under walk, and the same on the compiled path with the one library. (b) the interpreter's library: walk, and the count stage.

**Passages.** O, "Numbers": "`Number` declares nothing (P-165) ... Declare such a function once for each number type. Each number type converts into `RR64` by `x.asRR64`. Two numbers of different types are `=` only where a coercion carries one into the other ... Otherwise `=` is `SEQV` and answers `false` with no error, as for a `ZZ64` against an equal `RR64`. A numeral reaches a type's own `=` by its coercion"; "The number types are flat siblings (P-43)" (`QQ` is a trait of `Ratio`); `library.md`, "Designing a change"; SKILL.md, "Rules for every task" (study the library's way first).

---

## 15. Porting `kind` and `shape`, and `Meters`

**(a)** Walk refuses the test at load, so the test is red. `Int` and `Float` do not exist in revived Fortress, so `kind`'s arms are refused: "Int is undefined", "Float is undefined". `shape`'s last arm `x =>` reads `x` as a type, also undefined. The `Int` inside the tuple arm `(Int, String)` does not stop it: in a tuple arm an undefined name binds any element (R-1064).

**(b)** In `ProjectFortress/tests/<Name>.fss`:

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

The assertions I keep keep the values the team's test checks:
- `assert(kind(3) = "Int", "kind 3")`: `3` at `Number` takes its default, `ZZ32`;
- `assert(kind(1.5) = "Float", "kind 1.5")`: the default `RR64`;
- `assert(shape((3, "a")) = "number and text", "shape pair")`;
- `assert(shape(2.5) = "other", "shape float")`.

I add:
- `assert(kind(Meters(2)) = "other", "kind meters")`;
- `assert(shape(("b", "a")) = "other", "shape two strings")`;
- `assert((Meters(2) + Meters(3)).v = 5, "meters +")`.

`kind(Meters(2))` gives `"other"`: a `Meters` is a `Number` but neither a `ZZ32` nor an `RR64`. `shape(("b", "a"))` gives `"other"`.

`Meters` lies below `Number`, as a program's own number type must. Its `+` is in an object, which meets P-160. Its `+` raises `IntegerOverflow` as `ZZ32`'s does, because it adds the `ZZ32` fields.

**(c)** With `kind` as in (b), and `shape`'s last arm changed to `x: Any =>` but its first still `(Int, String)`: walk loads the test and it passes, silently. The undefined `Int` binds the first element as a name over any value (R-1064). So `shape((3, "a"))` still gives `"number and text"`, and `shape(2.5)` gives `"other"`. But `shape(("b", "a"))` gives `"number and text"`, which is wrong and raises nothing.

**(d)** `object Meters(v: ZZ32) extends ZZ32` is refused on both paths. The seven number types are value objects, and both paths refuse `object Mine extends ZZ32`: walk at load, and the compiled checker today too, since the prelude's `ZZ32` is also one value object (P-37).

**Path and scope.** Walk for (a) to (c). For (d), both paths, before and after the switch-over.

**Passages.** O, "Numbers": "The team's `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` do not exist ... 'Float is undefined.' ... Write a `typecase` arm over every value as `x: Any =>`: the team's `x =>` reads `x` as a type. Silent defect (R-1064): in a tuple arm, an undefined name binds any element"; "The number types are flat siblings (P-43)" ("Both paths refuse `object Mine extends ZZ32`. Declare a program's own number type below `Number` (P-160)"); O, "Dispatch and overloading" (P-160); `compiler.md`, "Traps of the compiled path" (R-964, R-1064 tuple patterns) and "The compiler's prelude, until the switch-over" (P-37); `tests-writing.md`, "Names, comments, citations" (keep the value a team line checks).

---

## 16. A `Byte` type written with numerals

**Decision.** A program's own number type takes a numeral only through a numeral coercion. That is a coercion generic over the numeral's numbers, whose `where` clause bounds the numerals it takes:

    value object Byte(b: ZZ32) extends Number
        coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v <= 255 } = Byte(v)
    end

`v`, the numeral's value, converts where it stands, into the `ZZ32` field. A coercion from `ZZ32` would not do: coercions do not chain, so it never takes a numeral. O says `library.md` gives the form with `Byte`, but the `library.md` I read has no such form. So before I write it, I would `git grep -n 'NaturalNumeral' ProjectFortress/tests Library` and copy the exact spelling of the `where` clause from a passing test.

`x: Byte = 255` binds the byte 255.

`y: Byte = 300` is refused because no coercion applies: the `where` clause fails.
- On the compiled path: statically, by the checker, at compile time, which checks a function's condition on its own static parameters at the call (P-151).
- Under walk: when the binding runs. Walk chooses a program's own numeral coercion by the value at run time, and does not cache that choice, because the `where` clause can take one numeral and refuse another. At the top level that is during the initialisation of the top-level variables, which a `.test` counts as a refusal at load; inside `run()` it is when that statement runs.

`z: Byte = 2 + 3` binds `Byte(5)`. An expression of numerals alone folds exactly before the checker, into one constant that converts as a numeral. This happens on both paths, because the fold is a phase both run.

**Path and scope.** Both paths. On the compiled path, the coercion for each numeral place runs in the component class's static initializer, before `run()`.

**Passages.** O, "Numbers": "A program's own number type takes a numeral only through a numeral coercion (P-174, P-176) ... A `where` clause on the coercion bounds the numerals that the type takes. Coercions do not chain"; "A numeral converts where it stands" ("The checker refuses statically, and walk when the place runs"); "An expression of numerals alone folds exactly before the checker (P-173)"; O, "Static parameters" (P-151, a function's condition on its own static parameters, checked at the call); `interpreter.md`, "Where a fix of walk belongs" (the dispatch cache and a numeral coercion's `where` clause); `compiler.md`, "What the code generator does" (coercions in the static initializer); `tests-writing.md`, "Where a test goes, and how it passes" (refusal at load).

---

## 17. Walk tests of `even`/`odd` and of `[:3:2]`

**Decision.** First `git grep` for tests that already assert these cases (`even(`, `odd(`, `[:3:2]`), and print R-609 (`$T 'R-609'`) for its reproducer. A case goes in one test only. If such a test exists, I add only the missing cases to it.

(a) A plain test, `ProjectFortress/tests/IntegerParity.fss`:

    component IntegerParity
    export Executable

    (* even and odd on the integers 0 to 9 *)
    run(): () = do
        for i <- 0#10 do
            isEven: Boolean = (i = 0) OR (i = 2) OR (i = 4) OR (i = 6) OR (i = 8)
            assert(even(i), isEven, "even")
            assert(odd(i), NOT isEven, "odd")
        end
    end

    end

No variable is named `even` or `odd`, which the disambiguator would refuse, and `i` is a variable, so nothing folds.

(b) The rule: `[:b:c]` counts from the left end, as `l:b:c`. So `"abcdef"[:3:2]` is `"ac"` and the list's is `<|"a", "c"|>`. Walk gives `"bd"` and `<|"b", "d"|>`, the silent defect R-609. The case fails today, and the rule settles it, so it is a gated `XXX` test asserting the rule's answer. Unless R-609's reproducer already holds it, I add `ProjectFortress/tests/XXXImplicitStridedSubscript.fss`:

    component XXXImplicitStridedSubscript
    export Executable

    (* an implicit strided subscript [:3:2] counts from the left end of the axis *)
    run(): () = do
        ys = <|"a", "b", "c", "d", "e", "f"|>[:3:2]
        assert(|ys| = 2 AND ys[0] = "a" AND ys[1] = "c", "list [:3:2]")
        s: String = "abcdef"
        assert(s[:3:2] = "ac", "string [:3:2]")
    end

    end

How the harness decides:
- A plain walk test is green if it throws no exception, exits 0, and neither its standard output nor its standard error holds `fail` or `FAIL`, a longer word such as "failure" included. So no message holds that word.
- A walk `XXX` test with no `.test` file is green while it fails as a plain test would, and red once walk gives `"ac"`.
- Neither needs a `.test` file, since neither is a refusal at load. I add no file with expected output: the harness judges by the program's own asserts, and no printed output is compared with an earlier run.

Runs, through the harness first, from the tree's root:

    echo "Expected failure: XXXImplicitStridedSubscript fails its [:3:2] asserts (walk gives bd); the harness reports it green, Saw expected failure"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 \
        ProjectFortress/tests/IntegerParity.fss ProjectFortress/tests/XXXImplicitStridedSubscript.fss

`IntegerParity` has no fix, so it must pass. Then a second run of the `XXX` test, with its expected values changed for that run to walk's `"bd"`: the harness must report it red. Then I restore it.

**Path and scope.** Walk, at four threads in the harness. R-609 is stated for walk on an array, a list and a string.

**Passages.** O, "Implementation limits" ("Silent defect (R-609): walk counts an implicit strided subscript from the wrong end. `[:b:c]` counts from the left end of the axis, as `l:b:c`, so `"abcdef"[:3:2]` is `"ac"`. Walk gives `"bd"`"); `tests-writing.md`, "A test program", "Where a test goes, and how it passes", "How `XXX` works", "How a defect is recorded" (item 2), "The order", "Writing an `XXX` test" (the two runs), "Names, comments, citations"; SKILL.md, "Rules for every task" ("add no expected-output files"); `tests-running.md`, "Interpreter tests".

---

## 18. A walk test for a change to the number types

**(a)** The binding does not run. `nSamples = 3000000000` is an untyped binding, so the numeral takes its default, `ZZ64` (it does not fit `ZZ32`), and the default stays the value's type. `ZZ64` converts into `RR64` only explicitly, so `scale: RR64 = nSamples` is refused: under walk when the function runs it, and statically by the checker. I write `scale: RR64 = nSamples.asRR64`. To show the type, I can declare `nSamples: ZZ64 = 3000000000`.

**(b)** `n: NN32 = 3` works: a typed binding is a place that fixes the type, and the numeral converts into `NN32`. The check is `assert(n = 3, "n is 3")`. The numeral reaches `NN32`'s own `=` by its coercion. I do not write `assert(n, 3, "...")`: there the `3` takes its default, `ZZ32`, `assert` compares by `SEQV` unless the type extends a library trait with `=`, and an `NN32` and a `ZZ32` are never equivalent.

**(c)**

    top: ZZ32 = 2147483647
    one: ZZ32 = 1
    raised: Boolean = try
        r: ZZ32 = top + one
        false
      catch e
        IntegerOverflow => true
      end
    assert(raised, "ZZ32 + at the maximum raises IntegerOverflow")

Both operands are variables. `2147483647 + 1` written with literals folds exactly to the `ZZ64` 2147483648 and raises nothing.

**(d)**

    a: RR64 = 0.1
    b: RR64 = 0.2
    c: RR64 = 0.3
    assert(NOT (a + b = c), "RR64 0.1 + 0.2 is not 0.3")

Variables again: `(0.1 + 0.2 = 0.3)` folds exactly to `true`. I write `NOT (... = ...)`, not `=/=`.

**Compiled path.** (b) to (d) hold and test the same thing there. The fold is a phase that both paths run, so the variable operands are needed on both. `IntegerOverflow` is raised and caught on both. With the one library the rules are the same. Against the prelude:
- the lines use only `assert(flag, msg)`, which the compiler's library takes for any `Boolean`;
- they avoid `=/=` at `RR64` (R-1059);
- they bind each `try` in a statement of its own (R-322, R-526);
- the prelude's numeral coercions follow "Numbers" (P-37).

(a)'s `.asRR64` getter is spelled `asRR64()` against the prelude (R-442). Before relying on it, I would confirm (b) to (d) compiled with step 7's tool, or a compiled run.

**Passages.** O, "Numbers": "A numeral converts where it stands" ("So `u: NN32 = 5` needs no cast"; "So `n = 3000000000` is a `ZZ64`. The default stays the value's type"); "An expression of numerals alone folds exactly" ("`2147483647 + 1` is the `ZZ64` 2147483648, and `(0.1 + 0.2 = 0.3)` is `true`. A test of run-time arithmetic needs a variable operand"); "`Number` declares nothing" ("A numeral reaches a type's own `=` by its coercion"); `library.md`, "The curator's decisions on the library" (`ZZ64` into `RR64` only by `asRR64`); `tests-writing.md`, "A test program" (`assert` and `SEQV`; the compiler's library's `assert`); `compiler.md`, "Traps of the compiled path" (R-1059, R-322, R-526, R-442); SKILL.md, "The phases" (fold is phase 4 of both paths).

---

## 19. A new `checkFits` overload in `Library/RangeInternals.fss` makes walk refuse every program

**Decision.** The pair is valid by the rules: `Range[\ZZ32\]` and `Range[\(ZZ32,ZZ32)\]` are two instantiations of one generic trait, which no type can extend both of, so they exclude. The count stage agrees. Walk refuses it because of a known departure: walk refuses overloads on two instantiations of one generic type (R-416). Two declarations with no static parameters get the team's check, so the message is likely "are unrelated (neither subtype, excludes, nor equal) and no excluding pair is present".

I do not land a library that stops every program.

1. Print `$T 'R-416'` and `$T 'positions:WORDS'` on overloads and the exclusion rule, to see whether a decision or the row's notes say how to proceed.
2. Confirm the refusal with an empty cache (`COLD_CACHE=1` with `harness-one.sh`), since walk checks the library only when it analyses it.
3. Unless my brief covers walk, I do not fix walk's overload check under `interpreter/`: that is another area, and a choice is mine only within one area. Instead I give the new declaration its own name, chosen after how `RangeInternals` already names its scalar and pair cases, and change its callers. This choice changes one area, no model line and no decision, and can be undone, so it is mine to make.
4. I report it as a decision: the alternatives were the overload (blocked by R-416) and a fix of walk's check (another area). The defect is already R-416's, so I add no row. If R-416's reproducer does not cover a library overload like this one, I say so under "Defects".
5. Rerun the walk test with an empty cache, and the count stage.

**Path and scope.** Walk only: the compiled checker accepts the pair. The library is the interpreter's.

**Passages.** `interpreter.md`, "What walk checks" (its departure "It refuses overloads on two instantiations of one generic type, as `g(b: Tg[\3\])` beside `g(b: Tg[\4\])` (ledger R-416)"; the team's check and its messages; "So a library edit can stop every program at load, if it ... adds an overload"; R-342 and `COLD_CACHE=1`); `library.md`, "Designing a change" ("A new overload can make walk refuse every program at load"; "find how the library writes that kind of thing"); SKILL.md, "Fortress as a language" (exclusion rule) and "Rules for every task" (ledger rows before a defect); `exploring.md`, "The choices that are yours"; `records.md`, "Reading the record" and "What every report holds".

---

## 20. A new walk test stops with an unrecognised error inside an untouched library function

**Decision.**

1. Reproduce it and see the whole diagnostic: `cd ProjectFortress && ../bin/fortress -debug stacktrace tests/X.fss` (the harness strips the Java stack). Also run it with an empty cache (`COLD_CACHE=1`), since walk checks a program against the library only when it analyses the library.
2. Search the record before investigating:
   - `$T 'ledger-find:WORDS OF THE MESSAGE'`, then print each row found;
   - `$T 'WORDS'` for FACTS titles, and `$T 'index:WORDS'`;
   - a grep of FACTS and POSITIONS;
   - O's silent defects and the departures in `interpreter.md` and `library.md`. For example: "fails the Meet Rule"; "Ambiguous coercion"; a `CastError` from an empty or filtered `SUM` over a user group (R-436); `IntegerOverflow` from a `SUM` summed at a narrower type (R-1008). A failure inside a loop or a reduction is most often in the library's code.
3. Find whether my change causes it: run the test on the old code (`worktrees.md`, "Running the old code", the base build's `harness-one.sh` with `FORTRESS_HOME` set to it). Then change one thing at a time.
4. If the record knows it, act as its row or decision says: avoid it in my test, or assert the rule's answer in an `XXX` test if none exists, citing the row.
5. If not, it is a gap. I switch to exploring: reduce it to a minimal program, and run it on the compiled path too if it can run there, saying which paths show it. Then I decide whose choice the repair is, and record it as "How a defect is recorded" says, with a ledger row through `ledger.py` if my brief lets me, otherwise in my report.

**Path and scope.** Walk. A fix in the library is a library edit: walk, and the count stage.

**Passages.** SKILL.md, "Rules for every task" ("Reproduce a behaviour before you explain it"; "change one thing at a time"; "Before you investigate a defect ... look for its rows in the gap ledger") and "When to explore"; `tests-running.md`, "Interpreter tests" (direct run with `-debug stacktrace`); `interpreter.md`, "What walk checks" (R-342, `COLD_CACHE=1`); `library.md`, "How loops and reductions call the library"; `worktrees.md`, "Running the old code"; `records.md`, "Reading the record"; `exploring.md`, "The procedure"; `tests-writing.md`, "How a defect is recorded".

---

## Notes on the reading (for the orientation's writer)

- O, "Numbers", says "`library.md` gives the form, with `Byte`". The `library.md` I read has no numeral coercion and no `Byte` (question 16).
- O's header says that `compiler.md`, "The compiler's prelude, until the switch-over", "lists the gaps" of the prelude. That section lists none. Only "Traps of the compiled path" names a few (R-442, R-1059, R-528). So questions 5, 6 and 18 could not settle what compiles against the prelude today.
- O, "Traits and objects", says "`library.md` gives the details" of `Index`. `library.md` gives `BoundedRange`'s `where` condition, not the tuple-of-`Index` rule.
- SKILL.md, "Fortress as a language", cites `revival-changes.md`, "Static parameters", for the cases that still get `Bottom` under walk. O's section "Static parameters, `where` clauses and sizes" holds no such text.
- R-416 is cited for two behaviours. In O, walk runs a type that breaks the exclusion rule. In `interpreter.md`, walk refuses overloads on two instantiations of one generic type. They may be one gap (walk lacks the exclusion rule) or a row that holds two.
- O's silent-defect line for R-1017 (question 4) names no path, and `library.md`'s R-436 (question 9) names none either.
