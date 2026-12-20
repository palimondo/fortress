# Rung A2 of climb batch 42c: an exported alias compared by its text, a where clause's alias bound and expanded, the checker's alias arm deleted

- problem: R-1536 and R-1537, the two rows that run 1's rung A left (`explorations/fortress-gap-ledger.md:326`, `:327`), and the checker's alias arm that the expansion leaves unreached (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala:714` at the base)
- spec: `Specification/basic/components/source-code.tex:324` ("satisfied only by declarations that are the same", its footnote at `:325`), `Specification/basic/declarations.tex:237` (type aliases in where clauses), `Specification/basic/types-vals-vars.tex:732` (every use expanded before type checking)
- precedent: the scope of a trait's where-clause type variables in the disambiguator, `ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TypeDisambiguator.java:101`, and its environment for local names, `ProjectFortress/src/com/sun/fortress/compiler/disambiguator/LocalStaticParamEnv.java:25`; the export check's comparison of declarations as written, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:543`
- deviation: names in the compared declarations are compared as the disambiguator resolved them, with their api, as the export check compares every declaration, not as the bare scanned text: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:512`
- deviation: a where clause's alias is not in scope in its trait's or object's static parameters, extends clause or excludes clause, where the clause's type variables are not either; the text gives no scope: `ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TypeDisambiguator.java:114`, `:149`
- deviation: the checker's well-formedness check of an api's alias, kept as written, reads it through the expander: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala:276`
- historical: `ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TypeDisambiguator.java:85`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:440`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala:276`, `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala:713` (each `git cat-file -e a874948ac:FILE`)

One launch of this role worked the rung: the worktree did not exist at the start, and it was seeded from the base build (`seed-worktree.sh`, exit 0, no warning).

## What changed and why

Four commits on `wip/rung-front-alias-text-and-where`, each a step of the section, in its order:

1. **559f07055a, the tests first.** `ProjectFortress/tests/ExportTypeAliasDiffers.fss`, its `.test` and its api `ProjectFortress/test_library/ExportTypeAliasDiffers.fsi` gain R-1536's case: the api declares `type Spelled = ZZ32`, the component `type Inner = ZZ32` and `type Spelled = Inner`, one type and two texts; the key now asks the refusal to list `type Spelled = ZZ32` after `Idx` and `Holder`. `ProjectFortress/tests/TypeAliasExpansion.fss` gains R-1537's cases: an alias of a function's where clause at its parameter, its return and a local (`same`), of an object's where clause at a value parameter and of its method's naming the object's (`Keeper`, `get`), and of a trait's where clause at an abstract method's return (`Labelled`, with `Named` below it). Both programs are on the gate's step 7 list under the one library, so each case holds on both paths.
2. **69aafc4efa, R-1536.** `TypeAliasExpander.forTypeAlias` (`compiler/TypeAliasExpander.java:112`) keeps an alias declaration as written: it still expands the aliases that the declaration names, for the errors that the expansion finds (a recursive alias), and drops the result. So an api's alias declarations stay as written in its index, and `expand(Component)` (`:287`) passes the component's and the api's declarations, as written, to `ExportChecker.checkTypeAliases`, whose one comparison, `equalTypeAliases` (`scala_src/typechecker/ExportChecker.scala:512`), compares the name, the static parameters and the type, as written. The probe's `expandedIn` is deleted. An api's alias as written can name another alias, and the checker's well-formedness check met that name as 'Unbound type: TypeAliasApi.Figure' (below, "The reach of TypeWellFormedChecker"); its alias case now checks the declaration that `TypeAliasExpander.expanded` (`:126`) gives, the same visitor's expansion (`scala_src/typechecker/TypeWellFormedChecker.scala:276`). The comments of `checkTypeAliases` and `equalTypeAliases` now say that the comparison is by the text.
3. **cb15a734f2, R-1537.** The disambiguator binds each alias of a declaration's where clause in that declaration through a new environment, `compiler/disambiguator/LocalTypeAliasEnv.java`, in which an unqualified name of the alias names it as a type constructor, as a top-level alias is one in its unit (`TypeDisambiguator.extendWhereAliases`, `TypeDisambiguator.java:85`): in a function or method, the whole declaration (`:186`); in a trait, all but its static parameters and its extends and excludes clauses, where the clause's type variables are already in scope (`:114`); in an object, the same but for the excludes clause that it has not (`:149`). The expander keeps the same scopes (`TypeAliasExpander.java:149`, `:165`, `:184`), looks an unqualified name up in them first (`alias`, `:49`), expands each alias there, and drops it from its clause, a clause left empty going (`recurOnOptionOfWhereClause`, `:217`), so that walk, which stops at any where constraint but an extends one, and the checker never meet one.
4. **b800a0070b, the alias arm.** `TypeAnalyzer.normalize`'s `walkTraitTypeInner` expanded a trait type that names an alias (`scala_src/types/TypeAnalyzer.scala:714-721` at the base). No program reaches it (below, "The alias arm"), so the arm and its import go; `walkTraitTypeInner` keeps its one line, `super.walk(t)` (`:713`).

Lines: 294 added and 42 removed over 10 files (`git diff --numstat` from the base): the expander 142 and 17, the new environment 84, the disambiguator 28 and 6, `ExportChecker.scala` 4 and 3, `TypeWellFormedChecker.scala` 6 and 1, `TypeAnalyzer.scala` 3 and 11, the tests 27 and 4.

## The tests: failing on the base, passing after

Under walk, through the harness, on the base's code, before the first build of an edit (the worktree seeded from the base build, the test files edited, no source edited):

    echo "Expected failure: under walk on the base's code, ExportTypeAliasDiffers is refused at load listing type Idx and type Holder but not type Spelled (the base compares the aliases after expansion, Inner being ZZ32), so its key load_exception_matches ...type Spelled = ZZ32... is unmet: red; TypeAliasExpansion is refused at load, 'U is undefined.' (and K, G, L likewise): red. Tests run: 2, Failures: 2"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-front-alias-text-and-where/h-base ProjectFortress/tests/ExportTypeAliasDiffers.fss ProjectFortress/tests/ExportTypeAliasDiffers.test ProjectFortress/tests/TypeAliasExpansion.fss
    tmp/rung-front-alias-text-and-where/h-base/tests/TypeAliasExpansion.fss:76:18:
        U is undefined.
     Refused at load, but did not satisfy load_exception_matches; expected
    (?s).*type Idx = ZZ32.*type Holder.*type Spelled = ZZ32.*
    Tests run: 2,  Failures: 2,  Errors: 0

Compiled with the one library on the base's code, through step 7's driver, which judges a program of `tests/` by its own keys:

    echo "Expected failure: compiled with the one library on the base's code, step 7's judge reads ExportTypeAliasDiffers's compile refusal, which lists type Idx and type Holder but not type Spelled, against its key ...type Spelled = ZZ32...: FAIL; TypeAliasExpansion's compile stops, 'U is undefined.': FAIL. LISTED 2 PASS 0 FAIL 2"
    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-front-alias-text-and-where/base-list.tsv - tmp/rung-front-alias-text-and-where/s7base tmp/rung-front-alias-text-and-where/s7base-out
    LISTED	2	PASS 0	FAIL 2	LEAVES 0	GONE 0
    FAIL	one	tests/ExportTypeAliasDiffers.fss	refused at compile, not as its .test names: load_exception_matches=(?s).*type Idx = ZZ32.*type Holder.*type Spelled = ZZ32.*
    FAIL	one	tests/TypeAliasExpansion.fss	compile exit 255: File TypeAliasExpansion.fss has 7 errors.

The step-by-step passes: after step 2, `harness-one.sh` over the export and alias family, 'Tests run: 11,  Failures: 1', the one failure `TypeAliasExpansion`'s 'U is undefined.' as expected before step 3, and `run.sh` over the five export and api-alias programs, 'LISTED 5 PASS 5 FAIL 0', the refusal listing '(type Spelled = ZZ32 at ProjectFortress/test_library/ExportTypeAliasDiffers.fsi:7:1-20, due to a different declaration of the type alias)'; after step 3, `TypeAliasExpansion` under walk 'OK (1 test)' and the family of eleven compiled 'LISTED 11 PASS 11 FAIL 0'.

The last runs, on the final code: b800a0070b's, built before that commit was made, so the harness's header names the tree cb15a734f2 with the arm's deletion uncommitted in it (03:16 UTC); nothing of the code changed after:

    echo "Expected: on the final code under walk, the alias family and the team's whereTest green: OK (12 tests)"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-front-alias-text-and-where/h-final <the eleven alias programs of tests/ with their .test files> ProjectFortress/tests/whereTest.fss
    OK (12 tests)

    echo "Expected: on the final code, the alias family compiled on the one library: LISTED 11 PASS 11 FAIL 0"
    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-front-alias-text-and-where/list-1537.tsv - tmp/rung-front-alias-text-and-where/s7-final tmp/rung-front-alias-text-and-where/s7-final-out
    LISTED	11	PASS 11	FAIL 0	LEAVES 0	GONE 0

The eleven are the family's programs on step 7's list: `AliasedGetterTest`, `DoubleStruckNumberAliases`, `ExportTypeAliasDiffers`, `ExportTypeAliasMissing`, `TypeAliasApiDeclaredTwiceRefused`, `TypeAliasDeclaredTwiceRefused`, `TypeAliasExpansion`, `TypeAliasImported`, `TypeAliasNotTraitRefused`, `TypeAliasOverloadRefused`, `TypeAliasRecursiveRefused`. `whereTest` is the team's program whose trait's where clause declares `type IntList = List[\ZZ64\]` among other constraints (`ProjectFortress/tests/whereTest.fss:19`); it runs under walk as before. No new test was written for the arm: no program can observe its deletion (below).

## The reach of TypeWellFormedChecker (the brief names it; "Files")

The text comparison needs an api's alias declarations as written, so the api keeps them so, and the checker's well-formedness check walks an api's alias (`TypeWellFormedChecker.scala:272` at the base, the team's case). With step 2's expander change alone, compiled into a scratch folder ahead of the build, the api `TypeAliasApi`'s `type Figures = (Figure, Figure)` stopped the compile:

    java ... -cp "$Q/classes:$CP" com.sun.fortress.Shell compile tests/TypeAliasImported.fss
    .../ProjectFortress/test_library/TypeAliasApi.fsi:13:17-21:
        Unbound type: TypeAliasApi.Figure
    File TypeAliasImported.fss has 2 errors.

So the comparison reaches `TypeWellFormedChecker.scala`, which the section allows where it does: its alias case checks the declaration with the aliases it names expanded, through the expander (`TypeAliasExpander.expanded`), so no alias reaches the checker's types from there. `tests/TypeAliasImported` compiled is the gated check of it (step 7, 'PASS' above).

## The alias arm

The program first: each route by which a type that names an alias could reach the checker's normalisation was written as a program and compiled with a copy of `TypeAnalyzer.scala` whose arm printed `@@ALIAS-ARM` on each visit, compiled into a scratch folder ahead of the build (an instrumented copy, never in the tree), with the one library: the seven alias programs of `tests/` above that compile, `one_library_tests/ExportTypeAliasSame.fss`, an api whose aliases name aliases at a static parameter's bound, at a static argument, in a tuple and in an arrow, `type Boxed[\T extends Sh\] = Box[\T\]`, `type SqBox = Box[\Sq2\]`, `type Pair = (Sh, Sq2)`, `type Op = Sh -> Sq2`, with functions declared through them, its component and an importer that names them (a scratch probe; walk runs it, 'AliasArmUse PASS'), and the where-clause probes (an alias with static parameters of its own, two aliases naming each other beside an extends constraint, an alias that shadows a top-level trait of its name); then the interpreter's library through the checker as the count stage runs it, `WorldFlip -stop check Library/FortressLibrary.fss`, which checked every api and the component (31 `@@PROBE` lines, the last 'checkComponent FortressLibrary', rc 0), the one library's eight double-struck aliases among them:

    tmp/rung-front-alias-text-and-where/arm/run-arm.sh /home/user/fortress-front-alias-text-and-where
    library: @@PROBE checkComponent FortressLibrary
    library: ### rc=0
    ARM-REACHED 0

and over the corrected api probe and the shadow probe, 'ARM-REACHED 0'. Every type that reaches the checker comes from a component or an api after the expander, which leaves no alias in a component, and in an api only in its alias declarations, which the checker reads through the expander since step 2. So no program can reach the arm, and none can observe its deletion; the arm is deleted. A type that named an alias there would now be read as a trait and refused, not expanded.

## Where the fix belongs, and the precedent

The expansion and the comparison are the expander's (`compiler/TypeAliasExpander.java`), which both paths run in the pre-type-checking desugaring, and the name binding is the disambiguator's (`explorations/coordinator/map/modules-and-phases.md`, B.4 and B.5): a where-clause alias is a type name, which only `TypeDisambiguator` binds, through a `TypeNameEnv`. The disambiguator's precedent for a local name is `LocalStaticParamEnv`, one environment class for one kind of local scope beside `LocalVarEnv` and `LocalFnEnv`; the new class follows it, its grammar look-ups as that class answers them. The scope follows the one that the disambiguator gives a trait's where-clause type variables (`TypeDisambiguator.java:101-114`): the type alias of a where clause is a type declaration of that clause, and the revision `revival-where` keeps a where-clause variable out of an extends clause (`Specification/basic/traits.tex:182`), which an alias of such a variable would otherwise bring in. The expander follows the disambiguator's resolution as its `alias` already follows `TopLevelEnv.typeConsIndex` for a top-level alias. The comparison's precedent is the export check itself, which compares a trait's header as written by `equalTypes`; the alias comparison now does the same. No earlier change repaired the same defect, so there are no other sites of a precedent to count: the alias comparison is rung A's, and no where-clause alias was bound before.

The ways the tree offers, for the comparison: (a) the api's declarations kept as written in the api, the checker reading them through the expander, taken; (b) the api's declarations kept expanded and their written form kept beside them, which the syntax tree and the index have no place for; (c) the source text read back by span and scanned again, which no phase does. For the checker's reading of an api's alias as written: (a) through the expander, taken; (b) the alias case of the well-formedness check dropped, which would leave an unused api alias unchecked where it is checked today; (c) the arm kept and reached, which the section's step 4 rules out. For the where-clause alias: (a) a scope in the disambiguator and the same scope in the expander, taken; (b) the disambiguator expanding the alias where it binds it, a second expansion; (c) each use renamed to a generated name that the expander finds unit-wide, which would print generated names in the messages.

## What the specification settles

- An exported type alias is satisfied only by a declaration that is the same, compared after ASCII conversion and scanning (`source-code.tex:324-329`): the text, not the type that it stands for. Built (fork X21).
- A type alias may be declared in the where clause of a trait, object, top-level function or method declaration (`declarations.tex:237`; `trait-parameters.tex`, "Where Clauses", "a type alias (described in \secref{type-alias})"). Its scope is not stated; the text says that a where clause may include mutually recursive constraints, and that an alias may not be recursive, which the expander refuses for a where alias as for a top-level one (a probe below).
- Every use of an alias is expanded before type checking (`types-vals-vars.tex:732`): so the checker needs no alias arm.

## Programs run old against new

Under walk, the new code (`bin/fortress`) and the old (`old-fortress.sh` on `/home/user/fortress-base42c`), each once, under `timeout -k 5 120`:

- `CondWhereAlias.fss`, an alias in an extends entry's where clause, unused: both 'CondWhereAlias accepted', rc 0. The expander now drops such an alias; it was never bound, and the old code never met it either.
- `ArrayAlias.fss` with `ArrayAliasApi.fsi`, `type V3 = RR64[3]` in both: both refuse it, 'Unmatched declarations: {(type V3 = ArrayType at ...', rc 255 (row NEW-A2-1, below).

New code only, the base's answer being 'U is undefined.' for every where alias (R-1537's notes): `WhereRec.fss`, `where { type U = Wrap[\U\] }`, 'Recursive type alias: U', rc 255; `WhereExtends.fss`, a trait's where alias in its own extends clause, `trait Keeps[\T\] extends { Holds[\H\] } where { type H = T } end`, 'H is undefined.' at the extends clause, rc 255 (decision 3); `WhereShadow.fss`, a trait's where alias `L` beside a top-level trait `L` that the extends clause names, `trait Labelled[\T\] extends { L } where { type L = T }`, 'WhereShadow PASS'; `WhereMore2.fss`, `where { type Two[\X\] = (X, X), type P = Two[\T\], T extends Shape }`, 'WhereMore2 PASS'. A local function's where alias in a generic local function stops under walk, 'Missing type T', as the same function without the alias does (R-1020).

## The stages and the checker's time (P-148)

Machine: nproc 4, Intel(R) Xeon(R) Processor @ 2.10GHz, cpu family 6, model 207, cpu MHz 2100.000, booted 2026-12-19 23:45:30, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1`; other agents ran beside these runs (load 4.27 at the base's start, 3.64 at the change's).

1. The change, correct with its tests: commit b800a0070b.
2. The count stage, `time explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`, once from the base build (`/home/user/fortress-base42c`, 47ec9dd496) and once on b800a0070b, one after the other:
   - base: 'real 1m46.215s';
   - change: 'real 1m55.509s'.
   The two tables are equal (`diff` prints nothing): `#total 0`, `#locations 0`, `#crash none`, `#shadow matches the tracked StaticChecker`; and equal to the last landed gate's, `explorations/compile-ladder/climb-batch-42b/gate/checker-count.txt` (`diff` prints nothing). The two `run.txt` files, 34 lines each, are equal once each run's tree and scratch paths are replaced by one word (`diff` prints nothing). No slowdown of several times.
3. The second pass: a JFR profile (`-XX:StartFlightRecording=settings=profile`) of the change's count-stage checker, from fresh caches, 7,602 execution samples. The changed code is in few of them, counted over each sample's whole stack: the expander in 3 (0.04 %), `TypeDisambiguator` in 7 (0.09 %), the whole well-formedness check, `TypeWellFormedChecker`, in 48 (0.63 %), and `normalize`'s `walkTraitTypeInner`, now `super.walk` alone, in 117 (1.54 %). The top frames by self time: `Walker.walkCases7$` 8.7 %, `Walker.walkCases5` 4.1 %, `walkCases4` 3.6 %, `List.prependedAll` 3.2 %, `ASTGenHelper$.scalaify` 3.1 %, `walkCases3` 3.0 %, `walkCases2` 3.0 %, `BoxesRunTime.equals2` 2.9 %. The profile shows no gain in the new code, so the pass changed nothing: no `pass` run, no memo, and `change`'s results stand for it.
4. The distance stage, `explorations/coordinator/tools/distance/run.sh` on b800a0070b: `#total 0`, every `#kind` 0, `#crash none`, `#shadow every shadow edit matched the tracked sources`; `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42b/gate/distance.txt <it>` prints 'DISTANCE SAME   0'. No site moved: `dist-post/errors.tsv` holds its header line alone.

Both stages ran on b800a0070b, the final code; only record files followed them.

## The whole suites

The change is in the checker's Scala and in the disambiguator and the expander, phases that both paths share, so the three commands, one at a time, on b800a0070b:

- `ant testQuick`: 'BUILD SUCCESSFUL', 'Total time: 11 minutes 53 seconds'; the compiler track 'Tests run: 1688, Failures: 0, Errors: 0', the library track 'Tests run: 69, Failures: 0, Errors: 0', the othercompiler track 'Tests run: 105, Failures: 0, Errors: 0'.
- `ant testOneLibrary`: 'BUILD SUCCESSFUL', 'Total time: 15 minutes 48 seconds'; the onelibrary track 'Tests run: 892, Failures: 0, Errors: 0'.
- `ant testSystem`: 'BUILD SUCCESSFUL', 'Total time: 10 minutes 34 seconds'; the four shards 'Tests run: 272', '275', '268' and '274', 1,089 in all, each 'Failures: 0, Errors: 0'.
- The demo driver (`tests-running.md`, "Outside the gate": the change edits phases that both paths run), `bash tmp/run-demos.sh tmp/demos` beside `testSystem`: 'demos: 52 run, 52 reached their end', `EXIT=0`.

Each ran on b800a0070b, built; no code changed after it.

## The interpreter's suite on the compiled path (the brief's step 10)

Of the programs of `ProjectFortress/tests/` that step 7's list does not hold, one can pass by this change: `whereTest.fss`, the team's program whose trait's where clause declares an alias, which stopped compiled at the disambiguation under the prelude and at the type check under the one library (`explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv`). The list `tmp/rung-front-alias-text-and-where/suite-list.tsv` holds it twice, once under each library:

    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-front-alias-text-and-where/suite-list.tsv - tmp/rung-front-alias-text-and-where/suite tmp/rung-front-alias-text-and-where/suite-out
    LISTED	2	PASS 0	FAIL 2	LEAVES 0	GONE 0
    FAIL	prelude	tests/whereTest.fss	compile exit 255: File whereTest.fss has 12 errors.
    FAIL	one	tests/whereTest.fss	compile exit 1: Exception in thread "main" java.lang.Error: non-type where clause bindings: Not yet implemented

Under the prelude it imports the walk library's `List`, 'ImmutableArray is undefined.' and the like; under the one library it now reaches the checker past its alias and stops at its `where [ool b', nat n\]` (R-1282). So no program joins the list, and the list is not edited. The two family programs that the rung edits are on it already, under the one library, and pass (above).

## Sentences of the specification made false

Each says that the where-clause alias is not built; none is in the passage that the section cites, and Q2 alone edits the specification, so the gather corrects them:

- `Specification/basic/types-vals-vars.tex:18`: "\note{Dimensions and units, type aliases in \KWD{where} clauses, and some types in \secref{types-libraries} are not yet supported.}" After: "Dimensions and units, and some types in \secref{types-libraries} are not yet supported."
- `Specification/basic/declarations.tex:17-20`: "Qualified names, dimensions and units, tests and properties, where clauses, keyword and varargs parameters, and type aliases in \KWD{where} clauses are not yet supported." After: the list without "and type aliases in \KWD{where} clauses", its last item joined by "and".
- `Specification/fortress/preamble.tex:106`: "\item type aliases in \KWD{where} clauses", in the list of what the implementation lacks. After: the item removed.
- `Specification/appendices/changes.tex:6807-6808`, in the Effect of that list's entry: "A type alias declared in a \KWD{where} clause is undefined in both implementations (row~1537)." After: removed, or "A type alias declared in a \KWD{where} clause is in scope in its declaration but for a trait's or object's static parameters and extends and excludes clauses." This is the one line that `grep -rn '~1536\|~1537' Specification --include=*.tex` prints; it is made false.

`source-code.tex:324-329`, the export rule, was departed from (R-1536) and is now built; no sentence names R-1536.

## Points to report

- **Each test, failing on the base and passing after, on each path**: above, "The tests": walk 'Tests run: 2,  Failures: 2' then 'OK (12 tests)'; compiled 'LISTED 2 PASS 0 FAIL 2' then 'LISTED 11 PASS 11 FAIL 0'.
- **Each change as made, by file and member, and its words**: above, "What changed and why". No message is new or changed: the refusals are the export check's, the disambiguator's 'U is undefined.' where a name is out of scope and the expander's 'Recursive type alias: U'.
- **The alias arm**: the program and the instrumented runs above, 'ARM-REACHED 0'; the arm deleted (b800a0070b).
- **The count's and the distance's tables after the change, the checker's timing**: above, "The stages and the checker's time": both tables equal to the gate's; base 'real 1m46.215s', change 'real 1m55.509s'; tables and `run.txt` files equal; the second pass changed nothing.
- **The drift check's places**: below, "The drift check".
- **Each declaration of either library or team test that the text comparison refuses**: none. The one library's eight aliases (`Library/FortressLibrary.fsi:810-817` against `Library/FortressLibrary.fss:1335-1342`) pass the comparison as written (the count stage reaches the component, `#total 0`; `tests/DoubleStruckNumberAliases` compiled under the one library, PASS); the compiler's prelude declares no alias; of the team's tests, `ProjectFortress/tests/whereTest.fss:19` declares an alias in a where clause, not exported, and it runs (above), and `ProjectFortress/parser_tests/DeclTest.fss:15` a top-level one in a component that exports only `Executable`, which no `.test` file names, so the comparison meets neither. Fork X29 had nothing to do.
- **Each open row that cites a file I edited, beyond the section's, and why it stays** (`ledger.py find --open --all --cites FILE`): `TypeAliasExpander.java`: R-1536 and R-1537 only, which close. `TypeDisambiguator.java`: R-781 (contracts and throws clauses dropped), another clause. `ExportChecker.scala`: R-769, R-834, R-835, R-836, R-844, R-1264, R-1348, each on functions, methods, objects or traits, which the alias comparison does not touch (R-834 and R-1348 `CONTESTED`). `TypeWellFormedChecker.scala`: R-776 (a nested call's ill-formed result), R-1010 (a variable bound to a generic reference), other checks. `TypeAnalyzer.scala`: R-406, R-682, R-712, R-751, R-752, R-756, R-767, R-803, R-850, R-1013, R-1346, R-1480, on exclusion, inference, `where`-clause variables and the solver, none on an alias. The tests and the api: none.
- **Each sentence of the specification made false**: above, four, with their words after.

## The drift check

The decision sites that the diff adds or widens, and the search for each thing that they decide:

- **The expansion of an alias**: one visitor, `TypeAliasExpander` (`forTraitType`, `:71`, with `instance`, `:99`, the one instantiation of an alias at its static arguments). The diff adds two entries into it: `expanded` (`:126`), the same visitor's expansion of an api's alias declaration, which `TypeWellFormedChecker.scala:276` calls, and the where-clause scopes (`:149`, `:165`, `:184`), which feed `alias` (`:49`). With the arm deleted, `grep -rn 'TypeAliasIndex\|getTypeDef' ProjectFortress/src/com/sun/fortress` (less the generated nodes and the parser) prints the expander, the index builder's entry (`IndexBuilder.scala:188`), the two pre-expansion readers of the disambiguator that call `TypeAliasExpander.instance` (`STypesUtil.scala:2200`, `:2317`), the new environment's index of a where alias (`LocalTypeAliasEnv.java:32`), the disambiguator's binding of an alias's static parameters (`TypeDisambiguator.java:178`), and the comparison (`ExportChecker.scala:506`, `:516`): no second expansion. Walk binds nothing of an alias (`interpreter/evaluator/BuildEnvironments.java:1192`, `EvalVarsEnvironment.java:109`).
- **The comparison of two aliases**: one, `ExportChecker.equalTypeAliases` (`:512`), called once, from `checkTypeAliases` (`:444`), which the expander calls once per exported api (`TypeAliasExpander.java:302`). No other code compares two `TypeAlias` declarations (the grep above).
- **The scope of a where-clause alias**: decided by the disambiguator (`TypeDisambiguator.java:85`, `:114`, `:149`, `:186`) and kept by the expander in the same three declarations (`TypeAliasExpander.java:149-213`). The two must agree, as the expander's `alias` and `TopLevelEnv.typeConsIndex` already agree for a top-level alias; a probe with a where alias that shadows a top-level trait named in the extends clause checks that they do ('WhereShadow PASS', compiled 'ARM-REACHED 0' and rc 0). The ways not taken that would decide it once are in "Where the fix belongs".
- None of the five kinds of `references/batch.md` other than these: no representation, mangled name, dispatch arm, class-loader rewrite or native binding is touched (`git diff --name-only` names no file of `codegen/`, `runtimeSystem/` or `nativeHelpers/`).

## Decisions

1. **The api's alias declarations stay as written, and the checker reads them through the expander** (step 2). Ways not taken: the written form kept beside an expanded one, for which neither the syntax tree nor the index has a place; the source text read back by span; the checker's alias case dropped, which narrows what the checker refuses (an unused api alias whose type breaks a bound); the arm kept, which step 4 rules out. Evidence: the 'Unbound type' run above; fork X21, "which needs an api's alias declarations kept unexpanded and reaches `TypeWellFormedChecker.scala`".
2. **"By their text" is read as the declarations as written, compared by the export check's own `equalTypes`, names as the disambiguator resolved them.** A name that the api and the component write alike but that resolves to two types, through two different imports, is refused here where a bare scan of the text would accept it, and a written qualified name, which the implementation does not build (`Specification/fortress/preamble.tex`, "qualified names"), cannot differ. No decision of the curator covers it; the reading follows the export check's comparison of every other declaration, which compares names with their api (`ExportChecker.scala`, `equalIds`). Way not taken: a comparison of the scanned text, which no phase keeps.
3. **A where clause's alias is in scope in its declaration but for a trait's or object's static parameters, extends clause and excludes clause.** Ways not taken: the whole declaration, extends clause included, which lets an alias of a where-clause variable bring the variable into an extends clause, which the revision `revival-where` forbids (`traits.tex:182`), and which would need a check of its own. No decision of the curator covers the alias; the reading follows the tree's scope of a trait's where-clause type variables (`TypeDisambiguator.java:101-104`), which names that revision.
4. **One new environment class**, `LocalTypeAliasEnv`, not a nested class of `TypeDisambiguator`: the package holds one class per kind of local scope (`LocalStaticParamEnv`, `LocalVarEnv`, `LocalFnEnv`, `LocalGetterSetterEnv`). Its grammar look-ups answer as `LocalStaticParamEnv`'s do.
5. **A where clause's alias is dropped from every where clause, an extends entry's too**, once the uses in its scope are expanded, and a clause left with nothing goes: walk calls `bug` on any where constraint but an extends one, and an alias in an extends entry's clause was never bound (`CondWhereAlias`, accepted old and new). Way not taken: drop it only from a declaration's own clause, which leaves an extends entry's alias for walk to meet.
6. **The cases go into the family homes**, `TypeAliasExpansion` and `ExportTypeAliasDiffers` (fork X18), one case of each kind of declaration that the disambiguator binds in, since each is its own code. The probes of the edge cases stay probes: the recursion refusal of a where alias, its absence from an extends clause and its shadowing are not cases that the section asks, and a refusal case of the extends clause would pin decision 3's reading.
7. **The array alias's refusal is filed, not fixed** (row NEW-A2-1): it is a second defect of the comparison, older than R-1536, and fixing it reaches `equalTypes`, which the whole export check calls (fork X3; P-180).

## Defects

- R-1536, an exported alias compared after expansion: fixed (home 1), `ProjectFortress/tests/ExportTypeAliasDiffers.fss` with its `.test` and api, on both paths.
- R-1537, a where clause's alias undefined: fixed (home 1), `ProjectFortress/tests/TypeAliasExpansion.fss`, on both paths.
- NEW-A2-1, an exported alias of an array type refused though the component declares it the same, on both paths and on the base: home 3, the row (`record.md`), reproducer none and its program in the notes. The rule settles it (the footnote: the same declaration satisfies), which is home 2, but fork X18 keeps a failing case out of a second file beside its family's home, and the family's home for an accepted alias is a compiled test that the case would turn red, so the case waits for the rung that fixes it; the brief allows nothing of the rung under `explorations/` but its reports, so the probe is not committed.
- A generic local function's where alias stops under walk, 'Missing type T', as the function does without an alias: R-1020, not new.

## For FACTS

In `record.md`, "FACTS": F-549 and F-550 corrected, and one entry on the scope of a where clause's alias.

## Commands worked out

- **The alias arm's reach**: a copy of `scala_src/types/TypeAnalyzer.scala` with one line in the arm, `System.err.println("@@ALIAS-ARM " + n + " at " + n.at)`, compiled alone into a scratch folder, `java -cp "$CP" scala.tools.nsc.Main -nowarn -classpath "$CP" -d $Q/classes -encoding UTF-8 TypeAnalyzer.scala` (the same ten class files of `TypeAnalyzer` as the build's), then each program compiled with `java ... -cp "$Q/classes:$CP" com.sun.fortress.Shell compile P.fss` under `FORTRESS_LIBRARY=one` and a private caches folder, and the library checked as the count stage checks it, with `WorldFlip.java` and the shadow `StaticChecker.java` of `explorations/coordinator/tools/checker-count/` compiled into another scratch folder: `java ... -cp "$Q/classes:$Q/wf-classes:$CP" WorldFlip -stop check Library/FortressLibrary.fss`; then `grep -c '@@ALIAS-ARM'` over the output.
- **A profile's share of a class over whole stacks**: `jfr print` prints five frames of a stack unless told more, so a count of the samples that hold a class anywhere needs `jfr print --stack-depth 300 --events jdk.ExecutionSample change.jfr`, then a count of the samples whose `stackTrace` holds the class's name.

## Rules for the skills

- **`extends T where { ... }` gives the where clause to the extends entry, not to the trait or object**: `TraitTypeWheres` takes a where clause after each entry (`ProjectFortress/astgen/Fortress.ast:178-183`), so a where clause written after a one-entry extends clause is that entry's, a conditional extension's. To give a trait or an object a where clause of its own beside an extends clause, write the clause in braces: `trait Labelled[\T\] extends { L } where { type L = T }`. Evidence: the probe `WhereShadow.fss` as first written, `extends L where { type L = T }`, compiled to 'the return type of Named->String ... should be a subtype of the return type of Labelled[\String\]->L', its alias never bound; with `extends { L }`, 'WhereShadow PASS' and compiled rc 0.
- **A refactor of the checker that leaves an arm unreached is shown so by an instrumented copy over the stage's library and the feature's programs**, as above, not by a test: no program can observe the arm's deletion.

## Questions for the curator

None. The scope of a where clause's alias (decision 3) and the reading of "the same text" (decision 2) follow decisions and readings on record; the array alias's refusal (NEW-A2-1) is settled by the footnote and left for the batch after.
