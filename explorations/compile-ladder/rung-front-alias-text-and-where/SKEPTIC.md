# Rung A2 of climb batch 42c: the skeptic's check

Verdict: **approved**. The change is right for every program that the specification allows, on both paths; no code of the rung changes. Two record corrections are committed (ebb2657e6d, 69257e45f2), and three rows that my programs measured are filed in `record.md` (NEW-A2-2, NEW-A2-3, NEW-A2-4), each for the batch after. Nothing is contested.

Head judged: d42561c1ff (the worker's last commit). One launch of this role worked the rung: no `SKEPTIC.md`, no skeptic's commit and no skeptic's scratch were on the branch when it started.

## What I checked

1. **The count stage, run by me on the base build and on the worker's head, in one session** (`compiler.md`, "The checker's time"; machine: nproc 4, Intel(R) Xeon(R) Processor @ 2.10GHz, cpu family 6, model 207, cpu MHz 2100.000, booted 2026-12-20 06:43:11, load 4.04 at the base's start and 2.77 at the head's, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1`; my own probes ran beside the base's run):

       time explorations/coordinator/tools/checker-count/run.sh <out> <scratch>    # from /home/user/fortress-base42c, then from the rung's tree
       base:   real 2m49.145s
       change: real 2m13.198s

   The two tables are equal (`diff` prints nothing): every api `0`, `#total 0`, `#locations 0`, `#crash none`, `#shadow matches the tracked StaticChecker`. They equal the worker's base and change tables, and the two `run.txt` files, 34 lines each, are equal once each tree's path is one word, and equal to the worker's normalised change `run.txt`. The worker's times, 1m46.215s and 1m55.509s, are of the same size; no slowdown of several times. The worker's distance table equals climb batch 42b's gate table but for its `#seconds` and `#machine` lines. Every stage and suite of the worker started after its last change of code (the arm's edit at 03:15:41 UTC, built 03:15:48 to 03:16:21): the count stage at 03:23:38 and 03:25:42, the distance stage at 03:27:57, `ant testQuick` at 03:30:43, `ant testOneLibrary` at 03:42:43, `ant testSystem` and the demo driver at 03:58. Their verdicts, read in the logs: 'BUILD SUCCESSFUL' three times, 'demos: 52 run, 52 reached their end'. These tables are those of the worker's head; I changed no code, so no stage runs again.

2. **The tests first.** A Fortress program observes both rows' goals; the arm's deletion none. In the worker's transcript: the walk run on the base's code, call `wKFJ7s` at 02:47:30, echoes 'Expected failure: under walk on the base's code, ExportTypeAliasDiffers is refused at load listing type Idx and type Holder but not type Spelled ...: red; TypeAliasExpansion is refused at load, 'U is undefined.' ...: red. Tests run: 2, Failures: 2' before `harness-one.sh`, which ends at 02:47:43 with 'Refused at load, but did not satisfy load_exception_matches' and 'Tests run: 2,  Failures: 2,  Errors: 0', before the first edit of a source (02:49:30) and the first build (02:53:33). The compiled run on the base's code, call `He8RaN` at 02:47:50, echoes its 'Expected failure: ... LISTED 2 PASS 0 FAIL 2' in the command that starts step 7's driver, and the driver ends at 02:52:46 with 'LISTED 2 PASS 0 FAIL 2', before the first build (a source was edited at 02:49:30 while it ran on the built classes, which the edit does not reach). The last runs, call `mcS2Jm` at 03:16:58, after the last change of code: 'OK (12 tests)' and 'LISTED 11 PASS 11 FAIL 0'. The deletion's evidence, an instrumented copy of the arm that printed nothing over the alias programs, the api probes and the library as the count stage checks it ('ARM-REACHED 0', and `grep -c '@@ALIAS-ARM'` gives 0 over both of the worker's arm logs), shows the goal met.

3. **The diff**, line by line, against the section, `source-code.tex`, "Export Statements" and its footnote, `types-vals-vars.tex`, "Type Aliases", `declarations.tex`, "Reach and Scope of Declarations", and forks X21 and X24. Step 2 keeps an alias declaration as written (`TypeAliasExpander.forTypeAlias`), expanding it only for its errors, so an api's index holds its aliases as written and `checkTypeAliases` compares them unexpanded; the checker's well-formedness check reads an api's alias through the expander's own expansion (`TypeWellFormedChecker.scala:276-277`, a file the section allows where the comparison reaches it, which the report names). Step 3 binds a where clause's aliases in the disambiguator through `LocalTypeAliasEnv`, a copy of `LocalStaticParamEnv`'s form (its grammar look-ups are that class's), and the expander keeps the same three scopes and drops each alias from its clause. Step 4 deletes the arm; `walkTraitTypeInner(t) = super.walk(t)` stays a one-line helper in the form of `walkVarTypeInner` beside it (`TypeAnalyzer.scala:693`, the team's), so I trim nothing. The edit does what the report says, and no more.

4. **Where the fix belongs.** The expansion is the expander's, the binding the disambiguator's, the comparison the export check's, as the section and `modules-and-phases.md` place them; the new environment follows `LocalStaticParamEnv`. No device of the rung replaces one of the library's.

5. **The tests.** `ExportTypeAliasDiffers` asserts the refusal listing `type Spelled = ZZ32`, the api's text; `TypeAliasExpansion` asserts a value through a where alias of a function, an object, a method and a trait. Each file holds one comment line; each citation names a file and a section (`trait-parameters.tex`, "Where Clauses", which lists "a type alias" among a where clause's constraints). With the rung's build, `fortress typecheck` on the one library: `tests/TypeAliasExpansion.fss` rc 0; `tests/ExportTypeAliasDiffers.fss` 'Unmatched declarations: { (type Idx = ZZ32 ...), (type Holder[\T\] = (T, ZZ32) ...), (type Spelled = ZZ32 at ...ExportTypeAliasDiffers.fsi:7:1-20, due to a different declaration of the type alias) }', rc 255, which the footnote asks: `type Spelled = Inner` is another text.

6. **My programs**, under walk and compiled on the one library, the rung's build against the old code (`old-fortress.sh` on the base build), each under `timeout -k 5 120`, at `FORTRESS_THREADS=1` (the diff touches no mutable state, field, atomic block or library state, so no four-thread run). The one library's caches for each side are the pristine copies that the worker's step-7 runs made on each code state.

   | program | walk, new | walk, old | compiled, new | compiled, old |
   |---|---|---|---|---|
   | `ExpWhere`: api and component `same[\T\](x: U): U where { type U = T }` | 'ExpWhere 5' | 'U is undefined.' | rc 0, 'ExpWhere 5' | 'U is undefined.' |
   | `ExpSpace`: api `type P = (ZZ32,ZZ32)`, component `( ZZ32 , ZZ32 )`, and `Q[\ T \]` | accepted | accepted | accepted | accepted |
   | `ExpParen`: api `type P = (ZZ32)`, component `type P = ZZ32` | 'ExpParen accepted' | the same | the same | the same |
   | `ExpNames`: one text `type X = T`, `T` from `NameA` in the api and `NameB` in the component | 'Unmatched declarations: {(type X = NameA.T ...' | the same | the same | the same |
   | `ExpChainUse`: an importer of `type Pr[\T\] = (T, Idx)`, an alias naming an alias | 'ExpChainUse aa3' | the same | compile rc 0; linked 'ExpChainUse aa3' | compile rc 0 (its link timed out at 120 s) |
   | `ApiBound2`: api aliases `SBox[\ZZ32\]` and `SBox[\Q\]`, `Q = ZZ32`, beside `SBox[\T extends Sh\]` | - | - | 'The static argument ZZ32 does not satisfy the corresponding bound ApiBound2.Sh.' twice | the same |
   | `CapUse`: an importer of `Figs = (Fig, Fig)` with a where alias `Fig` of its own, `Fig` not imported | 'CapUse FgFg3' | 'Fig is undefined.' | rc 0 | 'Fig is undefined.' |
   | `LabUse`: an importer's object defining an api trait's `abstract lab(): L`, `where { type L = T }` | 'LabUse y!' | 'L is undefined.' | rc 0 | 'L is undefined.' |
   | `ExpTraitWhere`: that api trait, its component's `trait Lab[\T\]` without the clause | 'ExpTraitWhere accepted x' | 'L is undefined.' | rc 0 | 'L is undefined.' |
   | `WhereBody`: a where alias at a static argument, a local function, a typecase arm and a local in its function's body | 'WhereBody 9 10' | 'S is undefined.' | rc 0 | 'U is undefined.' |
   | `WhereCapture`: trait `A`, `type B = A`, `f(x: B): String where { type A = ZZ32 } = x.name()` | 'Unification error: Closure/Constructor for f param 1 (x:ZZ32) got arg AObj of type AObj' | 'WhereCapture trait A' | 'No such method ZZ32.name.' | rc 0 |
   | `WhereCaptureNested`: an object's `where { type A = ZZ32, type B = A }`, its method's `where { type A = String }` returning `B` | 'WhereCaptureNested 7' | 'A is undefined.' | 'declared return type is String' | 'A is undefined.' |
   | `WhereSameAsParam`: `f[\U\](x: U): U where { type U = ZZ32 }` called `f[\String\]("s")` | 'Unification error: ... (x:ZZ32) got arg "s"' | 'WhereSameAsParam s' | '[\String\]ZZ32->ZZ32 is not applicable' | rc 0 |
   | `ParamShadowsTrait`: trait `A`, `f[\A\](x: A): A` | - | 'ParamShadowsTrait 3' | - | rc 0 |
   | `tests/DoubleStruckNumberAliases.fss` (the reserved point of fork X29) | 'ℝ64 5.0625', rc 0 | the same | - | - |

   The reserved points, each run on both codes: the library's aliases under the text comparison, the count stage (`#total 0` on both) and `DoubleStruckNumberAliases` under walk (above); the arm, `ExpChainUse` compiled on both (rc 0), its api's alias naming another alias.

7. **The homes.** R-1536 and R-1537: home 1, the two family tests, on both paths. NEW-A2-1: home 3, a row with its program in its notes (fork X18). My three: home 3, rows in `record.md` with their programs in their notes, since each case would turn its family's home red (fork X18), and each needs a change outside the section.

8. **The ledger and the sibling sites.** `ledger.py find --open` on 'alias' with 'text', 'parenthes*' with 'type', 'shadow', 'Reach and Scope', 'static parameter' with 'top-level' and 'name', 'export' with 'header', and 'where' with 'trait' and 'api' finds no row that holds my three cases; R-852 and R-841 are siblings, and R-1238 bounds the FACTS wording below. No other site compares two aliases or expands one (the drift check). Both paths run the changed phases, so no other path holds a copy.

9. **The report.** Its provenance lines open to what they claim (`source-code.tex:324-325`, `declarations.tex:237`, `types-vals-vars.tex:732`, `TypeDisambiguator.java:101-104`, `LocalStaticParamEnv.java:25`, `ExportChecker.scala:512`, `:543`, `TypeWellFormedChecker.scala:276`; each historical file is in `a874948ac`). Its four sentences of the specification made false are at the lines it gives (`types-vals-vars.tex:18-19`, `declarations.tex:19-20`, `preamble.tex:106`, `changes.tex:6807-6808`), and `grep -rn '1536\|1537' Specification Documentation` finds no other. Two corrections, made (below).

10. **Competing declarations.** `LocalTypeAliasEnv` is declared once in `ProjectFortress/src`; the test's names `Keeper`, `Labelled`, `Named`, `same`, `Inner` and `Spelled` are each declared once in their component, and no library api declares `same`.

11. **The failure mode.** The rung turns 'U is undefined.' into a bound alias, and keeps every refusal it had. Where a where alias's name collides with an enclosing type name, which the text makes a static error, the base ignored the alias and ran the program; the head lets the alias hide the other name, so the compiled checker refuses with a type error and walk loads the program and stops at the call (NEW-A2-3). No loud failure becomes a quiet value.

## Findings

1. **The comparison by text is a comparison of the parsed declarations, with two corners where the two differ** (row NEW-A2-2). `ExpParen`: a component's `type P = ZZ32` satisfies an api's `type P = (ZZ32)` on both paths, base and head, where the footnote compares the scanned text and fork X21 reads it "the text as scanned, not the type it denotes". `ExpNames`: one text `type X = T`, which names `NameA.T` in the api and `NameB.T` in the component, is refused on both paths, base and head, where the scanned texts are the same. The worker's decision 2 names the second and argues for it; it names not the first. Neither is a regression, and R-1536's case, the one the section builds, is fixed. An exact comparison needs the scanned text, and ASCII conversion, which the footnote also applies, is not built; so the row is for the batch after.
2. **No type declaration is refused for a name that another of overlapping reach declares** (row NEW-A2-3). `declarations.tex`, "Reach and Scope of Declarations", makes it a static error, and no type declaration may shadow. On the base a static parameter hides a top-level trait of its name (`ParamShadowsTrait` runs on both paths); the rung's `LocalTypeAliasEnv` lets a where alias do the same ("whatever the enclosing scopes declare under that name"), and the worker's probe `WhereShadow` takes such a program as valid. With a where alias the expander then also replaces the name inside another alias expanded in its scope: in `WhereCapture`, `B`'s `A` is the trait where `B` is declared, but the expander looks it up where `B` is used, inside `f`'s where clause, and `f` takes a `ZZ32`. The disambiguator and the expander decide the alias's scope apart (the drift check, below), and they differ only in such programs, each a static error by the text. I make no change for it: a test that the capture is gone would pin as valid a program that the text refuses, and the refusal that the text asks reaches static parameters and where-clause variables too, beyond the section (fork X3), where fork X29 would apply.
3. **The compiled export check ignores a trait header's where clause** (row NEW-A2-4). `ExpTraitWhere`: an api's `trait Lab[\T\] where { type L = T }` is satisfied by a component's trait without the clause, on both paths, where the text asks the same header. The checker ignores where clauses "for now" (`ExportChecker.scala:78`, the team's comment), and the expander drops the alias from both declarations before the check; walk compares no header (R-841). Before the rung, such an api was refused, 'L is undefined.'.
4. **A citation and a sentence of `REPORT.md`** (correction, ebb2657e6d). The one library's eight aliases are at `Library/FortressLibrary.fsi:810-817` and `Library/FortressLibrary.fss:1335-1342`, not at `:784-792` and `:1289-1297`, which hold `ZZ`'s operators; and `ProjectFortress/parser_tests/DeclTest.fss:15`, a team test, declares a top-level alias beside `whereTest.fss:19`, in a component that exports only `Executable` and that no `.test` file names, so the comparison meets neither. The conclusion stands: fork X29 had nothing to do.
5. **The proposed FACTS entry in `record.md`** (correction, 69257e45f2) said that a where alias is in scope "where the clause's type variables are: a function's or method's whole declaration ...", where a function's where-clause type variable is not bound at all (R-1238). It now gives the scope and says that it is a trait's where-clause variables' scope.

## Fixes

| commit | kind | what | settled by |
|---|---|---|---|
| ebb2657e6d | correction | `REPORT.md`, "Points to report": the library's alias lines and the team tests that declare an alias | `grep -n '^type ' Library/FortressLibrary.fsi Library/FortressLibrary.fss` prints `:810`-`:817` and `:1335`-`:1342`; `ProjectFortress/parser_tests/DeclTest.fss:15` |
| 69257e45f2 | correction | `record.md`: rows NEW-A2-2, NEW-A2-3 and NEW-A2-4, and the FACTS entry's scope | the programs above; R-1238 |

No program observes a correction of the record; no fix of mine changes code, so no build and no suite of mine.

## The drift check

The decision sites that the diff adds or widens, of the kinds of the coordinator's skill, and my search for each thing that they decide:

- **Which type an alias stands for, its expansion.** One visitor, `TypeAliasExpander` (`forTraitType`, `compiler/TypeAliasExpander.java:71`, and `instance`, `:99`); `expanded` (`:126`), which `TypeWellFormedChecker.scala:277` calls, is the same visitor's expansion. `grep -rn 'TypeAliasIndex\|TypeAlias\b' ProjectFortress/src/com/sun/fortress`, less the generated nodes and the parser, prints the index's entry (`scala_src/typechecker/IndexBuilder.scala:188`), the disambiguator's gathering through `instance` (`scala_src/useful/STypesUtil.scala:2201`, `:2318`, which an alias chain recurs through), the new environment (`compiler/disambiguator/LocalTypeAliasEnv.java:32`), the disambiguator's binding of an alias's static parameters (`TypeDisambiguator.java:172`), the comparison (`ExportChecker.scala:444-516`) and the well-formedness check; walk binds nothing of an alias (`interpreter/evaluator/BuildEnvironments.java:1192`, `EvalVarsEnvironment.java:109`). With the arm gone, no second expansion.
- **Whether two aliases are the same.** One comparison, `ExportChecker.equalTypeAliases` (`:512`), called once, from `checkTypeAliases` (`:454`), which the expander calls once for each exported api (`TypeAliasExpander.java:302`).
- **Which declaration an unqualified name inside a where clause's scope denotes.** Decided twice: by the disambiguator, which binds it (`TypeDisambiguator.java:85`, `:114`, `:149`, `:189`), and by the expander, which looks it up again (`TypeAliasExpander.java:49-54`, with its scopes at `:149`, `:165`, `:184`). `WhereTypeAlias` appears in no other code but the expander's drop (`:222`). The two agree in every program that the text allows, and differ where a where alias's name collides with an enclosing type name (finding 2): the disambiguator reads a name inside an alias where the alias is declared, the expander where it is used. The section asks both ("the disambiguator binds a where clause's alias in its declaration's scope, and the expander expands it there"), and the ways that would decide it once are the worker's ways not taken: the disambiguator expanding the alias, a second expansion that the section's drift rule forbids, or the uses renamed to generated names. Reported, not moved: the refusal of NEW-A2-3 removes the only programs in which they differ.
- **Which constraints of a where clause are aliases.** Two loops test `instanceof WhereTypeAlias` (`TypeDisambiguator.java:88-89`, `TypeAliasExpander.java:139-140`): a type test, not a decision.
- None of the other kinds: no representation, mangled name, dispatch arm, class loader's rewrite or native binding (`git diff --name-only` names no file of `codegen/`, `runtimeSystem/` or `nativeHelpers/`).

## The curator's three criteria

- **Speed.** The count stage took 2m49s on the base and 2m13s on the head in my session, 1m46s and 1m55s in the worker's: no slowdown of several times. The expander's added work is a map for each function, trait or object declaration and a look-up in at most a few maps for each type name; the well-formedness check expands each api alias once more, eight in the one library. Nothing searches more than once.
- **The smallest change.** Each step is as small as its goal: the comparison changes by not expanding before it; the new environment class is the precedent's form; the arm goes with its import; `walkTraitTypeInner` stays in the form of its neighbour. Nothing to trim.
- **Correct.** For every program that the specification allows, yes, on both paths (the tests, my programs, the suites). The corners of findings 1 to 3 are filed, none a regression in a valid program.

## Where I differ from the worker's account

- Decision 2 reads "by their text" as the parsed declarations with their names resolved; fork X21 reads the footnote "the text as scanned, not the type it denotes". The two differ only in NEW-A2-2's corners, and the parenthesis corner is not in the report.
- `LocalTypeAliasEnv`'s comment and the probe `WhereShadow` take a where alias that hides an enclosing type of its name as valid; the text makes it a static error (NEW-A2-3), as it does a static parameter of such a name, which the tree also accepts.

## Points to report, as the rung reaches them

- Each test failing on the base and passing after, on each path: item 2.
- Each change, by file and member: `REPORT.md`, "What changed and why"; `TypeWellFormedChecker.scala:272-277`, outside the section's list, reached by the comparison and named there.
- The alias arm: deleted, no program reaches it (item 2), `ExpChainUse` compiled on both codes.
- The count's and the distance's tables and the checker's time: item 1.
- The drift check's places: above.
- Library declarations and team tests that the text comparison refuses: none (finding 4).
- Open rows citing the edited files: the report's list stands.
- Sentences of the specification made false: the report's four, at the gather, since Q2 alone edits the specification; my rows make none false.
