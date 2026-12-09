# Rung B of climb batch 39b: the numerals' shared phases and the library's three

- problem: the numerals audit of 2026-12-08, `explorations/reviews/numeral-places-audit-2026-12-08.md:207-218` (tup.8, tup.11: R-1318) and R-1330's row (`explorations/fortress-gap-ledger.md:1473`); the review queue's triage of 2026-12-08, "The library", items 188, 278 and 339 (`explorations/reviews/review-queue-triage-2026-12-08.md:62-67`).
- spec: `Specification/basic/expressions/literals.tex`, "Literals", with P-173 (a numeral converts where it stands); `Specification/basic/expressions/casting.tex:20-36` and `Specification/basic/exceptions.tex:78-87` (the cast's `CastError`, no `throws` clause); `char` and `addLeft`: none (`grep -rn 'addLeft\|charMake\|1114111' Specification --include=*.tex` prints no sentence on either).
- precedent: `compilerPhaseOrder`, `PhaseOrder.java:140-150`; the single assignment's conversion, the compiled checker's assignment of a numeral at its variable's type; `MatchFailure extends UncheckedException`, `Library/FortressLibrary.fsi:1274` (F-426); the prelude's `makeCharacter`, `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1018-1022`, and a helper raising `IntegerOverflow`, `nativeHelpers/simpleIntArith.java:64`; P-151's move of `addLeft` and `addRight`, `Library/List.fsi:88-89`.
- deviation: R-1318's fix is in `compiler/desugarer/AssignmentAndSubscriptDesugarer.scala:108-133`, not in `PreDisambiguationDesugaringVisitor.java:531-546`, whose rewrite runs on neither path (`Shell.java:379`, `:392`); R-1318's walk half is not fixed (walk's evaluator, rung W's files), `ProjectFortress/tests/XXXTupleAssignNumeralsWalk.fss:1`; the two compiled tests of R-1330 and R-1318 are in `one_library_tests/`, not `compiler_tests/`, since the prelude declares no `QQ` and no array type, `ProjectFortress/one_library_tests/TypecheckFoldsNumerals.fss:1`; `CastError` moved above the comment "(* Checked Exceptions *)", `Library/FortressLibrary.fsi:1277`.
- historical: `ProjectFortress/src/com/sun/fortress/compiler/phases/PhaseOrder.java:108-125`, `ProjectFortress/src/com/sun/fortress/compiler/desugarer/AssignmentAndSubscriptDesugarer.scala:108-153`, `Library/List.fsi:57-60`, `Library/List.fss:86-89`, `Library/FortressLibrary.fsi:1277`, `:2730-2733`, `Library/FortressLibrary.fss:2064`, `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleChar.java:14`, `:70-74`, `ProjectFortress/tests/ArrayListQuick.fss:167-169`, `ProjectFortress/compiler_tests/XXX6at.test:29-32`.

One launch worked this rung. The worktree was seeded from `/home/user/fortress-base39b` (`ed7fe1a9a3`) at the base `c065187c33`, exit 0; the branch was cut and pushed.

## Commits

| commit | row | what |
|---|---|---|
| `2c0762bbe0` | R-1330 | `INTEGERLITERALFOLDING` in `typecheckPhaseOrder` and `desugarPhaseOrder`; `one_library_tests/TypecheckFoldsNumerals` |
| `61db62c509` | R-1318, compiled half | `AssignmentAndSubscriptDesugarer` assigns a tuple element that reads no variable directly; `one_library_tests/TupleAssignNumeralsCompiled`, `tests/XXXTupleAssignNumeralsWalk` |
| `70b9f1d2d7` | R-799 | `AnyList` loses `addLeft` and `addRight`; `tests/ListAddLeftForeignElementRefusedWalk`, `tests/AnyListElementTypeWalk` rewritten, the team's `tests/ArrayListQuick.fss:167-168` respelled |
| `b7939e97b8` | item 278 | `CastError extends UncheckedException`; `tests/CastErrorUncheckedWalk` |
| `9536fce37f` | R-857 | `char`'s helper raises `IntegerOverflow` outside 0 to 1114111, the api's comment; `tests/CharCodePointOutOfRangeWalk` rewritten, `compiler_tests/CharCodePointOutOfRangeCompiled` |
| `9879b5bce0` | | `tests/CastErrorUncheckedWalk.fss` joins `explorations/compile-ladder/gate/suite-compiled.tsv` under the one library |
| `8d1ba5e085` | R-1318, compiled half | the team's `compiler_tests/XXX6at.test`, two pinned lines respelled |

`9536fce37f` is the last change of code; the two commits after it change a list under `explorations/` and a `.test` file.

## 1. R-1330: the fold in `typecheck` and `desugar`

What changed: `PhaseOrder.typecheckPhaseOrder` and `desugarPhaseOrder` hold `INTEGERLITERALFOLDING` between `PRETYPECHECKDESUGAR` and `TYPECHECK` (`compiler/phases/PhaseOrder.java:108-125`), where `compilerPhaseOrder` (`:140-150`) and `interpreterPhaseOrder` (`:127-138`) have it. `Shell` uses `typecheckPhaseOrder` for `typecheck`, `test-coercion` and `typecheck-old`, and `desugarPhaseOrder` for `desugar` (`Shell.java:452-482`); the count and distance stages run `compilerPhaseOrder` (`explorations/coordinator/tools/checker-count/run.sh:24-27`), so neither stage reads the edited orders. Of the six orders, the four that run `TYPECHECK` now all fold before it; `disambiguatePhaseOrder` and `grammarPhaseOrder` run no checker. The file has CRLF line ends, kept.

The test, `one_library_tests/TypecheckFoldsNumerals` (`typecheck` key): `q: QQ = -0.5` and `a: ZZ32[3] = [-1 2 3]`. It is in `one_library_tests/`, not `compiler_tests/` as the section names it: the compiler_tests track checks against the compiler's prelude, which declares no `QQ` and no array type (`compiler.md`'s list of the prelude's gaps; `build.xml:1180`, the onelibrary track alone runs `library="one"`).

The failing run, on the base's code, before the edit was built:

    Expected failure: TypecheckFoldsNumerals red: typecheck reports 'Right-hand side has type RR64, but declared type is QQ.' for q: QQ = -0.5, since typecheck checks without the numeral fold
    $ FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh baseone ProjectFortress/one_library_tests OneLibraryComponents.test TypecheckFoldsNumerals.test TupleAssignNumeralsCompiled.test
    . typecheck ProjectFortress/one_library_tests/TypecheckFoldsNumerals ProjectFortress/one_library_tests/TypecheckFoldsNumerals.fss:6:12-13:
        Right-hand side has type RR64, but declared type is QQ.
    ProjectFortress/one_library_tests/TypecheckFoldsNumerals.fss:7:18-22:
        Right-hand side has type Array1[\OR(ZZ32,NaturalNumeral[\1,10,2\],NaturalNumeral[\1,10,3\]),0,3\], but declared type is Array1[\ZZ32,0,3\].
    File TypecheckFoldsNumerals.fss has 2 errors.

The passing run, after the build of `2c0762bbe0`, with every `.test` file of the gated compiled folders that holds a bare `typecheck` key (66 in `compiler_tests/`, 2 in `parser_tests/`, 4 in `one_library_tests/` with the new one):

    $ FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh tc1one ProjectFortress/one_library_tests OneLibraryComponents.test TypecheckFoldsNumerals.test OneLibraryNumeralArrayLiteral.test XXXNumeralArrayLiteralMixedElement.test XXXNumeralArrayLiteralWiderElement.test
    . typecheck ProjectFortress/one_library_tests/TypecheckFoldsNumerals  OK (time = 67ms)
    OK (18 tests)
    $ ONE_JVM=1 .../junit.sh tc1comp ProjectFortress/compiler_tests <the 66>          -> OK (172 tests)
    $ ONE_JVM=1 .../junit.sh tc1parse ProjectFortress/parser_tests WhereWidensOrCoerces.test WideningCoercionModifier.test   -> OK (2 tests)

No compiled test of the `typecheck` key changed its verdict: the base passed its gate, and all 72 pass after. One changed what it reports and kept its verdict: `XXXNumeralArrayLiteralMixedElement` (R-1295, rung N's row) now reports one error, at its line 7 (`[k 2 3]`), and none at line 8 (`[-1 2 3]`), and stays an expected failure, its pinned message being line 7's ("File XXXNumeralArrayLiteralMixedElement.fss has 1 error.", "Saw expected failure", in `tc1-one`). R-1295's claim names the negated half as refused by `typecheck` only; record.md gives its new line.

## 2. R-1318: the tuple assignment, and the row that turned out not to be small

What I found before the edit. The section's site, `PreDisambiguationDesugaringVisitor.forAssignment` (`compiler/desugarer/PreDisambiguationDesugaringVisitor.java:518-636`), rewrites a tuple assignment only where `Shell.getAssignmentPreDesugaring()` holds, and both `Shell.useCompilerLibraries()` and `useInterpreterLibraries()` set it false (`Shell.java:379`, `:392`). The compiled path desugars a tuple assignment in `AssignmentAndSubscriptDesugarer` (`compiler/desugarer/AssignmentAndSubscriptDesugarer.scala`), which `PreTypeCheckDesugarer` runs where `Shell.getAssignmentDesugaring()`, `use_scala && assignment_desugar` (`Shell.java:270-272`), holds (`compiler/PreTypeCheckDesugarer.java:111`): under the compile, and not under walk, which sets `setScala(false)`. Walk evaluates a tuple assignment itself, in `Evaluator.forAssignment` (`interpreter/evaluator/Evaluator.java:121-181`), as `interpreter.md` lists ("compound and tuple assignment, and subscripts"). So the section's fix, at the named site, would change neither path; the compiled half's fix is the same rule in the live desugarer, and the walk half's is in walk's evaluator, rung W's files (the brief: "Not: walk's evaluator, W's"). By fork X3 the row is not small for walk: I fixed the compiled half, in a file the section does not name (a point to report), and report the walk half with the row's whole new line (record.md). Ways not taken: the named site, dead on both paths; making walk run `PreDisambiguationDesugaringVisitor`'s rewrite, which would hand walk's every tuple, compound and subscripted assignment to a desugaring that walk switches off, not small; walk's evaluator, another rung's file.

What changed (`AssignmentAndSubscriptDesugarer.scala:108-133`, `readsNoVariable` at `:148-153`): where a plain (not compound) tuple assignment's right side is a tuple expression with as many elements as the left side, without varargs or keywords, an element that reads no variable, a literal or an operator applied to such elements (`-0.5`, `2 + 3`), is assigned to its variable directly, `d := 0.5`, as a single assignment is, and the other elements keep their temporaries, bound together before the assignments as before. The left side's own temporaries (an object, a subscript) are bound first, unchanged. So the elements that read variables are evaluated before any assignment, as before; a direct element is evaluated at its assignment, which no later element can observe unless it raises, as `1 DIV 0` would, after the elements before it are assigned. Ways not taken for the criterion: any element without a variable reference, a call among them, whose effects would move after earlier assignments; numerals alone, which leaves `-0.5` and `2 + 3`, still operators before the fold, at their temporaries' defaults.

Skeptic's correction (`SKEPTIC.md`): the criterion above, an operator applied to literals, also took an operator that the numeral fold leaves, a division by zero or a program's own operator, and moved its evaluation after the earlier assignments, against the two phases of `Specification/basic/expressions/bindings.tex`, "Assignments": compiled, `(x, y) := (5, 1 DIV 0)` left `x` at 5, and `(counter, y) := (10, 1 BUMP 2)`, where `BUMP` reads `counter`, gave `y` 13, where walk and the base give 0 and 3. `readsNoVariable` now takes an operator only where the fold makes it one constant (`IntegerLiteralFoldingVisitor.isConstant`); `compiler_tests/TupleAssignRightSideFirstCompiled` gates it.

The tests. `one_library_tests/TupleAssignNumeralsCompiled` (`link`, `run`): `(c, d) := (1, 0.5)` for `var c: RR64`, `var d: QQ`, asserting `c = 1.0` and `d = 1/2`; `(m, n) := (1, 2)` for `var n: NN32`; `(e, f) := (-0.5, 2 + 3)` for `var e: RR32`, `var f: NN32`. `tests/XXXTupleAssignNumeralsWalk.fss`: the first two cases under walk, an expected failure (home 2: P-173 settles it).

The failing runs. The first form of the compiled test ended with `(e, f) := (-0.5, 1/4)` at `QQ`; on the fix its run met R-1328 (`-0.5` at `QQ` runs as `1/2`, compiled; rung N's row) and, at `RR64`, R-1316 (`1/4` refused at `RR64`); I replaced the case by `-0.5` at `RR32` and `2 + 3` at `NN32` and ran the test again on the old code:

    Expected failure: TupleAssignNumeralsCompiled red: its link reports the static error 'Could not assign an expression of type RR64 to variable d of type QQ.'
    $ FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh baseone ProjectFortress/one_library_tests OneLibraryComponents.test TypecheckFoldsNumerals.test TupleAssignNumeralsCompiled.test   (base's code, the first form)
    F. link ProjectFortress/one_library_tests/TupleAssignNumeralsCompiled ProjectFortress/one_library_tests/TupleAssignNumeralsCompiled.fss:8:7-10:
        Could not assign an expression of type RR64 to variable d of type QQ.
    ...TupleAssignNumeralsCompiled.fss:13:7-10:
        Could not assign an expression of type ZZ32 to variable n of type NN32.

    Expected failure: TupleAssignNumeralsCompiled, as revised again, red on the old code: its link reports 'Could not assign an expression of type RR64 to variable d of type QQ.' and the like for n, e and f
    $ (cd ProjectFortress && FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39b <tree>/tmp/old-caches-one junit <tree>/ProjectFortress/one_library_tests/TupleAssignNumeralsCompiled.test)
        Could not assign an expression of type RR64 to variable d of type QQ.
        Could not assign an expression of type ZZ32 to variable n of type NN32.
        Could not assign an expression of type RR64 to variable e of type RR32.
        Could not assign an expression of type ZZ32 to variable f of type NN32.
    File TupleAssignNumeralsCompiled.fss has 4 errors.

    Expected (no failure): XXXTupleAssignNumeralsWalk green as an expected failure, 'Type mismatch assigning 0.5:RR64 (type RR64) to d (type QQ)'
    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/rung-shared-numerals-library/h1 ProjectFortress/tests/... ProjectFortress/tests/XXXTupleAssignNumeralsWalk.fss ...   (base's code)
    . interpret tmp/rung-shared-numerals-library/h1/tests/XXXTupleAssignNumeralsWalk
     OK Saw expected exception

The `XXX` test shown red on a deliberate fix, its tuple assignments written for one run as single assignments, then restored (`cmp` with the kept copy):

    Expected failure: XXXTupleAssignNumeralsWalk red for this one run, its tuple assignments written as single assignments, which convert, so the program passes and the XXX test is red
    . interpret tmp/rung-shared-numerals-library/h1/tests/XXXTupleAssignNumeralsWalk
     Missing expected failure
    Tests run: 1,  Failures: 1,  Errors: 0

Walk's message, from a direct run: 'Type mismatch assigning 0.5:RR64 (type RR64) to d (type QQ)' at `XXXTupleAssignNumeralsWalk.fss:8:7-10`.

The passing run, on `61db62c509`'s build:

    Expected: TupleAssignNumeralsCompiled green on the fix: its link passes and its run prints PASS
    $ FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh tup3 ProjectFortress/one_library_tests TupleAssignNumeralsCompiled.test
    . link ProjectFortress/one_library_tests/TupleAssignNumeralsCompiled  OK (time = 11030ms)
    . run ProjectFortress/one_library_tests/TupleAssignNumeralsCompiled (2011ms) PASS
    OK (2 tests)

`ant testQuick` on the final code found the one other program that the rule reaches: the team's `compiler_tests/Compiled6.at.fss:29`, `((O(x))[5], x, (O(x)).s) := (4, " world", 3)`, whose `XXX6at.test` pins its six errors with `compile_err_equals`. Its 4 and 3 are now assigned directly, so two pinned lines name their numeral types (respelled in `8d1ba5e085`; the six errors and what each refuses kept):

    before: \ - (String, ZZ32)->() is not applicable to an argument of type (ZZ32, ZZ32).
    after:  \ - (String, ZZ32)->() is not applicable to an argument of type (NaturalNumeral[\\1,10,4\\], ZZ32).
    before: ${STATIC_TESTS_DIR}/Compiled6.at.fss:29:21-27:  \ Could not assign an expression of type ZZ32 to field O.s of type String.
    after:  ${STATIC_TESTS_DIR}/Compiled6.at.fss:29:47:     \ Could not assign an expression of type NaturalNumeral[\\1,10,3\\] to field O.s of type String.

    $ (cd ProjectFortress && ../bin/fortress junit $PWD/compiler_tests/XXX6at.test)
     Saw expected failure
    OK (1 test)

(`junit.sh` names the file by a relative path, which `${STATIC_TESTS_DIR}` does not match, so this test runs by its absolute path, as the suite runs it.)

## 3. R-799: `addLeft` and `addRight` move into `List`

What changed: `AnyList` declares and defines only `||` (`Library/List.fsi:57-60`, `Library/List.fss:86-89`); `List`'s own `abstract addLeft(e:E):List[\E\]` and `addRight` (`List.fsi:88-89`, `List.fss:135-136`) and its objects' bodies stay. The library's other callers add elements of the list's own type, by reading (`Library/Format.fss:274-430` on `List[\Any\]`, `Library/QuickCheck.fss:825-828`, `Library/Generator2.fss:500`, `Library/SkipList.fss:642-693`, `Library/PrefixMap.fss`, `Library/PrefixSet.fss`), and so do the demos (`tennisRanking.fss:513-532`, `tictactoe.fss:47`, `:138`, `newtictactoe.fss:35`, `Cfa.fss:461`, `ArrayListLong.fss:90-91`); no run of the demos shows it (the gather runs them).

The tests. `tests/ListAddLeftForeignElementRefusedWalk.fss`, with `load_exception_contains=addLeft param 1 (e:ZZ32) got arg`: a top-level `foreign = numbers.addLeft("y")` for `numbers: List[\ZZ32\]`; the message is the one walk gives a method at its element type and a foreign argument (a probe of my own trait on the base, `Unification error: Closure/Constructor for add param 1 (e:ZZ32) got arg "y" of type String`). `tests/AnyListElementTypeWalk.fss`, its three `addLeft` and `addRight` cases rewritten to a `List[\ZZ32\]` bound at `List[\ZZ32\]` (a point to report; the test is the revival's, `24db899faa`):

    before: d = a.addLeft("y")                       assert(kinds(d), "ZZ32:false Number:false Object:true", "addLeft of a String to a list of ZZ32")
    after:  d: List[\ZZ32\] = a.addLeft(0)           assert(kinds(d), "ZZ32:true Number:false Object:false", "addLeft of a ZZ32 to a list of ZZ32")
    before: e = a.addRight(2.5)                      assert(kinds(e), "ZZ32:false Number:true Object:false", "addRight of an RR64 to a list of ZZ32")
    after:  e: List[\ZZ32\] = a.addRight(3)          assert(kinds(e), "ZZ32:true Number:false Object:false", "addRight of a ZZ32 to a list of ZZ32")
    before: q = (<|[\ZZ32\] 1|>.addLeft("z")).addRight(3)          assert(kinds(q), "ZZ32:false Number:false Object:true", "addLeft then addRight")
    after:  q: List[\ZZ32\] = (<|[\ZZ32\] 1|>.addLeft(0)).addRight(3)   assert(kinds(q), "ZZ32:true Number:false Object:false", "addLeft then addRight")

and its header comment now says that `List`'s `addLeft` and `addRight` keep the element type. The team's `tests/ArrayListQuick.fss:167-168`, `chkApp(testLens,testLens.addLeft("Hello"))` and `addRight`, add a `String` to a `List[\ZZ32\]`, which the move refuses; respelled to keep what `chkApp` checks, "Hello" and each of `testLens` in the list (`:167-169`):

    before: chkApp(testLens,testLens.addLeft("Hello"))
            chkApp(testLens,testLens.addRight("Hello"))
    after:  testO : List[\Object\] = <|[\Object\] x | x <- testLens |>
            chkApp(testLens,testO.addLeft("Hello"))
            chkApp(testLens,testO.addRight("Hello"))

The failing run, on the base, before the library edit:

    Expected failure: ListAddLeftForeignElementRefusedWalk red: the program loads and runs, AnyList's addLeft(e:Any) takes the String, so no load exception holds 'addLeft param 1 (e:ZZ32) got arg'
    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/rung-shared-numerals-library/h1 ProjectFortress/tests/ListAddLeftForeignElementRefusedWalk.fss ProjectFortress/tests/ListAddLeftForeignElementRefusedWalk.test ProjectFortress/tests/CastErrorUncheckedWalk.fss ProjectFortress/tests/CharCodePointOutOfRangeWalk.fss ProjectFortress/tests/XXXTupleAssignNumeralsWalk.fss ProjectFortress/tests/AnyListElementTypeWalk.fss ProjectFortress/tests/ArrayListQuick.fss
    . interpret tmp/rung-shared-numerals-library/h1/tests/ListAddLeftForeignElementRefusedWalk
    <|y, 1, 2|>
     Missing expected refusal at load

(`AnyListElementTypeWalk` and `ArrayListQuick`, rewritten, passed in that run on the base: " OK (time = 10453ms)", " OK (time = 1557ms)".)

The passing run, on the edit, with the other tests that call `addLeft` or `addRight`:

    $ .../harness-one.sh <tree>/tmp/rung-shared-numerals-library/h1 ListAddLeftForeignElementRefusedWalk.fss/.test AnyListElementTypeWalk ArrayListQuick NumberOrderListDeclarations ListTest OpenParameterListComprehensionWalk PureListQuick StringTests ArrayStoreWalk deepHierarchy formatTest
    . interpret tmp/rung-shared-numerals-library/h1/tests/ListAddLeftForeignElementRefusedWalk
     OK Saw expected refusal at load
    OK (11 tests)

## 4. Item 278: `CastError` unchecked

What changed: `object CastError extends UncheckedException` (`Library/FortressLibrary.fsi:1277`, `.fss:2064`), moved from below "(* Checked Exceptions *)" to the unchecked exceptions above it, after `MatchFailure`, so that the comment stays true (way not taken: the change in place, under the checked heading). The specification's `cast` throws `CastError` with no `throws` clause (`Specification/basic/expressions/casting.tex:20-36`), and a `throws` clause lists the checked exceptions (`Specification/basic/exceptions.tex:78-87`); the team's later prelude has `object CastException extends UncheckedException` in its api (`Library/CompilerLibrary.fsi:102`), though its component keeps a checked `CastError` (`Library/CompilerLibrary.fss:258`), which the switch-over deletes. No Java names `CastError` (`grep -rn CastError ProjectFortress/src ProjectFortress/src-one` prints nothing). Eight checked exceptions stay in the api (`IOFailure`, `FileNotFoundException`, `DisjointUnionError`, the four api errors, `TryAtomicFailure`).

The test, `tests/CastErrorUncheckedWalk.fss`: a thrown `CastError` and a failed `cast[\String\](3)` taken by `catch e UncheckedException`, and `instanceOf` of each kind. The failing run, in the base run of section 3:

    Expected failure: CastErrorUncheckedWalk red: the thrown CastError is a CheckedException, so the catch clause of UncheckedException does not take it and it ends the run
    . interpret tmp/rung-shared-numerals-library/h1/tests/CastErrorUncheckedWalk
     UNEXPECTED exception
    FortressException: CastError

The passing run, with the tests that catch `CastError` or a checked exception:

    $ .../harness-one.sh <tree>/tmp/rung-shared-numerals-library/h1 ProjectFortress/tests/CastErrorUncheckedWalk.fss ProjectFortress/tests/OpenParameterListComprehensionWalk.fss ProjectFortress/tests/Exception.fss ProjectFortress/tests/ForbidClauseWalk.fss
    . interpret tmp/rung-shared-numerals-library/h1/tests/CastErrorUncheckedWalk
     OK (time = 908ms)
    OK (4 tests)

It also passes compiled under the one library (section 7).

## 5. R-857: `char`'s range

What changed: the helper that `char` names, `simpleChar.charMakeCharacterWithSpecialCompilerHackForCharacterResultType`, raises `Utility.makeFortressException("IntegerOverflow")` for `x < 0 || x > Character.MAX_CODE_POINT` (`nativeHelpers/simpleChar.java:70-74`, import at `:14`), as the prelude's `makeCharacter` does; walk's `StaticNativeApp` raises the interpreter library's `IntegerOverflow` in its place, as for `simpleIntArith`'s raises. The api's comment says what holds: "%char% converts an integer unicode code point into the corresponding %Char%, and raises %IntegerOverflow% for a code point outside 0 to 1114111." (`Library/FortressLibrary.fsi:2730-2732`; the 16-bit sentences were false: a `Char` holds a code point past U+FFFF, `NativeHelperFamilySmallCompiled`'s 128512).

The helper is also the compiled rewrite's transfer helper for an `int` result that a binding declares at `Char` (`compiler/BuiltinPrimitiveRewriter.java:186-188`). Of the one library's bindings with a `Char` result, `char` (`Library/FortressLibrary.fss:4839`) and `JavaBufferedReader.read` (`:2093`, helper `fileOps.jbrRead`, which answers a UTF-16 unit or 0 at the end, `compiler/runtimeValues/FortressBufferedReader.java:55-69`), both lie in the range, so the transfer's check changes no value of theirs. Ways not taken: a new helper for `char` alone, whose `int` result the rewrite would pass through the same transfer helper anyway, beside a second name; the check in `char`'s Fortress body, an edit of `FortressLibrary.fss` beyond the section's allowance.

The tests. `tests/CharCodePointOutOfRangeWalk.fss`, rewritten from the value kept (`char(-1).codePoint` is `-1`, `char(1114112).codePoint` is `1114112`) to `IntegerOverflow` at -1 and 1114112 and a `Char` at 0 and 1114111 (a point to report; the test is the revival's, `ca14986282`). `compiler_tests/CharCodePointOutOfRangeCompiled` binds the helper as `NativeHelperFamilySmallCompiled` does and asserts the same four cases compiled (way not taken: the cases added to `NativeHelperFamilySmallCompiled`; I named the compiled test as the walk one, by its topic).

The failing runs, on the base:

    Expected failure: CharCodePointOutOfRangeWalk red: char(-1) answers a Char, so the assertion 'char(-1) raises IntegerOverflow' fails, false against true
    . interpret tmp/rung-shared-numerals-library/h1/tests/CharCodePointOutOfRangeWalk
    FAIL: a Boolean: false =/= a Boolean: true; char(-1) raises IntegerOverflow

    Expected failure: CharCodePointOutOfRangeCompiled red: the link passes and the run fails, since the helper answers a Character at -1, so the assertion 'the helper raises IntegerOverflow at -1' fails and PASS is not printed
    $ explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh basechar ProjectFortress/compiler_tests CharCodePointOutOfRangeCompiled.test
    . link ProjectFortress/compiler_tests/CharCodePointOutOfRangeCompiled  OK (time = 5500ms)
    FAIL:  the helper raises IntegerOverflow at -1
    Tests run: 2,  Failures: 1,  Errors: 0

The passing runs, on `9536fce37f`'s build, after the library order (both paths, as for a helper that the interpreter's library binds):

    $ .../harness-one.sh ... CharCodePointOutOfRangeWalk NativeHelperFamilySmallWalk CharExprStringReadBack NativeHelperBindingWalk
    . interpret tmp/rung-shared-numerals-library/h1/tests/CharCodePointOutOfRangeWalk
     OK (time = 513ms)
    OK (4 tests)
    $ ONE_JVM=1 .../junit.sh char2 ProjectFortress/compiler_tests CharCodePointOutOfRangeCompiled.test NativeHelperFamilySmallCompiled.test NativeHelperTransferCompiled.test NativeHelperFamilyCharCompiled.test
    . run ProjectFortress/compiler_tests/CharCodePointOutOfRangeCompiled (526ms) PASS
    OK (8 tests)

## 6. The stages, on `9536fce37f`, the last change of code

Neither stage reads a file of the two later commits. The count (`explorations/coordinator/tools/checker-count/run.sh`), against `explorations/compile-ladder/climb-batch-39/gate/checker-count.txt`:

    $ diff explorations/compile-ladder/climb-batch-39/gate/checker-count.txt tmp/.../checker-count-postedit.txt   (prints nothing)
    #total	0
    #locations	0
    #crash	none

The distance (`explorations/coordinator/tools/distance/run.sh`), against `climb-batch-39/gate/distance.txt`:

    $ explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-39/gate/distance.txt tmp/.../distance-postedit.txt
    DISTANCE SAME   0
    #total	0
    #crash	none
    #seconds	155	FortressLibrary 104

`dist-post/errors.tsv` holds only its header, as `explorations/compile-ladder/gate/distance-sites.tsv` does: no site moved. The moved declarations and the unchecked `CastError` change no site. The checker's timing is not asked for: no edit is under `scala_src/` or in the code the build generates for the checker (`AssignmentAndSubscriptDesugarer` runs before the checker, in `PRETYPECHECKDESUGAR`).

## 7. The whole tracks and the compiled suite, on the final code

- `ant testQuick` (the build kept both caches): `BUILD FAILED`, "Tests run: 86, Failures: 0" (othercompiler), "Tests run: 263, Failures: 0" (library), "Tests run: 2022, Failures: 1" (compiler), "Total time: 12 minutes 22 seconds"; the one failure is `XXX6at` ("Saw wrong failure. compile"), whose two pinned lines section 2 respells; after the respelling it passes alone, "Saw expected failure", "OK (1 test)". The code did not change after the run.
- `ant testSystem`: `BUILD SUCCESSFUL`, the four shards "Tests run: 241", "229", "239", "250", each "Failures: 0, Errors: 0", "Total time: 5 minutes 28 seconds"; `XXXTupleAssignNumeralsWalk` "OK Saw expected exception".
- `ant testOneLibrary` (the rung edits two of the fourteen components, `List` and `FortressLibrary`, and adds two of the track's tests): `BUILD SUCCESSFUL`, "Tests run: 120, Failures: 0, Errors: 0", "Total time: 5 minutes 2 seconds"; `TypecheckFoldsNumerals` and `TupleAssignNumeralsCompiled` pass in it, the last runs of the two on the final code.
- The compiled suite (`explorations/coordinator/tools/suite-compiled/run.sh tmp/.../suite-list.tsv - tmp/.../suite tmp/.../suite-out`), on a list of the nine listed programs that the change reaches (the `char`, `CastError`, `addLeft` and tuple-assignment programs that the gate's list holds) under their listed library, and nine candidates under each library: "LISTED 27 PASS 10 FAIL 17". The nine listed programs pass under the one library, `tests/CharCodePointOutOfRangeWalk.fss` (rewritten) among them; `tests/CastErrorUncheckedWalk.fss` passes under the one library and joins the gate's list (`9879b5bce0`). The candidates that fail, under both libraries, fail at errors that are not the rung's: `AnyListElementTypeWalk` at `|c|` on an `AnyList`, `ArrayListQuick` at `:90` (R-1273) and `:163`, `:165`, `:166` (R-1274; its 4 errors were 6, the respelled `:167-169` checking), `ListTest` at a checker bug in an untyped function expression, `HeapTest` at a missing parameter type, `NumberOrderListDeclarations` at `even` of a numeral, `RangePrototype`, `Exception`, `ListAddLeftForeignElementRefusedWalk` refused at the compile (its `.test` names a load refusal).

## 8. What the specification settles

P-173 settles R-1318 and R-1330: a numeral converts where it stands, also in a tuple assignment; and an expression of numerals alone folds before the checker, which the `typecheck` command and key now share with `compile`. P-151 and the triage's item 188 settle R-799. The cast's text and the `throws` clause's settle item 278 (section 4). The specification names no conversion from an integer to a `Char`; the triage's item 339 settles R-857 by the prelude's `makeCharacter`.

## 9. Sentences of the specification made false

None. `grep -rn '~1318\b\|~1330\b\|~799\b\|~857\b' Specification --include=*.tex` prints nothing (before and after). `grep -rn 'CastError' Specification --include=*.tex` prints the Working Draft's `check` methods declared `throws CastError`, quoted as the Draft's in Appendix I (`appendices/changes.tex:845-861`, `:894`) and in two `\revision` boxes (`basic-lib/numbers.tex:239`, `basic-lib/basic-integers.tex:336`), each a sentence about the Draft, which stays true. No sentence names `addLeft`, `addRight`, `char`'s range or the `typecheck` command (`grep -rn -i 'addLeft\|addRight\|1114111\|tuple assignment' Specification/appendices/changes.tex` prints none on these).

## 10. Points to report reached

1. Each row's fix as made: R-1330, `PhaseOrder.typecheckPhaseOrder`, `desugarPhaseOrder` (`PhaseOrder.java:108-125`); R-1318's compiled half, `AssignmentAndSubscriptDesugarer.desugarAssignment` and `readsNoVariable` (`.scala:108-153`); R-799, `AnyList` (`List.fsi:57-60`, `List.fss:86-89`); item 278, `CastError` (`FortressLibrary.fsi:1277`, `.fss:2064`); R-857, `simpleChar.charMakeCharacterWithSpecialCompilerHackForCharacterResultType` (`simpleChar.java:70-74`) and the api's comment (`FortressLibrary.fsi:2730-2732`).
2. Each test, failing on the base and passing after: `TypecheckFoldsNumerals`, `TupleAssignNumeralsCompiled`, `ListAddLeftForeignElementRefusedWalk`, `CastErrorUncheckedWalk`, `CharCodePointOutOfRangeWalk` (rewritten), `CharCodePointOutOfRangeCompiled`; `XXXTupleAssignNumeralsWalk` added, an expected failure, shown red on a deliberate fix. No `XXX` test promoted.
3. A row that turned out not to be small: R-1318 (section 2), its whole new line in record.md.
4. Lines of tests whose asserted value or pinned message changed: `AnyListElementTypeWalk.fss` (three cases), `CharCodePointOutOfRangeWalk.fss` (whole), the team's `XXX6at.test` (two pinned lines), the team's `ArrayListQuick.fss:167-168` respelled (sections 2, 3, 5). No compiled test of the `typecheck` key changed its verdict (section 1).
5. The two stages on the final tree against the comparand: count 0 and distance 0, each equal to climb batch 39's gate (section 6).
6. Sentences of the specification made false: none (section 9).
7. Open rows that cite a file I edited, beyond my section's (P-180; fork X3), each staying because its fix is another change than the section's: `PhaseOrder.java`, R-1295 (rung N's, the checker's mixed literal; its negated half now checks, record.md) and R-288 (a grammar import); `List.fsi` and `List.fss`, R-774, R-1321, R-1331, R-1274 (`ArrayListQuick`'s other ill-typed lines; rewritten, record.md), R-71, R-1273, R-1283, R-288, R-825, R-843, R-1287; `simpleChar.java`, R-912 (a `String` by 16-bit units); `FortressLibrary.fsi` (56 open rows) and `.fss` (70), of which those near the rung's two declarations are R-1356 (the brief's: climb batch 40's library rung), R-436 and R-1207 (a run that ends in `CastError` because a cast fails, a cause the exception's kind does not touch), R-913 and R-914 (a `String`'s 16-bit order and `upto`); `ArrayListQuick.fss`, R-1273 and R-1274.
8. Files edited beyond those named: `compiler/desugarer/AssignmentAndSubscriptDesugarer.scala` in place of `PreDisambiguationDesugaringVisitor.java` (section 2); the team's `tests/ArrayListQuick.fss` and `compiler_tests/XXX6at.test`; `explorations/compile-ladder/gate/suite-compiled.tsv` (as step 10 asks); the two compiled tests in `one_library_tests/` in place of `compiler_tests/`.

The reserved points. A program of the gated tracks whose verdict changes, besides my tests: the team's `XXX6at` (red under `testQuick` until its two lines were respelled) and the team's `ArrayListQuick` (red under walk without its respelling, by the refusal `ListAddLeftForeignElementRefusedWalk` shows); none else in `testSystem` or `testQuick`. A program of the library or the tests that calls `addLeft` or `addRight` on an `AnyList`: `tests/ArrayListQuick.fss:167-168`, which reached `AnyList`'s by a `String` on a `List[\ZZ32\]`; none in the library, by reading (section 3).

## 11. Decisions

1. R-1330's way: the fold in the two orders, as the section says. Ways not taken: `typecheck` running `compilerPhaseOrder` without `CODEGEN`, which would also bring `DESUGAR` and `OVERLOADREWRITE` into a check; folding inside the checker, which `compile` does not do.
2. R-1330's and R-1318's compiled tests in `one_library_tests/`, since the prelude lacks `QQ` and the array types; way not taken: `compiler_tests/` at the prelude's types (`RR32`, `NN32`), which drops the section's `QQ` and `ZZ32[3]` cases.
3. R-1318's site, `AssignmentAndSubscriptDesugarer` (section 2), and its criterion, a literal or an operator over literals; the ways not taken are there. The walk half left in its row and an `XXX` test (home 2), as fork X3 says of a row whose fix reaches past the section's members.
4. The compiled tuple test's cases: `-0.5` at `RR32` and `2 + 3` at `NN32` in place of `-0.5` at `QQ` (R-1328) and `1/4` at `RR64` (R-1316), other rows' defects, so that the test asserts this row's; the revised test run again on the old code.
5. R-799's refusal asserted as a refusal at load, the foreign `addLeft` in a top-level initialiser with `load_exception_contains`; ways not taken: a run-time `try`, which walk's `Unification error`, a program error, does not reach as a Fortress exception; an `XXX` test, which is for a refusal walk misses.
6. `ArrayListQuick.fss:167-168` respelled on a `List[\Object\]` copy made by a comprehension written at `Object`; ways not taken: `map[\Object\]`; deleting the two lines, which drops what they check.
7. `CastError` moved above "(* Checked Exceptions *)"; way not taken: in place under the checked heading.
8. R-857 in the named helper, which is also the `Char` transfer helper; ways not taken in section 5.
9. `CharCodePointOutOfRangeCompiled` as a test of its own (section 5).
10. The two lines of the team's `XXX6at.test` respelled to the checker's new messages, which name the numerals where they stand, as P-173 places them; way not taken: excluding pinned forms from the direct assignment.
11. R-1295's new line given only for the case that rung N's commits leave the row as it is (record.md).

## 12. Defects and their homes

- R-1330: home 1, `TypecheckFoldsNumerals`.
- R-1318, compiled half: home 1, `TupleAssignNumeralsCompiled`; walk half: home 2, `XXXTupleAssignNumeralsWalk` (P-173 settles it), its row rewritten.
- R-799: home 1, `ListAddLeftForeignElementRefusedWalk`.
- Item 278: home 1, `CastErrorUncheckedWalk` (no row).
- R-857: home 1, `CharCodePointOutOfRangeWalk`, `CharCodePointOutOfRangeCompiled`.
- R-1328 (`-0.5` at `QQ` compiled runs as `1/2`), met in a tuple assignment: its row's own reproducer; rung N's.
- R-1316 (a folded quotient refused at `RR64`), met as `1/4` in a tuple assignment: its row's own reproducer.
- `PreDisambiguationDesugaringVisitor`'s assignment rewrite, which runs on neither path: no defect of behaviour, so no row; the fact goes to FACTS (record.md).

## 13. Commands worked out

- The `XXX6at.test` form pins `${STATIC_TESTS_DIR}`, an absolute path: run it as `cd ProjectFortress && ../bin/fortress junit $PWD/compiler_tests/XXX6at.test`, not through `junit.sh`, which names the file by a relative path and reports "Saw wrong failure" on the path alone.
- The old code's compiled one-library run: `cd ProjectFortress && FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh <base-build> <tree>/tmp/old-caches-one junit <tree>/ProjectFortress/one_library_tests/OneLibraryComponents.test <tree>/.../X.test`, with a private caches folder of its own for the one library; once filled, `X.test` alone runs in about 30 s.

## 14. Rules for the skills

- `Library/`'s files are LF, but `compiler/phases/PhaseOrder.java` is CRLF: an edit through a text-mode script rewrote every line; edit such a file in binary mode or with the Edit tool.
- A tuple-assignment fix goes in `AssignmentAndSubscriptDesugarer` for the compiled path and in walk's evaluator for walk, never in `PreDisambiguationDesugaringVisitor` (record.md's FACTS entry).
