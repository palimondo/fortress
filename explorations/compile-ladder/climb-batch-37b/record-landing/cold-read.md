# Cold read: record-landing/clean.txt

Reader's context: `CLAUDE.md` and `.claude/skills/fortress-repo/SKILL.md`, and a search of the skill's `references/` (not `revival-changes.md` or `sources.md`) for "glue", "row" and "review queue". "Row N" is read as a gap ledger row (the skill's usage). Entries that the file cites by number (P-58, F-132, F-365 and others) are not in the file, so I could not read what they say.

## F-314

**Established:** Under walk, 18 functions that the library used to bind to the glue classes now name new helper classes under `nativeHelpers/`: `GCD` and `LCM` on each of the five integer types (10), `partitionL` on the four fixed widths (4), `CHOOSE` on `NN64` and `ZZ` (2), `ZZ`'s `cmp` (1) and `nanoTime` (1). The total is 18, which matches the count. Each helper gives the same value the glue class gave, except `ZZ`'s `CHOOSE` when its argument is out of range, where F-316's rule now applies. The helpers keep no shared state. They are at the end of the five `simple*Arith` classes. The fixed-width `GCD`s all use one unsigned Euclid routine, `simpleUnsignedLongArith.unsignedLongGcd`. `nanoTime` returns a Java `long`, which the compiled checker reads as `ZZ64`.
**Conditions:** Walk, since these are walk's bindings. The entry does not say whether the compiled path runs the same strings. The skill implies that a `nativeHelpers/` binding is what the compiled path needs for the switch-over, but the entry does not claim that they compile.
**Consequence:** These 18 natives no longer depend on glue classes. A worker can expect old values, except `ZZ`'s out-of-range `CHOOSE`. The entry says it "builds P-58, P-70 and P-73", so it carries out those positions.
**Evidence:** `tests/NativeHelperFamilyDivisorsWalk.fss`, `compiler_tests/NativeHelperFamilyDivisorsCompiled`, and the report's table of strings and helpers.
**Could not resolve:**
- The headline, "which keep every value the glue classes gave, but `ZZ`'s `CHOOSE` out of range, and share no state": "but" works as "except", but the sentence is crowded. On a first pass "share no state" could also attach to `ZZ`'s `CHOOSE`. Unclear wording.
- "the five integer types" and "the four fixed widths": I take these as `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ`, and the first four of them, from the skill's list of number types. The entry never names them. Unclear wording, and easy to infer.
- `partitionL`: I do not know what this function does, and the skill does not explain it. It is a library concept I lack.
- Why `CHOOSE` has helpers only on `NN64` and `ZZ`, and how the other three types get `CHOOSE`, is not said. Unclear wording, or an omission.
- "It builds P-58, P-70 and P-73": I cannot tell what those positions ask for, so I cannot tell whether it builds all of each. Missing context.
- "share no state": with each other, or with the glue classes? Unclear wording.
- A compiled test is listed, but the conditions say "Under walk". Does the compiled test show the same values? Unclear.

## F-316

**Established:** Under walk, `GCD` and `LCM` never return a negative value, and `0 LCM 0` is 0. `n CHOOSE k` returns 0 when `k < 0`, and when `k > n` for a natural (nonnegative) `n`. When a result does not fit its type, as with a fixed width's `MIN GCD 0`, whose true value is `|MIN|`, the operation raises `IntegerOverflow`. Because `LCM` has no sign, code that needs a signed least common multiple must compute it itself. The team's `RangePrototype.fss` does this with `(a DIV (a GCD b)) DOT b`. The library's ranges do not rely on any sign of `LCM`.
**Conditions:** Walk only, as stated. `GCD` and `LCM` hold this on all five integer types. For `CHOOSE` at `ZZ` with a negative `n`, the case is still open (review-queue item 333).
**Consequence:** A worker must not depend on a signed `LCM`. A worker should expect `IntegerOverflow` at the edge values, and 0 from `CHOOSE` out of range (except `ZZ` with negative `n`, which is open).
**Evidence:** `tests/ChooseZZOutOfRangeWalk.fss` (the `ZZ` case), `tests/IntSemanticsRungI.fss` (`GCD` and `LCM`, rows 334 and 385, fixed), `tests/PowChooseLcmRungE.fss` (`CHOOSE`, row 337, fixed).
**Could not resolve:**
- "`k < 0`, or `k > n` at a natural `n`": does "at a natural `n`" qualify only `k > n`, or both conditions? I read it as only `k > n`. Unclear wording.
- "GCD and LCM hold this on the four fixed widths and on ZZ": that is the five integer types from the headline again. Does the repetition mean something extra, such as "not on `QQ`"? Unclear wording.
- "review-queue item 333 holds `ZZ`'s case at a negative `n`": "holds" could mean "keeps it pending for a decision" or "records how it behaves". I read it as pending. Unclear wording, and the review queue is a coordinator-side term that the worker skill does not define.
- What does `ZZ`'s `CHOOSE` at a negative `n` return now? Not said.
- `DOT` as multiplication is explained. Fine.
- The compiled path is not covered. Not stated whether it differs.

## F-323

**Established:** Library natives on the float types whose parameters are `Number` or `AnyIntegral` are now declared at `RR64` or convert in Fortress code. `random`, `RR64`'s `atan2`, `printThreadInfo` and `RR64`'s `^` take an `RR64`. A `ZZ32`, an `RR32` or a numeral reaches that by coercion. Any other number type must convert explicitly with `x.asRR64` (P-165). `RR64` raised to an `AnyIntegral` power converts the exponent with that type's `asRR64` and calls a public `^` at `ZZ32` bound to `simpleDoubleArith.doublePowInt` (P-162). Six other natives name new one-line helpers: the mixed powers of `RR64` and `RR32`, `RR64`'s floor and ceiling brackets, and `FlatString`'s `=` and `flatConcat` at a `Char`. Each computes what its glue did, except at a `Char` past U+FFFF, where F-420 applies. `printThreadInfo` at `RR64` goes through `asString`, so a numeral prints as a float (`3.0`).
**Conditions:** Paths not stated. The tests cover walk and compiled.
**Consequence:** To pass a `ZZ64`, `NN32`, `NN64`, `ZZ` or `QQ` to these functions, write `.asRR64`. Expect `printThreadInfo(3)` to print `3.0`.
**Evidence:** `tests/NativeHelperFloatMixedWalk`, `tests/NativeHelperRationalArgumentWalk`, `compiler_tests/NativeHelperFamilyFloatMixedCompiled`, and the report's sections 1, 5 and 6.
**Could not resolve:**
- Headline, "The floats' natives over `Number` and `AnyIntegral`": natives whose parameter type is `Number` or `AnyIntegral`, or natives defined in those traits? I read the first. Unclear wording.
- "six others": two of the six are `FlatString` natives, not float natives, so "others" is broader than the headline's subject. The count of six matches only if "mixed powers" is one native per type. Unclear wording.
- "`RR64`'s `^`" (takes an `RR64`) and "`RR64`'s power over `AnyIntegral`": are these two declarations of `^`, one with an `RR64` exponent and one with an `AnyIntegral` exponent? I think so, but the entry does not say. Unclear wording.
- "a public bare `^` at `ZZ32`": I cannot tell what "bare" means. It could mean not a method, without a wrapper, or a direct `builtinPrimitive` binding. Unclear wording.
- "mixed powers": which operand types? Possibly `RR64 ^ RR32`, or a float base with an integer exponent. A language/library concept I lack.
- "floor and ceiling brackets": I take these as the `|\ x /|` and `|/ x \|` operators. They are not in the skill. A language concept I lack, guessed.
- "which coercion reaches from a `ZZ32`": the skill's compiler.md says that before the switch-over the compiled path's `RR64` converts only an `RR32` and a numeral (row 442). So this may hold only with the one library. Unstated limit.
- "F-299 and F-32 give the library's counts of bindings": a pointer only.
- Test names lack the `.fss`/`.test` suffix. Minor.

## F-329

**Established:** `Char`'s `asExprString` produces the same text on walk and compiled. Both bind to `nativeHelpers/simpleChar.charToExprString` (P-163). The parser reads every output back as the same character. Output forms: `'\"'` and `'\\'`; the five escape sequences; the hexadecimal code alone for other control characters, and (as I read it) also for U+201C, U+201D, U+2028, U+2029, surrogates and code points past U+FFFF; for any other character, the character, a space, and its code, such as `'é 00e9'`. The parser accepts codes of four to six hex digits, in upper or lower case (`parser/Literal.rats:467-473`).
**Conditions:** Both paths, at every code point.
**Consequence:** `asExprString` can be used for round-tripping characters. For a character past U+FFFF written as itself, see F-420.
**Evidence:** `tests/NativeHelperFamilyCharWalk`, `compiler_tests/NativeHelperFamilyCharCompiled`, `tests/CharExprStringReadBack`, `tests/CharLiteralSupplementary`, and the report's six-forms comparison.
**Could not resolve:**
- The list after the colon: does "the code alone" cover only "the other controls", or also U+201C through "past U+FFFF"? The list puts them between "the code alone for the other controls" and "else the character, a space and its code", so I read them as also code-alone, but the sentence does not say so. Unclear wording.
- "the five escapes": which five (`\b \t \n \f \r`?). A language concept not found in the skill.
- "in either case": upper or lower hexadecimal case, or either path? I read it as letter case. Unclear wording.
- What `'\"'` and `'\\'` stand for: the output text for `"` and `\`? Probably. Unclear wording.
- "Walk's binding and the prelude's": I take "prelude" as the compiler's prelude (the skill's term), which is what makes this cover both paths. OK.

## F-363

**Established:** On both paths, a superscript (such as `^T` or `^2`) after a dotted access applies to the whole dotted primary: `p.wq^T`, `B.n^2`, `B.f()^T`, `B.data[5]^2`. After a parenthesised call it works too: `(f(x))^T`, `(f(x))!`, `(a^b)!` run under walk as they do compiled. But `f(x)^T` and `f(x)^2`, an undotted call followed by a superscript, are still static errors on both paths, with the two messages quoted. The parser treats a dotted primary as the start of a run of math items, so a subscript, a parenthesised item or a "tight identifier" after a dotted method call also parses. One compiled test covers the subscript case, `Maker.f()[5]^2`. The parser builds the same node kind as the parenthesised spelling did, so the checker and the code generator did not change. Walk's postfix branch evaluates a parenthesised operand as one expression. A postfix operator after a power applies to the power: `n^2!` runs. But `a[1]^2!` is still refused under walk (row 1163), so write `(a[1]^2)!`. A selector after a superscript, `B.data^T.v`, is a syntax error. `x[5]^2` and `B.f()[5]^2` compile (F-387) and run under walk (F-398).
**Conditions:** Both paths for the forms listed. `a[1]^2!` is a walk refusal, and the compiled behaviour is not stated.
**Consequence:** Model lines may write `p.wq^T x` and `(onehot(ks, 5))^T dx`. Do not write `f(x)^T`: parenthesise it, `(f(x))^T`. Do not write `B.data^T.v`. Write `(a[1]^2)!`, not `a[1]^2!`.
**Evidence:** The six tests named, `parser/Expression.rats:386-400`, `interpreter/evaluator/Evaluator.java:957-962`, and the report's sections.
**Could not resolve:**
- `^T`: I take `T` as transpose, written as a superscript. The skill does not cover superscript operators. A language concept I lack, guessed.
- "a tight identifier": an identifier written with no space before it? A language concept I lack, not found in the skill.
- "The one node kind that the parser builds for a single item is the one the parenthesised spelling built": I read it as "the new parse gives the same tree as `(p.wq)^T`". "Single item" is unclear. Unclear wording.
- The two subscript cases. In `B.data[5]^2`, "the subscript is part of the dotted primary". In `B.f()[5]^2`, the subscript is "a math item of its own". The difference seems to be whether a field access or a method call comes before it. The entry does not say so directly, and the earlier sentence calls `Maker.f()[5]^2` a case of the dotted-front rule, while the last sentence credits `B.f()[5]^2` to F-387/F-398. Unclear wording: which mechanism makes `B.f()[5]^2` work?
- "walk still refuses it (row 1163)": does the compiled path accept `a[1]^2!`? Not stated.
- The entry is long. Its last sentence restates the usage rules among new claims, so it is hard to tell the rule from the examples.

## F-367

**Established:** Under walk, a generic function (one with static parameters) can be used as a value. As a value it has its own type (`FTypeGenericArrow`), below `Any` and below every arrow type it can be received at. When it is passed to a function or constructor parameter of arrow type, or bound to a local or top-level variable of arrow type (mutable or not, including by assignment), the place receives the instance that a direct call would run if its arguments had the arrow's domain types. The callee's other arguments fix its static parameters first, so `rows(rmsn, x)` gets a fully instantiated `rmsn`. Where the arrow type leaves one of the function's static parameters open, or the place is `Any`, a type parameter or untyped, the value stays generic and each application infers its static arguments, like a direct call. An overloaded name keeps its whole overload set as a value, including generic overloads, so `pick(twice)` picks the `pick` declared over an arrow type rather than `pick(x: Any)`.
**Conditions:** Walk only. The compiled checker refuses the forms where the value stays generic (row 1021), except at `Any`, where it accepts the reference and the compiled run then dies (row 1012; F-365). The `pick(twice)` choice has no test. Not built: a callee whose type parameter is fixed only by the value's run-time type refuses the function (row 1018). A generic function declared in a block does not run under walk at all, called or passed (row 1020).
**Consequence:** Under walk, pass a generic function where an arrow type with concrete domain types is expected. In a compiled program, avoid passing one where its static parameters stay open, or at `Any`. Do not declare generic local functions for walk.
**Evidence:** `FTypeGenericArrow.java`, `Fcn.java` (`received`), `EvaluatorBase.java` (`instanceReceivedAt`), `OverloadedFunction.java:3067`, four walk tests, and the report's two sections.
**Could not resolve:**
- "received at": I read it as "converted to an instance on being bound at a place of that type". The entry uses the word without defining it. Unclear wording, inferable.
- "row lift `rows(rmsn, x)`" and "a sized `rmsn`": I take `rows` as a model-program helper that applies a function to each row, and "sized" as "with its size static parameter fixed". Model-program concepts I lack.
- "(row 1021, walk's departure)": who departs from what? Does walk depart from the checker, or from the specification or a position? Is walk's behaviour the intended one? Read either way. Unclear wording.
- "a callee's type parameter fixed only by a value's run-time type refuses the function": the callee refuses? The dispatch fails? Is it a run-time error? Unclear wording.
- `OverloadedFunction.java:3067`: a line number that high in that file is surprising. Possibly a typo, not checked (outside my allowed reading).
- "its type as a value holds its generic overloads": does it also hold the non-generic ones? Unclear wording.

## F-417

**Established:** Under walk, when a `typecase` clause's pattern is a tuple (no type name, two or more binders) and the value is a tuple, binding goes by position. A plain name binds its own element. A type-only pattern element binds nothing. A nested pattern binds inside its element. This matches the compiled path (F-384). In any other case, a single name takes the whole value. Examples: for `("s", 3)`, `(s: String, ZZ32) => s` gives `"s"`, and `(first, ZZ32) => first` gives `"s"`. Two `_` binders in one pattern still stop the program with 'Redefinition of Var/value _' (row 1164).
**Conditions:** Walk. Tuple pattern against a tuple value. Not with two `_` binders.
**Consequence:** A worker can write positional tuple patterns in `typecase` under walk. Use at most one `_` per pattern.
**Evidence:** `Evaluator.java` (`forTypecase`, `bindByPosition`, `bindNested`), two walk tests, the report section.
**Could not resolve:**
- "a plain pattern": a bare name with no type, or a name with a type such as `s: String`? The examples suggest both bind. Unclear wording.
- "elsewhere a single name takes the whole value": elsewhere means a non-tuple pattern, a non-tuple value, or both? Unclear wording.
- Conflict with the skill: `references/compiler.md:156` says that a tuple pattern with an untyped binder, such as `(x, y: ZZ32)`, stops the code generator with 'typcase match failure!' (row 964), and that walk stops on the same clause. This entry says walk binds `(first, ZZ32)`, and that the compiled path does as walk now does (F-384). Either the skill is out of date or the entries disagree. I could not tell which.

## F-418

**Established:** Under walk, if a spawned thread's body throws (completes abruptly), the exception is deferred. `ready` returns `true`, `wait` returns normally, and `val` rethrows the exception, as the specification's "Threads and Parallelism" says. `SpawnTask.compute` stores the exception and marks the result ready; `result()` throws it. On the compiled path `spawn` does not compile, and `Thread`'s four methods raise `FailCalled` (F-335, row 82).
**Conditions:** Walk. On the compiled path, not available.
**Consequence:** Under walk, catch a spawned thread's exception at `val`, not at `wait`. Do not use `spawn` in a compiled program.
**Evidence:** `SpawnTask.java`, `parallelism.tex`, `tests/SpawnAbruptCompletionWalk.fss`, the report section.
**Could not resolve:**
- "which ends at one thread and at four": I read it as "run with one and with four pool threads", but "ends" could mean the test's final assertion. Unclear wording.
- "`Thread`'s four methods": three are named (`ready`, `wait`, `val`); the fourth is not. Unclear wording.
- "until it does": until `spawn` compiles. OK.

## F-420

**Established:** A character above U+FFFF is treated as one code point on both paths. The parser reads it written literally, either alone or followed by its code. The parser also reads character short names that begin with two hex digits, such as `'BETA'`, as names, in preference to a hex code. `Char`'s `asString`, `||` of a string and such a `Char`, and a `Writer`'s `write` produce the whole character at every valid code point, on both paths. At an invalid code point each keeps one 16-bit unit. Strings still index by 16-bit units (row 912), and a reader still splits such a character in two (row 931).
**Conditions:** Both paths. Valid code points only for the whole-character behaviour. String indexing and readers are not fixed.
**Consequence:** Characters past U+FFFF may be written in source and printed. Do not index a string by code points or read such characters through a reader and expect one unit.
**Evidence:** Five walk tests (one named, `tests/CharLiteralSupplementary.fss`) and their compiled twins. The report section holds the grammar rules, helpers and each test.
**Could not resolve:**
- "reads the short names that begin with two hexadecimal digits, as `'BETA'`, before a hexadecimal code": "before" could mean "in preference to" (as I read it) or "placed before a code in the literal", meaning `'BETA 03B2'`. Unclear wording.
- "an invalid code point": a lone surrogate, above U+10FFFF, or both? Unclear wording.
- "each keeps one 16-bit unit": keeps which unit, the low 16 bits? Unclear wording.
- "Evidence: observed in five walk tests, among them ...": only one test is named, so a worker cannot find the other four without the report.

## F-421

**Established:** In the one library, `CMP` agrees with `<`. `LEXICO` at `Unordered` follows the specification's table. `Integral` declares `DIVREM` and `DIVMOD`. `Maybe` has the getter `isNothing`. `DIVMOD` computes the floor quotient as the truncating quotient minus one where `MOD` and `REM` differ, so it raises `IntegerOverflow` only where the pair cannot fit, as at `ZZ32`'s least value `DIVMOD -1`. Both pairs throw `DivisionByZero` at a zero divisor, as `DIV` does. The compiler's prelude declares neither `DIVREM` nor `DIVMOD` (P-37).
**Conditions:** The one library, so walk now and both paths after the switch-over. Before the switch-over, compiled programs against the prelude have no `DIVREM`/`DIVMOD`.
**Consequence:** Under walk, `DIVREM` and `DIVMOD` can be used on any `Integral`. Do not use them in a compiled program against the prelude.
**Evidence:** `Library/FortressLibrary.fss` (`Integral`), the spec sections cited, four tests, the report and SKEPTIC sections.
**Could not resolve:**
- "`LEXICO` at `Unordered` follows the specification's table": the entry does not say what result that is. A worker must open the specification. Unclear wording, or an omission.
- "`CMP` agrees with `<`": did it disagree before, and on which types? Not said, though a worker may not need it.
- "where `MOD` and `REM` differ": the step-down rule for the floor quotient is clear.
- "`Integral` declares `DIVREM` and `DIVMOD`": "declares" means abstract or with a body? `Integral`'s implementors may need to define them. Unclear wording.
- Tests after the first are listed without a directory. Presumably `tests/`.
- "which pair" in "The compiler's prelude declares neither pair": `DIVREM` and `DIVMOD`, read from context. OK.

## P-174

**Decided:** A numeral's type exists only at compile time. A numeral without a radix point has type `NaturalNumeral`, and one with a radix point has type `RadixPointNumeral`, both from the Working Draft and both below `Numeral`. The numeral's numbers are the type's static parameters: digit count `n`, digits after the point `m`, radix `r`, and value `v` (the digits read as one integer in radix `r`). So `3.125` has type `RadixPointNumeral[\4, 3, 10, 3125\]`. Every number type, including library-defined ones, accepts numerals through a `coerce` that is generic over these numbers. A coercion body runs at compile time and has no method calls. A number used as a value in it converts in place to the type its position fixes (as P-173 does for numerals), and the compiler refuses it statically if it does not fit, so `Byte`'s coercion takes `where { v < 256 }`. Where nothing fixes a type, the value is a `ZZ`. The body calls the type's constructor on values computed from the numbers, and the compiler instantiates the coercion per numeral and folds it (P-176). No numeral value exists at run time. Numeral types have no getters, no `asFloat`, no `asString`, no `=` with a number type, and they appear only as the parameter type of a coercion or an operator. Numerals have no sign: `-3` is the target type's prefix `-` applied to the coerced `3`, and a type without `-` refuses it. Other numeral-only expressions fold first (P-173), and reach a type only through that type's coercion from the folded value's type, such as `QQ` for `1/2`, because coercions do not chain. The binary chapter's numeral coercion and `opr ||` are left out. This replaces `IntLiteral` (P-76) and `FloatLiteral` (P-172).
**Applies:** To every numeral and every number type, on both paths, I assume; the entry does not limit it to a path. Its stated reason: the Draft (`literals.tex:132-148`) means library designers to define numeral coercions, and the curator completes that design.
**Requires:** Write numeral coercions in this generic form, with a compile-time body, no method calls, and constraints in `where` clauses. Do not give numeral types run-time operations. Do not rely on chained coercions: for `1/2` into a type, that type needs a coercion from `QQ`. Do not build the binary chapter's numeral coercion or `opr ||`.
**Unfinished:** Two compiled-path departures. Inside a coercion body, a number at a call runs the declaration that takes it as a `ZZ`, not a more specific one its conversion reaches (row 1132). A numeral at another component's type, whose coercion converts a number that does not fit, is not refused statically (row 1131). The entry does not say how much of the rest is built (on walk or compiled).
**Could not resolve:**
- "with its four numbers as static parameters": `NaturalNumeral` in the `Byte` example has three (`n, r, v`), with no `m`. So a natural numeral has three, not four. The headline's "four numbers" fits only `RadixPointNumeral`. Unclear wording, or an inconsistency.
- "the four are naturals of any size; this implementation's `NN32` bound (P-40) is for sizes": does this mean the `NN32` bound on static size parameters does not apply to numeral parameters? Or that these parameters are sizes and so take the `NN32` bound? Read two ways. Unclear wording. The skill's SKILL.md says a numeral coercion's static parameters "follow their own rule" (in `revival-changes.md`, which I may not read).
- "a computation at compile time, with no method invocation" against "The coercion's body calls the type's constructor" and `roundDown(v, r, m)`: so function and constructor calls are allowed, and only dotted method calls are forbidden? Which calls are allowed is not stated. Unclear wording.
- "a number used as a value there converts where it stands ... into the type that its place fixes": which numbers, the static parameters `v`, `r` and so on? I think so. Unclear wording.
- "is written only as a coercion's or an operator's parameter type": which operators may take a numeral type? Only a type's prefix `-` is implied by the sign rule, but the sign rule says `-` applies to the coercion's result, not to the numeral. So it is unclear which operator takes a numeral parameter. Unclear wording.
- "the compiler instantiates it for the numeral and folds it (P-176)": does walk do the same, or does walk still use `IntLiteral`/`FloatLiteral`? Path and state are not stated. Unclear wording.
- `roundDown`, `roundUp` and `Interval`: illustrative names, not library functions I know. A library concept I lack, which does not block the reading.
- "Working Draft" against `Specification-1.0-frozen/`: I take them as the same document. Not a concept in the skill.
