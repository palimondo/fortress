# Rung A3 of climb batch 42d: an array alias compared, an alias compared by its scanned text, a type declaration in another's reach refused, an exported header's where clause compared

- problem: R-1590, R-1591, R-1592 and R-1593, run 3's A2 skeptic's and worker's rows (`explorations/fortress-gap-ledger.md:339`, `:340`, `:113`, `:484`)
- spec: `Specification/basic/components/source-code.tex:324-327` (an alias satisfied only by one that is the same, compared "after ASCII conversion and scanning"), `:393-399` (a trait or object by one with the same header), `Specification/basic/declarations.tex:427-431` and `:533` (two declarations of one name in one namespace with overlapping reaches, no type declaration shadowing), `:372-374` (every static-variable declaration in the type namespace)
- precedent: the export check's own comparison of a header, clause by clause (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:1075`), and its tuple case for a structured type (`:727`); the disambiguator's refusal of a type declared twice, 'Type X is already declared.' (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:861`); the expander's scope of a where clause's alias in a trait (`ProjectFortress/src/com/sun/fortress/compiler/TypeAliasExpander.java:167`)
- deviation: the scan converts each token as the parser reads it, an operator's ASCII name or shorthand and the special tokens' shorthand, not a restricted word that names a character, which the parser does not convert either: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:532`
- deviation: the scan reads a declaration from its span's first column and finds its end by scanning, as the span's last column is not exact (`Fortress.rats`, `createSpan`): `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:596`
- deviation: a trait's or object's own where clause keeps its type aliases, each expanded at its declaration's place, where run 3's A2 dropped every where alias: `ProjectFortress/src/com/sun/fortress/compiler/TypeAliasExpander.java:221`
- deviation: two static parameters of one name in one list are not refused by the reach's refusal (R-852's half), which fork X3 keeps for its row: `ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TypeDisambiguator.java:92`
- deviation: walk passes over a where clause's alias in a trait's or object's header, as over a size condition: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildEnvironments.java:1091`
- historical: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:1`, `ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TypeDisambiguator.java:1`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildEnvironments.java:1` (each `git cat-file -e a874948ac:FILE`; `TypeAliasExpander.java` is the revival's)

**Two launches worked the rung.** The first seeded the worktree from the base build (`seed-worktree.sh`, exit 0, no warning), wrote the tests, saw them fail on the base's code, made the four fixes in five commits (497d860f10 to 2da8aa925c, all pushed), built the final code, ran the count stage on the base build and on 2da8aa925c, and was stopped with the session's process while `ant testQuick` ran (its log ends at 01:07 UTC with no `EXIT=` line; the machine booted again at 01:30). The second launch, this report's writer, took over at 2da8aa925c with no uncommitted edit but this file's draft: it changed no code, ran again nothing whose log was whole (the tests' failing and passing runs, the two count runs), and ran what the first left undone: the profile for the checker's second pass, `ant testQuick`, `ant testOneLibrary`, `ant testSystem`, the demos, step 7's driver over the alias family, the distance stage, and four programs of its own (`ArrParam`, `XXXtypeParamShadowing` under walk, `whereTest` compiled, each on the base and the head, and a compile that filled the head's private caches with the one library's apis). Every run below names the commit it ran on; the code has been 2da8aa925c since 00:11 UTC on 2026-12-21 (`ProjectFortress/build/` newer than every edited source).

## What changed and why

Five commits on `wip/rung-front-alias-export-third`, each a step of the section, in its order:

1. **497d860f10, the tests first.** `tests/ExportTypeAliasDiffers.fss`, its `.test` and its api `test_library/ExportTypeAliasDiffers.fsi` gain R-1590's array and matrix aliases declared the same, `type Vec3 = RR64[3]` and `type Mat23 = RR64[2, 3]`, and R-1591's two pairs: `type Paren = (ZZ32)` in the api against `type Paren = ZZ32`, and one text `type OneText = T` whose `T` is `FirstAPI.T` in the api and the component's own `trait T`. The two static parameters named `T` of the family's aliases (`Holder`, `Same`) are renamed `X` and `E`, since R-1592's refusal refuses a static parameter named as the imported trait. The key, now one `load_exception_matches` with lookaheads, asks the refusal to list `Idx`, `Holder`, `Spelled` and `Paren` and none of the others. `tests/TypeAliasDeclaredTwiceRefused.fss` gains R-1592's two declarations: `shaded[\Shade\]` beside `trait Shade`, and `painted(x: Tint): String where { type Hue = ZZ32 }` beside `trait Hue` and `type Tint = Hue`. New, `compiler_tests/ExportTraitWhereClause.fsi` and `.fss` with `XXXExportTraitWhereClause.test`: an api's `trait Lab[\T\] where { type L = T }` and `object Tag[\T\](x: K) where { type K = T }`, the component's without the clauses (R-1593); the `XXX` prefix is the family's refusal form (`compiler_tests/XXXExportValueParameterNames.test`), which asks the compile to fail with the named errors.
2. **6c3e9deed7, R-1590.** `ExportChecker.equalTypes` (`scala_src/typechecker/ExportChecker.scala:739`) compares two array types by their element types and their extents, and two matrix types likewise, through `equalListExtentRanges`, `equalExtentRanges` and `equalOptStaticArgs` (`:748-773`); its comment no longer calls the two removed after type checking, which the alias check precedes.
3. **bccc1d3ec8, R-1591.** `equalTypeAliases` (`:517`) compares the two declarations' scanned text, `ScannedText.of` (`:532-678`): the declaration's source, read from its span's first column (`source`, `:562`), scanned into input elements after ASCII conversion (`declaration`, `:596`): words pasted across line terminators by ampersands, an operator's ASCII name or shorthand converted as the parser converts it (`PrecedenceMap.canon`), the special tokens' shorthand converted as the parser takes either (`[\`, `\]`, `->`, `=>` and the rest of `Symbol.rats`'s pairs), a numeral's apostrophes made digit-group separators, string and character literals as written, and each whitespace element, comments included, one element that keeps only whether it breaks the line. The declaration ends at the first line break, comma or closing bracket outside the brackets that it opens, its type being a `NoNewlineType` (`parser/OtherDecl.rats:104`). Where a declaration's file cannot be read, the export check stops with 'The text of the type alias X cannot be read for the export check.'. The test gains two cases that the scan must take as the same: `type Arrow = ZZ32 -> ZZ32` against `ZZ32 → ZZ32`, and `type Spaced = (ZZ32,  ZZ32)` against `(ZZ32, (* two *) ZZ32)`.
4. **0b473c8b79, R-1592.** `TypeDisambiguator.extend` (`compiler/disambiguator/TypeDisambiguator.java:74`), which binds a declaration's static parameters and a trait's where-clause type variables, and `extendWhereAliases` (`:138`), which binds a where clause's aliases, first call `refuseDeclaredInReach` (`:92`): a name that the environment around already names as a type, a static parameter or where alias around the declaration (`hasTypeParam`) or a type of the unit or of an api that it imports explicitly (`explicitTypeConsNames`), is refused, 'Type A is already declared.', the words of the refusal of a type declared twice in one unit. The refusal of an alias beside another type of its unit moves into the same pass, `refuseAliasNamedTwice` (`:106`), called from `forComponent` and `forApi` (`:121`, `:127`), and the expander's copy, `TypeAliasExpander.refuseTypeNamedTwice`, is deleted with its two calls: a type declaration's name in its reach is decided by the disambiguator (section 3's drift check).
5. **2da8aa925c, R-1593.** The expander keeps the aliases of a trait's or object's own where clause, each as the expansion of its declaration at its declaration's place (`TypeAliasExpander.headerWhereClause`, `compiler/TypeAliasExpander.java:221`, called from `headerInWhere`, `:205`), where it dropped them; it still drops a function's or method's and an extends entry's. `equalTraitTypeHeaders` (`ExportChecker.scala:1075`) compares the two where clauses, 'due to different where clauses' (`:1090`), by `equalOptWhereClauses` (`:1108`): the bindings by name, bounds and kind, the constraints in order, each as the rest of a header is compared, an alias by `equalTypeAliases`, its scanned text, which the kept place gives; `equalBoolExprs` also compares a bool constraint's operations (`:1020`). Walk's reading of a trait's or object's where clause passes over such an alias as it passes over a size condition, where it called `bug` (`interpreter/evaluator/BuildEnvironments.java:1091`, `:1125`). The file's head comment now says which where clauses the check compares (`ExportChecker.scala:78`). The compiled test gains `trait Keyed[\T\] where { type K = T }` declared the same on both sides, which the check must accept.

Lines: 411 added and 51 removed over 12 files (`git diff --stat e95e207f4e 2da8aa925c`): `ExportChecker.scala` 274 changed lines, `TypeDisambiguator.java` 56 added, `TypeAliasExpander.java` 52 changed, `BuildEnvironments.java` 12 changed, the tests the rest.

**Step 2's array case, after step 3.** Since bccc1d3ec8 no alias reaches `equalTypes`: R-1590's test passes by the scanned text, and no run of the rung reaches the array or matrix case. Its other caller, the checker's `ApiTypeExtractor.sameParamTypes` (`scala_src/typechecker/ApiTypeExtractor.scala:207-219`), meets the api's normalized `Array1[\RR64,0,3\]` against the component's written `RR64[3]`, so a component's untyped parameter beside an array-typed one is refused on the base and on the head alike (probe `ArrParam`, below; NEW-A3-3). At step 2's own code state the case did close R-1590's two cases under walk (the run after step 2, below). The case stays: it is the comparison that the section's step 2 asks, and the one that NEW-A3-3's repair, comparing the two declarations as written, would reach.

## The tests: their failure on the base, their pass

Each `Expected failure:` line below is as the first launch's call echoed it, before the harness command, in a run that ended before its edit was first built (the first build of an edit is `tmp/.../build-step2.txt`, 23:42 UTC; every failing run below ended by 23:41).

**Walk, R-1590, R-1591 and R-1592** (on the seeded base build, 22:49 UTC):

    echo "Expected failure: under walk on the base's code, ExportTypeAliasDiffers is refused at load listing type Idx, Holder and Spelled, and also Vec3 and Mat23 (an array alias refused, R-1590) and OneText (its names resolved, R-1591), but not Paren (the parenthesis dropped, R-1591): its key load_exception_matches is unmet, red; TypeAliasDeclaredTwiceRefused is refused listing Twice, Shared and Single but not Shade or Hue (R-1592): its key unmet, red. Tests run: 2, Failures: 2"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-front-alias-export-third/h-base ProjectFortress/tests/ExportTypeAliasDiffers.fss ProjectFortress/tests/ExportTypeAliasDiffers.test ProjectFortress/tests/TypeAliasDeclaredTwiceRefused.fss ProjectFortress/tests/TypeAliasDeclaredTwiceRefused.test

    . interpret .../h-base/tests/TypeAliasDeclaredTwiceRefused
     Refused at load, but did not satisfy load_exception_matches; expected
        Type Twice is already declared. / Type Shared is already declared. / Type Single is already declared.
     Unmatched declarations: { (type Vec3 = ArrayType at ...ExportTypeAliasDiffers.fsi:10.13 ..., (type Mat23 = ArrayType at ..., (type OneText = FirstAPI.T at ...ExportTypeAliasDiffers.fsi:12:1-17, (type Idx ..., (type Holder[\X\] ..., (type Spelled ... }
    Tests run: 2,  Failures: 2,  Errors: 0

**Compiled, R-1593** (the tree's build still the base's, 23:22 UTC):

    echo "Expected failure: compiled on the base's code, ExportTraitWhereClause compiles with no error (the export check ignores the header's where clause, R-1593), so the XXX compile test sees no expected failure: FAILURES!!! Tests run: 1, Failures: 1"
    explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests XXXExportTraitWhereClause.test

    . compile ProjectFortress/compiler_tests/ExportTraitWhereClause
     Saw failure, but did not satisfy compile_err_matches; expected
    1) ...ExportTraitWhereClause(...FileTests$CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
    Tests run: 1,  Failures: 1,  Errors: 0

The same program compiled by hand on the base's code printed nothing and exited 0 (`bin/fortress compile compiler_tests/ExportTraitWhereClause.fss`, 'rc=0'), so the harness's 'Saw wrong failure' is the `XXX` form's report of a compile that refused nothing. This is the first `XXX` test that the rung adds, and the base's run is its red run on a tree where the defect shows; its expected failure is the refusal that the fix makes (below).

**Compiled on the one library, R-1590 and R-1591** (step 7's driver on the base's code stopped three times when the one library's build was killed for memory, 'ONE-LIBRARY-NOT-BUILT'; so by hand, in a private caches folder, 23:39 UTC):

    echo "Expected failure: compiled with the one library on the base's code, by hand: ExportTypeAliasDiffers is refused listing Vec3, Mat23 and OneText among the unmatched aliases, and not Paren"
    cd ProjectFortress && FORTRESS_LIBRARY=one FORTRESS_CACHES=$FORTRESS_HOME/tmp/rung-front-alias-export-third/onebase-caches ../bin/fortress compile tests/ExportTypeAliasDiffers.fss

    rc=255
        (type Vec3 = Array1[\RR64,0,3\] at .../ExportTypeAliasDiffers.fsi:10:1-19,
        (type Mat23 = Array2[\RR64,0,2,0,3\] at .../ExportTypeAliasDiffers.fsi:11:1-23,
        (type OneText = FirstAPI.T at .../ExportTypeAliasDiffers.fsi:12:1-17,
    File ExportTypeAliasDiffers.fss has 1 error.

**After each step.** Step 2 (`harness-one.sh ... h-s2`, 23:44 UTC, echoing 'Expected after step 2 under walk: ExportTypeAliasDiffers still red, its refusal now without Vec3 and Mat23 (R-1590 fixed) but still listing OneText and not Paren'): the refusal lists `OneText`, `Idx`, `Holder` and `Spelled`, 'Tests run: 1,  Failures: 1'. Step 3 (`h-s3`, 23:55 UTC): 'OK (1 test)'. Step 4 (`h-s4`, 00:03 UTC, the reach's test with the alias family and the team's `whereTest`): 'OK (8 tests)'.

**The last runs on the final code (2da8aa925c's code, built 00:11 UTC):**

    echo "Expected after step 5 under walk: the where aliases of a trait's and an object's header kept for the export check, walk runs TypeAliasExpansion and whereTest as before, and the family stays green: OK (8 tests)"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-front-alias-export-third/h-s5 $T/TypeAliasDeclaredTwiceRefused.fss $T/TypeAliasDeclaredTwiceRefused.test $T/TypeAliasExpansion.fss $T/whereTest.fss $T/ExportTypeAliasDiffers.fss $T/ExportTypeAliasDiffers.test $T/TypeAliasApiDeclaredTwiceRefused.fss $T/TypeAliasApiDeclaredTwiceRefused.test $T/TypeAliasImported.fss $T/DoubleStruckNumberAliases.fss $T/TypeAliasNotTraitRefused.fss $T/TypeAliasNotTraitRefused.test
    . interpret .../h-s5/tests/TypeAliasDeclaredTwiceRefused  OK Saw expected refusal at load
    . interpret .../h-s5/tests/ExportTypeAliasDiffers  OK Saw expected refusal at load
    OK (8 tests)

    echo "Expected after step 5: XXXExportTraitWhereClause green, Lab and Tag refused for different where clauses and Keyed, with the same where clause, not listed: OK (1 test)"
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh s5b ProjectFortress/compiler_tests XXXExportTraitWhereClause.test
    . compile ProjectFortress/compiler_tests/ExportTraitWhereClause ...ExportTraitWhereClause.fss:2:11-32:
     Saw expected failure
    OK (1 test)

The export family's other compiled refusals ran beside it, unchanged and green (`junit.sh s5 ... XXXExportTraitWhereClause.test XXX3g.test XXX1an.test XXXExportValueParameterNames.test XXXExportValueParameterNamesSwapped.test`, 'OK (5 tests)'). The suites below ran every one of these tests again on the final code. Step 7's driver compiled `ExportTypeAliasDiffers` and `TypeAliasDeclaredTwiceRefused` under the one library on the final code: each 'PASS', 'refused at compile as its .test names' (below, "The interpreter's suite on the compiled path").

## Where the fix belongs, and the precedent search

- **R-1590 and R-1593, the export check** (`explorations/coordinator/map/spec-to-implementation.md`, the export row: `scala_src/typechecker/ExportChecker.scala`). `equalTypes` already compares each structured type by its parts (the tuple case, `:727`; the arrow case, `:733`), so the array and matrix cases follow that form. `equalTraitTypeHeaders` already compares a header clause by clause, each with its own words (`:1075-1100`), so the where clause takes one more clause in that form. Other sites of the same defect in the file: two, each a where clause that the check binds and compares not, `equalFnHeaders` (`:964`, a function's or method's header) and `equalTraitTypeWheres` (`:1158`, an extends clause's entry); each is filed as a row (NEW-A3-1, NEW-A3-2), not widened into (fork X3).
- **R-1591, the alias comparison** (`ExportChecker.equalTypeAliases`, called from the expander, `TypeAliasExpander.java:323`, the one place both paths compare an exported alias). No code of the tree reads a declaration's source text by its span for a comparison (a search for readers of a span's line and of source files, `NodeUtil.apiName`, `nodes_util/NodeUtil.java:556`, reads a file's first lines for its name); the operator conversion reuses the parser's table (`parser_util/precedence_resolver/PrecedenceMap.java:176-184`, `isOperator` and `canon`).
- **R-1592, the reach of a type declaration** (`modules-and-phases.md`, B.4: the type disambiguator binds static parameters and where-clause names). The words are the refusal of a type declared twice (`ExprDisambiguator.scala:861-863`, `checkForShadowingType`; the expander's copy for an alias, moved here). Other sites: one, `ExprDisambiguator.checkForShadowingType`, which refuses two traits or objects of one name in a unit; its move into `refuseAliasNamedTwice` would edit `ExprDisambiguator.scala`, G3's file in this run, so it is a settled fix for the batch after (below, "The drift check's places").

## What the specification settles

- R-1590: "Type aliases ... are satisfied only by declarations that are the same" (`source-code.tex:323-324`): an alias of an array type declared the same is satisfied.
- R-1591: the footnote, "The declarations are compared after ASCII conversion and scanning, and differences in the characters within whitespace elements is permitted provided they do not change whether the whitespace element is line-breaking" (`:324-329`), with fork X21's reading: the text as scanned, not the type that it denotes. So a parenthesis counts, and a name counts as written.
- R-1592: "It is also a static error for multiple declarations with overlapping reaches to declare the same name in the same namespace unless the declarations are overloaded or one declaration shadows the other" (`declarations.tex:427-431`); "No other shadowing is permitted in a Fortress program" (`:533`), and no item of the shadowing list names a type declaration (`:476-529`); "all the static-variable declarations declare names in the type namespace" (`:372-374`); "the reach of any top-level declaration (including any imported declaration) is the component containing (or importing) that declaration" (`:454-456`). A name imported on demand is imported only where the component "does not provide an explicit declaration of" it (`source-code.tex:246-254`), so a static parameter beside a type that an on-demand import could bring is no second declaration in the reach, and the refusal counts only the unit's types and its explicit imports.
- R-1593: "A trait or object declaration is satisfied by a declaration that has the same header" (`source-code.tex:393-394`), whose footnote lets only the order of the modifiers, of the clauses and of the types in the extends, excludes and comprises clauses differ (`:394-399`); the where clause is a clause of the header (`Specification/basic/traits.tex:40-47`, a trait header's `TraitClause`, `Where` among them).

## Programs run old against new

- `tmp/.../probes/ParamShadow.fss`, a trait `Box[\T\]` whose method `get[\T\]` declares its own `T`, under walk: base (`old-fortress.sh`) 'ParamShadow.fss:4:10: Variable T is already declared.' (the team's expression pass, which reads a static parameter's name in the value namespace); head 'ParamShadow.fss:4:10: Type T is already declared.' (the type pass, now first). The program was refused before and is refused now; the words change, and no `.test` file pins the old words for a static parameter (a grep of `*/*.test` for 'is already declared': the pinned lines of `XXX1o`, `XXX1t`, `XXX1w`, `XXX1x`, `XXX5t`, `XXX7h`, `XXX9c` and `XXX9d` name no static parameter).
- `tmp/.../probes/ExpMethodWhere.fs[si]` and `ExpExtendsWhere.fs[si]` on head, compiled (prelude): each 'rc=0' with no error, where the text refuses each; filed as NEW-A3-1 and NEW-A3-2. The skeptic runs them on the base.
- `tmp/.../probes/arr/ArrParam.fs[si]`, an api's `f(a: RR64[3], n: ZZ32): ZZ32` and its component's `f(a: RR64[3], n): ZZ32 = n`, compiled on the one library (`FORTRESS_LIBRARY=one`, each side in its own private caches folder, `timeout -k 5 120`): base (`old-fortress.sh`) and head (2da8aa925c's code) alike, 'ArrParam.fss:3:15: Missing parameter type for n', 'File ArrParam.fss has 1 error.', rc 255. Filed as NEW-A3-3.
- `tests/XXXtypeParamShadowing.fss`, the team's expected failure of 2008 (`trait T end` and `object O[\T\] end`), under walk: base 'This program should be failed with a shadowing bug.', rc 0; head 'XXXtypeParamShadowing.fss:16:11: Type T is already declared.', rc 255 (below, fork X31).
- `tests/whereTest.fss` compiled on the one library: base and head alike, 'java.lang.Error: non-type where clause bindings: Not yet implemented' at `KindEnv.scala:211`, R-1282's crash; the kept where alias does not move it.

## The suites

The edit changes the checker's Scala (`ExportChecker.scala`), two shared phases under `compiler/` (name binding, `TypeDisambiguator.java`; the pre-type-checking desugaring, `TypeAliasExpander.java`) and walk (`BuildEnvironments.java`), so the three commands of `tests-running.md`, "When to run a whole suite", ran once each, one at a time, on 2da8aa925c's code (the machine: nproc 4, Intel(R) Xeon(R) Processor @ 2.10GHz, cpu family 6, model 207, 2100.000 MHz, boot 2026-12-21 01:30:40, JDK 25, each JVM at `FORTRESS_THREADS=4` as the suites set it):

    ant testQuick        (06:28 UTC)
    Tests run: 1698, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 856.352 sec     (compiler)
    Tests run: 69, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 178.356 sec       (othercompiler)
    Tests run: 105, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 170.567 sec      (library)
    BUILD SUCCESSFUL
    Total time: 14 minutes 24 seconds

    ant testOneLibrary   (06:42 UTC)
    Tests run: 892, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1,696.597 sec    (onelibrary)
    BUILD SUCCESSFUL
    Total time: 28 minutes 21 seconds

    ant testSystem       (07:10 UTC)
    Tests run: 284, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 601.852 sec      (shard 0)
    Tests run: 270, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 544.043 sec      (shard 1)
    Tests run: 280, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 563.99 sec       (shard 2)
    Tests run: 271, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 597.98 sec       (shard 3)
    BUILD SUCCESSFUL
    Total time: 10 minutes 5 seconds

Each build of the three kept the caches ('Caches .../default_repository/caches kept'), the code being 2da8aa925c's build. The first launch's `ant testQuick`, started at 00:37 UTC on the same code, was cut by the session's stop at 01:07 UTC with no `EXIT=` line (its library and othercompiler tracks had ended, 'Tests run: 105, Failures: 0' and 'Tests run: 69, Failures: 0'); the runs above replace it whole.

## The checker's time, the count and the distance

The count stage, both runs by the first launch, in the background, one after the other, `nice -n 19`, under a load of about 21 from other agents (machine: nproc 4, Intel(R) Xeon(R) Processor @ 2.10GHz, cpu family 6, model 207, 2100.000 MHz, boot 2026-12-20 06:43:11, JDK 25, `FORTRESS_THREADS=1`):

| run | tree | commit | load at start | seconds |
|---|---|---|---|---|
| base | `/home/user/fortress-base42d` | e95e207f4e | 23.79 21.05 20.82 | 516.7 ('real 8m36.696s') |
| change | this worktree | 2da8aa925c | 21.08 21.91 21.57 | 568.4 ('real 9m28.443s') |

- The tables: `diff` of the base's and the change's tables prints nothing ('TABLES-EQUAL'); both read `#total 0`, `#locations 0`, `#crash none`, and equal the last landed gate's table (`explorations/compile-ladder/climb-batch-42c/gate/checker-count.txt`, 'EQUAL-TO-GATE').
- The `run.txt` files, each run's tree and scratch paths replaced by one word: equal ('RUNTXT-EQUAL', 34 lines each).
- The second pass: a profile of the count stage on 2da8aa925c (JFR, `settings=profile`, 06:23 UTC, load about 2, 'real 3m51.220s', a profiled run and not a timing to compare). Of its 14,862 execution samples, 39 (0.26 %) hold a frame of `ExportChecker$ScannedText` (its top frames `java.util.regex.Pattern` matching and `String.charAt`, the word pasting and the line split over the rest of each alias's file), 10 (0.07 %) one of `TypeDisambiguator`, none `refuseDeclaredInReach`, `refuseAliasNamedTwice`, `headerWhereClause` or `equalOptWhereClauses`; the hottest methods are the AST walker's (`Walker.walkCases7$` 8.22 %, `walkCases0` 5.71 %, `ASTGenHelper$.scalaify` 5.39 %, `walkCases2` 5.12 %), and the overloading check holds 13.57 % inclusive. No gain worth a code state: the rung's own code is under a third of a percent, below the smoke test's reach; the pass changed nothing, so no `pass` run, and `change`'s results stand for it.
- The difference of 52 s between base and change is within the noise of a machine under a load of 21; the profile puts the rung's code at under 1 s of the run.

The distance stage, once, on 2da8aa925c's code (the tree's head then 88b16f8351, this report's draft, which changed no code), in the background under `nice -n 19` after the suites, 08:14 UTC (machine: nproc 4, Intel(R) Xeon(R) Processor @ 2.10GHz, cpu family 6, model 207, 2100.000 MHz, boot 2026-12-21 01:30:40, load 3.55 at start, JDK 25.0.5.1, `FORTRESS_THREADS=1`; 'real 6m48.236s'):

    explorations/coordinator/tools/distance/run.sh tmp/rung-front-alias-export-third/distance-postedit.txt tmp/rung-front-alias-export-third/dist-post
    #total	0
    #crash	none
    #seconds	404	FortressLibrary 224
    explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42c/gate/distance.txt tmp/rung-front-alias-export-third/distance-postedit.txt
    DISTANCE SAME   0

No site moved: `dist-post/errors.tsv` holds its header line alone, as the per-site list `explorations/compile-ladder/gate/distance-sites.tsv` holds none. The fourteen components of the one library that the stage checks meet neither the scanned-text comparison nor the reach's refusal nor the where clause's comparison with an error.

## The interpreter's suite on the compiled path

The change is on the compiled path (the checker's export check, two shared phases), so step 7's driver ran once after the last edit, on 2da8aa925c's code (the tree's head then 88b16f8351, this report's draft), over a list in the form of `explorations/compile-ladder/gate/suite-compiled.tsv`: the alias family's eleven programs that the gate's list holds under the one library, and `tests/whereTest.fss`, the team's program of where clauses, which the list does not hold and which the kept where aliases could reach (`explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv:1843`, 'typecheck' under the one library):

    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-front-alias-export-third/final-list.tsv - tmp/rung-front-alias-export-third/s7final tmp/rung-front-alias-export-third/s7final-out
    LISTED	12	PASS 11	FAIL 1	LEAVES 0	GONE 0
    CANDIDATES	0	JOINS 0
    FAIL	one	tests/whereTest.fss	compile exit 1: Exception in thread "main" java.lang.Error: non-type where clause bindings: Not yet implemented

The eleven listed programs pass, among them `ExportTypeAliasDiffers` and `TypeAliasDeclaredTwiceRefused`, 'refused at compile as its .test names', and `TypeAliasExpansion`, whose trait's where alias the expander now keeps. `whereTest` stays off the list: it fails at the checker's kind environment, which builds no `bool` where-clause binding (`scala_src/typechecker/staticenv/KindEnv.scala:211`, `NI.nyi("non-type where clause bindings")`, its trait's `where [\bool b', nat n\]`). The base's code crashes the same way (`old-fortress.sh ... compile tests/whereTest.fss` with `FORTRESS_LIBRARY=one`, 'non-type where clause bindings: Not yet implemented', `KindEnv.scala:211`): R-1282's crash, which the change does not move. No program joins the list (the list's file is the gate's, unchanged).

## The demos

The change edits walk and two phases that both paths run, so the demo driver of `explorations/compile-ladder/rung-team-demos/REPORT.md`, "Commands worked out", ran once on 2da8aa925c's code, after the last edit (`bash tmp/run-demos.sh tmp/demos`, in the background under `nice -n 19`, 07:20 UTC, 'real 42m54.643s'):

    demos: 52 run, 52 reached their end

## Sentences of the specification made false

None. `grep -rn '~1590\|~1591\|~1592\|~1593' Specification --include=*.tex` prints nothing. The Appendix I sentence on where-clause aliases, "A type alias declared in a \KWD{where} clause is in scope in its declaration, but for a trait's or object's static parameters and its \KWD{extends} and \KWD{excludes} clauses, in both implementations" (`Specification/appendices/changes.tex:6807-6809`), stays true: the scope is unchanged, and the refusal of a where alias named as a type in its reach is the text's (`declarations.tex:427-431`). The footnote and the reach's rule are the team's text that the rung builds; no `\revision` or `\note` box states the implementations' comparison of an alias or their reading of a type's reach (a grep of `Specification/` for 'scanned', 'export check', 'alias' and 'shadow').

## Points to report

- **Each test, failing on the base with its expected failure echoed, and passing after, on each path:** above, "The tests".
- **Each change as made, by file and member, and its words:** above, "What changed and why"; the new words are 'Type A is already declared.' (the existing words, now also for a static parameter, a where clause's type variable and a where alias), 'due to different where clauses' (`ExportChecker.scala:1090`) and 'The text of the type alias X cannot be read for the export check.' (`:551-552`).
- **The count's and the distance's tables after the change, the checker's timing and the second pass:** above, "The checker's time".
- **The drift check's places:** below.
- **Declarations of either library or a team test that a new refusal reaches (fork X31):** the reach's refusal meets one team test, `tests/XXXtypeParamShadowing.fss` (2008, `object O[\T\]` beside `trait T`, its run printing 'This program should be failed with a shadowing bug.'), whose expected failure is this refusal. Walk now refuses it at load, 'XXXtypeParamShadowing.fss:16:11: Type T is already declared.' (rc 255; the base ran it, rc 0). It stays green, since a plain run of it fails either way, its output holding 'failed', and it is not on step 7's list. Its case is R-1592's first, which `tests/TypeAliasDeclaredTwiceRefused` holds (`shaded[\Shade\]`), so it is not promoted, which would hold one case in two files (fork X18); its promotion or its merger into the family's home is a question of form (below, "For the curator"). No declaration of either library: the count stage (`FortressLibrary` and its apis, `#total 0`), `ant testOneLibrary` (the fourteen components compiled, 892 tests), the distance stage (`#total 0`), `ant testQuick` (the compiler's prelude compiled in its tracks), `ant testSystem` and the demos (walk over the library components that the tests and demos import). A scan of every `.fss` and `.fsi` of `Library/`, `ProjectFortress/LibraryBuiltin/`, the test folders and `demos/` for a declaration whose static parameter repeats a trait, object or alias of its file, an explicit import, or an enclosing trait's or object's parameter (a script that reads each declaration's header, `tmp/.../reach-scan.txt`) found five, each in a test: this one, the rung's own case, and three of `parser_tests/XXXarrayTest.fss` (`trait Array1[\T, ...\]` beside its `trait T`), which no `.test` file names and no suite runs. Fork X31 asks nothing of either library.
- **Open rows that cite a file edited beyond the section's rows, and why each stays (P-180; fork X3):** `ExportChecker.scala`: R-769, R-834, R-835, R-836, R-844, R-1264 and R-1348, each a gap of the function, method or member comparison or of the cover rule, which this rung's members (`equalTypes`' array cases, `equalTypeAliases`, the trait header's where clause) do not decide; `TypeDisambiguator.java`: R-781, the dropped `throws` clause and contract, another member; `BuildEnvironments.java`: R-551, R-597, R-598, R-665, R-754, R-755, R-1023, R-1214 and R-1406, walk's load checks of `comprises`, abstract methods, top-level initialisers, `override` and numeral types, none in `processWhereClauses`' alias arm (`ledger.py find --open --all --cites FILE` for each file).
- **Each sentence of the specification that the change makes false:** none (above).
- **A file of the rung that another rung of run 4 edits, which the section's "Overlaps by file" did not name:** `interpreter/evaluator/BuildEnvironments.java`, which D4 edits (its imports, `:24-38`, and a new check after `checkGenericFunctionalMethodMeets`, from `:1172`), where this rung edits `processWhereClauses` (`:1088-1097`, `:1120-1131`); no declaration is shared, the hunks stand 40 lines apart, and the gather applies D4 first. `compiler/TypeAliasExpander.java`, which the section's "Files." did not name either, no other rung edits.

## Decisions

1. **R-1590 by element types and extents in `equalTypes`, the section's step 2.** Ways not taken: normalising both sides to `Array1[\...\]` first (`compiler/typechecker/TypeNormalizer.java`), which compares a type the declaration does not write; R-1590 left to step 3's text comparison alone, which the section's order does not give. After step 3 the case is reached by no run of the rung ("What changed and why", step 2's array case); it stays, being the section's step and the comparison that NEW-A3-3's repair reaches. Way not taken: deleting it in step 3, against the section's step 2.
2. **R-1591 by the declaration's source, read by its span and scanned.** Ways not taken: printing the parsed declaration back (an unparser), which has lost the parenthesis, the comments' places and the names as written, the very things the footnote compares; the source text kept in the syntax tree at the parse, an edit of `astgen/Fortress.ast` and the parser for one check; a lexer's token stream, which the tree has not (its Rats! parser is scannerless). The declaration's end is found by scanning, since the span's last column is not exact (`Fortress.rats:145`, `createSpan`).
3. **The conversion's tables.** Operators by the parser's own table (`PrecedenceMap.canon`); the special tokens' shorthand by a list of `Symbol.rats`'s pairs, since the parser holds them only in its grammar (`parser/Symbol.rats:229`, `:236`, and the rest); a restricted word that names a character is not converted, as the parser converts none. Way not taken: converting every name of the ASCII appendix, which would call two declarations the same that the parser reads apart.
4. **A file that cannot be read stops the check with its own error.** Way not taken: falling back to the parsed comparison, a second comparison of two aliases, which the drift check names a finding.
5. **R-1592 where the type pass binds the names, `TypeDisambiguator.extend` and `extendWhereAliases`, against the environment around.** Ways not taken: in the environments `LocalStaticParamEnv` and `LocalTypeAliasEnv`, which hold no error list; in `ExprDisambiguator.scala`, G3's file, whose pass reads the value namespace; on-demand imports counted, which the import rule excludes (above).
6. **The refusal of an alias beside another type of its unit moved from the expander into the same pass** (`refuseAliasNamedTwice`), so that one phase decides a type's name in its reach. Way not taken: the expander's copy kept, a second place deciding it.
7. **The words 'Type A is already declared.'**, the existing refusal's. Way not taken: new words naming the reach, a second wording of one rule.
8. **R-1593 by keeping a trait's or object's own where aliases, expanded, for the checker's export check.** Ways not taken: comparing the where clauses in the expander, before it drops them, a second export comparison beside the checker's; a side table of the dropped aliases' text. Walk passes over a kept alias as over a size condition, its reading being by expansion where it is used.
9. **The where clause's constraints compared in order.** The footnote lets the order of the clauses, and of the types in the extends, excludes and comprises clauses, differ, and names no other order (`source-code.tex:394-399`). Way not taken: any order of the constraints, which the text does not give.
10. **A method's and an extends entry's where clause filed as rows, NEW-A3-1 and NEW-A3-2**, not compared, since each is another member than the section's (fork X3).
11. **The second pass changes nothing** (above, the profile). Way not taken: the scan reading each file once per check, a memo for under 1 s of 231.
12. **The tests' homes.** R-1590, R-1591: the export alias family's walk program, which step 7 also compiles under the one library; R-1592: the reach's refusal program; R-1593: a compiled refusal test, since walk compares no member of an api (R-841), in the export family's form (`XXXExportValueParameterNames.test`). The family's revival test `ExportTypeAliasDiffers` takes `X` and `E` for its aliases' static parameters, since its api now imports a trait `T`.

## Defects and their homes

- R-1590, R-1591, R-1592, R-1593: home 1, the rung repairs each; their tests are `tests/ExportTypeAliasDiffers` (R-1590, R-1591), `tests/TypeAliasDeclaredTwiceRefused` (R-1592) and `compiler_tests/XXXExportTraitWhereClause` (R-1593).
- NEW-A3-1, a method's where clause not compared by the compiled export check; NEW-A3-2, an extends entry's where clause not compared: the text settles each (the same header), so home 2 by `tests-writing.md`; by fork X18's departure, a case that a defect still breaks waits for the rung that fixes it, its row carrying its probe, so each is a row with reproducer `none` and its probe in the notes, no `XXX` file beside the family's home.
- NEW-A3-3, a component's untyped parameter beside an array-typed one refused though the api types it (probe `ArrParam`, base and head): the text settles it (`basic/components/type-inference.tex`, "Type Inference for Components": each construct of an exported declaration is expanded to include the api's types), so home 2, by fork X18 a row with its probe, as the two above.
- The team's `tests/XXXtypeParamShadowing.fss`: its defect, R-1592's first case, is repaired (home 1, by `tests/TypeAliasDeclaredTwiceRefused`); the file stays, green, a question of form.
- The second place that decides a type's name in its reach, `ExprDisambiguator.checkForShadowingType` beside `TypeDisambiguator.refuseAliasNamedTwice`: a settled fix for the batch after (below); no run shows a wrong outcome, the two answering alike.

## The drift check's places

The rung adds or widens three decision sites of the kind "the declaration that a read runs" in the front end (a name's binding):

1. **An exported alias's comparison, `ExportChecker.equalTypeAliases` with `ScannedText`** (`scala_src/typechecker/ExportChecker.scala:517-678`). Searched: every caller of `equalTypeAliases` (`checkTypeAliases`, `:448`; `equalWhereConstraints`, `:1137`) and every comparison of two `TypeAlias` nodes (`grep -rn "TypeAlias" ProjectFortress/src --include=*.java --include=*.scala | grep -i "equal\|same\|compare"`): one comparison. Its conversion restates `Symbol.rats`'s shorthand pairs in one list (`:536-542`), the grammar holding them in no table that code can read; a change of the grammar's pairs is not seen by the list, a place the skeptic weighs.
2. **A type declaration's name in its reach, `TypeDisambiguator.refuseDeclaredInReach` and `refuseAliasNamedTwice`** (`compiler/disambiguator/TypeDisambiguator.java:92-129`). Searched: 'is already declared' over `ProjectFortress/src`: `ExprDisambiguator.scala:861-863` (`checkForShadowingType`, two traits or objects of one name in a unit) decides part of the same thing; its move into `refuseAliasNamedTwice`, made `refuseTypeNamedTwice`, edits `ExprDisambiguator.scala`, G3's file in run 4, so it is reported for the batch after, not taken. `ExprDisambiguator.extractStaticExprVars` (`:889`) also reads a static parameter's name, in the value namespace, a different namespace. No scope of the disambiguator now hides a type declaration: `LocalStaticParamEnv` and `LocalTypeAliasEnv` are entered only through the two refusing methods (`grep -n "new LocalStaticParamEnv\|new LocalTypeAliasEnv" ProjectFortress/src -r`: `TypeDisambiguator.java:78`, `:147`).
3. **A trait's or object's where clause in the export check, `equalOptWhereClauses`** (`ExportChecker.scala:1108-1150`). Searched: the other where-clause readers of the file, `equalFnHeaders` (`:964`) and `equalTraitTypeWheres` (`:1158`), which compare none (NEW-A3-1, NEW-A3-2).

## For FACTS

- **An exported type alias is compared with the component's by its scanned text, on both paths.** `ExportChecker.equalTypeAliases` with `ScannedText` (`scala_src/typechecker/ExportChecker.scala:517-678`), called from `TypeAliasExpander` before the checker: each declaration's source from its span's first column, scanned after ASCII conversion, operators by the parser's `PrecedenceMap`, whitespace and comments kept only as whether they break the line. So `type P = ZZ32` does not satisfy `type P = (ZZ32)`; one text `type X = T` satisfies whatever `T` denotes on each side; `ZZ32 -> ZZ32` satisfies `ZZ32 → ZZ32`; an alias of an array type declared the same is satisfied. Limits: a restricted word that names a character is not converted; a declaration whose file cannot be read stops the check, 'The text of the type alias X cannot be read for the export check.'. The choice a later worker would get wrong: comparing the parsed declarations, which have lost the parenthesis and resolved the names. Test: `tests/ExportTypeAliasDiffers`. Detail: this report, "What changed and why", items 3 and 2.
- **A static parameter, a where clause's type variable or a where alias named as a type of its reach is refused on both paths, 'Type A is already declared.'.** `TypeDisambiguator.refuseDeclaredInReach` (`compiler/disambiguator/TypeDisambiguator.java:92`): the reach holds the unit's types, its explicitly imported types and the static parameters and where aliases around; on-demand imports do not count. Limits: two static parameters of one list are not compared with each other (R-852); two traits or objects of one name are refused by `ExprDisambiguator.checkForShadowingType`, a second place. Test: `tests/TypeAliasDeclaredTwiceRefused`. Detail: "What changed and why", item 4.
- **The compiled export check compares an exported trait's or object's own where clause, an alias of it by its scanned text.** `equalTraitTypeHeaders` with `equalOptWhereClauses` (`ExportChecker.scala:1075-1150`); the expander keeps such an alias, expanded, at its place (`TypeAliasExpander.headerWhereClause`). Limits: a method's and an extends entry's where clause are not compared (NEW-A3-1, NEW-A3-2); walk compares no header (R-841). Test: `compiler_tests/XXXExportTraitWhereClause`. Detail: "What changed and why", item 5.

## For the curator

No fork and no ask: the specification settles each row (above, "What the specification settles"), with fork X21's reading. The items left open, each after the test of "Points to report":

- **Settled fix (the batch after): one place for a type declaration's name in its reach.** `ExprDisambiguator.checkForShadowingType` (`scala_src/disambiguator/ExprDisambiguator.scala:861-863`) refuses two traits or objects of one name in a unit, beside `TypeDisambiguator.refuseAliasNamedTwice` (`compiler/disambiguator/TypeDisambiguator.java:106`), with the same words; the first moves into the second. Settled by the drift check's rule; `ExprDisambiguator.scala` is G3's file in run 4.
- **Settled fix (the checker's line): NEW-A3-1 and NEW-A3-2**, a method's and an extends entry's where clause compared by `equalOptWhereClauses` (`ExportChecker.scala:964`, `:1158`). Settled by `source-code.tex:393-399`.
- **Settled fix (the checker's line): NEW-A3-3**, `ApiTypeExtractor.sameParamTypes` comparing the api's and the component's declarations both as written (`scala_src/typechecker/ApiTypeExtractor.scala:207-219`). Settled by `basic/components/type-inference.tex`, "Type Inference for Components".
- **Form: the team's `tests/XXXtypeParamShadowing.fss`** (`:15-16`), whose defect the rung repairs and which stays green: its promotion holds R-1592's first case in a second file beside `tests/TypeAliasDeclaredTwiceRefused.fss:12`; its merger there removes the team's file. The coordinator's.
- **Form: a file shared with D4 that the section's "Overlaps by file." did not name**, `interpreter/evaluator/BuildEnvironments.java` (this rung `:1088-1097`, `:1120-1131`; D4 its imports and a new check from `:1172`), at declarations of their own, and `compiler/TypeAliasExpander.java`, which the section's "Files." did not name.

## Commands

- The profile of the count stage: `_JAVA_OPTIONS="-XX:StartFlightRecording=filename=$PWD/tmp/.../prof/change-%p.jfr,settings=profile" explorations/coordinator/tools/checker-count/run.sh <out> <scratch>` (the `%p` keeps the scratch `javac`'s recording apart from the checker's), then `jfr view --width 200 hot-methods <file>` for the hottest methods and `jfr print --events jdk.ExecutionSample --stack-depth 200 <file>` with a script counting the samples that hold a frame of a class, for a member's inclusive share.

## Rules for the skills

- A session's stop kills a run's `ant` suite mid-way and leaves its log with no `EXIT=` line; the run is redone whole, as `session.md`, "After an interrupt or a stop of the process", says (the first launch's `testQuick`, cut at 01:07 UTC).
