<!-- The record of climb batch 37, in two runs (climb batch 37 and climb batch 37b), for the coordinating session, the curator and the batch's workers: the batch that clears the gap ledger's small defects before the switch-over, 54 rows in eight rungs, each rung one area of the tree. Run 1, four rungs: the checker's small defects (K: rows 842, 768, 839, 1074, 1075, 1043 and 1129); the code generator's and the run time's (G: rows 790, 396, 413, 889, 368 and 366); the library's arrays, lists and strings (A: rows 808, 607, 603, 109, 824, 355, 674 and 932); the front end and the build (P: rows 27, 128, 127, 1118, 702 and 1116). Run 2, four rungs on run 1's landed tree: walk's evaluator (W: rows 1006, 1068, 1065, 1022, 1024, 920 and 119); walk's load checks, a coercion and a spawned thread (L: rows 372, 761, 1135, 1019, 938 and 1045); characters past U+FFFF and the CHOOSE of two big integers (U: rows 925, 924, 872, 915, 927 and 887); the library's numbers and comparisons, and Appendix I's citations of the library (N: rows 881, 579, 456, 457, 140, 332, 431 and 905). -->
<!-- History. Drafted 2026-11-29 by the planning worker of climb batch 37, on Opus, against `main` at `e444203b2a`, whose original tree is the triage's `f9d6b40514` but for two tests (`git diff --stat f9d6b40514 HEAD -- . ':!explorations' ':!docs' ':!.claude'` prints `GenericMethodBoundsDifferWalk.fss` and its new expected failure `XXXGenericMethodBoundsInheritedNoMeetWalk`), before run 2 of climb batch 36 lands. -->
<!-- **The go.** The curator's go of 2026-11-29, as the planner's brief (`compile-ladder/plan-37/planner-brief.md`) quotes it: "we concentrate on fixing low-hanging fruit ... house cleaning, all the small chores, fixes ... do some cleanup before we finish the switchover", with the go for the launch and for the Fable review given in advance. No fork of this record waits for him (section 3). -->
<!-- Sources: the planner's brief; the six triage files `compile-ladder/plan-37/triage/slice-1.md` to `slice-6.md` and their brief `triage/brief.md`; POSITIONS P-180, P-174, P-148, P-37, P-38, P-10, P-11; FACTS F-39, F-53, F-82, F-83, F-106, F-129, F-152, F-203, F-225, F-264, F-268, F-279, F-282, F-285, F-286, F-288, F-294, F-297, F-314, F-315, F-316, F-323, F-325, F-329, F-341, F-367, F-368, F-374, F-380, F-403; the review queue's item 110 and item 333; the ledger rows named in section 1 and those of section 5; `CLIMB-BATCH-36.md`, run 2's rungs F, Y, B and T, and its form; `postmortem-2026-11-24-record-regrowth/evidence/pilot-review/c-defects.md`; the `coordinator` skill's `references/batch.md`; the manual `climb-batch-workflow.md`, "The manifest and the scatter", "Preparing a batch record" and "Before the launch". -->
<!-- The planner's reads: each site that a rung's fix edits, read once more at `e444203b2a` with a bounded read (`sed -n` of its lines), the line numbers of section 4 as read there; the measured patch of row 413 (`git show ab067d9b6^:explorations/compile-ladder/rung-size-runtime/probes/xxx-red-demo-fix.patch`), its context the same as today's lines; every expected-failure test that a rung promotes, by `git ls-files`; the specification by `grep -rn '~<row>\b' Specification --include=*.tex` for each row taken; FACTS, POSITIONS and the `fortress-repo` skill by the rows' numbers and by their subjects' words. No program was run: each defect stands reproduced by its triage worker's run or its row's own reproducer, as the triage files quote them. -->
<!-- The check before the launch, 2026-11-29, by a fresh reader on Fable, on `main` at `0c1ee941ec`, with small walk runs from the main tree's build (`coordinator/climb-batch-37-review.md`): row 125 taken out of rung P, so 54 rows; row 938's test and what `ready()` answers today; row 372's generic forms; row 128's test form; rung P's program of section 2; microGPT's array of strings and row 932; row 1065 beside the contested row 1064; row 842's `settable`; a test first for row 768's `opr` case; row 603's answer; smaller corrections. No fork's default changed. -->
<!-- Read again on 2026-11-29 on the landed tree of run 2 of climb batch 36 (`c1e4e30855`, with its record-landing at `1bf647d7ee` and `c09dcf8ad8`) by the worker that prepared run 1 (Opus), as section 6, "Before the launch", step 2, asks, with that run's post-batch review (`reviews/batch-36b-review.md`, Part 5): the lines of `Specification/appendices/changes.tex` that K, G, L and U cite and N's `:3927`, down 22 lines below the entry `revival-asfloat`; W's lines of `Evaluator.java`, down 3; N's grep of the appendix's library citations, 24 lines; `strToFloat`'s last line and row 579 as they now stand in N's steps 2 and 5; the rows that run closed, 1110, 1111 and 1103; the gate's comparand. Rung A's sites, `tests/FlatTowerRungF.fss:128`, `Library/QuickCheck.fss:322` and every other cited line hold. No rung's scope, no fork's default and no row of the batch changed. -->
<!-- Read again on 2026-11-30 on run 1's landed tree (`5e0ff14a7a`) by the worker that prepared run 2 (Opus), as section 6, "Before the launch", the paragraph for run 2, asks, with run 1's post-batch review (`reviews/batch-37-review.md`, Part 5 and "The steps due before the batch after"): L's and U's lines of `Specification/appendices/changes.tex` (`:5547-5550` now `:5535-5538`, `:6615-6616` now `:6600-6601` in a sentence that ends with the gather's clause on row 1157, `:6677` now `:6663`, `:5167-5171` now `:5155-5159`, each range's text the same but the sentence's end) and `preamble.tex:110` now `:111`, in their sections and in "The rule the rungs keep"; N's `strToFloat` at `:4864-4870`, its getter at `:4869`; N's step 3, whose lines were one off since the planner's read (`:188`, `:200`, `:190`, `:201`, `:210`); N's step 8 on what run 1 moved; row 1161, which run 1 opened, among the rows that cite N's files; the generated parser files that U's edit regenerates; fork X1's sentence of Appendix I, which no longer names row 366; review-routed.1's home; the plan for `env.sh`'s and `harness-one.sh`'s guards; the gate's comparand; run 2's cost. W's lines, L's and U's code lines, N's other library lines and every test that run 2 cites hold. No rung's scope, no fork's default and no row of the batch changed, and no row is left out. -->

# Climb batch 37

## 1. The manifest, rung by rung

The batch's generator writes each run's manifest from this section. Each rung's `section` is its section 4 heading, word for word without its backticks. Run 1, climb batch 37, holds K, G, A and P in that order; run 2, climb batch 37b, holds W, L, U and N. No two rungs of a run edit one file of the code, the library or the tests; where two rungs of a run edit Appendix I of the specification, each keeps to its own entries (section 4, "The rule the rungs keep"). The expected minutes order the scatter only. REC stands for `doc:explorations/coordinator/CLIMB-BATCH-37.md#`, SPEC for `doc:Specification/`, and SRC for `code:ProjectFortress/src/com/sun/fortress/`. A briefing key marked (check) is also in the rung's `checks` list, which its skeptic, a judge and a repair round read. Every key was checked with `facts-extract.sh --check` on `main`, each key matching one place, REC's on this record as committed.

| run | id | slug | title | expected minutes |
|---|---|---|---|---|
| 1 | K | `rung-checker-small-defects` | The checker's small defects: the export check, the numeral joins and an array literal | 160 |
| 1 | G | `rung-codegen-runtime-small-defects` | The code generator's and the run time's small defects | 150 |
| 1 | A | `rung-library-arrays-strings` | The library's arrays, lists and strings: eight small defects | 150 |
| 1 | P | `rung-front-end-build` | The front end and the build: six small defects | 160 |
| 2 | W | `rung-walk-evaluator-small-defects` | Walk's evaluator: seven small defects | 130 |
| 2 | L | `rung-walk-load-coercion-spawn` | Walk's load checks, a coercion and a spawned thread | 140 |
| 2 | U | `rung-characters-past-ffff` | Characters past U+FFFF on both paths, and the CHOOSE of two big integers | 130 |
| 2 | N | `rung-library-numbers-comparisons` | The library's numbers and comparisons, and Appendix I's citations of the library | 150 |

Fields common to the eight rungs:

- **path:** `/home/user/fortress-<slug without its rung- prefix>`, as `/home/user/fortress-checker-small-defects`; **branch:** `wip/<slug>`.
- **writes state:** no. **joins the gate:** none: every new or promoted test is in a gated folder. **expected moves:** none.
- **lands only with:** none. In each run every rung lands on its own. Run 2 is written on run 1's landed tree, and none of its rungs needs a rung of run 1.
- **its test is the stage:** no. **the stages:** K, A, L, P, U and N run the count stage and the distance stage once on their final trees, as a step of their sections: K and P edit Scala under `scala_src/`, A and N the library that the stages read, L a class that the phases of both paths run (`nodes_util/NodeComparator.java`), U the parser. G and W run neither and list their files (`STAGE_BLIND`): their edits are in the code generator, the run time and walk, which the stages do not run.
- **expected checker count:** none declared; the count stays 0 and the distance 0 with `#crash none`, as the last landed gate leaves them (F-53). **expected checker crash:** none.

### K
- **slug:** `rung-checker-small-defects`
- **worktree:** `/home/user/fortress-checker-small-defects`
- **section:** `K. The checker's small defects: three of the export check, three of the numeral joins, and an array literal that crashes it (rows 842, 768, 839, 1074, 1075, 1043 and 1129)`
- **blurb:** seven small defects of the compiled checker, each a few lines in one function: the export check refuses a component's getter for its api's field (row 842), matches no declaration over a bool static argument (row 768) and compares no name of an object's value parameters (row 839); the numeral joins have no case for a try at an untyped binding (row 1074), for a tuple binding to a case or a try (row 1075) or for an atomic expression (row 1043); and an array literal whose every element fails crashes the checker, 'head of empty list' (row 1129). The rung fixes them one at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each line of a test whose asserted value or pinned message changed, before and after.
  - The two stages' tables on your final tree against the comparand, and the checker's timing before and after.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - A file edited beyond those named.
- **briefing** (15 keys, 12 checks):
  - ledger:842 (check): the getter refused for an api field, which closes.
  - ledger:768 (check): the bool static argument that no export matches, which closes.
  - ledger:839 (check): the value parameters' names that the export check ignores, which closes.
  - ledger:1074 (check): the try that ends in numerals at an untyped binding, which closes.
  - ledger:1075 (check): the tuple binding to a case or a try of numeral tuples, which closes.
  - ledger:1043 (check): the atomic expression's numeral arms, which closes.
  - ledger:1129 (check): the array literal whose every element fails, which closes.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-294 (check): the export rule, and the check's four departures from it.
  - F-297: the abstract members, and an api field met by a getter.
  - F-380 (check): a numeral at a block's end converts where it stands, and the try and case forms that do not.
  - SPEC `basic/components/source-code.tex#Export Statements` (check): what satisfies an exported declaration.
  - SRC `scala_src/typechecker/ExportChecker.scala#private def equalMember(inAPI: Decl, inComp: Decl): Boolean =`: where an api field is matched only by a field.
  - SRC `scala_src/typechecker/impls/Functionals.scala#private def joinNumerals(e: Expr): Option[List[Expr]] = {` (check): the numeral joins, the precedent of each case to add.
  - REC `Forks the batch takes` (check): the defaults you build.

### G
- **slug:** `rung-codegen-runtime-small-defects`
- **worktree:** `/home/user/fortress-codegen-runtime-small-defects`
- **section:** `G. The code generator's and the run time's small defects: a repeated parent, a local tuple variable, a dispatched arm with a generic bound, a tuple that holds Any, a private helper method and an opr parameter (rows 790, 396, 413, 889, 368 and 366)`
- **blurb:** six small defects of the code generator and the compiled run time: an object that lists one trait twice fails to load (row 790); a local mutable variable of tuple type fails at class load (row 396); a dispatched arm with a concrete generic bound stops the compile or dies at load (row 413, with a measured six-line patch); a tuple that holds Any in an extends clause crashes the code generator (row 889); the native-wrapper generator refuses a class for a private method with an unmapped type (row 368); and an object whose only static parameter is an opr dies when it runs (row 366). The rung fixes them one at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after, with the verifier on; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - The compiled tracks and the onelibrary track on your final code.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - The files you edited, for `STAGE_BLIND`; a file edited beyond those named.
- **briefing** (15 keys, 11 checks):
  - ledger:790 (check): the repeated parent that fails at class load, which closes.
  - ledger:396 (check): the local variable of tuple type, which closes.
  - ledger:413 (check): the dispatched arm with a generic bound, which closes.
  - ledger:889 (check): the tuple that holds Any in an extends clause, which closes.
  - ledger:368 (check): the private helper method that stops the wrapper generator, which closes in part.
  - ledger:366 (check): the object with only an opr static parameter, which closes.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-39 (check): an opr static argument, and the change to MethodInstantiater measured for row 366.
  - F-129: a size carried as a descriptor, and row 413's two forms.
  - F-268 (check): Any as a static argument in an extends clause, and the tuple that crashes.
  - F-106: the native-wrapper generator wraps every method, private ones included.
  - SRC `compiler/OverloadSet.java#private void generateRTTIfromStaticType(MethodVisitor mv, Type t) {` (check): row 413's first site.
  - SRC `runtimeSystem/MethodInstantiater.java#public void rttiReference(String owner) {` (check): row 366's site, the factory called where no parameter is left.
  - SRC `compiler/NamingCzar.java#public static String [] extendsClauseToInterfaces(`: row 790's loop.
  - REC `Forks the batch takes` (check): the defaults you build.

### A
- **slug:** `rung-library-arrays-strings`
- **worktree:** `/home/user/fortress-library-arrays-strings`
- **section:** `A. The library's arrays, lists and strings: a shifted slice, a string's range search, a mapped range's reverse, a matrix product, a pure list's two defects, an api comment and the native arrays' subscripts (rows 808, 607, 603, 109, 824, 355, 674 and 932)`
- **blurb:** eight small defects of the interpreter's library, its arrays, lists and strings: a shifted Array2's slice reads the wrong elements (row 808, the four-character fix of the study of 2026-11-29); FlatString's rangeContains finds only the first occurrence of a character (row 607); the mapped sequential range's reverse is Indexed's (row 603); Matrix has no elementwise pmul, as Vector has (row 109); a pure list's strided subscript is typed by its elements (row 824); PureList's api header is ill formed (row 355); the api's advice on a range subscript reads positions (row 674); and a native array's subscript out of bounds raises a raw Java exception (row 932). The rung fixes them one at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each line of a test whose asserted value changed, before and after; each value that walk prints that changed.
  - Walk's suite and the onelibrary track on your final tree, and the two stages' tables against the comparand.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - A file edited beyond those named.
- **briefing** (18 keys, 10 checks):
  - ledger:808 (check): the shifted Array2's slice, which closes.
  - ledger:607 (check): FlatString's rangeContains, which closes.
  - ledger:603 (check): the mapped sequential range's reverse, which closes.
  - ledger:109 (check): Matrix's missing pmul, which closes.
  - ledger:824 (check): the pure list's strided subscript, which closes.
  - ledger:355 (check): PureList's api header, which closes.
  - ledger:674: the api's advice on a range subscript, which closes.
  - ledger:932 (check): the native arrays' unchecked subscripts, which closes.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-279 (check): a shifted Array2's slice under walk, and row 808.
  - F-83 (check): FlatString's rangeContains, and the test that pins its answers.
  - F-82: the ranges' map, and row 603's reverse.
  - F-264: the Vector and Matrix operators typed through cast, the form of pmul.
  - F-285: the clause forms' static arguments, and PureList's at row 824.
  - `code:Library/FortressLibrary.fss#object SimpleMappedSeqIndexed`: row 603's object, which declares no reverse.
  - `code:Library/FortressLibrary.fss#offset(i:ZZ32):ZZ32 = do`: ReadableArray1's checked offset, which row 932's subscripts take.
  - `code:ProjectFortress/LibraryBuiltin/NativeArray.fss#object PrimitiveArray`: row 932's first object.
  - REC `Forks the batch takes` (check): the defaults you build.

### P
- **slug:** `rung-front-end-build`
- **worktree:** `/home/user/fortress-front-end-build`
- **section:** `P. The front end and the build: a dim without its default, an object expression's getter and fields, an undeclared operator in a chain, a grammar parser's folder and two sweeps (rows 27, 128, 127, 1118, 702 and 1116)`
- **blurb:** six small defects of the front end and the build: a dim declaration without its default clause is refused (row 27); a getter in an object expression inside a do block is refused (row 128); an object expression's fields collide as top-level names (row 127); an undeclared operator as a link of a chain is an internal error under walk (row 1118); every run that imports a grammar leaves a 5.8 MB parser folder that nothing deletes (row 702); and two sweeps of the build run the one library's suite without its selection (row 1116). The rung fixes them one at a time, each with its test first, but the build's, which has none.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - The build file's filesets before and after.
  - Walk's suite and the compiled tracks on your final code, and the two stages' tables against the comparand, with the checker's timing before and after.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - A file edited beyond those named.
- **briefing** (15 keys, 8 checks):
  - ledger:27 (check): the dim without a default clause, which closes.
  - ledger:128 (check): the getter in an object expression inside a do block, which closes.
  - ledger:127 (check): an object expression's fields read as top-level names, which closes.
  - ledger:1118 (check): the undeclared operator as a link of a chain, which closes.
  - ledger:702 (check): the grammar parser's folder that no run deletes, which closes.
  - ledger:1116 (check): the two sweeps that run the one library's suite without its selection, which closes.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-403: an undeclared operator in a chain, row 1118.
  - F-203: the setup script's removal of old parser folders, which row 702's fix makes needless.
  - SPEC `basic/expressions/object.tex#Object Expressions` (check): an object expression's members are its own.
  - SRC `parser_util/SyntaxChecker.java#public void forObjectExpr(ObjectExpr that) {`: row 128's site.
  - SRC `scala_src/disambiguator/ExprDisambiguator.scala#case SOpExpr(info, op, args) =>`: the model of row 1118's case.
  - SRC `syntax_abstractions/rats/RatsUtil.java#public static String getTempDir() {`: row 702's site.
  - SRC `nodes_util/NodeHashJUTest.java#private static String print(int identityHashesFirst) throws Exception {`: a JUnit test that runs a child JVM, the model of row 702's test.
  - REC `Forks the batch takes` (check): the defaults you build.

### W
- **slug:** `rung-walk-evaluator-small-defects`
- **worktree:** `/home/user/fortress-walk-evaluator-small-defects`
- **section:** `W. Walk's evaluator: a postfix operator after a power, a typecase's tuple patterns, two block array literals, a tuple under a type assumption and a bare ensures (rows 1006, 1068, 1065, 1022, 1024, 920 and 119)`
- **blurb:** seven small defects of walk's evaluator, in five places: a postfix operator after a power is refused, where the reassociation applies it and the compiled path runs it (row 1006); a typecase's tuple pattern binds a name to the whole selector, or leaves its names unbound beside an element given by its type (rows 1065 and 1068, one fix); a block's array literal of another size binds, and a block's var bound to one is immutable (rows 1022 and 1024, one place); a tuple under a type assumption cannot be taken apart (row 920); and a bare ensures crashes the desugarer (row 119). The rung fixes them one at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each line of a test whose asserted value changed, before and after.
  - Walk's suite on your final code: every test that failed after your change, with its cause.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - The files you edited, for `STAGE_BLIND`; a file edited beyond those named.
- **briefing** (14 keys, 12 checks):
  - ledger:1006 (check): the postfix operator after a power, which closes.
  - ledger:1068 (check): a typecase tuple pattern's names, which closes.
  - ledger:1065 (check): a typecase arm's name beside a type, which closes.
  - ledger:1022 (check): the block array literal of another size, which closes.
  - ledger:1024 (check): the block var bound to an array literal, which closes.
  - ledger:920 (check): the tuple under a type assumption, which closes.
  - ledger:119 (check): the bare ensures that crashes the desugarer, which closes.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-368 (check): a top-level array literal built at its declared type, and the block's two departures.
  - F-325: a type assumption, and row 920's tuple.
  - SPEC `basic/operators/juxtameaning.tex#Juxtaposition` (check): which items may follow an exponentiation.
  - SRC `interpreter/evaluator/Evaluator.java#public FValue forTypecase(Typecase x) {` (check): where a typecase binds its names.
  - SRC `interpreter/evaluator/LHSEvaluator.java#public Voidoid forLValue(LValue x) {` (check): where a block binds an array literal.
  - REC `Forks the batch takes` (check): the defaults you build.

### L
- **slug:** `rung-walk-load-coercion-spawn`
- **worktree:** `/home/user/fortress-walk-load-coercion-spawn`
- **section:** `L. Walk's load checks, a coercion and a spawned thread: a cyclic hierarchy, a bool static argument, a numeral type as a bound, a top-level arrow variable, a thread that throws and a team test (rows 372, 761, 1135, 1019, 938 and 1045)`
- **blurb:** six small defects of walk's load checks and run time: a cyclic trait hierarchy overflows the stack (row 372); a method over a bool static argument stops at load (row 761); a numeral type written as a static parameter's bound or a typecase arm's type loads (row 1135); an immutable top-level variable of arrow type keeps the generic function (row 1019); the val and the wait of a spawned thread that throws spin for ever (row 938); and the team's test of an extender of a value trait fails before its check (row 1045). The rung fixes them one at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after, at one thread and at four where it runs a spawned thread; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each line of a team test that changed, before and after, and the value it checks.
  - Walk's suite on your final code, and the two stages' tables against the comparand.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - A file edited beyond those named.
- **briefing** (16 keys, 11 checks):
  - ledger:372 (check): the cyclic trait hierarchy that overflows the stack, which closes.
  - ledger:761 (check): the method over a bool static argument, which closes.
  - ledger:1135 (check): the numeral type as a bound or a typecase arm's type, which closes.
  - ledger:1019 (check): the immutable top-level variable of arrow type, which closes.
  - ledger:938 (check): the spawned thread that throws, which closes.
  - ledger:1045 (check): the team's test that fails before its check, which closes.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - P-174 (check): a numeral type written only as a coercion's or an operator's parameter type.
  - F-367 (check): a generic function received at an arrow type, and row 1019.
  - F-341: walk's numeral, and the numeral types written that it refuses at load.
  - SPEC `basic/evaluation/parallelism.tex#Threads and Parallelism` (check): what val, wait and ready do with an abrupt completion.
  - SRC `nodes_util/NodeComparator.java#private static int subtypeCompareTo(StaticArg left, StaticArg right) {` (check): row 761's site, the bool case left out.
  - SRC `interpreter/evaluator/values/Coercions.java#public static FValue coerceToDeclared(Type t, Environment e, FValue v) {`: row 1019's site.
  - SRC `interpreter/evaluator/tasks/SpawnTask.java#public void compute() {`: row 938's site.
  - SRC `interpreter/evaluator/BuildEnvironments.java#public static void checkNumeralTypesWritten(List<? extends CUWrapper> units) {`: row 1135's load check, the forms it reads.
  - REC `Forks the batch takes` (check): the defaults you build.

### U
- **slug:** `rung-characters-past-ffff`
- **worktree:** `/home/user/fortress-characters-past-ffff`
- **section:** `U. Characters past U+FFFF on both paths, and the CHOOSE of two big integers (rows 925, 924, 872, 915, 927 and 887)`
- **blurb:** six small defects, five of them a character past U+FFFF read or written as one 16-bit unit: short character names that begin with two hexadecimal digits are refused (row 925); such a character written as itself does not parse (row 924); its asString, its concatenation to a string and its write through a Writer keep only its low 16 bits (rows 872, 915 and 927); and ZZ's CHOOSE answers 1 out of range, where the specification and the fixed widths give 0 (row 887). The rung fixes them one at a time, each with its test first, on both paths where both run the code.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after, under walk and compiled where both paths run the helper; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each line of a test whose asserted value changed, before and after.
  - Walk's suite and the compiled tracks on your final code, and the two stages' tables against the comparand.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - A file edited beyond those named.
- **briefing** (15 keys, 10 checks):
  - ledger:925 (check): the short character names that begin with two hexadecimal digits, which closes.
  - ledger:924 (check): the character literal past U+FFFF, which closes.
  - ledger:872 (check): a Char's asString past U+FFFF, which closes.
  - ledger:915 (check): the concatenation of a Char past U+FFFF, which closes.
  - ledger:927 (check): the Writer that writes 16 bits of such a Char, which closes.
  - ledger:887 (check): ZZ's CHOOSE out of range, which closes.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-329 (check): a Char's asExprString, which the parser reads back, and row 924.
  - F-323: the helpers that keep the low 16 bits.
  - F-316 (check): the fixed widths' CHOOSE answers 0 out of range, ZZ's does not.
  - SPEC `basic/lexical-structure.tex#Character Literals` (check): a character literal, by its character, its name or its code.
  - SRC `nodes_util/ExprFactory.java#public static CharLiteralExpr makeCharLiteralExpr(Span span, String s) {`: where a literal's text becomes its code point.
  - SRC `nativeHelpers/simpleChar.java#public static String charToString(int x) {`: row 872's helper.
  - SRC `nativeHelpers/simpleArbitraryPrecisionArith.java#public static BigInteger choose(BigInteger n, BigInteger k) {`: row 887's helper.
  - REC `Forks the batch takes` (check): the defaults you build.

### N
- **slug:** `rung-library-numbers-comparisons`
- **worktree:** `/home/user/fortress-library-numbers-comparisons`
- **section:** `N. The library's numbers and comparisons, and Appendix I's citations of the library: DIVREM and DIVMOD, Integral's brackets, two comparisons, strToFloat, isNothing, a perturbation and the line citations (rows 881, 579, 456, 457, 140, 332, 431 and 905)`
- **blurb:** eight small defects of the interpreter's library and of Appendix I: DIVREM and DIVMOD, which the operators chapter specifies, are declared by neither library (row 881); Integral's api leaves out the brackets and round that its component declares (row 579); LessThan's and GreaterThan's CMP answer the converse of their own < (row 456); a total comparison LEXICO Unordered answers Unordered, against the specification's table (row 457); strToFloat misreads a sign and overflows on a long mantissa (row 140); Maybe has no isNothing (row 332); genZZ's perturb shifts left where it must shift right (row 431); and Appendix I cites the library by line numbers that every library edit moves (row 905). The rung fixes them one at a time, each with its test first, but Appendix I's, which has none.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each line of a test whose asserted value changed, before and after; each value that walk prints that changed.
  - Walk's suite and the onelibrary track on your final tree, and the two stages' tables against the comparand.
  - Each citation of Appendix I rewritten, before and after; each other sentence of the specification that your change makes false.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - A file edited beyond those named.
- **briefing** (16 keys, 11 checks):
  - ledger:881 (check): DIVREM and DIVMOD, which closes.
  - ledger:579 (check): Integral's api without its brackets and round, which closes.
  - ledger:456 (check): LessThan's and GreaterThan's CMP, which closes.
  - ledger:457 (check): a total comparison LEXICO Unordered, which closes.
  - ledger:140 (check): strToFloat's sign and long mantissa, which closes.
  - ledger:332 (check): Maybe's isNothing, which closes.
  - ledger:431 (check): genZZ's perturb, which closes.
  - ledger:905: Appendix I's citations of the library by line, which closes.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - P-37: the prelude gains no declaration.
  - SPEC `basic/operators/opr-overview.tex#Multiplication, Division, Modulo, and Remainder Operators` (check): DIVREM and DIVMOD as specified.
  - SPEC `advanced-lib/comparison.tex#Top-level Total Comparison Values` (check): the comparison values and LEXICO's table.
  - SPEC `basic-lib/convenience.tex#Convenience Types`: Maybe's isNothing.
  - `code:Library/FortressLibrary.fss#object LessThan extends TotalComparison` (check): row 456's first object.
  - `code:Library/FortressLibrary.fss#strToFloat(s: String): RR64 = do`: row 140's function.
  - REC `Forks the batch takes` (check): the defaults you build.

## 2. For the curator

### The words this record uses

- **Walk** is the interpreter. The **compiled path** first checks a program's types with the **checker**, then writes JVM bytecode with the **code generator**, and the **run time** runs it.
- The **prelude** is the small library that the compiled path uses today. The **one library** is the interpreter's library. At the **switch-over**, the compiled path moves onto the one library and the prelude is deleted.
- A **row** is one known defect in the gap ledger, the project's list of bugs. An **expected-failure test** is a test that is known to fail and is marked so; to **promote** it is to make it a plain test once the fix lands.
- A **rung** is one piece of work, built by one worker and checked by a second, the skeptic. In this batch a rung is one area of the tree, and holds six to eight small rows. A **run** is one launch of the batch workflow. The **gate** is the full test pass before a run lands.
- A **fork** is a choice that the batch makes. Its **default** is the way it builds unless you say otherwise.
- The **checker count** and the **distance** are two counts of the errors that the checker still finds in the one library. Both are 0 today, and the switch-over needs them at 0.
- The **fixed roles** are the agents that every run has besides its rungs: the gather, which merges the rungs' changes into one tree; the review of the merged change; the gate; the commit; and the disk check.
- **Appendix I** is the specification's list of what the revival changed, each entry with its effect on walk and the compiled path.
- A **character past U+FFFF** is a Unicode character above the first 65,536, as most emoji are. Java stores it as two 16-bit units.
- **microGPT** is the model program. No rung changes a line of it.

### The go

You gave it on 2026-11-29: "we concentrate on fixing low-hanging fruit ... house cleaning, all the small chores, fixes ... do some cleanup before we finish the switchover", with the go for the launch and for the Fable review in advance. No fork waits for you: each rung builds a fix that its row, the specification or an earlier ruling already settles, and section 3 says why, fork by fork. Each row whose fix needed a choice that the record does not settle is left out, with one line that says why (below, "What the batch leaves out"). No rung changes a line of microGPT.

### The two runs

- **Run 1, climb batch 37, four rungs:** K, the checker; G, the code generator and the run time; A, the library's arrays, lists and strings; P, the parser and the build. 27 rows.
- **Run 2, climb batch 37b, four rungs:** W, walk's evaluator; L, walk's checks when it loads a program; U, characters past U+FFFF; N, the library's numbers. 27 rows. It runs on run 1's landed tree.
- **Why two runs.** The disk holds four rungs a run: the batch script needs 1.5 GB a rung plus 4 GB free, and 10.5 GB is free. The two library rungs, A and N, edit the same two library files, so they cannot share a run.
- **Why these four first.** Run 1 takes the rows that the record most works around: six FACTS entries and four passages of the workers' skill name the checker's rows or teach a way around them, five entries and one passage the code generator's, eight entries the library's arrays and strings, and two entries and four passages the parser's and the build's, among them the advice on the grammar parser's folders that every worker reads. Each fixed row lets that text go.
- **Both runs come after run 2 of climb batch 36,** which you approved today and which landed that day. Its four rungs edited some of the same files (the one library, walk's evaluator, Appendix I), so this record was read again on its landed tree before run 1 (section 6, "Before the launch", step 2).

### What the triage found

Six workers sorted all 569 open rows of the ledger by the size of their fix. 65 are small: a few lines in one or two files, with the place in the code opened and the fix known. 230 are medium, 110 large, 111 wait for a decision, 49 go with the prelude at the switch-over, and 4 no longer show: the tree already fixed them (section 8). The batch takes 54 of the 65 small rows; the other eleven are left out (below). Every small row's place was read once more in today's code for this record, and the check before the launch ran the walk programs again (`climb-batch-37-review.md`).

### Run 1, rung by rung

Each program is shortened to the lines that matter.

**K. The checker: six small refusals and one crash.**

- What it changes: the checker only.

      x = try 4 catch e Exception => 5 end

- Today, compiled: refused, 'NaturalNumeral cannot be written in a program except as a parameter's type.' The checker leaves the numbers at the end of a `try` at their own literal type, which no variable may have.
- After: `x` is 4, a 32-bit integer, as under walk.
- Its other rows: a component may give a getter where its interface declares a field; two declarations over a `bool` static argument match; an object's field names must agree with its interface's, or a client dies at run time; a tuple binding to a `case` or a `try` of number pairs; an `atomic` expression that ends in numbers; and an array literal whose elements all fail, which today crashes the checker.

**G. The code generator: six programs that the checker accepts, and that then fail to compile, to load or to run.**

- What it changes: the code generator and the run time.

      trait Tr end
      object Twice extends { Tr, Tr } end

- Today, compiled: it compiles, then dies when its class loads, 'Duplicate interface name'.
- After: it runs; `Twice` is a `Tr`, as under walk.
- Its other rows: a local variable of a tuple type; an overloaded function whose type parameter is bounded by a generic type (a six-line patch, already measured); a parent type that holds `Any` in a tuple; a Java helper class with a private method of a type Fortress cannot name; and an object whose only static parameter is an operator.

**A. The library's arrays, lists and strings.**

- What it changes: the one library only.

      s = "abca"
      println(s.rangeContains(3#1, 'a'))

  `3#1` is the range of one index that starts at 3, the last `a`.
- Today: `false`. The search finds only the first `a`, at index 0, and then asks whether 0 lies in the range.
- After: `true`. The library's own contract for a generator's `IN` gives the answer.
- Its other rows: the slice of a shifted two-dimensional array reads the wrong elements, the four-character fix that the study of today names, known since October; a mapped range's `reverse`; `Matrix` gets the elementwise product `pmul` that `Vector` has; a pure list's strided subscript; the pure list's interface header; a wrong comment in the array interface; and a subscript out of bounds of a native array, which today kills the run with a raw Java exception that no `catch` sees.

**P. The parser, the name binding and the build.**

- What it changes: the parser, the name binding that both paths run, and the build.
- Two object expressions, each with a field `data`. An object expression makes one object in place, without a declaration of its own:

      a = object
            data: ZZ32 = 1
          end
      b = object
            data: ZZ32 = 2
          end

- Today: refused, 'Top-level variable data is already declared.' Each object's field is taken for a top-level name. One of the two alone runs.
- After: two objects, each with its own field.
- Its other rows: a `dim` declaration without its default unit; a getter in an object expression inside a `do` block; an operator that nothing declares, used in a chain such as `a < b APPROX c`; each run of a program that imports a grammar leaves a 5.8 MB folder behind, which once filled the disk; and two of the team's test targets run one test without its selection.

### Run 2, rung by rung

**W. Walk's evaluator.**

- What it changes: walk only.

      opr (x: ZZ32)! : ZZ32 = x + 1000
      n: ZZ32 = 3
      println(n^2!)

- Today, under walk: refused, 'Syntax Error: an exponentiation should not be immediately followed by a non-expression element.' Compiled, it prints 1009. The specification makes an error only of a power followed by a subscript or another power.
- After: 1009 on both paths.
- Its other rows: a `typecase` arm written as a tuple of a name and a type binds the name to the whole value, or to nothing; an array literal in a block may have the wrong size, and a `var` bound to one cannot be assigned; a tuple under a type assumption cannot be taken apart; and an `ensures` clause without its `provided` part crashes.

**L. Walk's checks when it loads a program, and a thread.**

- What it changes: walk only.

      trait X extends Y end
      trait Y extends X end

- Today, under walk: the run dies with a Java stack overflow and names no line.
- After: walk refuses the program when it loads it, 'Cyclic type hierarchy', as the compiled checker already does.
- Its other rows: a method over a `bool` static argument; a number literal's type written as a type parameter's bound; a top-level variable of function type keeps a generic function where it should take its instance; a spawned thread that throws, whose `val` and `wait` today spin forever; and one of the team's tests, which fails before the check it is named for.

**U. Characters past U+FFFF.**

- What it changes: the parser and four Java helpers that both paths run.

      c = char(128512)
      println(c.asString)

  128512 is U+1F600, a smiling face.
- Today: it prints U+F600, another character: the helper keeps the low 16 bits. The same in a concatenation and in a file written through a `Writer`, and the face written in quotes in a program does not parse.
- After: the face, in each place.
- Its other rows: short character names that begin with two hexadecimal digits, as `'BETA'` and `'DEL'`, are refused; and `n CHOOSE k` for two big integers that hold 3 and 5 answers 1, where the specification, and the other integer types, give 0.

**N. The library's numbers and comparisons.**

- What it changes: the one library, and Appendix I's text.

      m: ZZ32 = -8
      println(m DIVMOD 3)

- Today: refused, 'Operator DIVMOD is not defined.' The operators chapter specifies it and neither library declares it.
- After: `(-3, 1)`, the quotient and remainder of the floor division, as the chapter's table gives.
- Its other rows: `DIVREM`, the same for the truncating division; the floor and ceiling brackets and `round` of an integer missing from the interface; `LessThan CMP EqualTo` answers `GreaterThan`, the converse of `LessThan < EqualTo`; `LessThan LEXICO Unordered` answers `Unordered`, where the specification's table gives `LessThan`; `strToFloat("-1.5")` answers -28.5; `Maybe` has no `isNothing`; QuickCheck's generator of big integers shifts the wrong way; and Appendix I cites the library by line numbers that each library edit moves.

### The merge

- In each run, no two rungs edit one file of the code, the library or the tests.
- Two rungs of run 1 (K and G) and three of run 2 (L, U and N) edit Appendix I, each at its own entries, more than 50 lines apart.

### The measures

- **The checker count and the distance** stay 0 and 0. K, A, L, P, U and N run them, since they change what the two read: the checker's Scala, the library, or the parser.
- **microGPT:** no line changes. Its quick checks under walk stay 7 of 7 for both programs, checked at each commit stage. No rung edits a library function that microGPT calls in a way that changes its values. Its arrays of numbers are vectors, whose subscripts already check their bounds. Its loader holds one array of strings, the lines of the names file (`readLines` in `run-c4/src/FlatData.fss` and `apl/mg/FlatData2.fss`): that is a native array, so under walk each `names[d]` gains row 932's bounds test while the data loads. No value changes, and the training loop reads no such array.
- **Rows closed:** run 1 closes 27, run 2 closes 27, if each row stays small. A row that turns out larger is reported and stays open with its text corrected.
- **The record's text:** 29 FACTS entries name a row that the batch closes or teach a way around one, and 10 passages of the workers' skill do; the landing rewrites or drops each (section 6).
- **Values that walk prints change** where they were wrong: the comparisons, the string search, the mapped range's text, the typecase bindings, the character texts, `CHOOSE` and QuickCheck's data for big integers. Each such value is pinned by a test that recorded the defect; the test changes with the fix.

### What the batch leaves out

- **Fortify's rendering of `M1`** (row 66): Fortify is off the revival's path, by your decision on the 2D notation.
- **The APL base's `fill` with a function** (row 1117): the APL side quest is closed, by your decision; and its fix is in `explorations/apl/`, not in the tree. Listed for the coordinator.
- **The comparison runner's time limit** (row 532): its fix is in a tool under `explorations/`. Listed for the coordinator.
- **`IntMap`'s interface** (row 357): it waits for a medium change of the checker (row 354).
- **Walk's `tryatomic`** (rows 1110 and 1111) and **a helper's raised exception object** (row 1103): run 2 of climb batch 36 fixed them, and its landing closed the three rows.
- **A team test that no target runs** (row 327, `ChooseTest3.fss`): no test file names it, so no run can see the fix; whether to run the team's file is a choice the record does not settle.
- **A program named like a library component** (row 878): its test would be a program named like a library component, which in the test folder could stand in for the library's component in the other tests' runs; where such a test can live is not settled.
- **Walk's slow error message for a big integer** (row 384): the message is thrown away, so only the time a run takes shows the fix, and no gated test measures a time.
- **A `property` after a method** (row 125), taken out by the check before the launch: properties are not built, so after the fix the program still stops, with a raw Java error, 'Not yet implemented', that names no line, where today it gets a message with its line. No test can pass while the run crashes, so the row waits for the row on properties (row 122).

### The forks that wait for you

None. Each fork of section 3 builds within a decision on record, a sentence of the specification, an earlier ruling or the library's own contract, and each can be undone.

### Cost and time

The agents run on the regular tiers (`tier-mode.sh status` prints `regular`).

- **Run 1: about 6.8 million tokens written, 7.6 million with the reserve. The range is 5.8 to 8.8 million. About 8 hours 10 minutes, 9 hours with the reserve.** Four rungs with their skeptics write about 5.4 million, the fixed roles about 1.4 million. The reserve is 0.8 million and 50 minutes: one ruling on a rung with its repair, and a second gate.
- **Run 2: about 3.2 million tokens written. The range is 2.6 to 4.2 million. About 4 hours 30 minutes.** Repriced on run 1's measure (`reviews/batch-37-review.md`, section 7 and process finding 1): a small row at about 80 thousand and 12 agent-minutes, worker with skeptic, so its 27 rows about 2.2 million and a rung about 0.5 million; the fixed roles about 1.0 million. The reserve, 0.8 million for one ruling with its repair and a second gate, lies inside the range.
- **Each landing's own work** comes on top: climb batch 35's first landing wrote 5.78 million (`reviews/batch-35b-review.md`, section 7, span 1).
- The evidence, climb batch 36's first run on the regular tiers (`reviews/batch-36-review.md`, section 7): its rungs of three to five rows, each with its skeptic, wrote K 1.05, N 1.06, G 0.78 and C 0.86 million, its fixed roles 1.24 million; its workers took 46 to 79 minutes and its skeptics 27 to 37; its rung stage 3 hours 34 minutes for four rungs, two agents at a time; the gather 40 minutes, the review 19 beside the gate's 33, the commit stage 3.
- **Run 1 wrote 3.00 million in 4 hours 19 minutes,** 56 % under its estimate and below its range: the four rungs with their skeptics 2.03 million (K 0.60, G 0.49, A 0.48, P 0.45), the fixed roles 0.97 million, no reserve spent; a small row cost about 75 thousand and 11.8 agent-minutes, worker with skeptic, where the record priced it at about 0.2 million and 20 minutes of a worker (`reviews/batch-37-review.md`, section 7). The pricing below is run 1's, made before it ran; run 2's figures above replace it.
- So this batch's rungs, of six to eight small rows each, are priced at about 0.2 million a row beside a fixed 0.15 million each: K 1.4 million (seven rows, the checker's builds, the stages and its timing), G 1.3 (six rows, the compiled tracks), A 1.3 (eight rows of the library, its order of rebuilds), P 1.3 (six rows, the parser's and the checker's builds, its timing); W 1.1 (seven rows in five places of walk), L 1.2, U 1.1, N 1.3. The workers at about 20 minutes a row, 130 to 160 minutes each, the skeptics about 40; so the rung stage about 6 hours 35 minutes for run 1 and 6 hours 10 for run 2, two agents at a time. The fixed roles at 1.4 million, above climb batch 36's 1.24, since each gather closes 27 rows. The skeptics' 40 minutes are the figure most likely to be low: climb batch 36's took 27 to 37 minutes for three to five rows.
- **The disk.** The script stops a run under 1.5 GiB a rung plus 4 GiB, so four rungs need 10 GiB. Free at 17:42 UTC on 2026-11-29, with run 2 of climb batch 36's base build on the disk: 10.51 GiB (`df -P /home/user`, 11,021,780 blocks of 1,024 bytes available), 0.51 GiB above the floor. A fifth rung would need 11.5 GiB. At the check before the launch, 18:10 UTC, with run 2 of climb batch 36's two worktrees also on the disk: 10.81 GiB (11,332,892 blocks).

### Your review list from this record

Nothing waits for your answer. For your sight, the changes that a reader may want to look at once they land:

- **Values that walk prints, corrected:** `LessThan CMP EqualTo` becomes `LessThan`, and `LessThan LEXICO Unordered` becomes `LessThan` (rows 456 and 457, which an item of your review queue left "since each repair changes a value that walk prints"); the string search of row 607, left for you in climb batch 9 for the same reason; QuickCheck's random data for big integers (row 431).
- **One of the team's tests renamed and corrected:** `XXXNonValueOfValue` called a getter as `f()`, which walk refuses before the check the test is named for; it becomes `NonValueOfValue`, calls `self.f`, and asserts the refusal it was written for (row 1045).
- **A spawned thread that throws** (row 938): its `val` throws the exception and its `wait` returns, as the specification's section on threads says; the specification's note that deferred exceptions are not yet supported becomes true only of the compiled path, which compiles no `spawn` yet.
- **A bounds test on every subscript of a native array** (row 932): `array[\String\](2)[5]` raises the library's error, which a `catch` sees, in place of a raw Java exception. The library's other arrays already test their subscripts so; microGPT's one native array is its loader's array of strings ("The measures").
- **A `typecase` arm that mixes a name and a type**, as `(first, ZZ32) => first` (row 1065): the name takes its element, `"s"` for `("s", 3)`, where today it takes the whole pair. Whether a name that nothing declares may stand in such an arm at all is the open row 1064; this fix does not answer it, and the test stays a test of today's reading of that form.
- **An object's field names in its interface** (row 839): the export check now refuses a component whose object names a value parameter otherwise than its interface. No object of the library or of a gated test does (the check before the launch compared the 163 object headers that an api and its component both write with a parameter list).

## 3. The forks, with their defaults

**Consequential** means what the `coordinator` skill's `SKILL.md`, "The curator's role and decisions", gives: it reverses, bends or reads anew a decision on record; it touches microGPT's lines, speed or readability; it chooses among ways that the record does not settle, where the three principles split or are silent; or it cannot be undone.

### The consequential fork

None, by the planner's reading. What the record settles, and so is no fork:

- **That these defects are fixed now:** P-180 ("a defect is fixed, not only recorded in the gap ledger or taught in a skill as a workaround"; "Each rung fixes the open ledger rows that cite the files that it edits and need no decision"), and the go of 2026-11-29 that the brief quotes.
- **That a repair which changes a value that walk prints is no reserved point:** P-180. Rows 456 and 457 stood since review-queue item 110 ("left as they are since each repair changes a value that walk prints"), and row 607 since climb batch 9's rung S ("his because it changes a value walk prints", `PLAN-history.md`); each such value is pinned by a test that recorded the defect (`tests-writing.md`, "How a defect is recorded", 3), and the test changes with the fix.
- **Each row's answer:** its row and the source the row cites: the specification for rows 1006 (`juxtameaning.tex`, "a static error if an exponentiation is immediately followed by a subcripting or an exponentiation"), 881, 457, 332, 887, 938, 372 (the checker's refusal), 842 and 839 (`source-code.tex`, "Export Statements"); P-174 for row 1135; the library's own contract for rows 607 (`Generator`'s `IN`) and 932 (the subscript that the native arrays inherit, `get(offset(i))` in `ReadableArray`, which they override without the test); P-27 for row 109 ("a form that the library has for one number type, rank or sibling trait and lacks for another is the plainest case": `Vector` has `pmul`, `Matrix` lacks it); the comparison's own `<`, `EqualTo`'s `CMP` and the prelude's answer for row 456; an expected-failure test, which asserts the specification's answer, for each row that has one (section 4).
- **A team test's line respelled, its checked value kept:** the `fortress-repo` skill's `tests-writing.md`, "Names, comments, citations" ("If your change breaks a line of a test that the team wrote, respell the line and keep the value that it checks. Keep every assertion."), for row 1045, whose row offers the test's deletion as another way.
- **Appendix I is the revival's own text:** row 905's citations are rewritten without the revision form (`specification.md`).
- **Row 887's negative `n`:** review-queue item 333 holds it; the fix leaves it.
- **The prelude gains nothing:** P-37; row 881's compiled half goes at the switch-over.
- **Row 1065's form is not settled, and the fix does not settle it:** `(first, ZZ32) => first` holds a name that nothing declares, which both paths read as a binder; whether that form stands is the contested row 1064. Row 1068's fix, which the specification and the compiled path settle for a typed name, `(s: String, ZZ32)`, binds each name to the element at its position, and the evaluator cannot tell the two forms apart, so the value that `tests/TypecaseTupleArmMixedBinderWalk.fss` pins moves from the whole selector to the element. The test stays a plain test of today's reading of the form.

No rung edits a line of `explorations/run-c4/src/` or `explorations/apl/mg/`, and of the library functions that rungs A and N edit, microGPT calls none whose value changes. Its arrays of numbers are vectors, whose subscripts already check through `offset` (`Library/FortressLibrary.fss:2624-2628`). One array of microGPT is a native array: `array[\String\](cnt)` in `readLines` (`explorations/run-c4/src/FlatData.fss:76`, `explorations/apl/mg/FlatData2.fss:79`), since `array1` gives a `PrimitiveArray` at every element type that is no number type (`Library/FortressLibrary.fss:2845-2856`). So under walk each subscript of the names' array gains row 932's test, at load only (`FlatData.fss:77`, `:122-123`); no value changes. The planner's `grep` for `primitiveArray` printed nothing because the loader writes `array`.

### Forks the batch takes

Each fork below builds within a decision on record or chooses where the record leaves an implementation open, and each can be undone.

1. **X1. One record, two runs.** Run 1 is K, G, A and P; run 2 is W, L, U and N on run 1's landed tree. **Default: so.** The reasons: the disk floor, 1.5 GiB a rung and 4 GiB, holds four rungs against 10.51 GiB free; rungs A and N both edit `Library/FortressLibrary.fss` and `.fsi`; one sentence of Appendix I (`Specification/appendices/changes.tex:6615-6618` on run 1's base) named row 761 (rung L) and row 366 (rung G); since run 1 it ends with the gather's clause on row 1157 in place of row 366's (`:6600-6603`). Run 1 takes the four rungs whose rows the record most works around (section 2, "The two runs"). Ways not taken: three runs of smaller rungs, which cost a third set of fixed roles and a third landing; A and N as one rung of sixteen rows.
2. **X2. What the batch takes.** The 65 rows that the triage classes small, less the eleven of section 5, "Left out, each with its home": 54 rows. **Default: so.** No medium row is added to a rung: none is the same function as a rung's small rows with its way known and its test settled; section 8 lists the medium rows for a next batch.
3. **X3. One row at a time.** Each rung takes its rows in its section's order, each with its test first and its own commit. A row that turns out not to be small, because its fix reaches past the function its section names or its test cannot be written as the section gives it, is reported: its row stays open, with its whole new line in `record.md`, and the rung goes on to its next row. **Default: so.** The skeptic checks each row's commit as its own fix. For P-180's sentence "Each rung fixes the open ledger rows that cite the files that it edits and need no decision, or says in its report why a row stays", each rung lists the open rows that cite the files it edits (`ledger.py find --cites FILE`) and says in its report why each stays: in this batch, a row that the triage classes other than small stays for its class, as its triage file gives it (`compile-ladder/plan-37/triage/`), and the rung fixes no row beyond its section's. A row that the worker does not reach is reported as not started and stays open; no row is fixed without its test to save time.
4. **K1. The export check's three.** An api's field is met by a component getter of its name with no static or value parameters and its type, and one that the api declares `settable` or `var` by such a getter and a setter of its name, as the text gives it ("depending on whether the field is declared to be hidden and/or settable") and as `IndexBuilder` gives a setter to both; a `hidden` field keeps today's match; a `bool` static argument equals another of the same `BoolExpr` (a `BoolBase` by its value, a `BoolRef` by its name) and the same `lifted`, an `opr` one equals another of the same name, with its own test first, and `dim` and `unit` ones stay unequal, not built (row 26); an object's value parameters match only with the same names in the same order, since they name its fields, and a function's parameter names still do not count. **Default: so.** If the stages show an object of the library whose api names a value parameter otherwise than its component, row 839 is not small in this run, since the library is rung A's: report each such object and leave the row open.
5. **K2. The numeral joins and the array literal.** `numeralResult`, `joinNumerals` and `joinInto` take an atomic and a `tryatomic` expression to their body, as they take `SDo`; `joinNumerals` takes a `try` without `finally` to its block and its `catch` clauses' bodies, as `numeralResult` and `joinInto` already do; `tupleJoin` takes a `case` and a `try` to their branches, as its `if` case does, where the branches' types are the same; the array literal whose every element failed returns before it reads `dims.head`, so that each element's own error is reported. **Default: so.**
6. **G1. The code generator's six,** each the way its row gives: a repeated interface name dropped, the first kept in its place; the local tuple variable cast to the boxed tuple's class, as `CodeGen` casts tuples; row 413's measured patch, applied as it is; the `Any` case of the plain static argument given to the tuple's and the arrow's elements; a private method left unwrapped, as `<init>` and `<clinit>` are; the singleton read where no parameter is left after the `opr` ones. **Default: so.** Row 368's other half, a public method with an unmapped type and the message that names no method, stays its row's, rewritten.
7. **A1. The library's eight,** each the way its row gives, with these readings: `rangeContains` answers whether `c` stands at any index of `self.bounds[r]`, the library's contract of `Generator`'s `IN`, as row 607 records the way; the native arrays' three objects, `PrimitiveArray`, `PrimImmutableArray` and `PrimImmutableRR64Array`, subscript through `offset`, as `Array1` does, the third added since it has the same form; `Matrix`'s `pmul` is a dotted method, as `Vector`'s is, so no overload is added (P-27). **Default: so.**
8. **P1. The front end and the build,** each the way its row gives: an absent `default` clause gives a `dim` no default unit; an object expression's members are checked and named as an object's, not as a block's or the top level's; an undeclared operator in a chain is refused as in an operator expression; the grammar parser's folder is deleted when its JVM exits, by a shutdown hook that `RatsUtil.getTempDir` registers, and its test is a JUnit test that runs a child JVM, on `NodeHashJUTest`'s model; the two sweeps exclude the one library's suite as the misc track does, with no test. **Default: so.** Ways not taken for row 702: deleting the folder once its parser classes are loaded; a script in place of the JUnit test.
9. **W1. Walk's evaluator,** each the way its row gives: the branch that refuses a postfix operator after an exponentiation goes, and the other two refusals of that rule stay; a tuple pattern binds each name to the element at its position, and an element given by its type alone to no name, where the value is a tuple, for a typed name and for a name that nothing declares alike, without settling row 1064; a block's array literal of another size is refused with the top-level binding's message, and one bound to a `var` is bound mutable; a tuple under a type assumption is taken apart into its plain elements, as row 919's rule asks; a bare `ensures` desugars with no `provided` part. **Default: so.**
10. **L1. Walk's load checks and run time,** each the way its row gives: two `bool` static arguments compare by their values, as two sizes do; a cyclic hierarchy is refused at load with the checker's message, 'Cyclic type hierarchy'; a numeral type written as a static parameter's bound or a `typecase` arm's type is refused at load with walk's message for the other forms; a typed top-level variable receives the generic function's instance at its arrow type; the `val` of a spawned thread that completed abruptly throws its exception and its `wait` returns, and its `ready` answers `true`, as it does today; the team's `XXXNonValueOfValue` is respelled and promoted, not deleted. **Default: so.**
11. **U1. Characters past U+FFFF and ZZ's CHOOSE.** A character past U+FFFF is one code point where the parser and the four helpers meet it: written as itself, its surrogate pair; its text, `new String(Character.toChars(x))` where `x` is a valid code point, and today's form otherwise, since row 857 lets `char(-1)` exist; the short names are read before a hexadecimal code; `ZZ`'s `n CHOOSE k` is 0 where `k < 0`, or `n >= 0` and `k > n`, as the fixed widths answer, and a negative `n` stays review-queue item 333's. **Default: so.**
12. **N1. The library's numbers and comparisons,** each the way its row gives: `DIVREM` and `DIVMOD` declared on `Integral` with the bodies of their definitions in the operators chapter; `Integral`'s api states the brackets and `round` that its component declares; `LessThan`'s and `GreaterThan`'s `CMP` agree with their own `<`, as the prelude answers; `LEXICO` with `Unordered` follows the specification's table; `strToFloat` reads a leading minus and sums at `ZZ`; `isNothing` is `NOT self.holds`; `perturb` peels 32 bits by a right shift; Appendix I cites each declaration of the library by its name and file. **Default: so.**

## 4. The rungs

Each rung's section is its worker's brief. The briefing keys of section 1 give the decisions, rows and code that the rung rests on. A line citation of run 1's sections is of the code of run 2 of climb batch 36's landing, `c1e4e30855`, on which every section was read again on 2026-11-29 (section 6, "Before the launch", step 2); in the files that landing did not edit, that is `main`'s code at `e444203b2a`, as the triage files read it at `f9d6b40514`. A line citation of run 2's sections is of run 1's landed tree, `5e0ff14a7a`, on which they were read again on 2026-11-30 (section 6, "Before the launch", the paragraph for run 2); where a section of run 2 cites a file that a rung of run 1 edited, find its place by its member and its words. The record's forks are section 3's. Each triage worker's cell for a row, with the reproducer it ran, is in `compile-ladder/plan-37/triage/`, slice by slice. The skill is cited by its sections.

Every rung works its rows in its section's order, one at a time (fork X3): for each row, its test first, seen failing on the base through the harness with the expected failure echoed (`tests-writing.md`, "The order"), then its fix, its test passing, and its own commit. A row that turns out not to be small is reported, not widened. Each promoted expected-failure test keeps its three or two files, renamed without `XXX` and its keys rewritten to the behaviour after the fix (`tests-writing.md`, "Promoting an `XXX` test").

### K. The checker's small defects: three of the export check, three of the numeral joins, and an array literal that crashes it (rows 842, 768, 839, 1074, 1075, 1043 and 1129)

**The mission.** Seven defects of the compiled checker, each a few lines in one function, each with its way in its row and in the triage (`plan-37/triage/slice-3.md` for 768, 839 and 842; `slice-6.md` for 1043, 1074, 1075 and 1129). Three are in the export check, `scala_src/typechecker/ExportChecker.scala`, which compares a component with the apis it exports; three in the numeral joins of `scala_src/typechecker/impls/Functionals.scala`, which carry a declared type into the result positions of a block, a conditional or a tuple; and one in the array literal's case of `scala_src/typechecker/impls/Misc.scala`. You fix them one at a time.

**The decisions this rung builds.** P-180; the export rule of `Specification/basic/components/source-code.tex`, "Export Statements" ("A field declaration is satisfied by a (possibly implicit) getter and/or setter declaration"); P-173 for a numeral that converts where it stands; P-148 for the checker's timing. Section 3's forks X3, K1 and K2.

**What you build, in order.**
1. **Row 842, a getter for an api's field.** The test: promote `compiler_tests/XXXExportFieldByGetter` (its `.fsi`, `.fss` and `.test`) to `ExportFieldByGetter`; its key `compile_err_contains=different field` becomes a plain compile that passes. Seen failing on the base, as the plain name: 'due to different field x'. Add a client that reads the field through the getter and runs, if the pair links; if the read fails at run time, give it a row, `NEW-K-<n>`. The fix (fork K1): `equalMember` (`ExportChecker.scala:878-891`) matches an api's field only by a component field; match an api's `SVarDecl` by a component getter of its name, with no static or value parameters and its type, and one whose modifiers hold `settable` or `var` by such a getter and a setter (`IndexBuilder.scala:417` gives a setter to both); a `hidden` field keeps today's match. Write a test of the `settable` form first if you build it. `equalAbstractMember` (`:863-875`) holds the reverse case, a field for an abstract getter, to copy; `handleOne` (`:835-851`) emits 'different field'.
2. **Row 768, a `bool` static argument.** The test: promote `compiler_tests/XXXExportBoolStaticArg` (`.fsi`, `.fss`, `.test`) to `ExportBoolStaticArg`; its key `compile_err_contains=does not define all declarations` becomes a plain compile that passes. The fix (fork K1): `equalStaticArgs` (`:674-681`) has only `STypeArg` and `SIntArg` cases and `case _ => false`; add a case for two `SBoolArg`s that compares their `BoolExpr` (a `BoolBase` by its value, a `BoolRef` by its name) and `lifted`. For two `SOprArg`s by their names, write a compile test first, an api's and its component's declaration over an `opr` static argument: the row has that case by reading only; if the pair compiles on the base, leave the case out and say so. The `dim` and `unit` cases stay `false`.
3. **Row 839, an object's value parameters' names.** The test first: a new compiled test, `compiler_tests/ExportValueParameterNames`, with an api's `object Np(a: ZZ32)` and a component's `object Np(z: ZZ32)`, and a second pair with swapped names, `Tq(b: ZZ32, a: ZZ32)` for `Tq(a: ZZ32, b: ZZ32)`: each refused, with the message that the check gives a differing object header. Seen failing on the base: both compile, rc 0. `compiler_tests/ExportVarObjectParameter`, where only `var` differs, must stay green. The fix (fork K1): `equalParams` (`:693-705`) binds both names and compares neither; `equalOptListParams` (`:713-719`), used only for object headers (`:375`, `:738`), compares the two lists' names too, by `equalNames`. Functions keep `equalListParams` (`:647`), whose names do not count. Then the stages: if the distance rises, an object of the library names a value parameter in its api otherwise than in its component; report each such object, with its two names, and leave row 839 open (fork K1): the library is rung A's in this run. The check before the launch compared, by a script, the 163 object headers that an api and its component both write with a parameter list, in every folder of the tree: none of the library differs; two differ outside it, `BigReduction` of `ProjectFortress/BirdyLib/Util` and `EscapedElement` of `ProjectFortress/syntax_abstraction_tests/Regex`, which no gated test compiles.
4. **Row 1074, a `try` that ends in numerals.** The test: promote `compiler_tests/XXXNumeralEndsUntypedTryCompiled` (its key `compile_err_contains=NaturalNumeral cannot be written`) to `NumeralEndsUntypedTryCompiled`, a compile that passes, and a run that checks the value where the code generator runs the first form. The fix (fork K2): `joinNumerals` (`Functionals.scala:1442-1457`) has cases for a numeral, a block, a `do`, a local declaration, an `if` and a `case`, none for a `try`; add a case for `STry(_, body, catchC, _, None)` that joins its block and its `catch` clauses' bodies by `all`, as `numeralResult` (`:1434-1435`) and `joinInto` (`:1482-1491`) already take it. The row's second form, after a local declaration, stops the code generator, 'Error trying to close method scope', which this fix does not cure: give row 1074 a whole new line for that form, or a new row.
5. **Row 1075, a tuple binding to a `case` or a `try`.** The test: promote `compiler_tests/XXXNumeralTupleBranchesUntypedCompiled` (its key `compile_err_contains=but left-hand side is a tuple of 2 variables`). The fix (fork K2): `tupleJoin` (`:1392-1418`) has cases for a tuple, a block, a `do`, a local declaration, a local function and an `if`; add `SCaseExpr` and `STry` cases built as its `SIf` case (`:1410-1415`), mapping `block` over the branches' bodies and checking that their types are the `same`.
6. **Row 1043, an atomic expression's numeral arms.** The test: promote `compiler_tests/XXXAtomicExprNumeralArms` (its key `compile_err_contains=NaturalNumeral cannot be written`). The fix (fork K2): an `SAtomicExpr` case, and an `STryAtomicExpr` case, in `numeralResult` (`:1428-1439`), `joinNumerals` and `joinInto` (`:1460-`), each passing to the body as the `SDo` case does; `Misc.scala:451-454` types `SAtomicExpr` from its body. Then run `compiler_tests/XXXAtomicExprNumeralBody`, `atomic 1`'s verification failure, once: it is row 322's cause in the code generator; promote it if it passes, and otherwise give row 1043 a whole new line for that half.
7. **Row 1129, an array literal whose every element fails.** The test first: a new compiled test, `compiler_tests/ArrayLiteralElementFailsCompiled`, an array literal whose only element fails to check, with `compile_err_contains=` that element's own message, under the prelude. Seen failing on the base: the checker throws, 'head of empty list' (the suite-compiled probe's 22 programs of `tests/`, as `tests/TopLevelArrayLiteralElement.fss`, meet it). The fix (fork K2): `Misc.scala:906` sets `failed` where an element has no type, and `:907` takes `dims.head` with no check; return before `:907` where `failed` holds and `dims` is empty.
8. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, on your final code (`tests-running.md`, "When to run a whole suite").
9. **The stages** once on your final tree, and the checker's timing before and after (P-148; `compiler.md`, "The checker's time").

**The stages.** Both, once.

**Rows.** The gather closes each fixed row through `ledger.py close` with its commit and test: 842, 768, 839, 1074, 1075, 1043 and 1129. Give in `record.md` the whole new line of row 1074 for its second form and of row 1043 for `atomic 1`, where they stay, or a new row for each.

**Specification.** `grep -rn '~842\|~768\|~839\|~1074\|~1075\|~1043\|~1129' Specification --include=*.tex` prints four places on the base, all in Appendix I: `Specification/appendices/changes.tex:4858-4862` (row 839, "one whose two value parameters have each other's names satisfies the exported one too"), `:4863-4867` (row 842, "a component's trait that declares a getter \VAR{x} for the exported trait's field \VAR{x} is refused"), `:5609-5612` (row 1074) and `:5612-5614` (row 1075). Take out each clause that your fix makes false, keeping each sentence's other clauses whole, and list it before and after.

**For the landing.** FACTS entries that name your rows: F-282, F-288 and F-294 (row 839), F-294 and F-297 (row 842), F-374 (row 1043), F-380 (rows 1074 and 1075). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `scala_src/typechecker/ExportChecker.scala` (`equalStaticArgs`, `equalOptListParams`, `equalMember`, and `handleOne` only for its message); `scala_src/typechecker/impls/Functionals.scala` (`numeralResult`, `joinNumerals`, `joinInto`, `tupleJoin`); `scala_src/typechecker/impls/Misc.scala` (the array literal's case, `:895-915`); the clauses of `changes.tex` named; your tests. Not: the library (rung A's); the code generator (rung G's); walk; microGPT.

**Reserved points.** A model line: none. A line of the library that the checker now refuses (the distance rising). A team test's checked value or pinned message changed.

**Overlaps by file.** `Specification/appendices/changes.tex` with rung G, at other entries: K keeps to `:4858-4867` and `:5609-5614`.

### G. The code generator's and the run time's small defects: a repeated parent, a local tuple variable, a dispatched arm with a generic bound, a tuple that holds Any, a private helper method and an opr parameter (rows 790, 396, 413, 889, 368 and 366)

**The mission.** Six defects of the code generator and the compiled run time, each a few lines in one method, each with its way in its row and in the triage (`plan-37/triage/slice-2.md` for 366 and 396; `slice-4.md` for 413; `slice-6.md` for 368, 790 and 889). Each program compiles today, or the checker accepts it, and then the compile, the link or the class load fails. You fix them one at a time, with the verifier on (`compiler.md`, "Running").

**The decisions this rung builds.** P-180. Section 3's forks X3 and G1.

**What you build, in order.**
1. **Row 790, a trait listed twice.** The test: promote `compiler_tests/XXXDuplicateExtendsEntry` (its run, `run_out_contains=REACHED`) with `DuplicateExtendsEntryLink.test` to `DuplicateExtendsEntry`, a link and a run with `run_out_contains=PASS`, the program printing `PASS` last. The fix (fork G1): `NamingCzar.extendsClauseToInterfaces` (`compiler/NamingCzar.java:887-914`) writes one interface for each `extends` entry and never checks for a repeat; drop a repeated name before returning the array, keeping the first's place (a `LinkedHashSet`). Its two callers, `CodeGen.java:5029` and `:6058`, read only the array and its first element. If the test then fails with 'Duplicate method', a repeated entry also writes two forwarders of one method: the row is not small; report it.
2. **Row 396, a local mutable variable of tuple type.** The test: promote `compiler_tests/XXXTupleLocalVarCompiledRungC` (its run's keys `run_out_does_not_contain=REACHED` and `run_err_contains=java.lang.ClassFormatError`) to `TupleLocalVarCompiled`, a link and a run with `run_out_contains=PASS`. The fix (fork G1): `LocalMutableVar.pushValue` (`compiler/codegen/VarCodeGen.java:550`) and `MutableTaskVarCodeGen.pushValue` (`:733`) cast with `CHECKCAST NamingCzar.jvmTypeDesc(fortressType, ifNone, false)`; cast to the boxed tuple's class instead, as `CodeGen` does with `generalizedCastTo(mv, NamingCzar.jvmBoxedTypeName(...))` (`CodeGen.java:2580`, `:2677`; `NamingCzar.java:1261`). The store side was not traced: if the run then fails at the store, report it.
3. **Row 413, a dispatched arm with a concrete generic bound.** The tests: promote `compiler_tests/XXXNatBoundDisp` (the sized form, its compile stopping 'Expecting a TypeArg when checking genericity') and `XXXTypeBoundDisp` with `TypeBoundDispLink.test` (the type form, dying at load 'Unable to read serialized data'). The fix (fork G1): apply the measured six-line patch, `git show 'ab067d9b6^:explorations/compile-ladder/rung-size-runtime/probes/xxx-red-demo-fix.patch'`, by hand at today's lines: in `OverloadSet.generateRTTIfromStaticType` (`compiler/OverloadSet.java:1904-1927`) emit a size argument by `MethodInstantiater.sizeReference` and call the stem's RTTI factory (`CodeGen.stemFromId`, `Naming.stemClassToRTTIclass`) in place of the factory of the instance's descriptor (`:1917-1918`); in `isGeneric` (`:1930-`) take an `IntArg` that holds an `IntRef` as generic (`:1938-1941`). Every helper the patch calls exists (`MethodInstantiater.java:157`, `Naming.java:1062`, `CodeGen.java:9109`, `NamingCzar.java:2018`).
4. **Row 889, a tuple that holds `Any` in an `extends` clause.** The test: promote `compiler_tests/XXXExtendsGenericAtTupleOfAny` (its key `compile_exception_contains=NullPointerException`) to `ExtendsGenericAtTupleOfAny`, a compile, and a link and a run with `PASS` where the program links. The fix (fork G1): in `CodeGen.generateTypeReference` (`compiler/codegen/CodeGen.java:6701-6857`) the tuple branch (`:6741-6749`) and the arrow branch (`:6769-6776`) pass an `AnyType` element with a null name (`:6748`, `:6775`); give each the `AnyType` case of the plain-argument branch (`:6795-6801`), which names `WellKnownNames.anyTypeLibrary()` and `anyTypeName`.
5. **Row 368, a private helper method with an unmapped type.** The test first: a compiled test, `compiler_tests/NativeHelperPrivateUnmappedCompiled`, that binds a public method of a helper class of its own under `nativeHelpers/`, a class that also holds a private static method with a `Class<?>` parameter, as `compiler.md`, "Natives", gives for a helper of the compiled path. Seen failing on the base: 'No Fortress type (yet) for foreign Java type descriptor 'Ljava/lang/Class;''. The fix (fork G1): `FortressMethodAdapter.visitMethod` (`compiler/nativeInterface/FortressMethodAdapter.java:257-272`) wraps every method but `<init>`, `<clinit>` and unsayable descriptors; skip a method whose `access` has `Opcodes.ACC_PRIVATE`. No wrapper can call another class's private method, so no program changes. Give row 368 a whole new line for what stays: a public method with an unmapped type, and a message that names no method.
6. **Row 366, an object whose only static parameter is an `opr`.** The test: promote `compiler_tests/XXXOprParamRungS` (its run, `run_out_contains=REACHED`) with `OprParamRungSLink.test` to `OprParamOnlyObjectCompiled`, a link and a run that assert `Op[\+\]` and print `PASS`. The fix (fork G1): in `MethodInstantiater.rttiReference` (`runtimeSystem/MethodInstantiater.java:95-143`), the `opr` parameters are removed (`:120`) and the factory is called with what is left (`:130-132`); where nothing is left, `GETSTATIC` the RTTI class's singleton, `Naming.RTTI_SINGLETON`, as the non-generic branch does (`:140`). F-39 names a three-line change of this method, measured on the probe `compile-ladder/rung-default-rendering/probes/skeptic/SkOprParam.fss` and not landed: start from it.
7. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, on your final code.

**The stages.** None. List your files (`STAGE_BLIND`).

**Rows.** The gather closes each fixed row through `ledger.py close`: 790, 396, 413, 889 and 366; row 368 is rewritten for its other half, as step 5 says.

**Specification.** `grep -rn '~790\|~396\|~413\|~889\|~368\|~366' Specification --include=*.tex` prints one place on the base: `Specification/appendices/changes.tex:6615-6618`, "\KWD{bool} is not usable (rows~307 and~761), and a compiled generic object with an \KWD{opr} parameter fails when it runs (row~366)". Take out the clause on row 366 and keep the clause on `bool`, which rung L of run 2 edits; list it before and after. Say too whether the list of what is not built, `Specification/fortress/preamble.tex:105-106` ("\KWD{opr} static parameters in compiled code"), stays true after your fix.

**For the landing.** FACTS entries that name your rows: F-39 (row 366), F-129 (row 413), F-268 and F-315 (row 889), F-106 (row 368). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `compiler/NamingCzar.java` (`extendsClauseToInterfaces`); `compiler/codegen/VarCodeGen.java` (the two `pushValue`s); `compiler/OverloadSet.java` (`generateRTTIfromStaticType`, `isGeneric`); `compiler/codegen/CodeGen.java` (`generateTypeReference`); `compiler/nativeInterface/FortressMethodAdapter.java` (`visitMethod`); `runtimeSystem/MethodInstantiater.java` (`rttiReference`); the helper class of your test under `nativeHelpers/`; the clause of `changes.tex` named; your tests. Not: the checker (rung K's); the library (rung A's); walk; microGPT.

**Reserved points.** A model line: none. A program of the compiled tracks that changes its verdict, besides your tests.

**Overlaps by file.** `Specification/appendices/changes.tex` with rung K, at other entries: G keeps to `:6615-6618`.

### A. The library's arrays, lists and strings: a shifted slice, a string's range search, a mapped range's reverse, a matrix product, a pure list's two defects, an api comment and the native arrays' subscripts (rows 808, 607, 603, 109, 824, 355, 674 and 932)

**The mission.** Eight defects of the interpreter's library, the one library, in its arrays, lists and strings, each a line or a declaration, each with its way in its row and in the triage (`plan-37/triage/slice-5.md` for all but 355; `slice-6.md` for 355). Row 808 is the case of the study of 2026-11-29 (`coordinator/postmortem-2026-11-24-record-regrowth/evidence/pilot-review/c-defects.md`, section 1): a four-character fix, known since October. You fix them one at a time. Run 2 of climb batch 36 edited `Library/FortressLibrary.fsi` and `.fss` before you (its rungs F and B: the getter `asRR64` and four boolean operators); each line of the two files that this section cites stands there on its landed tree, your base.

**The decisions this rung builds.** P-180. The library's own contracts: `Generator`'s `IN` (the comment in `Library/FortressLibrary.fsi` on `Generator`) for row 607, the api's checked subscript of `Array1` for row 932. P-27 for row 109: a form that the library has for one sibling trait and lacks for another goes into the library, in the library's own way. Section 3's forks X3 and A1.

**What you build, in order.**
1. **Row 808, a shifted `Array2`'s slice.** The test: promote `tests/XXXArray2ShiftedSlice.fss` to `Array2ShiftedSlice.fss`. The fix: in `SubArray2`'s `subarray` (`Library/FortressLibrary.fss:3083`, the object at `:3066`), `index(on0 - bo0, on1 - bo1)` becomes `index(on0 - b0, on1 - b1)`, `b0` and `b1` being the object's own static parameters. F-279 says a shift of a slice, a column or a row ends in Java's `ArrayIndexOutOfBoundsException`; check `Col` and `Row` (`:3093`, `:3104`) in the test, and report what the fix does not cover.
2. **Row 607, `FlatString.rangeContains`.** The test: `tests/StringPieces.fss:74` and `:75` pin today's two wrong `false` answers; rewrite each to `true` and see the test fail on the base. The fix (fork A1): `Library/FlatString.fss:115`, `self.javaIndexOf(c) IN self.bounds[r]` (written with the element sign), becomes `BIG OR [i <- self.bounds[r]] (self.get(i) = c)`, in the library's own spelling of the big operator and the generator. `CatString`'s `rangeContains` answers through its flat halves and follows.
3. **Row 603, the mapped sequential range's `reverse`.** The test first: a walk test that `seq(0:6:2).map(fn x => x + 1).reverse` gives the elements 7, 5, 3, 1 as a mapped indexed value, and `tests/RangeDeclarations.fss:58`, which pins `SimpleReversedIndexed(mapped(seq(0,2,4,6)))`, rewritten to the answer after, `mapped(6,4,2,0)`, which the parallel twin prints today for `(0#4).map(f).reverse.asString`; seen failing on the base. The fix: declare `getter reverse(): Indexed[\F,I\] = SimpleMappedIndexed[\E,F,I\](g0.reverse, f0)` in `SimpleMappedSeqIndexed` (`Library/FortressLibrary.fss:4574-4590`), and its header in the api's object (`Library/FortressLibrary.fsi:2564-2577`). Its parallel twin `SimpleMappedIndexed` (`.fss:4026`) gets `MappedGenerator`'s (`:4010`); `Indexed.reverse` answers `Indexed[\E,I\]` (`.fsi:1425`).
4. **Row 109, `Matrix`'s `pmul`.** The test first: a walk test of `u.pmul(u)` for a `Matrix[\RR64,2,2\]`, seen failing on the base: 'Cannot find definition for method pmul given receiver __DefaultMatrix[\RR64,2,2\]'. The fix (fork A1): `pmul(v: Matrix[\T,s0,s1\]): Matrix[\T,s0,s1\] = cast[\Matrix[\T,s0,s1\]\](ivmap[\T\](fn (i:(ZZ32,ZZ32), e:T):T => e v.get(i)))` in `trait Matrix`, beside its `+`, `-` and `scale` in the same form (`Library/FortressLibrary.fss:3112-3128`), and its header in the api's `trait Matrix` (`.fsi:1893`); `Vector`'s `pmul` is the model (`.fss:2801-2802`, `.fsi:1781`).
5. **Row 824, a pure list's strided subscript.** The test: promote `tests/XXXPureListStridedSubscriptObjectsWalk.fss`. The fix: `Library/PureList.fss:73`, `<| self[i] | i <- r |>` inside `opr [n:Range[\ZZ32\]]` (`:68-75`), becomes `<|[\E\] self[i] | i <- r |>`, as `Library/List.fss:151` writes it. `PureListStridedSubscriptWalk` stays as it is.
6. **Row 355, `PureList`'s api header.** The test first: a one-library compile test, `one_library_tests/OneLibraryPureListImport`, of a program that imports `PureList` and uses a list; seen failing on the base, 'The static argument E does not satisfy the corresponding bound Equality[\E\]'. The fix: `Library/PureList.fsi:41` takes the component's `extends` clause (`PureList.fss:41-42`: `ZeroIndexed[\E\]` and the conditional `LexicographicOrder`), and `:75`'s `zip[\F\](other: List[\F\])`, which neither the component nor `List.fsi` declares, goes. Run walk's `tests/PureListQuick.fss` and `ListNullPointer.fss` after it. If the compile then stops at an error of `PureList`'s component, the row is not small: report it, with the error.
7. **Row 674, the api's advice on a range subscript.** No test: a comment (`tests-writing.md`). The advice "`(bounds())[r]` in order to narrow and bounds check the range r" (`Library/FortressLibrary.fsi:1446`, and the same at `.fss:2253`) becomes `self.bounds.narrowToRange(r)`.
8. **Row 932, a native array's subscript out of bounds.** The test first: a walk test, `tests/NativeArraySubscriptBoundsWalk.fss`, that reads and writes index 5 of `array[\String\](2)`, and reads one of an immutable array, each inside a `try` that catches the library's subscript failure (`FailCalled`, as a vector's subscript raises); seen failing on the base, the run ending 'Index 5 out of bounds for length 2'. The fix (fork A1): in `ProjectFortress/LibraryBuiltin/NativeArray.fss`, `PrimitiveArray`'s `opr [i:ZZ32]` and `opr [i:ZZ32] :=` (`:17`, `:19`), `PrimImmutableArray`'s (`:29`) and `PrimImmutableRR64Array`'s (`:39`) take `offset(i)`: `self.get(offset(i))`, `self.put(offset(i), v)`. `offset` is `ReadableArray1`'s (`Library/FortressLibrary.fss:2624-2628`), base 0. The subscript that these objects override is `ReadableArray`'s, `get(offset(i))` (`.fss:2384`, and `put(offset(i),v)` at `:2457`), so the fix gives them the inherited test. The library's own arrays read their storage through `get` and `put` (`.fss:2808-2811`), so their subscripts do not change. One array of microGPT is of this kind, the names' array of strings that `readLines` makes with `array` (`explorations/run-c4/src/FlatData.fss:76`, `explorations/apl/mg/FlatData2.fss:79`): its subscripts gain the test at load, and its values do not change; you edit neither file.
9. **Walk's suite once,** `ant testSystem`, and `ant testOneLibrary`, on your final code.
10. **The stages** once on your final tree.

**The stages.** Both, once.

**Rows.** The gather closes each fixed row through `ledger.py close`: 808, 607, 603, 109, 824, 355, 674 and 932.

**Specification.** `grep -rn '~808\|~607\|~603\|~109\b\|~824\|~355\|~674\|~932' Specification --include=*.tex` prints nothing on the base: list any sentence that your change makes false, or none.

**For the landing.** FACTS entries that name your rows: F-279 (row 808), F-83 and F-286 (row 607), F-82 (row 603), F-152 and F-264 (row 109), F-285 (row 824), F-225 (row 355). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `Library/FortressLibrary.fss` (`SubArray2.subarray`, `SimpleMappedSeqIndexed`, `trait Matrix`, the advice comment) and `Library/FortressLibrary.fsi` (`SimpleMappedSeqIndexed`'s object, `trait Matrix`, the advice comment); `Library/FlatString.fss` (`rangeContains`); `Library/PureList.fss` (`opr [n:Range[\ZZ32\]]`) and `Library/PureList.fsi` (`trait List`'s header and `zip`); `ProjectFortress/LibraryBuiltin/NativeArray.fss` (the subscripts); your tests and the lines named. Not: the numbers and comparisons of `FortressLibrary`, rung N's in run 2; the prelude (P-37); walk's Java; microGPT.

**Reserved points.** A model line: none. A value that walk prints changed, beyond the lines named. A demo that no longer reaches its end.

**Overlaps by file.** None.

### P. The front end and the build: a dim without its default, an object expression's getter and fields, an undeclared operator in a chain, a grammar parser's folder and two sweeps (rows 27, 128, 127, 1118, 702 and 1116)

**The mission.** Six defects of the front end, which both paths run, and of the build, each a few lines, each with its way in its row and in the triage (`plan-37/triage/slice-1.md` for 702 and 1116; `slice-2.md` for 27; `slice-3.md` for 127, 128 and 1118). The parser's grammar is Rats! (`parser/*.rats`): the build makes the parser again when a `.rats` file is newer (`build-and-caches.md`). The compiled path cannot compile an object expression (row 375), so the tests of rows 127 and 128 are walk's. You fix them one at a time.

**The decisions this rung builds.** P-180; `Specification/basic/expressions/object.tex`, "Object Expressions", for rows 127 and 128; P-148 for the checker's timing, since the disambiguator is Scala under `scala_src/`. Section 3's forks X3 and P1.

**What you build, in order.**
1. **Row 27, a `dim` without a `default` clause.** The test first: a walk test, `tests/DimWithoutDefaultWalk.fss`, with `dim Length` that prints a line; seen failing on the base, 'null is not a valid unit name.' The fix (fork P1): in the `dim` rule (`parser/OtherDecl.rats:74-80`), where the absent clause `a3` is `null`, give the declaration no default unit (`Option.none`), and log 'is not a valid unit name' only for a clause that is no `Id`. `tests/dimensionUnitDecl.fss` writes `dim` with its clauses and stays as it is.
2. **Row 128, a getter in an object expression inside a `do` block.** The test first: a walk test, `tests/ObjectExprGetterInBlockWalk.fss`, whose object expression is the last expression of a `do` block, after a local binding, as `mk(k: ZZ32): Nd = do c = k; object extends Nd getter data(): ZZ32 = c end end` written over its lines; seen failing on the base, 'getter cannot modify a local function, data'. An object expression that is the right-hand side of a block's first binding runs today, since the binding's body block ends first and clears `inBlock`: that form does not show the defect. The fix (fork P1): `SyntaxChecker.forObjectExpr` (`parser_util/SyntaxChecker.java:170-174`) sets only `inObject`, and `forFnDecl` tests `inBlock` first (`:285-288`); save `inBlock`, set it false for the object's members and restore it; and make `forBlock` (`:340-344`) restore `inBlock`'s old value at its end, not set it false.
3. **Row 127, an object expression's fields read as top-level names.** The test first: a walk test, `tests/ObjectExprFieldNamesWalk.fss`, with two object expressions that each declare a field `data`, and one beside a top-level variable `data`, each field on a line of its own (`object data: ZZ32 = 1 end` on one line is a syntax error today); seen failing on the base, 'Top-level variable data is already declared.' The fix (fork P1): `ExprDisambiguator`'s `SObjectExpr` case (`scala_src/disambiguator/ExprDisambiguator.scala:329-348`) never sets `inTraitOrObject`, so its `SVarDecl` case (`:308-313`) adds each field to `topVars`; save `inTraitOrObject`, set it true while walking the expression's `decls`, and restore it, as the `SObjectDecl` case does (`:185-190`). The same flag keeps the expression's methods out of `topFns` (`:287`).
4. **Row 1118, an undeclared operator as a link of a chain.** The test: promote `tests/XXXUndeclaredChainOperatorWalk.fss` with its `.test` (its key `load_exception_contains=APPROX is not defined.`). The fix (fork P1): `ExprDisambiguator.walk` has no case for a `Link` (`Link(FunctionalRef op, Expr expr)`, `ProjectFortress/astgen/Fortress.ast:1926`); add `case SLink(info, op, expr)` beside the `SOpExpr` case (`:498-503`), calling `opRefHelper(op)` and reporting 'Operator X is not defined.' as it does. The compiled path desugars a chain before the disambiguator, so only walk changes.
5. **Row 702, a grammar parser's folder that no run deletes.** The test first: a JUnit test, `syntax_abstractions/rats/RatsTempDirJUTest.java`, which `testFast`'s misc track runs: it starts a child JVM, on `NodeHashJUTest`'s model (`nodes_util/NodeHashJUTest.java:73-82`), with a fresh `java.io.tmpdir`, which calls `RatsUtil.getTempDir()`, writes a file in the folder and exits; the test then asserts that the fresh folder holds no `fortress*rats` folder. Seen failing on the base. The fix (fork P1): `RatsUtil.getTempDir` (`syntax_abstractions/rats/RatsUtil.java:138-145`) makes the folder by plt's `IOUtil.createAndMarkTempDirectory`, which marks the folder alone for deletion, and a folder that holds files is not deleted; register a shutdown hook that deletes the folder with its files. Its one caller is `RatsParserGenerator.java:31`. Then run the gated grammar test, `syntax_abstraction_tests/ForUse.fss`, once.
6. **Row 1116, the build's two sweeps.** No test: a build file's edit has none, as a documentation edit has none. Add `<exclude name="**/OneLibraryJUTest.class"/>` to the fileset of `testUntil` (`build.xml:1318-1353`, its includes at `:1336-1337`) and of `testCruiseControl` (`:1391-1430`, its includes at `:1410-1411`), as the misc track has at `:1295`. Quote the two filesets before and after; no gate step runs these targets.
7. **The whole suites once,** `ant testSystem` and `ant testQuick`, on your final code: the parser, the syntax check and the disambiguator run on both paths.
8. **The stages** once on your final tree, and the checker's timing before and after (P-148; `compiler.md`, "The checker's time").

**The stages.** Both, once.

**Rows.** The gather closes each fixed row through `ledger.py close`: 27, 128, 127, 1118, 702 and 1116. Row 125, a property after a method, is not yours: it waits for row 122, and `nodes_util/NodeUtil.java` stays as it is.

**Specification.** `grep -rn '~27\b\|~128\|~127\|~1118\|~702\|~1116' Specification --include=*.tex` prints nothing on the base: list any sentence that your change makes false, or none.

**For the landing.** FACTS entries that name your rows or teach a way around one: F-403 (row 1118); F-203, the setup script's removal of old parser folders (row 702). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry and no tool under `explorations/`.

**Files.** `parser/OtherDecl.rats` (the `dim` rule); `parser_util/SyntaxChecker.java` (`forObjectExpr`, `forBlock`); `scala_src/disambiguator/ExprDisambiguator.scala` (the `SObjectExpr` case and a new `SLink` case); `syntax_abstractions/rats/RatsUtil.java` (`getTempDir`); `build.xml` (the two filesets); your tests. Not: `parser/Literal.rats` and `nodes_util/ExprFactory.java` (rung U's, in run 2); walk's evaluator; the library; microGPT.

**Reserved points.** A model line: none. A line of the library or a team test that the parser, the syntax check or the disambiguator now refuses. A demo that no longer reaches its end.

**Overlaps by file.** None.

### W. Walk's evaluator: a postfix operator after a power, a typecase's tuple patterns, two block array literals, a tuple under a type assumption and a bare ensures (rows 1006, 1068, 1065, 1022, 1024, 920 and 119)

**The mission.** Seven defects of walk's evaluator, in five places, each a few lines, each with its way in its row and in the triage (`plan-37/triage/slice-1.md` for 1006 and 119; `slice-3.md` for 920; `slice-5.md` for 1022, 1024, 1065 and 1068). Each program runs on the compiled path, or the specification settles it, and walk departs. You fix them one at a time. Run 2 of climb batch 36's rung T edited `Evaluator.java`'s `forTryAtomicExpr` before you, three lines at `:229-231`, which moved each later line of the file down 3, as the lines below give them; keep to the members named here.

**The decisions this rung builds.** P-180; `Specification/basic/operators/juxtameaning.tex`, "Juxtaposition", for row 1006. Section 3's forks X3 and W1.

**What you build, in order.**
1. **Row 1006, a postfix operator after a power.** The test: promote `tests/XXXPostfixAfterExponentiation.fss` to `PostfixAfterExponentiation.fss`. The fix (fork W1): in `Evaluator.forOpExpr`'s postfix case (`interpreter/evaluator/Evaluator.java:963-979`), delete the branch that refuses an exponentiation operand (`:974-977`), with the comment's sentence that reads the specification as refusing `a^b!` (`:966-967`), so that `n^2!` applies the operator to the power. The specification makes a static error only of an exponentiation followed by a subscripting or an exponentiation (`juxtameaning.tex:150-151`); the two refusals of that rule (`:1264`, `:1272`) stay.
2. **Rows 1068 and 1065, a typecase's tuple patterns, one fix.** The tests: promote `tests/XXXTypecaseTypeOnlyElementWalk.fss` (row 1068); `tests/TypecaseTupleArmMixedBinderWalk.fss` pins today's binding of row 1065, `(first, ZZ32) => first` giving the whole `("s", 3)`: rewrite its asserts to the element, `"s"`, and see it fail on the base. The fix (fork W1): in `forTypecase` (`Evaluator.java:1520-1572`), `collectIds` (`:1483-1498`) drops the names' positions; one name takes the whole value (`:1535-1544`), several pair from the first (`:1546-1563`). Where the pattern is a tuple and the value an `FTuple`, bind each plain pattern's name to the element at its position and skip each element given by its type alone; `getType` (`:1500-1518`) already walks the bindings by position. A single name of a pattern that is no tuple still binds the whole value. The name `first` of `(first, ZZ32)` is a name that nothing declares, read as a binder: whether that form stands is the contested row 1064, which this fix does not settle. Keep `TypecaseTupleArmMixedBinderWalk` a plain test of today's reading of the form, its first assert at the element, and say in its comment line only what it checks.
3. **Rows 1022 and 1024, a block's array literal, one place.** The tests: promote `tests/XXXBlockArrayLiteralSize.fss` with its `.test` (its key `load_exception_contains=Type mismatch`) and `tests/XXXArrayLiteralLocalVar.fss`. The fix (fork W1): in `LHSEvaluator.forLValue` (`interpreter/evaluator/LHSEvaluator.java:170-`), after `libraryArray` (`:203-205`), refuse where `!outerType.typeMatch(theArray)`, with the message of `BuildEnvironments.forVarDecl4` (`interpreter/evaluator/BuildEnvironments.java:796-806`); and bind by `putVariable(s, theArray, outerType)` where `mutable` holds (read at `:173`), `putValue` otherwise, as the arm that is no paste does (`:247-250`).
4. **Row 920, a tuple under a type assumption.** The test: promote `tests/XXXAsIfTupleWalk.fss`, which asserts that `a.name` is `"Leaf"`. The fix (fork W1): in `BuildLetEnvironments.forLocalVarDecl` (`interpreter/evaluator/BuildLetEnvironments.java:83-`), unwrap an `FAsIf` by its `getValue()` before the test `!(val instanceof FTuple)` and its error (`:105-106`), and bind the plain elements, not each one wrapped at its assumed type, as row 919's rule asks.
5. **Row 119, a bare `ensures`.** The test first: a walk test, `tests/EnsuresWithoutProvidedWalk.fss`, of a function with `ensures { outcome > 0 }` and no `provided`, called once; seen failing on the base, '** bug! Non-top-level reference to imported FortressLibrary.true'. The fix (fork W1): in `DesugarerVisitor.translateEnsures` (`interpreter/rewrite/DesugarerVisitor.java:1576-1603`), where `e.getPre()` is none, the block is `r` alone, without the binding of the `provided` part that refers to `FortressLibrary.true` (`:1594-1598`). `tests/nestedOutcome.fss` and `contracts1.fss` write `provided` and stay as they are.
6. **Walk's suite once,** `ant testSystem`, on your final code.

**The stages.** None. List your files (`STAGE_BLIND`).

**Rows.** The gather closes each fixed row through `ledger.py close`: 1006, 1068, 1065, 1022, 1024, 920 and 119.

**Specification.** `grep -rn '~1006\|~1068\|~1065\|~1022\|~1024\|~920\|~119' Specification --include=*.tex` prints nothing on the base: list any sentence that your change makes false, or none.

**For the landing.** FACTS entries that name your rows: F-368 (rows 1022 and 1024), F-325 (row 920). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `interpreter/evaluator/Evaluator.java` (`forOpExpr`'s postfix case, `forTypecase` and `collectIds`); `interpreter/evaluator/LHSEvaluator.java` (`forLValue`); `interpreter/evaluator/BuildLetEnvironments.java` (`forLocalVarDecl`); `interpreter/rewrite/DesugarerVisitor.java` (`translateEnsures`); your tests and the lines named. Not: `Evaluator.java`'s `forTryAtomicExpr`; `BuildEnvironments.java`, whose message you copy and which rung L edits in this run; the compiled path; the library; microGPT.

**Reserved points.** A model line: none. A program of walk's suite that changes its verdict, besides your tests. A demo that no longer reaches its end.

**Overlaps by file.** None.

### L. Walk's load checks, a coercion and a spawned thread: a cyclic hierarchy, a bool static argument, a numeral type as a bound, a top-level arrow variable, a thread that throws and a team test (rows 372, 761, 1135, 1019, 938 and 1045)

**The mission.** Six defects of walk, five in its checks when it loads a program and in its run time, one in a team test, each a few lines, each with its way in its row and in the triage (`plan-37/triage/slice-1.md` for 1045; `slice-2.md` for 761 and 1019; `slice-3.md` for 372; `slice-4.md` for 1135; `slice-5.md` for 938). You fix them one at a time.

**The decisions this rung builds.** P-180; P-174 for row 1135; `Specification/basic/evaluation/parallelism.tex`, "Threads and Parallelism", for row 938 ("Any invocation of the \VAR{val} method on the spawned thread throws the deferred exception", and \VAR{wait} "does not return a value and will not throw a deferred exception"); the skill's rule on a team test's line (`tests-writing.md`, "Names, comments, citations") for row 1045. Section 3's forks X3 and L1.

**What you build, in order.**
1. **Row 372, a cyclic trait hierarchy.** The test first: `tests/CyclicTraitHierarchyWalk.fss` with `trait X extends Y end` and `trait Y extends X end`, and its `.test` with `load_exception_contains=Cyclic type hierarchy`; seen failing on the base, a `StackOverflowError` in `FTraitOrObject.visitTrait`. The row's notes give two generic forms that overflow alike, `X[\T\] extends Y[\T\]` and `trait T[\X extends N\] extends T[\N\]`: write a test of each, with an object that extends an instance, as `object O extends X[\ZZ32\] end` and `object O extends T[\M\] end` for an `object M extends N end`. Without such an object each generic pair loads and runs today, and `visitTrait` does not reach it; with one, each overflows in `visitTrait` at the same line as the plain pair (the check before the launch ran the three). The fix (fork L1): `FTraitOrObject.visitTrait` (`interpreter/evaluator/types/FTraitOrObject.java:242-257`) recurses on `getExtends()` (`:253`) with no mark; keep a set of the types in progress on the path, and at a type met again raise a `ProgramError` with the compiled checker's message, 'Cyclic type hierarchy: Type ... transitively extends itself' (`scala_src/typechecker/TypeHierarchyChecker.scala`, `checkDeclAcyclicity`).
2. **Row 761, a method over a `bool` static argument.** The test: promote `tests/XXXBoolStaticArgMethod.fss`. The fix (fork L1): `NodeComparator.subtypeCompareTo` (`nodes_util/NodeComparator.java:410-428`) leaves its `BoolArg` case commented out and falls to the `InterpreterBug` (`:425`); give it a `compare(BoolArg, BoolArg)` that orders two `BoolBase` values and answers 0 otherwise, as `compare(IntArg, IntArg)` does for `IntBase` (`:325-335`; `BoolBase` and `BoolRef` in `ProjectFortress/astgen/Fortress.ast:1365`, `:1371`).
3. **Row 1135, a numeral type as a bound or a typecase arm's type.** The tests: promote `tests/XXXNumeralTypeBoundWalk.fss` and `tests/XXXNumeralTypeTypecaseWalk.fss`, each with its `.test`. The fix (fork L1): in `BuildEnvironments.checkNumeralTypesWritten` (`interpreter/evaluator/BuildEnvironments.java:1212-1261`), whose visitor reads `forTraitTypeWhere`, `forTypeArg`, `forTraitDecl`, `forFnHeader`, `forLValue` and `forObjectDecl`, add `forStaticParam`, refusing each type of its `extendsClause`, and `forTypecaseClause`, refusing in its `matchType`, both by `refuseNumeralTypesIn`. `NumeralTypeWrittenWalk` and `NumeralTypeExtendedWalk` stay as they are.
4. **Row 1019, an immutable top-level variable of arrow type.** The test: promote `tests/XXXGenericFunctionTopLevelVariableWalk.fss` with its `.test` (its key `load_exception_contains=Closure/Constructor for half param 1`). The fix (fork L1): in `Coercions.coerceToDeclared` (`interpreter/evaluator/values/Coercions.java:342-357`), where `ft.typeMatch(v)` holds (`:346`), return `Fcn.received(ft, v)` (`values/Fcn.java:74-78`), so that the lazy cell of a typed top-level variable, its only caller (`env/LazilyEvaluatedCell.java:75`), receives the instance. `Fcn.received` changes only a generic function at an arrow type; the mutable top-level form already receives (`BaseEnv.java:333`, `:614`).
5. **Row 938, a spawned thread that throws.** On the base `ready()` of such a thread answers `true` at once, since it reads the task's own completion (`interpreter/glue/prim/Thread.java`, `ready`: `isDone()`); the row's "`ready()` false" does not hold. What spins is `val()` and `wait()`. So no test may call either on the main thread before the fix: it would hang. The test first: `tests/SpawnAbruptCompletionWalk.fss`, with `z: ZZ32 = 0`, `h = spawn do 1 DIV z end`, then `w = spawn do h.wait(); 1 end` and `v = spawn do try h.val() catch e DivisionByZero => 7 end end`; it asks `w.ready() AND v.ready()` a bounded number of times, 300000, calls `w.stop()` and `v.stop()`, and asserts that `h.ready()`, `w.ready()` and `v.ready()` hold and, where `v` is ready, that `v.val()` is 7. Seen failing on the base by its own assert, not by a hang: the check before the launch ran this form at one thread and at four, and each run ended by itself in under 15 seconds, with `h` ready and neither `w` nor `v` ready. The fix (fork L1): `SpawnTask.compute` (`interpreter/evaluator/tasks/SpawnTask.java:30-39`) sets `resultIsReady` only after `functionInvocation` returns, and `result()` and `waitForResult()` spin on it (`:56-68`); catch the exception in `compute`, keep it, and set `resultIsReady`; `result()` throws the kept exception, and `waitForResult()` returns. Run the test at one thread by a direct run and at four through the harness (`tests-writing.md`, "Names, comments, citations"). Give in `record.md` the correction of the row's sentence on `ready()`.
6. **Row 1045, the team's `XXXNonValueOfValue`.** The team's test calls the getter `f` as `f()` (`tests/XXXNonValueOfValue.fss:18`), which walk refuses before any type is built, 'Variable f is not defined.', so the test stays green whether or not walk refuses a non-value object below a value trait. The test is the fix (fork L1): rename it with `git mv` to `tests/NonValueOfValue.fss`, its `component` line too; respell `:18` to `other + self.f`; give it `tests/NonValueOfValue.test` with `load_exception_contains=non-value subtype of value type T`. Before the respelling, see the plain-named copy with its key fail on the base ('Variable f is not defined.'); after it, see it pass. `tests/NonValueBelowValueTypeWalk.fss` holds the same refusal for a program of the revival's, and stays.
7. **Walk's suite once,** `ant testSystem`, on your final code.
8. **The stages** once on your final tree.

**The stages.** Both, once.

**Rows.** The gather closes each fixed row through `ledger.py close`: 372, 761, 1135, 1019, 938 and 1045.

**Specification.** `grep -rn '~372\|~761\|~1135\|~1019\|~938\|~1045' Specification --include=*.tex` prints six places on the base: `Specification/appendices/changes.tex:2419-2422` and `Specification/basic/inference.tex:514-517` (row 761); `changes.tex:6600-6601`, "\KWD{bool} is not usable (rows~307 and~761)", where row 307 stays, in a sentence that runs to `:6603` and ends with run 1's clause on row 1157, which you keep whole; `changes.tex:2723-2727` and `inference.tex:265-268` (row 1019, beside row 1036, which stays); `changes.tex:5535-5538` (row 1135). Take out each clause that your fix makes false, keeping each sentence's other clauses whole, and list it before and after. Row 938 is named in no effect; say whether your fix makes false the team's note `Specification/basic/evaluation/parallelism.tex:15`, "Reduction variables and deferred exceptions are not yet supported.", and the lists of what is not built, `Specification/fortress/preamble.tex:111` and `changes.tex:6663`, "checked exceptions, deferred exceptions, and chained exceptions", for walk; the compiled path compiles no `spawn` yet (row 82). Bring each in line in the revision form (`specification.md`).

**For the landing.** FACTS entries that name your rows: F-367 (row 1019), F-341 (row 1135). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `interpreter/evaluator/types/FTraitOrObject.java` (`visitTrait`); `nodes_util/NodeComparator.java` (`subtypeCompareTo` and the new `compare`); `interpreter/evaluator/BuildEnvironments.java` (`checkNumeralTypesWritten`); `interpreter/evaluator/values/Coercions.java` (`coerceToDeclared`); `interpreter/evaluator/tasks/SpawnTask.java` (`compute`, `result`, `waitForResult`); `tests/XXXNonValueOfValue.fss` renamed; the clauses of the specification named; your tests. Not: the compiled path; the library; microGPT.

**Reserved points.** A model line: none. A line of the library or a team test that walk now refuses at load. A team test's checked value changed. A demo that no longer reaches its end.

**Overlaps by file.** `Specification/appendices/changes.tex` with rungs U and N, at other entries: L keeps to `:2419-2422`, `:2723-2727`, `:5535-5538`, `:6600-6601` and `:6663`.

### U. Characters past U+FFFF on both paths, and the CHOOSE of two big integers (rows 925, 924, 872, 915, 927 and 887)

**The mission.** Six defects, each a few lines, each with its way in its row and in the triage (`plan-37/triage/slice-1.md` for 924 and 925; `slice-4.md` for 887; `slice-5.md` for 872, 915 and 927). Five read or write a character past U+FFFF as one 16-bit unit, in the parser or in a Java helper of `nativeHelpers/`; the sixth is the big integers' `CHOOSE`. A helper of `nativeHelpers/` that both libraries bind is run by both paths: test each such change on both (`compiler.md`, "Natives"). You fix them one at a time.

**The decisions this rung builds.** P-180; `Specification/basic/lexical-structure.tex`, "Character Literals", for rows 924 and 925; `Specification/basic-lib/basic-integers.tex`, "Integers", opr CHOOSE, for row 887, as F-316 reads it. Section 3's forks X3 and U1.

**What you build, in order.**
1. **Row 925, short names that begin with two hexadecimal digits.** The test: promote `tests/XXXCharLiteralShortName.fss`. The fix (fork U1): in `CharLiteralContent` (`parser/Literal.rats:198-200`), the choices try `EscapeSequence`, then `UnicodeCharLiteralContent`, then the names, and `UnicodeHexChar`'s `ErrorProduction2` (`:473-477`) logs 'fewer than four hexadecimal digits' and commits; move `UnicodeCharLiteralContent` below the names. No listed name is all hexadecimal digits (the eleven that start with two are `BETA`, `DELTA`, `beta`, `delta`, `CAPCAP`, `CAP`, `CENTS`, `DEGREES`, `DEL`, `CBRT`, `DASHV`).
2. **Row 924, a character past U+FFFF written as itself.** The test: promote `tests/XXXCharLiteralSupplementary.fss`. The fix (fork U1): `CharLiteralContent`'s redundant and single-character choices (`Literal.rats:447`, `:453`) read `a1:(!InvalidCharLiteralContent _)`, one Java `char`; accept a surrogate pair in each, and make the redundant choice's check, `Integer.parseInt(a2, 16) == ((int) a1)`, compare the code point; then read a two-unit string as one code point in `ExprFactory.makeCharLiteralExpr` (`nodes_util/ExprFactory.java:687-708`), whose `n == 2` case today falls to `Integer.parseInt(s, 16)`.
3. **Row 872, a `Char`'s `asString` past U+FFFF.** The test: `tests/CharAsStringSupplementaryWalk.fss:6-7` pins today's 16 bits; rewrite it to the character's whole text and see it fail on the base; and a compiled twin in `compiler_tests/`, since the prelude's `asString` names the same helper. The fix (fork U1): `simpleChar.charToString` (`nativeHelpers/simpleChar.java:16-19`) is `Character.toString((char)x)`, named by walk's `Char.asString` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:405-407`) and by the prelude's; write `new String(Character.toChars(x))` where `Character.isValidCodePoint(x)` holds, and today's form otherwise; `FChar.getString` (`interpreter/evaluator/values/FChar.java:100-102`), `String.valueOf((char) val)`, likewise.
4. **Row 915, `||` of a string and such a `Char`.** The test first: a walk test, and its compiled twin, of `"x" || char(128512)`, two code points, not `x` and U+F600; seen failing on the base. The fix (fork U1): `simpleConcatenate.nativeConcatenateChar` (`nativeHelpers/simpleConcatenate.java:20-22`), `s + String.valueOf((char) c)`, bound by `flatConcat(self, b:Char)` (`Library/FlatString.fss:94-95`), guarded as row 872's.
5. **Row 927, a `Writer` that writes such a `Char`.** The test: promote `tests/XXXWriterCharSupplementaryWalk.fss`. The fix (fork U1): `fileOps.jbwWriteChar` (`nativeHelpers/fileOps.java:105-107`) calls `w.write(c)`, the `int` form (`compiler/runtimeValues/FortressBufferedWriter.java:38-45`); write `new String(Character.toChars(c))` through `FortressBufferedWriter.write(String)` (`:47`), guarded as row 872's.
6. **Row 887, `ZZ`'s `CHOOSE` out of range.** The test: promote `tests/XXXChooseZZOutOfRangeWalk.fss`, and add its compiled case where a compiled program reaches the helper. The fix (fork U1): `simpleArbitraryPrecisionArith.choose` (`nativeHelpers/simpleArbitraryPrecisionArith.java:176-189`, bound by `Library/FortressLibrary.fss:1256-1257`) swaps `k` with `n - k` where `n - k < k`, so a negative `k` gives its loop no step and the result stays 1; return `BigInteger.ZERO` where `k < 0`, or `n >= 0` and `k > n`, and correct the comment at `:175`. A negative `n` stays review-queue item 333's. `compiler_tests/NativeHelperFamilyDivisorsCompiled.fss:273-279` asserts in-range values only, and stays.
7. **The whole suites once,** `ant testSystem` and `ant testQuick`, on your final code.
8. **The stages** once on your final tree: the parser reads the library's character literals.

**The stages.** Both, once.

**Rows.** The gather closes each fixed row through `ledger.py close`: 925, 924, 872, 915, 927 and 887.

**Specification.** `grep -rn '~925\|~924\|~872\|~915\|~927\|~887' Specification --include=*.tex` prints one place on the base: `Specification/appendices/changes.tex:5155-5159`, "The parser departs from the text in one case: it reads a single 16-bit unit as the character of a character literal, so it refuses a character past U+FFFF written as itself, alone or followed by its code (row~924); \VAR{asExprString} writes the code alone there." Take out that sentence's departure, keeping the entry's other sentences whole, say what `asExprString` writes after your fix, and list it before and after.

**For the landing.** FACTS entries that name your rows: F-329 (row 924), F-323 (row 872), F-314 and F-316 (row 887). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `parser/Literal.rats` (`CharLiteralContent`); `nodes_util/ExprFactory.java` (`makeCharLiteralExpr`); `nativeHelpers/simpleChar.java`, `nativeHelpers/simpleConcatenate.java`, `nativeHelpers/fileOps.java`, `nativeHelpers/simpleArbitraryPrecisionArith.java`; `interpreter/evaluator/values/FChar.java` (`getString`); the clause of `changes.tex` named; your tests and the lines named; and `parser/Fortress.java` and `parser/templateparser/TemplateParser.java`, which the build generates from the grammar and the tree tracks: commit them as your edit of `Literal.rats` regenerates them, as rung P did in run 1. Not: `parser/OtherDecl.rats` (rung P's, landed in run 1); the library's text; microGPT.

**Reserved points.** A model line: none. A character literal of the library or a test that the parser reads otherwise than before. A value of a native helper that changed for a character below U+10000.

**Overlaps by file.** `Specification/appendices/changes.tex` with rungs L and N, at other entries: U keeps to `:5155-5159`.

### N. The library's numbers and comparisons, and Appendix I's citations of the library: DIVREM and DIVMOD, Integral's brackets, two comparisons, strToFloat, isNothing, a perturbation and the line citations (rows 881, 579, 456, 457, 140, 332, 431 and 905)

**The mission.** Seven defects of the interpreter's library, the one library, in its numbers and comparisons, each a declaration or a line, and one of Appendix I, each with its way in its row and in the triage (`plan-37/triage/slice-4.md` for all but 332; `slice-6.md` for 332). Run 2 of climb batch 36 edited `Library/FortressLibrary.fsi` and `.fss` and `Library/QuickCheck.fss` before run 1 (its rung F rewrote every `asFloat` to the getter `asRR64`, `strToFloat`'s among them), and rung A of run 1 edited the arrays of the same files (`.fsi:1446`, `:1900`, `:2571`; `.fss:2253`, `:3083`, `:3129-3130`, `:4584`), below every line cited here but `strToFloat`'s; find each site by its member and words. You fix them one at a time.

**The decisions this rung builds.** P-180; P-37 for the prelude; the operators chapter for row 881, `Specification/basic/operators/opr-overview.tex`, "Multiplication, Division, Modulo, and Remainder Operators", with the table of `Specification/basic-lib/basic-integers.tex:519-522`; the comparison chapter's `LEXICO` table for row 457 (`Specification/advanced-lib/comparison.tex`, "Top-level Total Comparison Values"); `Specification/basic-lib/convenience.tex`, "Convenience Types", for row 332. Section 3's forks X3 and N1.

**What you build, in order.**
1. **Row 881, `DIVREM` and `DIVMOD`.** The test: promote `tests/XXXDivRemDivModWalk.fss`, with the table's four rows of each (`basic-integers.tex:519-522`: `-8 DIVMOD 3` is `(-3, 1)`, `8 DIVMOD -3` is `(-3, -1)`). The fix (fork N1): on `Integral[\I\]` in `Library/FortressLibrary.fsi` (the trait at `:471-500`) and `.fss` (`:752-795`, beside `DIVIDES` at `:783`), `opr DIVREM(self, b: I): (I, I) = (self DIV b, self REM b)` and `opr DIVMOD(self, b: I): (I, I) = ((self - self MOD b) DIV b, self MOD b)`. The compiled half goes at the switch-over (P-37).
2. **Row 579, `Integral`'s api.** The test first: a one-library compile test, `one_library_tests/OneLibraryIntegralBrackets`, of the floor and ceiling brackets of a `ZZ32` variable and of a numeral, and `round` of a `ZZ32` variable, the cases of the row's claim; seen failing on the base, 'Ambiguous coercion'. The fix (fork N1): the api's `Integral` (`.fsi:471-500`) states the three that its component declares (`.fss:792-794`): `opr |\self/|: I`, `opr |/self\|: I` and `round(self): I`. The `round` of an `RR64` and of a radix-point numeral is row 1000's, not this rung's: its expected failure, `one_library_tests/XXXOneLibraryRoundNumeral`, stays one after the fix, since neither reaches `Integral`; run it once after your fix, and report it if it turns red.
3. **Row 456, `LessThan`'s and `GreaterThan`'s `CMP`.** The test: `tests/ExclusionRemainderRungH.fss:24`, `:25`, `:29`, `:30` and `:55` pin today's converse answers; rewrite each to the answer that agrees with `<` and see the test fail on the base. `LibraryMeetDeclarations.fss:31-32`, the equal cases, stay. The fix (fork N1): `LessThan`'s `opr CMP(self, other:TotalComparison)` (`Library/FortressLibrary.fss:188`) answers `LessThan`, and `GreaterThan`'s (`:200`) `GreaterThan`, as their own `<` (`:190`, `:201`), `EqualTo`'s `CMP` (`:210`, `INVERSE other`) and the prelude (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1511`, `:1531`) give.
4. **Row 457, a total comparison `LEXICO Unordered`.** The test: promote `tests/XXXLexicoUnorderedRungH.fss`. The fix (fork N1): in `TotalComparison` (`Library/FortressLibrary.fss:160-182`), `opr LEXICO(self, other: Unordered): Comparison = self`, and in `EqualTo` (`:207-216`), `opr LEXICO(self, other: Unordered): Comparison = other`, with their api lines. `ExclusionRemainderRungH.fss:39`, `EqualTo LEXICO Unordered` is `Unordered`, stays.
5. **Row 140, `strToFloat`.** The test first: a walk test, `tests/StrToFloatWalk.fss`, that `strToFloat("-1.5")` is -1.5 and a 17-digit mantissa reads as its value; seen failing on the base, -28.5 and 'Overflow of ZZ32 100000000000000000'. The fix (fork N1): `strToFloat` (`Library/FortressLibrary.fss:4864-4870`, "Quick and dirty implementation", its quotient converted into `RR64` by the getter `.asRR64` at `:4869` since run 2 of climb batch 36) sums every character under `SUM[\ZZ32\]`, the sign included; strip and remember a leading `-`, and sum at `ZZ` (`ten: ZZ`, `SUM[\ZZ\]`). `tests/FlatTowerRungF.fss:128` stays. The base keeps a declared type: review-queue item 455 holds that `ten` was given one so that `10^k` does not tie among three `^` declarations in the checker; if the count stage shows a tie at `ten: ZZ`, report it and leave the long mantissa to the row.
6. **Row 332, `Maybe`'s `isNothing`.** The test first: a walk test, `tests/MaybeIsNothingWalk.fss`, that `Just[\ZZ32\](7).isNothing` is `false` and `Nothing[\ZZ32\].isNothing` is `true`; seen failing on the base, 'Cannot find definition for method isNothing'. The fix (fork N1): `getter isNothing(): Boolean = NOT self.holds` in `value trait Maybe[\T\]` (`Library/FortressLibrary.fss:1822-1832`), and `getter isNothing(): Boolean` in the api's (`.fsi:1071-1080`). `library_tests/MaybeRungM.fss` and `compiler_tests/LabelExitCompiled.fss` name it against the prelude, and stay.
7. **Row 431, `genZZ`'s `perturb`.** The test first: a walk test, `tests/GenZZPerturbWalk.fss`, that perturbs `2^40+7` and `2^50+7` to different values and `2^70+7` without an `IntegerOverflow`; seen failing on the base (the row's probe: '2^40 + 7: 1001751898', '2^50 + 7: 1001751898', '2^70 + 7: IntegerOverflow'). Give it no name with `QuickCheckTest` in it. The fix (fork N1): `Library/QuickCheck.fss:322`, `perturb(big(obj.asZZ64 LSHIFT 32), ...)`, becomes `perturb(obj RSHIFT 32, ...)` (`ZZ`'s `RSHIFT(self, b: ZZ32): ZZ`, `Library/FortressLibrary.fsi:766`). Run the QuickCheck tests of walk's suite in one JVM after it (`git ls-files 'ProjectFortress/tests/*QuickCheck*'`); `tests/AnyGenPerturbOtherType.fss` perturbs `ZZ32` values only.
8. **Row 905, Appendix I's citations of the library by line.** No test: Appendix I is the revival's own text, so no revision entry (`specification.md`). `grep -n 'nolinkurl{Library\|nolinkurl{ProjectFortress/LibraryBuiltin' Specification/appendices/changes.tex` lists the citations; rewrite each one that names lines, as "lines 459--460", to name the declaration it means in its file, as a test cites the specification by section. Today they stand at `changes.tex:1312`, `:1425`, `:1636`, `:1651`, `:1662`, `:1671`, `:1808`, `:1921`, `:1962`, `:2822-2823`, `:3949` and the others that grep prints, 24 lines on run 1's landed tree, whose `:2902-2903` names the prelude's declarations and no lines; run 1 moved two that are not named here (`:5019` and `:5225` before it, `:5007` and `:5213` now) and no line of the library that a citation names. Build the specification once.
9. **Walk's suite once,** `ant testSystem`, and `ant testOneLibrary`, on your final code.
10. **The stages** once on your final tree.

**The stages.** Both, once.

**Rows.** The gather closes each fixed row through `ledger.py close`: 881, 579, 456, 457, 140, 332, 431 and 905.

**Specification.** `grep -rn '~881\|~579\|~456\|~457\|~140\|~332\|~431\|~905' Specification --include=*.tex` prints nothing on the base: list any other sentence that your change makes false, or none, beside row 905's citations.

**For the landing.** No FACTS entry names your rows by number; quote in `record.md` any sentence of FACTS that your change makes false, with the words that make it true; edit no FACTS entry.

**Rows that cite your files.** Of the open rows that cite `Library/FortressLibrary.fsi` and `.fss`, row 1161, which run 1 opened after the triage, has no triage class: it stays, since its fix changes the declared type of `Array2`'s `shift` in both files, which is no small row (`reviews/batch-37-review.md`, Part 5). Run 1's review-routed.1, a line of `tests/NativeArraySubscriptBoundsWalk.fss`, is not yours (section 5, "Left out, each with its home").

**Files.** `Library/FortressLibrary.fsi` and `.fss` (`Integral`, `TotalComparison`, `LessThan`, `GreaterThan`, `EqualTo`, `strToFloat`, `Maybe`); `Library/QuickCheck.fss` (`genZZ`'s `perturb`); the citations of `Specification/appendices/changes.tex`; your tests and the lines named. Not: the prelude (P-37); the arrays and strings of `FortressLibrary`, rung A's in run 1; walk's Java; microGPT.

**Reserved points.** A model line: none. A value that walk prints changed, beyond the lines named. A demo that no longer reaches its end.

**Overlaps by file.** `Specification/appendices/changes.tex` with rungs L and U, at other entries: N keeps to the citations of the library, each more than 50 lines from L's and U's clauses.

### The rule the rungs keep, and how they meet

- **Run 1.** No two rungs edit one file of the code, the library or the tests. K and G both edit `Specification/appendices/changes.tex`, each at its own entries: K at `:4858-4867` and `:5609-5614`, G at `:6615-6618`. K and P both edit Scala under `scala_src/`, in different files: K the typechecker's, P the disambiguator's.
- **Run 2.** No two rungs edit one file of the code, the library or the tests. L, U and N all edit `Specification/appendices/changes.tex`, each at its own lines: L at `:2419-2422`, `:2723-2727`, `:5535-5538`, `:6600-6601` and `:6663`; U at `:5155-5159`; N at the citations of row 905. W reads `BuildEnvironments.java`'s message and L edits its load check. Their sections are read again on run 1's landed tree before the launch.
- The gather's order is the script's: of two rungs that share a file, the one whose lowest edited line is lower goes first (`climb-batch-workflow.md`, "Gather", "The order").
- If a rung's cause lies in a member that another rung names, it reports it and builds its repair outside it.
- **They meet on the merged tree:** the suites, the atomic runs and the two stages; the gather's 52 demos; the commit stage's microGPT quick checks.

## 5. The candidates, the triage, and what waits

### What the record owes

The planner's brief, piece by piece, with its home here.

- **The rows classed small, less those left out with one line each:** sections 1 and 4, and "Left out, each with its home" below; fork X2.
- **Rungs by the files that the fixes edit, no two rungs of a run on one file, four rungs a run, the runs that most reduce text first:** section 4 and its rule; fork X1; section 2, "The two runs".
- **For each row: the row, its first failing test and the promotion of its expected failure, its fix with today's file and function, the tests whose asserts change, its close, the specification's sentences, the FACTS entries and skill passages for the landing:** each rung's section; section 6, "For the record-landing workflow" and "For the skill writer".
- **Each fix's place checked once more, and run 2 of climb batch 36's rungs left out and named where they share a file:** the header's note on the planner's reads; rows 1110, 1111 and 1103 left out; rungs A, W and N, and every rung's citations of `changes.tex`, read again on its landed tree (section 6, "Before the launch").
- **The briefings, the generator and the record's section 6:** section 1; `compile-ladder/plan-37/manifest/`; section 6. Run 1's block is spliced after run 2 of climb batch 36 landed, and run 2's after run 1 lands (section 6, "Before the launch", step 4 and the paragraph for run 2).
- **The curator's section:** section 2.
- **The three lists for the coordinator:** section 8.

### The triage

Six workers sorted the 569 open rows by the size of their fix (`compile-ladder/plan-37/triage/brief.md`): slice 1, the ledger's sections 1, 13, 14 and 15, 97 rows; slice 2, section 2, 84; slice 3, sections 3 and 4, 105; slice 4, sections 5, 6 and 7, 97; slice 5, sections 8 to 11, 104; slice 6, section 12, 82. Small 65 (10, 5, 12, 11, 17 and 10), medium 230, large 110, decision 111, goes 49, stale 4. Of the small rows the batch takes 54 and leaves out eleven. Each small row's place in the code was opened by its worker, at `f9d6b40514` or `120f21792c`, and its cell says what was checked and which tests would change; section 4 carries those cells. The planner read each site once more at `e444203b2a` and found each as its worker gave it.

### Rows filed by plan

None new: each defect that a rung takes has its row. A rung's new rows go in its `record.md` as `NEW-<rung>-<n>`.

### Left out, each with its home

- **Row 66** (Fortify renders `M1` in roman, `Fortify/fortify.el:881`): Fortify, off the revival's path by P-11.
- **Row 1117** (`explorations/apl/base/AplCore.fss` passes a function to `fill`): the APL sub-language, which P-10 closed, and a fix outside the original tree. **For the coordinator:** `tabulate` for `fill` at `AplCore.fss:52`, `:54`, `:77`, `:350`, `:1053`, `:1071`, and the rung programs the triage names (`slice-1.md`, the table, row 1117).
- **Row 532** (`ReflectiveQuickCheckTest` near the comparison runner's limit): its fix is in a tool under `explorations/`. **For the coordinator:** raise `timeout -k 10 600` in `explorations/coordinator/tools/count-run/count-run.sh:57`.
- **Row 357** (`Library/IntMap.fsi`'s clause `{ ... }` alone): it waits on row 354's part (a), a medium change of the checker's `comprises` check.
- **Rows 1110 and 1111** (walk's `tryatomic` wraps an exit and an exception): rung T of run 2 of climb batch 36, which fixed both (`95e32419c2`), closed at its landing (`e22f1d8516`).
- **Row 1103** (a helper's raised exception object is a second instance): rung Y of run 2 of climb batch 36, which fixed it (`4939f0f149`), closed at its landing (`e22f1d8516`).
- **Row 327** (`library_tests/ChooseTest3.fss:125` misses the `ZZ64` boundary): no `.test` file names the team's file, so no harness run sees it fail or pass, and whether to gate it is a choice that the record does not settle.
- **Row 878** (a program named like a library component, a `NullPointerException`): its test is a program whose component has a library component's name; in a test folder such a file could stand in for the library's component in other tests' runs, and where it can stand is not settled.
- **Row 384** (walk stringifies a rejected generic candidate's self argument): the message is discarded (`OverloadedFunction.java:2393-2396`), so no test sees the fix but by a run's time, and no gated test asserts a time.
- **Run 1's review-routed.1** (`ProjectFortress/tests/NativeArraySubscriptBoundsWalk.fss:8` writes `f()`, of type `Any`, as a block's non-last expression, which `Specification/basic/expressions/blocks.tex:48-52` and the compiled checker refuse; the step owed is `_ = f()` there, seen passing under walk): its words give it to "the next rung that edits the interpreter's library or its tests", which is rung N of run 2, but N, the fullest rung, does not edit that file, so it is not added to N's section. It stays on the list for the batch after (`PLAN.md`, phase 4, the line that holds that list; `reviews/batch-37-review.md`, Part 1, finding 4).
- **Row 125** (a `property` after a method is refused by the ordering check, `NodeUtil.isFieldLike`), taken out of rung P by the check before the launch: properties are not built (row 122), so with the clause dropped the same program stops with `java.lang.Error: Not yet implemented`, a raw Java error with no line, where today it gets a located message (`g4g_prop_after.fss` of the row, and the same object with the property before its method, run under walk on `0c1ee941ec`). No gated test passes while walk crashes (`tests-writing.md`, "How a defect is recorded", 3), so the fix has no test that fails first and then passes. It goes with row 122.

## 6. How it is run

The batch runs on the workflow of climb batches 22 to 36b: `coordinator/climb-batch-workflow.js` and its manual. Section 4 is each worker's brief word for word; section 1 holds the rest of the manifest.

### The generator

`compile-ladder/plan-37/manifest/` is made from `compile-ladder/plan-36/manifest/` for this record: `lists37.py` holds the briefings of section 1, `gen37.py --run 1|2` writes a run's block from the record, and `check37.js --run 1|2` checks the block in a scratch copy of the script and, with `--write`, splices it.

- run 1: `BATCH` `37`, the folder `compile-ladder/climb-batch-37/`, the rungs K, G, A, P in that order; run 2: `BATCH` `37b`, `compile-ladder/climb-batch-37b/`, the rungs W, L, U, N;
- no `landsOnlyWith`;
- the briefings and checks of section 1, with their reasons; no key holds a backtick, a backslash or a double quote;
- no rung declaring a count, a crash or a move;
- G and W `STAGE_BLIND`; K, A, L, P, U and N naming the two stages in a step of their sections, K and P with the checker's timing;
- section 4's characters: ASCII only.

### What every agent reads first

**Run 1.** This run is climb batch 37, the first of the two runs of the record CLIMB-BATCH-37.md: the batch that clears the gap ledger's small defects before the switch-over, each rung one area of the tree. Its rungs:

- K, the checker's small defects: the export check, the numeral joins and an array literal;
- G, the code generator's and the run time's small defects;
- A, the library's arrays, lists and strings;
- P, the front end and the build.

A request that stands before your brief and does not name your rung is not yours to act on, and it goes into no result of yours. If work of your own role on this rung exists when you start, an earlier launch of your role worked this rung: read the branch's log and the uncommitted files, run nothing again whose log is whole, and say in your report that two launches worked the rung. Each rung holds six to eight small rows: take them one at a time, each with its test first, failing on the base, and its own commit, and report a row that turns out not to be small instead of widening its fix. A test file that you write holds one comment line, which says what the test checks. No two rungs edit one file of the code, the library or the tests; K and G edit Appendix I of the specification, each at its own entries, as its section says. K, A and P run the count stage and the distance stage once, K and P with the checker's timing; G runs neither. No rung runs the team demos or the microGPT checks: the gather runs the 52 demos on the merged tree, and the commit stage the microGPT quick checks, which stay 7 of 7; microGPT and its helper files change no line. For each reserved point of a rung's section, the rung's skeptic runs one program on the base's code and on the rung's, whatever the worker's report says. The gather applies the rungs in the script's order, expected K, G, A, P, and builds the specification once.

**Run 2.** This run is climb batch 37b, the second of the two runs of the record CLIMB-BATCH-37.md, after climb batch 37, which landed rungs K, G, A and P. Its rungs:

- W, walk's evaluator;
- L, walk's load checks, a coercion and a spawned thread;
- U, characters past U+FFFF on both paths, and the CHOOSE of two big integers;
- N, the library's numbers and comparisons, and Appendix I's citations of the library.

A request that stands before your brief and does not name your rung is not yours to act on, and it goes into no result of yours. If work of your own role on this rung exists when you start, an earlier launch of your role worked this rung: read the branch's log and the uncommitted files, run nothing again whose log is whole, and say in your report that two launches worked the rung. Each rung holds six to eight small rows: take them one at a time, each with its test first, failing on the base, and its own commit, and report a row that turns out not to be small instead of widening its fix. A test file that you write holds one comment line, which says what the test checks. No two rungs edit one file of the code, the library or the tests; L, U and N edit Appendix I of the specification, each at its own lines, as its section says. L, U and N run the count stage and the distance stage once; W runs neither. No rung runs the team demos or the microGPT checks: the gather runs the 52 demos on the merged tree, and the commit stage the microGPT quick checks, which stay 7 of 7; microGPT and its helper files change no line. For each reserved point of a rung's section, the rung's skeptic runs one program on the base's code and on the rung's, whatever the worker's report says. The gather applies the rungs in the script's order, expected W, L, U, N, and builds the specification once. The skill's update for the last two landings has not run yet: where its part on how revived Fortress differs, its `library.md` or its `compiler.md` names `asFloat` as the conversion into `RR64`, the tree has no `asFloat`, and each of the eight number types declares the getter `x.asRR64` (F-324); F-282, F-380 and F-414 to F-416 state what run 1 built, which the skill does not hold yet.

### Before the launch

The coordinator, for run 1:

1. **Run 2 of climb batch 36 lands,** with its post-batch review and its record-landing. Done on 2026-11-29: landed at `c1e4e30855`, its review `dcd3f310e7`, its record-landing `1bf647d7ee` and `c09dcf8ad8`.
2. **This record read again on that landed tree:** rung A, whose files rungs F and B edited (`Library/FortressLibrary.fsi` and `.fss`); rung G's and K's citations of `changes.tex`, where F edited Appendix I; the gate's comparand; any row of this record that run 2 of 36 closed or rewrote (`ledger.py show N`). Correct each line number, name and count that the landed tree made false; change no rung's scope and no fork's default. Done on 2026-11-29, with run 2's sections where that landing moved a citation (the header's last comment line says what changed): no row of the batch was closed or rewritten by that landing; row 579, which its rung F rewrote, is back at `Integral`'s api alone by its record-landing, as rung N's step 2 takes it; no row is left out.
3. **The check of this record by a fresh reader on Fable,** its changes in place (`references/batch.md`, "The go"); the go was given in advance. Done on 2026-11-29 on `main` at `0c1ee941ec`, before run 2 of climb batch 36 landed (`climb-batch-37-review.md`): step 2's reading on the landed tree comes after it, and takes the review's list for it.
4. **The generator** for `--run 1`, its checks and the splice, as the manual's "Before the launch", step 4, gives them; the keys checked with `python3 -B explorations/compile-ladder/plan-37/manifest/lists37.py --run 1`. The base is `main`'s head after that commit. Done on 2026-11-29, after step 2: `lists37.py` "bad lists 0" for both runs; `gen37.py --run 1`, then `check37.js --run 1` "problems: 0" in a scratch copy, then `--write`; `workflow-scenarios.js` on the spliced script "problems: 0".
5. **The base build** at that base, outside the main tree (the manual's step 2), and its trial seed (step 3).
6. **The disk:** 10 GiB or more free for four rungs (section 2, "Cost and time"), after run 2 of 36's base build and worktrees are removed; `git status --porcelain` empty in the main tree.
7. **The launch from a turn that no message of the curator's started,** a check-in's turn.
8. **Check-ins** for about 9 hours, 45 minutes apart; the check-in file `<scratchpad>/batch37/checkins.txt`.

For run 2, after run 1's landing: sections W, L, U and N and "The rule the rungs keep" read again against the landed tree, with what run 2 of climb batch 36 changed in their files (W's `Evaluator.java`, which its rung T edited; N's `Library/FortressLibrary.fsi`, `.fss` and `Library/QuickCheck.fss`, which its rungs F and B edited); a base build at run 1's landing; the generator's block for `--run 2`, checked and spliced; then steps 6 to 8 with 10 GiB free and check-ins for about 5 hours (section 2, "Cost and time"). Run 1 landed on 2026-11-30 at `5e0ff14a7a`, its review `f802c76365`. The read again, the gate's comparand and the block were done on 2026-11-30 by the worker that prepared run 2 (the header's last comment line says what changed), with `lists37.py --run 2` "bad lists 0", `gen37.py --run 2`, then `check37.js --run 2` "problems: 0" in a scratch copy, then `--write`, and `workflow-scenarios.js` on the spliced script "problems: 0"; the base build and steps 6 to 8 are the coordinator's.

### The launch arguments

`Workflow({scriptPath: 'explorations/coordinator/climb-batch-workflow.js', args: {base: '<the full hash of main after step 4>', baseBuild: '/home/user/fortress-base37'}})` for run 1, and the same with run 2's base and its base build for run 2. The arguments of each are kept byte for byte.

### The gate, and what it should show

The comparands for run 1 are climb batch 36b's, in `compile-ladder/climb-batch-36b/gate/`, its figures read there before the launch: 3,770 tests in 64 suites, none failing, among them `CompilerJUTest` 1,849, `OneLibraryJUTest` 62, `OtherCompilerJUTest` 263, `LibraryJUTest` 86, the four system shards 909 and `SpecDataJUTest` 130 (`summary.txt`); 24 atomic programs, 72 of 72 runs `PASS`; the count 0 and the distance 0, each with `#crash none` (`checker-count.txt`, `distance.txt`); microGPT's quick pair 7 of 7 each. Step 7 judges each program of its list by the program's own verdict and has no comparand (P-103); its list holds 286 programs, 286 of them passing at that gate.

- `testFast`: the compiler track gains K's tests of rows 839 and 1129, G's test of row 368, and the promotions of K and G as plain tests; the onelibrary track gains A's test of row 355; the misc track P's JUnit test of row 702, a new suite.
- `testSystem`: A's and P's walk tests and promotions.
- The atomic runs: unchanged, the script's two lists as run 2 of climb batch 36 leaves them.
- Step 7, the interpreter's suite on the compiled path: no rung declares a program leaving its list; a test that a rung adds to `tests/` and that passes compiled joins it.
- The checker count: 0; the distance: 0, `#crash none`; reported, never red.
- The 52 team demos at the gather. microGPT's quick pair at the commit stage, 7 of 7 each.
- For run 2 the comparands are run 1's gate. `testSystem` gains W's, L's, U's and N's walk tests and promotions; `testFast`'s compiler track U's compiled twins, and its onelibrary track N's test of row 579.
- Run 1's gate, in `compile-ladder/climb-batch-37/gate/`, its figures read there before run 2's launch: 3,808 tests in 65 suites, none failing, among them `CompilerJUTest` 1,878, `OneLibraryJUTest` 64, `OtherCompilerJUTest` 263, `LibraryJUTest` 86, `ParserJUTest` 188, the four system shards 915, run 1's new `RatsTempDirJUTest` 1 and `SpecDataJUTest` 130 (`summary.txt`); 24 atomic programs, 72 of 72 runs `PASS`; the count 0 and the distance 0, each with `#crash none` (`checker-count.txt`, `distance.txt`); microGPT's quick pair 7 of 7 each. Step 7's list holds 287 programs: the 286 that passed at that gate and `tests/XXXOprParamMethodWalk.fss`, which joined there under the one library (`compile-ladder/gate/suite-compiled.tsv`).

### The ledger

New rows go into the ledger only through `ledger.py add`, by the gather.

- **Run 1, closed:** 842, 768, 839, 1074, 1075, 1043 and 1129 (K); 790, 396, 413, 889 and 366 (G), row 368 rewritten; 808, 607, 603, 109, 824, 355, 674 and 932 (A); 27, 128, 127, 1118, 702 and 1116 (P). Rows 1074 and 1043 closed or rewritten as rung K's section says.
- **Run 2, closed:** 1006, 1068, 1065, 1022, 1024, 920 and 119 (W); 372, 761, 1135, 1019, 938 and 1045 (L); 925, 924, 872, 915, 927 and 887 (U); 881, 579, 456, 457, 140, 332, 431 and 905 (N).
- A row that its rung reports not small stays open, with the rung's whole new line.

### After the landing

- **PLAN:** phase 4's line for this batch, and "Next".
- **The review queue:** consequential forks only, by the queue's head; this record has none. Item 110 built by N (rows 456 and 457).
- **The post-batch review** of each run.
- **The coordinator's tools:** row 532's time limit and row 1117's `fill` (section 5). `explorations/experiment/env.sh`'s removal of old parser folders (`:13-21`) and `compile-ladder/rung-inference-walk/harness-one.sh:37`'s private `java.io.tmpdir` stay after run 1: row 702's fix deletes a run's parser folder by a shutdown hook (`syntax_abstractions/rats/RatsUtil.java:141`), and a JVM that a runner stops by `timeout -k`, whose kill skips the hooks, still leaves its folder (F-416); the sweep removes only a folder that no live run can own, and the private folder keeps a killed run's folder in its tree's `tmp/` (`reviews/batch-37-review.md`, Part 1, finding 3).

### For the record-landing workflow

No rung edits a FACTS or POSITIONS entry. After run 1, these are false or name a closed row as open:

- **F-282, F-288 and F-294** (K, row 839): "an object's value parameter by its modifiers other than `var` and its type, not by its name (row 839)", and F-294's "compares no name of an object's value parameter (row 839)".
- **F-294 and F-297** (K, row 842): "it takes only a field, not a getter, for an api trait's field (row 842)"; "an api's field met by a component's getter stays refused (row 842)". F-294's "four ways" becomes two, rows 844 and 834's method half.
- **F-374** (K, row 1043): "a numeral as its value at a place of declared type is refused or fails verification, since the checker carries no declared type into it (row 1043)", in whole or in part.
- **F-380** (K, rows 1074 and 1075): "At such a place, a `try` that ends in numerals keeps the numeral's own type and is refused (row 1074), and so is a `case` or a `try` whose branches are numeral tuples at an untyped tuple binding (row 1075)."
- **F-39** (G, row 366): "Compiled, `Op[\+\]()` dies with `NoSuchMethodError` ... (row 366, open; ...)" and "A three-line change to `MethodInstantiater`, measured but not landed".
- **F-129** (G, row 413): "a dispatched overload arm whose static parameter has a concrete generic bound stops the compile in its sized form and dies at load in its type form (row 413)".
- **F-268 and F-315** (G, row 889): "For `Holder[\(Any, ZZ32)\]` it stops ... (row 889)."; "and a tuple that holds `Any` (row 889), are still refused".
- **F-106** (G, row 368): "Gap-ledger row 368 records the refusal.", for a private method.
- **F-279** (A, row 808): "`SubArray2`'s own `subarray` subtracts the output base instead of its own (`:3083`, row 808) ...".
- **F-83 and F-286** (A, row 607): "Open library bugs: `FlatString.rangeContains` finds only the first occurrence ... (row 607)", "Gated by `tests/StringPieces.fss`, which pins row 607's two wrong `false` answers."; "so it carries row 607's miss".
- **F-82** (A, row 603): "Open library bug (row 603): ...".
- **F-152 and F-264** (A, row 109): "(rows 109, 293)", where row 293 stays; "nine `Vector` and `Matrix` operators", with `Matrix`'s `pmul` the tenth.
- **F-285** (A, row 824): "`PureList`'s, at `Library/PureList.fss:73`, answers a list of objects at their elements' run-time types ... (row 824)."
- **F-225** (A, row 355): "The rule refuses, rightly, a team declaration, `PureList`'s `List` (row 355)."
- **F-403** (P, row 1118): "Under walk an equivalence operator that nothing declares, as `APPROX`, still loads and stops at its call with an internal error (row 1118)".
- **F-203** (P, row 702), "It deletes a `/tmp/fortress*rats` parser folder only if ...", stays true: `env.sh`'s step stays, since a killed JVM still leaves its folder (section 6, "After the landing").

After run 2:

- **F-325** (W, row 920): "a tuple under one cannot be taken apart (row 920)".
- **F-368** (W, rows 1022 and 1024): "a block binds a literal of another size (row 1022)"; "a `var` bound in a block to a literal is immutable (row 1024)".
- **F-367** (L, row 1019): "Not built: an immutable top-level variable keeps the generic value (row 1019)".
- **F-341** (L, row 1135): "one written as a static parameter's bound or a `typecase` arm's type loads (row 1135)".
- **F-329** (U, row 924): "A character past U+FFFF written as itself does not parse (row 924)."
- **F-323** (U, row 872): "`flatConcat` past U+FFFF keeping the low 16 bits (row 872)".
- **F-314 and F-316** (U, row 887): "`ZZ`'s `CHOOSE` keeps the 1 of walk's former glue ... (row 887)"; "On `ZZ`, `CHOOSE` answers 1 for `k < 0` or `k > n` ... (row 887, ...)".

P-180, P-174, P-37 and P-10 stay true.

### For the skill writer: the passages of `fortress-repo` this batch makes false or needless

The batch writes no skill text. After each landing, the record-landing workflow's skill writer removes or rewrites these passages, each as on `main` at `e444203b2a`; run 2 of climb batch 36's skill update comes between, so the writer finds each by its words.

After run 1:

- `references/compiler.md`, "Traps of the compiled path": the bullet "At a binding without a declared type, the checker refuses a `try` whose block and `catch` clause end in numerals ... (ledger row 1074). It also refuses a tuple binding to a `case` or a `try` whose branches are numeral tuples ... (ledger row 1075). Declare the types ...". Goes, or keeps only row 1074's second form if it stays (K).
- `references/compiler.md`, "Traps of the compiled path": the bullet "At a place that fixes a type ..., the checker refuses an atomic expression whose value is a numeral ..., and `atomic 1` fails the JVM's verification (ledger row 1043). Write `atomic do ... end`." Goes, or keeps `atomic 1` if it stays (K).
- `references/compiler.md`, "Traps of the compiled path": the bullet "A clean link does not prove that every call has its method. ... The export check compares no value parameter's name ... (ledger row 839). Give each value parameter the api's name." Goes (K).
- `references/library.md`, "Designing a change": "A field, as `x: ZZ32` in an api's trait: ... A component's getter does not match it, so declare a field in the component too (ledger row 842)." Rewritten: a getter of its name and type matches it (K).
- `references/compiler.md`, "What the compiled path cannot compile yet": "With a tuple that holds `Any` there, the code generator crashes (ledger row 889)." Goes (G).
- `references/build-and-caches.md`: the term "parser directory" ("The run makes it in its JVM's temporary directory and never deletes it."); "Setting up each call": "They leave out env.sh's removal of old parser directories in `/tmp` ..." and "With the lines above, your runs that import a DSL grammar put their parser directories in `<tree>/tmp/`. Hundreds of them once filled the disk allowance. So: When no run of yours is live, remove yours: `rm -rf <tree>/tmp/fortress*rats`." Rewritten, not dropped: a run deletes its parser folder when it exits; one killed without its shutdown hooks, as `timeout -k` kills, leaves it, so the removal stays for those (P).
- `references/gate.md`, "The steps": "Warning: deleting `/tmp/fortress*rats` can break other live runs. If the column shows less than 1 GB, delete `/tmp/fortress*rats`, ..." Rewritten, not dropped, as the passages above (P).

After run 2:

- `references/interpreter.md`, "How walk evaluates a program": the bullet "A `var` declared in a block with an array type and bound to an array literal ... is immutable ... (ledger row 1024). Bind the literal to an immutable name, and initialize the `var` from it." Goes (W).
- `references/interpreter.md`, "How walk evaluates a program": the bullet "An immutable top-level variable of arrow type, an object's field of arrow type and a declared arrow return type keep the generic value ... (ledger rows 1019, 1036)." Rewritten for row 1036's two forms (L).
- `references/interpreter.md`, "How walk evaluates a program": the bullet "A numeral type written as a static parameter's bound or a `typecase` arm's type loads and runs ... (ledger row 1135). The rules refuse it ..." Its first sentences go; the list of the forms walk refuses gains the two (L).

## 7. Files cited, with their links

- Records: [POSITIONS.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/POSITIONS.md), [FACTS.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/FACTS.md), [PLAN.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md), [the review queue](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/review-queue.md), [the gap ledger](https://github.com/palimondo/fortress/blob/main/explorations/fortress-gap-ledger.md), [CLIMB-BATCH-36.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/CLIMB-BATCH-36.md), [the planner's brief](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/plan-37/planner-brief.md), [the triage](https://github.com/palimondo/fortress/tree/main/explorations/compile-ladder/plan-37/triage), [the study of the small defects](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/pilot-review/c-defects.md), [climb batch 36's review](https://github.com/palimondo/fortress/blob/main/explorations/reviews/batch-36-review.md), [climb-batch-workflow.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/climb-batch-workflow.md).
- Code: [ExportChecker.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala), [Functionals.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala), [Misc.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala), [NamingCzar.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java), [VarCodeGen.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java), [OverloadSet.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java), [CodeGen.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java), [FortressMethodAdapter.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java), [MethodInstantiater.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/runtimeSystem/MethodInstantiater.java), [Evaluator.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java), [LHSEvaluator.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/interpreter/evaluator/LHSEvaluator.java), [BuildLetEnvironments.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildLetEnvironments.java), [DesugarerVisitor.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/interpreter/rewrite/DesugarerVisitor.java), [FTraitOrObject.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/FTraitOrObject.java), [NodeComparator.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/nodes_util/NodeComparator.java), [BuildEnvironments.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildEnvironments.java), [Coercions.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Coercions.java), [SpawnTask.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/interpreter/evaluator/tasks/SpawnTask.java), [OtherDecl.rats](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/parser/OtherDecl.rats), [Literal.rats](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/parser/Literal.rats), [SyntaxChecker.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java), [ExprDisambiguator.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala), [NodeUtil.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/nodes_util/NodeUtil.java), [RatsUtil.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/syntax_abstractions/rats/RatsUtil.java), [ExprFactory.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/nodes_util/ExprFactory.java), [the native helpers](https://github.com/palimondo/fortress/tree/main/ProjectFortress/src/com/sun/fortress/nativeHelpers), [FortressLibrary.fsi](https://github.com/palimondo/fortress/blob/main/Library/FortressLibrary.fsi), [FortressLibrary.fss](https://github.com/palimondo/fortress/blob/main/Library/FortressLibrary.fss), [FlatString.fss](https://github.com/palimondo/fortress/blob/main/Library/FlatString.fss), [PureList.fss](https://github.com/palimondo/fortress/blob/main/Library/PureList.fss), [PureList.fsi](https://github.com/palimondo/fortress/blob/main/Library/PureList.fsi), [QuickCheck.fss](https://github.com/palimondo/fortress/blob/main/Library/QuickCheck.fss), [NativeArray.fss](https://github.com/palimondo/fortress/blob/main/ProjectFortress/LibraryBuiltin/NativeArray.fss), [build.xml](https://github.com/palimondo/fortress/blob/main/build.xml).
- Specification: [source-code.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic/components/source-code.tex), [juxtameaning.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic/operators/juxtameaning.tex), [parallelism.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic/evaluation/parallelism.tex), [object.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic/expressions/object.tex), [lexical-structure.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic/lexical-structure.tex), [opr-overview.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic/operators/opr-overview.tex), [basic-integers.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic-lib/basic-integers.tex), [comparison.tex](https://github.com/palimondo/fortress/blob/main/Specification/advanced-lib/comparison.tex), [convenience.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic-lib/convenience.tex), [changes.tex](https://github.com/palimondo/fortress/blob/main/Specification/appendices/changes.tex).

## 8. For the coordinator: three lists

### The rows found stale, to be closed or rewritten

- **Row 297** (`Array[\RR64,(ZZ32,ZZ32,ZZ32)\]` beside `Matrix` refused under walk): the row's reduced program loads and runs cold at `120f21792c`, with an empty private caches folder, printing `(1) m^T = [0#3,0#2]` and `(2) t^T = [0#2,0#2,0#3]`, rc 0; the row says so itself. Close it by that run; the rank-2 pair is row 416 (`slice-3.md`, "The stale rows").
- **Row 547** (the checker's verdict depends on earlier components in one JVM): by its own note, at `c124c6b65` `fortress junit` refuses `SkFnBetween` alone and after `CoverageReturnGood.test`, so the order no longer shows; its reproducer folder was removed at `ab067d9b6`, so it was not run again (`slice-4.md`, "The stale rows").
- **Row 581** (`(3).minimum` refused against the one library): at `f9d6b40514`, `FORTRESS_LIBRARY=one bin/fortress typecheck` of a program printing `(3).minimum` and `(3).maximum` exits 0 with no error, where `(3).noSuchGetterHere` is refused, 'NaturalNumeral[\1,10,3\] has no getter called noSuchGetterHere' (`slice-4.md`).
- **Row 44** (`SUM` sealed by `Number`): `opr SUM` is `[\T extends AdditiveGroup[\T\]\]` (`Library/FortressLibrary.fss:3710-3713`); under walk at `f9d6b40514` a `SUM` over an array of `Vector[\RR64,2\]` printed `[0#2][ 4.0 6.0 ]`, over an array of `Array[\RR64,ZZ32\]` `[0#2][ 3.0 3.0 ]` (`slice-5.md`).

### The rows whose text is wrong

The rows that this batch closes are left out here: their text goes with them. Where only the line numbers are old, the row's place in the triage gives today's.

- **A rule of the specification or of PEG grammars, recorded as a gap:** 68 (the components chapter's note), 124 (the grammar's order of members), 126 (getters called as `receiver.getterName`), 145 (only an operator followed by `:` is conditional), 236 (PEG's rule order), 90 (`!:` is one token by the row's own citation), 67 (a usage note on the heap), 216, 255 and 280 (notes of the APL design).
- **Too wide or too narrow:** 12 (the spelling `[\T\ ...]` is not the specification's; `[[\T\] ...]` parses, and walk refuses it for want of an element type); 144 (it omits that the compiled path accepts `f(x)^T`, held by `XXXSuperscriptAfterCallRefusedCompiled`); 193 (the `AA_` exemption keeps radix words out of the operator words); 1117 (names `AplCore.fss` alone; the rung programs pass functions to `fill` too); 406 (it omits that `pEqv(BoolArg, BoolArg)` answers `pTrue` for every two booleans, `TypeAnalyzer.scala:384`); 555 (its program extends two instantiations of `Cmp`, which Fortress forbids); 1034 (the departure is from the Working Draft only); 165 (two defects in one row); 77 and 78 (they do not name P-60's limit to the overloading rules); 1139 (its reproducer is a plain test that pins the set as valid); 327 (only the compiled reading misses the boundary); 100 (walk's refusal is the right check of an uncovered abstract method; only the documentation is short); 111 ("prints the string backwards" no longer holds at one thread); 463 (its fix in `CompilerLibrary.fss` goes against P-38; the one library declares both); 466 (its class says the prelude; `NativeArray` is walk's library); 82 (the one library does not compile `spawn` either, so the switch-over does not close it); 1001 (two gaps: the code generator's crash and the definite-assignment check); 69 (`typecheck-old` is a dead mode that the switch-over does not remove).
- **A cause or a place now known:** 1019's repair is in `Coercions.coerceToDeclared`, not in `forVarDecl4` (taken); 1065's binding is the single-name branch of `forTypecase` (taken); 872's and 915's bindings are `simpleChar` and `simpleConcatenate`, not the glue (taken); 887 cites `interpreter/glue/prim/BigNum.java`, which no longer exists (taken).
- **Line numbers only:** 13, 471, 413, 579, 140, 905, 109, 369, 436, 480, 603, 607, 674, 808, 1022, 35, 368, 790, 877, 889, 890, 891, 964, 1043, 1067, 1074, 1075, 1103, 27, 366, 396, 372, 384, 878, 332, 355.

### The medium rows for a next batch, by area

- **Walk's array literals,** `LHSEvaluator.forLValue` and its neighbours, the area of rung W: 12, 49, 104, 106 and 107, 1025, 1105.
- **Walk's `where`-clause variables:** 754, 755, 868, 869, 777, 778.
- **Walk's generic methods:** 723 and 760 (one fix), 762 and 870, 1126, 1133, 1134, 1123.
- **Walk's initialisation order,** one mechanism: 323, 1023, 1027.
- **The code generator's operand stack and `try`:** 322 and 526, 890 and 891, 353; and its `typecase`: 964, 1067, 1070.
- **The checker's small mediums:** 769 and 835 (the export check), 1007, 1010, 1012, 1015 (`Functionals.scala`), 805, 1072, 1136, 1145.
- **The compiled one library:** 1085, 1086, 724, 565.
- **Strings and natives:** 931, 896, 904, 846, 369 (the tuple separator, with its 32 test files to measure first).
- **The library's ranges and arrays:** 522, 609, 436, 719, 35, 798, 1092, 700.
- **The parser and the grammars:** 200, 376, 1114, 359, 42; 211 with 181, 273, 274, 242, 202.
