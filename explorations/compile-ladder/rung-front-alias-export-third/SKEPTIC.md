# Skeptic of rung A3 (`rung-front-alias-export-third`), climb batch 42d

Head judged: 20a657e3e6. One launch of this role. **Verdict: approved**, right with the two fixes, the trim and the corrections below; none is contested.

| commit | kind | what |
|---|---|---|
| 02942e20e2 | trim | the scan of a type alias without what no type alias holds or `PrecedenceMap` already decides: 25 lines in, 62 out |
| fb9cfff878 | fix, settled | the scan ends where the declaration ends |
| 95bfc4937d | fix, settled | the reach's refusal counts explicit imports, not on-demand ones, and an alias beside an import and two imports of one name |
| 3f2bfa6207 | correction | `REPORT.md` and `record.md`, and the row NEW-A3-4 |

The programs named below are under `tmp/rung-front-alias-export-third/skeptic/p/`, each run on the base's code by `old-fortress.sh` with a private caches folder, and on this tree's.

## Finding 1: the scan stopped before a type on the next line (fb9cfff878)

`TypeAlias ::= type w Id (w StaticParams)? w = w NoNewlineType` (`parser/OtherDecl.rats:104`) allows a line break around `=` and before the static parameters, and `TypeRef` (`parser/Type.rats`, `a1:Id w a2:StaticArgs`) one before the static arguments. The scan ended the declaration at the first line break outside its brackets (`ExportChecker.scala:611` at 2da8aa925c), so it compared `type BreakDiff =` alone. `ScanEnds.fss`, walk: the api's `type BreakDiff =` over `ZZ32` against the component's over `ZZ64`:

    base:  (type BreakDiff = ZZ32 at ScanEnds.fsi:3:1-4:8,     due to a different declaration of the type alias)
    head:  not listed; nor BreakArgs (List over [\ZZ32\] against [\ZZ64\]) nor BreakParams

So the rung had turned a refusal of the base into a silent acceptance. In the same scan:

- a semicolon ends a declaration (`Spacing.rats`, `br`) and the unit's `end` may stand on its last declaration's line (`Compilation.rats`, `w end`), and the scan read past both: `type Semi = ZZ32; type SemiNext = ZZ64` and `type LastOne = String end` were refused beside the same declarations on lines of their own, which the base accepted;
- `(*)` within another comment is no comment of its own (`Spacing.rats`, `CommentContent`), and the scan nested it, which swallowed the type: `(* a (*) b *) ZZ32` satisfied `(* a (*) b *) ZZ64`;
- a tab, which a comment may hold, counts in a span's column to the next multiple of eight (xtc's `ParserBase.column`), and the scan counted one: `ScanTab.fss`, base 'ScanTab accepted', head 'due to a different declaration of the type alias';
- the digit-group separator that a numeral's apostrophe becomes (`lexical-structure.tex`, "ASCII Conversion", the third step) was read as a space where the source writes it itself.

The fix: outside its brackets the declaration ends before a semicolon, a comma, a closing bracket, `end`, or a line break that stands beside no token over which it goes on: an operator, `=` among them, `type`, `io`, `throws` or `in` before the break, or an operator, `[\` or `in` after it. No operator of `PrecedenceMap` is spelled as an identifier may be (its 1076 words are all `NodeUtil.validOp`), so no next declaration begins with one. Settled by the footnote of `Specification/basic/components/source-code.tex:324-329`, "The declarations are compared after ASCII conversion and scanning", and the section's step 3.

Test first, `tests/ExportTypeAliasDiffers` with ten aliases more, on the worker's head's build:

    echo "Expected failure: under walk on the worker's head 20a657e3e6, ExportTypeAliasDiffers is refused at load without NextLineDiffers, ArgumentsNextLine and AfterComment and listing BeforeSemicolon, AfterTab, Grouped and BeforeEnd, its key unmet, red. Tests run: 1, Failures: 1"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $S/h-head3 ProjectFortress/tests/ExportTypeAliasDiffers.fss ProjectFortress/tests/ExportTypeAliasDiffers.test
     Refused at load, but did not satisfy load_exception_matches; expected
            (type BeforeSemicolon = ZZ32 at ProjectFortress/test_library/ExportTypeAliasDiffers.fsi:23:1-27,
            (type AfterTab = ZZ32 at ...:24:19-38,   (type Grouped = ArrayType at ...,   (type BeforeEnd = ZZ32 at ...:26:1-24,
    Tests run: 1,  Failures: 1,  Errors: 0

After the fixes: below, "What ran on 95bfc4937d". A pair that differs in whether a whitespace element is there, `(ZZ32,ZZ32)` against `(ZZ32, ZZ32)`, or in whether it breaks the line is refused, as the footnote's letter says (`ScanMore.fss`).

## Finding 2: the reach's refusal counted the on-demand imports (95bfc4937d)

The report says that the refusal "counts only the unit's types and its explicit imports", since `source-code.tex:246-254` imports a name on demand only where the component "does not provide an explicit declaration of" it. `TypeDisambiguator.java:95` asked `TypeNameEnv.explicitTypeConsNames`, whose comment says that on-demand imports are ignored; `TopLevelEnv.java:342` adds them all the same, the library's among them. `LibName.fss`, walk, a static parameter named `List` beside `import List.{...}`, and ones named `Maybe`, `Number` and `Object`:

    base:  LibName accepted 1234                                       rc=0
    head:  LibName.fss:5:6-9: Type Maybe is already declared. (and List, Number, Object)   rc=255

So a valid program was refused for a static parameter, or a where clause's alias (`WhereLib.fss`), that has the name of any type of `FortressLibrary`; no program of the suites has one. Also refused: `f[\T\]` beside `import ReachA.{ T => V }`, where the text's restriction "applies to the alias rather than the specified name" (`ImpParam.fss`, base 'ImpParam accepted').

And the general rule that R-1592's claim states, a type declaration whose name a type declaration of overlapping reach declares, held for the unit's own declarations alone, where "the reach of any top-level declaration (including any imported declaration) is the component containing (or importing) that declaration" (`declarations.tex:454-456`): `type T = ZZ32` beside `import ReachA.{ T }` loaded on both paths on the base and the head (`ImpOwnAlias.fss`), and two imports of `T` from two apis, with no reference to it, compiled and made walk run without end in `Driver.injectLibraryTraits` (`ImpTwo.fss`, rc 124 at 120 s, base and head).

The fix: `declareTypes` gathers once what reaches the whole unit, its own type and dimension declarations and the types that its explicit import statements name, by the name that each has there, and `refuseDeclaredInReach` asks it. Settled by `declarations.tex:427-431` and `:454-456`, and by `source-code.tex`, "Import Statements": "It is a static error if a name specified by an import-unqualified statement is also declared by a top-level or functional method declaration in the importing component or API, or if it is also specified by another import-unqualified statement". A scan of the 4,794 `.fss` and `.fsi` files of `Library/`, `ProjectFortress/` and `explorations/` finds no unit that names one type by two imports, or by an import and a declaration of its own.

Test first, on the worker's head's build (the run before it stopped at `FirstAPI`, which has no component; the tests now import `TypeAliasApi` and `List`):

    echo "Expected failure: under walk on the worker's head 20a657e3e6, TypeAliasDeclaredTwiceRefused is refused without 'Type Shape' and 'Type Both is already declared', its key unmet, red; TypeAliasImported is refused at load, 'Type Maybe is already declared.', 'Type Just is already declared.' and 'Type List is already declared.', red. Tests run: 2, Failures: 2"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $S/h-head2 ProjectFortress/tests/TypeAliasDeclaredTwiceRefused.fss ProjectFortress/tests/TypeAliasDeclaredTwiceRefused.test ProjectFortress/tests/TypeAliasImported.fss
     UNEXPECTED exception  .../TypeAliasImported.fss:9:7-10: Type Maybe is already declared.
     Refused at load, but did not satisfy load_exception_matches; expected
    Tests run: 2,  Failures: 2,  Errors: 0

Found beside it and filed, not fixed, as its cause is `TopLevelEnv` and it is there on the base: a component's own trait is refused beside an on-demand import of its name, 'Type name may refer to: Maybe, FortressLibrary.Maybe' (NEW-A3-4, home 2 by the text, a row with its probe by fork X18).

## The trim (02942e20e2)

The scan's list of eleven shorthand pairs and its map of `BY`, `SUM` and `PROD` restated a table that the parser has: `PrecedenceMap.canon` answers one spelling for `->` and `→`, `|->`, `<-`, `=>`, `BY` and `⨯`, `SUM` and `∑` (a program that asks it for each), and a type holds none of the other pairs but `[\` and `\]`, which stay. So a drift-check place goes. Gone too, as no declaration that parses holds them or their cut changes no answer: words pasted by ampersands (the parser's `Space` takes no second ampersand), string and character literals, a numeral's radix point, the enclosers `⟨` and `⟩`; and the search for a file under two more folders, since every span names its file by its whole path (`compiler/Parser.java:327`; an api that imports a grammar too, by its cache entry).

## What ran on 95bfc4937d

Built once (`ant compileAll`, 'BUILD SUCCESSFUL', 3 minutes 28 seconds). By the skill's `tests-running.md`, "In a climb batch", no whole suite ran after the fixes, whatever the brief asks: the gate runs them on the merged tree. In their place, the tests that name or use what the fixes changed:

    harness-one.sh: the nine programs tests/*TypeAlias*, DoubleStruckNumberAliases, whereTest, XXXtypeParamShadowing
    OK (12 tests)
    ONE_JVM=1 junit.sh fix ProjectFortress/compiler_tests: 62 .test files, each that pins 'is already declared', 'are not matched' or 'where clauses' or is named for an import, an export or a where clause, XXXExportTraitWhereClause among them
    OK (73 tests)
    ONE_JVM=1 junit.sh fix2 ProjectFortress/compiler_tests: 42 more, the explicit and renaming imports and the static parameters
    OK (64 tests)
    FORTRESS_LIBRARY=one ONE_JVM=1 junit.sh onelib ProjectFortress/one_library_tests OneLibraryComponents.test ExportTypeAliasSame.test
    OK (15 tests)

On the one library by hand, as step 7 would: `ExportTypeAliasDiffers` is refused listing `NextLineDiffers`, `ArgumentsNextLine`, `AfterComment`, `Idx`, `Holder`, `Spelled` and `Paren` and no other; `TypeAliasDeclaredTwiceRefused` with its seven names; `TypeAliasImported` compiles and runs, 'TypeAliasImported ran'. The demos: the driver of `rung-team-demos/REPORT.md` on 95bfc4937d (`bash tmp/run-demos.sh`, 15:42 UTC, 'real 32m10.402s'), 'demos: 52 run, 52 reached their end'.

## The checks

1. **The tables.** `diff` of my base and change tables prints nothing, both `#total 0`, `#crash none`, and the change's equals the worker's `checker-count-postedit.txt`; the `run.txt` files, their paths replaced, are equal (34 lines), and equal to the worker's. My count stage, base then the worker's head, one after the other: 'real 2m55.427s' and 'real 3m13.594s' (load 3.5 and 6.4 at the start); the worker's 516.7 s and 568.4 s under a load of 21: the same order, within the noise. The worker's distance table reads `#total 0`. Each stage started after the worker's last change of code (00:18 UTC). The report's tables are the worker's head's; I ran no stage after the fixes, by the brief.
2. **The tests first.** The transcript shows the 'Expected failure:' line in the command that first ran each test and its failure as stated (call 1bywgS, 22:48 to 22:49 UTC, 'Failures: 2'; call WihGLY, 23:22, 'Saw wrong failure'), before the first build of an edit (Y9MqxC, 23:41), and the passing runs after the last change of code (5baTnb, 00:13; 1aC5iy, 00:17).
3. **The diff.** Beside the findings: `equalTypes`' array and matrix case is reached by no run since step 3, as the report says; the section's step 2 asks it and NEW-A3-3's repair would reach it, so it stays. `equalOptWhereClauses` compares every form of a constraint that the parser makes, so no clause declared the same is refused for its form.
4. **Where the fixes belong.** The export check and the type disambiguator are the places that the specification map names, and the expander keeps a header's alias for the one export check.
5. **The tests.** Each `.test` key and comment read against the text; `TypeAliasDeclaredTwiceRefused` and `ExportTypeAliasDiffers` compiled on the one library are refused as their keys say.
6. **The differential.** Walk and compiled, base and head, one thread: no edit of the rung touches mutable state of a program. `WhereSame.fss`, seven where clauses declared the same (a bound, a size condition, an alias of one line and of another spelling, an alias of an alias, two aliases): compiled rc 0, and `UseWhereSame`, which imports it, prints '42', '7', 'PASS' under walk and compiled. `WhereDiff.fss`, four declared otherwise: base lists `Al` alone, for its method, head all four, 'due to different where clauses'. `Nest.fss`: a method's static parameter named as its trait's where alias, a trait's own name, a local function's as its function's, an `opr` parameter's and an alias's static parameter are each refused. The 22 programs of `compiler_tests/` named for a where clause, under walk, old code against new: the same output, 22 of 22.
7. **The homes.** R-1590 to R-1593 home 1. NEW-A3-1 and NEW-A3-2, which the worker left me to run on the base: rc 0 there too. NEW-A3-3 and NEW-A3-4 as rows.
8. **The ledger.** `find` on the reach, imports, names and where clauses: no open row holds a case of the four or of NEW-A3-4; R-852, R-813 and R-1238 stay.
9. **The report.** Its provenance lines and citations opened and right, but for those that the corrections change; `declarations.tex:427-431`, `:454-456`, `:533`, `:372-374` and `source-code.tex:246-254`, `:324-329`, `:393-399` say what it quotes. No sentence of the specification is made false: `changes.tex:6807-6809` is about scope, which is unchanged.
10. **Competing names.** `ExportTraitWhereClause`, `ScannedText`, `declareTypes`, `refuseDeclaredInReach`, `equalOptWhereClauses` and `headerWhereClause` are declared once in both corpora and `src`.
11. **A loud failure made quiet.** Walk's `bug` at a where clause's alias becomes a pass-over: the expander has replaced each use, so nothing is lost. The scan's early end was such a place, finding 1.
12. **The curator's criteria.** Slower: an exported alias reads its file once, linear in the file, 0.26 % of the count stage's samples by the worker's profile; the trim takes a regular expression over the rest of the file out of it. Smallest: with the trim; the case of check 3 is the section's. Correct: with the two fixes.

## The drift check

- **An exported alias's comparison**, `ExportChecker.equalTypeAliases` with `ScannedText`: one, for a unit's aliases and a where clause's. Its tables: an operator's spelling is `PrecedenceMap`'s since the trim. The list of tokens over which a declaration goes on restates what `OtherDecl.rats` and `Type.rats` allow, in the one place that needs it, since no parsed tree and no exact span gives a declaration's end (R-359's kind of span).
- **A type declaration's name in its reach**, `TypeDisambiguator.declareTypes` and `refuseDeclaredInReach`. Searched, 'is already declared' over `ProjectFortress/src`: `ExprDisambiguator.scala:861-863` decides two traits or objects of one name, G3's file in this run: for the batch after, as the worker reports. No scope hides a type declaration elsewhere: `LocalStaticParamEnv` and `LocalTypeAliasEnv` are entered only through the refusing methods. `TopLevelEnv.explicitTypeConsNames` answers another set than its comment says, the cause of finding 2 and of NEW-A3-4.
- **A header's where clause**, `equalOptWhereClauses`: `equalFnHeaders` and `equalTraitTypeWheres` compare none (NEW-A3-1, NEW-A3-2).

## The reserved point

The reach's refusal reaches one team test, `tests/XXXtypeParamShadowing.fss` (`object O[\T\]` beside `trait T`): base 'This program should be failed with a shadowing bug.', rc 0; head and 95bfc4937d 'Type T is already declared.', rc 255, green in the harness, 'OK Saw expected exception'. No declaration of either library: the count stage, `OneLibraryComponents` and the library order on 95bfc4937d. The refusals that finding 2 adds reach none, by the scan above.

## Where I differ from the worker's decisions

Decision 2's way, the source scanned, is right, and its end was wrong (finding 1). Decision 3's list is not needed (the trim). Decision 5 states the import rule rightly, and its code did not follow it (finding 2). The rest stand.
