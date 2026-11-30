<!-- The record-landing workflow's evidence of the gap ledger: each row that 39d771869..fc9b75abb opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- closed as FIXED: 119, 140, 332, 372, 431, 456, 457, 761, 872, 881, 887, 905, 915, 920, 924, 925, 927, 938, 1006, 1019, 1022, 1024, 1045, 1065, 1068, 1135
- rewritten: 579, 932, 939, 1151
- opened: 1162, 1163, 1164, 1165, 1166, 1167, 1168

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 119, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: a bare `ensures { e }`, the `provided` subclause omitted as the specification's grammar allows, crashes the desugarer
- Reproducer: `ProjectFortress/tests/EnsuresWithoutProvidedWalk.fss`
- Notes now: fixed `6fdfb985d`; full text: history, row 119
- The notes gained: fixed `6fdfb985d`;; they lost: `** bug! Non-top-level reference to imported FortressLibrary.true`. `DesugarerVisitor.translateEnsures` (`ProjectFortress/src/com/sun/fortress/interpreter/rewrite/DesugarerVisitor.java:1576`) substitutes the missing guard with a qualified `FortressLibrary.true` (`:1594-1598`), which the interpreter then refuses outside top level. Workaround: `ensures { e provided true }`. Probe `explorations/ru...

## Row 140, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: the library's `strToFloat` mis-parses a sign and overflows on a long mantissa under walk (the compiled prelude has no `strToFloat`): `strToFloat …
- Claim at the base: the library's `strToFloat` mis-parses a sign and overflows on a long mantissa under walk (the compiled prelude has no `strToFloat`): `strToFloat "-1.5"` is `-28.5`, and a 17-digit mantissa dies with `Overflow of ZZ32 100000000000000000`
- Reproducer: `ProjectFortress/tests/StrToFloatWalk.fss`
- Notes now: fixed `c94f7cefc`; full text: history, row 140
- The notes gained: fixed `c94f7cefc`;; they lost: `strToFloat` (`Library/FortressLibrary.fss:4606-4611` at c124c6b65, "Quick and dirty implementation") sums `10^k (both[\|both\| - 1 - k].codePoint - '0'.codePoint)` under `SUM[\ZZ32\]` over every character, sign included, so `-` counts as -3 and `"-1.5"` is (-3*100 + 1*10 + 5)/10 = -28.5; and `10^k` is a `ZZ32`, which overflows at the 10th digit; `"1.5"` parses right. Workaround: `parseFloat` i...

## Row 332, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library gap vs spec (library).
- Claim: the one library's `Maybe` has no `isNothing`, which the specification declares on it: under walk `Just[\ZZ32\](7).isNothing` is "Cannot find …
- Claim at the base: the one library's `Maybe` has no `isNothing`, which the specification declares on it: under walk `Just[\ZZ32\](7).isNothing` is "Cannot find definition for method isNothing", and compiled it answers `false`
- Reproducer: `ProjectFortress/tests/MaybeIsNothingWalk.fss`
- Notes now: fixed `c94f7cefc`; full text: history, row 332
- The notes gained: fixed `c94f7cefc`;; they lost: siblings: 331. `value trait Maybe[\T\]` (`Library/FortressLibrary.fss:1628-1638` at c124c6b65) declares `SQCAP`, the size, indexing, `map` and `ivmap`, no `isNothing`; the prelude declares `getter isNothing(): Boolean` (`Library/CompilerLibrary.fsi:224`, body `.fss:529`). Repair: `getter isNothing(): Boolean = NOT self.holds` on the one library's `Maybe`; `Just`'s `holds` is `true` (`FortressLi...

## Row 372, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a cyclic trait hierarchy, `trait X extends Y end` with `trait Y extends X end`, overflows the stack with no source location instead of …
- Claim at the base: under walk, a cyclic trait hierarchy, `trait X extends Y end` with `trait Y extends X end`, overflows the stack with no source location instead of being diagnosed
- Reproducer: `ProjectFortress/tests/CyclicTraitHierarchyWalk.fss`
- Notes now: fixed `7ae58b5ef`; full text: history, row 372
- The notes gained: fixed `7ae58b5ef`;; they lost: siblings: 407. Walk dies with `StackOverflowError`: the topological sort recurses on `getExtends()` with no in-progress mark (`interpreter/evaluator/types/FTraitOrObject.java:245-247` at c124c6b65). `X[\T\] extends Y[\T\]` and `trait T[\X extends N\] extends T[\N\]` overflow alike. The compiled checker refuses each, 'Cyclic type hierarchy' (`TypeHierarchyChecker.scala:199-200`). Fix: a visiting...

## Row 431, closed as FIXED

- Section: 6. Integer arithmetic. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: `genZZ.perturb` in `Library/QuickCheck.fss` recurses on its argument shifted left by 32 where peeling 32 bits at a time needs a right shift, so only a …
- Claim at the base: `genZZ.perturb` in `Library/QuickCheck.fss` recurses on its argument shifted left by 32 where peeling 32 bits at a time needs a right shift, so only a large `ZZ`'s low 32 bits reach the generator, and one outside `ZZ64` raises: under walk it answers 2^40+7 and 2^50+7 alike, and raises at 2^70+7
- Reproducer: `ProjectFortress/tests/GenZZPerturbWalk.fss`
- Notes now: fixed `c94f7cefc`; full text: history, row 431
- The notes gained: fixed `c94f7cefc`;; they lost: `Library/QuickCheck.fss:322` is `perturb(big(obj.asZZ64 LSHIFT 32), ...)`, which stays within 64 bits and ends; the team's `obj LSHIFT 32` never ends on a `BigNum` (`OutOfMemoryError` in `ReflectiveQuickCheckTest`). Probe of `explorations/reviews/quickcheck-widen.md`, 7.3, with a `catch`: '2^40 + 7: 1001751898', '2^50 + 7: 1001751898', '2^70 + 7: IntegerOverflow'. No test sees it: `genZZ.genera...

## Row 456, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: under `walk`, `LessThan`'s and `GreaterThan`'s `CMP` against another total comparison answer the converse of their own `<`: `LessThan < EqualTo` is …
- Claim at the base: under `walk`, `LessThan`'s and `GreaterThan`'s `CMP` against another total comparison answer the converse of their own `<`: `LessThan < EqualTo` is `true` and `LessThan CMP EqualTo` is `GreaterThan`
- Reproducer: `ProjectFortress/tests/ExclusionRemainderRungH.fss`
- Notes now: fixed `c94f7cefc`; full text: history, row 456
- The notes gained: fixed `c94f7cefc`;; they lost: siblings: 457, 462. `LessThan`'s `CMP` at a `TotalComparison` is `GreaterThan` and `GreaterThan`'s `LessThan` (`Library/FortressLibrary.fss:187`, `:199` at c124c6b65); the prelude's answer `LessThan` and `GreaterThan` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1551`, `:1571`). Walk's `TotalComparison` extends `Comparison` and `StandardMinMax` only (`:159-160`), so no `StandardTotalOrd...

## Row 457, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: under `walk`, a total comparison `LEXICO Unordered` answers `Unordered`, where the specification gives the left argument: `LessThan LEXICO Unordered` …
- Claim at the base: under `walk`, a total comparison `LEXICO Unordered` answers `Unordered`, where the specification gives the left argument: `LessThan LEXICO Unordered` and `GreaterThan LEXICO Unordered` are `Unordered`
- Reproducer: `ProjectFortress/tests/LexicoUnorderedWalk.fss`
- Notes now: fixed `c94f7cefc`; full text: history, row 457
- The notes gained: fixed `c94f7cefc`;; they lost: Only `Comparison`'s `opr LEXICO(self, other:Comparison) = Unordered` applies (`Library/FortressLibrary.fss:138`, at d4d454f9d): `TotalComparison` declares `LEXICO` at a `TotalComparison` and at thunks only (`:177-179`). The lazy form follows the table: `LessThan LEXICO: Unordered` is `LessThan` (`compile-ladder/climb-batch-13/RECORD.md:174`), and a `()->Comparison` thunk reaches `:179` and `:21...

## Row 579, rewritten (claim, class, reproducer, notes)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker refuses the floor and ceiling brackets, `truncate` and `even` of a natural numeral, as `\|\7/\|`: the brackets and `truncate` as an ambiguous coercion between `QQ`'s and `RR32`'s, `even` as not applicable, though its default `ZZ32` takes them
- Claim at the base: against the one library the compiled checker refuses the floor and ceiling brackets of a `ZZ32` and of a numeral as an ambiguous coercion, and types `round` of a `ZZ32` at `QQ`'s `ZZ`
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryIntegralNumeral.test`
- Notes now: siblings: 1000. `Integral`'s api states both brackets and `round(self)` (`Library/FortressLibrary.fsi`, trait `Integral`), so a `ZZ32` variable's brackets and `round` compile and answer `ZZ32` (`one_library_tests/OneLibraryIntegralBrackets`). A numeral reaches no inherited method of the self-typed `Integral` through its default: 'Ambiguous coercion in call to operator \|\_/\|: ... QQ->ZZ; RR32->ZZ64.' and 'Integral[\I\]->Boolean is not applicable to an argument of type NaturalNumeral[\1,10,7\].' An `RR64`'s and a radix-point numeral's `round` is row 1000's.
- The notes gained: api states both brackets and `round(self)` (`Library/FortressLibrary.fsi`, trait `Integral`), so a `ZZ32` variable's brackets and `round` compile and answer `ZZ32` (`one_library_tests/OneLibraryIntegralBrackets`). A numeral reaches no inherited method of the self-typed `Integral` through its default: 'Ambiguous coercion in call to operator \|\_/\|: ... QQ->ZZ; RR32->ZZ64.' and 'Integral[\I\]->Boolean is not applicable to an argument of type NaturalNumeral[\1,10,7\].' An `RR64`'s and a radix-point numeral's `round` is row 1000's.; they lost: body declares both brackets and `round(self)` (`Library/FortressLibrary.fss:792-794` at dcd3f310e) and its api (`Library/FortressLibrary.fsi:471`) does not, so only other types' apply: at c124c6b65, "Ambiguous coercion ... QQ->ZZ." and "Function body has type ZZ, but declared return type is ZZ32.". Repair: `Integral`'s api states the three. An `RR64`'s and a radix-point numeral's `round` is row...

## Row 761, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, an object or trait whose method has a parameter type with a `bool` static argument stops at load, 'subtypeCompareTo(BoolArg, BoolArg) is …
- Claim at the base: under walk, an object or trait whose method has a parameter type with a `bool` static argument stops at load, 'subtypeCompareTo(BoolArg, BoolArg) is not implemented': `unflag[\bool b\](f: Flag[\b\])` or `unflagTrue(f: Flag[\true\])` in `object O`, for `object Flag[\bool b\](v: ZZ32)`
- Reproducer: `ProjectFortress/tests/BoolStaticArgMethod.fss`
- Notes now: fixed `7ae58b5ef`; full text: history, row 761
- The notes gained: fixed `7ae58b5ef`; full text: history, row 761; they lost: siblings: 307, 763, 764. `NodeComparator.subtypeCompareTo(StaticArg, StaticArg)` has its `BoolArg` case commented out (`ProjectFortress/src/com/sun/fortress/nodes_util/NodeComparator.java:410-428` at 3aea3da53), reached when `FTraitOrObjectOrGeneric.initializeFunctionalMethods` sorts the declarations (`FTraitOrObjectOrGeneric.java:78`). A top-level function or a field of such a type runs, and s...

## Row 872, closed as FIXED

- Section: 10. Strings, maps and printing. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: `Char`'s `asString` of a character past U+FFFF answers the one-character string of its low 16 bits, under walk's glue, the helper …
- Claim at the base: `Char`'s `asString` of a character past U+FFFF answers the one-character string of its low 16 bits, under walk's glue, the helper `simpleChar.charToString` and the compiled prelude alike: `char(66560).asString`, U+10400, equals `char(1024).asString`, U+0400
- Reproducer: `ProjectFortress/tests/CharAsStringSupplementaryWalk.fss`
- Notes now: fixed `8eb16ab54`; full text: history, row 872
- The notes gained: fixed `8eb16ab54`; full text: history, row 872; they lost: Walk's glue `Char$ToString` is `String.valueOf((char) val)` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/FChar.java:100-102`); the helper `Char`'s `asString` names is `Character.toString((char)x)` (`nativeHelpers/simpleChar.java:16-19`); the prelude's `Character` `asString` calls it (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1065`). `FlatString.javaIndexOf` name...

## Row 881, closed as FIXED

- Section: 6. Integer arithmetic. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library gap vs spec (library).
- Claim: `DIVREM` and `DIVMOD`, which the operators chapter specifies on the integers as the pair of quotient and remainder of the truncating and of the floor …
- Claim at the base: `DIVREM` and `DIVMOD`, which the operators chapter specifies on the integers as the pair of quotient and remainder of the truncating and of the floor division, are declared by neither library: `m DIVREM two` on `ZZ32` is refused, 'Operator DIVREM is not defined.', under walk and on the compiled path
- Reproducer: `ProjectFortress/tests/DivRemDivModWalk.fss`
- Notes now: fixed `c94f7cefc`; full text: history, row 881
- The notes gained: fixed `c94f7cefc`; full text: history, row 881; they lost: siblings: 792. At 97a416b18 no `opr DIVREM` or `opr DIVMOD` in `Library/` or `ProjectFortress/LibraryBuiltin/` (`git grep -n DIVREM`), but for `Library/incomplete/basic/Fortress.Number.fsi:130-131`, which no build reads. The same refusal on the compiled path (`bin/fortress compile` of the test's program). Workaround: `(a DIV b, a REM b)`, and for `DIVMOD` the floor quotient `(a - a MOD b) DIV b...

## Row 887, closed as FIXED

- Section: 6. Integer arithmetic. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: `ZZ`'s `CHOOSE` answers `1` where the specification's zero rule gives `0`, at `k < 0` or `k > n` for a natural `n`: `3 CHOOSE 5`, `0 CHOOSE 1` and `5 …
- Claim at the base: `ZZ`'s `CHOOSE` answers `1` where the specification's zero rule gives `0`, at `k < 0` or `k > n` for a natural `n`: `3 CHOOSE 5`, `0 CHOOSE 1` and `5 CHOOSE -1` are `1` under walk and through its helper compiled, where the fixed widths give `0`
- Reproducer: `ProjectFortress/tests/ChooseZZOutOfRangeWalk.fss`
- Notes now: fixed `8eb16ab54`; full text: history, row 887
- The notes gained: fixed `8eb16ab54`; full text: history, row 887; they lost: siblings: 337. `simpleArbitraryPrecisionArith.choose` (`ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleArbitraryPrecisionArith.java:164-177`), copied from walk's `BigNum.choose` (`interpreter/glue/prim/BigNum.java:326-345`, at 647163a9c4), swaps `k` with `n - k` where `n - k < k`, so a negative `k` gives its loop no step and the result stays `1`; a negative `n` gives `1` too. The fixe...

## Row 905, closed as FIXED

- Section: 6. Integer arithmetic. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (specification).
- Claim: Appendix I cites the library's apis by line in nine places, and at least five of its seven citations of `Library/FortressLibrary.fsi` name other …
- Claim at the base: Appendix I cites the library's apis by line in nine places, and at least five of its seven citations of `Library/FortressLibrary.fsi` name other declarations than their sentences claim: lines 459--460, cited for `LSHIFT` and `RSHIFT` on every integer type, hold `DOT` and `TIMES`
- Reproducer: none
- Notes now: fixed `c94f7cefc`; Appendix I's prose: its 24 citations of the library name each declaration by its name and file, not by line; full text: history, row 905
- The notes gained: fixed `c94f7cefc`; Appendix I's prose: its 24 citations of the library name each declaration by its name and file, not by line; full text: history, row 905; they lost: Read at 551b02858 (`Specification/appendices/changes.tex:1613`, `:1749`, `:1861`, `:1902`, `:2684`): 433--436, cited for `AnyIntegral`, hold `QQ`'s `^`, `floor` and `ceiling`; 510--511, for the integers' exclusions, `NN64`'s `-` and `DOTMINUS`; 387--388, for `QQ`'s four traits, `RR64`'s `MAXNUM`; 291--296, for `RR64`'s coercion from `RR32`, `Number`'s `asFloat` and `=`. Each library edit shifts...

## Row 915, closed as FIXED

- Section: 10. Strings, maps and printing. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: `\|\|` of a string and a `Char` past U+FFFF keeps only the character's low 16 bits: under walk `"x" \|\| '1F600'` is two units, `x` and U+F600, and …
- Claim at the base: `\|\|` of a string and a `Char` past U+FFFF keeps only the character's low 16 bits: under walk `"x" \|\| '1F600'` is two units, `x` and U+F600, and compiled the same
- Reproducer: `ProjectFortress/tests/ConcatenateCharSupplementaryWalk.fss`
- Notes now: fixed `8eb16ab54`; full text: history, row 915
- The notes gained: fixed `8eb16ab54`; full text: history, row 915; they lost: siblings: 872. Walk: `FlatString`'s `\|\|(self, b:Char)` calls `flatConcat(self, b)`, bound to the glue `FlatString$Concat`, which takes `other.getString()`, and `FChar.getString` is `String.valueOf((char) val)` (`Library/FlatString.fss:96-97`, `:144-149`; `interpreter/glue/prim/FlatString.java:173-178`; `interpreter/evaluator/values/FChar.java:97-102`, at 1176c7979). Compiled: `JavaString`'s `...

## Row 920, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk a binding cannot take apart a tuple under a type assumption: `(a, k) = (Leaf, 3) asif (Named, ZZ32)` stops, "RHS does not yield a tuple"
- Reproducer: `ProjectFortress/tests/AsIfTupleWalk.fss`
- Notes now: fixed `6fdfb985d`; full text: history, row 920
- The notes gained: fixed `6fdfb985d`; full text: history, row 920; they lost: The message is `interpreter/evaluator/BuildLetEnvironments.java:106`: the `FAsIf` wrapper (`interpreter/evaluator/values/FAsIf.java`) is no tuple. The compiled path takes the tuple apart (AsIfCallsCompiled). The library puts an assumption on a tuple as a comprehension's element (`String.fss:468`, `:471`).

## Row 924, closed as FIXED

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (parser).
- Claim: the parser reads one 16-bit unit as the character of a character literal, so a character past U+FFFF written as itself is refused, alone, `'😀'`, or …
- Claim at the base: the parser reads one 16-bit unit as the character of a character literal, so a character past U+FFFF written as itself is refused, alone, `'😀'`, or followed by a space and its code, `'😀 1f600'`: "Syntax Error"; its code alone, `'1f600'`, reads 128512
- Reproducer: `ProjectFortress/tests/CharLiteralSupplementary.fss`
- Notes now: fixed `8eb16ab54`; full text: history, row 924
- The notes gained: fixed `8eb16ab54`; full text: history, row 924; they lost: The single-character and redundant choices of `CharLiteralContent` take `a1:(!InvalidCharLiteralContent _)`, one Java `char` (`ProjectFortress/src/com/sun/fortress/parser/Literal.rats:447`, `:453`), so a supplementary character's high surrogate is read alone and the low one stands where the space or the closing mark must be. A sweep with `Parser.parseString` of the form 'character, space, code'...

## Row 925, closed as FIXED

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (parser).
- Claim: a character literal of a short name that the parser lists and that begins with two hexadecimal digits of one case, as `'BETA'`, `'delta'`, `'CAP'` or …
- Claim at the base: a character literal of a short name that the parser lists and that begins with two hexadecimal digits of one case, as `'BETA'`, `'delta'`, `'CAP'` or `'DEL'`, is refused: "Syntax Error: a hexadecimal character literal has fewer than four hexadecimal digits"; `'ALPHA'` reads 913
- Reproducer: `ProjectFortress/tests/CharLiteralShortName.fss`
- Notes now: fixed `8eb16ab54`; full text: history, row 925
- The notes gained: fixed `8eb16ab54`; full text: history, row 925; they lost: `CharLiteralContent` tries `UnicodeCharLiteralContent` before the names (`ProjectFortress/src/com/sun/fortress/parser/Literal.rats:198-200`); `UnicodeHexChar`'s `ErrorProduction2` (`:473-477`) takes the two digits and commits. Eleven names: BETA DELTA beta delta CAP CAPCAP CENTS DEGREES DEL CBRT DASHV. `Parser.parseString` of `c = 'BETA'` on the base's and rung C's classes: the message above bo...

## Row 927, closed as FIXED

- Section: 10. Strings, maps and printing. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: a `Char` past U+FFFF written through a `Writer` keeps only its low 16 bits: under walk `w.write(char(128512))` to a file reads back as U+F600, on the …
- Claim at the base: a `Char` past U+FFFF written through a `Writer` keeps only its low 16 bits: under walk `w.write(char(128512))` to a file reads back as U+F600, on the glue before the writer moved and on `fileOps.jbwWriteChar` after
- Reproducer: `ProjectFortress/tests/WriterCharSupplementaryWalk.fss`
- Notes now: fixed `8eb16ab54`; full text: history, row 927
- The notes gained: fixed `8eb16ab54`; full text: history, row 927; they lost: siblings: 915. `jbwWriteChar` (`ProjectFortress/src/com/sun/fortress/nativeHelpers/fileOps.java:100`) calls `FortressBufferedWriter.write(int)`, which calls `java.io.BufferedWriter.write(int)`, one 16-bit unit (`compiler/runtimeValues/FortressBufferedWriter.java:38-40`), at 85236bf98; the glue took `FChar.getString`, `String.valueOf((char) val)` (row 915). The old and the new code wrote the sam...

## Row 932, rewritten (claim, status, class, reproducer, notes) (changed after the landing)

- Section: 9. Arrays, vectors and matrices. Status: FIXED at the base, RETIRED. Class: —.
- Claim: under walk, a subscript out of the bounds of a `PrimitiveArray`, `PrimImmutableArray` or `PrimImmutableRR64Array` ends with Java's `ArrayIndexOutOfBoundsException`, not the library's `FailCalled`: the team's design, not a gap
- Claim at the base: under walk, a subscript out of the bounds of a `PrimitiveArray` or a `PrimImmutableArray` ends the run with a raw …
- Reproducer: none
- Notes now: siblings: 939. By the curator's ruling of 2026-11-30, the native array is the library's performance linchpin: its subscript calls `get` and `put` unchecked (`ProjectFortress/LibraryBuiltin/NativeArray.fss:17`, `:19`, `:29`, `:39`), the library checks bounds above it, and an index out of bounds, which those checks should prevent, gets Java's runtime exception. The check of b465ba04a and its test were removed in a2fdc0b4be. Run at a2fdc0b4be: `a = array[\String\](2).fill("x")`, `println(a[5])` under `bin/fortress`: 'java.lang.ArrayIndexOutOfBoundsException: Index 5 out of bounds for length 2'.
- The notes gained: siblings: 939. By the curator's ruling of 2026-11-30, the native array is the library's performance linchpin: its subscript calls `get` and `put` unchecked (`ProjectFortress/LibraryBuiltin/NativeArray.fss:17`, `:19`, `:29`, `:39`), the library checks bounds above it, and an index out of bounds, which those checks should prevent, gets Java's runtime exception. The check of b465ba04a and its test were removed in a2fdc0b4be. Run at a2fdc0b4be: `a = array[\String\](2).fill("x")`, `println(a[5])` under `bin/fortress`: 'java.lang.ArrayIndexOutOfBoundsException: Index 5 out of bounds for length 2'.; they lost: fixed `b465ba04a`; full text: history, row 932

## Row 938, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk `wait()` and `val()` on a spawned thread that completes abruptly spin forever: on `spawn do 1 DIV z end` neither returns, where `val` …
- Claim at the base: under walk a spawned thread that completes abruptly never becomes ready: `wait()` and `val()` on `spawn do 1 DIV 0 end` spin forever, where `val` throws the deferred exception and `wait` returns
- Reproducer: `ProjectFortress/tests/SpawnAbruptCompletionWalk.fss`
- Notes now: fixed `7ae58b5ef`; full text: history, row 938
- The notes gained: fixed `7ae58b5ef`; full text: history, row 938; they lost: siblings: 61, 82. `SpawnTask.compute` sets `resultIsReady` only after `fcn.functionInvocation` returns (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/tasks/SpawnTask.java:30-39` at 157323e51), and `result()` and `waitForResult()` spin until it is set (`:56-68`), so a thrown exception leaves both spinning and `ready()` false. The section's note says deferred exceptions are not yet...

## Row 939, rewritten (claim, status, class, notes) (changed after the landing)

- Section: 9. Arrays, vectors and matrices. Status: DUPLICATE at the base, RETIRED. Class: —.
- Claim: under walk, a subscript outside a 0-based native array, a `PrimitiveArray` or a `PrimImmutableArray` such as `System`'s `args`, ends with Java's out-of-bounds exception, not the library's bounds check: the team's design, not a gap
- Claim at the base: under walk, a subscript outside a 0-based primitive array, a `PrimitiveArray` or a `PrimImmutableArray` such as `System`'s `args`, ends the run with …
- Reproducer: none
- Notes now: siblings: 932. The curator's ruling of 2026-11-30 on row 932 covers it: the native arrays' subscript is unchecked by the team's design (`ProjectFortress/LibraryBuiltin/NativeArray.fss:17`, `:29`), and an index out of bounds gets Java's runtime exception. Run at 157323e51: `args[\|args\|]` under `bin/fortress` with four arguments: 'Array index 4 out of bounds, length=4' in an `InterpreterBug`; row 932 holds the run at a2fdc0b4be.
- The notes gained: siblings: 932. The curator's ruling of 2026-11-30 on row 932 covers it: the native arrays' subscript is unchecked by the team's design (`ProjectFortress/LibraryBuiltin/NativeArray.fss:17`, `:29`), and an index out of bounds gets Java's runtime exception. Run at 157323e51: `args[\|args\|]` under `bin/fortress` with four arguments: 'Array index 4 out of bounds, length=4' in an `InterpreterBug`; row 932 holds the run at a2fdc0b4be.; they lost: duplicate of row 932; full text: history, row 939

## Row 1006, closed as FIXED

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk a postfix operator directly after an exponentiation, `n^2!` or `n^T!`, is refused, where the reassociation applies the operator to the …
- Claim at the base: under walk a postfix operator directly after an exponentiation, `n^2!` or `n^T!`, is refused, where the reassociation applies the operator to the power and the compiled path runs it
- Reproducer: `ProjectFortress/tests/PostfixAfterExponentiation.fss`
- Notes now: fixed `6fdfb985d`; full text: history, row 1006
- The notes gained: fixed `6fdfb985d`; full text: history, row 1006; they lost: siblings: 158. `Syntax Error: an exponentiation should not be immediately followed by a non-expression element.`: walk's postfix branch refuses an operand that is an exponentiation (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:971-974`, at `21045c6c65`). The section makes an error only of an exponentiation followed by a subscripting or an exponentiation. Compiled,...

## Row 1019, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, an immutable top-level variable of arrow type keeps a generic function as it is, not its instance at that type: for a top-level `g: …
- Claim at the base: under walk, an immutable top-level variable of arrow type keeps a generic function as it is, not its instance at that type: for a top-level `g: Vector[\RR64,3\] -> Vector[\RR64,3\] = half`, `g(w)` runs for a `w: Vector[\RR64,2\]`
- Reproducer: `ProjectFortress/tests/GenericFunctionTopLevelVariableWalk.fss`
- Notes now: fixed `7ae58b5ef`; full text: history, row 1019
- The notes gained: fixed `7ae58b5ef`; full text: history, row 1019; they lost: siblings: 156. A parameter, a local variable declared with the type, an assignment and a mutable top-level variable receive the instance (`values/NonPrimitive.java`, `buildEnvFromParams`; `BaseEnv.java`, `putVariable` and `assignValue`), and refuse the call: 'Closure/Constructor for half param 1 (x:Vector[\RR64,3\]) got arg __DefaultVector[\RR64,2\]'. The immutable top-level binding is a lazily...

## Row 1022, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk an array literal bound in a block to a declared array type of another size is not refused: `a: ZZ32[4] = [27 16 27]` binds an array of …
- Claim at the base: under walk an array literal bound in a block to a declared array type of another size is not refused: `a: ZZ32[4] = [27 16 27]` binds an array of three elements, and `a[1]` is 16; the same declaration at the top level is refused
- Reproducer: `ProjectFortress/tests/BlockArrayLiteralSize.fss`
- Notes now: fixed `6fdfb985d`; full text: history, row 1022
- The notes gained: fixed `6fdfb985d`; full text: history, row 1022; they lost: siblings: 49, 104. `LHSEvaluator.forLValue` stores the array that `libraryArray` builds at the literal's own extents and never compares it with the declared type (`LHSEvaluator.java:204-206` at 06b90ba6cf); the top-level binding checks it in `BuildEnvironments.forVarDecl4`, 'Type mismatch binding __DefaultVector[\ZZ32,3\] ... to shp (type Array1[\ZZ32,0,4\])' (test `TopLevelArrayLiteralSize`)....

## Row 1024, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk a `var` variable declared in a block with an array type and bound to an array literal is bound immutable: `var t: ZZ32[2] = [5 6]` then `t …
- Claim at the base: under walk a `var` variable declared in a block with an array type and bound to an array literal is bound immutable: `var t: ZZ32[2] = [5 6]` then `t := u`, `u` an array of that type, stops with `Cannot assign to immutable t`; the same declaration at the top level is mutable
- Reproducer: `ProjectFortress/tests/ArrayLiteralLocalVar.fss`
- Notes now: fixed `6fdfb985d`; full text: history, row 1024
- The notes gained: fixed `6fdfb985d`; full text: history, row 1024; they lost: siblings: 49, 104, 142. `LHSEvaluator.forLValue` stores the built array with `putValue`, whatever the declaration's mutability (`LHSEvaluator.java:204-206` at 06b90ba6cf); its arm for a value that is no paste stores a variable. `t: ZZ32[2] := [5 6]` does the same. Assigning an element, `t[0] := 9`, works. Workaround: bind the literal to an immutable name and initialize the `var` from it.

## Row 1045, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (tests).
- Claim: `ProjectFortress/tests/XXXNonValueOfValue.fss`, the team's expected-failure test of an object that is no value object below a value trait, fails …
- Claim at the base: `ProjectFortress/tests/XXXNonValueOfValue.fss`, the team's expected-failure test of an object that is no value object below a value trait, fails before that check, 'Variable f is not defined.', so it would stay green if the check were lost
- Reproducer: `ProjectFortress/tests/NonValueOfValue.fss`
- Notes now: fixed `7ae58b5ef`; full text: history, row 1045
- The notes gained: fixed `7ae58b5ef`; full text: history, row 1045; they lost: siblings: 115. Its trait's method calls the getter `f` as `f()` (`ProjectFortress/tests/XXXNonValueOfValue.fss:18`), which the disambiguator refuses under walk before any type is built: `cd ProjectFortress && ../bin/fortress tests/XXXNonValueOfValue.fss` prints 'XXXNonValueOfValue.fss:18:41: Variable f is not defined.' at fcdf7bc2da. The refusal itself is held by `ProjectFortress/tests/NonValue...

## Row 1065, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-BOUNDED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk a `typecase` arm that is a tuple of a name and a type binds the name to the whole selector, not to its element: `(first, ZZ32) => first` …
- Claim at the base: under walk a `typecase` arm that is a tuple of a name and a type binds the name to the whole selector, not to its element: `(first, ZZ32) => first` gives `("s", 3)` for `("s", 3)`, where `(first, second)` binds each element
- Reproducer: `ProjectFortress/tests/TypecaseTupleArmMixedBinderWalk.fss`
- Notes now: fixed `6fdfb985d`; full text: history, row 1065
- The notes gained: fixed `6fdfb985d`; full text: history, row 1065; they lost: siblings: 498, 1064. Compiled, the name is unbound, as in row 498: `NoClassDefFoundError: PArmTupleMixedC$first` on 1609258002's code, for `typecase p of (first, ZZ32) => typecase first of String => ... end` with `p: (String, ZZ32)`. The disambiguator rewrites the arm into a pattern of a binder over `Any` beside a type pattern (`compiler/disambiguator/TypeDisambiguator.java`, `typeToPatternBind...

## Row 1068, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, the names of a `typecase` clause's tuple pattern that holds an element given by its type alone are not bound to their elements: `(s: …
- Claim at the base: under walk, the names of a `typecase` clause's tuple pattern that holds an element given by its type alone are not bound to their elements: `(s: String, ZZ32) => tag(s)` passes the whole tuple to `tag(x: String)`, 'got arg (m,1)'
- Reproducer: `ProjectFortress/tests/TypecaseTypeOnlyElementWalk.fss`
- Notes now: fixed `6fdfb985d`; full text: history, row 1068
- The notes gained: fixed `6fdfb985d`; full text: history, row 1068; they lost: siblings: 498, 964. `Evaluator.forTypecase` collects only the pattern's names, binds a single name to the whole value, and pairs several names with the elements from the first, skipping no type-only element (`interpreter/evaluator/Evaluator.java:1530-1551` at 173fc4a21f). The checker types `s` as `String`; the compiled path binds it to its element and prints `string m`. Workaround: name every e...

## Row 1135, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk a numeral type written as a static parameter's bound or as a `typecase` arm's type loads and runs: `bnd[\T extends NaturalNumeral[\1, 10, …
- Claim at the base: under walk a numeral type written as a static parameter's bound or as a `typecase` arm's type loads and runs: `bnd[\T extends NaturalNumeral[\1, 10, 3\]\](x: ZZ32): ZZ32 = x` loads, where the text makes it a static error (P-174) and the checker refuses it
- Reproducer: `ProjectFortress/tests/NumeralTypeBoundWalk.fss`
- Notes now: fixed `7ae58b5ef`; full text: history, row 1135
- The notes gained: fixed `7ae58b5ef`; full text: history, row 1135; they lost: siblings: 1124, 974, 981. Walk's load check reads the extends, comprises and static-argument forms, a return type, a variable's and a field's type and an object's value parameters, and no other (`checkNumeralTypesWritten`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildEnvironments.java:1212-1261` at 750e37dea6). The arm: `tests/XXXNumeralTypeTypecaseWalk.fss`. The checker ref...

## Row 1151, rewritten (claim, notes)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the checker refuses a numerals' array literal at a declared number array type: `g : RR64[3] = [ 0.0 1.0 3.14 ]`, 'Right-hand side has type Array1[\OR(RadixPointNumeral[\2,1,10,0\], ...),0,3\], but declared type is Array1[\RR64,0,3\]', as is `ZZ32[2] = [5 6]`; walk binds both
- Claim at the base: compiled against the one library, an array literal of radix-point numerals bound at a declared `RR64` array type is refused, 'Right-hand side has type Array1[\OR(RadixPointNumeral[\2,1,10,0\], ...),0,3\], but declared type is Array1[\RR64,0,3\]'; walk binds it
- Reproducer: `ProjectFortress/tests/sequivTest.fss`
- Notes now: The team's `sequivTest.fss:36`, the one library's only error in the file at the gate's step 7. `fortress typecheck` with `FORTRESS_LIBRARY=one` on `tests/ArrayLiteralLocalVar.fss`: 'Right-hand side has type Array1[\OR(NaturalNumeral[\1,10,7\],NaturalNumeral[\1,10,8\]),0,2\], but declared type is Array1[\ZZ32,0,2\]'. The checker types the literal at the union of its elements' numeral types. By P-173 the literal is of the declared type under either reading where each numeral fits that element type and both readings agree; open: a literal at `QQ[3]`, where they differ.
- The notes gained: `sequivTest.fss:36`, the one library's only error in the file at the gate's step 7. `fortress typecheck` with `FORTRESS_LIBRARY=one` on `tests/ArrayLiteralLocalVar.fss`: 'Right-hand side has type Array1[\OR(NaturalNumeral[\1,10,7\],NaturalNumeral[\1,10,8\]),0,2\], but declared type is Array1[\ZZ32,0,2\]'. The checker types the literal at the union of its elements' numeral types. By P-173 the literal is of the declared type under either reading where each numeral fits that element type and both readings agree; open: a literal at `QQ[3]`, where they differ.; they lost: `g : RR64[3] = [ 0.0 1.0 3.14 ]` (`ProjectFortress/tests/sequivTest.fss:36`); the gate's step 7 on `3815c21612`, the one library's only error in the file; the count of 2026-11-24 stops it at typecheck too (`compile-ladder/suite-compiled-2026-11-24/programs.tsv`). The checker types the literal at the union of its elements' numeral types. By P-173 the literal is an `RR64[3]` under either reading:...

## Row 1162, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker does not bind `outcome` in a function's `ensures` clause: `positive(x: ZZ32): ZZ32 ensures { outcome > 0 provided true } = x` is refused, 'Variable 'outcome' not found', with or without the `provided` part; walk binds it
- Reproducer: `ProjectFortress/compiler_tests/XXXEnsuresOutcomeBound.test`
- Notes: siblings: 119, 701, 781. `fortress typecheck` refuses it against the prelude and with `FORTRESS_LIBRARY=one`; `functions.tex:519-522` binds `outcome` implicitly to the return value. The disambiguator puts `outcome` in scope (`scala_src/disambiguator/ExprDisambiguator.scala:552`); where the checker loses it is not traced. Once the checker binds it, the code generator still refuses the contract (row 701).

## Row 1163, opened

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a postfix operator after the exponentiation of a subscripted element, `a[1]^2!`, is refused, 'Syntax Error: an exponentiation should not be immediately followed by a postfix operator.', where the reassociation applies the operator to the power and the compiled path runs it
- Reproducer: `ProjectFortress/tests/XXXPostfixAfterSubscriptPower.fss`
- Notes: siblings: 1006. `Evaluator.forMathPrimary` refuses a math primary that ends in an exponentiation where a postfix operator follows (`interpreter/evaluator/Evaluator.java:1255-1259`, at the rung's head): row 1006's reading of `a^b!`, which the section's fork W1 kept as one of "the two refusals of that rule", though the rule (`juxtameaning.tex:150-151`) names only a subscripting or an exponentiation after an exponentiation. Compiled, `V[1]^2!` is `1036` for an object `V` whose `opr [i: ZZ32]` gives `i + 5` and `opr (x: ZZ32)!` adding 1000. Workaround: `(a[1]^2)!`.

## Row 1164, opened

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a `typecase` clause whose tuple pattern names two elements `_` stops when it is taken, 'Redefinition of Var/value _', where a tuple binding `(_, _) = p` binds no name
- Reproducer: none
- Notes: siblings: 143, 1068. `Evaluator.bindByPosition` binds every plain pattern's name, `_` among them, as the old pairing did (`interpreter/evaluator/Evaluator.java:1492-1509`); the same on the base's code. Command: `bin/fortress P.fss` with `typecase p of (_: String, _: ZZ32) => "wild" else => "other" end` for `p = ("w", 1)`. The typecase chapter says nothing of `_` in a pattern. Workaround: give the elements distinct names.

## Row 1165, opened

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses as unreachable a `typecase` clause whose tuple pattern nests a tuple at an element of static type `Any`: for `a: Any, b: Any`, `typecase (a, b) of (ZZ32, q: (s: String, ZZ32)) => s` is refused, 'is unreachable'; walk takes it for `(3, ("k", 4))`
- Reproducer: `ProjectFortress/compiler_tests/XXXTypecaseNestedTupleUnderAny.test`
- Notes: siblings: 1064, 1081. A value of `Any` can be a tuple, so the clause's type meets the selector's; with `b: (Any, Any)` the checker accepts the clause, on the prelude and with `FORTRESS_LIBRARY=one`. Where the checker decides reachability is not traced. Workaround: declare the element at a tuple type.

## Row 1166, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a `try` whose block ignores a pair-valued call, `ignore(f())` for `f: () -> (ZZ32, ZZ32)`, then answers a `Boolean`, with a `catch` clause naming `DivisionByZero`, fails the JVM's verification when its class loads: 'Inconsistent stackmap frames at branch target 60'
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryTryIgnorePair.test`
- Notes: siblings: 322, 526, 891. Under the one library, probes of rung N (`bin/fortress compile` and `run`, FORTRESS_LIBRARY=one): the same function with `f: () -> ZZ32` runs, so does `(a, b) = f()` in the `try`, and so does `ignore(f())` of the pair outside a `try`. The failing frame holds the `catch` variable and an `FBoolean` where the join expects `FValue` and `FBoolean`. `tests/DivRemDivModWalk.fss` meets it compiled in its helper `dividesByZero`. Not traced further.

## Row 1167, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: the one library's `Condition` api leaves out `getDefault`, which its component declares on `Condition` and which `Just` and `Nothing` declare: against the one library the checker refuses `n.getDefault(7)` for `n: Maybe[\ZZ32\]`, 'No such method Maybe[\ZZ32\].getDefault.', which walk runs
- Reproducer: `ProjectFortress/tests/ExclusionRemainderRungH.fss`
- Notes: siblings: 579. `Library/FortressLibrary.fss:1741` gives `Condition` `getDefault(e:E): E`; `Library/FortressLibrary.fsi:1015-1044`, `Condition`, declares no `getDefault`, and `Maybe`'s api (`:1078-1087`) none, while `Just`'s and `Nothing`'s do (`:1094`). The prelude's `Condition` declares it abstract (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:626`). Climb batch 37b's gate, step 7, under the one library: `tests/ExclusionRemainderRungH.fss:89`. Device: `Condition`'s api states `getDefault(e:E): E`.

## Row 1168, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: against the one library the compiled checker refuses `QuickCheck`, a library component that no stage checks: `GenGenerator`'s `generate` answers `Generator[\(K, V)\]` where the `Gen[\Map[\K,V\]\]` it extends declares `Map[\K,V\]`, and `Random`'s types are ill-formed at its bounds
- Reproducer: `ProjectFortress/tests/GenZZPerturbWalk.fss`
- Notes: siblings: 1095, 1096. Climb batch 37b's gate, step 7, the program under the one library: 15 errors, among them 'For generate, the return type of (QuickCheck.GenGenerator[\(K, V),Map.Map[\K,V\]\], QuickCheck.TestContext)->Generator[\(K, V)\] @ Library/QuickCheck.fsi:112:5-43 should be a subtype of the return type of ... @ Library/QuickCheck.fsi:91:5-96:35', 'Ill-formed type: Random.RandomGen[\U\]' and 'The static argument U does not satisfy the corresponding bound Number.' Row 1095 holds `Random`'s getters. Walk runs the program.
