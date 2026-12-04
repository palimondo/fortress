<!-- The record-landing workflow's evidence of the gap ledger: each row that 557de08c7..dcd3f310e opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- rewritten: 579
- noted: 1041, 1095
- closed as FIXED: 1101, 1102, 1103, 1110, 1111, 1121
- opened: 1149, 1150, 1151

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 579, rewritten (claim, reproducer, notes)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: library gap vs spec (library).
- Claim: against the one library the compiled checker refuses the floor and ceiling brackets of a `ZZ32` and of a numeral, and `round` of a radix-point numeral, as an ambiguous coercion, and types `round` of a `ZZ32` at `QQ`'s `ZZ`
- Claim at the base: against the one library the compiled checker refuses the floor and ceiling brackets of a `ZZ32` and of a numeral as an ambiguous coercion, and types `round` of a `ZZ32` at `QQ`'s `ZZ`
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryRoundNumeral.test`
- Notes now: `Integral`'s body declares both brackets and `round(self)` (`Library/FortressLibrary.fss:794`) and its api does not, nor does `RR64`'s api declare the `round` of its body (`.fss:548`), so only `QQ`'s (`.fsi:444`) and `RR32`'s apply: `round(3.5)` gives "Ambiguous coercion in call to function round: ... QQ->ZZ; RR32->ZZ64." (the reproducer; walk runs it). Repair: the two apis state them. The brackets' and the `ZZ32`'s cases are seen by no gated program before the switch-over (`compile-ladder/rung-numeral-library/REPORT.md` section 6). Step 7 of climb batch 36b's gate: also tests/NativeHelperFamilyFloatWalk.fss:251 (an RR64's round) and tests/NumeralTypesWalk.fss:74. full text: history, row 579
- The notes gained: (`Library/FortressLibrary.fss:794`) and its api does not, nor does `RR64`'s api declare the `round` of its body (`.fss:548`), so only `QQ`'s (`.fsi:444`) and `RR32`'s apply: `round(3.5)` gives "Ambiguous coercion in call to function round: ... QQ->ZZ; RR32->ZZ64." (the reproducer; walk runs it). Repair: the two apis state them. The brackets' and the `ZZ32`'s cases are seen by no gated program before the switch-over (`compile-ladder/rung-numeral-library/REPORT.md` section 6). Step 7 of climb batch 36b's gate: also tests/NativeHelperFamilyFloatWalk.fss:251 (an RR64's round) and tests/NumeralTypesWalk.fss:74.; they lost: (`Library/FortressLibrary.fss:725-727` at c124c6b65) and its api (`Library/FortressLibrary.fsi:449`) does not, so only `RR64`'s and `QQ`'s apply: "Ambiguous coercion ... (RR64 & {Float, FloatLiteral})->ZZ64; QQ->ZZ." and "Function body has type ZZ, but declared return type is ZZ32.". Repair: `Integral`'s api states the three; a numeral's case is not measured. No gated program sees it before the...

## Row 1041, noted

- Section: 11. Parallelism, exceptions and control flow. Status: CONTESTED. Class: implementation gap (codegen).
- Claim: an `exit` that runs after its `label` block has completed, from a function made in the block and kept, ends a compiled program with an uncaught `LabelExit`; under walk a `try` around the call catches it as `LabelException`
- Reproducer: `ProjectFortress/compiler_tests/ExitAfterLabelCompletedCompiled.test`
- Notes now: siblings: 81, 1039. The specification is silent on an exit to a label block no longer evaluated. Compiled: 'com.sun.fortress.runtimeSystem.LabelExit: exit from a label block that has completed', status 1; no `catch` takes it. Walk: without a `try`, 'exit from nonexistent label block gone'; `catch e LabelException` takes it (`interpreter/evaluator/Evaluator.java:1456-1459`). Codegen never throws the libraries' `LabelException` (`Library/CompilerLibrary.fss:191`). Such an exit commits the `atomic` blocks it leaves, on both paths, and under walk a `tryatomic` outside `atomic`, where a `try` catches it. Unsettled: whether such an exit is a `LabelException` that a program may catch.
- The notes gained: is silent on an exit to a label block no longer evaluated. Compiled: 'com.sun.fortress.runtimeSystem.LabelExit: exit from a label block that has completed', status 1; no `catch` takes it. Walk: without a `try`, 'exit from nonexistent label block gone'; `catch e LabelException` takes it (`interpreter/evaluator/Evaluator.java:1456-1459`). Codegen never throws the libraries' `LabelException` (`Library/CompilerLibrary.fss:191`). Such an exit commits the `atomic` blocks it leaves, on both paths, and under walk a `tryatomic` outside `atomic`, where a `try` catches it.; they lost: scopes an exit's target statically, silent on a label block no longer evaluated. Compiled: 'com.sun.fortress.runtimeSystem.LabelExit: exit from a label block that has completed', status 1; no `catch` takes it. Walk: without a `try`, 'exit from nonexistent label block gone'; `catch e LabelException` takes it (`interpreter/evaluator/Evaluator.java:1453-1456`). Both libraries declare `LabelExcepti...

## Row 1095, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: components of the one library that no stage checks hold getters whose return types are not subtypes of those of the getters they keep from being inherited: `Sparse`'s `indexValuePairs` at `Generator`, and `Random`'s proxies' `left`, `min`, `max`, `right` at `Maybe[\T\]` beside `Maybe[\U\]`
- Reproducer: none
- Notes now: siblings: 993. `explorations/coordinator/tools/distance/run.sh` with its components the library's 40 others, at 721bd2b25b: 'For left, the return type of RandomGenWithDistribution[\T,U\]->Maybe[\T\] @ Random.fss:159:5-46 should be a subtype of the return type of Random.RandomGen[\U\]->Maybe[\U\] @ Random.fss:28:5-31:27'; `Library/Sparse.fss:26`, `:124`, `:168`; `Library/Random.fss:159-162`, `:175-178`. Random's objects extend `RandomGen[\U\]` with members at `T`, as their `random(): T`, refused on the base. `Library/PureList.fss:175-177` has the forms, unmeasured: its overloading stage crashes first. Also File.fsi:84's characters (batch 36b's gate, step 7: CovCollTest).
- The notes gained: Also File.fsi:84's characters (batch 36b's gate, step 7: CovCollTest).

## Row 1101, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: against the one library a compiled generic body's `u.asString`, for `u` of a type parameter bounded by `ZZ32`, dies, 'NoSuchMethodError: …
- Claim at the base: against the one library a compiled generic body's `u.asString`, for `u` of a type parameter bounded by `ZZ32`, dies, 'NoSuchMethodError: 'fortress.FortressLibrary$String ...FZZ32.asString()'': the payload class answers `asString` only at the prelude's `String`
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunGenericAsString.test`
- Notes now: fixed `4939f0f14`; full text: history, row 1101
- The notes gained: fixed `4939f0f14`; full text: history, row 1101; they lost: siblings: 321, 1102. Generic code calls a number's getter on the payload class; `FZZ32.asString` answers `FJavaString` (`ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/FZZ32.java:27`), compiled against the first set's `FValue`, whose `asString` answers the prelude's `String`; the second set's answers `FValue` (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FValue....

## Row 1102, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-BOUNDED at the base, FIXED. Class: implementation gap (runtime).
- Claim: against the one library a compiled program's uncaught exception is reported with the run time's placeholder, 'FortressException: class …
- Claim at the base: against the one library a compiled program's uncaught exception is reported with the run time's placeholder, 'FortressException: class fortress.FortressLibrary$IntegerOverflow with string Bogus value from FValue.asString()', where the prelude's report gives the exception's `asString`
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryUncaughtRaise.test`
- Notes now: fixed `4939f0f14`; the long report: one_library_tests/OneLibraryUncaughtLongFail.test; a throw runs no asString: OneLibraryThrowRunsNoAsString.test, OneLibraryUncaughtAsStringFails.test; full text: history, row 1102
- The notes gained: fixed `4939f0f14`; the long report: one_library_tests/OneLibraryUncaughtLongFail.test; a throw runs no asString: OneLibraryThrowRunsNoAsString.test, OneLibraryUncaughtAsStringFails.test; full text: history, row 1102; they lost: siblings: 1101, 321. The second set's `FException` calls `FValue.asString()` (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FException.java:27`, `:35`, at 1c62991e66), typed at `FValue`; the exception's getter answers the library's `String`, so it overrides nothing: so does every Java `toString` of a one-library value. The specification does not say how a program's abrupt com...

## Row 1103, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: on the compiled path an exception object without value parameters that a helper raises is a second instance of the object, so a caught …
- Claim at the base: on the compiled path an exception object without value parameters that a helper raises is a second instance of the object, so a caught `IntegerOverflow` or the one library's `FileNotFoundException` is not `SEQV` the object; walk gives the object itself
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunHelperRaiseSingleton.test`
- Notes now: fixed `4939f0f14`; the prelude: compiler_tests/HelperRaiseSingletonCompiled.test; full text: history, row 1103
- The notes gained: fixed `4939f0f14`; the prelude: compiler_tests/HelperRaiseSingletonCompiled.test; full text: history, row 1103; they lost: siblings: 1102. `Utility.makeFortressException(name)` makes the exception by its constructor without parameters (`ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/Utility.java:66-69`, at 1c62991e66), as on the base for the prelude, and the rung's fallback for an object without a constructor over `String` does the same (`:49-51`); the code generator keeps an object's one instance in i...

## Row 1110, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk an `exit` out of a `tryatomic` block that no `atomic` block encloses, to an enclosing `label`, never reaches the label: …
- Claim at the base: under walk an `exit` out of a `tryatomic` block that no `atomic` block encloses, to an enclosing `label`, never reaches the label: `Evaluator.forTryAtomicExpr` wraps the `LabelException` in a `RuntimeException`, and the run dies with 'exit from nonexistent label block done'
- Reproducer: `ProjectFortress/tests/ExitOutOfTryAtomicWalk.fss`
- Notes now: fixed `95e32419c`; full text: history, row 1110
- The notes gained: fixed `95e32419c`; full text: history, row 1110; they lost: siblings: 1039, 353, 952, 1111. By atomic.tex `tryatomic` acts exactly as `atomic` does, so the exit reaches its label and the block's writes are kept. `forTryAtomicExpr` catches every `Exception` and throws `new RuntimeException(e)` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:229-231` at 13f4fdea75), where `forAtomicExpr` throws a `RuntimeException` on as it is...

## Row 1111, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk an exception thrown out of a `tryatomic` block that no `atomic` block encloses never reaches a `catch` clause around it: …
- Claim at the base: under walk an exception thrown out of a `tryatomic` block that no `atomic` block encloses never reaches a `catch` clause around it: `Evaluator.forTryAtomicExpr` wraps it in a `RuntimeException`, and the run dies with 'java.lang.RuntimeException: java.lang.RuntimeException: FortressException: Boom'
- Reproducer: `ProjectFortress/tests/ThrowOutOfTryAtomicWalk.fss`
- Notes now: fixed `95e32419c`; full text: history, row 1111
- The notes gained: fixed `95e32419c`; full text: history, row 1111; they lost: siblings: 1110, 353, 952. By atomic.tex `tryatomic` acts as `atomic` does, which completes abruptly as its body does, so the `catch` takes the exception and the block's writes are discarded. `forTryAtomicExpr` catches every `Exception` but `AbortedException` and throws `new RuntimeException(e)` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:229-231` at 13f4fdea75);...

## Row 1121, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library gap vs spec (library).
- Claim: the one library declares none of `⊕` (`OPLUS`), `⊼` (`NAND`) and `⊽` (`NOR`), which the specification gives `Boolean` and the compiler's prelude …
- Claim at the base: the one library declares none of `⊕` (`OPLUS`), `⊼` (`NAND`) and `⊽` (`NOR`), which the specification gives `Boolean` and the compiler's prelude declares, nor `majority`: walk and the compiled path under the one library refuse `t OPLUS f`, 'Operator OPLUS is not defined.'
- Reproducer: `ProjectFortress/tests/BooleanOplusNandNorMajorityWalk.fss`
- Notes now: fixed `8b4f8167f`; the compiled path under the one library: one_library_tests/OneLibraryBooleanOplusNandNorMajority.test; full text: history, row 1121
- The notes gained: fixed `8b4f8167f`; the compiled path under the one library: one_library_tests/OneLibraryBooleanOplusNandNorMajority.test; full text: history, row 1121; they lost: siblings: 184. The prelude declares the three in `Boolean` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:464`, `:469-470` at 5a59551554), and compiled under it they print the specification's values, so the compiled path loses them at the switch-over; no library declares `majority`, 'Variable majority is not defined.' on both paths. The typeset sentence of `NOR` (`:293-294`) describes `OR...

## Row 1149, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, a string subscripted by a left-bounded implicit range, `s[2:]`, compiles and dies at run time, 'AbstractMethodError: Receiver class RangeInternals$LeftScalarRange does not define or inherit ... left()', where walk answers the rest of the string
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryRunOpenRangeSubscript.test`
- Notes: siblings: 1140. `LeftScalarRange` declares `getter left(): Just[\ZZ32\]` (`Library/RangeInternals.fss:682`) where `Range` declares `abstract getter left(): Maybe[\I\]` (`Library/FortressLibrary.fsi:2328`), and `ScalarRangeWithLeft`'s `maxLeft` calls `other.left` (`Library/RangeInternals.fss:672`): the class answers `left()` at `Just` only. The same on the base. `String.beyond`'s `self[(n+1):]` (`Library/FortressLibrary.fss:4672`) meets it, so compiled `strToFloat` dies. Not traced further. Batch 36b's gate, step 7: also tests/StrictEquivalenceRuleWalk.fss, at CompactFullParScalarRange's left().

## Row 1150, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: CONTESTED. Class: implementation gap (codegen).
- Claim: on the compiled path a component's own top-level declaration at the parameter types of a library's boolean operator stops the code generator, 'malformed overload set not rejected': `opr XOR(a: Boolean, b: Boolean)` under either library, `opr NAND` under the one library; walk runs the component's own
- Reproducer: none
- Notes: siblings: 237, 814, 1142. A program declaring `opr XOR(a: Boolean, b: Boolean): Boolean = false` and printing `t XOR t`: `fortress compile` on the base under the prelude, and on rung B under the one library, 'Likely bug in static analysis, apparently malformed overload set not rejected for SkOwnXor..XOR(a:Boolean, b:Boolean):Boolean'; walk on both prints 'own XOR: false'. Rung B's four names join the set. Unsettled: the No Duplicates Rule against walk's component-wins reading (row 237).

## Row 1151, opened

- Section: 7. Numerals, floats and comparisons. Status: CONTESTED. Class: implementation gap (checker).
- Claim: compiled against the one library, an array literal of radix-point numerals bound at a declared `RR64` array type is refused, 'Right-hand side has type Array1[\OR(RadixPointNumeral[\2,1,10,0\], ...),0,3\], but declared type is Array1[\RR64,0,3\]'; walk binds it
- Reproducer: `ProjectFortress/tests/sequivTest.fss`
- Notes: The team's `g : RR64[3] = [ 0.0 1.0 3.14 ]` (`ProjectFortress/tests/sequivTest.fss:36`); the gate's step 7 on `3815c21612`, the one library's only error in the file; the count of 2026-11-24 stops it at typecheck too (`compile-ladder/suite-compiled-2026-11-24/programs.tsv`). The checker types the literal at the union of its elements' numeral types. Unsettled: P-173 lists a typed binding among the places that fix a numeral's type, and names no array literal's element; no gated one-library program binds such a literal.
