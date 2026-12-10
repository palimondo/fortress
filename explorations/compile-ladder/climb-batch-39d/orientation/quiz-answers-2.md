# Quiz answers, reader 2

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, every part under `references/` except `revival-changes.md` and `sources.md`, and the orientation `explorations/compile-ladder/climb-batch-39d/orientation/orientation.md` (cited below as "orientation"). Cases: 15.

## Question 15

### (a) The test as written, under walk

**Decision.** Walk refuses the program before `run()` starts. The team's `Int` and `Float` name no type, and the arm `x =>` reads `x` as a type, so the static phases stop with an undefined-name error of the form 'Int is undefined.' (also 'Float is undefined.' and 'x is undefined.'). I would not pin which name the message gives first, or whether it lists all three. No assertion runs. As a plain `.fss` in `ProjectFortress/tests/` with no `.test` file, the harness reports the test red. A static error before the run counts as a refusal at load, and only a `.test` file with `load_exception_contains` would make that green. I would see it with `explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/<Name>.fss`, and echo an `Expected failure:` line first.

**Path and scope.** Walk. The orientation says the names are undefined on both paths: its rules hold on both paths unless a rule names one. The switch-over changes nothing here.

**Passages.**
- orientation, "Numbers", second paragraph: "The team's `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` do not exist. Each is undefined: 'Float is undefined.' ... A `typecase` arm at a name that names no type gets the same message. Write an arm over every value as `x: Any =>`: the team's `x =>` reads `x` as a type and is refused. A tuple arm reads each bare name as a type too ..."
- `references/tests-writing.md`, "Where a test goes, and how it passes": "A failure while the top-level variables are initialised, or a static error of the parse or of a later phase before the run ... counts as a refusal", and a plain test is green only if it "throws no exception, exits 0 ...".

### (b) The port: helpers, `Meters`, assertions

**Decision.** Respell each arm type with the revived name (`Int` becomes `ZZ32` and `Float` becomes `RR64`), and give the catch-all arm of `shape` a typed binder. Declare `Meters` as a value object below `Number`, not below `ZZ32`, and give it its own `+` inside the object. Keep all four assertions with the values that they check, and add the new cases:

    component TypecaseRevivedNumberNames
    export Executable

    (* typecase arms at revived number types, and a program's own number type below Number *)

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
        (ZZ32, String) => "number and text"
        x: Any => "other"
      end

    run(): () = do
      assert(kind(3), "Int", "kind of a ZZ32 numeral")
      assert(kind(1.5), "Float", "kind of an RR64 numeral")
      assert(shape((3, "a")), "number and text", "shape of a ZZ32 and a String")
      assert(shape(2.5), "other", "shape of an RR64")
      assert(kind(Meters(2)), "other", "kind of a Meters")
      assert(shape(("b", "a")), "other", "shape of two Strings")
      assert((Meters(1) + Meters(2)).v, 3, "sum of two Meters")
    end

    end

- `kind(3)` gives `"Int"`. At a parameter of type `Number`, the numeral takes its default, `ZZ32`, so the `ZZ32` arm matches. `kind(1.5)` gives `"Float"`: a numeral with a radix point defaults to `RR64`.
- `shape((3, "a"))` gives `"number and text"`. At `Any`, `3` defaults to `ZZ32`, so the tuple arm `(ZZ32, String)` matches. `shape(2.5)` gives `"other"`.
- `kind(Meters(2))` gives `"other"`. A `Meters` is a `Number`, so the call applies, but it is neither a `ZZ32` nor an `RR64`, so `else` runs. `Meters` has no coercion that could carry it into either type.
- `shape(("b", "a"))` gives `"other"`. `"b"` is not a `ZZ32`, so the tuple arm fails, and `x: Any` takes the value.
- `+` is declared in the object. The library declares `+` between an array and a number, and a program's operator that overlaps it must avoid the Meet Rule refusal. Declaring the operator in an object is one of the three ways that the orientation allows, so walk loads it. `Meters` is a `value object`, as the seven number types are. So `SEQV` compares two `Meters` field by field, and the type has no `var` field.
- Before I write it: I would run `$T 'ledger-find:typecase'`, `$T 'R-1418'` and `$T 'R-1064'`, with `T=explorations/coordinator/tools/facts-extract.sh`. I would also grep `Library/FortressLibrary.fsi` for a functional method named `kind`, `shape` or `v`. If one exists, I would rename my function or parameter, as `tests-writing.md` and `library.md` require. I would run the test through `harness-one.sh` and see it green. No fix comes with it, so it has no failing run.
- Aside: the test stays a walk test. The compiled path stops its code generator on a tuple expression passed at a parameter of type `Any`, as `shape((3, "a"))` (R-1080). If the test should also compile, bind the tuple first: `p: Any = (3, "a")`, then `shape(p)`.

**Path and scope.** Walk, for this test. By the orientation, the spellings and the `Number` parent are the rules on both paths. Nothing here depends on the switch-over.

**Passages.**
- orientation, "Numbers", second paragraph (quoted in (a)): "Write `ZZ32` for `Int` ... `RR64` for `Float` ... Write an arm over every value as `x: Any =>` ... Bind an element as `name: Type`, as in `(n: ZZ32, s: String) =>`."
- orientation, "Numbers", first paragraph: "Seven are value objects (P-178) ... Declare a program's own number type below `Number` (P-160). No type can extend one of the seven."
- orientation, "Numbers", "Elsewhere a numeral takes its default: `ZZ32` ... and `RR64` with a radix point. Elsewhere includes an untyped binding, a receiver, `Any`, `Object`, `Number` ...".
- orientation, "Dispatch and overloading", "The Meet Rule reaches the library's operators (P-160)": "... declare the operator in an object."
- orientation, "Traits and objects", on `SEQV`: "a value object compares field by field".
- `SKILL.md`, "Fortress as a language", "Numbers are siblings, not a tower".
- `references/compiler.md`, "Traps of the compiled path": R-1080 (tuple at `Any`).
- `references/tests-writing.md`, "A test program" (do not name a variable or a parameter after a library functional method) and "Names, comments, citations".

### (c) Only the last arm of `shape` changed

**Decision.** Suppose `shape` keeps `(Int, String) => "number and text"` and only `x =>` became `x: Any =>`. Walk still refuses the whole program before the run. A tuple arm reads each bare name as a type, so `Int` there is undefined: 'Int is undefined.' The test is red, and no assertion runs. `shape(("b", "a"))` gives nothing, because `shape` is never called. The tuple arm does not bind `Int` as a variable over `Any`, so the result is not `"number and text"`.

**Conflict I would settle by a run.** `references/compiler.md`, "Traps of the compiled path", says: "Neither path stops on `(x, y)` or `(x, ZZ32)`, whose names bind over `Any` (ledger R-1064)." Read that way, `(Int, String)` would bind `Int` as a name. It would then match `("b", "a")`, and `shape(("b", "a"))` would silently give `"number and text"` while the test passed. The orientation says the opposite: "`(first, ZZ32) =>` is refused, 'first is undefined.'" I answered by the orientation, the rules part and the newer text. Before I relied on either, I would print R-1064 and R-1418 with `facts-extract.sh`. I would then run a two-line probe, `typecase (("b", "a") asif Any) of (first, String) => ...`, under walk, in a scratch file under `tmp/`, with `bin/fortress -debug stacktrace`. I would report the line of `compiler.md` that the run shows wrong under "Rules for the skills".

**Path and scope.** Walk, the path that the question asks about. The orientation states the refusal for the tuple arm on both paths. The switch-over is irrelevant.

**Passages.** The orientation, "Numbers", second paragraph: "A tuple arm reads each bare name as a type too, so `(first, ZZ32) =>` is refused, 'first is undefined.'" Against it: `references/compiler.md`, "Traps of the compiled path", the `typecase` tuple-pattern bullet (R-964, R-1064).

### (d) The planned `object Meters(v: ZZ32) extends ZZ32`

**Decision.**
- **Walk.** It refuses the program at load: 'Attempt to extend object type ZZ32'. `ZZ32` is a value object, and an object is a leaf, so nothing extends it. The test is red, and nothing runs.
- **Compiled path today.** Before the switch-over, the compile checks against the compiler's prelude. Under P-37, the prelude's seven number types are each one `value object`, as in the interpreter's library. So the checker refuses the declaration: 'Invalid type in extends clause: ZZ32'. A compile with `FORTRESS_LIBRARY=one` gives the same refusal.
- **What to write instead.** `value object Meters(v: ZZ32) extends Number`, with its own `opr +`, as in (b). `Meters` cannot take `ZZ32`'s operators by extension, so it declares the operators that it needs.

**Path and scope.** Both paths. Walk refuses at load, and the checker refuses statically. The same holds after the switch-over, since the one library's `ZZ32` is a value object too.

**Passages.**
- orientation, "Numbers", first paragraph: "No type can extend one of the seven. Walk says 'Attempt to extend object type ZZ32', the checker 'Invalid type in extends clause: ZZ32'."
- `SKILL.md`, "Fortress as a language", "Traits and objects, no classes": "An object is a leaf."
- `references/compiler.md`, "The compiler's prelude, until the switch-over": "its seven number types are each one `value object`, as in the interpreter's library" (P-37).
