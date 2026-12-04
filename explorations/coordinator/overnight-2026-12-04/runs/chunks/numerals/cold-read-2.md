# Cold read 2: numerals chunk

Read: `clean.txt` (23 entries, all facts), with `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and these references for terms: `records.md`, `library.md`, `compiler.md` (numerals, fork, code generator), `interpreter.md` (numerals, dispatch cache), `tests-writing.md` (gated, `XXX`), `specification.md` (revision form, the build's grep). Not read: `revival-changes.md`, `sources.md`, the record, any report, git.

Two terms recur and are never defined in the chunk or the skill I could read:

- **"the four numbers"** of a numeral. I reconstructed them from F-397's example (`00.5` is `RadixPointNumeral[\3, 1, 10, 5\]`), F-407's `v / r^m` and `compiler.md`'s `NaturalNumeral[\1,10,7\]` for `7`: `n` is the count of digits as written, `m` the digits after the radix point, `r` the radix, `v` the integer that the digits spell, so the value is `v / r^m`. A natural numeral has only three of them (`n, r, v`), yet F-79, F-341, F-342, F-345, F-347 and F-407 all say "the four numbers" of either type.
- **"bounded number type"** (F-342, F-347, F-407). I read it as a number type with a finite range (`ZZ32`, `ZZ64`, `NN32`, `NN64`, `RR32`, `RR64`, perhaps the byte types), not `ZZ` or `QQ`. The skill does not define it.

Three entries disagree with the skill's own text (`compiler.md`, `interpreter.md`). A worker who holds both cannot tell which is current. These are listed under F-341 and F-380.

---

## F-348 "A compiled program initializes the class of every component that it uses before `run`"

- **Established:** Before the compiled program's `run`, the runtime makes a one-thread fork/join pool and runs one root task on it, then shuts the pool down. That task runs the JVM class initializer of the program's component class, then of each component that those classes name, followed transitively. The class loader finds the classes by the class names in each component's jar. The program's arguments are already set by then.
- **Conditions:** Only components whose declarations some class names are initialized. A component that is imported but never named is not found, and its initializer does not run. A top-level variable's initializer is not part of this. It runs lazily, at the variable's first use.
- **Consequence:** Numeral places (F-347) are filled inside a task, outside any transaction. A coercion's side effects, such as output, happen before the program's first output. A coercion body that would fork (two calls of program functions in one operator or argument list, `small(n) - small(m)`) runs those tasks in place, one after another. The startup cost is about 40 ms.
- **Evidence:** Code: `runtimeSystem/`, `MainWrapper.main`, `FortressExecutable.initializeInRootTask`, `InstantiatingClassloader.componentClasses`. Tests: `NumeralCoercionSpawnCompiled`, `NumeralCoercionSpawnImported`. One timing of two series of five runs each: 249–313 ms with, 214–263 ms without.
- **Could not resolve:**
  - The title says "every component that it uses", but the body excludes an imported component that no class names. Is such a component "used"? Unclear wording; the title overclaims.
  - Unclear wording: the entry does not say why being in a task matters. I guessed from `compiler.md` that generated code asks `BaseTask.inATransaction()` and needs a current task. The entry never says what fails without one.
  - "fork" has two meanings in one entry: a task fork in the body, and a decision fork in the pointer "The three forks that landed at a default". Unclear wording.
  - Unclear wording: the timing names no machine, and "on each code" is vague. I read it as the code with the initialization and the code without it.

## F-57 "In code generic over a number type `T`, only the getters `x.zero` and `x.one` and the witness `typecase` give a number of type `T` on both paths."

- **Established:** In a declaration generic over a number type `T`, three ways give a value of type `T` on both walk and the compiled path: `x.zero`, `x.one` (for some `x: T`), and the "witness typecase". A numeral cannot: `x + 1` with `T extends Integral[\T\]` runs under walk but the checker refuses it. The reason is that no coercion from a numeral into a type parameter can be declared; the checker refuses it as a cyclic hierarchy (F-47).
- **Conditions:** It was measured on an earlier library, before the numeral types of F-79. `x.zero` was established by reading the code, not by running it. Code that has no value `x: T` at hand is not addressed.
- **Consequence:** In generic numeric code, get `0` and `1` of `T` from a value's getters or from a witness `typecase`, never from a numeral.
- **Evidence:** Two notes (`distance-triage.md` 2.3; `evidence-B.md` 3.1, 4.1, 6.2). No test is named.
- **Could not resolve:**
  - "the witness `typecase`" is "a `typecase` over a function of type `() -> T`, with one clause for each number type (P-78)". I cannot see how a `typecase` whose selector is a function produces a `T`. Does each clause return a numeral at its own type? Missing language concept; P-78 is not in my context.
  - "The opening and the refusal of `x + 1` were measured": what is "the opening"? It might mean the entry's opening claim (the title), or something that is "opened". Unclear wording.
  - Unclear wording: the measurement predates F-79 and F-366, so the reader cannot tell whether the claim still holds today. The entry says when it was measured but not whether it was checked since.

## F-79 "In the interpreter's library, the numeral types are `NaturalNumeral[\n, r, v\]` and `RadixPointNumeral[\n, m, r, v\]`"

- **Established:** The library declares two numeral traits, generic over a numeral's numbers. Both lie below `Numeral`, which sits beside the number types under `Number`. In `Library/FortressLibrary.fsi` they lie under `AnyNaturalNumeral` and `AnyRadixPointNumeral`, which exclude each other. None declares a method, and no value of these types exists at run time. No `=` is declared between a numeral type and a number type. Each number type has a coercion from them, generic over the numbers. The five integer types (`ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`) and `QQ` take `NaturalNumeral` exactly. `QQ` takes `RadixPointNumeral` exactly. `RR64` and `RR32` take both, with one rounding through `simpleDoubleArith.numeralToDouble` / `numeralToFloat`.
- **Conditions:** Under walk, a numeral reaches these coercions only where its place fixes a type (F-341). No integer type converts from `RadixPointNumeral`.
- **Consequence:** A numeral is never compared or called as a numeral value. Code that needs a numeral at a type goes through that type's coercion.
- **Evidence:** Tests `NumeralTypesWalk.fss`, `NumeralOwnTypeWalk.fss`, `NumeralStaticDesignWalk.fss`. Builds P-174.
- **Could not resolve:**
  - "traits whose static parameters are the four numbers": `NaturalNumeral` has three. The entry never says what `n`, `m`, `r` and `v` are; I reconstructed them from F-397 and F-407 (header). Unclear wording.
  - "In the interpreter's library … In the one library (`Library/FortressLibrary.fsi`)": the skill says these are the same library. The entry reads as if it contrasts two libraries. Unclear wording.
  - Where `AnyNaturalNumeral` lies relative to `Numeral` is not said. "none declares a method" could cover the two numeral traits only, or all four. Unclear wording.

## F-342 "The compiled checker converts a numeral where nothing fixes a type into its default."

- **Established:** The compiled checker first types a numeral by its numeral type (`Types.INT_LITERAL`, `FLOAT_LITERAL`), under both libraries. The places that fix no type are: an untyped binding, `Any`, `Object`, `Number`, an unbounded type parameter, a receiver, a join, and a result with no declared return type. There an integer numeral becomes `ZZ32`, `ZZ64` or `ZZ` by its value, and a radix-point numeral becomes `RR64`. So a getter on a numeral is the default type's getter, and a folded quotient of numerals is a `QQ`: `(1/256).asRR64` is `QQ`'s. A type parameter fixed only by numerals takes the narrowest default that holds them all, and converting into the default counts as no coercion when ranking declarations. Several cases are static errors:
  - a numeral out of range, or rounding to an infinity, at a bounded number type, also as a tuple element at a tuple type and in a result position of `if`, `case`, `do` or `try`;
  - a numeral at a program's type that has no coercion from it;
  - a numeral type written anywhere but as a parameter's type.

  A `nat` or `int` parameter read as a value is `ZZ32`. A coercion's numbers are `ZZ` where nothing fixes a type and convert at a bounded number type (F-407).
- **Conditions:** A radix-point numeral that rounds to an infinity where nothing fixes a type is that infinity, with no error (R-980, contested). A `typecase` selector keeps its numeral type (R-963). Ties among declarations at a numeral are F-366's subject. The numbers rule has exceptions at a call and across components (F-407).
- **Consequence:** Expect `ZZ32` / `ZZ64` / `ZZ` / `RR64` at untyped places, with getters to match. An out-of-range numeral at a typed place is a compile error, not a wrap. Do not write `NaturalNumeral` as an `extends` type.
- **Evidence:** `KindEnv.getType`, `CoercionOracle.buildCoercion`. The tests listed: `LiteralDefaultCompiled`, `LiteralDefaultResultCompiled`, five `XXX` tests, `NatValueZZ32Compiled`, `NumeralStaticDesignCompiled`. Builds P-173, P-174, P-40.
- **Could not resolve:**
  - "Source of these two": which two? It could be the two preceding sentences (the `nat`/`int` value and the four numbers), or the whole entry's two halves. Unclear wording.
  - "bounded number type": not defined (see header). Missing concept, though it can be guessed.
  - "the narrowest default holding them all": does a mix of an integer and a radix-point numeral give `RR64`? Not said. Unclear wording.
  - Unclear wording: the entry holds several subjects (defaults, range errors, where numeral types may be written, `nat` values, coercion numbers), so its title covers only the first.

## F-118 "A numeral's value reaches the compiled code intact."

- **Established:** On the compiled path an integer numeral keeps its exact value. If no place types the numeral, the checker inserts the default type's own coercion (`defaultNumeral`). At a number type, a folded constant becomes that type's constant (F-340), and a numeral as written becomes its type's coercion, folded or made once (F-347). Only a numeral that the checker leaves uncoerced reaches the code generator's fallback (`ZZ32`/`ZZ64`/`ZZ` by bit length). Which numerals do that is unknown. So `4294967295` and `18446744073709551615` keep their values, as under walk (`ZZ64`, `ZZ`). An untyped binding of the second is a `ZZ`.
- **Conditions:** Gated for numerals at `ZZ`, `ZZ64`, `NN32` and `NN64` only. The fallback's use is not measured.
- **Consequence:** Large integer numerals do not wrap on the compiled path, so a worker need not guard them.
- **Evidence:** `compiler_tests/IntLiteralWrapRepairR2`; `Functionals.scala` `defaultNumeral`; `CodeGen.java` `forIntLiteralExpr`.
- **Could not resolve:** Unclear wording, minor: the title says "a numeral", but the entry and its gate cover integer numerals. I took radix-point numerals to be F-340's subject. Otherwise clear.

## F-122 "`round` on an `RR64` or an `RR32` sends an exact half to the even integer on both paths."

- **Established:** `round` on `RR64` and `RR32` uses half-to-even on both paths. NaN gives 0, and a value outside the `ZZ64` range saturates to `ZZ64`'s bounds. A numeral within half an ulp of a tie is rounded as its nearest double, not as the exact rational it denotes.
- **Conditions:** Ties are gated under walk for both types and on the compiled path for `RR64`. The compiled `RR32` ties were only seen in a probe. NaN and saturation are gated on neither path; they were observed and read in the code.
- **Consequence:** Rely on half-even ties. Do not rely on the NaN and saturation results without a test. Do not expect `round` of a numeral just past a tie to see the excess beyond double precision.
- **Evidence:** `tests/RoundHalfEvenRungR.fss`, `library_tests/RR64FunctionsRungF.fss`, `tests/RoundNearTieNumeral.fss` (the guard), `(long) Math.rint` in `RR32.Round` (`interpreter/glue/prim/RR32.java`), `simpleDoubleArith.doubleRound`.
- **Could not resolve:**
  - "by P-173's tie reading (P-172; …)": which position holds the reading, P-173 or P-172, and what role the other plays, is unclear. Unclear wording.
  - "compiled differential": I read it as a run comparing the compiled path against walk. Not defined in the skill; missing term.
  - Unclear wording: "read in the code" names walk's `RR32` glue and the helper "that walk's `RR64` binds". It does not say which code the compiled path runs for `round`, so the reader cannot tell whether the compiled path's NaN and saturation were read at all.
  - "half an ulp": an ulp of `RR64` or of the target type? Unclear wording, minor.

## F-123 "A compiled object with no `asString` of its own prints its bare type name, as walk does."

- **Established:** Printing an object that has no `asString` of its own gives its type name on both paths. Under the one library, `Object.asString` is `self.ilkName`. A value whose run-time Java class has its own `toString`, such as the compiled `RR32`, prints by that `toString`. A generic object prints with its static arguments: for `Cell(3)` both paths print `Cell[\ZZ32\]`, the numeral's default, and for a string argument both print `Cell[\String\]`.
- **Conditions:** Under the compiler's prelude, an object with a zero-argument member named `toString` overflows the stack when printed (R-321). `asDebugString` and `asExprString` still differ from walk's (R-363, R-1206).
- **Consequence:** Tests may assert the printed type name of an object without `asString`. Do not name a member `toString` in a program compiled against the prelude.
- **Evidence:** `compiler_tests/DefaultRenderRungS` (gate); `tests/LanguageTypeInstancesWalk`, `compiler_tests/LiteralDefaultCompiled`; `interpreter/glue/prim/ObjectPrims.java`.
- **Could not resolve:**
  - "ilk", `ilkName`: not in the skill. I take it to mean the run-time type and its name. Missing concept.
  - "bare type name": "bare" could mean without the component's name, or without static arguments. The next sentences show static arguments are printed. Unclear wording.
  - "For a string static argument": either a static argument that is a string type, or the static argument inferred from a string value. The parallel with `Cell(3)` suggests the second. Unclear wording.
  - "walk reading a string object at `String`": I guess walk takes a string's type as `String` rather than its run-time `FlatString`. Unclear wording.
  - Unclear wording: the entry holds three subjects (default rendering, `toString`, static-argument rendering).

## F-259 "An object or trait whose `extends` clause names `Any` alone is an `Object` on both paths."

- **Established:** The pre-disambiguation desugaring, which both paths run, rewrites `extends {Any}` to `extends {Object}`, as it rewrites an empty clause. It does not rewrite the declarations of `Any`, `Object` and `Index`. A clause naming only `Index` (with or without `Any`) gets `Object` added. An object expression declared so is an `Object` under walk; the compiled path cannot compile object expressions (R-375). Separately, `String`'s `||` over `Any` is defined:
  - `opr ||(a: Any, b: String)` is `("" || a) || b`;
  - `opr ||(a: String, b: Any)` is `a || cast[\Object\](b).asString`.

  So a tuple or `()` concatenates on the left of a string, while a function, or a tuple of seven or more elements, beside a string raises `CastError`. The team's `tests/extendAny.fss` runs.
- **Conditions:** The object-expression case holds under walk only. The `||` behaviour is tested under walk only (`ConcatAnyOnLeftWalk.fss`).
- **Consequence:** A type that extends only `Any` gets `Object`'s members, such as `asString`. Do not concatenate a function or a large tuple onto a string.
- **Evidence:** `PreDisambiguationDesugaringVisitor.java`; tests `ExtendsAnyIsObjectWalk.fss`, `ExtendsAnyIsObject.test`, `ConcatAnyOnLeftWalk.fss`, `extendAny.fss`.
- **Could not resolve:**
  - "`FlatString`'s api states its component's header, with no `opr ||(a:FlatString, self)`": I cannot tell what point this makes or why it matters to the `||` result. Unclear wording.
  - "a tuple of seven or more elements": why seven? A tuple of six or fewer apparently is an `Object` or has an `asString`; the entry does not say. Missing concept (tuple arity limit).
  - "beside one": beside a string, on either side? The left-hand rule also passes through `cast[\Object\]`, so either side seems to fail. Unclear wording.
  - Unclear wording: the `||` material is a different subject from the title, and its path (walk only, or both) is not stated.

## F-262 "A numeral's sign does not reach its type on either path."

- **Established:** An integer numeral's type, `NaturalNumeral[\n, r, v\]`, carries no sign, and the checker types every integer numeral so before converting it. So no overload on the type of a numeral exponent can tell `x^16` from `x^(-16)`. Both paths fold `prefix -` on a numeral before the checker, and fold `^` of numerals by an integer numeral, but leave an integer base at a negative exponent unfolded. Under walk `16` is a `ZZ32` value. A negated numeral at a program's own type is that type's prefix `-` applied to the coercion's result, on both paths.
- **Conditions:** "known by reading", not measured, for the overload claim.
- **Consequence:** Distinguish a negative exponent by its value at run time, not by overloading on the exponent's type.
- **Evidence:** Spec `lexical-structure.tex` "Numerals"; `Misc.scala`, `SIntLiteralExpr`; `IntegerLiteralFoldingVisitor.java` (`^` case); tests `NumeralStaticDesignWalk.fss`, `NegativeNumeralOwnType.test`.
- **Could not resolve:**
  - "fold `prefix -` on a numeral into a numeral node of negative value": if a numeral node can hold a negative value, what numeral type does the checker give `-16`, given that `NaturalNumeral`'s arguments hold no sign? F-339 instead says a fold result is "prefix minus on one" (a numeral). These read two ways: is a folded `-16` a negative numeral node, or a minus applied to `16`? Unclear wording, and the core of the claim depends on it.
  - "an integer base at a negative exponent": what about a radix-point base, `0.5^(-2)`? Unclear wording.

## F-329 "A `Char`'s `asExprString` writes one text on both paths, which the parser reads back at every code point."

- **Established:** Both paths produce a `Char`'s `asExprString` with the same native, `simpleChar.charToExprString`:
  - `'\"'` and `'\\'`;
  - the five escapes `\b \t \n \f \r`;
  - the hex code alone for the other control characters, U+201C, U+201D, U+2028, U+2029, the surrogates and every code point past U+FFFF;
  - printable ASCII as itself;
  - any other character as itself, a space and its code (`'é 00e9'`).

  The parser reads 4–6 hex digits in either letter case, so every output parses back to the same character.
- **Conditions:** A character past U+FFFF written as itself is F-420's subject.
- **Consequence:** A test may round-trip any `Char` through `asExprString` and the parser.
- **Evidence:** `parser/Literal.rats` `UnicodeHexChar`; tests `NativeHelperFamilyCharWalk`, `NativeHelperFamilyCharCompiled`, `CharExprStringReadBack`, `CharLiteralSupplementary`. P-163.
- **Could not resolve:** Unclear wording, minor: the single quote `'` itself is printable ASCII. Is it written `'''`, or escaped? Not said. Otherwise clear.

## F-339 "Both paths fold an expression of numerals alone exactly into a numeral before the checker."

- **Established:** The INTEGERLITERALFOLDING phase, after PRETYPECHECKDESUGAR on both paths, folds expressions made only of numerals into an exact result.
  - Folded exactly: `+`, `-`, `DOT`, `TIMES`, juxtaposition, `/` by a nonzero numeral, `^` by an integer numeral, prefix `-`, `|x|`, `MIN`, `MAX` and the comparisons.
  - Folded over integers only: `DIV`, `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE`, `MINMAX`.
  - Not folded: wrapping, saturating and bitwise operators, shifts, division by zero, a possible `-0.0`, and an integer base at a negative exponent.
  - Size limits: a power folds only when its exponent is at most 4096 in magnitude and the exponent times the base's bits is at most 65536. `CHOOSE` folds only when `min(k, n-k)` ≤ 4096 and `n` has at most 64 bits. `p.0 / d` folds only when both are exact doubles.
  - Result forms: an integer numeral, a decimal, a prefix minus on one, `n / d`, `p.0 / d`, or a boolean.
- **Conditions:** Only expressions of numerals alone. Under walk `2147483647 + 1` is 2147483648 and `0.1 + 0.2` is `0.3`.
- **Consequence:** A test meant to exercise fixed-width or floating arithmetic must type its operands, or the fold makes the result exact.
- **Evidence:** `PhaseOrder.java`; `IntegerLiteralFoldingVisitor`; tests `NumeralFoldWalk.fss`, `LiteralFoldCompiled.test`, `NumeralFoldJUTest`.
- **Could not resolve:**
  - "`p.0 / d`": a radix-point numerator over an integer, I guess (`1.0 / 3`). Its type downstream is not said: `n / d` is a `QQ` (F-342), but is `p.0 / d` an `RR64` or a `QQ`? Unclear wording.
  - "an integer base at a negative exponent is left": is a radix-point base at a negative exponent folded? And how does "`^` by an integer numeral" relate to a folded negative exponent? See F-262. Unclear wording.
  - Unclear wording, minor: the title says "into a numeral", but the results include booleans and quotients.

## F-340 "On the compiled path a folded constant at a typed place of `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `RR64` or `RR32` is that type's constant."

- **Established:** On the compiled path, the coercion desugarer types a folded constant (negatives included) at the place's type, and the code generator emits that type's `make` with the value. Floats come from `roundToDouble`/`roundToFloat`, which round once from the exact value, as the spec requires; walk also rounds once. A numeral as written there stays a call of the type's numeral coercion, and the code generator folds that coercion's body (F-347). So `x: RR64 = 0.9999999999999999` is below 1.0. A place whose value is not a JVM constant is filled before `run()`, so a coercion that raises stops the program before `run()`.
- **Conditions:** The seven listed types only (not `QQ`); compiled path.
- **Consequence:** Float numerals and folded float constants are correctly rounded once. A raising coercion fails at start-up, so its test sets `run_exits_nonzero` (from `compiler.md`).
- **Evidence:** `CoercionDesugarer.scala`; `CodeGen.java` `forIntLiteralExpr`, `forFloatLiteralExpr`; tests `FloatNumeralOneRounding.test`, `NumeralCoercionOnceCompiled.test`, `NumeralCoercionRaisesCompiled.test`, `NumeralFoldFloats.test`; spec `literals.tex`.
- **Could not resolve:** Unclear wording, minor: "for the first … for the second" took a reread to bind to "folded constant" and "numeral as written". `make` is not explained, but I can infer a factory method. Otherwise clear.

## F-341 "Walk's numeral is its default, carrying the numeral's four numbers, and converts from them where its place fixes a type."

- **Established:** Under walk a numeral evaluates to its default value: `ZZ32`, `ZZ64` or `ZZ` by size, or the nearest `RR64`, computed once per source site. The value carries the numeral's numbers.
  - **Typed places:** at a typed binding, an assignment, a field, a parameter, a declared return type, or "a coercion", walk runs the place type's numeral coercion. The numbers are bound as numbers that convert where they stand (F-407). The result is cached once per site and type. A folded constant at a library number type converts from its exact value instead, without running the coercion.
  - **Refused at run time:** a numeral out of range, rounding to an infinity at `RR32`/`RR64`, at a type with no coercion from it, or outside its coercion's `where` clause.
  - **Stored numerals:** a numeral stored untyped (`y = 0.1`) keeps only its default value, so a later typed place sees a plain `RR64`.
  - **Dispatch:** the numeral fits at its default, unless its own coercion reaches a strictly lower declaration, which then runs (F-366). Where nothing fits, only the coercions from the numeral's own type count. A type parameter takes the narrowest default of the numerals that fix it.
  - **Examples:** `q: QQ = 0.1` is exactly 1/10; `y: RR64 = 0.5` is `SEQV` a computed 0.5; `h = 0.5` is `true` for `h: QQ = 1/2`.
  - **Load checks:** walk refuses a numeral type written in `extends` or `comprises`, as a static argument, a return type, a variable's, field's or value parameter's type, a static parameter's bound, or a `typecase` arm's type.
- **Conditions:** Walk only. A stored numeral loses its numbers.
- **Consequence:** A typed place gets the exact conversion. Binding a numeral untyped first and converting later gives the `RR64` route (e.g. `0.1` as a double, not 1/10).
- **Evidence:** `interpreter/evaluator/values/Numerals.java`. The ten named walk tests, plus the load check's `NumeralType*Walk.fss`, including `NumeralTypeBoundWalk.fss` and `NumeralTypeTypecaseWalk.fss`. Builds P-173. Five report sections.
- **Could not resolve:**
  - **Conflict with the skill:** `interpreter.md` says that under walk "A numeral type written as a static parameter's bound or a `typecase` arm's type loads and runs … (ledger R-1135). The rules refuse it". This entry says walk refuses both at load, and names tests for each. One of the two is stale, and I cannot tell which.
  - "a declared return type and a coercion": what is "a coercion" as a place? It could be the body of a coercion declaration, or an explicit conversion. Unclear wording.
  - "a tie among those reads the numeral at its default": does it choose the declaration that fits the default, or retry dispatch with the default value? Unclear wording.
  - "one value per site" and "one result per site and type": I read these as caching, so a coercion with side effects runs once per site and type. That is not stated outright. Unclear wording.
  - Unclear wording: the entry carries at least four subjects (values, conversion, dispatch, load checks).

## F-343 "On both paths a string literal, or a concatenation by `||` of string and character literals, is one object for each text."

- **Established:** Equal literal texts give the identical object. Walk interns literal texts. The compiled path loads them with `ldc`, and `equality.sEquiv` compares the carried Java strings by `==`. A shared desugaring folds infix `||` of string literals, or of string and character literals when a string is among the first two operands, into one flat literal. `'a' || 'b'` is not folded and is refused on both paths, since no `||` on two characters is declared; that was a worker's choice. So `"ab" SEQV "ab"`, `f() SEQV f()` and `("foo" || "bar") SEQV "foobar"` are true. A string built at run time is a new object, except where Java returns the same string (a whole slice).
- **Conditions:** Literal texts only.
- **Consequence:** A test that needs a rope (`CatString`) or a distinct string object must join a literal with a variable.
- **Evidence:** `Evaluator.java` `forStringLiteralExpr`; `FString.java` `seqv`; `nativeHelpers/equalityRule.java`; `PreTypeCheckDesugaringVisitor.java`; tests `StringLiteralIdentityWalk.fss`, `StringLiteralIdentityCompiled.test`.
- **Could not resolve:** Unclear wording, minor: walk "compares two flat strings by the Java strings they carry". Reference or `equals`? It must be reference for the run-time-built claim to hold, but only the compiled half says `==`. Otherwise clear.

## F-347 "A place of a numeral as written, on the compiled path, is one value made before the program runs."

- **Established:** For each place where a numeral is written, the code generator folds the place type's numeral coercion. It folds over a subset of the language: constants, bound names, natives over built-in representations, and calls within that subset (`NumeralCoercionFold.java`).
  - If the fold ends in an `int`, `long`, `float` or `double`, the place is a JVM constant.
  - Otherwise the place is a static field `numeral$coercion$N`, filled once in the component class's static initializer. The filler calls the coercion's method (`coerce_T№natural` / `coerce_T№point`) with the numbers as `ZZ` values.
  - The method is compiled once, in the declaring component, and called from any component.
  - A program type's minus on a negative constant runs once, with the coercion.
  - Numbers typed at a bounded number type convert from `ZZ` (F-407).
- **Conditions:** A place whose type names a type parameter calls the method at every evaluation instead (R-957). Initialization happens in the root task (F-348).
- **Consequence:** A program coercion runs once per written place, at start-up, not per evaluation, except under a type parameter.
- **Evidence:** `NumeralCoercionFold.java`, `CodeGen.java`; tests `NumeralCoercionFoldJUTest`, `NumeralFoldIntegers`, `NumeralFoldFloats`, `NumeralAcrossComponent`, `NumeralMinusOnceCompiled`, `NumeralCoercionOnceCompiled`.
- **Could not resolve:** Unclear wording, minor: the title says "one value made before the program runs" without the type-parameter exception, which comes only later in the body. "fragment" means a sub-language; I inferred that. Otherwise clear.

## F-349 "Walk chooses among declarations applicable with coercion by specificity read through other applicable declarations, where none wins directly."

- **Established:** When several declarations apply only with coercion and none is directly most specific, walk now applies the spec's rule: it picks the declaration than which no other is more specific, judging specificity through intermediate declarations, wherever the relation has no cycle. Previously, I guess, this case gave 'Ambiguous coercion'. So with three declarations in a coercion chain, walk runs the head of the chain, as the compiled path does. A float numeral left of an `RR32` operand runs `RR32`'s operator. Walk's numeral-at-call rule (F-366) runs before this one.
- **Conditions:** Walk; only where the relation has no cycle. The three-declaration case was a probe, with no test.
- **Consequence:** Expect walk and compiled to agree on coercion chains, and `1.5 + r32` to run `RR32`'s `+` under walk.
- **Evidence:** `OverloadedFunction.java` `bestMatchWithCoercion` → `mostSpecificThroughOthers`; spec "Coercion Resolution"; test `tests/NumeralLeftOfRR32Walk`.
- **Could not resolve:**
  - "specificity read through other applicable declarations": I read it as the transitive closure of "more specific" over the applicable declarations. It could instead mean comparing two declarations via a third. Unclear wording.
  - "the head of the chain": which end of the chain is the head is only implied by "most specific". Unclear wording, minor.
  - `1.5 + r32` running `RR32`'s operator seems to conflict with F-366's last-resort rule: "Where each of two unordered declarations needs a coercion of some argument, the one at which the numeral's default needs none runs". `RR64`'s `+` needs a coercion of `r32`, and the numeral's default needs none there, so `RR64`'s `+` should run. Does that rule apply under walk, or count a numeral's own coercion as "a coercion of some argument"? I cannot tell what each path runs for `1.5 + r32`. Unclear wording across two entries.

## F-366 "On both paths a numeral at a call runs, in place of the declaration that fits it at its default, only one that its own coercion reaches and whose declared parameter types lie strictly below, by subtyping."

- **Established:** At a call, a numeral normally selects the declaration that fits its default type. It switches to another declaration only if its own numeral coercion reaches it and that declaration's parameter types are strict subtypes. Examples:
  - `k(5)` runs `k(x: NN32)` over `k(x: Any)`.
  - `u = 0` and `0 = u` are true, and `u =/= 0` false, for a zero `NN32`, `NN64` or `RR32`; `=/=` comes from `Equality[\T\]`.
  - `h = 0.5` is true for `h: QQ = 1/2`.
  - A `case` clause `0` matches a zero `NN32`.
  - A program type compares with a numeral by its own `=`.

  The ordering is subtyping, not the coercion chapter's relation. So `f(1.5)` with `f(RR32)` and `f(RR64)` runs `RR64`, and `x^2` for an `RR64` keeps the integer power. When two unordered declarations each need some coercion, the one where the numeral's default needs none runs, which is P-173's "default as last resort". So `1.0 s` for `s: ZZ32` checks at `RR64`'s juxtaposition. The checker does this work only where the fitting declaration has a numeral at a non-default parameter type, so `i + 1` costs nothing more.
- **Conditions:** Under the compiler's prelude, the checker refuses `u =/= 0` at `RR32` and `RR64` (R-1059) and `u = 0` at `RR32` (R-528). Under walk, a numeral beside an `Any`-typed value converts by that value's run-time type (R-1016). On both paths, a numeral at a bare type parameter's declaration does not move to a more specific one (R-1017). The subtyping order is a worker's choice that the curator let stand. P-46 does not word it.
- **Consequence:** A model line may compare any number type with a numeral, and write a float numeral beside an integer value.
- **Evidence:** `Functionals.scala` (`numeralAttempt`, `numeralTie`, `resolved`); `OverloadedFunction.java` (`bestMatchForNumerals`, `belowByNumerals`); six named tests.
- **Could not resolve:**
  - "A value's coercion is not ranked so.": does it mean a non-numeral argument's coercion is ranked by the coercion chapter's relation, or not ranked at all? Unclear wording.
  - "the declaration that fits it at its default": does "fits" require every other argument to fit without coercion? The answer decides F-349's `1.5 + r32` case (see there). Unclear wording.
  - The `1.0 s` example: by F-79 no integer type converts from `RadixPointNumeral`, so `ZZ32`'s juxtaposition cannot take `1.0`. Which second declaration makes the pair "unordered"? Not said. Unclear wording.
  - Unclear wording: the "So a model line may compare … on both paths" sentence ignores the compiler's-prelude refusals stated just before it. Presumably it means under the one library.

## F-380 "On the compiled path a numeral at the end of a block, a `case`, an atomic expression or a `try`, or in a tuple, converts where it stands."

- **Established:** On the compiled path, the checker converts such a numeral by the target type's own coercion, at the numeral itself rather than at the block's value, so the code generator can fold it.
  - **At a declared type** (return type, typed binding, parameter, "an `if`'s other branch"), this covers:
    - a numeral ending a block after a local declaration;
    - each numeral element of a tuple;
    - a numeral that is an `atomic`/`tryatomic` expression's value or stands in its result positions, converted inside the transaction.

    Out-of-range numerals there are static errors.
  - **At an untyped place:** these take the default type: a numeral ending a block after a local declaration or local function, the numeral elements of a tuple, numerals ending a `try` without `finally`, and the elements of numeral tuples from a `case`, `try` or atomic expression at an untyped tuple binding.
- **Conditions:** The code generator stops at `tryatomic` (R-353), so that case is checked only. A `try` with `finally` is typed `()` from the finally block (R-1156).
- **Consequence:** Numerals at these positions behave like numerals at a typed binding, with static range checks.
- **Evidence:** About fourteen compiled tests named; report sections in three rungs.
- **Could not resolve:**
  - **Conflict with the skill:** `compiler.md` says the checker refuses `x = try 4 catch e Exception => 5 end` at an untyped binding (R-1074). It also says the checker refuses `(a, b) = case k of 1 => (1, 2) else => (3, 4) end` (R-1075), and refuses "an atomic expression whose value is a numeral, as `atomic if c then 1 else 0 end`" at a typed place (R-1043). This entry says all three now convert or take the default. One is stale, and I cannot tell which.
  - "an `if`'s other branch" as a declared type: I read it as a branch whose type comes from the `if`'s other branch. It could also mean the `else` of an `if` at a declared type. Unclear wording.

## F-397 "A numeral with a radix point keeps its digits as written in the node that both paths read, so its digit count `n` counts its leading zeros."

- **Established:** A radix-point numeral's node keeps its text as written. Only apostrophes and U+202F are removed. `NumeralNumbers.of` counts `n` from that text for both the checker and walk, so `00.5` is `RadixPointNumeral[\3, 1, 10, 5\]`. The value, `m` and `v` ignore leading zeros. Messages quote the numeral as written. A folded `MIN`, `MAX` or `|x|` whose result is a written radix-point operand keeps that operand's text. A folded `+` takes its value's digits. This affects only messages, since no coercion reads a folded constant's numbers.
- **Conditions:** Radix-point numerals; the folded-constant rule is a worker's choice.
- **Consequence:** A coercion that reads `n` sees leading zeros.
- **Evidence:** `ExprFactory.makeFloatLiteralExpr`, `makeIntLiteralExpr`, `NumeralNumbers.of`; tests `RadixPointLeadingZerosWalk.fss`, `RadixPointLeadingZerosCompiled.test`. Builds P-174.
- **Could not resolve:** Unclear wording, minor: whether a natural numeral's `n` also counts leading zeros (`007`) is not said. "as `makeIntLiteralExpr` does" covers only the removal of apostrophes. Otherwise clear; this entry is the only place that shows what `n`, `m`, `r` and `v` are.

## F-402 "Both paths fold two natural numerals of one radix joined by `||` into one natural numeral."

- **Established:** `deadc_16 || 0de_16` becomes `deadc0de_16` before the checker, keeping both digit strings in order, leading zeros included. The spec's constant chapter says one may concatenate two natural numerals.
- **Conditions:** The two numerals must be natural and of the same radix. P-174 does not name this fold, and it leaves out the binary-words chapter's numeral coercion and `||`.
- **Consequence:** `||` between natural numerals is a compile-time digit concatenation, not a string or arithmetic operation.
- **Evidence:** `IntegerLiteralFoldingVisitor.java`; spec `constant.tex` "Static Expressions" and its revision box; tests `NumeralFoldWalk.fss`, `LiteralFoldCompiled.test`, `NumeralFoldJUTest`.
- **Could not resolve:**
  - "a planner's default": a planner is an agent role I do not know. I read this as "chosen without a curator decision". Missing concept (project role).
  - Unclear wording: what happens to two numerals of different radixes, or a natural `||` a radix-point numeral? Left unfolded, or refused?

## F-407 "A numeral coercion's four numbers convert where they stand, on both paths, a `ZZ` where nothing fixes a type."

- **Established:** Inside a numeral coercion's body, each of the numeral's numbers is a `ZZ` by default and converts where its place fixes a type.
  - **Walk** binds each as a static number whose default is `ZZ` and refuses a misfit when the place runs.
  - **The checker** types each number `ZZ`. At a call it keeps `ZZ` unless no declaration takes a `ZZ`, so `v / r^m` uses `ZZ`'s `^` and `/`, while `Byte(v)` converts. Where its place fixes a bounded number type, including a join's result position, it converts. For a coercion of the numeral's own component, it refuses at the numeral's place a number that does not fit.
  - **The code generator** converts from the `ZZ`.

  So `ZZ32`'s coercion body is `= v`, and a byte type's is `Byte(v)`.
- **Conditions:** On the compiled path, a misfit in another component's coercion is not refused statically (R-1131). A number at a call runs the declaration that takes a `ZZ` (R-1132).
- **Consequence:** Write a coercion body with the numbers as plain integers, converted by the target place. Expect range errors to point at the numeral.
- **Evidence:** `Numerals.java`; tests `NumeralCoercionBodyWalk.fss`, `NumeralCoercionNumberRangeWalk.fss`, `NumeralCoercionNumberAtCallWalk.fss`, `NumeralCoercionBodyCompiled`, `XXXNumeralCoercionNumberRangeCompiled.test`. Builds P-174 with P-173.
- **Could not resolve:**
  - Departure R-1132, "a number at a call runs the declaration that takes a `ZZ`", restates the checker's rule two sentences earlier ("reads the number as a `ZZ`, and converts it only where no declaration takes a `ZZ`"). So what departs? Perhaps walk would run a more specific declaration and the compiled path does not. Unclear wording; I cannot state the departure.
  - "static number": I take it to mean a value standing for a static parameter. Missing concept, minor.
  - "bounded number type": see header.

## F-272 "The coercion example of the specification's "Coercion Resolution" … declares the exclusions that the chapter's definitions need"

- **Established:** The spec's example uses its own traits `ZZ32`, `ZZ64` and `ZZ128`. The revival revised it to declare `ZZ32 excludes {ZZ64, ZZ128}` and `ZZ64 excludes {ZZ128}`. The chapter's definitions need these exclusions:
  - `T` rejects `U` when every type that coerces to `T` excludes `U`;
  - `T` is no less specific than `U` when `T` is a subtype of `U`, or when `T` excludes, coerces to and rejects `U`.

  So the choice of the more specific declaration depends on exclusions. A probe with renamed traits (`S32`, `S64`, `S128`) ran the revised example on both paths: `f(S32Of)` chose `f` on `S64` and gave 1.
- **Conditions:** No gated test runs the printed example. A gated walk test (`CoercionMostSpecificRungC.fss`) covers the same shape, with each trait excluding the other two.
- **Consequence:** When writing coercion hierarchies, declare exclusions, or the most-specific choice is undefined.
- **Evidence:** A probe; `tests/CoercionMostSpecificRungC.fss`; spec "Coercion Resolution".
- **Could not resolve:**
  - Unclear wording: is 1 the answer that the spec's example prints, so the probe agrees with the spec? Not said.
  - Unclear wording: why `f` on `S64` was chosen for an `S32` value. Are there only `f(S64)` and `f(S128)`? The declarations are not given.
  - "every type that coerces to `T`": does this include `T` itself? Missing concept (the chapter's definition).

## F-345 "The specification states the static numerals and the string literals in the revision form."

- **Established:** The spec now states the revival's numerals (P-174, P-176) and string literals (P-171), with Appendix I entries and revision boxes.
  - **The literals chapter** gives:
    - the compile-time-only numeral types under `Numeral`, whose numbers are naturals of any size;
    - the coercions generic over the numbers, each number converted where it stands, folded, one value per place;
    - conversion where a place fixes a type, and the default elsewhere;
    - a program type receiving a numeral, with its minus on the coercion's result;
    - other numeral-only expressions folded first, then converted from the folded value's type (`QQ` for `1/2`);
    - `where` clauses on the numbers refusing statically;
    - numeral types written only as parameter types.
  - **The constant chapter** gives the fold, converted from its exact value at a library type.
  - **The numbers chapter** gives the coercions, with no `=` between numeral and number types and no `asFloat` on a numeral type.
  - **The binary-words chapter's** numeral declarations are expressible but left out.
  - **Appendix I** has `revival-numerals`, `revival-numeral-numbers` and `revival-string-literals`. Their Effects list each implementation departure with its ledger row.
- **Conditions:** One spec build, not a gated test.
- **Consequence:** Cite these chapters and Appendix I entries for numeral behaviour. A change that departs must update an Effect.
- **Evidence:** `ant genSource`, `ant tex` succeeded with 0 by the grep of `specification.md` (I resolved "the skill's grep" there).
- **Could not resolve:**
  - The list "a program's type receiving a numeral as written, its minus on the coercion's result, any other expression of numerals alone, folded first, through its coercion from the folded value's type": I cannot tell where one item ends and the next begins. Does "through its coercion from the folded value's type" belong to "a program's type receiving" or to "any other expression"? Unclear wording.
  - "each converted where it stands, and folded, one value per place": "each" could mean each number or each coercion. Unclear wording.
  - Unclear wording, minor: "naturals of any size" fits the spec, while F-342 and F-407 say the implementations type the numbers `ZZ`. The entry does not say whether that is a departure.
