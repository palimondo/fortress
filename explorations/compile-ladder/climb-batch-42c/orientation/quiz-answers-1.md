# Quiz answers, reader 1 (cases 6, 15, 16, 22)

Sources read: `CLAUDE.md`; `.claude/skills/fortress-repo/SKILL.md`; its parts under `references/` other than `revival-changes.md` and `sources.md`; the orientation, `explorations/compile-ladder/climb-batch-42c/orientation/orientation.md` (cited below as "orientation"). Nothing was run.

---

## 6. Porting Java integer code

### Decision

(a) The hash update. `ZZ32` arithmetic raises `IntegerOverflow` and does not wrap, so use the wrapping operators, fully parenthesised. `h` must be mutable, because `h = e` declares a new immutable variable. The loop must be sequential, because the hash depends on order and a parallel `for` that assigns `h` is a race:

    var h: ZZ32 = 0
    for i <- seq(0#n) do
        (* c: ZZ32, the i-th code *)
        h := ((31 DOTTIMES h) DOTPLUS c)        (* the same as h := ((31 ⨰ h) ∔ c) *)
    end

(b) Checked conversion is the checked getter `asZZ32`, which is defined on both `ZZ64` and `ZZ`:

    toInt(n: ZZ64): ZZ32 = n.asZZ32
    toInt(n: ZZ): ZZ32 = n.asZZ32

At 2^31 (2147483648) both raise `IntegerOverflow`, which is Fortress's counterpart of Java's `ArithmeticException`. A `catch` can see it. The two overloads are valid because `ZZ64` and `ZZ` are sibling value objects, which exclude each other. `narrow` cannot be used for the `ZZ` case: `big` is the only low-bits function on `ZZ`, so a `ZZ` value takes `z.asZZ32`.

(c) Truncation to the low bits is `narrow`, which never raises:

    fold(h: ZZ64): ZZ32 = narrow(h)

At 2^32 + 7 (4294967303) it gives the `ZZ32` 7, the low 32 bits, as Java's `(int)` does. To test either function at these values, bind the input first, as `n: ZZ64 = 2147483648`. An expression made only of numerals folds before the run, so the input needs a variable operand.

Which lines compile on the compiled path today. Before the switch-over, a plain `fortress compile` checks against the compiler's prelude:
- `n.asZZ32` for `n: ZZ64` compiles. The prelude's checked getters include `asZZ32` on `ZZ32` and `ZZ64`.
- `n.asZZ32` for `n: ZZ` does not compile. The prelude declares only `asZZ` on each fixed-width type, `asZZ32` on `ZZ32` and `ZZ64`, `asNN32` and `asNN64`, so `ZZ` has no `asZZ32`. Because of this one line, the program as a whole does not compile against the prelude.
- `narrow(h)` compiles. The prelude declares "only the low-bits functions that change the type" (R-349), and `narrow` goes from `ZZ64` to `ZZ32`, so it is one of them. Only `big` and the low-bits functions that keep the type are missing.
- `((31 DOTTIMES h) DOTPLUS c)`: the prelude's gap list does not name the wrapping operators, so I expect this line to compile. This rests on their absence from the list. Before relying on it I would confirm with one `fortress compile` of a two-line program, or by grepping `CompilerBuiltin.fsi` and `CompilerLibrary.fss` for `DOTTIMES`. If they are missing, I would record that as a prelude gap and not add them to the prelude.

With `FORTRESS_LIBRARY=one`, every line above checks against the one library, where the rules hold. A run then needs the one library's jars in `caches-one`.

### Path and scope

- Under walk (the one library), all of (a) to (c) behave as stated.
- On the compiled path, the split above holds before the switch-over. After it, the compiled path uses the one library and all lines compile.

### Passages

- `SKILL.md`, "Fortress as a language", "Numbers are siblings": overflow raises `IntegerOverflow`.
- `SKILL.md`, "Parallelism and mutable state":
  - `var`, `:=`;
  - a loop is sequential only if every generator is `seq(...)`;
  - `acc := acc + x` in a parallel `for` is a race.
- `library.md`, "The curator's decisions on the library": the wrapping operators ∔ `DOTPLUS`, ∸ `DOTMINUS` and ⨰ `DOTTIMES`, and "Parenthesise every such expression fully".
- Orientation, "Numbers":
  - "An integer converts to another integer type by a checked getter or a low-bits function (P-161)": `narrow`, and "`big` … is the only low-bits function on `ZZ`, so for a `ZZ` value `z`, write `z.asZZ32`";
  - the fold paragraph (P-173), which leaves wrapping operators unfolded and needs a variable operand.
- `compiler.md`, "The compiler's prelude, until the switch-over": the list of checked getters, and "It declares no `big`, and only the low-bits functions that change the type (ledger R-349)".
- Orientation, opening section: without `FORTRESS_LIBRARY=one`, a compile checks against the prelude.

---

## 15. Porting `kind` and `shape`, and a `Meters` type

### (a) The test as written, before `Meters`

Walk refuses the program before `run()`, in name binding (the disambiguator).
- `Int` and `Float` do not exist: "Each is undefined: 'Float is undefined.'" A `typecase` arm at a name that names no type gets the same message. So `kind`'s arms give 'Int is undefined.' and 'Float is undefined.'
- In `shape`, the tuple arm `(Int, String) =>` reads each bare name as a type, so it gives 'Int is undefined.'
- The arm `x =>` reads `x` as a type, so it gives 'x is undefined.'

No assertion runs. As a plain test in `tests/` with no `.test` file, the harness reports it red.

### (b) The port

The test goes in `ProjectFortress/tests/`, with `component` and `export Executable` as usual, and each `typecase` arm on its own line. I respell the type names and keep the strings that the assertions check:

    (* Ports kind and shape to revived Fortress number names, with a Meters length type. *)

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

    value object Meters(v: ZZ32) extends Number
        opr +(self, other: Meters): Meters = Meters(v + other.v)
    end

    run(): () = do
        assert(kind(3), "Int", "kind of a ZZ32")
        assert(kind(1.5), "Float", "kind of an RR64")
        assert(shape((3, "a")), "number and text", "shape of a pair")
        assert(shape(2.5), "other", "shape of a non-tuple")
        assert(kind(Meters(2)), "other", "kind of Meters")
        assert(shape(("b", "a")), "other", "shape of two strings")
        assert((Meters(2) + Meters(3)).v, 5, "Meters +")
    end

How the assertions work:
- `kind(3)` gives "Int". At a parameter of type `Number`, a numeral takes its default, `ZZ32`.
- `kind(1.5)` gives "Float". A numeral with a radix point defaults to `RR64`.
- `shape((3, "a"))` gives "number and text". The 3 inside the tuple at `Any` defaults to `ZZ32`.

Under walk:
- `kind(Meters(2))` gives `"other"`. `Meters` is a `Number`, but it is neither `ZZ32` nor `RR64`, so the `else` arm takes it.
- `shape(("b", "a"))` gives `"other"`. The first element is not a `ZZ32`, so the `x: Any` arm takes it.

Design choices:
- `Meters` is declared below `Number`, which is where a program's own number type goes.
- It is a `value object`, so it compares field by field, as the library's numbers do.
- `+` is declared inside the object. That is one of the three ways the orientation gives to avoid walk's "fails the Meet Rule" against the library's `+` between an array and a number.
- `v + other.v` is `ZZ32` addition, so it raises `IntegerOverflow` as `ZZ32` does.
- `Number` declares nothing, so `Meters` inherits no operators and must declare its own.

Before committing, I would `git grep` `tests/` for existing assertions of these cases ("Assert each case in one test only"), and see the test pass through `harness-one.sh`.

### (c) Only the last arm changed in `shape`

Suppose the last arm becomes `x: Any =>` and the first arm stays `(Int, String) =>`. The tuple arm still reads the bare name `Int` as a type, so walk refuses the program at load with 'Int is undefined.' Nothing runs, `shape(("b", "a"))` gives no value, and the test is red.

A related case behaves differently. If the first arm had a typed element beside a bare non-type name, as `(Int, s: String) =>`, walk's load would accept it (R-1418). Walk would then stop when the clause runs: 'typecase match failure!' (R-964).

### (d) The planned `object Meters(v: ZZ32) extends ZZ32`

No type can extend a built-in number type, because each one is a value object.
- Walk refuses it at load: 'Attempt to extend object type ZZ32'.
- On the compiled path today, the checker refuses it: 'Invalid type in extends clause: ZZ32'. This also holds against the prelude, because the prelude's number types are each one `value object` (P-37).

If a test of that refusal were wanted, it would be a `.test` file with `load_exception_matches=(?s).*(Attempt to extend object type ZZ32|Invalid type in extends clause: ZZ32).*`. One regular expression is needed because step 7 of the gate also compiles the program.

### Path and scope

Walk test. The respelling rules and the `Meters` design hold on both paths.

Two compiled-path caveats apply only if step 7 tries this program:
- A tuple argument at a parameter of type `Any` stops the code generator (R-1080).
- A program that is tried and fails there is only counted, not red.

### Passages

- Orientation, "Numbers":
  - "The team's `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` do not exist …" with the `typecase` and tuple-arm rules, `x: Any =>` and R-1418;
  - "The number types are flat siblings (P-43)": `QQ`, value objects, "Declare a program's own number type below `Number` (P-160)", and the two messages for extending `ZZ32`;
  - "A numeral converts where it stands": defaults at `Number` and `Any`;
  - "`Number` declares nothing (P-165)".
- Orientation, "Dispatch and overloading", "The Meet Rule reaches the library's operators (P-160)".
- Orientation, "Traits and objects": `SEQV`, value objects.
- `compiler.md`, "Traps of the compiled path":
  - the `typecase` tuple pattern (R-1418, R-964);
  - a tuple argument at `Any` (R-1080).
- `compiler.md`, "The compiler's prelude, until the switch-over": P-37's exception for the seven value objects.
- `tests-writing.md`:
  - "A test program": `assert`, and a `typecase` arm on each line;
  - "Where a test goes, and how it passes": `load_exception_matches` and step 7;
  - "Names, comments, citations": respell, keep the value checked, and assert each case once.

---

## 16. A `Byte` type that takes numerals

### Decision

    value object Byte(b: ZZ32) extends Number
        coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v < 256 } = Byte(v)
    end

    x: Byte = 255        (* binds Byte(255): v = 255 meets v < 256 *)
    y: Byte = 300        (* refused *)

How this works:
- `Byte` takes a numeral only through a numeral coercion. That is a coercion generic over the numeral's numbers, whose `where` clause bounds the numerals the type accepts.
- In the body, `v` converts where it stands. At the parameter `b: ZZ32` it becomes the `ZZ32` 255.
- `extends Number` follows P-160 for a program's own number type. The coercion does not need it.
- I write no `widens` modifier, because the code generator refuses one (R-1255).

Where and when `300` is refused:
- **Compiled path:** the checker refuses it statically, at compile time: 'The numeral 300 does not meet the where clause of the coercion to Byte.' The compile stops and the program never runs. This holds today against the prelude too, because the prelude's numeral types and coercions follow the rules (P-37). For a numeral that passes, such as 255, the compiled code runs the coercion once for each place it is written, in the component class's static initializer, before `run()`.
- **Walk:** walk refuses it when the binding runs. Walk computes each place's coercion at the place's first run.
  - If `y` is a top-level binding, this happens while the top-level variables initialise, before `run()`. In a test, that counts as a refusal at load.
  - If `y` is a local in `run()`, it happens when that line runs.
  - For an out-of-range numeral, interpreter.md gives 'Type mismatch binding' at a top-level binding and 'got arg' at a parameter. I would run the program once to see walk's exact words for the coercion's `where` clause before writing a key.

To test the refusal, a walk test in `tests/` puts `y: Byte = 300` at top level, with a `.test` file holding `load_exception_matches=(?s).*(<walk's words>|The numeral 300 does not meet the where clause of the coercion to Byte).*`. A separate plain test asserts `x.b` is 255.

**Does `z: Byte = 2 + 3` bind? No.**
- `2 + 3` folds before the checker into one exact constant, 5, whose default type is `ZZ32`.
- A program's own number type takes a folded constant only through a coercion from the constant's default type. Coercions do not chain, so the numeral coercion does not take it.
- The checker refuses it statically. Walk refuses it when the binding runs.

What I would write instead:
- Write the value as a numeral, `z: Byte = 5`, or call the constructor, `z: Byte = Byte(2 + 3)`. The folded `ZZ32` 5 goes to the parameter `b: ZZ32`. Note that the constructor does not check the range.
- Or, if the program must take folded constants implicitly, give `Byte` the coercion from `ZZ32` that the orientation names. Implicit conversions are meant to be exact (P-59, P-74), so I would make it check the range:

      coerce(x: ZZ32) = if (0 <= x) AND (x < 256) then Byte(x) else throw IntegerOverflow end

  Even with this coercion, `y: Byte = 300` is still refused statically, because a coercion from `ZZ32` never takes a numeral.

### Path and scope

- Both paths, with the refusal of 300 at different times: statically in the checker, and at the binding's run under walk.
- On the compiled path this holds now against the prelude (P-37 exception) and after the switch-over against the one library.

### Passages

- `library.md`, "The curator's decisions on the library", third bullet:
  - the `Byte` coercion with `where { v < 256 }`;
  - the checker's message;
  - "Walk refuses it when the binding runs";
  - "Walk computes it at the place's first run. The compiled path computes it when the class loads."
- Orientation, "Numbers":
  - "A program's own number type takes a numeral only through a numeral coercion (P-174, P-176)";
  - "An expression of numerals alone folds exactly before the checker (P-173)";
  - "A program's own number type takes a folded constant only through a coercion from the constant's default type … So `b: Byte = 2 + 3` needs a coercion from `ZZ32` … a numeral coercion is not enough";
  - "Arguments convert by declared coercions …": only exact conversions are implicit.
- `compiler.md`:
  - "The compiler's prelude, until the switch-over": P-37's exception for numeral types and coercions;
  - "What the code generator does": the coercion runs in the static initializer;
  - "What the compiled path cannot compile yet": `widens` refused, R-1255;
  - "The checker's gaps", "Sizes": a size condition is checked at a coercion.
- `interpreter.md`, "How walk evaluates a program": walk refuses a numeral outside its place's range when the place runs, and the messages.
- `tests-writing.md`, "Where a test goes, and how it passes": a refusal raised in a top-level initialiser, and `load_exception_matches`.

---

## 22. Four walk tests of `where` conditions

**Validity: none of the four programs is valid.** Each call breaks the `where` condition that it must meet:
- (a) `Ob` is not an `A`, and no type lies above `Ob` and below `A`.
- (b) The same, at a dotted call.
- (c) `String` is not a `Shows`.
- (d) `0 > 0` is false.

### (a) Top-level `f[\T\](x: T): ZZ32 where { T extends A }`, with `r: ZZ32 = f(Ob)`

- **Walk:** I expect walk to refuse the call. A function's condition on its own static parameters is checked at the call (P-151), and the orientation lists walk's silent defect only for dotted calls (R-777, R-1313). The failure comes while the top-level `r` initialises, so it is a refusal at load and `run()` never prints.
- **Compiled checker:** refuses the call statically (P-151).
- **Test:** a plain walk test, `tests/WhereFunctionConstraintRefused.fss`, with `.test` `load_exception_matches=(?s).*(<walk's words>|<checker's words>).*`. It asserts the refusal on both paths, which step 7 also judges.
- Before writing the key, I would run the program under walk and compile it once to read the two messages. If walk does run it, that is a defect that the record does not name. I would search the ledger (`ledger-find`) and write the test as `XXX`, as in (b).

### (b) Dotted `Holder.m[\T\](x: T): ZZ32 where { T extends A }`, with `r: ZZ32 = Holder.m(Ob)`

- **Walk:** walk runs it. This is the silent defect R-777, R-1313: walk runs a dotted call that breaks a method's `T extends SomeTrait` constraint. `r` is 1 and `run()` prints `1`.
- **Compiled checker:** refuses the call. The method's condition on its own static parameters is checked at the call. The bound `A` names no static parameter, so this is not one of the checker's listed gaps.
- **Test:** a gated `XXX` walk test, `tests/XXXWhereDottedMethodConstraint.fss`, with `.test` `load_exception_matches=…` stating the rule's answer (a refusal). The defect is deferred and P-151 settles it. The harness reports it green while walk loads it and prints 1, and red once walk refuses it.
- First I would print R-777 and R-1313 (`$T 'R-777'`, `$T 'R-1313'`). If their reproducer already asserts this case, I add no second test. Following "Assert each case in one test only", I would add the case to that test or cite it. The test's comment carries no pointer to the rows.

### (c) `object Holder[\T\](x: T)` with `showIt(): String where { T extends Shows }`, and `run()` printing `Holder[\String\]("s").showIt()`

- **Walk:** the same silent defect, a dotted call that breaks a method's `T extends SomeTrait` constraint (R-777, R-1313). Walk runs it and prints `h`.
- **Compiled checker:** refuses it. At a dotted call, a candidate is not applicable where the receiver's static argument breaks the method's constraint. Here that argument is `String`, and `String` does not extend `Shows`.
- **Test:** a gated `XXX` walk test with a `load_exception_matches` key for the refusal, as in (b), after the same ledger check against R-777 and R-1313.

### (d) `object Holder[\nat b\](x: ZZ32)` with `lowHalf(): ZZ32 where { b > 0 }`, and `r: ZZ32 = Holder[\0\](1).lowHalf()`

- **Walk:** when walk makes the instance `Holder[\0\]`, it checks the size conditions of the type's members. The instance then has no `lowHalf`, as if it were not declared. The call fails as when no declaration matches, during the initialisation of the top-level `r`, so it is a refusal at load. Making the instance itself is fine: 0 is a `nat`, and the object has no condition of its own.
- **Compiled checker:** by the rule, a size condition is checked wherever its sizes are numerals once the static arguments are known (P-151, fourth form), and a dotted call's candidate is not applicable where the receiver's static argument breaks the method's condition. So I expect a static refusal.
  - This is the case I am least sure of: R-1539 says the checker does not check a condition at a call whose static arguments are written. That row concerns a function's own static arguments, but I would compile the program once to confirm.
  - If the checker accepts it, that is a checker defect against the rule. I would search the ledger first. If no row holds it, I would record it as a deferred defect with an `XXX` compiled test in `compiler_tests/` (`compile` with `compile_err_contains=` the refusal). In that case the walk test's key would match walk's words only.
- **Test:** a plain walk test, `tests/WhereSizeMemberConditionRefused.fss`, with `.test` `load_exception_matches=(?s).*(<walk's words>|<checker's words>).*`.

### Path and scope

| Program | Walk | Compiled checker |
|---|---|---|
| (a) | refuses (expected) | refuses |
| (b) | runs (defect) | refuses |
| (c) | runs (defect) | refuses |
| (d) | refuses at the call | refuses (to confirm by one compile) |

The checker reads these conditions the same way against the prelude and against the one library. The compiled code itself does not check `T extends SomeTrait`; only the checker does.

### Passages

- Orientation, "Static parameters, `where` clauses and sizes", "Four `where` forms are built (P-151)":
  - second form: a function's or method's condition on its own static parameters, or a method's on its trait's, "checked at the call";
  - fourth form: a size condition "checked wherever its sizes are numerals once the static arguments are known";
  - the silent defect: "walk runs a dotted call that breaks a method's `T extends SomeTrait` constraint (R-777, R-1313)".
- `compiler.md`, "The checker's gaps":
  - "A `where` clause's constraint": checked at the call; at a dotted call, a candidate is not applicable where the receiver's static argument breaks the constraint; only the checker checks `T extends SomeTrait`; the listed gaps;
  - "Sizes": three places, and R-1539.
- `interpreter.md`, "What walk checks", last paragraphs: the size conditions of members at an instance; "The instance has no member whose condition fails …".
- `tests-writing.md`:
  - "Where a test goes, and how it passes": refusals at load, a top-level initialiser counting as one, `load_exception_matches` for walk or the checker, and "An `XXX` test here records a refusal that walk misses";
  - "How a defect is recorded", item 2;
  - "Names, comments, citations": assert each case once, and no pointer to a record.
- `records.md`, "Reading the record": `$T 'R-N'` and `ledger-find`.
