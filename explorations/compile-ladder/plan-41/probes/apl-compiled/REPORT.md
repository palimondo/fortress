<!-- Probe for the curator's next batch, 2026-12-11: the APL program's quick check (explorations/apl/mg, decision D's sized form, P-87) compiled on the one library, wall by wall, on f3a61e53ab: R-1063's cause and its fix with its test, R-1441's cause and its fix with its test, R-1435 passed by one vocabulary line; 7 of 7. Nothing lands; the fixes are patches beside this report. -->

# The APL program compiled on the one library

## The answer

- **The APL program's compiled quick check runs 7 of 7**, with walk's differences (1.11e-16, 2.78e-16, 4.44e-16), and its compiled training gives walk's five losses, behind three walls: two passed by fixes (two patches, 4 source files, 9 lines added and 2 changed, each with a one-library test) and the third by one vocabulary line.
- **R-1063's cause:** three of the compiled checker's walks over an api go into its `grammar` declarations, where the disambiguator stops (`ExprDisambiguator.scala:321`, `case _:GrammarDecl => node`). The generated Scala `Walker` has no case for a template gap, so a `TemplateGapId` (an `Id` gap, as `i` in `fn i => b`) matches the `SId` case and is rebuilt as a plain `Id` from the gap's null `apiName` (`scala_src/nodes/FortressAst.scala:643`): the crash. The three walks are `TypeWellFormedChecker.walk` (`TypeWellFormedChecker.scala:475`), its `parameterTypeSpans` finder (`:61`), and the post-typecheck assertion's `outFinder` (`STypesUtil.scala:2374`). **Fix: each skips a `GrammarDecl`**, 2 Scala files, 6 lines (`r1063.patch`), with the test `one_library_tests/GrammarApiTemplatesUse.test`. The same fix compiles and runs R-291's template (a call of the program's function) and R-1202's (a typed function expression) under the one library.
- **The walls in order:**
  1. **R-1063**, the checker crashes on the grammar's api. Fixed by `r1063.patch` (section 2).
  2. **R-1441**, rung N's row for what R-1428's fix left: 'Could not determine all parameter types of function expression.' at `AplMgSyntax.fsi:1:2-66`, in `step` and `adam`. So rung N's fix did not reach the APL program's step and Adam. Cause: the expansion drops the parentheses that a template writes round a gap. So the binding template `(fn n => (r))((e))` arrives as `(fn n => (r)) e`, and rung N's rule for an applied function expression (`impls/Operators.scala:341-348`), which needs a parenthesized argument, does not fire. Fixed by `r1441.patch`: 2 Java files, 5 lines, in the expansion, a phase that both paths run (section 3).
  3. **R-1435**, `m[:] := n` of two matrices: compiled, the bounds compare unequal, 'Can't assign indexed with bounds ([0,…,15] BY [0,…,15]) to differently-sized subarray …', at the batched product `FlatArrays2.fss:128`. This is C4's wall too. Its cause is not traced: three probes show that it is not compiled dispatch of a subtrait's `=` across components, nor from a generic trait extended at a tuple. Passed by one vocabulary line written as `assign` (`r1435-program-hack.patch`), as decision D's probe passed it for C4 (section 4).
- Behind them, nothing: 7 of 7, and the five losses 3.365966947584851 to 3.2208830897506235 (section 5).

## 1. Where and how

- **Tree.** `/home/user/fortress-papl`, seeded detached from `/home/user/fortress-base40b` at `f3a61e53ab` (`explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base40b /home/user/fortress-papl - f3a61e53ab`), on the branch `probe-apl-compiled-2026-12-11`. The script warned that the copied build was the base's (`eaf3b4ebc5`), so `ant compileAll` ran first, then the one library's fourteen jars (`FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh onelib ProjectFortress/one_library_tests OneLibraryComponents.test`: 'OK (14 tests)').
- **The program.** The tree's `explorations/apl/mg` is decision D's sized form: each of the ten files equals `explorations/compile-ladder/plan-40/decision-d/apl/`'s (`cmp`). It is laid out as `explorations/apl/mg` is, in `tmp/`, with `../reference` and `../../run-c` linked. Then: `FORTRESS_LIBRARY=one`, `fortress link MicroGptAplQuick.fss`, `fortress run MicroGptAplQuick`, with a private copy of `caches-one`. `run.sh <tree> [hack]` beside this report does this, for the quick check and the training.
- **The loop.** While finding the walls, each edit was compiled into a scratch class folder put first on the class path (`compiler.md`, "Testing an edit here"). The private caches were a copy of the tree's `caches-one`, made before the build had emptied it: the library's jars do not depend on the edits. At the end, the tree was built with both fixes (`ant compileAll`, 'BUILD SUCCESSFUL'), and the fourteen jars were compiled again ('OK (14 tests)'). The tests and `run.sh` ran on that build (sections 2 to 5).
- **Machine.** 4 CPUs, Intel Xeon @ 2.10 GHz, booted 2026-12-11 04:19:36, OpenJDK 25, `FORTRESS_THREADS=1` (the harness: 4). The load was 13 to 25 from other probes. No time here is a measurement.

## 2. Wall 1: R-1063

**Reproduced** from the row's program (api `Over` with `over i:Id <- e:Expr do b:Expr end => <[ ((e).loop(fn i => b)) ]>`, a program `run(): () = println("PASS")`), with `FORTRESS_LIBRARY=one bin/fortress compile -debug stacktrace OverUse.fss`, rc=1:

    java.lang.IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null
        at com.sun.fortress.nodes.Id.<init>(Id.java:30)
        at com.sun.fortress.scala_src.nodes.SId$.apply(FortressAst.scala:643)
        at com.sun.fortress.scala_src.nodes.Walker.walkCases6(FortressAst.scala:2002)      (the SParam case)
        ... TypeWellFormedChecker.walk(TypeWellFormedChecker.scala:475) ... SApi → SGrammarDecl ...
        at com.sun.fortress.compiler.StaticChecker.checkCompilationUnit(StaticChecker.java:219) ← checkApis(:125)

**The cause, read in the code and the stacks.** `TemplateGapId extends Id` (generated from `astgen/TemplateGapNodeCreator.java`) has only `gapId` and `templateParams`. The `Id` fields that it inherits, `apiName` and `text`, are null. The generated `Walker` (`FortressAst.scala:1590`) has no case for a gap. It reaches a `TemplateGapId` through the parameter's `SParam` case and matches it as `SId`, so it rebuilds `new Id(info, null, null)`. A gap of an abstract class, such as the `Expr` gap `e`, matches no case and passes through. So only a template with a gap of a concrete class, as an `Id` gap, crashes, which is why `<[ e + e ]>` compiled. The checker's walks of an api, at `f3a61e53ab`:

| walk | where | reaches a grammar |
|---|---|---|
| `TypeWellFormedChecker.walk` | `TypeWellFormedChecker.scala:475`, run at `StaticChecker.java:219` and `:281` | always: the row's crash |
| its `parameterTypeSpans` finder | `TypeWellFormedChecker.scala:61`, forced by `numeralTypeWritten` | where the api writes a numeral type, as `NaturalNumeral[\n, r, v\]` in a coercion |
| `assertAfterTypeChecking`'s `outFinder` | `STypesUtil.scala:2374`, run at `StaticChecker.java:277` | always |

Each was met in turn. With the first skipped, the row's program crashes the same way in `STypesUtil$outFinder$1$.walkCases2(STypesUtil.scala:2374)` ← `StaticChecker.checkCompilationUnit(StaticChecker.java:277)`. With the first and the third skipped, `probes/finder/GrammarNumUse.fss` crashes in `TypeWellFormedChecker$finder$1$.walkCases2(TypeWellFormedChecker.scala:61)`; it is a grammar api with an `Id` gap beside `object Wide(z: ZZ)` with a numeral coercion. With all three skipped, it compiles (rc=0). `outFinder` also explains R-291: its `walk` answers `()` where it finds an `OutAfterTypeChecking` node, such as a template's `Juxt`. The rebuilt parent then casts that `()`: 'BoxedUnit cannot be cast to class … AbstractNode'.

**The fix** (`r1063.patch`, against `f3a61e53ab`): `case _: GrammarDecl =>` in `TypeWellFormedChecker.walk`; `if (node.isInstanceOf[GrammarDecl]) node else super.walk(node)` in its finder; `else if (node.isInstanceOf[GrammarDecl]) node` in `outFinder`. A template is checked where it expands, in the program that uses it, as the disambiguator already leaves grammar declarations alone. 2 files, 5 lines added, 1 changed.

**The test** (in the patch, and in `tests/`): `ProjectFortress/one_library_tests/GrammarApiTemplatesUse.test` (compile, link, run, `run_out_contains=BOUND`), over `GrammarApiTemplates.fsi`/`.fss` and `GrammarApiTemplatesUse.fss`. The api's grammar has three alternatives: the row's `Id`-gap binder, R-291's `<[ (userDouble(a)) ]>` naming the program's function, and R-1202's `<[ ((fn (w: ZZ32): ZZ32 => (a) + w)(10)) ]>`. The api also writes `object Small(v: ZZ32)` with a numeral coercion, for the finder. The program asserts the binder's value, `dblp⦇ k ⦈ = 42`, `lamp⦇ k ⦈ = 31`, and `s.v = 5` for `s: Small = 5`, then prints `PASS`.

    $ echo "Expected failure: on the base's code (base build eaf3b4ebc5, whose TypeWellFormedChecker.scala, STypesUtil.scala, Transform.java and ExprFactory.java equal f3a61e53ab's), GrammarApiTemplatesUse.test's compile case fails with 'IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null', link and run fail behind it: FAILURES!!!"
    $ cd ProjectFortress && FORTRESS_LIBRARY=one ../explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base40b <tree>/tmp/old-caches-one junit <tree>/ProjectFortress/one_library_tests/GrammarApiTemplatesUse.test
    java.lang.IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null
    1) …GrammarApiTemplatesUse(…FileTests$CommandTest)junit.framework.AssertionFailedError: compile
    FAILURES!!!
    Tests run: 3,  Failures: 3,  Errors: 0

(`tmp/old-caches-one` was a copy of the base build's `caches-one`.) On the built tree with both patches:

    $ FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh after ProjectFortress/one_library_tests GrammarApiTemplatesUse.test GrammarParenGapUse.test
    . run ProjectFortress/one_library_tests/GrammarApiTemplatesUse (4745ms) BOUND
    PASS
    OK (6 tests)

Walk, same build: `bin/fortress GrammarApiTemplatesUse.fss` prints `BOUND`, `PASS`, rc=0.

**R-291 and R-1202 under the one library** (`probes/templates/`). On the base's code, R-1202's api (`G2.fsi`) is refused on the api, 'G2.fsi:1:10-12: Unbound type: ZZ32' (twice), and R-291's alone (`G3.fsi`) crashes, 'ClassCastException: class scala.runtime.BoxedUnit cannot be cast to class com.sun.fortress.nodes.AbstractNode' in `STypesUtil$outFinder$1$`. Both are compiled with `old-fortress.sh … compile`, `FORTRESS_LIBRARY=one`. With the patch, `G2Dbl`, `G2Lam` and `G3Dbl` link and print `PASS`.

## 3. Wall 2: R-1441

**Met.** With R-1063 fixed, `fortress link MicroGptAplQuick.fss`:

    /…/x/mg/AplMgSyntax.fsi:1:2-66:
        Could not determine all parameter types of function expression.
    File MicroGptAplQuick.fss has 1 error.

This is R-1441's site, and one site, as rung N's skeptic and rung Z counted it. So R-1428's fix (`3b3156b104`) did not reach the APL program's step and Adam, and R-1441 stands. An instrumented copy of `impls/Functionals.scala` printed each refused function expression (scratch only). There are two, the first binding of each APL block: `params=List(B)` (step's `B←≢b`) and `params=List(Mn)` (adam's `Mn←…`), each with `expected=None`. Each is checked at `Operators.scala:350` (`val newFront = checkExpr(front)`), in the tight-juxtaposition case, not at rung N's rule just above it.

**The cause.** Rung N's rule (`impls/Operators.scala:341-348`) rewrites `(fn x => b)(e)` as an application only where the argument is a parenthesized item, `isParenedExprItem(second)`. The grammar writes `<[ (fn n => (r))((e)) ]>`, but the parentheses round the gap `e` do not survive. Two places drop them, at `f3a61e53ab`:

- At the template's parse, `ExprFactory.makeInParentheses` gives a `TemplateGapExpr` a new `ExprInfo` without the parenthesized flag (`ExprFactory.java:1978-1981`, `NodeFactory.makeExprInfo(span)`).
- At the expansion, `Transform.forTemplateGapOnly` returns the gap's value as it is (`Transform.java:541-555`). So the gap's own flag would be lost there too.

So the argument arrives as `(B1×M)+…`, unparenthesized. The function expression is checked alone with no expected type, and refused. A program that writes `(fn x => x)((e))` keeps the flag, which is why R-1441's written form checks. This is R-290's mechanism ("where the expansion loses `isParenthesized` is not located"), located for a gap written in parentheses.

**Reduced** (`one_library_tests/GrammarParenGapUse.fss`): `bindv x:Id gets e:Expr inv b:Expr endv => <[ (fn x => (b))((e)) ]>` and `twice(k: ZZ32): ZZ32 = bindv n gets k + 1 inv n + n endv`. With R-1063's fix only, through the harness:

    $ echo "Expected failure: with R-1063's fix only (the tree's classes with the two Scala files' fix first, Transform.java and ExprFactory.java as at f3a61e53ab), GrammarParenGapUse.test's compile case fails with 'Could not determine all parameter types of function expression.' at GrammarParenGap.fsi:1:2-66, link and run behind it: FAILURES!!!"
    $ cd ProjectFortress && FORTRESS_THREADS=4 <scratch runner> <private caches> junit <tree>/ProjectFortress/one_library_tests/GrammarParenGapUse.test
    /…/one_library_tests/GrammarParenGap.fsi:1:2-66:
        Could not determine all parameter types of function expression.
    FAILURES!!!
    Tests run: 3,  Failures: 3,  Errors: 0

(The scratch runner, section 11's second command, ran `com.sun.fortress.Shell` with `FORTRESS_LIBRARY=one`. Its class path put first a scratch folder holding the two Scala files of `r1063.patch` compiled, and nothing of `r1441.patch`.)

**The fix** (`r1441.patch`): `makeExprInfo(span, true)` for the gap in `makeInParentheses`. `forTemplateGapOnly` gives the gap's value in parentheses where the gap is a parenthesized `Expr` and the value is an unparenthesized `Expr` (`ExprFactory.makeInParentheses`). 2 files, 4 lines added, 1 changed. Passing on the built tree: `GrammarParenGapUse` 'PASS', in the `junit.sh` run of section 2 ('OK (6 tests)'). Walk prints `PASS`, rc=0.

**Walk, since the expansion is shared.** The APL quick check under walk with the patch: 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS', with the base's differences. Three of the team's grammar programs, `syntax_abstraction_tests/ForUse.fss`, `CaseUse.fss` and `GeneratorClauseUse.fss`, print the same under walk on the base build (`old-fortress.sh`) and on the patched build (`diff` of the two outputs, Rats! lines cut, prints nothing).

**Limits.** `makeInParentheses` names 47 expression classes (`ExprFactory.java:1777-1991`) and calls `bug` on any other that reaches its default case. No run met another class, so a gap bound to one, written in parentheses, would stop the expansion (no run shows it). Neither patch reaches R-290's remaining cases. A whole template `<[ (a) ]>` used as `println(parp⦇ k ⦈)` is still refused, 'G2Par.fss:6:17: Argument to function must be parenthesized.', and so is `<[ 42 ]>` at `println((bare⦇ ⦈))` (`probes/templates/G2Par.fss`, `G2Bare.fss`).

## 4. Wall 3: R-1435

**Met.** With both patches, the quick check links (rc=0) and runs:

    loader: max |P - P0| over 4192: diff 0.0 PASS
    corpus: max |row - golden| over documents 0..15: diff 0.0 PASS
    FAIL: Can't assign indexed with bounds ([0,1,2,3,... 15] BY [0,1,2,3,... 15])
     to differently-sized subarray ([0,1,2,3,... 15] BY [0,1,2,3,... 15])

This is R-1435 (`XXXOneLibraryRunMatrixBoundsEquality.test`), and decision D's probe met it next for C4. Its site is the library's subarray assignment, `if a0.bounds = s0.bounds` (`Library/FortressLibrary.fss:2471`), reached from the vocabulary's batched product `(plane(out, p))[:] := (plane(x, p)) (plane(y, p))` (`explorations/apl/mg/FlatArrays2.fss:128`). The training stops the same way. `run.sh <tree>` on the built tree gives both stops.

**What the cause is not.** `Range`'s own `=` at `Range[\I\]` answers `false` (`FortressLibrary.fss:4344`), and `Range2D`'s `=(self, other: Range2D)` compares the two axes (`RangeInternals.fss:248`). So the compiled call runs `Range`'s body where walk runs `Range2D`'s. Three compiled probes of such an overload, each with walk's answers, all `true` (`probes/dispatch/`):

- `FnOverSub.fss`: a trait's `=` and a subtrait's narrower `=`, called at the trait's type in one component.
- `XcMain.fss`: the trait and the call in one component, the subtrait in another.
- `GgMain.fss`: a generic trait `Rg[\T\]` extended at `(ZZ32,ZZ32)` and at `ZZ32`, the call in a generic function of the trait's component.

So it is none of these, and the record's "Not traced" stands. R-1435's siblings, R-1300 and R-481, are the next place to look.

**The hack** (`r1435-program-hack.patch`, a vocabulary line, not a fix): `for p <- 0#a do ignore((plane(out, p)).assign((plane(x, p)) (plane(y, p)))) end`, as decision D's probe wrote C4's line (`plan-40/decision-d/REPORT.md`, section 4). The four `[:] :=` lines over rows (`FlatArrays2.fss:141`, `:146`, `:151`, `:156`) are vectors, and they pass.

## 5. 7 of 7

`bash explorations/compile-ladder/plan-41/probes/apl-compiled/run.sh /home/user/fortress-papl hack`, on the build with both patches:

    loader: max |P - P0| over 4192: diff 0.0 PASS
    corpus: max |row - golden| over documents 0..15: diff 0.0 PASS
    batch 1 step 1 loss 3.365966947584851 vs 3.365966947584851 (7367 ms): diff 0.0 PASS
    step 0 batch 1: max |gradient - golden| over 4192: diff 1.1102230246251565E-16 PASS
    step 0 batch 1: zero gradient entries - 464: diff 0.0 PASS
    step 0 batch 1: max |P after Adam - golden| over 4192: diff 2.7755575615628914E-16 PASS
    batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (335 ms): diff 4.440892098500626E-16 PASS
    VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS

The training (`MicroGptApl`, compiled, same run): step losses 3.365966947584851, 3.4242727838717717, 3.177802125458052, 3.0663556842241975, 3.2208830897506235, walk's five (`plan-40/decision-d/apl/REPORT.md`, section 4). The differences are walk's (the walk run above: 1.1102230246251565E-16, 2.7755575615628914E-16, 4.440892098500626E-16).

## 6. Defects

- **R-1063** (fix 1 in the record's sense, by `r1063.patch` and its test; not landed): cause located, section 2. Draft rewrite below.
- **R-1441** (fix 1, by `r1441.patch` and its test; not landed): cause located, section 3. Draft rewrite below. Its class is the expansion's (parser), not the checker's.
- **R-291, R-1202**: the R-1063 fix compiles and runs their templates under the one library (section 2). Without the selector, R-288 still stops any grammar. Draft notes below.
- **R-290**: located for a gap in parentheses, which `r1441.patch` fixes. Its whole-template cases stand (section 3). Its notes have 10 characters left, so a note needs a rewrite.
- **R-1435**: the third wall, as for C4; not traced; bounded (section 4). Draft note below.
- No new gap: the outFinder and finder crashes are R-1063's own gap, with its message and its place, the api.

## 7. Decisions

- **R-1063 fixed by skipping grammar declarations in the checker's walks of an api**, not by giving the generated `Walker` a case that keeps a template gap (`astgen/ScalaAstGenerator.java`). The skip is the disambiguator's way (`ExprDisambiguator.scala:321`). A walker that keeps the gap would still check a template before its expansion, and that check is wrong: R-1202's 'Unbound type' comes from it, and R-291's crash from the assertion's walk of it. The generator change would reach every Scala walker. No decision of the curator covers it.
- **R-1441 fixed in the expansion**, where the parentheses are lost, not in the checker's juxtaposition rule (to accept an unparenthesized argument from a template) and not in the grammar's text. The checker's rule is the language's: an argument must be parenthesized (`Operators.scala:241-243`). The grammar has no spelling that survives: every gap loses its parentheses, and 'a template cannot expand to a binding' (`AplMgSyntax.fsi`, its house rules).
- **R-1435 passed by a vocabulary line**, measured and not proposed as a change, as decision D's probe did for C4: the brief asked for a cheap hack past each wall.
- **The tests in `one_library_tests/`**, since R-288 stops a grammar without the selector. One test for R-1063 holds R-291's and R-1202's templates, since one fix makes all three run.

## 8. Questions for the curator (decisions not taken)

- **R-1435 for the next batch.** The question: the next batch wants all three programs compiled and running. R-1435 stands before both C4's and the APL program's quick checks, at one vocabulary line each (`FlatArrays2.fss:128`; C4's `FlatArrays.fss:123`), and its cause is not traced. Sources: R-1435 (climb batch 40b, rung D), its `XXX` test, decision D's probe (2026-12-10), this probe (2026-12-11). Solutions:
  - (a) A rung traces and fixes R-1435 in the compiled path. The size is unknown; the vocabularies are unchanged.
  - (b) The two vocabulary lines are written as `assign`. One line each, vocabulary lines, not model lines. Against the skill's rule to fix a gap and not the program that meets it; R-1435 stays open.
  - (c) The library's subarray assignment compares extents, not `bounds =` (`FortressLibrary.fss:2471`). A library edit that hides a compiled dispatch defect; walk's behaviour is unchanged.

  (a) keeps the current behaviour of every file.
- None other: R-1063's and R-1441's fixes repair defects by the rules, and their placement is a rung's (section 7).

## 9. For FACTS

1. **Under `FORTRESS_LIBRARY=one`, the APL program's quick check (decision D's sized form) compiles, links and runs 7 of 7 with walk's differences, and its training gives walk's five losses, once R-1063 and R-1441 are fixed and the batched product's `[:] :=` is written as `assign`.** Limits: the patches are not landed, and the `assign` line is a hack past R-1435. One run each, `FORTRESS_THREADS=1`. The full check `MicroGptAplCheck` was not run compiled. The choice a later worker would get wrong: with both patches, R-1435 is the only wall, as for C4, so the two programs share their last wall. Defects: R-1435 open; R-1063 and R-1441 open until a rung lands their patches. Evidence: `run.sh <tree> hack` on `f3a61e53ab` with `r1063.patch` and `r1441.patch`, built, on the machine of section 1; `run.sh <tree>` without `hack` stops at R-1435. Detail: sections 4 and 5.
2. **The compiled checker's walks of an api go into its `grammar` declarations: `TypeWellFormedChecker.walk` (`TypeWellFormedChecker.scala:475`), its `parameterTypeSpans` finder (`:61`) and `assertAfterTypeChecking`'s `outFinder` (`STypesUtil.scala:2374`). The generated `Walker` rebuilds a template gap of a concrete class, as `TemplateGapId`, from its null fields.** Limits: read in the code and shown by the stacks of section 2. It holds under the one library, since without it R-288 stops first. The choice a later worker would get wrong: a fix of R-291 or R-1202 is the same skip as R-1063's. Defects: R-1063, R-291, R-1202. Evidence: the stacks quoted in section 2, and the `GrammarApiTemplatesUse` test in `r1063.patch`, which fails on the base and passes with the patch. Detail: section 2.
3. **A template's gap written in parentheses loses them, on both paths: at the template's parse (`ExprFactory.java:1978-1981`) and at the expansion (`Transform.java:541-555`). So under the compiled checker a template `(fn x => (b))((e))` reads as `(fn x => (b)) e`.** Limits: the whole-template cases of R-290 are another site, not located. Walk evaluates the same either way, since walk ran the APL program 7 of 7 with and without the patch. The choice a later worker would get wrong: R-1441 is not the checker's typing of an applied function expression, which rung N built, but the expansion's parentheses. Defects: R-1441, R-290. Evidence: the `GrammarParenGapUse` test in `r1441.patch` (section 3). Detail: section 3.

## 10. Draft rows

Rewrites, each checked with `python3 explorations/coordinator/tools/ledger.py check --rows FILE` ('1 rows, 0 fail the template'):

| 1063 | under `FORTRESS_LIBRARY=one`, a program that imports a grammar api whose template binds an `Id` gap as a function's parameter, as `fn i => b` for `i:Id`, crashes the compiled checker on the api: 'IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null' | NEGATIVE-VERIFIED | implementation gap (checker) | silent | none | climb batch 33 rung S | siblings: R-288, R-291, R-1202. Three of the checker's walks of an api enter its `GrammarDecl`, where the disambiguator stops (`ExprDisambiguator.scala:321`): `TypeWellFormedChecker.walk` and its `parameterTypeSpans` finder (`TypeWellFormedChecker.scala:61`, `:475`) and `assertAfterTypeChecking`'s `outFinder` (`STypesUtil.scala:2374`). The generated `Walker` has no case for a template gap: a `TemplateGapId` matches `SId` and is rebuilt from its null `apiName` (`FortressAst.scala:643`), at f3a61e53ab. A fix that skips `GrammarDecl` in the three: `explorations/compile-ladder/plan-41/probes/apl-compiled/r1063.patch`. |

| 1441 | the compiled checker refuses the APL grammar's binding template, `(fn (a, b) => (r))((e))` as expanded, in the APL program's sized `step` and `adam`: 'Could not determine all parameter types of function expression.' at `AplMgSyntax.fsi:1:2-66`, though the form written in a program checks | NEGATIVE-VERIFIED | implementation gap (parser) | `basic/components/type-inference.tex`, "Type Inference for Components" | explorations/compile-ladder/plan-40/decision-d/apl/run.sh | climb batch 40b rung N | siblings: 1428, 1063, 290. The expansion drops the parentheses that the template writes round a gap, so `((e))` arrives unparenthesized and the tight juxtaposition's rule for an applied function expression (`impls/Operators.scala:341-348`) does not fire: `ExprFactory.makeInParentheses` makes a `TemplateGapExpr` unparenthesized (`ExprFactory.java:1978-1981`), and `Transform.forTemplateGapOnly` returns the gap's value as it is (`Transform.java:541-555`), at f3a61e53ab. Fix and test: `explorations/compile-ladder/plan-41/probes/apl-compiled/r1441.patch`. |

Notes, each checked with `ledger.py note N TEXT --check` (fits):

- R-291: "Under FORTRESS_LIBRARY=one, plan-41/probes/apl-compiled/r1063.patch compiles and runs it (that folder's REPORT.md, section 2)." ('fits … 13 characters left')
- R-1202: "Under FORTRESS_LIBRARY=one 'Unbound type: ZZ32' stands at f3a61e53ab, on the api; plan-41/probes/apl-compiled/r1063.patch, which skips a GrammarDecl in the checker's walks of an api, compiles and runs the template (that folder's REPORT.md, section 2)." ('fits … 60 characters left')
- R-1435: "Met by the APL program's compiled quick check, FlatArrays2.fss:128; as assign it passes 7 of 7. A subtrait's = runs compiled across components and from a generic trait at a tuple (plan-41/probes/apl-compiled, s.4)." ('fits … 1 characters left')
- R-290: a rewrite, since the notes have 10 characters left. Its notes would gain: "the gap case is R-1441's (plan-41/probes/apl-compiled/r1441.patch); `<[ (a) ]>` at `println(parp⦇ k ⦈)` and `<[ 42 ]>` at `println((bare⦇ ⦈))` stand with it."

## 11. Commands

- The old code on the one library: `FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh <base-build> <tree>/tmp/old-caches-one junit <tree>/ProjectFortress/one_library_tests/X.test`. Make `<tree>/tmp/old-caches-one` beforehand as a copy of the base build's `default_repository/caches-one`, since the tool copies `caches` otherwise. The same with `compile X.fss` in place of `junit`.
- A scratch class folder ahead of the build, for the one library: `java -Xmx4g -Xss64m -Djava.io.tmpdir=<tree>/tmp -Dfortress.caches=$C -cp "<scratch>:$(FORTRESS_LIBRARY=one bin/fortress_classpath | tail -1)" com.sun.fortress.Shell link P.fss`, with `FORTRESS_LIBRARY=one FORTRESS_CACHES=$C` exported. A Scala trait of the checker, as `impls/Functionals.scala`, compiles alone into it with `scala.tools.nsc.Main`, as `compiler.md` gives.

## 12. Rules for the skills

- In a probe's `nohup bash -c '( … )'` that runs `bin/fortress run` after another command, export `JAVA_HOME` and `PATH` in the same call: without them `fortress run` took the system's older java, 'UnsupportedClassVersionError: … class file version 69.0'.
