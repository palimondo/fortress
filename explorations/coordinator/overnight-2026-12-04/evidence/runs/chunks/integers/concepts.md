<!-- The re-sort's chunk "integers": the terms that its entries use and a reader may lack, each with the entries that use it and where a worker should find it defined. -->

# Concepts for the chunk "integers"

- **switch-over**: the step at which the compiled path stops checking against the compiler's prelude and checks against the one library, and the prelude goes. Used by F-326, F-331 and the rows R-908, R-441, R-453, R-523. Define it in the `fortress-repo` core, beside "compiled path".
- **compiler's prelude**: `Library/CompilerLibrary.fss` and `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss`, the library that the compiled path checks against until the switch-over. Used by F-124, F-126, F-130, F-132, F-138, F-139, F-263, F-305, F-313, F-326, F-331, F-388, F-403, F-411. Define it in the `fortress-repo` core, beside "one library".
- **glue classes**: walk's Java classes under `interpreter/glue/prim/` that hold a built-in type's native values and operations. Used by F-305, F-313, F-379. Define it in the interpreter area part (`references/interpreter.md`).
- **argument transfer**: the conversion that the natives' rewrite (`compiler/BuiltinPrimitiveRewriter.java`) puts between a declared Fortress type and the Java type of a helper's parameter or result, as for `NN32`, `NN64` and `Char`. Used by F-305, F-313. Define it in the compiler area part (`references/compiler.md`).
- **payload class**: the abstract class `compiler/runtimeValues/F<T>` that holds a number's JVM value, which the class of each number type's value object extends. Used by F-388. Define it in the compiler area part.
- **the gate's suite list**: `compile-ladder/gate/suite-compiled.tsv`, the walk tests that the gate also runs compiled, each with its library. Used by F-403, F-411. Define it in the gate part (`references/gate.md`).
- **low-bits names**: the conversions `narrow`, `widen`, `signed`, `unsigned` and `big`, which keep the bits and raise nothing. Used by F-132, F-331. F-331 defines it; the library part (`references/library.md`) can name it with the getters.
- **rung**: one step of a climb batch, with its own report under `compile-ladder/rung-*/`. Used by F-403 and F-411 ("the rung's choice") and by the report paths of every entry. Define it in the short orientation that replaces the revival part.

- **a row with several faces**: a ledger row that lists several parts of one gap, such as R-442, which lists the conversions and operations that the prelude lacks; F-124 cites it for shifts, F-138 for `NN32` into `ZZ64`. Used by F-124, F-138. Define it in `references/records.md`, where the row is described.
- **the tuple coercion**: the coercion of a tuple element by element, with its rules for varargs and keyword elements (`basic/conversions-coercions.tex`). Used by F-128. Define it in the short orientation, with the coercion rules.
- **`MINMAX`, `MAXNUM`, `MINNUM`**: the order operators beside `MIN` and `MAX`; `MINMAX` answers the pair. Used by F-138. Define them in `references/library.md`, with the order operators.
- **`AnyIntegral`**: the trait that lists the five integer types. Used by F-324. Define it in `references/library.md`, with the number types.
- **`===` and `≣`**: other spellings of `SEQV`. Used by F-326. Define them in the `fortress-repo` core, "Fortress as a language", or in `references/library.md`.
- **stamped instances, the RTTI and its `className()`, `LibraryNames`'s two sets**: the compiled run time's names for a value's type, beside the payload class. Used by F-388. Define them in `references/compiler.md`, "The compiled runtime".

Added by the judge, from the second cold read:

- **a guard test**: a test that asserts the same values through the library's operator, beside the tests that call a helper directly (`rung-natives-choose/REPORT.md`, section 2: "The guard `tests/ChooseZZ32Walk.fss`: the same checks on the library's operator"). Used by F-305. Define it in `references/tests-writing.md`.
- **the list literal `<|1, 2, 3|>`**: a `List` written element by element. Used by F-131's sentence kept for chunk inference. Define it in the `fortress-repo` core, "Fortress as a language", or `references/library.md`.
- **the Subtype Rule**: the words of F-379's sentence kept for chunk overloading, for the rule that the skill calls the Return Type Rule (`references/interpreter.md` files R-697 under it). The receiver's chunk writes it with the skill's name.

## For the skill writer

- `.claude/skills/fortress-repo/references/library.md:23`: "`ZZ64` converts into `RR64` only explicitly, by `asFloat`." False by F-324: the one library declares no `asFloat`; write `x.asRR64`.
- `.claude/skills/fortress-repo/references/revival-changes.md:112`: "The one library departs: each declares `asFloat(self): RR64` instead, so write `asFloat(x)` (F-324)", and "To compare values across types at known types, write asFloat(x) = y". False by F-324: each number type declares the getter `asRR64`, and no type declares `asFloat`.

One tool file is stale: `explorations/coordinator/tools/orientation/regression/key.md:661`, "The compiled run of `≡` on two booleans is in no gated test", since the gate's suite list runs `tests/BooleanEquivalenceWalk.fss` under the one library (F-403).
