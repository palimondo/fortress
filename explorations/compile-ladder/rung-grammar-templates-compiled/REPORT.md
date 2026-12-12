<!-- Climb batch 41, rung A: the grammar's templates under the compiled checker, and the expansion's parentheses (R-1063, R-1441, R-291, R-1202, R-290, R-1177), on the base 76ef521a45. -->

# Rung A: the grammar's templates under the compiled checker, and the expansion's parentheses

- **problem**: the APL program's two compiled walls before C4's, R-1063 and R-1441 (F-491; the probe's answer, `explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md:5-13`).
- **spec**: `Specification/advanced/domain-specific-languages.tex:15-16`, a stub that defers to the FOOL 2009 paper (`fool09`); the rule that the lost parentheses tripped is the tight juxtaposition's, `Specification/basic/operators/juxtameaning.tex:157-163` ("It is a static error if either the argument is not parenthesized").
- **precedent**: the disambiguator's skip of a grammar, `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:321`; `makeInParentheses`' other cases, each a copy marked `true` (`ProjectFortress/src/com/sun/fortress/nodes_util/ExprFactory.java:1777-1991`); a gap's value taken by `tid.accept(Transform.this)`, as `renameId` takes it (`ProjectFortress/src/com/sun/fortress/syntax_abstractions/phases/Transform.java:399-400`).
- **deviation**: none.
- **historical**: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala:69`, `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:2379`, `ProjectFortress/src/com/sun/fortress/nodes_util/ExprFactory.java:1979`, `ProjectFortress/src/com/sun/fortress/syntax_abstractions/phases/Transform.java:122`.

Worker: one launch. The worktree was seeded from `/home/user/fortress-base41` (exit 0, no warning: the base build's commit `734c73269f` differs from the base only under `explorations/`).

## 1. What changed and why

Four commits, one row each, each with its test:

| commit | row | file and member | change |
|---|---|---|---|
| `cf3469634a` | R-1063 (with R-1202's case) | `TypeWellFormedChecker.scala`: `walk` (`:477`) and its `parameterTypeSpans` finder (`:69`); `STypesUtil.scala`: `assertAfterTypeChecking`'s `outFinder` (`:2379`) | each leaves a `GrammarDecl` as it is, as the disambiguator does; a template is checked where it expands |
| `e321abaa76` | R-1441 (with R-291's case) | `ExprFactory.java`: `makeInParentheses`' `forTemplateGapExpr` (`:1978-1981`); `Transform.java`: `forTemplateGapOnly` (`:556-559`) | the gap that a template writes in parentheses is marked so at the template's parse, and its value is given in parentheses at the expansion |
| `e76f670ea5` | R-290 | `ExprFactory.java`: `makeInParentheses`' `for_SyntaxTransformationExpr` (`:1983-1987`); `Transform.java`: `defaultTransformationNodeCase` (`:660-663`) | a template's use written in parentheses is marked so at the parse, and its expansion is given in parentheses |
| `23a8cdb106` | R-1177 | `Transform.java`: `forVarRef` (`:122-128`) | an `Id` gap inside a `VarRef` is substituted by its value, the use site's name, which the template's own binders do not rename |

**R-1063.** Under the one library, three of the compiled checker's walks of an api went into its `grammar` declarations, where the generated `Walker` rebuilt an `Id` gap (`TemplateGapId`, null `apiName`) as a plain `Id` and crashed (F-492). Each now leaves the declaration as it is. With it, R-1202's typed function expression in a template compiles and runs (the api is no longer checked with the template's unbound `ZZ32`), and R-291's crash in `outFinder` is gone.

**R-291 needs R-1441's fix too.** R-291's template `<[ (userDouble(a)) ]>` writes its gap in parentheses as a call's argument. With R-1063's fix alone the checker refuses it, 'Argument to function must be parenthesized.' (section 2, the run `step1`), since the gap's parentheses are lost: the probe ran its tests on a tree built with both fixes (its REPORT, section 1, "The loop"). So R-291's case went into `GrammarApiTemplatesUse` with R-1441's commit, and R-1063's commit holds the binder, R-1202's case and the numeral coercion.

**R-1441.** As the probe traced (F-493): `ExprFactory.makeInParentheses` gave a `TemplateGapExpr` an `ExprInfo` without the parenthesized flag, and `Transform.forTemplateGapOnly` returned the gap's value as it was, so `(fn x => (b))((e))` arrived as `(fn x => (b)) e` and the checker's rule for an applied function expression did not fire. Both places now keep the parentheses.

**R-290.** Traced on step 2's tree with three programs (section 4): `<[ (a) ]>` as a function's argument compiles once R-1441's fix is in (its gap is written in parentheses); `<[ 42 ]>` at `same((bare⦇ ⦈))` and at `same(bare⦇ ⦈)` is refused. The site: `makeInParentheses` returned a macro use (`_SyntaxTransformationExpr`) unmarked (`ExprFactory.java:1983-1985` on the base), so a use written in parentheses lost them, and the expansion put the template's value in its place unparenthesized. Both places now keep them. The probe's report that `<[ (a) ]>` at `println(parp⦇ k ⦈)` stays refused with R-1441's patch came from the analyzed cache, NEW-A-1 below: the same program compiles on a cold cache and is refused when the api's entry is read back.

**R-1177.** `Transform.forVarRef` looked a `VarRef`'s id up in the hygiene environment and never substituted a gap inside it; the `TemplateGapId` stayed in the tree and crashed the next walker, on both paths. It now takes the gap's value, as `renameId` does for a parameter gap (`Transform.java:399-400`), and leaves that value out of the hygiene lookup: the value is a name of the use site, and the paper's hygiene renames only the bindings that a macro introduces ("Fortress macros are hygienic, meaning any bindings introduced by a macro are fresh", §5.3, `research/extracts/growing-a-syntax.md:97-98`). The test's second case pins it: `<[ ((fn k => (sameZZ32 n))(0)) ]>` at `shadowv⦇ k ⦈` reads the program's `k`, 42, not the template's binder.

## 2. The tests: failing, then passing

Each test is in `ProjectFortress/one_library_tests/`, since under the prelude R-288 stops any grammar first.

**R-1063, `GrammarApiTemplatesUse.test`** (compile, link, run, `run_out_contains=BOUND`): the binder `over i <- 7#1 do bound(i) end`, R-1202's `lamp⦇ k ⦈ = 31`, and `s: Small = 5` through the api's numeral coercion, for the finder.

    $ echo "Expected failure: on the base's code (this tree's seeded build of the base, before any edit is built), GrammarApiTemplatesUse.test's compile case fails with 'IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null', link and run fail behind it: FAILURES!!! Tests run: 3, Failures: 3"
    $ FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base1063 ProjectFortress/one_library_tests GrammarApiTemplatesUse.test
     UNEXPECTED exception
    java.lang.IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null
    FAILURES!!!
    Tests run: 3,  Failures: 3,  Errors: 0

That run held R-291's case too. Once R-291's case was moved out (section 1), the test as committed ran on the old code (`FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base41 <tree>/tmp/.../old-caches-one junit <tree>/ProjectFortress/one_library_tests/GrammarApiTemplatesUse.test`, the private folder a copy of the base build's `caches-one`), after the echoed line "Expected failure: on the base's code (old-fortress.sh, base build /home/user/fortress-base41), the revised GrammarApiTemplatesUse.test's compile case fails with 'IllegalArgumentException: Parameter 'apiName' …', link and run behind it: FAILURES!!! Tests run: 3, Failures: 3":

    java.lang.IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null
    FAILURES!!!
    Tests run: 3,  Failures: 3,  Errors: 0

**R-1441, `GrammarParenGapUse.test`** (compile, link, run): `bindv x:Id gets e:Expr inv b:Expr endv => <[ (fn x => (b))((e)) ]>`, `twice(3) = 8`. With R-1063's fix built and nothing of R-1441's (step 1b), after the echoed line "Expected failure: with R-1063's fix alone built, the revised GrammarApiTemplatesUse.test passes its three cases (BOUND, PASS), and GrammarParenGapUse.test's compile case fails with 'Could not determine all parameter types of function expression.' at GrammarParenGap.fsi:1:2-66, link and run behind it: FAILURES!!! Tests run: 6, Failures: 3":

    $ FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh step1b ProjectFortress/one_library_tests GrammarApiTemplatesUse.test GrammarParenGapUse.test
    ProjectFortress/one_library_tests/GrammarParenGap.fsi:1:2-66:
        Could not determine all parameter types of function expression.
    . run ProjectFortress/one_library_tests/GrammarApiTemplatesUse (2397ms) BOUND
    Tests run: 6,  Failures: 3,  Errors: 0

The first step-1 run (`step1`, before R-291's case moved) failed another way: `GrammarApiTemplatesUse.fss:16:18: Argument to function must be parenthesized.`, R-291's template behind the lost parentheses (section 1).

**R-291's case, `GrammarApiTemplatesUse.test` with `dblp⦇ k ⦈ = 42`**, red on step 1's tree, after the echoed line "Expected failure: on step 1's tree (cf3469634a, built), with the test components' entries removed from caches-one, GrammarApiTemplatesUse.test with R-291's template (userDouble(a)) fails its compile with 'Argument to function must be parenthesized.' at GrammarApiTemplatesUse.fss:16:18, link and run behind it: FAILURES!!! Tests run: 3, Failures: 3":

    $ FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh step2red2 ProjectFortress/one_library_tests GrammarApiTemplatesUse.test
    ProjectFortress/one_library_tests/GrammarApiTemplatesUse.fss:16:18:
        Argument to function must be parenthesized.
    Tests run: 3,  Failures: 3,  Errors: 0

A run before it (`step2red`) gave 'Failures: 2': its run case passed on the jar that step 1b's link had left in `caches-one`, since `junit.sh` removes a named component's entries from `default_repository/caches` only (section 9, form).

**R-290, `GrammarWholeTemplateUse.test`** (compile, link, run): `same(parp⦇ k ⦈) = 42` for `<[ (a) ]>` and `same((bare⦇ ⦈)) = 42` for `<[ 42 ]>`. **R-1177, `GrammarIdGapReadUse.test`** (compile, link, run): `readv⦇ k ⦈ = 42` for `<[ (sameZZ32 n) ]>` and `shadowv⦇ k ⦈ = 42` for `<[ ((fn k => (sameZZ32 n))(0)) ]>`. Both on step 2's tree, after the echoed lines "Expected failure: on step 2's tree (e321abaa76, built), GrammarWholeTemplateUse.test's compile case fails with 'Argument to function must be parenthesized.' at GrammarWholeTemplateUse.fss:10 and :11, link and run behind it (3 failures)" and "Expected failure: on step 2's tree (e321abaa76, built), GrammarIdGapReadUse.test's compile case fails with 'IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null', link and run behind it (3 failures); together FAILURES!!! Tests run: 6, Failures: 6":

    $ FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh red45 ProjectFortress/one_library_tests GrammarWholeTemplateUse.test GrammarIdGapReadUse.test
    ProjectFortress/one_library_tests/GrammarWholeTemplate.fsi:1:1:
        Argument to function must be parenthesized.
    java.lang.IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null
    Tests run: 6,  Failures: 6,  Errors: 0

R-290's refusal is placed at the api's line 1, not at the use site as the echoed line said: an error inside an expansion is reported against the grammar's api (R-213); its one error is `<[ 42 ]>`'s (section 4).

**Passing**, last run after the last change of code (`23a8cdb106`, built):

    $ FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh step5 ProjectFortress/one_library_tests OneLibraryComponents.test GrammarApiTemplatesUse.test GrammarParenGapUse.test GrammarWholeTemplateUse.test GrammarIdGapReadUse.test
    . run ProjectFortress/one_library_tests/GrammarIdGapReadUse (1290ms) PASS
    OK (26 tests)

and in `ant testOneLibrary` on the same code (section 6). Under walk, from `ProjectFortress/one_library_tests` (`bin/fortress P.fss`): `GrammarApiTemplatesUse` prints `BOUND`, `PASS`, rc=0 on the base and on step 1; on the final code `GrammarIdGapReadUse` prints `PASS`, rc=0, where the old code (`old-fortress.sh … GrammarIdGapReadUse.fss`) dies, 'Exception in thread "main" java.lang.IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null', rc=1; `GrammarWholeTemplateUse` prints `PASS` on both.

## 3. The APL program compiled

`explorations/compile-ladder/plan-41/probes/composition/run3.sh /home/user/fortress-grammar-templates-compiled a` on step 2's tree (`e321abaa76`): the APL program links (`== link MicroGptAplQuick`, rc=0) and runs past its loader and corpus checks to R-1435, K's wall:

    loader: max |P - P0| over 4192: diff 0.0 PASS
    corpus: max |row - golden| over documents 0..15: diff 0.0 PASS
    FAIL: Can't assign indexed with bounds ([0,1,2,3,... 15] BY [0,1,2,3,... 15])
    rc=1 secs=54

C4 stops at the same message (R-1435) and C5 at R-1436 ('Unable to read serialized data for MicroGpt?$juxtaposition…'), as on the base. On the final code (`23a8cdb106`, `run3.sh <tree> final`) the same: the APL program's link rc=0, its loader and corpus checks `PASS`, then 'FAIL: Can't assign indexed with bounds ([0,1,2,3,... 15] BY [0,1,2,3,... 15])', 'rc=1 secs=49'.

## 4. R-290, traced

On step 2's tree, programs over `GrammarWholeTemplate`'s api, each compiled with `FORTRESS_LIBRARY=one bin/fortress compile` in a private copy of `caches-one` (`tmp/…/r290/`), in two orders:

| program | form | the api parsed in the same JVM | the api's entry read back from the caches |
|---|---|---|---|
| `W290A` | `assert(same(parp⦇ k ⦈), 42, "a")`, `<[ (a) ]>` | rc=0 | 'W290A.fss:7:23: Argument to function must be parenthesized.' |
| `W290D` | `println(parp⦇ k ⦈)`, `<[ (a) ]>` | rc=0 | 'W290D.fss:6:19: Argument to function must be parenthesized.' |
| `W290B`, `W290C` | `same((bare⦇ ⦈))`, `same(bare⦇ ⦈)`, `<[ 42 ]>` | refused: `GrammarWholeTemplateUse`'s one error in the run `red45` (section 2), 'GrammarWholeTemplate.fsi:1:1' | 'GrammarWholeTemplate.fsi:1:1: Argument to function must be parenthesized.' |

The position of each refusal tells the case: the `<[ (a) ]>` refusals stand at the gap's value `k` in the use (`:7:23`, `:6:19`), and `<[ 42 ]>`'s at the template's numeral (`fsi:1:1`). `fortress grammar -out` of `W290D` with the api's entry read back shows the value as `(VarRef @…W290D.fss:6:19 _info=(ExprInfo) … _text="k")`, unparenthesized, where `W290A`'s entry from its first compile holds `_parenthesized=true` for it. So the `<[ (a) ]>` refusals are the analyzed cache's (NEW-A-1, section 5), and `<[ 42 ]>`'s is R-290's own site, the macro use's lost parentheses.

## 5. The analyzed cache drops a template gap's info (NEW-A-1)

`NodeReflection.getPrintableFields` gives a `TemplateGap` only the fields that its class declares (`ProjectFortress/src/com/sun/fortress/nodes_util/NodeReflection.java:224-238`), so the printer writes no `_info` for a gap, and the reader gives it `makeExprInfo(span)` (`:106-120`). The api's entry shows it: `_node=(TemplateGapExpr _id=(Id @1:18 _info=(SpanInfo) _text="a"))`, no `_parenthesized`. So a gap written in parentheses keeps them only where the api is parsed in the JVM that expands it. Two copies of `GrammarParenGapUse.fss`, `PG1` and `PG2`, compiled one after the other in one caches folder:

    == PG1
    rc=0
    == PG2
    …/warm/GrammarParenGap.fsi:1:2-66:
        Could not determine all parameter types of function expression.
    rc=255

In one JVM (`fortress junit` of a `.test` with `tests=PG1 PG2`) both compile: the repository keeps the api in memory. So no gated test shows it, and the APL program's quick check, compiled in a fresh folder as `mg-compiled.sh` and `run3.sh` lay it out, is not affected; a second program that expands the APL grammar in a later JVM over the same caches is. A scratch copy of `NodeReflection.java` that adds `AbstractNode`'s `_info` to a gap's printable fields (two lines), compiled ahead of the build on the class path, compiles both `PG1` and `PG2` (rc=0, rc=0), and the api's entry then holds `_info=(ExprInfo _parenthesized=true)` for each gap. That fix reaches past the members that this rung's section names (fork X3), so it is not made here: NEW-A-1 in `record.md`, a settled fix for the batch after.

## 6. Suites, stages, timing

All on the final code, `23a8cdb106`:

- `ant testQuick`: 'BUILD SUCCESSFUL', 'Total time: 14 minutes 9 seconds'; compiler 'Tests run: 2094, Failures: 0, Errors: 0', library 'Tests run: 86, Failures: 0', othercompiler 'Tests run: 263, Failures: 0'.
- `ant testOneLibrary`: 'BUILD SUCCESSFUL', 'Total time: 7 minutes 44 seconds'; 'Tests run: 232, Failures: 0, Errors: 0', the four grammar tests among them.
- `ant testSystem`: 'BUILD SUCCESSFUL', 'Total time: 8 minutes 52 seconds'; shards 249, 271, 252 and 266 tests, 'Failures: 0, Errors: 0' each (1,038).
- `ant testOnly -DtestPattern=SyntaxAbstractionJUTest`, the misc track's grammar test (its `ForUse.fss`) and the class beside it: 'Tests run: 1, Failures: 0' and 'Tests run: 17, Failures: 0'.

**The count stage** (`explorations/coordinator/tools/checker-count/run.sh tmp/rung-grammar-templates-compiled/checker-count-postedit.txt tmp/rung-grammar-templates-compiled/cc-post`, on `23a8cdb106`): `#total 0`, `#locations 0`, `#crash none`, every api 0. `diff` against the last landed gate's `explorations/compile-ladder/climb-batch-40b/gate/checker-count.txt` prints nothing.

**The distance stage** (`explorations/coordinator/tools/distance/run.sh tmp/rung-grammar-templates-compiled/distance-postedit.txt tmp/rung-grammar-templates-compiled/dist-post`, started at 06:41 UTC on `23a8cdb106`, with no change of code after it): `#total 0`, every `#kind` 0, `#crash none`, '#seconds 172 FortressLibrary 117'. `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-40b/gate/distance.txt tmp/rung-grammar-templates-compiled/distance-postedit.txt` prints 'DISTANCE SAME   0'. `dist-post/errors.tsv` holds its header line only, as `explorations/compile-ladder/gate/distance-sites.tsv` does: no site moved, by row or by class.

**The checker's timing** (P-148; compiler.md, "The checker's time"). The same command, `time explorations/coordinator/tools/checker-count/run.sh <out> <scratch>` under `nice -n 19`, in this worktree: `base` before any edit was built (the seeded base build, at 05:08 UTC, load 9.86), `change` on `23a8cdb106` (06:00 UTC, load 5.04). Machine: nproc 4, 'Intel(R) Xeon(R) Processor @ 2.30GHz', cpu family 6, model 173, cpu MHz 2300.000, booted 2026-12-12 02:08:46, OpenJDK 25, `FORTRESS_THREADS=1`.

| run | real | user |
|---|---|---|
| base | 129.7 s | 131.8 s |
| change | 80.3 s | 125.6 s |

No slowdown; the difference is the load. The two tables are equal (`diff` prints nothing), and the two `run.txt` files are equal once each run's scratch path and the tree path are replaced by one word (34 lines each, `diff` prints nothing).

**The second pass.** A JFR profile of the same checker run (`-XX:StartFlightRecording=…,settings=profile` on the count stage's `java` line, scratch caches): 4,203 samples. `jfr view hot-methods`' top frames: `Walker.walkCases7$` 7.6 %, `BoxesRunTime.equals2` 4.3 %, `Walker.walkCases5` 4.0 %, `walkCases4` 3.4 %, `walkCases0` 3.4 %, `ASTGenHelper$.scalaify` 3.3 %, `List.prependedAll` 3.0 %. By the walking class, of the 2,745 samples in a `Walker`: `STypesUtil`'s `paramWalker` (`clearStaticParams`, `insertStaticParams`) 639, `staticReplacer` (`staticInstantiation`, rung C's) 410, `replacer` (`liftSubstitution`) 375, `TypeAnalyzer`'s `normalizer` 284. The rung's three walks: `outFinder` 36 samples (0.9 %), `TypeWellFormedChecker` 18 (0.4 %). No gain within the rung's members, so the pass changed nothing: no `pass` run, and `change`'s results stand for it.

## 7. The team's programs, old against new

- **The team's grammar programs under walk**: all seventeen `ProjectFortress/syntax_abstraction_tests/*Use.fss`, `ForUse`, `CaseUse` and `GeneratorClauseUse` among them, run on the old code (`old-fortress.sh /home/user/fortress-base41 <private caches> P.fss`) and on this tree's (`bin/fortress P.fss`), each under `timeout -k 5 120`, from that folder. Exit codes the same (fourteen 0; `SXXGrammarExtendsNonExistingGrammarUse` and `SXXSyntaxGrammarImportsUse` 255, `SXXKeywordNotIdUse` 1, on both), and every output the same once Rats!'s lines are cut (`diff` prints nothing), on step 2's code (`e321abaa76`). On the final code (`23a8cdb106`) twice: in the tree's caches, whose entries `SyntaxAbstractionJUTestAll` had just written on the same code, the outputs differ only by the blank lines that Rats! prints when it generates a parser (`diff -B` prints nothing); from an empty private caches folder (`FORTRESS_CACHES`, the script's `fresh` mode), every output and exit code is the same as the old code's (`diff` prints nothing).
- **microGPT's quick checks under walk** (`explorations/coordinator/tools/mg-run.sh <tree>/tmp/rung-grammar-templates-compiled/mg a`): on step 2's code, 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' for each of `MicroGptFlatQuick`, `MicroGptAplQuick` and `MicroGptQuick` ('all 3: secs=128 passed=3 of 3'); on the final code (`tmp/rung-grammar-templates-compiled/mg-final`) the same three verdicts, 'all 3: secs=86 passed=3 of 3 | under P-30's two minutes'.
- **The demos** (`bash tmp/run-demos.sh tmp/demos`, the driver of `compile-ladder/rung-team-demos/REPORT.md`, section 13, on `23a8cdb106`): 'demos: 52 run, 52 reached their end'.
- **The listed programs** (the gate's step 7 on this tree, `explorations/coordinator/tools/suite-compiled/run.sh explorations/compile-ladder/gate/suite-compiled.tsv - tmp/rung-grammar-templates-compiled/listed tmp/rung-grammar-templates-compiled/listed-out`, on `23a8cdb106`): 'LISTED 404 PASS 404 FAIL 0 LEAVES 0 GONE 0' and 'CANDIDATES 0 JOINS 0'. No program leaves the list and none joins it.
- **Step 10's list**: empty. No program of `ProjectFortress/tests/`, `test_library/` or `not_working_library_tests/` imports `FortressSyntax` or declares a grammar (`grep -rl 'FortressSyntax\|^grammar ' ProjectFortress/tests ProjectFortress/test_library ProjectFortress/not_working_library_tests` prints nothing), and the rung's changes reach only a grammar's api and its expansion, so no program outside the list can pass by them.

## 8. Where the fixes belong

The section names the files and members, and fork A1 the way. The precedents, counted:

- **R-1063**: the disambiguator leaves a `GrammarDecl` as it is (`ExprDisambiguator.scala:321`), the one walk over an api of the shared phases that meets a grammar before the checker. The checker's walks of an api that enter a grammar are the three the probe met (its REPORT, section 2, table); `grep -n 'GrammarDecl' scala_src -r` finds no other checker walk that names one, and `IndexBuilder.scala:186` reads the grammar for the api's index only.
- **R-1441 and R-290**: `makeInParentheses` (`ExprFactory.java:1777-1991`) gives each of its 47 expression classes a copy marked parenthesized; the gap and the macro use were the two cases that did not mark theirs. In `Transform.java`, every `for*` method that rebuilds an expression keeps the node's flag with `NodeUtil.isParenthesized(that)` (eight sites: `forVarRef`, `forFor`, `forWhile`, `forAccumulator`, `forExit`, `forLabel`, `forFnExpr`, `forLocalVarDecl`; `grep -n 'NodeUtil.isParenthesized(that)' Transform.java`); the two places that put a value in a node's place, `forTemplateGapOnly` and `defaultTransformationNodeCase`, now keep it too.
- **R-1177**: `renameId` takes a gap's value by `tid.accept(Transform.this)` and extends no hygiene binding for it (`Transform.java:396-410`); `forVarRef` now does the same.

The ways the language and the implementation offer, and the ones taken, are under "Decisions".

## 9. Points to report

- **Each row's fix as made**: the table of section 1.
- **Each test, failing on the base and passing after**: section 2. No expected failure was promoted: no `XXX` test names these rows (`git ls-files 'ProjectFortress/*XXX*' | grep -i 'grammar\|template'` prints nothing).
- **The APL program's quick check compiled on the one library**: links, and its first failure is R-1435 at its first step, past its loader and corpus checks (section 3).
- **The team's grammar programs under walk, before and after**: the same, seventeen of seventeen (section 7).
- **The count's and the distance's tables against the last landed gate's, and the checker's timing**: section 6.
- **Rows that turned out not to be small**: none of the section's six. Behind R-1441 the analyzed cache drops a template gap's parentheses, a gap of its own in a file outside the section, NEW-A-1 (section 5).
- **Open rows that cite a file the rung edited**, each staying (P-180; fork X3: the rung fixes no row beyond its section's):
  - `TypeWellFormedChecker.scala`: R-776 (a nested call's ill-formed result type reported at the inner call) and R-1010 ('F is not in the kind env' on an unapplied generic reference): not grammars, outside the section.
  - `STypesUtil.scala`: R-307, R-470, R-853, R-1306, R-1307, R-1308, R-1436, R-1458: R-470, R-1436 and R-1458 are rung C's; the others are the checker's inference, specificity and the code generator's dispatch, outside the section.
  - `ExprFactory.java`: R-693 (walk's rewrite of an object expression's static parameters, `ExprFactory.java:1127`): walk's, outside the section.
  - `Transform.java`: R-201 and R-204 are `POSITIVE-VERIFIED` and stay true (a gap-bound binder is not gensymmed; hygiene renames a template's own binders).
- **Sentences of the specification made false**: none. The chapter is a stub that defers to the paper (`Specification/advanced/domain-specific-languages.tex:15-16`); `grep -rn '~<row>' Specification --include=*.tex` for 1063, 1441, 291, 1202, 290 and 1177 prints nothing; no Appendix I entry names a grammar's template (`grep -n -i template Specification/appendices/changes.tex` finds only a sentence on Scala's self type, `:4532`).

## 10. Decisions

1. **R-1063 by the three walks' skip of a grammar** (fork A1). Not taken: a case for a template gap in the generated `Walker` (`astgen/ScalaAstGenerator.java`), which reaches every walker and still checks a template before its expansion, the source of R-1202's 'Unbound type'; a `TemplateGapId` with non-null fields, which keeps that check.
2. **R-291's case committed with R-1441's fix, in `GrammarApiTemplatesUse`.** Evidence: step 1's run, 'Argument to function must be parenthesized.' at its line. Not taken: the case in R-1063's commit, whose test would then fail on its own commit; the case in `GrammarParenGapUse`, which the section does not name for R-291.
3. **R-1441 in the expansion** (fork A1). Not taken: the checker accepting an unparenthesized argument from a template, against `juxtameaning.tex:157-163`; the grammar's text, which has no spelling that survives (the probe's REPORT, section 7).
4. **NEW-A-1 reported, not fixed** (fork X3). Its fix is in `NodeReflection.getPrintableFields`, outside the section's files and members; a scratch build of the two-line fix shows it works (section 5). Not taken: the fix in this rung. And R-1441 closes with its test, NEW-A-1 holding the cache's case: the cache's loss is its own gap, at its own site, and reaches every template gap's info, not only R-1441's (records.md, "A new gap gets a new row"). Not taken: R-1441 kept open with its claim narrowed to a later JVM.
5. **R-290 at the parse and the expansion of a macro use.** Not taken: every expansion put in parentheses, which would mark a use that its text does not parenthesize and can change walk's reading of a postfix operand (`Evaluator.java:1215`); a change of the parser's `Parenthesized` rule (`DelimitedExpr.rats:207-209`), which would rebuild the parser for one node class that `makeInParentheses` already handles; the checker's `toMathItem`, against the rule.
6. **R-290's test asserts through a program's own function, `same`**, so that each value is asserted; the probe's `println` form prints and asserts nothing.
7. **R-1177 leaves a gap's value out of the hygiene lookup.** Evidence: the paper's hygiene renames the bindings a macro introduces (`research/extracts/growing-a-syntax.md:97-98`), and a gap-bound binder is not gensymmed (R-201, `renameId`). Not taken: the value looked up in the hygiene environment after substitution, which lets a template's own binder of the same text capture it (the test's `shadowv` case would read 0); the substitution in the template parser.
8. **`GrammarParenGapUse` asserts `twice(3) = 8`**, as the section gives it, not the probe's `twice(20) = 42`.
9. **The checker's second pass changes nothing**: the profile puts the rung's walks at 1.3 % of the samples, and the hot walkers are other declarations of `STypesUtil.scala`, one of them rung C's (section 6).
10. **The base's timing run in this worktree before the first build**, whose build was the base build's copy, not in `/home/user/fortress-base41`, where the brief allows only `old-fortress.sh`.
11. **Step 10's list empty** (section 7).

No decision of the curator covers 2, 5 to 8, 10 and 11; they follow the section and the tree as cited.

## 11. Defects and their homes

- **R-1063**: home 1, `GrammarApiTemplatesUse.test` (`cf3469634a`).
- **R-1202**: home 1, `GrammarApiTemplatesUse.test`'s `lamp` case (`cf3469634a`).
- **R-1441**: home 1, `GrammarParenGapUse.test` (`e321abaa76`).
- **R-291**: home 1, `GrammarApiTemplatesUse.test`'s `dblp` case (`e321abaa76`).
- **R-290**: home 1, `GrammarWholeTemplateUse.test` (`e76f670ea5`).
- **R-1177**: home 1, `GrammarIdGapReadUse.test` (`23a8cdb106`); walk too.
- **NEW-A-1**, the analyzed cache drops a template gap's info: home 3, a ledger row with reproducer `none` and the commands in its notes. A rule settles it (the program checks on a cold cache), but no gated test can show it: the suites compile each track in one JVM, whose repository keeps the api in memory (section 5).
- **R-202** (a name read through an `Id` gap as the whole template or parenthesised): its consequence "a sub-language's reference must be one grammar alternative per name" is false now that a juxtaposed read works (`GrammarIdGapReadUse`); its two parse failures are in the template parser, which the rung does not touch. Its whole new line is in `record.md`. On the final code under walk, the row's probe (`explorations/apl/v1-probes/q02b_g.fsi` from history, with a use `println(qbare⦇ x ⦈)`) still fails: 'MacroError: Could not parse ' <!@#$%^&*<Id n >*&^%$#@!>  '' … 'Parameter 'text' to the IdOrOp constructor was null', rc=1. R-1177's own probe (`q03_g.fsi` and `q03_ref.fss` from history), which died on the old code with the `apiName` crash, rc=1, now reads its names: its cases a to d print 41, 2, 41 and 7, rc=0; its case e, `qref⦇ v ← 1 ⋄ v ← 2 ⋄ v ⦈`, is refused, 'Variable v is already declared.', since its expansion nests a parameter `v` in the reach of another (`Specification/basic/declarations.tex:533`, "No other shadowing is permitted in a Fortress program"), a right refusal.

## 12. Commands, rules for the skills, questions

**Commands worked out.**
- The old code on a one-library test: `cd ProjectFortress && FORTRESS_LIBRARY=one FORTRESS_THREADS=4 ../explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base41 <tree>/tmp/<dir>/old-caches-one junit <tree>/ProjectFortress/one_library_tests/X.test`, the private folder first made as a copy of the base build's `default_repository/caches-one` (the probe's REPORT, section 11).
- A tree after the grammar phase: `FORTRESS_LIBRARY=one FORTRESS_CACHES=<caches> bin/fortress grammar -out <file>.tfs P.fss`; the dump writes `_parenthesized=true` in an `ExprInfo` that holds it. Where the component's analyzed entry is up to date, the command writes that entry, later phases included.
- A JFR profile of the count stage's checker: its `java` line (`checker-count/run.sh:95-97`) with `-XX:StartFlightRecording=filename=<f>.jfr,settings=profile` and a fresh `-Dfortress.caches`, over the classes that a count run compiled into its scratch; then `jfr view hot-methods <f>.jfr`, and `jfr print --events jdk.ExecutionSample --stack-depth 128` grouped by the first frame outside `scala_src.nodes`, `scala.`, `java.` and `com.sun.fortress.nodes.`.

**Rules for the skills.**
- Under `FORTRESS_LIBRARY=one`, `junit.sh` removes the named components' entries from `default_repository/caches` only, so a run case can pass on a jar that an earlier run's link left in `caches-one`; remove the components' entries from `caches-one` before a run that must show a failure (section 2, the run `step2red`).
- A second compile of a grammar program over the same caches can refuse what the first accepted: the analyzed cache drops a template gap's info (NEW-A-1). A comparison of grammar programs runs each from an empty private caches folder, or reports where the api's entry came from.

**Questions for the curator**: none. NEW-A-1 has one fix that the code and the tests settle (`record.md`), work for the batch after; the `junit.sh` item is a question of the tools' form, for the coordinator.

## 13. Revival change

See `record.md`, "Revival change".

## 14. For FACTS, the skill writer, and the record's form

In `record.md`.
