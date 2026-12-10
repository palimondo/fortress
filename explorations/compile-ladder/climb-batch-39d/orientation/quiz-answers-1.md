# Quiz answers, reader 1

Cases: 15. Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, its area parts under `references/` (not `revival-changes.md`, not `sources.md`), and `explorations/compile-ladder/climb-batch-39d/orientation/orientation.md`.

## 15. Porting `kind`, `shape` and `Meters`

### (a) The test as written, before `Meters`

**Decision.** Walk refuses the program before `run()`, so no assertion runs. The phase that binds names (phase 2) fails on the team's type names. `Int` and `Float` name no type in revived Fortress, and an arm at such a name gets 'Int is undefined.' and 'Float is undefined.' The last arm of `shape`, `x =>`, reads `x` as a type, so it is refused too (most likely 'x is undefined.'; the orientation says only that it is refused). A static error of a phase before the run counts as a refusal at load. The test is a plain `.fss` in `tests/` with no `.test` file, so the harness reports it red.

The tuple arm `(Int, String)` may give no error of its own. `compiler.md` says that a tuple pattern of bare names binds each name over `Any` (see (c)). Either way, the arms of `kind` and `x =>` stop the load.

**Path and scope.** Walk. The four names (`Int`, `Float`, bare `x =>`) are refused on the compiled path too: the orientation's rule names no path. That holds before and after the switch-over.

**Passages.**
- Orientation, "Numbers": "The team's `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` do not exist. Each is undefined: 'Float is undefined.' Write `ZZ32` for `Int`, ... `RR64` for `Float` ... A `typecase` arm at a name that names no type gets the same message. Write an arm over every value as `x: Any =>`: the team's `x =>` reads `x` as a type and is refused."
- `SKILL.md`, "The phases", step 2 (bind each name).
- `tests-writing.md`, "Where a test goes, and how it passes": a static error of a phase before the run counts as a refusal at load. A plain test without a `.test` file is green only if it throws no exception.

### (b) The port

**Decision.** Respell each type name. Give each binder of the tuple arm a type, so that the arm tests the element types. Declare `Meters` below `Number` with its own `+` in the object. Keep the four ported assertions with the values that they check. Add assertions for `Meters` and for a pair that must not match.

    component TypecaseNumberKinds
    export Executable

    (* typecase over number types and pairs, and a program's own number type below Number *)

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
        assert(shape((3, "a")), "number and text", "shape of a ZZ32 and String pair")
        assert(shape(2.5), "other", "shape of a number")
        assert(kind(Meters(2)), "other", "kind of a Meters")
        assert(shape(("b", "a")), "other", "shape of a String pair")
        assert((Meters(2) + Meters(3)).v, 5, "sum of two lengths")
    end

    end

Notes on the choices:
- I kept the labels "Int" and "Float" so the four ported assertions check the values they checked before. Relabelling them "ZZ32" and "RR64" would also work, but then the assertions change.
- `else =>` can stay. The orientation flags only bare names that name no type.
- `3` and `1.5` at the parameter type `Number` take their defaults, `ZZ32` and `RR64`, so they reach the `ZZ32` and `RR64` arms. The same holds for `3` inside a tuple passed at `Any`, and for `2.5` at `Any`.
- `Meters` cannot extend `ZZ32` (see (d)). It goes below `Number`, which declares nothing (P-165). So it gets no operators from `Number` and declares its own `+`.
- The `+` is declared in an object. That is one of the three ways that pass the Meet Rule against the library's `+` between an array and a number. A `Meters` cannot also be a `HasRank`, because an object is a leaf.
- I made it a `value object`, as the library's number types and the `Byte` example are. It has no `var` field.
- The `.v` assertion compares a `ZZ32`, so it does not rely on `=` over `Meters`. Under walk, `assert` falls back to `SEQV` for a type without a library `=`.

**Results under walk.**
- `kind(Meters(2))` gives "other": a `Meters` is neither a `ZZ32` nor an `RR64`, so the `else` arm runs.
- `shape(("b", "a"))` gives "other" with the typed binders `(n: ZZ32, s: String)`: "b" is not a `ZZ32`, so the `x: Any` arm runs.
- With a tuple arm of bare names, as `(ZZ32, String) =>`, the names would bind over `Any` (see (c)), and `shape(("b", "a"))` would give "number and text". That is why the arm gets typed binders and the new assertion on `("b", "a")` is there.

**What I would look up first.**
- Run `explorations/coordinator/tools/facts-extract.sh 'R-1064'` and `'ledger-find:typecase tuple'`. They confirm that a bare name in a tuple pattern binds over `Any` even when it names a type (`ZZ32`, `Int`), and that fully typed binders are the supported form.
- Before I write the test, run it through `harness-one.sh` to see it pass, since the port comes with no fix. If the disambiguator refused `Meters`, `kind` or `shape` ("Type name may refer to ..." or "Variable ... is already declared"), I would rename them.

**Path and scope.**
- The test is walk only: `tests/` is the interpreter's folder.
- On the compiled path the same program would need two changes:
  - bind each tuple before the call, as `p: Any = (3, "a")`, because a tuple expression at a parameter of type `Any` stops the code generator (R-1080);
  - against the prelude, `else`, `Number` and the two-value `assert` at `String` would need checking.
- The rules used hold on both paths before and after the switch-over.

**Passages.**
- Orientation, "Numbers":
  - "Declare a program's own number type below `Number` (P-160). No type can extend one of the seven."
  - "Elsewhere includes ... `Any`, `Object`, `Number` ..." (numeral defaults).
  - "`Number` declares nothing (P-165)."
- Orientation, "Dispatch and overloading", Meet Rule (P-160): "declare the trait `excludes { Number }`; if the trait extends `Number`, declare it `excludes { HasRank }` ...; declare the operator in an object."
- `compiler.md`, "Traps of the compiled path":
  - "A `typecase` tuple pattern that mixes an untyped and a typed binder ... stops ... Neither path stops on `(x, y)` or `(x, ZZ32)`, whose names bind over `Any` (ledger R-1064). Give each binder a type."
  - "A tuple expression as the argument of a parameter of type `Any` stops the code generator" (R-1080).
- `tests-writing.md`:
  - "A test program" (form; `assert` and `SEQV`);
  - "Names, comments, citations" ("respell the line and keep the value that it checks. Keep every assertion").
- `library.md`, "The curator's decisions on the library": the `value object Byte(b: ZZ32)` example of a program's own number type.

### (c) Only the last arm of `shape` changed

**Decision.** Assume `kind` and `Meters` are fixed as in (b), and the tuple arm stays `(Int, String) =>`. Walk then loads the program without 'Int is undefined.'. The tuple pattern of bare names reads `Int` and `String` as binders over `Any`, not as types. So the arm matches every pair:
- `shape((3, "a"))` gives "number and text";
- `shape(2.5)` gives "other";
- `shape(("b", "a"))` also gives "number and text".

The four ported assertions all pass, so without the added assertion the test would be green for the wrong reason. With the assertion of (b), `shape(("b", "a"))` is "other", that assertion fails, and the harness reports the test red.

This rests on `compiler.md`'s sentence on R-1064, which I read as covering a type name inside a tuple pattern (`(x, ZZ32)`: "whose names bind over `Any`"). I would confirm it with `facts-extract.sh 'R-1064'` and a run of the program under walk before relying on it.

If the row said instead that a type name in a tuple pattern stays a type, walk would refuse the load with 'Int is undefined.', and `shape(("b", "a"))` would give nothing, since no code runs.

**Path and scope.** Walk. The R-1064 sentence says that neither path stops on such a pattern, so the compiled path would also bind the names over `Any`. This holds before and after the switch-over until R-1064 is fixed.

**Passages.**
- `compiler.md`, "Traps of the compiled path", the R-1064 bullet.
- Orientation, "Numbers", the typecase sentence: it covers an arm at a bare name, not a tuple pattern.

### (d) The planned `object Meters(v: ZZ32) extends ZZ32`

**Decision.** Do not write it. `ZZ32` is one of the seven number types, and each is a value object. No type can extend an object.
- **Walk** refuses the whole program at load: 'Attempt to extend object type ZZ32'. The test is red, and no assertion runs.
- **Compiled path today** (against the compiler's prelude, whose seven number types are each one `value object`): the checker refuses it with 'Invalid type in extends clause: ZZ32'. It gives the same refusal with `FORTRESS_LIBRARY=one`. So the compile stops.

Because no type can extend `ZZ32`, `Meters` cannot take `ZZ32`'s operators that way. Declare it below `Number` with its own `+`, as in (b).

**Path and scope.** Both paths, before and after the switch-over. The prelude follows the interpreter's library here (P-37).

**Passages.**
- Orientation, "Numbers": "Seven are value objects (P-178) ... Declare a program's own number type below `Number` (P-160). No type can extend one of the seven. Walk says 'Attempt to extend object type ZZ32', the checker 'Invalid type in extends clause: ZZ32'."
- `compiler.md`, "The compiler's prelude, until the switch-over": "its seven number types are each one `value object`, as in the interpreter's library" (P-37).
- `SKILL.md`, "Fortress as a language": "An object is a leaf."
