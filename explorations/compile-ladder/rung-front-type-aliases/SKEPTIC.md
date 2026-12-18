# Skeptic of rung A, `rung-front-type-aliases` (climb batch 42, run 1)

Head judged: `69da0c797b` (the worker's last commit). Fixes: `ed2be8f09d`, `20ea9e6335`, `144fcd3433`, `3ebe7c4a3b`, `e1ac2b3b08` (a repair of `3ebe7c4a3b`); corrections: `7ba157e58f`, `2ba5c2ca52`; this file is the last commit. One launch of the skeptic worked the rung.

**Verdict: approved.** The patch is the probe's finished patch, applied whole and on its own code state; the rung's three steps are right. My programs found four defects of the change, each a crash or a silent acceptance where the specification gives a valid program or a static error, each fixed here with its test seen red first; none is contested.

## What I checked

1. **Both files on the branch.** `git cat-file -e HEAD:explorations/compile-ladder/rung-front-type-aliases/{REPORT,record}.md`: 'REPORT.md: on the branch', 'record.md: on the branch'.
2. **The apply (step 1).** `patch.diff` applied with `git apply --cached` to a scratch index read from the base `cc98657cc4` gives tree `047ae288e2`, which is `d6e0c7ad15^{tree}`: the worker's patch commit is the patch, no more, no less. `git diff --stat 059a990bb5 cc98657cc4 -- ProjectFortress/src Library ProjectFortress/LibraryBuiltin ProjectFortress/astgen build.xml ProjectFortress/tests ProjectFortress/test_library ProjectFortress/one_library_tests` prints nothing, so the finish-up's runs on its final code are runs of this tree's code (fork X22).
3. **Test first (item 2).** The worker's transcript shows no failing run of its own: the patch's tests were seen red by the finish-up, cited (fork X22), and its step 3 (b) adds cases that pass today (fork X18), seen passing (`harness-one.sh ... TypeAliasExpansion.fss`, 'OK (1 test)'; `suite-compiled/run.sh`, 'LISTED 2 PASS 2'). So `failureWasRecorded` is false for the worker; each of my fixes has its own red and green runs (below).
4. **The count stage (item 1),** run by me, base build then the worker's head, one after the other, nothing else of mine beside them; machine: nproc 4, 'Intel(R) Xeon(R) Processor @ 2.10GHz', cpu family 6, model 207, cpu MHz 2100.000, booted 2026-12-18 10:00:25, OpenJDK 25.0.5.1:

       export W=<tree>/tmp/rung-front-type-aliases/skeptic N=base|change
       time explorations/coordinator/tools/checker-count/run.sh $W/count/$N.txt $W/count/$N
       base:   load at start: 0.41 0.97 1.83    real 1m40.765s
       change: load at start: 1.62 1.25 1.84    real 1m34.278s

   The two tables are equal (`diff base.txt change.txt` prints nothing: every api 0, '#total 0', '#locations 0', '#crash none', '#shadow matches the tracked StaticChecker'), the two `run.txt` files are equal after each tree's path is replaced by `TREE` (34 lines each), and the table equals `explorations/compile-ladder/climb-batch-41/gate/checker-count.txt`. The finish-up's times (base 'real 2m14.717s', change 'real 1m58.825s', another session beside it) are of the same size. No slowdown. The report's tables are those of the worker's head, the finish-up's; I ran no stage after my fixes (the gate's tables on the merged tree are the record).
5. **The diff (item 3), line by line.** `TypeAliasExpander` expands each `TraitType` that names an alias, its arguments first, by `StaticTypeReplacer`, whose map substitutes simultaneously (`compiler/typechecker/StaticTypeReplacer.java`, `updateNode`), and stops a recursion by the identity of the alias's index; the index entry (`IndexBuilder.scala:188`), the static parameters' scope (`TypeDisambiguator.forTypeAlias`), the trait table's skip (`TraitTable.scala:65-70`) and the export check (`ExportChecker.checkTypeAliases`, called from the expander) each do what the report says and only that. The library's eight aliases are the eight P-197 names. Nothing to trim.
6. **Where it belongs (item 4).** The expansion is in the phase both paths run before the checker (`PhaseOrder.java:131`, `:144`), as the Working Draft's "expanded before type checking" asks and P-180's one answer on both paths. The worker's step 3 (a) judgment (the `where`-clause alias not small: three disambiguator scopes through a new `TypeNameEnv`, the expander's own scope, and walk's `bug` on any `where` constraint but `WhereExtends`, `BuildEnvironments.java:1062-1075`) reads true in the code; I agree it is rung A2's, row W (R-1537).
7. **The tests (item 5).** Each test file holds one comment line, named by its topic, citing file and section. `TypeAliasOverloadRefused` asserts P-181 (two overloads that differ only by an alias are one declaration twice); the finish-up's step 7 saw the checker refuse it on both libraries, 'There are multiple declarations of g with the same parameter type: ZZ32'.
8. **Competing declarations (item 10).** `grep -rln "ℤ\|ℕ\|ℚ\|ℝ"` over `ProjectFortress/tests`, the compiled test folders, `test_library`, `demos`, `Library`, `LibraryBuiltin` and the model programs finds only the patch's two library files and its test; no other component of the corpora is named like the patch's tests; `TypeAliasExpander`, `checkTypeAliases`, `aliasMessage`, `equalTypeAliases` and `instance` have no other declaration in `ProjectFortress/src/com/sun/fortress/`.
9. **The ledger (item 8).** R-764's whole new line adds the receiver's case; `ledger.py find --open` on 'BoolExpr', 'normalizedSchema', 'TraitType cannot be cast' and 'bool static argument' prints no open row that holds it but R-764 (R-763 is the code generator's run, not the checker's crash), so the worker's way stands. R-1536 lints but for its placeholder number. No open row holds any of my four findings (`find --open` on 'already declared', 'MatchError', 'uberInheritedMethods'), and each is fixed here (home 1), so none needs a row.
10. **The report (item 9).** Each provenance line opened with `sed -n`: `IndexBuilder.scala:187` at the base is `case d:TypeAlias => bug("Not yet implemented: " + d)`; `types-vals-vars.tex:708` is `\section{Type Aliases}`; `source-code.tex:323` the export sentence; `PreTypeCheckDesugarer.java:118` the expander's call; `ExportChecker.scala:511` `equalTypeAliases`; `TypeAliasExpander.java:105` (at the worker's head) the export check's call; `declarations.tex:237` "type aliases in \KWD{where} clauses"; `TypeDisambiguator.java:166` `forFnDecl`; the historical lines are the 2012 tree's files. The three sentences of the specification made false are as the report quotes them (`types-vals-vars.tex:18-19`, `declarations.tex:17-20`, `fortress/preamble.tex:106`); my fixes make none false, since the text calls each case they refuse a static error.
11. **The failure-mode question (item 11).** The patch turns R-18's loud failure into the specified value: an alias stands for its type. One quiet value departs from the text, the export comparison after expansion (R-1536, for A2). Each of my fixes turns a crash or a silent acceptance into a static error.

## Findings and fixes

Each program below is mine, under `tmp/rung-front-type-aliases/skeptic/p/`, run under walk and compiled (`FORTRESS_LIBRARY=one`, compile then run, or link for an imported helper) with the rung's build, each command under `timeout -k 5 120`.

### 1. An alias of a trait in an extends clause crashed the disambiguator, on both paths (fixed, `ed2be8f09d`)

The disambiguator gathers an object's or trait's inherited methods through its extends clause before the expansion runs, and `STypesUtil.uberInheritedMethods` had no case for an alias's index:

    walk, worker's build: SkAliasExtendsTrait.fss (type Base = Shape; object Sq(s: ZZ32) extends Base)
    Exception in thread "main" scala.MatchError: Some(com.sun.fortress.compiler.index.TypeAliasIndex@1ea9f009) (of class scala.Some)
    	at com.sun.fortress.scala_src.useful.STypesUtil$.uberInheritedMethods(STypesUtil.scala:2173)
    	at com.sun.fortress.scala_src.disambiguator.ExprDisambiguator.inheritedMethods(ExprDisambiguator.scala:1018)
    FORTRESS_LIBRARY=one fortress compile SkAlExtObj.fss: the same 'scala.MatchError: Some(com.sun.fortress.compiler.index.TypeAliasIndex@461ad730)'; an object expression's extends clause, SkAlObjExpr.fss, the same

The program is valid: "All uses of type aliases are expanded before type checking" (`types-vals-vars.tex`, "Type Aliases"), and an extends clause lists trait types (`traits.tex`, "Trait Declarations"). Settled by those sentences. Ways: (a) the gathering takes the type the alias stands for, through the expander's own instantiation, one place that both call; (b) expand the extends clauses in the disambiguator's trait, object and object-expression cases, which are inside `ExprDisambiguator.walk`, a declaration that rung C edits in this run (its `prototype.patch`, `ExprDisambiguator.scala:466`); (c) move the whole expansion before the expression disambiguation, which redoes the patch's placement. Taken: (a). `TypeAliasExpander.instance` (`compiler/TypeAliasExpander.java:92`) is the one instantiation of an alias at a use's arguments, now called by the expansion and by a new case of `uberInheritedMethods` (`scala_src/useful/STypesUtil.scala:2179-2183`), which gathers through the alias once (`HierarchyHistory`), and none where it stands for no trait type (finding 2 refuses that). `STypesUtil.scala` is outside the section's files (a point to report, below).

Test: two cases in the family's home, `tests/TypeAliasExpansion.fss`: `object Ruler(n: ZZ32) extends Sizable`, `Sizable` an alias of `Measured`, calling the inherited `doubled()` unqualified (so the gathering, not only the absence of a crash, is asserted), and `object Cup(x: ZZ32) extends Holding[\ZZ32\]`, a parametric alias.

    Expected failure: on the worker's head (69da0c797b, its build), all three are red: TypeAliasExpansion fails at load, the disambiguator stopping at the object whose extends clause names an alias, 'scala.MatchError: Some(com.sun.fortress.compiler.index.TypeAliasIndex@...)'; ...
    explorations/compile-ladder/rung-inference-walk/harness-one.sh .../h-red ProjectFortress/tests/TypeAliasExpansion.fss ...
    . interpret tmp/rung-front-type-aliases/skeptic/h-red/tests/TypeAliasExpansion
     UNEXPECTED exception
    scala.MatchError: Some(com.sun.fortress.compiler.index.TypeAliasIndex@4e5563ef) (of class scala.Some)
    Tests run: 3,  Failures: 3,  Errors: 0

That run also held an object-expression case; the compiled run of the fix then stopped at it, 'Can't compile ObjectExpr at .../TypeAliasExpansion.fss:86.19', the code generator's wall for object expressions, so the case was dropped and the narrowed test run again on the worker's `STypesUtil.scala` (taken back for one build, the rest of the fix built), red the same way:

    Expected failure: the narrowed TypeAliasExpansion (no object expression) on the worker's disambiguator (STypesUtil as at 69da0c797b, the rest of the fix built) is red: it fails at load, 'scala.MatchError: ...', Tests run: 1, Failures: 1
     UNEXPECTED exception
    scala.MatchError: Some(com.sun.fortress.compiler.index.TypeAliasIndex@1db9572) (of class scala.Some)
    Tests run: 1,  Failures: 1,  Errors: 0

The object expression stays covered by my program `SkAlObjExpr.fss`, walk on the fix 'SkAlObjExpr 7'.

### 2. An alias of a non-trait type where only a trait type may stand crashed the expander (fixed, `20ea9e6335`)

    walk, worker's build: SkTupExcl.fss (type P = (ZZ32, ZZ32); trait Round excludes { P } end)
    Exception in thread "main" java.lang.ClassCastException: class com.sun.fortress.nodes.TupleType cannot be cast to class com.sun.fortress.nodes.BaseType
    SkTupBound.fss ([\T extends P\]): the same; SkTupCatch.fss (catch e P => ...): the same; SkTupComp.fss (comprises { P }): '... cannot be cast to class com.sun.fortress.nodes.NamedType'; SkAliasExtendsTuple.fss (extends P): the MatchError of finding 1

The syntax tree holds a trait type in those places and the update visitor casts the expansion to it. The text makes such a program a static error: `TraitTypeWhere ::= TraitType Where?`, `Comprises ::= comprises TraitTypes` (`traits.tex`, "Trait Declarations"), and a tuple or an arrow type is no trait type. Settled by that grammar. Fix: the expander refuses such an alias where it stands, 'Type alias InExtends stands for (ZZ32, ZZ32), which is not a trait type.', and keeps the type as written (`TypeAliasExpander.expandedAs`, `:103`, called from its overrides of `forTraitTypeWhere`, `forCatchClause`, `recurOnListOfBaseType` and `recurOnListOfNamedType`, `:113-151`, which keep the generated visitor's shape and its return of the same list where nothing changed). Way not taken: a check in the disambiguator, which binds names before any alias is expanded.

Test: `tests/TypeAliasNotTraitRefused.fss` and `.test` (an extends clause, a comprises clause, a static parameter's bound, a catch clause; the key asks every message). Red in the run above ('Failed after load', the MatchError at its extends clause); on the fix:

    . interpret .../h-green2/tests/TypeAliasNotTraitRefused  OK Saw expected refusal at load
    fortress tests/TypeAliasNotTraitRefused.fss:
        Type alias InExtends stands for (ZZ32, ZZ32), which is not a trait type.
        Type alias InComprises stands for (String, ZZ32), which is not a trait type.
        Type alias InBound stands for ZZ32->ZZ32, which is not a trait type.
        Type alias InCatch stands for (ZZ32, String), which is not a trait type.

### 3. A type alias sharing its name with another type declaration was accepted, the earlier silently lost (fixed, `144fcd3433`; its api sibling, `3ebe7c4a3b`, narrowed by `e1ac2b3b08`)

    walk, worker's build: SkAliasTraitSame.fss (trait A end; type A = ZZ32; x: A = 3)
    SkAliasTraitSame 3
    rc=0
    SkAliasDup.fss (type A = ZZ32; type A = String; x: A = 3): loads, then 'RHS expression type ZZ32 is not assignable to LHS type String' at run time

The index keeps the later declaration of a name (`IndexBuilder.scala:188` puts, as the trait and object cases do), and the disambiguator's check of a type declared twice records traits and objects, not aliases (`ExprDisambiguator.scala:108`, `:192`, `:838-840`); two traits of one name are refused on base and head alike, 'Type A is already declared.' (`SkTraitDup.fss`, old and new walk). The text: top-level type aliases are type declarations (`declarations.tex`, "Kinds of Declarations"), and "It is also a static error for multiple declarations with overlapping reaches to declare the same name in the same namespace unless the declarations are overloaded or one declaration shadows the other" ("Reach and Scope of Declarations"). Settled. Ways: (a) the disambiguator's own `types` set, the natural home, inside `ExprDisambiguator.walk`, rung C's declaration in this run; (b) the index builder, whose errors not every caller reports (`GraphRepository.java:757` builds an index through the overload that drops them); (c) the expander, which reads every declaration of each unit it expands and whose errors flow out of the phase on both paths. Taken: (c), one helper, `refuseTypeNamedTwice` (`TypeAliasExpander.java:196`), in the disambiguator's words, called for a component (`:165`) and for an api (`:187`); it refuses a name repeated at another place where one of the two declarations is an alias, and leaves two traits or objects to the disambiguator. The api's call came after a program of mine showed the same acceptance there:

    walk, after 144fcd3433: apidup/SkDupUse.fss importing an api with type A = ZZ32 and type A = String, its component declaring type A = String
    SkDupUse s
    rc=0

Tests: `tests/TypeAliasDeclaredTwiceRefused.fss` and `.test` (an alias twice, a trait and an alias, an alias and an object): red in the first run above, 'TypeAliasDeclaredTwiceRefused accepted', ' Missing expected refusal at load'. `tests/TypeAliasApiDeclaredTwiceRefused.fss` and `.test`, with `test_library/TypeAliasTwiceApi.fsi` and its component:

    Expected failure: on the head 7ba157e58f (the component check, no api check), TypeAliasApiDeclaredTwiceRefused loads and runs, printing 'TypeAliasApiDeclaredTwiceRefused accepted, twice', with no refusal at load: 'Missing expected refusal at load', Tests run: 1, Failures: 1
    TypeAliasApiDeclaredTwiceRefused accepted, twice
     Missing expected refusal at load
    Tests run: 1,  Failures: 1,  Errors: 0

Its first key pinned the span with `\s*`, which a properties file reads as `s*`; the key was rewritten to `TypeAliasTwiceApi\\.fsi:5:.*Type Twice is already declared` before the fix and the test seen red again, the expected failure echoed again ('Tests run: 1, Failures: 1').

The api's call first refused every repeated name, and `ant testFast` on `3ebe7c4a3b` failed three cases of the team's `compiler_tests/Compiled5.ax.A.test`, a compound api that holds its constituent's `trait T` once for each way that it comprises it, at one place:

    ant testFast (3ebe7c4a3b): [junit] Tests run: 2119, Failures: 3, Errors: 0 ... Test com.sun.fortress.tests.unit_tests.CompilerJUTest FAILED
    fortress compile compiler_tests/Compiled5.ax.A.fss
    .../ProjectFortress/compiler_tests/Compiled5.ax.A3.fsi:14:7:
        Type T is already declared.

`e1ac2b3b08` makes the check read a repeat at one place as one declaration and refuse only a pair that holds an alias (the rule for two traits stays the disambiguator's, as before the rung). `ONE_JVM=1 .../junit.sh c5 ProjectFortress/compiler_tests Compiled5.ax.A.test`: 'OK (3 tests)'. A compound api of my own that comprises an alias twice (`p/comp/SkCompA.fsi`, `SkCompB` reached directly and through `SkCompC`) compiles a user of the alias, rc 0.

### The fixes' passing runs

On the last code state (`e1ac2b3b08`):

    explorations/compile-ladder/rung-inference-walk/harness-one.sh .../h-green4 <the four tests and their .test files>
    . interpret .../TypeAliasDeclaredTwiceRefused  OK Saw expected refusal at load
    . interpret .../TypeAliasApiDeclaredTwiceRefused  OK Saw expected refusal at load
    TypeAliasExpansion ran
    . interpret .../TypeAliasNotTraitRefused  OK Saw expected refusal at load
    OK (4 tests)
    explorations/coordinator/tools/suite-compiled/run.sh .../suite-list4.tsv - .../suite .../suite-out   (the two duplicate refusals, the prelude and the one library)
    LISTED	4	PASS 4	FAIL 0	LEAVES 0	GONE 0

and on `3ebe7c4a3b`, whose other three fixes are the last state's, the four under both libraries: 'LISTED 8 PASS 8 FAIL 0' (`TypeAliasExpansion` 'PASS' under each, the three refusals 'refused at compile as its .test names'). The three new programs join `explorations/compile-ladder/gate/suite-compiled.tsv` under the one library, each in its fix's commit; the patch's seven other alias tests ran green on the fix too (`harness-one.sh`, 'OK (7 tests)', with `whereTest.fss`, which holds a `where`-clause alias that walk never reaches).

### The whole suites, after my last fix

My fixes change the Java of a phase that both paths run (`compiler/TypeAliasExpander.java`) and the Scala of the disambiguator (`scala_src/useful/STypesUtil.scala`), so both suites and the demo driver ran once on the last code state, `e1ac2b3b08`:

    ant testFast:   BUILD SUCCESSFUL, Total time: 16 minutes 24 seconds; compiler 2,119, library 86, othercompiler 263, misc 512, onelibrary 244 tests, each 'Failures: 0, Errors: 0'
    ant testSystem: BUILD SUCCESSFUL, Total time: 6 minutes 10 seconds; shards 267, 260, 268 and 263, 1,058 tests (the finish-up's 1,055 and my three), each 'Failures: 0, Errors: 0'
    bash tmp/run-demos.sh tmp/demos: 'demos: 52 run, 52 reached their end', EXIT=0

The runs before it: `ant testFast` on `144fcd3433` (fixes 1 to 3), 'BUILD SUCCESSFUL', the same counts; `ant testSystem` on `7ba157e58f` (the same code), 1,057 tests, 0 failures; `ant testFast` on `3ebe7c4a3b`, 'BUILD FAILED', the compiler track 'Tests run: 2119, Failures: 3' (finding 3's repair). The count and distance stages were not run after my fixes (the brief); the gate's tables on the merged tree are the record.

## The section's reserved points, each by one program on the base's code and on the rung's

- *A difference between the tree's source and the finished patch's state:* none (the tree hash above); no program can show more.
- *A test that fails in the tree:* `tests/TypeAliasExpansion.fss`, old walk (`old-fortress.sh`) '** bug! Not yet implemented: TypeAlias at .../TypeAliasExpansion.fss:26.1', rc 1; new walk 'TypeAliasExpansion ran', rc 0. Every test of the rung passes on the last code state (the suites above).
- *A program of the tracks or of step 7's list whose verdict changes:* `tests/whereTest.fss`, which holds a `where`-clause alias, old and new walk 'Where clasues can be parsed.', rc 0; `tests/DoubleStruckNumberAliases.fss`, old '? is undefined.' (the harness prints the double-struck letter so), rc 255, new 'ℤ32 42', rc 0, a change the patch makes on purpose. The suites' counts are the finish-up's, with my three new walk tests in testSystem.
- *A slowdown of the count stage of several times:* none, the count stage above.

## My programs, the differential

Under walk and compiled, the rung's build for the new code; the old code by `old-fortress.sh` from `/home/user/fortress-base42`, where every alias stops at the index builder (R-18), so old against new is read on programs without an alias.

| program | worker's head | fix, walk | fix, compiled (one library) | old code |
|---|---|---|---|---|
| `SkAliasExtendsTrait`, `SkAlExtObj` (object extends an alias of a trait) | MatchError, both paths | 'SkAliasExtendsTrait 9 16', 'SkAlExtObj 5' | 'SkAlExtObj 5'; `SkAliasExtendsTrait` refused, 'Type Round excludes Shape but it extends Shape.', right, since my `Round` extends and excludes `Shape` through two aliases (walk checks no exclusion against extension, as without aliases) | R-18 |
| `SkAlObjExpr` (object expression extends an alias) | MatchError | 'SkAlObjExpr 7' | object expressions do not compile (the wall) | R-18 |
| `SkAlImpExt` (an imported api alias of a trait in an extends clause, the component declaring its own `Shape`) | not run | 'SkAlImpExt 5 10 4' | linked, 'SkAlImpExt 5 10 4' | R-18 |
| `SkAliasSwap` (`type Swap[\A, B\] = (B, A)` at `Swap[\B, A\]` inside `h[\A, B\]`) | 'SkAliasSwap 3 s t 5' | the same | the same | R-18 |
| `SkAliasHyg` (an api alias whose type names the api's own alias, imported beside the component's own alias of that name) | 'SkAliasHyg 7 z' | the same | linked, the same | R-18 |
| `SkAliasShadow` (a static parameter named like an alias) | 'SkAliasShadow 3 s!' | the same | the same | R-18 |
| `SkAliasArity` (a generic alias without arguments) | 'Type requires static arguments: B' | the same | not run | R-18 |
| `SkAliasExtendsTuple`, `SkTupExcl`, `SkTupBound`, `SkTupComp`, `SkTupCatch` | MatchError or ClassCastException | 'Type alias P stands for (ZZ32, ZZ32), which is not a trait type.' | refused the same (the test) | R-18 |
| `SkAliasDup`, `SkAliasTraitSame`, `apidup/SkDupUse` | accepted | 'Type A is already declared.' | refused the same (the tests) | R-18 |
| `SkNoAlias`, `SkNoAliasP` (extends, excludes, comprises, a bound, a `where` bound, a catch clause, no alias) | | 'SkNoAlias 13 16', as old | prelude 'SkNoAliasP 13 16', as old; one library 'SkNoAlias 13 16' | walk 'SkNoAlias 13 16', prelude 'SkNoAliasP 13 16' |
| `SkTraitDup` (two traits of one name) | | 'Type A is already declared.' | not run | the same |

The diff holds no mutable variable, field, atomic block or write into a library's state; the direct runs were at `FORTRESS_THREADS=1` and the harness runs at 4. The diff changes no code of walk (`interpreter/`), so no `compiler_tests/` program was run old against new under walk.

## The drift check

The places of the rung's diff that decide something, against the five kinds (a value's representation or a boxing; a mangled name or a naming-table entry; a dispatch arm or the declaration that a call or a read runs; a class-loader rewrite; a `builtinPrimitive` binding's code): none. After the phase an alias's name lives only in an api's declarations, kept and expanded, and its index (`IndexBuilder.scala:188`); its readers are `TraitTable.findDeclared`, which skips it, `TypeWellFormedChecker` (an api's alias, `:280`), `TypeAnalyzer.scala:716` (the team's expansion in the checker's normalisation, unreached since every type reaching the checker is expanded: no run shows it reached), and, by my fix, `STypesUtil.uberInheritedMethods`, which reads it through `TypeAliasExpander.instance`, the expansion's own instantiation, so the type an alias stands for is decided in one place. `grep -rln TypeAlias` over `compiler/codegen/` and `runtimeSystem/` prints nothing: no layout, mangled name or dispatch arm keeps an alias's name (P-197: an alias makes no new type).

## The curator's three criteria

- **Speed.** The expansion is one pass over each unit, a hash look-up for each trait type (`TypeAliasExpander.alias`); the count stage's checker took 1m34.3s on the change against 1m40.8s on the base, tables equal; the finish-up's profile found the expander in 4 of 7,819 samples. My fixes add a type test for each element of a list of trait types, a hash-set insert for each type declaration of a unit, and a case met only by an alias: nothing that a program without an alias pays beyond one pass.
- **Smallest.** The patch is the finished probe's; the rung's steps add two test cases, one program and its api. My fixes are 8 lines of `STypesUtil.scala` and 96 of `TypeAliasExpander.java` (`git diff --stat 69da0c797b HEAD -- ProjectFortress/src`: 100 insertions, 4 deletions) (one helper shared by the expansion and the disambiguator, the four overrides that a cast of the generated visitor needs, one check called for both kinds of unit); nothing over-engineered.
- **Correct.** With the fixes, yes: every top-level alias expands on both paths, as `TypeAliasExpansion`, `TypeAliasImported` and my programs show, and the misuses that the text makes static errors are refused, not crashes or silent acceptances. The export comparison after expansion is the one known departure, row R-1536, for rung A2 (fork X21).

## Where I differ from the worker's account

- REPORT.md, "The drift check's places", says that after the phase no phase meets an alias in a component, and record.md's first finding that "no later phase ... meets an alias": true, but the disambiguator, an earlier phase, met one in an extends clause and crashed (finding 1); record.md now says so (`7ba157e58f`, `2ba5c2ca52`).
- The worker's decisions 1 to 7 stand as written; I took none back.

## Points to report

- The worker's eight points stand, with the evidence in its result and REPORT.md.
- **A path outside the section:** `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:2176-2183` (`uberInheritedMethods`), finding 1's fix. It is a file of rung Z in this run at other declarations (Z's hunks at the base's `:38`, `:126-140` and `:189-210`); `git apply --check --include='*STypesUtil.scala'` of Z's `size-conditions.patch` on this branch's head passes. Reversible; it holds nothing.
- **The count stage's tables and the checker's timing:** run by me on the base and the worker's head, above.
- **Each open row that cites a file of the patch:** as the worker lists them; `STypesUtil.scala`, which my fix adds (`ledger.py find --open --all --cites .../STypesUtil.scala`): R-307 (inference of a `bool`, `dim` or `unit` parameter), R-1465 (a written static argument against its bound), R-853 (specificity by a `Bottom` instance), R-1306, R-1307, R-1308 and R-1492 (which declaration a compiled call runs), R-1479 (the check for intermediate nodes); each is another construct than the gathering of inherited methods through an alias, so each stays (P-180; fork X3).

## For the gather

- The new tests and the three suite-list lines are on the branch; R-18 closes with `TypeAliasExpansion` as record.md says.
- No new row: each of my findings is fixed here (home 1).
