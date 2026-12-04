# Cold read: numerals chunk (23 entries, all facts)

Read with `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` and the references `compiler.md`, `interpreter.md`, `library.md`, `records.md`, `specification.md`, `tests-writing.md` (grep only). Nothing else read. Positions (P-…) and ledger rows (R-…) could not be printed, so a citation of one is understood only as far as the entry restates it.

## Terms used across the chunk

- **The four numbers.** Never defined in any entry. From F-397's example (`00.5` is `RadixPointNumeral[\3, 1, 10, 5\]`) and `compiler.md` (`NaturalNumeral[\1,10,7\]` for `7`) I infer: `n` = digit count as written, `m` = digits after the radix point, `r` = radix, `v` = the digits read as one integer. A `NaturalNumeral` has three of them, yet F-79, F-341, F-342, F-347 and F-407 say "the four numbers" or "a numeral coercion's four numbers" for both kinds. Unclear wording (and a concept the skill does not define).
- **"Converts where it stands"** (F-341, F-380, F-407, F-345). Read as: converts at its own position, to the type that its own place fixes, before any join or surrounding expression. Understood, but only by piecing entries together.
- **"Place", "a place fixes a type"**. Read as: the syntactic position of a numeral and the type that the context there declares (typed binding, parameter, return type…). Clear enough with the lists in F-341 and F-342.
- **"Folded constant" versus "numeral as written"** (F-340, F-341, F-347, F-397). Read as: the result of the fold phase on an expression of numerals (F-339) versus a single numeral left as written. No entry says whether a lone numeral counts as a folded constant; the distinction matters (a folded constant converts from its exact value outside the coercion, a numeral as written runs the coercion).

## Conflicts between the chunk and the skill

A worker who has only the skill meets these; one side of each must be stale.

1. **F-341 vs `interpreter.md`** ("Walk departs from the rules…", R-1135): the skill says a numeral type as a static parameter's bound or a `typecase` arm's type "loads and runs" under walk; F-341 says walk refuses both at load (tests `NumeralTypeBoundWalk.fss`, `NumeralTypeTypecaseWalk.fss`).
2. **F-380 vs `compiler.md`** ("Numerals and sizes depart…"): the skill says the checker refuses an untyped binding to a `try` ending in numerals (R-1074) and a tuple binding to a `case`/`try` with numeral-tuple branches (R-1075), and refuses an atomic expression whose value is a numeral at a typed place, with `atomic 1` failing verification (R-1043). F-380 says all of these now convert (untyped: default; typed: inside the transaction).
3. **F-342 vs `compiler.md`** (R-980): the skill says a radix-point numeral at a place that fixes no type, rounding to infinity at `RR64`, gives `Infinity`. F-342's "A numeral outside a bounded number type's range, or rounding to an infinity, is a static error" can be read as covering that case too (see F-342).

## Entries

### F-348 "A compiled program initializes the class of every component that it uses before `run`…"
- **Established:** Before `run()`, a compiled program runs the static initializers of its component's class and, transitively, of every component whose declarations its classes name. This happens inside a root task on a fork/join pool of one thread, after the program's arguments are set.
- **Conditions:** Only components whose declarations some class names. An imported component that no class names is not initialized this way (when it is initialized instead is not said). A top-level variable's initializer is not part of it and runs at the variable's first use.
- **Consequence:** A numeral's place (the static field of F-347) is filled inside a task, outside any transaction. A coercion's side effects, such as printing, come before the program's first output. A coercion body that puts two calls of the program's own functions into one operator or argument list forks, but those tasks run in place, one after another. Start-up costs about 40 ms more.
- **Evidence:** Source in `runtimeSystem/` (`MainWrapper.main`, `FortressExecutable.initializeInRootTask`, `InstantiatingClassloader.componentClasses`). Tests `NumeralCoercionSpawnCompiled`, `NumeralCoercionSpawnImported`. One timing: 249–313 ms with it, 214–263 ms without.
- **Could not resolve:**
  - "every component that it uses" (title): "uses" can be read as "imports". The body narrows it to "named by its classes". Unclear wording, resolved by the body.
  - "root task": not defined in the skill. I read it as the top-level task of the run. Concept I lack, but inferable.
  - "five runs twice each": either five runs of each of two configurations, or five programs run twice. Unclear wording. No machine is named for the timing, though `records.md` asks for one.
  - "is not initialized so": says what does not happen, but not what happens instead (lazily on first use?). Unclear wording.

### F-57 "In generic code only the getters `x.zero` and `x.one` and the witness `typecase` give a `T` on both paths."
- **Established:** In code generic over `T` (for example `T extends Integral[\T\]`), the only ways to obtain a constant of type `T` that work on both paths are `x.zero`, `x.one` and the witness `typecase`. `x + 1` runs under walk but fails the checker. A coercion from a numeral into `T` cannot be declared, because it is refused as a cyclic hierarchy.
- **Conditions:** Measured on an earlier library, before F-79's numeral types. `x.zero` is known by reading only. Whether this still holds under the present numeral rules (F-342, F-366) is not said.
- **Consequence:** Write `x.zero`/`x.one` or the witness `typecase` for a constant in generic numeric code that must compile. Do not write a numeral at `T`.
- **Evidence:** Probe notes (`distance-triage.md` 2.3; `evidence-B.md` 3.1, 4.1, 6.2). No test is named.
- **Could not resolve:**
  - "give a `T`": give a `T` from what? I read it as a constant of type `T`. Unclear wording.
  - "witness `typecase`… a `typecase` over a function of type `() -> T`, with one clause for each number type (P-78)": I cannot picture how a `typecase` over a function yields a `T`. Concept I lack; it is defined only by P-78, which I cannot read.
  - "refused as a cyclic hierarchy": by which phase, and why a coercion makes a cycle, is not said. Concept I lack.
  - "Both claims were measured…; `x.zero` by reading, not measured": which two claims are meant, and whether the fact is still current. Unclear wording, and the staleness leaves the fact's status open.

### F-79 "In the interpreter's library, the numeral types are `NaturalNumeral[\n, r, v\]` and `RadixPointNumeral[\n, m, r, v\]`…"
- **Established:** `Library/FortressLibrary.fsi` declares two traits, `NaturalNumeral` (below `AnyNaturalNumeral`) and `RadixPointNumeral` (below `AnyRadixPointNumeral`). These two parents exclude each other and lie below `Numeral`, which sits beside the number types under `Number`. The traits declare no methods, have no values at run time, and have no `=` pair with any number type. The coercions:
  - The five integer types (I infer `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`) and `QQ` convert exactly from `NaturalNumeral`.
  - `QQ` converts exactly from `RadixPointNumeral`.
  - `RR64` and `RR32` convert from both with one rounding, through `simpleDoubleArith.numeralToDouble`/`numeralToFloat`.
- **Conditions:** The one library. Under walk these coercions are reached only where the numeral's place fixes a type (F-341).
- **Consequence:** A numeral reaches a number type only through these generic coercions. The numeral types cannot be used as values.
- **Evidence:** Tests `NumeralTypesWalk.fss`, `NumeralOwnTypeWalk.fss`, `NumeralStaticDesignWalk.fss`.
- **Could not resolve:**
  - "the four numbers" for both traits, though `NaturalNumeral` has three, and `m` is never defined. Unclear wording, and a concept the entry does not give.
  - "no `=` pair ties them to a number type": what an "`=` pair" is (two `=` declarations, numeral-number and number-numeral?). Unclear wording. The same phrase appears in F-345.
  - "It builds P-174's numeral types": P-174 not readable. The entry's own content suffices.

### F-342 "The compiled checker converts a numeral where nothing fixes a type into its default."
- **Established:**
  - The checker types each numeral by its numeral type, under both libraries.
  - Where nothing fixes a type, the numeral becomes its default: a `ZZ32`, a `ZZ64` or `ZZ` if its value needs it, or an `RR64` if it has a radix point. The places listed are an untyped binding, `Any`, `Object`, `Number`, an unbounded type parameter, a receiver, a join, and a result with no declared return type.
  - A getter on a numeral is its default type's getter: `(2.5).asRR64` is `RR64`'s, and `(1/256).asRR64` is `QQ`'s.
  - A type parameter fixed only by numerals takes the narrowest default that holds them all, and that conversion ranks as no coercion.
  - An out-of-range or infinity-rounding numeral at a bounded number type is a static error, also inside tuples and in result positions of `if`/`case`/`do`/`try`. A program's own type that has no coercion from the numeral refuses it.
  - The numeral types may be written only as parameter types.
  - A `nat`/`int` parameter read as a value is a `ZZ32`.
  - A `typecase` selector keeps its numeral type (R-963).
- **Conditions:** Compiled checker, both libraries. The four numbers depart at a call and across components (F-407).
- **Consequence:** Expect the defaults above at untyped places. Write a numeral type only as a parameter type. Expect static range errors at typed places. Bind a numeral to a variable before a `typecase`.
- **Evidence:** `KindEnv.scala` `getType`, `CoercionOracle.buildCoercion`. Tests `LiteralDefaultCompiled`, `LiteralDefaultResultCompiled`, the `XXX…` refusal tests, `NatValueZZ32Compiled`, `NumeralStaticDesignCompiled`.
- **Could not resolve:**
  - "Where no place's type has a coercion from the numeral's type (an untyped binding, `Any`, …)" vs later "a program's type with no coercion from the numeral's type refuses a numeral". The general condition covers both, so it can be read two ways: the parenthetical list is what decides default versus refusal. Unclear wording.
  - The default of a folded quotient (`1/256` → `QQ`) appears only in the example, not in the list of defaults. Unclear wording.
  - "the narrowest default holding them all": what this is when integer and radix-point numerals mix. Unclear wording.
  - "ranks as no coercion": I read it as "counts as an exact fit for overload ranking". Unclear wording.
  - "A numeral outside a bounded number type's range, or rounding to an infinity, is a static error": does "rounding to an infinity" need a bounded or typed place? The skill (R-980) says an untyped radix numeral gives `Infinity`. Two readings. See conflict 3.
  - "One of a numeral coercion's four numbers is a `ZZ`": literally "one of them". I read it as "each". Unclear wording.
  - "P-40's size value", "P-173's checker": positions not readable. The entry restates enough.
  - The entry holds several subjects: defaults, range errors, writable places, `nat` values and the `typecase` selector.

### F-118 "A numeral's value reaches the compiled code intact."
- **Established:**
  - On the compiled path a numeral keeps its value, with no wrap. An untyped numeral reaches its default through the checker-inserted coercion (`defaultNumeral`).
  - A numeral that the checker leaves without a coercion falls back in the code generator to `ZZ32`, `ZZ64` or `ZZ` by bit length. Which numerals do so is not measured.
  - Folded constants follow F-340, and numerals as written follow F-347.
  - `4294967295` and `18446744073709551615` keep their values. An untyped binding of the second is a `ZZ`.
- **Conditions:** Gated only for numerals at `ZZ`, `ZZ64`, `NN32` and `NN64` places.
- **Consequence:** A worker can rely on large integer numerals not wrapping at those types. The fallback path is unmeasured.
- **Evidence:** `Functionals.scala` `defaultNumeral`, `CodeGen.java` `forIntLiteralExpr`. Test `IntLiteralWrapRepairR2`.
- **Could not resolve:**
  - "So on the compiled path `4294967295` and `18446744073709551615` keep their values, as under walk, where they are a `ZZ64` and a `ZZ`": at which places on the compiled path? "where they are" can be read as "at an untyped place under walk" or "always under walk". Unclear wording.
  - "intact": I read it as "without wrap or truncation". Clear enough.

### F-122 "`round` on an `RR64` or an `RR32` sends an exact half to the even integer on both paths."
- **Established:**
  - `round` rounds an exact half to even.
  - NaN gives 0, and a value beyond the `ZZ64` range saturates to the `ZZ64` bounds.
  - A numeral within half an ulp of a tie is first rounded to its nearest double, then rounded as that double, not as the exact rational.
- **Conditions:** Both paths. The gates are uneven:
  - Ties: gated under walk, and on the compiled path for `RR64` only. Compiled `RR32` ties were seen only in a probe.
  - NaN and saturation: gated on neither path.
- **Consequence:** Rely on half-even ties. Do not write a test that relies on NaN or saturation as if it were gated. A near-tie numeral rounds as its double.
- **Evidence:** Tests `RoundHalfEvenRungR.fss`, `RR64FunctionsRungF.fss` and `RoundNearTieNumeral.fss`. Code `(long) Math.rint` in `RR32.Round` and `simpleDoubleArith.doubleRound`.
- **Could not resolve:**
  - "by P-173's tie reading (P-172; …)": what "tie reading" is, and why two positions are cited. Concept held only in positions.
  - The result type of `round` is implied (`ZZ64`) but not stated. Unclear wording.
  - The code cited for NaN and saturation (`interpreter/glue/prim/RR32.java`, and the helper "that walk's `RR64` binds") is walk's. Whether the compiled path runs the same code is not said. Unclear wording.

### F-123 "A value's printed form and its type name agree on both paths…"
- **Established:**
  - A compiled object with no `asString` of its own prints its bare type name, as under walk. A value whose Java class declares `toString` (the compiled `RR32`) prints by that.
  - The one library's `Object.asString` is `self.ilkName`, and walk's ilk names types by their own names, also inside static arguments, tuples and arrows.
  - Through the compiler's prelude's `Object`, an object with a zero-argument `toString` member overflows the stack when printed (R-321).
  - `asDebugString`/`asExprString` differ from walk's (R-363, R-1206).
  - A string static argument gives `Cell[\String\]` and a numeral argument its default (`Cell(3)` is `Cell[\ZZ32\]`), on both paths.
- **Conditions:** Gated by `DefaultRenderRungS`.
- **Consequence:** A test may assert the printed type name of an object without `asString`. Do not name a member `toString` under the prelude. Do not rely on `asDebugString`/`asExprString` matching walk.
- **Evidence:** `ObjectPrims.java`. Tests `LanguageTypeInstancesWalk`, `LiteralDefaultCompiled`, `DefaultRenderRungS`.
- **Could not resolve:**
  - "ilk", "`ilkName`": not in the skill. I read it as a value's run-time type. Concept I lack.
  - "bare type name": without the component qualifier, or without static arguments? The next sentence says static arguments are printed, so probably the former. Two readings.
  - "For a string static argument… walk reading a string object at `String`": I read it as "a static argument inferred from a string value". Unclear wording.
  - The entry holds several subjects (default rendering, the `toString` overflow, debug strings, static-argument inference).

### F-259 "An object or trait whose `extends` clause names `Any` alone is an `Object` on both paths."
- **Established:**
  - The pre-disambiguation desugaring rewrites `extends {Any}` (like an empty clause) to `{Object}`, and adds `Object` beside `Index` for a clause naming only `Index` (and `Any`). The declarations of `Any`, `Object` and `Index` are left as written.
  - Under walk an object expression declared so is an `Object`. The compiled path cannot compile object expressions.
  - `||` with `Any` on either side of a `String` is defined through `asString` and a cast to `Object`. So a tuple or `()` concatenates on the left of a string, and a function or a tuple of seven or more elements "beside one" raises `CastError`.
- **Conditions:** Both paths share the desugaring.
- **Consequence:** `extends Any` gives an `Object`. Concatenating a function, or a large tuple, with a string fails at run time.
- **Evidence:** `PreDisambiguationDesugaringVisitor.java`. Tests `ConcatAnyOnLeftWalk.fss`, `ExtendsAnyIsObjectWalk.fss`, `ExtendsAnyIsObject.test`, and the team test `extendAny.fss`.
- **Could not resolve:**
  - "So a tuple or `()` concatenates…": I cannot see how this follows from the `extends` rewrite. The `||` part looks like a second subject.
  - "beside one": beside a string, on which side? Two readings.
  - Why the limit is seven or more elements: not said.
  - "`FlatString`'s api states its component's header, with no `opr ||(a:FlatString, self)`": I cannot tell what this sentence means or why it matters. Unclear wording.
  - "the library's `Index` (F-278)": not explained. Concept I lack.

### F-262 "A numeral's sign does not reach its type on either path."
- **Established:**
  - Integer numerals are typed `NaturalNumeral[\n, r, v\]`, whose static arguments hold no sign. So overloads on a numeral exponent's type cannot tell `x^16` from `x^(-16)`.
  - Both paths fold `prefix -` on a numeral into a numeral node of negative value, and fold `^` of numerals by an integer numeral. They leave an integer base at a negative exponent: `10^(-16)` stays an operation.
  - A negated numeral at a program's own type is that type's prefix `-` applied to the coercion's result.
- **Conditions:** Known by reading. The negation at a program type is tested (`NumeralStaticDesignWalk.fss`, `NegativeNumeralOwnType.test`).
- **Consequence:** Do not design an overload that distinguishes a negative exponent by the numeral's type.
- **Evidence:** `Misc.scala` `SIntLiteralExpr`, `IntegerLiteralFoldingVisitor.java` `^` case, the spec's "Numerals".
- **Could not resolve:**
  - "fold `prefix -` on a numeral into a numeral node of negative value" together with "every integer numeral is typed by `NaturalNumeral[\n, r, v\]`, whose static arguments hold no sign": how a negative numeral node then gets its value at a library type is left to F-340. Not wrong, but hard to follow.
  - "Walk's numeral is its default, a `ZZ32` value": always `ZZ32`, or `ZZ32` for these examples? F-341 says `ZZ32`, `ZZ64` or `ZZ`. Two readings.

### F-329 "A `Char`'s `asExprString` writes one text on both paths, which the parser reads back at every code point."
- **Established:** Both paths call `simpleChar.charToExprString`, so they produce the same text, and the parser reads that text back for every code point. The output by character:
  - `'\"'` and `'\\'`;
  - the five escapes;
  - the code alone for the other controls, U+201C, U+201D, U+2028, U+2029, the surrogates and everything past U+FFFF;
  - for any other character, the character, a space and its code (`'é 00e9'`).
  The parser accepts 4–6 hex digits in either case.
- **Conditions:** Both paths. A character past U+FFFF written as itself is F-420's subject.
- **Consequence:** `asExprString` of a `Char` round-trips through the parser.
- **Evidence:** `Literal.rats` `UnicodeHexChar`. Tests `NativeHelperFamilyCharWalk`, `NativeHelperFamilyCharCompiled`, `CharExprStringReadBack`, `CharLiteralSupplementary`.
- **Could not resolve:**
  - "the five escapes": which five. Concept I lack.
  - "the code alone": the format is not shown (quoted? how many digits? with `\u`?). Unclear wording.
  - Whether "the code alone" covers the whole run up to "past U+FFFF". I read it so, but the list is ambiguous.

### F-339 "Both paths fold an expression of numerals alone exactly into a numeral before the checker."
- **Established:** The INTEGERLITERALFOLDING phase, after PRETYPECHECKDESUGAR and also in walk's order, folds expressions of numerals alone exactly.
  - Folded exactly: `+`, `-`, `DOT`, `TIMES`, juxtaposition, `/` by a nonzero numeral, `^` by an integer numeral, prefix `-`, `|_|`, `MIN`, `MAX` and the comparisons.
  - Folded over integers: `DIV`, `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE`, `MINMAX`.
  - Left unfolded: wrapping, saturating and bitwise operators, shifts, division by zero, a possible `-0.0`, and an integer base at a negative exponent.
  - Powers, `CHOOSE` and `p.0 / d` fold only within size limits.
  - A result is an integer numeral, a decimal, either of those negated, `n / d`, `p.0 / d` or a boolean.
- **Conditions:** Numerals only. No variables.
- **Consequence:** `2147483647 + 1` is 2147483648 and `0.1 + 0.2` is `0.3`. A test of fixed-width arithmetic must type its operands.
- **Evidence:** `PhaseOrder.java`. Tests `NumeralFoldWalk.fss`, `LiteralFoldCompiled.test`, `NumeralFoldJUTest`.
- **Could not resolve:**
  - "`p.0 / d`": notation not explained (a quotient with a radix-point numerator?), nor how its default differs from `n / d`. Unclear wording.
  - "`|_|`": absolute value (`|x|`, as F-397 writes) or floor? Two readings. A language concept the skill does not give.
  - "a possible `-0.0`": I read it as a fold whose result could be negative zero. Unclear wording.
  - "within size limits": the limits are only in the report. Acceptable.

### F-340 "On the compiled path a folded constant at a typed place of `ZZ32`, … or `RR32` is that type's constant."
- **Established:**
  - A folded constant at a typed place of one of the seven listed types is that type's constant (the code generator emits the type's `make`). A float constant is rounded once from its exact value (`roundToDouble`/`roundToFloat`).
  - A numeral as written there stays a call of the type's numeral coercion, whose body the code generator folds. So `x: RR64 = 0.9999999999999999` is below 1.0.
  - A place that is not a JVM constant is filled before `run()`, so a raising coercion stops the program before `run()`.
- **Conditions:** Compiled path, those seven types. `QQ` is not listed and not covered.
- **Consequence:** Expect one rounding. A test of a raising coercion must expect a non-zero exit before `run()`.
- **Evidence:** `CoercionDesugarer.scala`, `CodeGen.java` (`forIntLiteralExpr`, `forFloatLiteralExpr`), the spec's "Literals". Tests `FloatNumeralOneRounding.test`, `NumeralCoercionOnceCompiled.test`, `NumeralCoercionRaisesCompiled.test`, `NumeralFoldFloats.test`.
- **Could not resolve:**
  - Whether a single numeral counts as a "folded constant" (see "Terms"). The entry's "for the first … for the second" depends on that distinction. Unclear wording.

### F-341 "Walk's numeral is its default, carrying the numeral's four numbers, and converts from them where its place fixes a type."
- **Established:**
  - Under walk a numeral is a value of its default type (`ZZ32`/`ZZ64`/`ZZ` by value, or the nearest `RR64`), one per site, carrying its four numbers.
  - At a typed binding, assignment, field, parameter, declared return type or coercion, it converts through the place type's numeral coercion, once per site and type. A folded constant at a library type converts from its exact value instead.
  - Refused at run time there: out of range, rounding to infinity at `RR32`/`RR64`, a type with no coercion, or outside the coercion's `where` clause.
  - Dispatch: fits it at its default unless its coercion reaches a strictly lower declaration (F-366), else by its own type's coercions.
  - Type parameters take the narrowest default of several numerals, or a numeral argument's default.
  - At load walk refuses a numeral type written anywhere but a parameter type.
- **Conditions:** Walk only.
- **Consequence:** `q: QQ = 0.1` is exactly 1/10, and `h = 0.5` compares by `QQ`'s `=`. Write numeral types only as parameter types.
- **Evidence:** `Numerals.java`. A long list of `*Walk.fss` tests, including `NumeralTypeBoundWalk.fss` and `NumeralTypeTypecaseWalk.fss`.
- **Could not resolve:**
  - "a store keeps its default alone": what a "store" is (an array or collection element write? any untyped write?). Unclear wording.
  - "else by its own type's coercions only, and reads a tie at the default": "else" when? "Its own type" = the numeral type, not the default's? "reads a tie at the default" = picks the declaration that the default fits? Unclear wording.
  - It contradicts the skill on static-parameter bounds and `typecase` arms (conflict 1). I cannot tell which is current.
  - "four numbers" (see "Terms").

### F-343 "On both paths a string literal is one object for each text…"
- **Established:**
  - Each literal text is one object on both paths: walk interns it, and the compiled path loads it with `ldc`. Concatenations by `||` of string and character literals, with a string among the first two operands, are folded into one literal before the checker.
  - `'a' || 'b'` is not folded and is refused on both paths.
  - `SEQV` of equal literal texts is `true`. A run-time string is a new object, except where Java returns the same string, such as a whole slice.
- **Conditions:** Literals only.
- **Consequence:** A test that needs a rope, or a string built separately, must join a literal with a variable.
- **Evidence:** `Evaluator.java`, `FString.java`, `equalityRule.java`, `PreTypeCheckDesugaringVisitor.java`. Tests `StringLiteralIdentityWalk.fss`, `StringLiteralIdentityCompiled.test`.
- **Could not resolve:**
  - "with a string among the first two": the first two operands of a `||` chain, I assume. Readable.
  - "a worker left it so": that it is a worker's choice is clear. Whether a worker may change it is not.

### F-347 "Every numeral's place on the compiled path is one value made before the program runs."
- **Established:**
  - If folding the place type's numeral coercion ends in an `int`, `long`, `float` or `double`, the place is a JVM constant. Otherwise it is a static field `numeral$coercion$N`, filled once in the class's static initializer by the method `coerce_T№natural` or `coerce_T№point` applied to the four numbers as `ZZ`.
  - That method is compiled once in the declaring component and called from any component.
  - A program type's minus on a negative numeral runs once with it.
  - Numbers typed at bounded types convert from the `ZZ` (F-407).
- **Conditions:** A place whose type names a type parameter calls the method at each evaluation instead (R-957).
- **Consequence:** Coercion side effects happen once per place, before `run()`, in a root task (F-348).
- **Evidence:** `NumeralCoercionFold.java`, `CodeGen.java`. Tests `NumeralCoercionFoldJUTest`, `NumeralFoldIntegers`, `NumeralFoldFloats`, `NumeralAcrossComponent`, `NumeralMinusOnceCompiled`, `NumeralCoercionOnceCompiled`.
- **Could not resolve:**
  - The title says "every numeral's place", but the body excepts type-parameter places (R-957). Unclear wording: the title overclaims.
  - Whether "numeral's place" covers folded constants (which F-340 says become the type's `make`). Unclear wording.
  - "calls of functions and methods in the fragment": recursive. I read it as "functions whose bodies are themselves in the fragment". Readable.

### F-349 "Walk chooses among declarations applicable with coercion by specificity read through other applicable declarations, where none wins directly."
- **Established:** When several declarations apply only with coercion and none is directly most specific, walk picks the one than which no other is more specific, reading specificity through intermediate applicable declarations. This is the specification's rule, wherever the relation has no cycle.
- **Conditions:** Walk. Applies after the numeral-at-call rule (F-366).
- **Consequence:** A three-declaration coercion chain runs "the first" with no 'Ambiguous coercion'. A float numeral left of an `RR32` operand runs `RR32`'s operator.
- **Evidence:** `OverloadedFunction.java` (`bestMatchWithCoercion` → `mostSpecificThroughOthers`). Test `NumeralLeftOfRR32Walk`. The chain case is a probe only.
- **Could not resolve:**
  - "specificity read through other applicable declarations": I read it as the transitive closure through intermediates. Unclear wording.
  - "runs the first": first in source order, or the most specific (head of the chain)? Two readings.
  - What happens when the relation has a cycle: not said. Probably 'Ambiguous coercion'.

### F-366 "On both paths a numeral at a call leaves the declaration that fits it at its default only for one that its own coercion reaches and whose declared parameter types lie strictly below, by subtyping."
- **Established:**
  - At a call, a numeral normally takes the declaration that its default fits. It switches only to a declaration that its numeral coercion reaches and whose parameter types are strict subtypes. Examples: `k(5)` runs `k(x: NN32)` over `k(x: Any)`; `u = 0` works for zero `u` of `NN32`, `NN64` or `RR32`; `h = 0.5` for `QQ`; a `case` clause `0` matches a zero `NN32`.
  - The order is subtyping, not the coercion chapter's relation: `f(1.5)` runs the `RR64` declaration over `RR32`, and `x^2` on `RR64` keeps the integer power.
  - When two declarations are reached only by coercion and unordered, the one that the default fits as it is runs.
  - The order is a worker's choice that the curator reviewed but did not decide.
- **Conditions:** Departures:
  - Compiled under the prelude: R-1059 and R-528 refuse `=/=` and `=` at `RR32`/`RR64`.
  - Walk: a numeral beside an `Any`-typed value converts by its run-time type (R-1016).
  - Both paths: a numeral at a bare type parameter's declaration does not move to a more specific one (R-1017).
- **Consequence:** A model line may compare any number type with a numeral, and put a float numeral beside an integer value. `i + 1` costs nothing extra.
- **Evidence:** `Functionals.scala` (`numeralAttempt`, `numeralTie`, `resolved`), `OverloadedFunction.java` (`bestMatchForNumerals`, `belowByNumerals`). Six tests are named.
- **Could not resolve:**
  - "leaves the declaration … only for one that …" ("leaves X for Y" = abandons X in favour of Y): readable only after effort. Unclear wording.
  - "Where a call reaches two declarations only by coercion … the one whose parameter the numeral's default fits as it is runs": if the default fits it as it is, that declaration is not reached "only by coercion". It reads two ways. Unclear wording.
  - "so `1.0 s` for `s: ZZ32` checks against the one library at `RR64`'s juxtaposition; this builds P-173's rule for a tied integer numeral": the example has a radix-point numeral, but the rule is named for an integer numeral. I cannot reconcile them. Unclear wording.
  - "the curator reviewed that choice as landed without wording a decision of his own": whether a worker must treat subtyping as settled or may revisit it. Unclear wording, since status is not a language question.
  - "A value's coercion is not ranked so": I read it as "a non-numeral argument gets no such move". Readable.

### F-380 "On the compiled path a numeral at the end of a block, a `case`, an atomic expression or a `try`, or in a tuple, converts where it stands."
- **Established:**
  - At a declared type, the compiled checker converts each of these by the type's own coercion, so the code generator folds it to a constant, and an out-of-range one is refused statically: a numeral ending a block after a local declaration, and each numeral element of a tuple.
  - At a declared type, numerals that are an `atomic`/`tryatomic` value or stand in its result positions convert inside the transaction. `tryatomic` is checked only, because the code generator stops there (R-353).
  - At an untyped place, such numerals take their defaults. This covers those ending a `try` without `finally`, and elements of numeral tuples from a `case`, `try` or atomic expression at an untyped tuple binding.
  - A `try` with `finally` is typed `()` (R-1156).
- **Conditions:** Compiled path.
- **Consequence:** These forms compile without declaring types.
- **Evidence:** Eleven named compiler tests, and the checker members named in the report.
- **Could not resolve:**
  - It contradicts the skill's `compiler.md` on R-1074, R-1075 and R-1043 (conflict 2). I cannot tell which is current or what to write.
  - "an `if`'s other branch" listed as a declared type: it is not a declaration. I read it as "the type that the other branch fixes". Unclear wording.
  - The title names a `case`, but the typed-place part of the body does not mention one. Unclear wording.
  - "R-1156": whether this `()` typing is a defect or the rule. Unclear wording.

### F-397 "A numeral with a radix point keeps its digits as written…, so its digit count `n` counts its leading zeros."
- **Established:** `n` for a radix-point numeral counts leading zeros: `00.5` is `RadixPointNumeral[\3, 1, 10, 5\]`. Only apostrophes and U+202F are stripped from the text. Messages quote the numeral as written. A folded `MIN`, `MAX` or `|x|` that returns a written operand keeps that operand's text, while a folded `+` takes its value's digits (a worker's choice). No coercion reads a folded constant's numbers.
- **Conditions:** Both paths.
- **Consequence:** `n` differs between `0.5` and `00.5`. For folded constants it affects only messages.
- **Evidence:** `ExprFactory.makeFloatLiteralExpr`, `NumeralNumbers.of`. Tests `RadixPointLeadingZerosWalk.fss`, `RadixPointLeadingZerosCompiled.test`.
- **Could not resolve:**
  - Whether a natural numeral's `n` also counts leading zeros (`007`). The entry hints at `makeIntLiteralExpr`, but does not say. Unclear wording.
  - "the value, `m` and `v` are read as before": "before" refers to an earlier state that the reader does not have. Unclear wording.

### F-402 "Both paths fold two natural numerals of one radix joined by `||` into one natural numeral."
- **Established:** `deadc_16 || 0de_16` folds to `deadc0de_16` before the checker, keeping leading zeros. The spec's constant chapter allows this. P-174 does not name it, so folding is a planner's default.
- **Conditions:** Both numerals natural and of the same radix.
- **Consequence:** Such a concatenation is a numeral at check time.
- **Evidence:** `IntegerLiteralFoldingVisitor.java`, `constant.tex` "Static Expressions". Tests `NumeralFoldWalk.fss`, `LiteralFoldCompiled.test`, `NumeralFoldJUTest`.
- **Could not resolve:**
  - "the binary chapter's numeral coercion and its `opr ||` with a numeral": which chapter is "the binary chapter". Concept I lack.
  - "a planner's default": whether it binds a worker like a curator's decision, or is open. Unclear wording.
  - What happens to two numerals of different radixes. Not said.

### F-407 "A numeral coercion's four numbers convert where they stand, on both paths, a `ZZ` where nothing fixes a type."
- **Established:**
  - Inside a numeral coercion's body, each of the numeral's numbers is a `ZZ` by default. It converts where its place fixes a type.
  - Walk binds static numbers that are refused at run time if they do not fit.
  - The checker types them `ZZ`. A number stays `ZZ` at a `ZZ` parameter. At a bounded number type, the checker converts it, and refuses a misfit at the numeral's site, for coercions of the numeral's own component.
  - The code generator converts from `ZZ`. So `ZZ32`'s coercion is `= v`.
- **Conditions:** Departures on the compiled path: another component's coercion is not checked statically (R-1131), and "a number at a call runs the declaration that takes a `ZZ`" (R-1132).
- **Consequence:** A coercion body can use `v` directly at a bounded type.
- **Evidence:** Tests `NumeralCoercionBodyWalk.fss`, `NumeralCoercionNumberRangeWalk.fss`, `NumeralCoercionNumberAtCallWalk.fss`, `NumeralCoercionBodyCompiled`, `XXXNumeralCoercionNumberRangeCompiled.test`.
- **Could not resolve:**
  - The R-1132 departure ("a number at a call runs the declaration that takes a `ZZ`") seems to restate the rule just given ("At a call to a declaration whose parameter is a `ZZ`, the number stays a `ZZ`"). What the rule wants at a call with several declarations is unclear: presumably that the number moves to a more specific declaration, as in F-366. Two readings.
  - "a byte type's `Byte(v)`": which byte type. Unclear wording.
  - "static number": walk's value kind. A concept the skill does not give, but inferable.

### F-272 "The coercion example of the specification's 'Coercion Resolution' … declares the exclusions that the chapter's definitions need…"
- **Established:**
  - The spec's example over its own `ZZ32`, `ZZ64` and `ZZ128` traits now declares `ZZ32 excludes {ZZ64, ZZ128}` and `ZZ64 excludes {ZZ128}`.
  - The definitions: `T` rejects `U` if everything coercing to `T` excludes `U`. `T` is no less specific than `U` if it is a subtype of `U`, or if it excludes, coerces to and rejects `U`. So exclusions drive the choice.
  - A renamed probe (`S32`/`S64`/`S128`) ran on both paths, and `f(S32Of)` chose `f` on `S64`.
- **Conditions:** Only the probe ran the example. No gated test does.
- **Consequence:** A program that relies on coercion specificity needs explicit exclusions.
- **Evidence:** The probe. Gated walk test `CoercionMostSpecificRungC.fss`, with three mutually exclusive traits. `conversions-coercions.tex`.
- **Could not resolve:**
  - "declares" (present tense) vs "the revised example": whether the team's text had the exclusions or the revival added them. Two readings.
  - "gave 1": meaningless without the example's declarations of `f`. Unclear wording.

### F-345 "The specification states the static numerals and the string literals in the revision form."
- **Established:**
  - The specification now describes the revival's static numerals (P-174, P-176) and string literals (P-171) through the revision form that `specification.md` defines (Appendix I entry and `\revision` box).
  - The literals chapter gives the numeral types, coercions, defaults, conversions, the `where` refusals and the parameter-only rule. The constant chapter gives the fold. The numbers chapter gives the coercions.
  - Appendix I has `revival-numerals`, `revival-numeral-numbers` and `revival-string-literals`, whose Effects name each implementation's departures with their rows.
- **Conditions:** The binary chapter's numeral declarations are left out.
- **Consequence:** Cite those chapters and Appendix I entries for numeral behaviour.
- **Evidence:** The spec build succeeded with 0 warnings. One measurement, no test.
- **Could not resolve:**
  - "with no `=` pairs": same unclear phrase as F-79.
  - "no conversion into `RR64` on a numeral type": either no `asRR64`-style method on the numeral type, or no coercion into `RR64` from it. The second reading contradicts F-79, which gives `RR64` a coercion from both numeral types. Two readings.
  - "any other static expression through its coercion from the default's type": I cannot parse which static expressions are meant. Unclear wording.
  - "The binary chapter's numeral declarations are expressible now and left out": which chapter, and why they are left out if expressible. Concept I lack, and unclear wording.
