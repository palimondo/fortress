# Rung L of climb batch 38: the one library's apis and the front end

- problem: climb batch 37's and 37b's gates, step 7, and the rows-by-reading run: R-1159, R-1167, R-1168, R-1254, R-1255, R-1160 and R-1120 (`explorations/fortress-gap-ledger.md:1233`, `:399`, `:1235`, `:104`, `:105`, `:1370`, `:95`)
- spec: `Specification/basic/conversions-coercions.tex:223-294` ("Coercion Declarations", R-1254, R-1255); `Specification/preliminaries/overview.tex:385-430` with `Specification/appendices/ascii-to-unicode.tex:218-224` and `Specification/appendices/operators.tex:452`, `:643`, `:645` (R-1120); R-1159, R-1167, R-1168: the library's api rule, none in `Specification/` (`grep -rn 'getDefault\|GenGenerator\|PureList' Specification --include=*.tex` prints no declaration of either api)
- precedent: `Library/List.fsi:98` (`abstract opr [n:ZZ32]: E`, the sibling api's subscript); `Library/FortressLibrary.fsi:1096` (`Just`'s `getDefault(_:T): T`); `Library/QuickCheck.fsi:91` (`Gen`'s `abstract generate(c:TestContext): T`); `ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java:301` (the modifier check's own set); `ProjectFortress/src/com/sun/fortress/parser/MayNewlineHeader.rats:158` (`coerces` before `widens`); `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:878` (a `StaticError` counted); `Specification/appendices/changes.tex:5936` ("The programming environment of the overview", a revision of the overview)
- deviation: the two parser tests are `typecheck` tests, not the section's plain compiles, since the code generator refuses a coercion's modifier `widens` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:3469-3472`); R-1168's test is an expected failure, `one_library_tests/XXXOneLibraryQuickCheckImport`, not a plain compile, since Random's api is ill-formed (R-1233); `abstract` written on one member of `Library/PureList.fsi:69` where the file's other bodiless members have none
- historical: `Library/PureList.fsi`, `Library/FortressLibrary.fsi`, `Library/QuickCheck.fsi`, `Library/QuickCheck.fss`, `ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java`, `ProjectFortress/src/com/sun/fortress/parser/MayNewlineHeader.rats`, `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java`, `Specification/preliminaries/overview.tex`, `Specification/appendices/changes.tex` (each in `a874948ac`; the generated `parser/Fortress.java` and `parser/templateparser/TemplateParser.java` are not, though commit 0ab3e17da's message names them under "historical")

One launch worked the rung. The worktree was seeded from `/home/user/fortress-base38` (seed-worktree.sh exit 0, 5 s) and the branch pushed. Commits, oldest first, each one row with its test:

| commit | row | what |
|---|---|---|
| 71edf40d2 | R-1159 | PureList's api declares its List's two subscripts |
| f6c209ac5 | R-1167 | Condition's api states `getDefault` |
| b868ff9f8 | R-1168 | GenGenerator's `generate` at `T`, api and component |
| 604800ed9 | R-1255 | the syntax check lets a coercion take `widens` |
| 0ab3e17da | R-1254 | the grammar tries `widens or coerces` before `widens` |
| af2c33075 | R-1160 | walk's harness counts the parse's refusal at load |
| 3eb952a39 | R-1120 | the overview's three shorthands, in the revision form |

## 1. What changed and why

1. **R-1159.** `Library/PureList.fsi:69-70`, trait `List`: `abstract opr [n:ZZ32]: E` and `opr [n:Range[\ZZ32\]]: List[\E\]`, the component's headers (`Library/PureList.fss:67-68`); the first is `abstract` because the component gives it no body (the library's api rule; `Library/List.fsi:98`). A pure list's range subscript, strided or not, now checks as a `List[\E\]` under the one library. Its open-range subscript `l[#]` does not (section 7, R-1159's new line).
2. **R-1167.** `Library/FortressLibrary.fsi:1028`, trait `Condition`: `getDefault(e:E): E`, the component's header (`Library/FortressLibrary.fss:1741`), without `abstract`, since the component gives it a body.
3. **R-1168.** `Library/QuickCheck.fsi:112` and `Library/QuickCheck.fss:134`, trait `GenGenerator[\E,T extends Generator[\E\]\]`: `generate(c:TestContext): T`, the type of the inherited `Gen[\T\]`'s `abstract generate(c:TestContext): T` (`QuickCheck.fsi:91`); the body already answers `fromGenerator ...`, a `T`. The five Return Type Rule errors at `QuickCheck.fsi:112` go; a program that imports QuickCheck still stops at Random's api's ten errors, R-1233's.
4. **R-1255.** `SyntaxChecker.forFnDeclOnly` (`ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java:258`, `:301-303`): `isCoercion` is computed first, and in a trait or object a coercion's modifiers are checked against `Modifiers.MethodMod.combine(Modifiers.Widens)`; every other method's against `MethodMod` as before. The compile then stops at the code generator (section 7, R-1255's new line).
5. **R-1254.** `WhereConstraint` (`ProjectFortress/src/com/sun/fortress/parser/MayNewlineHeader.rats:162-165`): the alternative `a1:Type w widens w or w coerces w a2:Type` moved before `a1:Type w widens w a2:Type`, and the grammar comment above it (`:140-150`) in the same order. `ant compileAll` remade `parser/Fortress.java` and `parser/templateparser/TemplateParser.java` (93 lines changed each), committed with it. The template parser's `MayNewlineHeader.rats` `modify`s the parser's module, so it holds no copy of the rule.
6. **R-1160.** `FileTests.InterpreterTest.thrownAtLoad` (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:882-885`): also counts a `FortressException` that holds static errors. The parse throws its errors, the syntax check's among them, as one `ProgramError(result.errors())` (`ProjectFortress/src/com/sun/fortress/repository/GraphRepository.java:832`), the only use of that constructor in `ProjectFortress/src/com/sun/fortress` (`grep -rn 'new ProgramError(.*errors()'`).
7. **R-1120.** `Specification/preliminaries/overview.tex:401`, `:403`, `:405`: `NSUBSET`, `NSUBSETEQ`, `NEQV`; a `\revision` box at `:422-427`; Appendix I's entry "The ASCII shorthands of three operators, in the overview" (`Specification/appendices/changes.tex:6699-6766`, `\seclabel{revival-overview-shorthands}`); the decision record `explorations/compile-ladder/rung-library-apis-front-end/decision-record.md`. The front matter's paragraph on the revision (`Specification/fortress/preamble.tex:61-70`) stays true and is unchanged. The specification built once: both `./ant genSource` and `./ant tex` "BUILD SUCCESSFUL", the warning grep 0, and `pdftotext` of the PDF shows the box: "The table named the shorthands of ̸⊂, ̸⊆ and ̸≡ NOTSUBSET, NOTSUBSETEQ and NOTEQUIV, names that Appendix F, where Appendix E places the short names of operators, does not give."

## 2. The failing runs and the passing runs

Each `Expected failure:` line as echoed, the run on the base's code (no edit of the code it reads was built), then the run after the fix.

**R-1159** (`FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh r1159base ProjectFortress/one_library_tests OneLibraryPureListRangeSubscript.test`, 03:47:45, PureList.fsi unedited):

    Expected failure: junit.sh reports FAILURES!!! for OneLibraryPureListRangeSubscript, its compile refused 'Right-hand side has type ZeroIndexed[\ZZ32\], but declared type is PureList.List[\ZZ32\].'
    . compile ProjectFortress/one_library_tests/OneLibraryPureListRangeSubscript ProjectFortress/one_library_tests/OneLibraryPureListRangeSubscript.fss:8:27-34:
        Right-hand side has type ZeroIndexed[\ZZ32\], but declared type is PureList.List[\ZZ32\].
    File OneLibraryPureListRangeSubscript.fss has 2 errors.
    Tests run: 1,  Failures: 1,  Errors: 0

After (`... junit.sh r1159fix ... OneLibraryPureListRangeSubscript.test OneLibraryPureListImport.test`): `OK (2 tests)`. Walk's `tests/PureListQuick.fss`, `PureListStridedSubscriptWalk.fss`, `PureListStridedSubscriptObjectsWalk.fss` through `harness-one.sh`: `OK (3 tests)`.

**R-1167** (`... junit.sh r1167base ProjectFortress/one_library_tests OneLibraryMaybeGetDefault.test`, 03:49:34, FortressLibrary.fsi unedited):

    Expected failure: junit.sh reports FAILURES!!! for OneLibraryMaybeGetDefault, its compile refused 'No such method Maybe[\ZZ32\].getDefault.'
    . compile ProjectFortress/one_library_tests/OneLibraryMaybeGetDefault ProjectFortress/one_library_tests/OneLibraryMaybeGetDefault.fss:8:12-25:
        No such method Maybe[\ZZ32\].getDefault.
    File OneLibraryMaybeGetDefault.fss has 2 errors.

After: `OK (1 test)`. Walk's `tests/ExclusionRemainderRungH.fss`, the row's reproducer, unedited: `OK (1 test)`.

**R-1168** (`... junit.sh r1168base ProjectFortress/one_library_tests OneLibraryQuickCheckImport.test`, 03:51:00, QuickCheck unedited):

    Expected failure: junit.sh reports FAILURES!!! for OneLibraryQuickCheckImport, its compile refused with the Return Type Rule's error 'For generate, the return type of (QuickCheck.GenGenerator[...], QuickCheck.TestContext)->Generator[...] @ Library/QuickCheck.fsi:112 should be a subtype of the return type of ...' at GenGenerator's generate
        For generate,
    the return type of (QuickCheck.GenGenerator[\Char,String\], QuickCheck.TestContext)->Generator[\Char\] @ Library/QuickCheck.fsi:112:5-43 should be a subtype of the
        return type of (QuickCheck.Gen[\String\], QuickCheck.TestContext)->String @ Library/QuickCheck.fsi:91:5-96:35
    File OneLibraryQuickCheckImport.fss has 15 errors.

After the fix the same plain test still failed, with Random's ten errors only (`junit.sh r1168fix`): "File OneLibraryQuickCheckImport.fss has 10 errors.", each 'Ill-formed type: Random.RandomGen[\U\]' or 'Ill-formed type: Vector[\N,degree\]' at `Library/Random.fsi:15`, `:56`, `:73`, `:142`, `:143`, `:151`, `:214`, `:223`. So the test became the expected failure `XXXOneLibraryQuickCheckImport`, with `compile_err_contains=Ill-formed type: Random.RandomGen[\\U\\]` and `compile_err_does_not_contain=For generate`. On the old code (`FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base38 <tree>/tmp/.../old-caches junit <tree>/ProjectFortress/one_library_tests/XXXOneLibraryQuickCheckImport.test`):

    Expected failure (old code, base library): fortress junit reports FAILURES!!! for XXXOneLibraryQuickCheckImport: the compile fails with Random's errors and with 'For generate', so its key compile_err_does_not_contain=For generate is unmet
    File XXXOneLibraryQuickCheckImport.fss has 15 errors.
     Saw failure, but did not satisfy compile_err_does_not_contain; expected
    For generate

On the fix (`junit.sh r1168xxx`): " Saw expected failure", `OK (1 test)`. The first `XXX` test the rung adds, shown red on a deliberate fix: for one run the program imported neither QuickCheck nor Random (so Random's errors could not show), then restored (`diff` empty): " Saw failure, but did not satisfy compile_err_contains; expected / Ill-formed type: Random.RandomGen[\U\]", `FAILURES!!!`, "Saw wrong failure. compile". Walk's five programs that import QuickCheck (`GenZZPerturbWalk`, `AnyGenPerturbOtherType`, `QuickCheckTest`, `ReflectiveNumberTypes`, `ReflectiveQuickCheckTest`) through `harness-one.sh`: `OK (5 tests)`.

**R-1255, R-1254, R-1160** on the base's code, before the first build (`ONE_JVM=1 ... junit.sh frontbase ProjectFortress/parser_tests WideningCoercionModifier.test WhereWidensOrCoerces.test ; harness-one.sh ... SyntaxCheckRefusalAtLoad.fss SyntaxCheckRefusalAtLoad.test`, 03:56:56):

    Expected failure: junit.sh reports FAILURES!!! for WideningCoercionModifier, its compile refused 'widens cannot modify a method, coerce'
    Expected failure: junit.sh reports FAILURES!!! for WhereWidensOrCoerces, its compile refused with 'Syntax Error' at coerces
    Expected failure: harness-one.sh reports ' Failed after load' for SyntaxCheckRefusalAtLoad, the refusal 'Object method n lacks a body.' not counted as a refusal at load
    ProjectFortress/parser_tests/WideningCoercionModifier.fss:6:3-31:
        widens cannot modify a method, coerce
    ProjectFortress/parser_tests/WhereWidensOrCoerces.fss:6:38:
        Syntax Error
     Failed after load
    com.sun.fortress.exceptions.ProgramError: nulltmp/rung-library-apis-front-end/h1/tests/SyntaxCheckRefusalAtLoad.fss:6:3-7:1:
        Object method n lacks a body.

R-1255 after the syntax check's fix, as the section's plain compile (`junit.sh r1255fix`): another failure, settled before the next edit: " UNEXPECTED exception / com.sun.fortress.exceptions.CompilerError: ... WideningCoercionModifier.fss:6:3-31: Don't know how to compile this kind of FnDecl. node = coerce_Wd(x:ZZ32):Wd". Its cause is the code generator's set of compilable modifiers (`CodeGen.java:3469-3472`, read at `:3544`), rung G's file. So the promoted test is a `typecheck` test, and `compiler_tests/XXXWideningCoercionCompiled` (`compile_exception_contains=Don't know how to compile this kind of FnDecl.`) records the wall. The `typecheck` forms on the old code (`old-fortress.sh ... junit .../WideningCoercionModifier.test`, then `.../WhereWidensOrCoerces.test`):

    Expected failure (old code): fortress junit reports FAILURES!!! for WideningCoercionModifier's typecheck, refused 'widens cannot modify a method, coerce'
    . typecheck .../ProjectFortress/parser_tests/WideningCoercionModifier .../WideningCoercionModifier.fss:6:3-31:
        widens cannot modify a method, coerce
    Expected failure (old code): fortress junit reports FAILURES!!! for WhereWidensOrCoerces's typecheck, 'Syntax Error' at the column of coerces
    . typecheck .../ProjectFortress/parser_tests/WhereWidensOrCoerces .../WhereWidensOrCoerces.fss:6:38:
        Syntax Error

Passing, each in the last run after its code's last change: R-1255 (`junit.sh r1255fix2 ... WideningCoercionModifier.test` and `junit.sh r1255xxx ProjectFortress/compiler_tests XXXWideningCoercionCompiled.test`): " typecheck ... WideningCoercionModifier  OK", " OK Saw expected exception"; R-1254 (`junit.sh r1254fix ... WhereWidensOrCoerces.test WideningCoercionModifier.test`, after the grammar's build): `OK (2 tests)`; R-1160 (`harness-one.sh ... SyntaxCheckRefusalAtLoad.fss SyntaxCheckRefusalAtLoad.test`, after its build): " OK Saw expected refusal at load", `OK (1 test)`. The 132 walk tests with a `load_` key (`ls ProjectFortress/tests/*.test`, each with its `.fss`) through `harness-one.sh` in one JVM after R-1160's build: `OK (132 tests)`; no verdict changed.

## 3. Where the fixes belong, and the precedents

Each api fix is the library's api rule (`references/library.md`, "Designing a change"; F-286, F-297): the api states the member at the component's header, `abstract` where the component gives no body. Ways the library offers and not taken: for R-1159, the api's `ZeroIndexed` range subscript narrowed (it serves every indexed type), or the program writing `asif`; for R-1167, `getDefault` on `Maybe`'s api only (the component declares it on `Condition`, and `Just`'s and `Nothing`'s apis restate it); for R-1168, `GenGenerator` dropping its own `generate` (the component needs its body) or the extenders restating `generate` at their `T` (five declarations for one). The precedent for an api's subscript is `Library/List.fsi:98`, the sibling list's; PureList's api writes no `abstract` on its other bodiless members (`PureList.fsi:51-79`), a difference left as it is.

The front-end fixes are in the parse, phase 1, which both paths run (`explorations/coordinator/map/spec-to-implementation.md:288`, coercion declarations: parser `Method.rats:92`, and walk has no coercion code of its own). For R-1255 the ways were: a coercion's own modifier set in `Modifiers.java` (a file the section does not name), the grammar marking the coercion (it already builds the node with `Modifiers.Widens`, `Method.rats:102`), or the syntax check's own condition (taken, fork L1). For R-1254: the longer alternative first (taken, PEG order), or a lookahead `!(w or)` on the shorter one. For R-1160: a frame of `GraphRepository.syntaxExpand` (would also count an I/O failure and the "parse result was nonetheless empty" error), or the exception that holds static errors (taken). The precedent for the R-1120 revision is the overview's own earlier revision, `changes.tex:5936`.

No precedent repaired the same defect in the same file, so there are no other sites to count; `grep -c 'opr \[' Library/PureList.fsi` gives 2, both added.

## 4. What the specification settles

- R-1255, R-1254: "Coercion Declarations" gives `\option{\KWD{widens}}` in the grammar of a coercion and the constraint `Type widens or coerces Type` (`conversions-coercions.tex:228`, `:243`, `:270-273`), and the third "may be used only in a coercion with the widens reserved word" (`:278-279`).
- What the checker does with `T widens or coerces ZZ32` once it parses: it accepts the program (`typecheck`, exit 0); no Scala file of `scala_src/typechecker/` names `WhereCoerces` (`grep -rn WhereCoerces ProjectFortress/src/com/sun/fortress/scala_src` prints only the generated nodes and `linker/HygienicRenamer.scala`), so it neither checks nor uses the constraint: read in the code, no run shows it.
- The specification's own example, run once as an object `Vec[\T extends Number\]()` with `coerce[\S extends Number\](x: Vec[\S\]) where {T widens or coerces S} = Vec[\T\]()`: walk prints PASS; `bin/fortress typecheck` refuses it, "Cyclic type hierarchy: Type Vec transitively extends/coerces to itself.", which R-1237 holds.
- R-1120: the cross-references and P-26 (decision record, section 2).

## 5. Old against new

- `WideningCoercionModifier.fss` and `WhereWidensOrCoerces.fss` under walk, on the new code: each prints `PASS`, exit 0 (`bin/fortress parser_tests/...`); `bin/fortress compile parser_tests/WhereWidensOrCoerces.fss`: "Don't know how to compile this kind of FnDecl. node = coerce_Wd[\T extends Number\](x:ZZ32):Wd[\T\]", rc 1. On the old code both stop at the parse, as the failing runs above show.
- The parser reads the appendix's names: a program with `opr ⊄(a: ZZ32, b: ZZ32): Boolean = a < b` and `opr ⊈(a: ZZ32, b: ZZ32): Boolean = a <= b` printing `t NEQV f`, `t NEQV t`, `1 NSUBSET 2`, `2 NSUBSET 2`, `2 NSUBSETEQ 2`, `3 NSUBSETEQ 2` prints under walk "NEQV true false", "NSUBSET true false", "NSUBSETEQ true false"; `FORTRESS_LIBRARY=one bin/fortress typecheck` exits 0.
- The character literals: `'NOTEQUIV' = '≢'`, `'NOTSUBSET' = '⊄'`, `'NOTSUBSETEQ' = '⊈'` and the same for `'NEQV'`, `'NSUBSET'`, `'NSUBSETEQ'` print `true` six times under walk (R-1262).

## 6. Suites, tracks and stages

On the final code, af2c33075 (3eb952a39 changes only the specification and the record):

- `ant testSystem`: `BUILD SUCCESSFUL`, `Total time: 6 minutes 37 seconds`; the four shards 231 + 234 + 235 + 229 = 929 tests, 0 failures, 0 errors.
- `ant testOneLibrary`: `BUILD SUCCESSFUL`, `Total time: 4 minutes 22 seconds`; "Tests run: 71, Failures: 0, Errors: 0".
- The parser track, `ant testParser` (`ParserJUTest` over `parser_tests/`, where an `XXX` file must fail to parse and every other must parse): `BUILD SUCCESSFUL`; "Tests run: 190, Failures: 0, Errors: 0".
- `ant testQuick` (the compiler track holds `parser_tests/`; the parser is a phase both paths share): `BUILD SUCCESSFUL`, `Total time: 12 minutes 18 seconds`; compiler "Tests run: 1897, Failures: 0, Errors: 0", othercompiler "Tests run: 263, Failures: 0, Errors: 0", library "Tests run: 86, Failures: 0, Errors: 0"; " compile .../compiler_tests/XXXWideningCoercionCompiled  OK Saw expected exception", " typecheck .../parser_tests/WhereWidensOrCoerces  OK", " typecheck .../parser_tests/WideningCoercionModifier  OK".
- The count stage, run once on af2c33075 into `tmp/rung-library-apis-front-end/checker-count-postedit.txt`: `diff explorations/compile-ladder/climb-batch-37b/gate/checker-count.txt` against it prints nothing (exit 0): `#total 0`, `#crash none`.
- The distance stage, run once on af2c33075: `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-37b/gate/distance.txt tmp/.../distance-postedit.txt` prints "DISTANCE SAME   0"; `dist-post/errors.tsv` and `explorations/compile-ladder/gate/distance-sites.tsv` hold only their header line, so no site moved.
- The checker's timing is rung K's; this rung changes no Scala.

## 7. Rows that turned out not to be small

- **R-1159**, for `l[#]`. After the fix a pure list's range subscript checks as a `List`, but its open-range subscript `l[#]` is typed at `Indexed`'s `opr[_:TrivialOpenRange] : Indexed[\E,I\]` (`Library/FortressLibrary.fsi:1460`), since PureList declares no open-range subscript in its component either (`Library/PureList.fss`): the step-10 run stops `tests/PureListQuick.fss:90` under the one library, "Could not check call to function chkPop / - (PureList.List[\ZZ32\], ZZ32)->() is not applicable to an argument of type (Indexed[\ZZ32,ZZ32\], ZZ32).". Its fix is a declaration in `Library/PureList.fss`, which the section does not name. Its whole new line is in `record.md`.
- **R-1255**, for its compile. The syntax check's fix is in place and tested; the section's plain compile cannot pass, since the code generator compiles no `FnDecl` with the modifier `widens` (`CodeGen.java:3469-3472`, rung G's file). By fork X3 the row stays open, its whole new line stating the code generator's refusal.
- **R-1168** is closed by its fix, not rewritten: the compile then stops at Random's errors, which are no error of QuickCheck and which R-1233 already holds (step 8: an open row that holds the added cause keeps it). R-1233's whole new line names the new expected failure as its reproducer.
- **R-1254** closes on its `typecheck` test: its own gap, the parse, is repaired, and what stops its plain compile is R-1255's remaining gap.

## 8. The suite on the compiled path (step 10)

The list `tmp/rung-library-apis-front-end/suite-list.tsv`, each program under both libraries: `tests/PureListQuick.fss`, `PureListStridedSubscriptWalk.fss`, `PureListStridedSubscriptObjectsWalk.fss`, `ExclusionRemainderRungH.fss`, `HeapTest.fss`, `RangePrototype.fss`, `WordCountSmall.fss`, `ListNullPointer.fss` (the importers of PureList and the callers of `getDefault`), `GenZZPerturbWalk.fss`, `QuickCheckTest.fss`, `ReflectiveQuickCheckTest.fss`, `AnyGenPerturbOtherType.fss`, `ReflectiveNumberTypes.fss` (the importers of QuickCheck), `SyntaxCheckRefusalAtLoad.fss` and `whereTest.fss`. `explorations/coordinator/tools/suite-compiled/run.sh <list> - tmp/.../suite tmp/.../suite-out`: "LISTED 30 PASS 2 FAIL 28". The two passes are `tests/SyntaxCheckRefusalAtLoad.fss`, which the compile refuses as its keys name, under both libraries; it is a new program of `tests/`, which the gate tries itself, so the rung adds no line to `explorations/compile-ladder/gate/suite-compiled.tsv`. Where the others stop under the one library:

- `PureListStridedSubscriptWalk`, `PureListStridedSubscriptObjectsWalk`, `ListNullPointer`: they now compile, and the run dies at the first PureList call, "Unable to read serialized data for PureList?$\^|_|\_???$\=?Arrow?...", since no PureList jar exists: `fortress compile ../Library/PureList.fss` under the one library stops at "Library/PureList.fss:499:3-32: Must provide type for initializer List(ls)", which R-837's notes hold.
- `PureListQuick`: R-1159's `l[#]` (section 7).
- The five QuickCheck importers: R-1233's ten errors.
- `ExclusionRemainderRungH`: `:93`, a numerals' array literal typed at a union of numeral types, and `:102`, "Generator2[\ZZ32\] has no getter called p", the line rung W edits.
- `HeapTest`: "Missing parameter type for s" (`:103`; inference of a parameter's type is not built, R-405). `WordCountSmall`: `File.fsi:84`'s `characters` against `FileSupport.fsi:100` (R-1095's notes). `RangePrototype`: 11 errors of its own typing, a `Maybe[\ZZ32\]` where `ZZ32` is declared among them.
- `whereTest`: "Exception in thread "main" java.lang.Error: non-type where clause bindings: Not yet implemented", a crash no row held: NEW-L-1.

## 9. Sentences of the specification made false

- None by the code changes. `Specification/fortress/preamble.tex:77` lists "widening coercion" among the features not yet supported; it stays true: the front end now reads `widens`, walk runs the program without giving the modifier a meaning of its own, and the code generator refuses it (R-1255).
- The revision changes `overview.tex:401`, `:403`, `:405`: before `\txt{NOTSUBSET}`, `\txt{NOTSUBSETEQ}`, `\txt{NOTEQUIV}`; after `\txt{NSUBSET}`, `\txt{NSUBSETEQ}`, `\txt{NEQV}`, each `& \emph{becomes} &` its unchanged character.
- `grep -rn '~1159\|~1167\|~1168\|~1254\|~1255\|~1160\|~1120' Specification --include=*.tex` prints nothing on the final tree; `grep -rn 'NOTEQUIV\|NOTSUBSET' Specification --include=*.tex` prints only the new box and Appendix I's entry.
- The comment line of `ProjectFortress/tests/NotEquivShorthandWalk.fss:1` still calls `NOTEQUIV` "The overview's ASCII shorthand"; the brief keeps the test as it is, so the gather may respell it.

## 10. Points to report

- Each fix as made: section 1. Each test failing on the base and passing after: section 2; promoted: `one_library_tests/XXXOneLibraryPureListRangeSubscript` to `OneLibraryPureListRangeSubscript`, `parser_tests/XXXWideningCoercionModifier` to `WideningCoercionModifier` (a `typecheck` test), `parser_tests/XXXWhereWidensOrCoerces` to `WhereWidensOrCoerces` (a `typecheck` test). New: `one_library_tests/OneLibraryMaybeGetDefault`, `one_library_tests/XXXOneLibraryQuickCheckImport`, `compiler_tests/XXXWideningCoercionCompiled`, `tests/SyntaxCheckRefusalAtLoad`.
- Rows not small: R-1159 (`l[#]`), R-1255 (the code generator): section 7, their lines in `record.md`.
- The errors of the checker against QuickCheck after the first: ten, all of Random's api, R-1233's (section 2, R-1168).
- The overview's three lines before and after: section 9.
- Walk's suite, the onelibrary track and the parser track, and the stages: section 6.
- Sentences of the specification made false: none (section 9).
- Open rows that cite a file the rung edited, beyond its section's, each staying by fork X3 (the rung fixes no row beyond its section's): `Library/FortressLibrary.fsi`: 52 open rows, none citing trait `Condition` (`:1015-1046`) but R-1167; `MayNewlineHeader.rats`: R-376 (an arrow static argument, another rule); `SyntaxChecker.java`: R-177, R-838 (other checks); `FileTests.java`: R-391, R-392, R-639, R-1153 (other parts of the harness); `overview.tex`: R-1261 (the `XOR` entry, which the brief leaves), R-50, R-1246; `changes.tex`: R-405, R-537, R-538, R-713, R-893, R-1212, R-1241 (other entries). R-1262, the character literals' names (`Literal.rats:440-442`), cites no edited file and is named in Appendix I's new entry as its departure.
- Files edited beyond those named: `ProjectFortress/src/com/sun/fortress/parser/Fortress.java` and `parser/templateparser/TemplateParser.java`, generated (the brief names "the generated parser files it remakes"); `Specification/appendices/changes.tex` and the decision record, the revision form's parts (P-96); `ProjectFortress/compiler_tests/XXXWideningCoercionCompiled.fss`, `.test`, a test.

## 11. Decisions

1. R-1255's and R-1254's tests as `typecheck` tests, with an `XXX` compile test for the code generator. Not taken: a plain compile (red until rung G's file changes); adding `Widens` to `fnDeclCompilableModifiers` (`CodeGen.java`, rung G's, and "Not: the code generator"); a `WhereWidensOrCoerces` program without `widens` (the specification allows the constraint only in a widening coercion, `conversions-coercions.tex:278-279`). Evidence: `junit.sh r1255fix` above.
2. R-1255 stays open with its whole new line (fork X3), and R-1254 closes. Not taken: closing R-1255 and filing the code generator's refusal as a new row (one gap a row, but X3 keeps a row whose test cannot be written as given); keeping R-1254 open too (its own gap is repaired; the compile's stop is R-1255's).
3. R-1168 closes, and R-1233's line takes the expected failure as its reproducer. Not taken: R-1168's whole new line naming Random's errors (they are R-1233's; brief step 8); editing `Library/Random.fsi` (not named, and its bounds are a design question: `RandomDistribution[\U\]` is unbounded where `RandomGen` needs `Number`).
4. R-1159 stays open with its whole new line for `l[#]`. Not taken: declaring `opr[_:TrivialOpenRange]: List[\E\]` in `Library/PureList.fss` and its api (the component is not named: "report a row that turns out not to be small instead of widening its fix").
5. `abstract` on `PureList.fsi`'s `opr [n:ZZ32]: E` only. Not taken: no `abstract`, as the file's other bodiless members (the file's local practice); `abstract` on all of them (members the section does not name). Evidence: library.md's api rule, `List.fsi:98`.
6. R-1160's predicate: a `FortressException` that holds static errors. Not taken: a frame of `GraphRepository.syntaxExpand`; any `ProgramError` (also a run-time error). Evidence: `GraphRepository.java:832` is the constructor's one use.
7. The Appendix I entry placed before "Passages not yet revised", the last revision entry's place. Its rationale cites P-26 as "the revival's decision of 23 September 2026", as `changes.tex:3105-3106` does.
8. No program joins `suite-compiled.tsv`: the one that passes, `SyntaxCheckRefusalAtLoad`, is new and the gate tries it.

## 12. Defects and their homes

- R-1159's range subscripts, R-1167, R-1168's `generate`, R-1254, R-1255's syntax check, R-1160: home 1, each by its plain test (R-1168's by the `compile_err_does_not_contain` key of its `XXX` test).
- R-1159's `l[#]`: home 3, its whole new line, reproducer `tests/PureListQuick.fss` (compiled by the gate's step 7); no rule settles that a pure list's `[#]` is a `List`.
- R-1255's code generator: home 2, `compiler_tests/XXXWideningCoercionCompiled` (the specification gives the modifier), with the row's new line.
- Random's ten ill-formed types: home 2, `one_library_tests/XXXOneLibraryQuickCheckImport`, with R-1233's new line.
- The compiled run of a PureList program dying at "Unable to read serialized data for PureList": its cause, PureList's component not compiling at `PureList.fss:499`, is R-837's (its notes name the line, and the row has no room for a note); no new row.
- `whereTest`'s crash on a `bool` where-clause binding: home 3, NEW-L-1, reproducer `tests/whereTest.fss`.
- Read in the code, no run shows it: the checker reads no `WhereCoerces` constraint (section 4); QuickCheck's api declares `generate(c:TestContext): Generator[\E\]` in `genGenerator` (`QuickCheck.fsi:195`), which its component does not declare (`QuickCheck.fss:409-412`), a difference the export check would refuse if a stage checked QuickCheck.

## 13. Commands worked out

- The open-row list per edited file: `python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE`.
- A one-library compile of a component outside the fourteen, against the onelibrary track's jars, in a copy: `cp -a ProjectFortress/test-caches/fast-onelibrary tmp/X && cd ProjectFortress && FORTRESS_LIBRARY=one FORTRESS_CACHES=$FORTRESS_HOME/tmp/X ../bin/fortress compile ../Library/PureList.fss`.

## 14. Rules for the skills

- A promoted parser test whose program the code generator refuses can still assert the front end with the `.test` command `typecheck` (as `compiler_tests/CondExtendChecker.test`), beside an `XXX` compile test for the wall.
- `ParserJUTest` (`ant testParser`, also in testFast's misc track) parses every `.fss` of `parser_tests/` and asks an `XXX`-named one to fail the parse, so promoting a parser test also changes what that track asks of it.
