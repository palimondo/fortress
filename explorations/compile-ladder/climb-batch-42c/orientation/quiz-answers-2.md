# Quiz answers (cases 6, 15, 16, 22)

The reader had: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, its area parts under `references/` (not `revival-changes.md`, not `sources.md`), and the orientation `explorations/compile-ladder/climb-batch-42c/orientation/orientation.md` (cited below as "orientation"). The answers name no file but those.

---

## 6. Java integer code ported under walk

### Decision

(a) The hash update. `h` is mutable, and each step depends on the step before it. So the loop must be sequential: a `seq(...)` generator, not a plain parallel `for`. In a plain `for`, `h := ...` with no `atomic` would be a race, and `atomic` would not fix the order anyway. Plain `*` and `+` on `ZZ32` raise `IntegerOverflow`, so use the wrapping operators, fully parenthesised:

    var h: ZZ32 = 0
    for k <- seq(0 # n) do
        c: ZZ32 = code(k)            (* however the port reads the k-th character *)
        h := ((31 DOTTIMES h) DOTPLUS c)    (* = ((31 ⨰ h) ∔ c) *)
    end

(b) The checked narrowing is the getter `asZZ32` on both types:

    toInt(n: ZZ64): ZZ32 = n.asZZ32
    toInt(n: ZZ): ZZ32 = n.asZZ32

`ZZ64` and `ZZ` are distinct value objects, so they exclude each other and the pair is a valid overload. Call it only with a `ZZ64` or a `ZZ` value. A `ZZ32` argument, or a bare numeral, reaches both declarations only by coercion, and neither is more specific: "Ambiguous coercion". If such calls are needed, give the two functions different names. At 2^31, written for example as `a: ZZ64 = 2147483648` and `z: ZZ = 2147483648`, both functions raise `IntegerOverflow`, where Java throws `ArithmeticException`. It is a Fortress exception that a `catch` sees. For `ZZ`, `asZZ32` is the right form: `big` is the only low-bits function on `ZZ`, and there is no `narrow` on it.

(c) The low-bits function, which never raises:

    fold(h: ZZ64): ZZ32 = narrow(h)

At 2^32 + 7 (`h: ZZ64 = 4294967303`), it gives the low 32 bits, `7`, as Java's `(int)` does.

The test asserts each value with a variable operand, since an expression of literals alone folds before the run. Before writing it, I would `git grep` for an existing test of `asZZ32`, `narrow` or `DOTTIMES` that already holds cases of this kind.

### Path and scope

- Under walk, all of (a), (b) and (c) hold as written. Walk runs the one library, which has the wrapping operators, every checked getter and every low-bits function.
- On the compiled path today, before the switch-over (the compiler's prelude, no `FORTRESS_LIBRARY`):
  - (b) for `ZZ64`: `n.asZZ32` compiles. The prelude has `asZZ32` on `ZZ32` and `ZZ64`.
  - (b) for `ZZ`: `n.asZZ32` does not compile. The prelude declares no `asZZ32` on `ZZ`, and no `big`.
  - (c): `narrow(h)` compiles. The prelude declares the low-bits functions that change the type, and `narrow` takes `ZZ64` to `ZZ32` (R-349 covers the ones it lacks).
  - (a): the prelude's list of gaps does not name the wrapping operators or `seq`. So I would not claim either way. I would check with a one-line compiled probe, or by grepping `Library/CompilerLibrary.fss` and `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss` for `DOTTIMES`, `DOTPLUS` and `seq`.
- With `FORTRESS_LIBRARY=one`, all of the lines should compile, because the orientation's rules hold for the one library.

### Passages relied on

- library.md, "The curator's decisions on the library": "For arithmetic that wraps on overflow, use the wrapping operators ∔ `DOTPLUS`, ∸ `DOTMINUS` and ⨰ `DOTTIMES`. Parenthesise every such expression fully …"
- orientation, "Numbers": "An integer converts to another integer type by a checked getter or a low-bits function (P-161) … `asZZ32` … keep the value or raise `IntegerOverflow`. The low-bits functions … keep the low bits and never raise, as Java's `(int)` … `big` … is the only low-bits function on `ZZ`, so for a `ZZ` value `z`, write `z.asZZ32`." The same section also has "Where several declarations apply only by coercion and none is more specific, both paths stop, 'Ambiguous coercion'."
- SKILL.md, "Parallelism and mutable state": "A loop is sequential only if every generator is `seq(...)`" and "`acc := acc + x` inside a parallel `for`, with no `atomic`, is a race."
- SKILL.md, "Fortress as a language", "Numbers are siblings": "Overflow raises `IntegerOverflow`."
- compiler.md, "The compiler's prelude, until the switch-over": "Its checked getters are only `asZZ` on each fixed-width type, `asZZ32` on `ZZ32` and `ZZ64` …" and "It declares no `big`, and only the low-bits functions that change the type (ledger R-349)."
- tests-writing.md, "A test program": "A test of run-time arithmetic … needs a variable operand."

---

## 15. Porting `kind`, `shape` and `Meters`

### Decision

**(a) Before `Meters` is added, walk refuses the whole test before `run()`.** The team's `Int` and `Float` do not exist. A `typecase` arm at a name that names no type is undefined: 'Int is undefined.' (and likewise for `Float`). In `shape`, `(Int, String) =>` reads `Int` as a type, and the arm `x =>` reads `x` as a type, so 'x is undefined.' too. This is a static error before the run. The test is a plain test with no `.test` key, so the harness reports it red. This is the revival's rule, not a defect.

**(b) The port.** It respells only the arm types and keeps the values that the team's assertions check. The file is `ProjectFortress/tests/TypecaseNumberPort.fss` (a topic name), whose component has the same name. Before writing it, I would `git grep` for an existing test that holds these cases.

    component TypecaseNumberPort
    export Executable

    (* A length that adds as ZZ32 does and is a Number. *)
    value object Meters(v: ZZ32) extends Number
        opr +(self, other: Meters): Meters = Meters(v + other.v)
    end

    kind(x: Number): String =
        typecase x of
            ZZ32 => "Int"
            RR64 => "Float"
            else => "other"
        end

    shape(v: Any): String =
        typecase v of
            (n: ZZ32, s: String) => "number and text"
            x: Any => "other"
        end

    run(): () = do
        assert(kind(3), "Int", "kind of a ZZ32")
        assert(kind(1.5), "Float", "kind of an RR64")
        assert(shape((3, "a")), "number and text", "shape of a ZZ32 and a string")
        assert(shape(2.5), "other", "shape of a float")
        assert(kind(Meters(2)), "other", "kind of Meters")
        assert(shape(("b", "a")), "other", "shape of two strings")
        assert((Meters(1) + Meters(2)).v, 3, "Meters add")
    end

    end

- I keep all four original assertions. In the report I list each respelled line, before and after: `Int =>` became `ZZ32 =>`, `Float =>` became `RR64 =>`, `(Int, String) =>` became `(n: ZZ32, s: String) =>`, and `x =>` became `x: Any =>`.
- `kind(3)` gives `"Int"`. A numeral at a `Number` parameter takes its default, `ZZ32`.
- `kind(1.5)` gives `"Float"`. Its default is `RR64`.
- `Meters` cannot extend `ZZ32` (see (d)). So it is a program's own number type below `Number`, with its own `+`. It is declared in an object, which keeps it clear of the Meet Rule against the library's array/number `+`. `Number` declares nothing, so `Meters` gets no operators from it. `v + other.v` uses `ZZ32`'s `+`, so it raises `IntegerOverflow` as `ZZ32` does. I assert the field `.v`, so the check does not depend on `=` for `Meters`. As a `value object`, `Meters` would also compare field by field under `SEQV`.
- Under walk, `kind(Meters(2))` gives `"other"`. A `Meters` is neither a `ZZ32` nor an `RR64`, and no coercion applies, so the `else` arm runs.
- Under walk, `shape(("b", "a"))` gives `"other"`. The first element is not a `ZZ32`, so the `x: Any` arm runs, and a tuple is an `Any`.
- Optional, so that step 7 of the gate can also compile the test: write `p: Any = (3, "a")` and `shape(p)`. A tuple expression passed straight at an `Any` parameter stops the code generator (R-1080).
- I would run the test once through `harness-one.sh` with `COLD_CACHE=1`. Walk checks an operator that overlaps the library's only with an empty cache. With the object form, I expect it to load.

**(c) If only `shape`'s last arm had been changed** (`x: Any =>`), its first arm `(Int, String) =>` would still read `Int` as a type. Walk refuses the program before the run, 'Int is undefined.' `shape(("b", "a"))` then gives nothing: no line of `run()` runs, and the test is red.

**(d) `object Meters(v: ZZ32) extends ZZ32`.** No type can extend a built-in number type, which is a value object.

- Under walk it is refused: 'Attempt to extend object type ZZ32'.
- On the compiled path today, the checker refuses it: 'Invalid type in extends clause: ZZ32'. This holds against the prelude too, because its seven number types are each one value object (P-37). It also holds with `FORTRESS_LIBRARY=one`.

### Path and scope

- The test is a walk test, gated in `ProjectFortress/tests/`.
- (a), (c) and (d) hold on both paths. On the compiled path the refusals come from the checker or the name-binding phase at compile time.
- The ported test would also pass on the compiled path if the tuple is bound first (R-1080). The `typecase` arms are not unreachable: `Number` does not exclude `ZZ32` or `RR64`.

### Passages relied on

- orientation, "Numbers", second paragraph: "The team's `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` do not exist … A `typecase` arm at a name that names no type gets the same message. Write an arm over every value as `x: Any =>`: the team's `x =>` reads `x` as a type and is refused. A tuple arm reads each bare name as a type too … Bind each element as `name: Type`, as in `(n: ZZ32, s: String) =>`."
- orientation, "Numbers", first paragraph: "Declare a program's own number type below `Number` (P-160) … No type can extend one of these value objects. Walk says 'Attempt to extend object type ZZ32', the checker 'Invalid type in extends clause: ZZ32'."
- orientation, "The Meet Rule reaches the library's operators": "declare the operator in an object." Also its "Silent defects" (R-342: test with an empty cache).
- orientation, "Numbers", "`Number` declares nothing (P-165)", and "Elsewhere a numeral takes its default … Elsewhere includes … `Any`, `Object`, `Number` …"
- compiler.md, "The compiler's prelude, until the switch-over": "its seven number types are each one `value object`." Also "Traps of the compiled path": R-1080 and the unreachable-`typecase` rule (R-1081).
- tests-writing.md, "Where a test goes, and how it passes" (a static error before the run is a refusal, and a plain test without a key is red). Also "Names, comments, citations": "respell the line and keep the value that it checks. Keep every assertion." And "A test program": "Put each arm of a `typecase` on its own line"; `assert(x, y, msg)` compares by `SEQV` without an own `=`.

---

## 16. `Byte` and its numerals

### Decision

    value object Byte(b: ZZ32)
        coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v < 256 } = Byte(v)
    end

    x: Byte = 255      (* binds Byte(255) *)
    y: Byte = 300      (* refused *)

- `v` converts to `ZZ32` at `Byte`'s parameter `b`, where a type fixes it.
- The coercion gives one value for each place where a numeral is written (P-176).

**Where and when `300` is refused**

- **Compiled path:** the checker refuses it statically, at `fortress compile`: 'The numeral 300 does not meet the where clause of the coercion to Byte.' No program runs, and the failed compile leaves a 0-byte jar. This holds with `FORTRESS_LIBRARY=one`. By P-37, the prelude's numeral types and coercions follow the same rules, so it should hold before the switch-over too. I would confirm with one compile without the variable. For `255`, the compiled code runs the coercion once, in the component class's static initializer, before `run()`.
- **Walk:** it refuses `300` when the binding runs. Walk computes the coercion at the place's first run, and the `where` clause refuses `300`.
  - For a top-level `y`, that is while the top-level variables are initialised, before `run()`, so the harness counts it as a refusal at load. interpreter.md gives 'Type mismatch binding' as the message at a top-level binding for a numeral outside its place's range. I would confirm walk's exact words by a run before writing the key.
  - For a local binding inside `run()`, walk refuses when that line runs.
  - Walk keeps no dispatch-cache entry for a choice that asked the program's own numeral coercion, so `255` and `300` are each judged on their own.

**Tests** (walk, `ProjectFortress/tests/`)

- One plain test binds `x: Byte = 255` and asserts `x.b` is 255.
- A separate refusal test holds only `y: Byte = 300` at the top level. Its `.test` file has `load_exception_matches=(?s).*(<walk's words>|does not meet the where clause of the coercion to Byte).*`. The checker also refuses the program, and step 7 of the gate judges the key against the compile's output.

**`z: Byte = 2 + 3` does not bind.** `2 + 3` folds before the checker to the exact constant 5, whose default type is `ZZ32`. A program's own number type takes a folded constant only through a coercion from that default type, and coercions do not chain. The numeral coercion is not enough: the checker refuses the binding statically, and walk refuses it when the binding runs. What to write:

- Simplest: write the numeral, `z: Byte = 5`, which the numeral coercion checks statically.
- If `Byte` must take expressions of numerals, add a coercion from `ZZ32` with a run-time range check:

      coerce(x: ZZ32) = if 0 <= x AND x < 256 then Byte(x) else fail[\Byte\]("byte out of range") end

  Do not give it the `widens` modifier: the code generator refuses that (R-1255). With it, `2 + 3` binds `Byte(5)`. Numerals still go only through the numeral coercion, so `300` is still refused statically.

### Path and scope

- On both paths: the checker refuses statically at compile, and walk refuses when the place runs.
- Before the switch-over, the same holds on the prelude, by P-37 (to be confirmed by one compile).

### Passages relied on

- library.md, "The curator's decisions on the library", third bullet. It gives the coercion verbatim, 'The numeral 300 does not meet the where clause of the coercion to Byte.', "Walk refuses it when the binding runs", P-176, and "Walk computes it at the place's first run. The compiled path computes it when the class loads."
- orientation, "Numbers": "A program's own number type takes a numeral only through a numeral coercion (P-174, P-176) … In the body, each converts where a type fixes it … Coercions do not chain …". Also "A program's own number type takes a folded constant only through a coercion from the constant's default type … So `b: Byte = 2 + 3` needs a coercion from `ZZ32` … a numeral coercion is not enough."
- interpreter.md, "How walk evaluates a program": "'Type mismatch binding' at a top-level binding". Also "Where a fix of walk belongs": the dispatch cache does not keep a numeral-coercion choice.
- compiler.md, "The compiler's prelude, until the switch-over" (P-37: numeral types and coercions follow the rules). Also "What the code generator does" (the coercion runs in the static initializer). Also "What the compiled path cannot compile yet": `widens` is refused (R-1255).
- library.md, "Designing a change": "A `fail` without a static argument has the result type `Any` … write the static argument."
- tests-writing.md, "Where a test goes, and how it passes": refusal at load, and `load_exception_matches` when the checker also refuses.

---

## 22. Four `where` conditions

**None of the four programs is valid.** Each call breaks a `where` condition that P-151 says is checked at the call:

- (a) `Ob` is not an `A`;
- (b) `Ob` is not an `A`;
- (c) `String` does not extend `Shows`;
- (d) `0 > 0` fails.

Before writing anything, I would:

- read `$T 'R-777'` and `$T 'R-1313'`, and run `$T 'ledger-find:where constraint'`;
- `git grep` the tests for an existing test of each case.

Each refusal gets a file of its own, because walk stops at the first one. Each failing call goes in a top-level initialiser (`r: ... = ...`), so that a refusal counts as a refusal at load.

### (a) A function's own constraint: `f[\T\](x: T): ZZ32 where { T extends A }`, `r: ZZ32 = f(Ob)`

- **Checker:** it refuses the call. It checks a function's constraint on its own static parameters at the call.
- **Walk:** I expect it to refuse at the call. The texts name a silent walk defect only for dotted calls. Because `r` is top-level, the failure comes while the top-level variables are initialised, which counts as a refusal at load.
- **Order:** I would run the program under walk first, to see its message, and compile it, to see the checker's.
- **Test:** a plain refusal-at-load test, `tests/<Topic>.fss` with `<Topic>.test`, `load_exception_matches=(?s).*(<walk's words>|<the checker's words>).*`.
- **If walk ran it instead:** that would be a defect. I would record it as an `XXX` test, after the ledger search.

### (b) A dotted method's own constraint: `Holder.m(Ob)` with `m[\T\](x: T): ZZ32 where { T extends A }`

- **Checker:** it refuses the call (P-151: a method's condition on its own static parameters, checked at the call).
- **Walk:** it runs the program and prints `1`. This is the silent defect R-777 / R-1313: walk runs a dotted call that breaks a method's `T extends SomeTrait` constraint.
- **Test:** a gated `XXX` test (`tests/XXX<Topic>.fss` with `XXX<Topic>.test`), asserting the rule's answer: refusal at load. Its key is the regex above, with walk's words taken from (a)'s run and the checker's words from a compile.
  - It is green while walk loads and runs it clean.
  - It turns red once walk refuses it.
  - It records the deferred defect under "How a defect is recorded", item 2, citing R-777 / R-1313.
- **First `XXX` test:** as the first `XXX` test that the change adds, I would show it through the harness twice. Once as it is (expected failure). Once with the defect removed for one run, for example `Ob` made to extend `A`, so that the harness reports it red.

### (c) A method's constraint on its object's parameter: `Holder[\String\]("s").showIt()` with `showIt(): String where { T extends Shows }`

- **Checker:** it refuses the call. At a dotted call, a candidate is not applicable where the receiver's static argument breaks the method's constraint.
- **Walk:** it runs the call and prints `h`. This is the same dotted-call silent defect, R-777 / R-1313. Which of the two rows covers a constraint on the object's own parameter, I would read in the rows.
- **Test:** the same kind as (b). An `XXX` refusal-at-load test, with the call moved from `run()` into a top-level binding, `r: String = Holder[\String\]("s").showIt()`, so that walk's future refusal is a refusal at load.

### (d) A size condition on a method: `Holder[\0\](1).lowHalf()` with `lowHalf(): ZZ32 where { b > 0 }`

- **Walk:** it refuses. When walk makes the instance `Holder[\0\]`, it checks its members' size conditions. The instance has no `lowHalf`, as if it were not declared, so the call fails as when no declaration matches. Because `r` is top-level, that is a refusal at load.
- **Checker:** by P-151, the checker checks a size condition at the call once its sizes are numerals, so it should refuse. compiler.md also names a gap, R-1539: the checker does not check the condition at a call whose static arguments are written. Here the `0` is written on the receiver's constructor. So I would compile the program to see.
  - If the checker accepts it, that is a departure. The code generator emits nothing for a method's `where` clause, and the class loader checks only a type's own size conditions, so the compiled run would print `1`. I would record it as `tests-writing.md` item 2 says: an `XXX` compile test in `compiler_tests/` with `compile` and `compile_err_contains`, after the ledger search.
- **Test:** a plain refusal-at-load walk test, `tests/<Topic>.fss` with `<Topic>.test`. Its key matches walk's words, and also the checker's words if the checker refuses too (as `load_exception_matches`).

### Path and scope

- On the compiled path, every one of these refusals is static. The compiled code does not check `T extends SomeTrait`, and the class loader checks only a type's own size conditions.
- Under walk, (a) and (d) are refused when the top-level binding runs. (b) and (c) run today: a defect, R-777 / R-1313.
- The checker reading is the same with or without `FORTRESS_LIBRARY=one`. These programs use nothing that the prelude lacks.

### Passages relied on

- orientation, "Static parameters, `where` clauses and sizes": "Four `where` forms are built (P-151): … a function's or method's condition on its own static parameters, or a method's on its trait's, checked at the call; … a size condition … checked wherever its sizes are numerals once the static arguments are known: by the checker at the call, by walk at each instance." And under "Silent defects": "walk runs a dotted call that breaks a method's `T extends SomeTrait` constraint (R-777, R-1313)."
- compiler.md, "The checker's gaps", "A `where` clause's constraint": "the checker checks a function's or functional method's constraint on its own static parameters at the call (P-151). At a dotted call, a candidate is not applicable where the receiver's static argument breaks the method's constraint … Only the checker checks its constraints of the form `T extends SomeTrait`. The compiled code does not. The class loader checks its size conditions …"
- compiler.md, "The checker's gaps", "Sizes:": the three places of the check and R-1539. Also "What the compiled path cannot compile yet": "The code generator emits nothing for the clause, except that it writes a trait's or object's size conditions into the template."
- interpreter.md, "What walk checks", last paragraphs: "When walk makes an instance of a generic type, it checks the size conditions of the type's members at that instance. The instance has no member whose condition fails, as if the member were not declared. A call of such a … method on the instance fails as when no declaration matches."
- tests-writing.md, "Where a test goes, and how it passes": a failure while top-level variables are initialised counts as a refusal; `load_exception_matches` when the checker also refuses; "An `XXX` test here records a refusal that walk misses: it is green while the program loads and runs clean, and red once walk refuses it." Also "How a defect is recorded", item 2, and "Writing an `XXX` test" (run the first one twice).
- SKILL.md, "Rules for every task": "Before you investigate a defect … look for its rows in the gap ledger"; "Reproduce a behaviour before you explain it." Also records.md, "Reading the record".
