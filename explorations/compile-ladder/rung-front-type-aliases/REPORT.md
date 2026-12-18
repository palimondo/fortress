# Rung A of climb batch 42: type aliases expanded once before the checker on both paths

- problem: R-18, a type alias stops both paths at the index builder, '** bug! Not yet implemented: TypeAlias' (`explorations/fortress-gap-ledger.md:121`; `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/IndexBuilder.scala:187` at cc98657cc4)
- spec: `Specification/basic/types-vals-vars.tex:708` ("Type Aliases"), and for the export check `Specification/basic/components/source-code.tex:323` ("Export Statements")
- precedent: the alias probe's finished patch, `explorations/compile-ladder/plan-42/probes/type-aliases/patch.diff` (finished at f168f04eae), applied whole; its expansion runs in the phase both paths run before the checker, `ProjectFortress/src/com/sun/fortress/compiler/PreTypeCheckDesugarer.java:118`; the rung's own cases follow the family's home, `ProjectFortress/tests/TypeAliasExpansion.fss:1`
- deviation: exported aliases are compared after expansion, where the footnote compares the text (`Specification/basic/components/source-code.tex:324`; row R-1536, for rung A2): `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:511`
- deviation: the export check of aliases runs in the expander's phase on both paths, not in the checker's export stage beside the rest of the export check: `ProjectFortress/src/com/sun/fortress/compiler/TypeAliasExpander.java:105`
- deviation: an alias in a `where` clause is not built (`Specification/basic/declarations.tex:237`); the finish-up's draft row W (R-1537), for rung A2: `ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TypeDisambiguator.java:166`
- historical: `ProjectFortress/src/com/sun/fortress/compiler/PreTypeCheckDesugarer.java:79`, `ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TypeDisambiguator.java:152`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/IndexBuilder.scala:188`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TraitTable.scala:65`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:443`, `Library/FortressLibrary.fsi:785`, `Library/FortressLibrary.fss:1290` (each a file of the 2012 tree, `git cat-file -e a874948ac:FILE`)

## What changed and why

The rung applies the type-alias probe's finished patch whole (fork X22) and takes the three steps that its report's section "The patch, finished" leaves. One launch of this role worked the rung; the worktree did not exist at the start.

- **The patch** (commit d6e0c7ad15). `compiler/TypeAliasExpander.java` (new) expands every use of an alias in `PreTypeCheckDesugarer`, which walk and the compiled path both run after name binding and before the checker, so no later phase meets an alias ("All uses of type aliases are expanded before type checking", `types-vals-vars.tex`, "Type Aliases"). `IndexBuilder` enters an alias in the index in place of its `bug` (`IndexBuilder.scala:188`). `TypeDisambiguator.forTypeAlias` puts an alias's static parameters in scope (`TypeDisambiguator.java:152-159`). `ExportChecker.checkTypeAliases` refuses a component that leaves out or changes an alias of an api it exports (`ExportChecker.scala:443-472`; fork X21), called from the expander (`TypeAliasExpander.java:98-106`). `TraitTable.findDeclared` skips a type constructor that is no trait or object (`TraitTable.scala:65-70`), which an api's alias now is. The one library declares `ℤ32`, `ℤ64`, `ℤ`, `ℕ32`, `ℕ64`, `ℚ`, `ℝ32` and `ℝ64` as aliases of its number types (`Library/FortressLibrary.fsi:784-792`, `Library/FortressLibrary.fss:1289-1297`; P-197). Eight test programs come with it (below).
- **Step 3 (a), the `where`-clause alias: not built here; rung A2's** (decision 1). Row W stays the finish-up's draft, which the gather adds.
- **Step 3 (b), the `int` and `opr` aliases** (commit 54fc522589): one case each in the family's home, `ProjectFortress/tests/TypeAliasExpansion.fss`: `type Shifted[\int j\] = Shift[\j\]` at `Shifted[\(0 - 2)\]` (`:23`, `:36`, `:56`) and `type Combiner[\opr OP\] = Folder[\OP\]` at `Combiner[\+\]` (`:24`, `:37`, `:57`), with their objects `Shift` and `Folder` (`:9-15`). No test first: both pass on every path today (fork X18).
- **Step 3 (c), the export comparison's program** (commit c1532b6ee8): `explorations/compile-ladder/plan-42/probes/type-aliases/AliasExportText.fss` with its api `AliasExportTextApi.fsi`. The api declares `type A = ZZ32`; the component `type B = ZZ32` and `type A = B`. Both paths accept it where the specification's text refuses it; the row's draft is R-1536 in `record.md`, for rung A2. The comparison is not changed here.
- **The compiled suite list** (commit 53327695f6): the patch's seven programs of `ProjectFortress/tests/` added to `explorations/compile-ladder/gate/suite-compiled.tsv` under the one library, in sorted place (decision 3).

## The apply, the paths and the build

    git apply --check explorations/compile-ladder/plan-42/probes/type-aliases/patch.diff; echo CHECK=$?
    CHECK=0
    git diff --cached --stat cc98657cc4f6d5e9e28e2c4398d49f97e1268786 | tail -1
     26 files changed, 510 insertions(+), 9 deletions(-)

The staged paths equal the patch's paths (`git apply --numstat` against `git diff --cached --name-only`: `diff` printed nothing). The tree's source is the patch's last code state: the patch was finished against 059a990bb5, and `git diff --stat 059a990bb5 cc98657cc4 -- <the patch's 26 paths>` and the same over `ProjectFortress/src Library ProjectFortress/LibraryBuiltin ProjectFortress/astgen build.xml` print nothing; `patch.diff` was last changed in f168f04eae. So every run of "The patch, finished" on its final code is a run of this tree's code, the rung's test and list edits aside.

The build, once, for the skeptic (`ant compileAll`, then the library order, under `nohup nice -n 19`):

    Caches /home/user/fortress-front-type-aliases/default_repository/caches started again, empty
    BUILD SUCCESSFUL
    Total time: 57 seconds
    EXIT=0

The five library compiles exited 0 (the log's `EXIT=0` follows the chain joined by `&&`) and `default_repository/caches/bytecode_cache/` holds the five jars. The one library's jars were then compiled into `caches-one`, `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh onefill ProjectFortress/one_library_tests OneLibraryComponents.test`: 'OK (14 tests)'.

## The finish-up's runs, cited for this code state

From `explorations/compile-ladder/plan-42/probes/type-aliases/REPORT.md`, "The patch, finished", all on the patch's final code, which is this tree's (above); none run again here (fork X22):

- the eight tests, each seen red on the base through the harness before the patch was built ("The tests, red on the base and green on the patch": 'Tests run: 5,  Failures: 5' for the five walk programs and two `.test` files; 'Tests run: 3,  Failures: 3' for the three compiled tests; the trait table's test red without its fix, 'java.lang.ClassCastException: class com.sun.fortress.nodes.TypeAlias cannot be cast to class com.sun.fortress.nodes.TraitObjectDecl'), and green on the patch ('OK (5 tests)', 'OK (2 tests)', 'OK (1 test)');
- `ant testFast`: 'BUILD SUCCESSFUL', 'Total time: 22 minutes 26 seconds', five tracks with 0 failures and 0 errors; `ant testSystem`: 'BUILD SUCCESSFUL', 'Total time: 12 minutes 3 seconds', 1,055 tests, 'Failures: 0, Errors: 0';
- step 7: 'LISTED 408 PASS 408 FAIL 0 LEAVES 0 GONE 0', 'CANDIDATES 7 JOINS 7', each 'JOINS one';
- the demo driver: 'demos: 52 run, 52 reached their end', `EXIT=0`;
- the count stage with the checker's timing (P-148): base 'real 2m14.717s', change 'real 1m58.825s', the two tables equal (`#total 0`, `#locations 0`, `#crash none`) and equal to the last landed gate's; the second pass, a JFR profile, found the expander in 4 of 7,819 samples and changed nothing;
- the distance stage: `#total 0`, every `#kind` 0, `#crash none`, equal to the last landed gate's `distance.txt` but for `#seconds` and `#machine`.

No stage by the rung (the brief's step 7): the rung's own edits after the patch are under `ProjectFortress/tests/` and `explorations/` (`git diff --name-only d6e0c7ad15 HEAD`: `ProjectFortress/tests/TypeAliasExpansion.fss`, `explorations/compile-ladder/plan-42/probes/type-aliases/AliasExportText.fss`, `AliasExportTextApi.fsi`, `explorations/compile-ladder/gate/suite-compiled.tsv`), where neither stage can move, and the patch's code state is the finish-up's, whose stages are cited above.

## The rung's runs

Step 3 (b), the family's home with the two cases, no test first (it passes today), under walk:

    echo "No test first: the int and opr cases pass today; expected: OK (1 test)"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-front-type-aliases/h-exp ProjectFortress/tests/TypeAliasExpansion.fss
    TypeAliasExpansion ran
     OK (time = 10737ms)
    OK (1 test)

and compiled under both libraries, the brief's step 10 list holding the changed program on two lines:

    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-front-type-aliases/suite-list.tsv - tmp/rung-front-type-aliases/suite tmp/rung-front-type-aliases/suite-out
    LISTED	2	PASS 2	FAIL 0	LEAVES 0	GONE 0
    CANDIDATES	0	JOINS 0
    EXIT=0

with `verdicts.tsv`: 'tests/TypeAliasExpansion.fss prelude listed PASS' and 'tests/TypeAliasExpansion.fss one listed PASS'.

Step 3 (c), the export comparison's program, once on each path, from its folder (`explorations/compile-ladder/plan-42/probes/type-aliases/`), under `timeout -k 5 120`:

    Expected on the patch: walk accepts the component (no export refusal) and prints 'AliasExportText accepted', rc 0; the specification's text would refuse it
    ../../../../../bin/fortress AliasExportText.fss; echo "rc=$?"
    AliasExportText accepted: type A = B satisfied type A = ZZ32
    rc=0

    FORTRESS_LIBRARY=one ../../../../../bin/fortress compile AliasExportText.fss; echo "compile rc=$?"
    compile rc=0
    FORTRESS_LIBRARY=one ../../../../../bin/fortress run AliasExportText; echo "run rc=$?"
    AliasExportText accepted: type A = B satisfied type A = ZZ32
    run rc=0

No program was run old against new: the rung changes no code after the patch, whose base runs the finish-up made (cited above), and the export program has no base run that could differ (on the base every alias stops at the index builder, R-18).

## Where the fix belongs, and the precedent

The patch's place is the probe's answer: the Working Draft asks every use expanded before type checking, and `PRETYPECHECKDESUGAR` sits after name binding and before `TYPECHECK` in both phase orders (`compiler/phases/PhaseOrder.java:131`, `:144`), so one expansion serves both paths (P-180). The rung followed that patch whole (fork X22) and wrote its own cases into the family's file (fork X18). For step 3 (a), the place the brief names is the expander and the disambiguator's `where` scope; decision 1 gives why it is left.

## What the specification settles

- An alias may take static parameters, may not be recursive, makes no new type, and is expanded before type checking (`types-vals-vars.tex`, "Type Aliases"); `int` and `opr` static parameters are among a declaration's static parameters (`trait-parameters.tex`), so the two new cases are aliases as the section defines them.
- An exported alias is satisfied only by a declaration that is the same, compared as text after ASCII conversion and scanning (`components/source-code.tex`, "Export Statements", its footnote). The patch compares after expansion: the program of step 3 (c) shows the departure; fork X21 settles the text and leaves its build to rung A2.
- A `where` clause may hold a type alias, in the `where` clauses of trait, object, top-level function and method declarations (`basic/declarations.tex:237`; `trait-parameters.tex`, "Where Clauses"). Not built (decision 1).

## Sentences of the specification made false

`grep -rn '~18' Specification --include=*.tex` prints nothing: no sentence names R-18. The finish-up's three, each made false by the patch, with the text that makes it true:

- `Specification/basic/types-vals-vars.tex:18-19`: "\note{Dimensions and units, type aliases, and some types in \secref{types-libraries} are not yet supported.}". After: "Dimensions and units, type aliases in \KWD{where} clauses, and some types in \secref{types-libraries} are not yet supported."
- `Specification/basic/declarations.tex:17-20`: "Qualified names, dimensions and units, tests and properties, where clauses, keyword and varargs parameters, and type aliases are not yet supported." After: "..., and type aliases in \KWD{where} clauses are not yet supported."
- `Specification/fortress/preamble.tex:106`: "\item type aliases", in the list of what the implementation lacks. After: "\item type aliases in \KWD{where} clauses". Appendix I's entry for that list (`Specification/appendices/changes.tex`, its Effect from `:6773`) names each limit by its row and has no sentence on aliases; with row W (R-1537) filed it would gain one. `changes.tex:6856` is the Working Draft's original list, quoted as such, and stays.

`Specification/basic/components/source-code.tex:323-330`, the export rule, is not made false; the patch departs from its footnote (row R-1536). No other passage of `Specification/` says that aliases are refused (`grep -rn -i 'type alias' Specification --include=*.tex`: the remaining lines define aliases or record the 2012 chapter's history, `changes.tex:1104`, `advanced-lib/numbers-advanced.tex:22`).

## Points to report

- **The apply**: `git apply --check` 'CHECK=0'; `git diff --cached --stat` '26 files changed, 510 insertions(+), 9 deletions(-)', the patch's paths and no other (above).
- **The build**: 'BUILD SUCCESSFUL', 'Total time: 57 seconds', the library order `EXIT=0`, five jars; the one library 'OK (14 tests)'.
- **The finish-up's runs cited**, and each step of "The patch, finished" that the rung took: "Left for the rung" lists the apply, the build and the gate (done but the gate, which is not the rung's), the gather's rows (record.md), the specification's three sentences and the skill's (above; record.md), and the questions (decisions 1 and 2 here, X21 and X24 settling the first two; the third settled by P-180's one answer on both paths, decision 4).
- **Each kind of alias**: a `where` clause's: left to rung A2, row W (R-1537) (the finish-up's draft, linted here); `bool`: nothing built (R-763, R-764), note N for R-764 given as the row's whole new line (record.md); `int` and `opr`: written into `ProjectFortress/tests/TypeAliasExpansion.fss:23-24`, `:36-37`, `:56-57`, passing on every path.
- **The export comparison's program**: `explorations/compile-ladder/plan-42/probes/type-aliases/AliasExportText.fss:5-6`, accepted under walk and compiled on the one library (above), the row's draft R-1536 in record.md.
- **The count stage's tables and the checker's timing**: not run by the rung (the finish-up's, cited above).
- **The drift check's places** (section 3, "The drift check, for every skeptic"): the patch adds no representation, mangled name, naming-table entry, dispatch arm, class-loader rewrite or native binding. After the phase an alias's name lives on only in an api: its declarations, kept and expanded (`TypeAliasExpander.java:117-120`), and its index's `TypeAliasIndex` entries (`IndexBuilder.scala:188`), which importers' disambiguation binds and the expander expands; the checker reads them in three places, `TraitTable.findDeclared`, which skips them (`TraitTable.scala:65-70`), `TypeWellFormedChecker`'s check of an api's alias (`TypeWellFormedChecker.scala:280`), and `TypeAnalyzer`'s own expansion of an alias in its normalisation (`scala_src/types/TypeAnalyzer.scala:714-719`), a second expansion site that the one pass leaves unreached (the finish-up's reading, "stays unreachable"; no run shows it reached); walk's `BuildEnvironments.forTypeAlias` (`interpreter/evaluator/BuildEnvironments.java:1188-1195`) and `EvalVarsEnvironment.forTypeAlias` (`:108-112`) bind nothing. No file of `compiler/codegen/` or `runtimeSystem/` names `TypeAlias` (`grep -rln TypeAlias ProjectFortress/src/com/sun/fortress`). The skeptic names the second expansion site in `TypeAnalyzer` (forCurator: a settled fix for the batch after).
- **The open rows that cite a file of the patch, and why each stays** (P-180; fork X3), from `python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` on this tree: `PreTypeCheckDesugarer.java` and `TypeAliasExpander.java`: none. `TypeDisambiguator.java`: R-781 (contracts and `throws` clauses), another construct. `IndexBuilder.scala`: R-18, which the patch fixes and the gather closes; R-1500 (a function named `coerce_...`), rung L's; R-122 (`property` declarations), which the same match still refuses. `TraitTable.scala`: R-1087 (a matrix return type under the prelude), another lookup. `ExportChecker.scala`: R-769, R-834, R-835, R-836, R-844, R-1264, R-1348, each on functions, methods or objects, which the alias check does not touch (R-834 and R-1348 `CONTESTED`). `Library/FortressLibrary.fsi` and `.fss`: 106 rows (52 and 66, 106 distinct), none on an alias or a spelling of a type (`grep -i 'alias\|double-struck\|ℤ\|spelling'` over the find's lines prints nothing), and the patch adds declarations without changing one.
- **Each sentence of the specification made false**: the three above, before and after.

## Decisions

1. **Step 3 (a), the `where`-clause alias, is not small, so it goes to rung A2 (fork X24's fall-back), and the gather files row W (R-1537).** It reaches past the expander and the disambiguator's one `where` scope: the disambiguator binds no `where` alias in any declaration's scope, and its `forFnDecl` extends only the static parameters (`TypeDisambiguator.java:166-169`), `forObjectDecl` the same (`:128`), `forTraitDecl` the `where` clause's type variables and not in the `extends` clause (`:84-97`), so each of the three needs the alias bound, through a new `TypeNameEnv` (`TypeNameEnv.java:35-69`, six abstract look-ups); the expander finds an alias only in the unit's index (`TypeAliasExpander.java:45-59`), so it needs a scope of its own over the same three declarations; and walk calls `bug` on any `where` constraint but `WhereExtends` (`interpreter/evaluator/BuildEnvironments.java:1062-1075`, `:1082-1105`), so the expander must also drop each `WhereTypeAlias` from its clause. It also meets readings that the text leaves to settle: a `where` clause "may include mutually recursive constraints" (`trait-parameters.tex`, "Where Clauses") against an alias's refusal of recursion, a trait's `where` alias in its `extends` clause, and an api function's `where` alias in the export comparison, which rung A2 rewrites. And a change of the shared phase is a new code state, on which every run the finish-up made would be owed again. Ways not taken: build it here (the brief's first way, where the change is small); build the binding alone in the disambiguator, which leaves `U` bound and unexpanded, so walk's `bug` and the checker meet it.
2. **The `int` and `opr` cases are the probe's programs as they ran, each operand kept** (`Folder`'s `fold` adds and does not apply its `opr` parameter). Ways not taken: a body that applies `ODOT`, which tests the `opr` parameter's application, not the alias, and which the finish-up did not run on every path.
3. **The seven programs go into the compiled suite list in this branch**, as the brief's step 10 asks ("Add each program that suite-out/verdicts.tsv shows passing ... in your commit"): TypeAliasExpansion by this rung's run, the other six by the finish-up's step 7 on this code state, 'JOINS one' each. The finish-up's report says the gate writes the joins at the landing; listing them makes a later failure red at the gate, where a candidate that fails only does not join. Way not taken: the list left to the gate's commit stage, as the finish-up left it.
4. **The export check of aliases stays on both paths, in the expander's phase** (the finish-up's decision 1, its question 3): P-180 asks one answer on both paths, and the check's place keeps the patch in its files; walk checks nothing else of an api (R-841). Ways not taken: the check in the checker's export stage alone, which would leave walk accepting what the compiled path refuses.
5. **No stage and no suite by the rung**: the patch's code state is the finish-up's, whose runs are cited, and the rung's later edits are tests and record files (the brief's step 7 and section A, "The stages").

## Defects

- R-18, both paths stop at an alias: fixed by the patch (home 1), its tests `ProjectFortress/tests/TypeAliasExpansion.fss`, `TypeAliasImported.fss`, `TypeAliasRecursiveRefused.fss`, `TypeAliasOverloadRefused.fss`, `ExportTypeAliasMissing.fss`, `ExportTypeAliasDiffers.fss`, `DoubleStruckNumberAliases.fss` and `ProjectFortress/one_library_tests/ExportTypeAliasSame.test`.
- The trait table's crash on an api that keeps an alias (no row; the probe's find): fixed by the patch (home 1), `one_library_tests/ExportTypeAliasSame.test`.
- The export comparison after expansion (R-1536): home 3, a ledger row whose reproducer is the probe program; a gated test that asserts today's acceptance would be a second case of the export family beside `ExportTypeAliasDiffers`, which rung A2 would turn into a refusal, so the row and its program hold it until A2 fixes it, test first (fork X21; the brief's step 3 (c) asks the program and the row, not a test).
- The `where`-clause alias (row W (R-1537), the finish-up's draft): home 3, the row with the probe program `AliasWhere.fss` as reproducer, which the finish-up ran on all three paths; no gated test, since its case waits for the rung that fixes it (fork X18).
- The `bool` alias's compiled crash: R-764's site, a case wider than its claim (the finish-up's note N): home 3, R-764's whole new line in `record.md`, since the note takes the row past its limits.
- `TypeAnalyzer.scala:714-719`, a second alias expansion that the one pass leaves unreached: read in the code, no run shows it reached; no row (a clean-up, forCurator).

## Revival change

See `record.md`, "Revival change".
