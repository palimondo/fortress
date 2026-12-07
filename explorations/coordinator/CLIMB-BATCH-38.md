<!-- The record of climb batch 38, in three runs (climb batch 38, 38b and 38c), for the coordinating session, the curator and the batch's workers: the list for the batch after that climb batches 36 to 37b left, P-181's fixes and the small defects left, 63 rows in eleven rungs, each rung one area of the tree. Run 1, four rungs: the checker under P-181 (K: R-1136, R-1145, R-1144, R-1142, R-1150 and R-579); walk's load check of generic methods with five routed test edits (W: R-780, R-1139, R-1133 and R-1134); the compiled one library's walls (G: R-1137, R-1138, R-1149, R-1140 and R-643); the one library's apis and the front end (L: R-1159, R-1167, R-1168, R-1254, R-1255, R-1160 and R-1120). Run 2, four rungs on run 1's landed tree: the checker's overriding, object expressions and export check (O: R-1094, R-1107, R-1108, R-570, R-1097 and R-770); the checker's typing of expressions (T: R-1156, R-1151, R-1128, R-1165, R-1162 and R-837); walk's overrides and imports (V: R-1109, R-1123, R-1126, R-760, R-1146, R-1147 and R-744); the code generator's object methods, fields and frames (M: R-724, R-1104, R-1158, R-1166, R-1250 and R-1258). Run 3, three rungs on run 2's landed tree: a compiled call's dispatch over every visible declaration, and its call of an api declaration that the api's cover drops, with the api's six prints at `Number` and `Boolean` struck (D: R-1098, R-1266, R-1141, R-1265, R-1143 and R-1257); the checker's conditional parents, a value trait's extenders and an abbreviated array type in an `extends` clause (C: R-1240, R-1252, R-1259 and R-1260); walk's evaluator and where clauses, and the specification's export rule (E: R-1163, R-1105, R-1157, R-1248, R-1256 and R-1247). -->
<!-- History. Drafted 2026-12-05 by the planning worker of climb batch 38, on Opus, against `main` at `0920e46a3b`, whose original tree is climb batch 37b's landing `d56b64bcb0` but for five commits (`git log --oneline d56b64bcb0..0920e46a3b -- . ':!explorations' ':!docs' ':!.claude' ':!research'`): `a2fdc0b4b`, the removal of R-932's bounds check and its test `NativeArraySubscriptBoundsWalk` at the curator's ruling; `15c26df04` and `a02c7396a`, row labels in test comments; `cbead81e5`, R-369 split; `3b4d8cfef`, the rows filed by reading run, with twelve new expected-failure tests. Amended the same day at the coordinator's word, after `2d0c4ada7`, the owed checks of climb batch 35b's review (`process-engineering/owed-checks-35b-2026-12-05.md`): R-744, settled for the generic instance by P-26 over the team's checker, joins rung V; R-1120, settled as a defect of the overview's text, joins rung L as a revision of `Specification/preliminaries/overview.tex:401-405`; the new row for the compiled run time, which runs the plain declaration, joins rung D; it is R-1257 since that day. -->
<!-- Checked before the launch on 2026-12-05 by a fresh reader on Fable (`climb-batch-38-review.md`), with its corrections in place: `git diff 13cf5acb8 -- explorations/coordinator/CLIMB-BATCH-38.md` shows them. No row taken out; no question for the curator. -->
<!-- Checked again on 2026-12-05 at `67c779b2c`, after the late record-landing runs of climb batches 36b, 37 and 37b, against the `fortress-repo` skill, FACTS and the ledger as they then stood (`git diff 13cf5acb8 -- explorations/coordinator/CLIMB-BATCH-38.md` holds both checks): the skill's update for 37 and 37b has landed, so run 1's note on its stale passages goes, and the passages for the skill writer are quoted as they now stand (R-1094's workaround gone; R-1158's and R-1160's passages added); F-433, F-80, F-417 and P-45 join the landing's lists, F-433 V's and D's briefings; R-1258 joins rung M and R-1259 rung C, filed after the plan; every compiled test of a refusal gets an `XXX`-named `.test` file (F-383), and the object-expression tests of rung O are `typecheck` tests (F-394); rung C's mission reads R-1240's readers at no instance (F-255). No row taken out; no question for the curator. -->
<!-- Amended on 2026-12-07 at the coordinator's word, before any launch, after the curator's decision on review-queue item 616 (P-182), on `main` at `e83ef9f4b`, whose original tree is the planner's base's (`git log --oneline 0920e46a3b..e83ef9f4b -- . ':!explorations' ':!docs' ':!.claude' ':!research'` prints nothing). Sources: P-182; `reviews/export-rule-616-probes-2026-12-07.md`; `reviews/export-rule-616-dispatch-way-2026-12-07.md`, read whole. Rung D takes R-1098's call-site repair, the strike of the one library's api prints at `Number` and `Boolean` with `one_library_tests/XXXOneLibraryRunHalf.test` promoted, and the dispatch-way note's two candidate rows, filed as R-1265 and R-1266 with their probe programs copied into `reviews/evidence/export-rule-616/`; rung C takes R-1260; rung E the revision of the export rule's text, since it alone edits Appendix I in run 3. R-1098 is rewritten, no longer `CONTESTED`. Rung D's section now says, from its own step 4 and the note's section 3.3, item 4, that its dispatch as first planned would make `println(a)` at `a: Any = 3` die, which prints today; no run shows it. Rung D grows past the other rungs, and R-1098's repair stays in it: a rung of its own would edit `CodeGen.java` and `OverloadSet.java` beside D in one run (section 3, fork D1). No row taken out; no question for the curator. -->
<!-- The go. The curator has not given a go for this batch in advance (the planner's brief, `compile-ladder/plan-38/planner-brief.md`, "What to plan", item 5). By the planner's reading no fork of this record waits for him (section 3); the launch waits for his go. -->
<!-- Sources: the planner's brief; PLAN's phase 4 lines of climb batches 36, 36b, 37 and 37b and "Where we stand"; the reviews `reviews/batch-36-review.md`, `batch-36b-review.md`, `batch-37-review.md` and `batch-37b-review.md` (each's part for the batch after and its steps due), `PLAN-history.md`, "Climb batch 36b's landing, 2026-11-29" (its review-routed.1 and .2); `reviews/tie-rule-2026-11-24.md`; `process-engineering/rows-by-reading-run-2026-12-04.md`; the triage `compile-ladder/plan-37/triage/slice-1.md` to `slice-6.md`; `CLIMB-BATCH-37.md` and `CLIMB-BATCH-36.md`, their form and what each left out; POSITIONS P-10, P-11, P-26, P-37, P-38, P-45, P-46, P-60, P-146, P-151, P-173, P-180, P-181; FACTS F-26, F-34, F-39, F-88, F-225, F-253, F-255, F-257, F-268, F-285, F-363, F-369, F-380, F-383, F-394, F-396, F-399, F-400, F-405, F-408, F-417, F-429; the review queue's item 616; the ledger rows of sections 1, 4 and 5; the `coordinator` skill's `references/batch.md`; the manual `climb-batch-workflow.md`, "The manifest and the scatter", "Preparing a batch record" and "Before the launch". -->
<!-- The planner's reads: each site that a rung's fix edits, by `grep -n` and a bounded `sed -n` at `0920e46a3b`, the line numbers of section 4 as read there; every expected-failure test that a rung promotes, by `git ls-files`; the specification by `grep -rn '~<row>\b' Specification --include=*.tex` for each row taken; FACTS and the `fortress-repo` skill by the rows' numbers and by their subjects' words; the gate's comparand in `compile-ladder/climb-batch-37b/gate/`. No program was run: each defect stands reproduced by its row's own reproducer or run, as the rows quote them. -->

# Climb batch 38

## 1. The manifest, rung by rung

The batch's generator writes each run's manifest from this section. Each rung's `section` is its section 4 heading, word for word without its backticks. Run 1, climb batch 38, holds K, W, G and L in that order; run 2, climb batch 38b, holds O, T, V and M; run 3, climb batch 38c, holds D, C and E. No two rungs of a run edit one file of the code, the library or the tests; where two rungs of a run edit Appendix I of the specification, each keeps to its own lines (section 4, "The rule the rungs keep"). The expected minutes order the scatter only. REC stands for `doc:explorations/coordinator/CLIMB-BATCH-38.md#`, SPEC for `doc:Specification/`, and SRC for `code:ProjectFortress/src/com/sun/fortress/`. A briefing key marked (check) is also in the rung's `checks` list, which its skeptic, a judge and a repair round read. Every key was checked with `facts-extract.sh --check` on `main`, each key matching one place, REC's on this record as committed.

| run | id | slug | title | expected minutes |
|---|---|---|---|---|
| 1 | K | `rung-checker-ties-imports` | The checker under P-181: ties, imports and a numeral's brackets | 170 |
| 1 | W | `rung-walk-generic-method-load` | Walk's load check of generic methods | 150 |
| 1 | G | `rung-compiled-one-library-walls` | The compiled one library's walls | 170 |
| 1 | L | `rung-library-apis-front-end` | The one library's apis and the front end | 130 |
| 2 | O | `rung-checker-overriding-export` | The checker's overriding, object expressions and export check | 160 |
| 2 | T | `rung-checker-expressions` | The checker's typing of expressions | 160 |
| 2 | V | `rung-walk-overrides-imports` | Walk's overrides and imports | 160 |
| 2 | M | `rung-codegen-fields-verification` | The code generator's object methods, fields and frames | 150 |
| 3 | D | `rung-compiled-dispatch-components` | A compiled call dispatches over every visible declaration, and reaches an api declaration that the cover drops | 280 |
| 3 | C | `rung-checker-conditional-parents` | The checker reads a conditional parent only where its where clause holds | 140 |
| 3 | E | `rung-walk-evaluator-where` | Walk's evaluator and where clauses, and the export rule's text | 175 |

Fields common to the eleven rungs:

- **path:** `/home/user/fortress-<slug without its rung- prefix>`, as `/home/user/fortress-checker-ties-imports`; **branch:** `wip/<slug>`.
- **writes state:** no. **joins the gate:** none: every new or promoted test is in a gated folder. **expected moves:** none.
- **lands only with:** none. In each run every rung lands on its own. Run 2 is written on run 1's landed tree and run 3 on run 2's; no rung needs another rung of its own run.
- **its test is the stage:** no. **the stages:** K, L, O, T, D and C run the count stage and the distance stage once on their final trees, as a step of their sections: K, O, T, D and C edit Scala of the checker under `scala_src/`, L the library that the stages read and the parser, D the library's api too; W, G, V, M and E run neither and list their files (`STAGE_BLIND`): their edits are in walk, in the code generator and in the specification's text, which the stages do not read.
- **expected checker count:** none declared; the count stays 0 and the distance 0 with `#crash none`, as the last landed gate leaves them (F-53). **expected checker crash:** none.

### K
- **slug:** `rung-checker-ties-imports`
- **worktree:** `/home/user/fortress-checker-ties-imports`
- **section:** `K. The checker under P-181: a tie among a unit's own declarations, the error it reports, a tie among coercions, two imports of one signature, a program's own operator beside the library's, and a numeral's brackets (R-1136, R-1145, R-1144, R-1142, R-1150 and R-579)`
- **blurb:** six defects of the compiled checker where the order of declarations, or a hash, decides a call or its error, against P-181: a tie among a unit's own declarations keeps the first by place (R-1136); the error reported follows the first declaration by place (R-1145); the coercion named follows identity hashes (R-1144); two on-demand imports of one signature pass to a code-generator crash (R-1142), and so does a component's own declaration at a library operator's parameter types (R-1150); and a numeral's brackets, truncate and even through the self-typed Integral are an ambiguous coercion (R-579). The rung fixes them one at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each line of a test whose asserted value or pinned message changed, before and after; each team test or library line that the checker now refuses.
  - The two stages' tables on your final tree against the comparand, and the checker's timing before and after.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - A file edited beyond those named.
- **briefing** (16 keys, 12 checks):
  - ledger:1136 (check): the tie among a unit's own declarations kept by place, which closes.
  - ledger:1145 (check): the error reported that follows the first declaration by place, which closes.
  - ledger:1144 (check): the choice among coercions that follows identity hashes, which closes.
  - ledger:1142 (check): two on-demand imports of one signature not refused, which closes.
  - ledger:1150 (check): a component's own declaration at a library operator's parameter types, which closes.
  - ledger:579 (check): a numeral's brackets, truncate and even through the self-typed Integral, which closes.
  - P-181 (check): the order of declarations never decides a call: a rule decides it, or it is a static error.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - P-46 (check): a numeral runs a more specific declaration that its coercion reaches.
  - F-408 (check): the checker's choice by declared signatures, and the order of places it keeps.
  - F-429: an import adds an api's declarations to the unit's overload set, beside the library's.
  - `doc:explorations/reviews/tie-rule-2026-11-24.md#(9) The decisions` (check): the five cases of a tie and the way that P-181 takes for each.
  - SRC `scala_src/typechecker/impls/Functionals.scala#def callType(cs: List[Ranked]): Type = {`: R-1145's site; the head's branches follow it.
  - SRC `scala_src/typechecker/OverloadingChecker.scala#def checkOverloading(): JavaList[StaticError] = {` (check): the sets of a name that the No Duplicates Rule reads, imports among them.
  - SRC `scala_src/typechecker/CoercionOracle.scala#private def checkCoercionTrait(t: Type,`: R-1144's site, the head of a linear extension.
  - REC `Forks the batch takes` (check): the defaults you build.

### W
- **slug:** `rung-walk-generic-method-load`
- **worktree:** `/home/user/fortress-walk-generic-method-load`
- **section:** `W. Walk's load check of generic methods: two nested generic functional methods, an inherited pair with no meet, a pair covered by a third, two bounds of one simple name, and five test files (R-780, R-1139, R-1133 and R-1134)`
- **blurb:** four defects of walk's load check of generic methods, the list's second item since climb batch 36: two generic functional methods of a generic trait, one inside the other, stop at an extending object's first instance (R-780); an object that inherits two generic dotted methods with no declaration at their meet loads (R-1139); generic dotted methods that differ only in their bounds and that a third covers are refused (R-1133); and two bounds of one simple name, the component's type and an api's, share one key (R-1134). Beside them, five walk test files that assert what the checker rightly refuses, routed to this rung by the reviews of climb batches 36b and 37b. The rung fixes the rows one at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each line of a test that changed, before and after, and the value it checks.
  - Walk's suite on your final code: every test that failed after your change, with its cause.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - The files you edited, for `STAGE_BLIND`; a file edited beyond those named.
- **briefing** (13 keys, 9 checks):
  - ledger:780 (check): two nested generic functional methods of a generic trait stopping at an object's first instance, which closes.
  - ledger:1139 (check): the inherited generic methods with no declaration at their meet, which closes.
  - ledger:1133 (check): generic dotted methods that differ in their bounds, covered by a third, which closes.
  - ledger:1134 (check): two bounds of one simple name read as one key, which closes.
  - P-45 (check): overloads that differ in their static parameters, read on their declared domains.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-405 (check): walk's generic dotted methods of one name, each at its symbolic instance.
  - F-26: walk chooses between a generic and another declaration on declared domains.
  - F-257: a pair refused in the name of the rule that it breaks.
  - SPEC `advanced/overloading.tex#Declarations with Static Parameters` (check): the rules on declared domains that the load check applies.
  - SRC `interpreter/evaluator/values/OverloadedFunction.java#static private DomainReading methodPairValid(Overload o1, Overload o2) {` (check): R-1133's site; the Meet Rule's readers follow it.
  - SRC `interpreter/evaluator/values/Constructor.java#private static String genericKey(String s, GenericMethod g) {`: R-1134's key.
  - REC `Forks the batch takes` (check): the defaults you build.

### G
- **slug:** `rung-compiled-one-library-walls`
- **worktree:** `/home/user/fortress-compiled-one-library-walls`
- **section:** `G. The compiled one library's walls: a closure's self through a trait, a narrowing bridge's parameter name, a getter's narrower answer, and the failing assert's message (R-1137, R-1138, R-1149, R-1140 and R-643)`
- **blurb:** the compiled one library's next walls, each a program that the checker accepts and the JVM then refuses: a function expression in an object's generic method holds self at the trait's type, as a reduction over a zip of two lists does in the library (R-1137); a narrowing bridge forwards to a descriptor named by a parent's parameter of the same name, as a Vector's copy does (R-1138); a getter that narrows its answer, as a range's left, has no method at the inherited descriptor, so a string's s[2:] dies (R-1149); a failing assert with a message dies (R-1140, which gains its test); and R-643, run once after R-1138's fix. Beside them, four programs of the gate's step 7 traced and given rows. The rung fixes them one at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after, with the verifier on; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each program of the gate's step 7 that you traced, its cause and its row.
  - The compiled tracks and the onelibrary track on your final code.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - The files you edited, for `STAGE_BLIND`; a file edited beyond those named.
- **briefing** (13 keys, 7 checks):
  - ledger:1137 (check): a closure in a generic method holding self at a trait's type, which closes.
  - ledger:1138 (check): a narrowing bridge's target named by a parent's parameter, which closes.
  - ledger:1149 (check): a getter's narrower answer with no method at the inherited descriptor, which closes.
  - ledger:1140 (check): the failing assert's message under the one library, which gains its test.
  - ledger:643: an inherited generic method called by name, run once after R-1138's fix.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - P-37: the prelude gains no declaration.
  - F-396 (check): the one library compiled to jars, and the walls a run meets.
  - F-34: the code generator refuses no declaration of the fourteen components.
  - SRC `compiler/codegen/CodeGen.java#private void generateForwardingFor(Functional from_fnl, Functional to_fnl, boolean forward_to_non_overload,` (check): the bridges, R-1138 and R-1149.
  - SRC `compiler/codegen/CodeGen.java#public void forFnExpr(FnExpr x) {`: where a function expression's class is made, R-1137.
  - `doc:explorations/coordinator/PLAN-history.md#Climb batch 36b's landing, 2026-11-29@review-routed.2 five programs`: the programs to trace under the one library.
  - REC `Forks the batch takes` (check): the defaults you build.

### L
- **slug:** `rung-library-apis-front-end`
- **worktree:** `/home/user/fortress-library-apis-front-end`
- **section:** `L. The one library's apis and the front end: PureList's subscripts, Condition's getDefault, QuickCheck's generate, a where constraint, a widening coercion, the harness's refusals at load and the overview's shorthands (R-1159, R-1167, R-1168, R-1254, R-1255, R-1160 and R-1120)`
- **blurb:** six small defects of the one library's apis and of the front end: PureList's api declares neither of its component's subscripts (R-1159); Condition's api leaves out getDefault (R-1167); QuickCheck's GenGenerator declares generate at the wrong type, so the checker refuses QuickCheck (R-1168); the grammar never reaches its alternative for the where constraint widens or coerces (R-1254); the syntax check refuses the modifier widens on a coercion (R-1255); and walk's harness counts no refusal of the syntax check as a refusal at load (R-1160). Beside them, the specification's overview gives three ASCII names of operators that its operators appendix does not, NOTEQUIV among them, a revision of its text (R-1120). The rung fixes them one at a time, each with its test first, but the specification's, which has none.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each error of the checker against QuickCheck after the first, with its message and its row.
  - The overview's three lines before and after, in the revision form.
  - Walk's suite, the onelibrary track and the parser track on your final tree, and the two stages' tables against the comparand.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - A file edited beyond those named.
- **briefing** (17 keys, 12 checks):
  - ledger:1159 (check): PureList's api without its subscripts, which closes.
  - ledger:1167 (check): Condition's api without getDefault, which closes.
  - ledger:1168 (check): QuickCheck's GenGenerator generate at the wrong type, which closes.
  - ledger:1254 (check): the where constraint widens or coerces refused by the grammar, which closes.
  - ledger:1255 (check): the modifier widens refused on a coercion, which closes.
  - ledger:1160 (check): the harness's load keys and the syntax check's refusal, which closes.
  - ledger:1120 (check): the overview's three operator shorthands that the operators appendix does not give, which closes.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - P-37: the prelude gains no declaration.
  - P-96: the revision form of a change of the specification's text.
  - `doc:explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md#3. E.skeptic.2 (R-1120)` (check): why the operators appendix's names hold, and the overview's lines to revise.
  - F-285: the clause forms' static arguments, and PureList's subscripts.
  - F-383 (check): what walk's harness counts as a refusal at load.
  - SPEC `basic/conversions-coercions.tex#Coercion Declarations` (check): the widening coercion and the where constraint it names.
  - SRC `parser/MayNewlineHeader.rats#transient WhereConstraint WhereConstraint =`: R-1254's rule, its alternatives in order.
  - SRC `tests/unit_tests/FileTests.java#Thrown while the interpreter built the program's environments` (check): R-1160's site.
  - REC `Forks the batch takes` (check): the defaults you build.

### O
- **slug:** `rung-checker-overriding-export`
- **worktree:** `/home/user/fortress-checker-overriding-export`
- **section:** `O. The checker's overriding, object expressions and export check: a narrower return type, an override under a where clause, an object expression's overrides, and a functional method in an api (R-1094, R-1107, R-1108, R-570, R-1097 and R-770)`
- **blurb:** six defects of the compiled checker's overloading and export checks: an object's dotted method that narrows the return type of a self-typed or comprising trait's method is refused (R-1094); an override that overrides only by a conditional extension's bound is refused (R-1107); an object expression is checked by no per-provider rule, so an override there that overrides nothing, a pair that only it provides and a getter's return type pass (R-1108, R-570 and R-1097, one mechanism); and an api whose trait and an object below it declare one functional method is refused by the export check (R-770). The rung fixes them one at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each line of a test whose pinned message changed, before and after; each team test or library line that the checker now refuses.
  - The two stages' tables on your final tree against the comparand, and the checker's timing before and after.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - A file edited beyond those named.
- **briefing** (15 keys, 11 checks):
  - ledger:1094 (check): an object's narrower return type over a self-typed or comprising trait's dotted method, which closes.
  - ledger:1107 (check): an override under a conditional extension, which closes.
  - ledger:1108 (check): an override in an object expression not checked, which closes.
  - ledger:570 (check): an object expression checked by no per-provider rule, which closes with R-1108.
  - ledger:1097: an object expression's getter return type not checked, run after R-1108's fix.
  - ledger:770 (check): an api trait and an object below it with one functional method, which closes.
  - P-146 (check): the self-typed traits' signatures at the plain trait type.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-225 (check): self in a self-typed trait's bodies, and R-1094's departure.
  - F-394: a getter's return type checked against the one it hides.
  - F-88 (check): what a trait provides and what an override overrides, and R-1107 and R-1108.
  - SPEC `basic/traits.tex#Method Declarations` (check): inheritance, overriding and the return type.
  - SRC `scala_src/typechecker/OverloadingChecker.scala#private def checkOverridingReturnType(name: IdOrOpOrAnonymousName,` (check): R-1094's check.
  - SRC `scala_src/typechecker/OverloadingChecker.scala#private def toMethodArrows(set: Set[(JavaFunctional, StaticTypeReplacer, TraitType)])`: where a dotted method's receiver is read.
  - REC `Forks the batch takes` (check): the defaults you build.

### T
- **slug:** `rung-checker-expressions`
- **worktree:** `/home/user/fortress-checker-expressions`
- **section:** `T. The checker's typing of expressions: a try with a finally, a numerals' array literal, a typecase that narrows, a nested pattern under Any, outcome in an ensures clause and a field without a type (R-1156, R-1151, R-1128, R-1165, R-1162 and R-837)`
- **blurb:** six defects of the compiled checker's typing of expressions: a try with a finally clause is typed as the join with the finally's type (R-1156); a numerals' array literal at a declared number array type is typed at the union of its numerals' types (R-1151, the cases where its two readings agree); a typecase without a binding does not narrow its variable, the cause of 17 of 19 one-library refusals in the count of the interpreter's suite (R-1128); a nested tuple pattern under Any is refused as unreachable (R-1165); outcome is not bound in an ensures clause (R-1162); and an object's field without a type is refused (R-837). The rung fixes them one at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each line of a test whose pinned message changed, before and after; each team test or library line whose verdict changed.
  - The two stages' tables on your final tree against the comparand, and the checker's timing before and after.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - A file edited beyond those named.
- **briefing** (15 keys, 12 checks):
  - ledger:1156 (check): a try with a finally typed as the join with the finally's type, which closes.
  - ledger:1151 (check): a numerals' array literal at a declared number array type, which closes in part.
  - ledger:1128 (check): a typecase without a binding that does not narrow its variable, which closes.
  - ledger:1165 (check): a nested tuple pattern under Any refused as unreachable, which closes.
  - ledger:1162 (check): outcome not bound in an ensures clause, which closes.
  - ledger:837 (check): an object's field without a type refused, which closes.
  - P-173 (check): a numeral converts where it stands, and takes its default elsewhere.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-380 (check): a numeral at the end of a block, a case, an atomic expression or a try.
  - SPEC `basic/expressions/try.tex#Try Expressions` (check): the try's value and the finally clause's type.
  - SPEC `basic/expressions/typecase.tex#Typecase Expressions` (check): what a typecase binds, and its clauses.
  - SPEC `basic/functions.tex#Function Contracts`: outcome bound to the return value.
  - SRC `scala_src/typechecker/impls/Misc.scala#case STry(SExprInfo(span, paren, _), body, catchC, forbidC, finallyC) => {` (check): R-1156's case, the precedent of the others in this file.
  - SRC `scala_src/typechecker/Thunker.scala#Must provide type for initializer`: R-837's refusal.
  - REC `Forks the batch takes` (check): the defaults you build.

### V
- **slug:** `rung-walk-overrides-imports`
- **worktree:** `/home/user/fortress-walk-overrides-imports`
- **section:** `V. Walk's overrides and imports: an override that hides other overloads, two excluding generic functional methods, an assumed receiver's generic methods, an imported cover, two imports of one signature and a dotted call's static arguments (R-1109, R-1123, R-1126, R-760, R-1146, R-1147 and R-744)`
- **blurb:** six defects of walk's overload sets: an object's override hides every inherited declaration of its name, not only those it overrides (R-1109); of two excluding generic functional methods the second is never chosen (R-1123); a receiver assumed at a trait of two generic dotted methods stops, 'Missing type U' (R-1126), with R-760's mechanism, run after it; and, by P-181, a unit's own overloads that an imported declaration covers are refused (R-1146), and two imports of one signature load and run one body by no rule (R-1147); and a dotted call that writes static arguments to a name with a plain and a generic method stops, where it runs the generic instance, as the team's checker types it (R-744). The rung fixes them one at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each line of a test that changed, before and after, and the value it checks.
  - Walk's suite on your final code: every test that failed after your change, with its cause.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - The files you edited, for `STAGE_BLIND`; a file edited beyond those named.
- **briefing** (18 keys, 14 checks):
  - ledger:1109 (check): an object's override hiding every inherited overload of its name, which closes.
  - ledger:1123 (check): the second of two excluding generic functional methods never chosen, which closes.
  - ledger:1126 (check): an assumed receiver of overloaded generic dotted methods, which closes.
  - ledger:760: a generic dotted method beside a plain one, run after R-1126.
  - ledger:1146 (check): the unit's overloads covered by an imported declaration refused, which closes.
  - ledger:1147 (check): two imported declarations of one signature loaded, which closes.
  - ledger:744 (check): a dotted call writing static arguments to a plain and a generic method, which closes.
  - P-181 (check): the order of declarations never decides a call: a rule decides it, or it is a static error.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-400: the modifier override as the code generator compiles it, and R-1109.
  - F-405 (check): walk's generic dotted methods, and R-1123 and R-1126.
  - F-429 (check): an import adds an api's declarations to the unit's overload set.
  - F-433 (check): a call that writes static arguments reaches only the declarations whose static parameters take them, and R-744.
  - P-26 (check): the team's later decision, here its checker's rule for written static arguments.
  - `doc:explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md#2. L.worker.1 (R-744)` (check): why a call's written static arguments leave a plain declaration out, and R-744's way.
  - SPEC `basic/components/source-code.tex#Import Statements` (check): one overload set from the declarations declared and imported.
  - SRC `interpreter/evaluator/values/DottedMethodApplication.java#private static FValue asMethodOverloads(OverloadedFunction of, String mname, Environment selfEnv) {`: R-1126's site.
  - REC `Forks the batch takes` (check): the defaults you build.

### M
- **slug:** `rung-codegen-fields-verification`
- **worktree:** `/home/user/fortress-codegen-fields-verification`
- **section:** `M. The code generator's object methods, fields and frames: a generic functional method beside a plain one, a field's tuple binding, a nested tuple in an extends clause, a try that ignores a pair, a native method's message, and a typecase pattern's nested names (R-724, R-1104, R-1158, R-1166, R-1250 and R-1258)`
- **blurb:** six defects of the code generator: an object that overloads a generic functional method beside a plain one stops the compile with a ClassCastException (R-724); a field declared by a tuple binding to a call stores the whole tuple in each field (R-1104); a tuple or arrow static argument nested in another in an extends clause crashes the code generator (R-1158); a try that ignores a pair-valued call fails the JVM's verification (R-1166); the native-wrapper generator's refusal names a type and no method (R-1250); and a name inside a nested tuple pattern of a typecase clause is read as a top-level variable, so the run dies with a NoClassDefFoundError (R-1258). The rung fixes them one at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after, with the verifier on; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - The compiled tracks and the onelibrary track on your final code.
  - Step 7's runner on `tests/TypecaseTypeOnlyElementWalk.fss` under both libraries, and its verdict.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - The files you edited, for `STAGE_BLIND`; a file edited beyond those named.
- **briefing** (15 keys, 10 checks):
  - ledger:724 (check): an object's generic functional method beside a plain one, which closes.
  - ledger:1104 (check): a field bound by a tuple binding to a call, which closes.
  - ledger:1158 (check): a nested tuple or arrow static argument in an extends clause, which closes.
  - ledger:1166 (check): a try that ignores a pair, failing verification, which closes.
  - ledger:1250 (check): the wrapper generator's message that names no method, which closes.
  - ledger:1258 (check): a name inside a typecase clause's nested tuple pattern read as a top-level variable, which closes.
  - ledger:368: the public half, which stays: its way is not settled.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-399 (check): the dispatch method of a functional method, and R-724.
  - F-268 (check): Any in an extends clause's static argument, the precedent of R-1158's fix.
  - F-417: a typecase pattern's names bound by position, and what the compiled path binds.
  - SPEC `basic/objects.tex#Field Declarations`: a field declaration is a variable declaration.
  - SRC `compiler/codegen/CodeGen.java#private void generateTypeReference(CodeGenMethodVisitor mv2,` (check): R-1158's method.
  - SRC `compiler/codegen/CodeGen.java#private void bindElementsAndGenerateClauseBody(Pattern p, TupleType typ, Block body) {`: R-1258's site, the top-level names bound.
  - REC `Forks the batch takes` (check): the defaults you build.

### D
- **slug:** `rung-compiled-dispatch-components`
- **worktree:** `/home/user/fortress-compiled-dispatch-components`
- **section:** `D. A compiled call dispatches over every visible declaration that its arguments reach, whichever component declares it, and names the api's wider declaration where the api's cover drops the one it chose; its written static arguments leave a plain one out; and the api's six prints at Number and Boolean are struck (R-1098, R-1266, R-1141, R-1265, R-1143 and R-1257)`
- **blurb:** P-181's fix on the compiled path, one mechanism, and P-182's repair of the same naming of a call: a compiled call dispatches only over the declarations of the component of the declaration that the checker names, so a more specific declaration of another component never runs (R-1141), and a tie that a comprises clause covers across two components runs the body that the apis' file names put first (R-1143); and a call of an api declaration that the api's cover drops, which its component meets only by a wider declaration, names that declaration's own method and dies, NoSuchMethodError (R-1098). By P-181 a compiled call dispatches over every visible declaration of the name that its arguments can reach, as walk does; by P-182 it names, for a covered declaration, the api's uncovered declaration above it, whose header the component holds as its dispatch method, and the one library's api loses its six prints at Number and Boolean. Beside them, the cover accepts a covering declaration of wider return type (R-1266); a caller's overload method names another component's renamed body (R-1265); and a compiled call that writes static arguments runs a plain declaration that its checker left out (R-1257, the row that the owed checks of climb batch 35b filed beside R-744). The rung strikes the prints and repairs the call first, then builds the dispatch, each test first, and reports at once if the dispatch's cost passes a rung's.
- **points to report:**
  - The fix as made, by file and member, and the form of the dispatch at a call.
  - Each test, failing on the base and passing after, with the verifier on; each expected failure promoted, by its old and its new name.
  - The six api prints before and after, and each one-library run test that the strike lets pass.
  - Each site where a compiled call names an api declaration's method, and whether it now names the uncovered declaration above a covered one, or why not.
  - If the rows turned out larger than a rung, what you found and each row's whole new line.
  - Each program of the compiled tracks that changes its verdict or its output, besides your tests; each component that the export check now refuses.
  - The two stages' tables on your final tree against the comparand, and the checker's timing before and after.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - A file edited beyond those named.
- **briefing** (21 keys, 18 checks):
  - ledger:1098 (check): a call of an api declaration that the api's cover drops, naming the declaration's own method, which closes.
  - ledger:1266 (check): the cover that accepts a covering declaration of wider return type, which closes.
  - ledger:1141 (check): a compiled call that never runs another component's more specific declaration, which closes.
  - ledger:1265 (check): a caller's overload method naming another component's renamed body, run after R-1141's dispatch, which closes.
  - ledger:1143 (check): a covered tie across components decided by the apis' file names, which closes.
  - ledger:1257 (check): a compiled call that writes static arguments running the plain declaration its checker left out, which closes.
  - P-181 (check): a compiled call dispatches over every visible declaration that its arguments can reach.
  - P-182 (check): the six api prints struck, the cover kept, and the call that names the api's wider declaration, with no forwarder.
  - P-60 (check): the tie that a comprises clause covers, and the call's type.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-408 (check): the checker's choice, and the order of places that names the head.
  - F-429: an import adds an api's declarations to the unit's overload set.
  - F-433 (check): a call that writes static arguments reaches only the declarations whose static parameters take them, and R-1257.
  - `doc:explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md#2. L.worker.1 (R-744)`: the compiled run time's dispatch to the plain declaration, the new row of section 2, What follows.
  - `doc:explorations/reviews/tie-rule-2026-11-24.md#(9) The decisions` (check): the way taken for case B, a dispatch at the call over the set's members.
  - `doc:explorations/reviews/export-rule-616-dispatch-way-2026-12-07.md#3. The change that reaches the component's declarations, and its cost (item 3)` (check): the call's repair, each site that names an api declaration's method, and the return type that the cover does not read.
  - SPEC `basic/components/source-code.tex#Cross-Component Overloading` (check): one overload set across components.
  - SPEC `basic/components/source-code.tex#Export Statements` (check): what satisfies an exported function, and the return clause that R-1266 asks.
  - SRC `scala_src/useful/STypesUtil.scala#def rewriteApplicand(fn: Expr,` (check): where the checker names the declaration that a call calls.
  - SRC `scala_src/typechecker/ExportChecker.scala#private def uncoveredDeclarations(checker: OverloadingChecker,` (check): the cover, the one helper that the call is to read with the check, and R-1266's site.
  - REC `Forks the batch takes` (check): the defaults you build.

### C
- **slug:** `rung-checker-conditional-parents`
- **worktree:** `/home/user/fortress-checker-conditional-parents`
- **section:** `C. The checker reads a conditional parent only where its where clause holds: the parents and the inherited excludes clauses; a reference object below a value trait; and an abbreviated array type in an extends clause (R-1240, R-1252, R-1259 and R-1260)`
- **blurb:** four defects of the compiled checker's readers of a type's extends clause, besides its subtype relation, which already reads conditional extension: the readers of a type's parents, TypeAnalyzer's ancestors with checkP and the overloading checker's above, see a conditional parent at no instance, so two declarations that exclude are refused (R-1240); and the readers of the clause itself apply an inherited excludes clause at every instance, so an object that extends the conditional parent where its clause fails is refused (R-1252); and, in the same check of a type's extends clause, a reference object that extends a value trait is accepted, where the specification requires a value object and walk refuses it at load (R-1259); and, in that check too, an object that extends a generic trait at an abbreviated array type, as RR64[3], is refused as excluding the trait, where the type written out compiles and runs against the one library (R-1260). The rung fixes them one at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each reader of section 10 of the conditional-extension report that your fix changes, and each that it leaves, with why.
  - Each type of the library, the prelude or the tests below a value trait without the modifier value, and what the checker now does with it.
  - The two stages' tables on your final tree against the comparand, and the checker's timing before and after.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - A file edited beyond those named.
- **briefing** (15 keys, 11 checks):
  - ledger:1240 (check): the readers of a type's parents that ignore a conditional parent's where clause, which closes.
  - ledger:1252 (check): the inherited excludes clauses read at every instance, which closes.
  - ledger:1259 (check): a reference object below a value trait accepted, which closes.
  - ledger:1260 (check): an object that extends a generic trait at an abbreviated array type refused, which closes.
  - P-151 (check): conditional extension, one of the three where forms built.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-255 (check): the subtype relation reads conditional extension; the other readers do not.
  - F-268: a generic trait's static argument in an extends clause, and R-1260.
  - SPEC `basic/trait-parameters.tex#Where Clauses` (check): a type extends the entry exactly where the constraints hold.
  - SPEC `basic/traits.tex#Value Traits` (check): every subtrait and every object below a value trait is a value type.
  - SPEC `basic/expressions/aggregate.tex#Array Expressions` (check): the abbreviated array type and the trait it stands for.
  - `doc:explorations/compile-ladder/rung-checker-conditional-extension/REPORT.md#10. The other readers of a type's extends clause, and what each does with a conditional parent` (check): each reader, and what it does today.
  - SRC `scala_src/types/TypeAnalyzer.scala#def ancestors(t: TraitType): Set[BaseType] =`: R-1240's reader.
  - SRC `scala_src/typechecker/TypeHierarchyChecker.scala#def checkDeclComprises(decl: Id,`: the check of each extends entry, R-1252's, R-1259's and R-1260's.
  - REC `Forks the batch takes` (check): the defaults you build.

### E
- **slug:** `rung-walk-evaluator-where`
- **worktree:** `/home/user/fortress-walk-evaluator-where`
- **section:** `E. Walk's evaluator and where clauses: a postfix after a subscripted power, a typed tuple's array literal, an opr parameter's own method, two where clauses, a call that breaks one, and a generic method outside its bound (R-1163, R-1105, R-1157, R-1248, R-1256 and R-1247); and the export rule's text`
- **blurb:** six defects of walk: a postfix operator after a subscripted element's power is refused, which the specification and the compiled path allow (R-1163); an array literal inside a tuple bound at a tuple type is not built (R-1105); an object whose opr static parameter names its own operator method dies at instantiation (R-1157); two generic overloads whose where clauses differ share one instantiation (R-1248); a call that breaks a function's own where clause runs (R-1256); and an object's generic method called outside its bound stops with an internal error, not a type error (R-1247). The rung fixes them one at a time, each with its test first. Beside them, since it alone edits Appendix I in this run, it revises the specification's export rule as P-182 asks: the text states the rule of the team's note beside it, that a wider declaration satisfies an exported function where a wider exported declaration covers it, in the revision form.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each line of a test that changed, before and after, and the value it checks.
  - Walk's suite on your final code: every test that failed after your change, with its cause.
  - Each sentence of the specification that your change makes false, before and after.
  - The export section's passage before and after, in the revision form, with its Appendix I entry and each departure that the entry names.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - The files you edited, for `STAGE_BLIND`; a file edited beyond those named.
- **briefing** (18 keys, 12 checks):
  - ledger:1163 (check): a postfix operator after a subscripted element's power, which closes.
  - ledger:1105 (check): an array literal inside a tuple bound at a tuple type, which closes.
  - ledger:1157 (check): an object whose opr parameter names its own operator method, which closes.
  - ledger:1248 (check): two generic overloads whose where clauses differ sharing one instantiation, which closes.
  - ledger:1256 (check): a call that breaks a function's where clause, which closes.
  - ledger:1247 (check): an object's generic method outside its bound, an internal error, which closes.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - P-151 (check): a function's own where clause, checked at a call.
  - P-182 (check): the specification's text to state the note's rule, which the export check's cover builds.
  - P-96: the revision form of a change of the specification's text.
  - F-363 (check): the math items after a primary, and R-1163.
  - F-39: an opr static argument, and R-1157.
  - F-253: a generic method's static arguments inferred under walk, and R-1247.
  - SPEC `basic/operators/juxtameaning.tex#Juxtaposition` (check): which items may follow an exponentiation.
  - SPEC `basic/components/source-code.tex#Export Statements` (check): the union sentence and the team's note beside it that the revision takes into the text.
  - SRC `interpreter/evaluator/Evaluator.java#public FValue forMathPrimary(MathPrimary x) {`: R-1163's site.
  - SRC `interpreter/evaluator/values/Coercions.java#private static FValue coerceTuple(FTypeTuple target, FValue v) {`: R-1105's site.
  - REC `Forks the batch takes` (check): the defaults you build.

## 2. For the curator

### The words this record uses

- **Walk** is the interpreter. The **compiled path** first checks a program's types with the **checker**, then writes JVM bytecode with the **code generator**, and the **run time** runs it.
- The **prelude** is the small library that the compiled path uses today. The **one library** is the interpreter's library. At the **switch-over**, the compiled path moves onto the one library and the prelude is deleted.
- A **row** is one known defect in the gap ledger, the project's list of bugs. An **expected-failure test** is a test that is known to fail and is marked so; to **promote** it is to make it a plain test once the fix lands.
- A **rung** is one piece of work, built by one worker and checked by a second, the skeptic. In this batch a rung is one area of the tree, and holds three to seven rows. A **run** is one launch of the batch workflow. The **gate** is the full test pass before a run lands.
- A **fork** is a choice that the batch makes. Its **default** is the way it builds unless you say otherwise.
- The **checker count** and the **distance** are two counts of the errors that the checker still finds in the one library. Both are 0 today, and the switch-over needs them at 0.
- **Appendix I** is the specification's list of what the revival changed, each entry with its effect on walk and the compiled path.
- An **overload set** is all the declarations of one name that a call can choose among. A **tie** is a call where two or more of them fit and none is more specific than the others.
- A **conditional parent** is a parent type that a type extends only where a `where` clause holds, as `trait P[\E\] extends { G[\ZZ32\] where { E extends Fine } }`: a `P[\E\]` is a `G[\ZZ32\]` only where `E` extends `Fine`.
- **microGPT** is the model program. No rung changes a line of it.

### The go

This batch takes the list that climb batches 36 to 37b left for the batch after, your decision that the order of declarations never decides a call (P-181, "a rule of the language decides it, or the call is a static error"), your decision on the export rule, which strikes the one library's six typed prints and has a compiled call reach a component's wider declaration (P-182), and the small defects left. You have not given a go for it in advance. No fork waits for you: each rung builds a fix that its row, the specification, your decision on ties or your decision that a defect is fixed as the work goes already settles, and section 3 says why, fork by fork. Each row whose fix needs a choice that the record does not settle is left out, with one line that says why. No rung changes a line of microGPT. The launch waits for your go and for about 3 GiB of disk (below, "Cost and time").

### The three runs

- **Run 1, climb batch 38, four rungs:** K, the checker under P-181; W, walk's load check of generic methods; G, the compiled one library's walls; L, the one library's apis and the front end. 22 rows.
- **Run 2, climb batch 38b, four rungs:** O, the checker's overriding and export checks; T, the checker's typing of expressions; V, walk's overrides and imports; M, the code generator's object methods, fields and frames. 25 rows. It runs on run 1's landed tree.
- **Run 3, climb batch 38c, three rungs:** D, a compiled call's dispatch across components, and its call of an interface's declaration that a wider one covers; C, the checker's conditional parents, a value trait's extenders and an abbreviated array type; E, walk's evaluator and where clauses, and the specification's export rule. 16 rows, among them R-1257, the compiled sibling of R-744 that the owed checks of climb batch 35b filed; R-1259, filed after the plan with run 2's R-1258; and, since your decision on the export rule (P-182), R-1098 with the two rows that its probes found, R-1265 and R-1266, and R-1260. It runs on run 2's landed tree.
- **Why three runs.** The disk holds four rungs a run. And the code generator's three rungs (G, M and D) all edit its main file, `CodeGen.java`, and the checker's rungs K and T one file, `Functionals.scala`, and K, O and C another, `OverloadingChecker.scala`: no gather can merge two rungs' edits of one file, so each goes in its own run.
- **Why these first.** Run 1 takes the list in its order: the tie that P-181 makes a static error first, then walk's load check of generic methods, then the one library's walls. Its rows are the ones that the record most works around: four FACTS entries and a passage of the workers' skill teach walk's refusal of a valid generic pair (R-780), five entries name the one library's walls, and one team-shaped test pins the tie by place.

### Run 1, rung by rung

Each program is shortened to the lines that matter.

**K. The checker under your decision that the order never decides.**

- What it changes: the checker only.

      trait A excludes B end
      trait B end
      f[\T extends A\](x: T): ZZ32 = 1
      f[\T extends B\](x: T): String = "b"
      g[\X extends { A, B }\](x: X): ZZ32 = do r = f(x); r end

  `g`'s argument is both an `A` and a `B`, a type that holds no value, so both `f`s fit and neither is more specific.
- Today, compiled: with A's `f` written first, it compiles; with B's first, it is refused, 'Function body has type String, but declared return type is ZZ32.' The order decides. Through an api, both orders are refused.
- After: refused in both orders, 'Ambiguous call', as through an api. Walk, which has no static types, runs it as before.
- Its other rows: which error the checker reports for a program it refuses follows the order of two declarations; which coercion the checker names follows Java's object hashes; two imports of one signature, and a program's own operator at a library operator's exact types, pass the checker and then crash the code generator; and a number literal's floor and ceiling brackets, as `|\7/|`, are refused against the one library.

**W. Walk's check, when it loads a program, of generic methods.**

- What it changes: walk only.

      trait Holds[\S\]
        which[\T extends Shape\](self, x: T): String = "shape"
        which[\U extends Round\](self, x: U): String = "round"
      end
      object H[\S\]() extends Holds[\S\] end
      println(which(H[\ZZ32\](), Circle))

  `Round` extends `Shape` and `Circle` is a `Round`.
- Today, under walk: the run stops when it first makes `H[\ZZ32\]()`, 'at least one pair of parameters must have excluding types', though the pair is valid: one lies inside the other.
- After: it prints `round`, the more specific of the two.
- Its other rows: an object that inherits two such methods with no declaration where they meet loads, where the rules refuse it, as the checker does; three such methods of which a third covers the overlap are refused; and two bounds that have one simple name in two components are read as one. Beside them, five walk test files that assert what the checker rightly refuses are corrected, their checked values kept.

**G. The compiled path's next walls under the one library.**

- What it changes: the code generator.

      xs = <|1, 2, 3|>
      ys = <|1, 2, 3|>
      println(BIG AND [(a, b) <- xs.zip[\ZZ32\](ys)] a = b)

- Today, compiled against the one library: the run dies, 'VerifyError: Bad type on operand stack': a function expression inside the library's generic `generate` holds `self` at the trait's type.
- After: it prints `true`, as walk does.
- Its other rows: a `Vector`'s `copy`, which forwards to a method under a parent's parameter name; a string's `s[2:]`, whose range answers its left end at a narrower type than the trait declares; a failing `assert` with a message, which dies in place of printing its message; and four programs of the gate's compiled pass that fail for causes no row holds, traced and given rows.

**L. The one library's interfaces, the parser and the test harness.**

- What it changes: the one library's interfaces, the parser, and the harness that runs walk's tests.

      n: Maybe[\ZZ32\] = Nothing[\ZZ32\]
      println(n.getDefault(7))

- Today, compiled against the one library: refused, 'No such method Maybe[\ZZ32\].getDefault.' The library's component declares it; its interface does not.
- After: `7`, as walk prints.
- Its other rows: a pure list's subscripts missing from its interface; QuickCheck's generator declared at the wrong return type, so the checker refuses QuickCheck; `where { T widens or coerces U }`, which the specification's own example writes and the grammar never reaches; the word `widens` on a coercion, refused; walk's harness, which cannot assert a refusal of the syntax check; and three ASCII names of operators in the specification's overview, as `NOTEQUIV`, which its own operators appendix does not give and the parser rightly refuses: the overview's lines take the appendix's names, `NEQV`, `NSUBSET` and `NSUBSETEQ`.

### Run 2, rung by rung

**O. The checker's overriding, object expressions and export check.**

- What it changes: the checker only.

      trait Q comprises { R }
        m(): Q
      end
      object R extends Q
        m(): R = R
      end

- Today, compiled: refused, '(Q & {R})->Q ... R->R': the checker reads the trait's receiver as the object itself, so the two declarations have one domain and must have one return type.
- After: it compiles; the object's narrower return type is valid, as walk runs it.
- Its other rows: an `override` that overrides only under a `where` clause's bound; an object expression's members, which no per-type check reads, so an `override` there that overrides nothing passes; and an interface whose trait and an object below it declare one functional method.

**T. The checker's typing of expressions.**

- What it changes: the checker only.

      x: ZZ32 = try four() catch e Exception => five() finally () end

- Today, compiled: refused, 'Right-hand side has type OR((),ZZ32), but declared type is ZZ32.' The checker joins the `finally` clause's type into the `try`'s.
- After: `x` is 4, as under walk; the specification gives a `try` its block's value, and the `finally` clause the type `()`.
- Its other rows: `RR64[3] = [0.0 1.0 3.14]`, refused against the one library; a `typecase` over a variable that does not narrow it, as `typecase v of ZZ32 => v.asString` for `v: Any`, the cause of 17 of the 19 such refusals in the count of the interpreter's tests; a nested tuple pattern under `Any`; `outcome` in an `ensures` clause; and an object's field without a type.

**V. Walk's overrides and imports.**

- What it changes: walk only.

      trait A
        f(self, other: ZZ32): ZZ32 = 1
        f(self, other: String): ZZ32 = 2
      end
      object B extends A
        override f(self, other: Number): ZZ32 = 3
      end
      println(f(B, "s"))

- Today, under walk: the run stops, 'Unification error': the override hides `A`'s declaration at `String`, which it does not override.
- After: `2`, the declaration at `String`, as the compiled path runs it.
- Its other rows: the second of two generic methods that exclude each other is never chosen; a call on a receiver assumed at a trait of two generic methods stops; by your decision on ties, a program's own declarations that an imported one covers are refused, and two imports of one signature load and run one of them by no rule; and a dotted call that writes static arguments to a name with a plain and a generic method, as `Sm[\ZZ32\].distribute[\Lifted[\ZZ32\]\](m)`, stops, where it runs the generic instance, as the team's checker types such a call.

**M. The code generator's object methods, fields and frames.**

- What it changes: the code generator.

      object Pair()
        (first, second): (ZZ32, ZZ32) = pairOnce()
      end

- Today, compiled: it fails when its class loads, 'VerifyError: Bad type on operand stack': each field gets the whole pair.
- After: `first` and `second` each take their element, and `pairOnce` runs once.
- Its other rows: an object's generic functional method beside a plain one, which stops the compile; a nested tuple in a parent's type, which crashes it; a `try` that ignores a call's pair, which fails the JVM's check; a native helper's refusal that names no method; and a name inside a nested pattern of a `typecase` clause, as `s` in `(ZZ32, q: (s: String, ZZ32)) =>`, which the compiled run reads as a top-level variable and dies, 'NoClassDefFoundError', where walk binds it.

### Run 3, rung by rung

**D. A compiled call runs the most specific declaration, whichever component declares it.**

- What it changes: the checker's naming of a call, the code generator's dispatch and its call of an interface's declaration, the export check's cover, and six lines of the one library's interface.

      trait S comprises { U, V } end
      trait T comprises { V, W } end
      trait U extends S excludes W end
      trait V extends { S, T } end
      trait W extends T end
      object Vo extends V end
      (in api Pa)  choose(s: S): String
      (in api Pb)  choose(t: T): String
                   choose(v: V): String
      s: S = Vo
      println(choose(s))

  `Vo` is a `V`, and `V` extends both `S` and `T`. The `comprises` clauses make every value that is both an `S` and a `T` a `V`, so `choose(v: V)` covers the overlap of the other two, and the three declarations are a valid set.
- Today, compiled: it runs `choose(s: S)`, the declaration that the static type names, and never looks at the other component's more specific `choose(v: V)`. Walk runs `choose(v: V)`.
- After: `choose(v: V)` on both paths, as your decision says: a compiled call dispatches over every visible declaration, as walk does.
- Its other rows: a tie that a `comprises` clause covers across two components, whose body today depends on the interfaces' file names; and a call that writes static arguments, as `f[\ZZ32\](n)` beside a plain `f(x: ZZ32)` and a generic `f[\T\](x: T)`, which runs the plain one, though the checker types it at the generic instance.
- By your decision on the export rule (P-182), first: the one library's interface loses its six prints at `Number` and `Boolean`, so a compiled `println` of a number or a boolean prints through `println(Any)`; a compiled call of an interface's declaration that its component meets only by a wider one, as `pick(k)` for `k: ZZ32` with `pick(x: ZZ32)` and `pick(x: Object)` in the interface and `pick(x: Object)` in the component, which dies today, 'NoSuchMethodError', names the interface's wider declaration and prints 1, as walk does; the export check refuses a component whose wider declaration answers a wider type than the interface's narrower one, as `f(x: Object): Object` for an interface's `f(x: ZZ32): ZZ32`, which compiles today though a call typed `ZZ32` can then get a string; and a call that the checker leaves two declarations of another component runs that component's most specific one, as walk does. The repair of the call comes before the dispatch: by reading, the dispatch as first planned would make `println(a)` at `a: Any = 3`, which prints today, die.

**C. The checker's conditional parents.**

- What it changes: the checker only.

      trait P[\E\] extends { G[\ZZ32\] where { E extends Fine } } end
      trait Q[\E\] extends G[\String\] end
      f(x: P[\Yes\]): ZZ32 = 1
      f(x: Q[\Yes\]): ZZ32 = 2

  `Yes` extends `Fine`, so a `P[\Yes\]` is a `G[\ZZ32\]`, and no type can be both a `G[\ZZ32\]` and a `G[\String\]`.
- Today, compiled: refused, 'Invalid overloading of f': this check does not see that `P[\Yes\]` is a `G[\ZZ32\]`.
- After: it compiles, as with the parent written unconditionally.
- Its other rows: an inherited `excludes` clause applied where the conditional parent's clause fails; an object without `value` below a `value trait`, as `object O(x: ZZ32) extends T` for `value trait T`, which compiles and runs today, though the specification requires a value object there and walk refuses it at load: after, the checker refuses it too; and an object that extends a generic trait at an abbreviated array type, as `object O extends Holder[\RR64[3]\]`, refused today, 'Type O excludes Holder but it extends Holder.', where the type written out, `Holder[\Array1[\RR64,0,3\]\]`, compiles and runs against the one library: after, the short form compiles too.

**E. Walk's evaluator and `where` clauses, and the export rule's text.**

- What it changes: walk, and the export section of the specification with its Appendix I entry.

      f[\T\](x: T): ZZ32 where { T extends A } = 1
      object Ob extends B end
      println(f(Ob))

- Today, under walk: it prints 1, though `Ob` is no `A`. The checker refuses the call.
- After: walk refuses it too.
- Its other rows: `a[1]^2!`, a postfix operator after a subscripted element's power, refused though the specification and the compiled path allow it; an array literal inside a typed tuple; an object whose operator parameter names its own operator method; two generic functions whose `where` clauses differ, read as one; and a generic method called outside its bound, which stops with an internal error.
- Beside them, the specification's export rule, as your decision on it asks (P-182): the text states the rule of Victor Luchangco's note beside it, that a component's wider declaration satisfies an interface's narrower one where a wider declaration of the interface covers it, which the team's checker of 2012 builds; marked as a revision, with its Appendix I entry. E writes it because it alone edits Appendix I in this run; the code that the entry describes is D's.

### The merge

- In each run, no two rungs edit one file of the code, the library or the tests.
- In run 1, W edits Appendix I's entry on overloading with static parameters, and K edits Appendix I only where its grep finds a sentence that its change makes false; L revises three lines of the specification's overview. In run 2, O and V edit Appendix I, each at its own lines, and M only if R-724 stays open. In run 3, E alone edits it, at its own clause and in a new entry on the export rule, and revises the export section of the components chapter; D lists the sentences of Appendix I that its fixes make false, and the gather corrects them.

### The measures

- **The checker count and the distance** stay 0 and 0. K, L, O, T, D and C run them, since they change what the two read.
- **microGPT:** no line changes. Its quick checks under walk stay 7 of 7 for both programs, checked at each commit stage. W, V and E change how walk checks and chooses among generic declarations, overrides and `where` clauses; microGPT declares no generic method, no `override` and no `where` clause in its own components (`grep -n -w 'where\|override' explorations/run-c4/src/*.fss explorations/apl/mg/*.fss` prints only two comments of `apl/mg`), and its library calls are unchanged. It does declare generic top-level operators, as `opr ×[\I\]` and `opr SQRT[\I\]`, and generic objects below the library's `Matrix`, `Vector` and `Array3` (`explorations/run-c4/src/FlatArrays.fss:25-135`, `explorations/apl/mg/FlatArrays2.fss:23-128`), which walk's load check reads at each object's first instance; the quick checks at the commit stage are the cover, and rung K's step 5 greps these components for an operator at a library operator's exact parameter types.
- **Rows closed:** run 1 up to 22, run 2 up to 25, run 3 up to 16, if each row stays small. A row that turns out larger is reported and stays open with its text corrected.
- **The record's text:** 27 FACTS entries and two decisions, P-45 and P-182, name a row that the batch closes; seven passages of the workers' skill do (section 6).
- **Values that walk prints change** only where walk departs today: the override's other overloads, the second generic method, the `where` clause at a call (now refused) and the postfix after a subscripted power. Each is pinned by an expected-failure test that the fix promotes.

### What the batch leaves out

Each with one line; section 5 gives each its home.

- **Two numeral rows of the checker** (R-1131 and R-1132): how the checker reads another component's numeral coercion, independent of the order of the compiles, is a design the record does not settle.
- **The code generator's method order** (R-996): it changes bytes, not answers, and no site is traced.
- **The export rule's note for method declarations:** the team's note says that its rule applies to method declarations too; the compiled export check matches a trait's members header for header, and no run shows a wider method meeting an interface's narrower one, so the revision states the rule for top-level functions, where your decision's case lies, and the method sentence waits for a probe (fork E1).
- **An interface's function named as a value** (R-448): the third place where a compiled program names an interface's declaration; the code generator crashes there first today, and the repair there is a change of the class loader's naming of a closure.
- **`override` with static parameters on the compiled path** (R-1106 and R-1230) and **a generic functional method with `self` second** (R-594): no site is located, or the way is a design of the code generator's bridges that no probe measured.
- **`QQ`'s conversion into `RR64`** (R-1152): how a rational rounds into a float, the specification does not say.
- **A shifted matrix's column and row** (R-1161): its fix chooses `shift`'s declared type, a choice the row leaves open.
- **The native-wrapper generator's public methods** (R-368's other half): whether an unmapped public method is skipped or refused when a program binds it is not settled; its message (R-1250) is taken.
- **Two `_` names in one `typecase` pattern** (R-1164): the specification says nothing of `_` there.
- **`LinearCongruential`'s overflow** (R-700): narrowing back into a generic `N` has several ways; the library builds it only where it is right.
- **The triage's small rows that climb batch 37 left:** Fortify (R-66) and the APL base (R-1117), both closed by your decisions; R-357, R-327, R-878, R-384 and R-125, each for the reason that batch gave, which still holds.

### The forks that wait for you

None. Each fork of section 3 builds within a decision on record, a sentence of the specification or the row's own way, and each can be undone.

### Cost and time

The agents run on the regular tiers.

- **Run 1: about 4.2 million tokens written, 5.0 million with the reserve. The range is 3.3 to 5.6 million. About 5 hours 15 minutes, 6 hours with the reserve.** Four rungs with their skeptics about 3.2 million, the fixed roles about 1.0 million. The reserve is 0.8 million and 45 minutes: one ruling on a rung with its repair, and a second gate.
- **Run 2: about 4.5 million, 5.3 million with the reserve. The range is 3.5 to 6.0 million. About 5 hours 30 minutes.** Four rungs about 3.5 million, the fixed roles about 1.0 million.
- **Run 3: about 3.7 million, 4.5 million with the reserve. The range is 2.9 to 5.2 million. About 6 hours, as likely 7.** D about 1.5 million, as the least known and the largest; C about 0.55; E about 0.7; the fixed roles about 0.9.
- **The two rows added at the second check,** R-1258 (M) and R-1259 (C), add about 0.15 million and 18 agent-minutes each, to runs 2 and 3.
- **The amendment for your decision on the export rule** adds to run 3 about 0.8 million and 135 minutes of the table's: to D, R-1098's repair about 0.2 million, the strike, R-1266 and R-1265 about 0.1 million each, so D's expected minutes go from 190 to 280, the most of any rung; to C, R-1260 about 0.15 million and 20 minutes; to E, the export rule's text about 0.1 million and 25 minutes. D's worker alone is then near 4 hours 40 minutes, the run's longest path. D's steps put the strike and the call's repair first, so that if the dispatch costs more than a rung, they land without it (fork D1).
- **Each landing's own work** comes on top, about 1.5 to 6 million a landing by the last reviews (`reviews/batch-37b-review.md`, section 8).
- **The evidence:** climb batch 37's two runs, all small rows: about 75 to 82 thousand tokens and 9.5 to 12 agent-minutes a row, worker with skeptic; fixed roles about 0.97 million (`reviews/batch-37-review.md`, section 7; `reviews/batch-37b-review.md`, section 7). This batch's rows are mostly medium: one worker's main task for part of a rung, with the way known. So a row is priced at about 150 thousand and 18 agent-minutes, twice the small row; the rung stage of a run at about 3 hours 10 minutes, two agents at a time. One doubt, from the check of this record: the table's expected minutes sum to 620 for run 1, which at two agents is a rung stage near 5 hours, so a run is as likely 7 hours as 5; the check-ins below are set for 7.
- **The disk.** The script stops a run under 1.5 GiB a rung plus 4 GiB, so four rungs need 10 GiB and three 8.5 GiB. Free at 11:3x UTC on 2026-12-05: 7.92 GiB (`df -P /home/user`, 8,300,504 blocks of 1,024 bytes available), with the worktrees `/home/user/fortress-skills-1204b` and `/home/user/fortress-transcripts-blinded` on the disk; at the check of this record, 7.51 GiB (7,873,604 blocks); at its second check, 7.24 GiB (7,594,092 blocks). Run 1 needs about 3 GiB freed before its launch, and its base build about 0.2 GiB more.

### Your review list from this record

Nothing waits for your answer. For your sight, the changes that a reader may want to look at once they land:

- **Programs the checker will refuse that compile today:** a tie among a unit's own generic declarations at a type that holds no value (R-1136); two on-demand imports of one signature, and a program's own operator at a library operator's exact types, as `opr XOR(a: Boolean, b: Boolean)` (R-1142, R-1150): each crashes the code generator today, so no such program runs. Each follows your decision on ties and the specification's rule that a component's own and imported declarations are one set.
- **A program the checker will refuse that compiles and runs today:** an object without `value` that extends a `value trait` (R-1259, rung C). The specification requires a value object there, and walk already refuses it at load.
- **Programs walk will refuse that run today:** a call that breaks a generic function's own `where` clause (R-1256); an object that inherits two generic methods with nothing at their meet (R-1139); two imports of one signature (R-1147). The checker refuses each today.
- **A compiled call's dispatch across components** (rung D): a compiled program that imports declarations of one name from two interfaces may run a more specific body than today, the one that walk runs.
- **A call that writes static arguments** (R-744 in rung V, and its compiled sibling in rung D): it runs the instance of the generic declaration that its arguments instantiate, and a plain declaration of the name is left out, on both paths. The coordinator read this from the team's checker of 2009 under your rule that the team's later word in its code decides (P-26), on the owed checks of 2026-12-05; the way not taken, the plain declaration as a candidate beside the instances, is what the compiled run time does today, and a commented-out library call of 2008 meant. FACTS holds the rule as F-433, its reading as the language's rule the coordinator's, which you have not decided. No model line changes either way.
- **A compiled `println` of a number against the one library** (rung D, your decision P-182): the interface's six prints at `Number` and `Boolean` are struck, and a compiled print of a number, a boolean or a program's own number type runs through `println(Any)` and prints what walk prints. Walk is unchanged.
- **A compiled call of an interface's declaration that a wider one covers** (R-1098, rung D): it names the interface's wider declaration, whose header the component holds as its dispatch method, the way that you answered OK; no forwarder is built. The checker's choice and the call's type stay.
- **A program the checker will refuse that compiles today** (R-1266, rung D): a component whose wider declaration answers a wider type than the interface's narrower declaration that it meets, as `f(x: Object): Object` for `f(x: ZZ32): ZZ32`, which compiles today though a call typed `ZZ32` can then get a string. The specification's sentence asks each satisfying declaration's return type to lie below the exported one's; your decision keeps the cover's rule on parameter types and says nothing of return types, and the revised text keeps the sentence's return clause. By item 616's probes no component of the libraries or of the compiled tests is such a component.
- **The specification's export rule** (rung E): the note's rule stated in the text for top-level functions, marked as a revision; its remark that the rule applies to method declarations too is not taken yet (fork E1).
- **An abbreviated array type in an `extends` clause** (R-1260, rung C): `object O extends Holder[\RR64[3]\]` compiles against the one library, as the type written out does.
- **Three names in the specification's overview** (R-1120, rung L): `NOTEQUIV`, `NOTSUBSET` and `NOTSUBSETEQ` become `NEQV`, `NSUBSET` and `NSUBSETEQ`, the operators appendix's, to which the overview itself defers; marked as a revision.

## 3. The forks, with their defaults

**Consequential** means what the `coordinator` skill's `SKILL.md`, "The curator's role and decisions", gives: it reverses, bends or reads anew a decision on record; it touches microGPT's lines, speed or readability; it chooses among ways that the record does not settle, where the three principles split or are silent; or it cannot be undone.

### The consequential fork

None, by the planner's reading. What the record settles, and so is no fork:

- **That these defects are fixed now:** P-180 ("a defect is fixed, not only recorded in the gap ledger or taught in a skill as a workaround"; "Each rung fixes the open ledger rows that cite the files that it edits and need no decision").
- **The ties:** P-181 ("A call with no statically most applicable declaration is a static error, 'Ambiguous call', also at a type that holds no value, and among a unit's own declarations as through an api"; "A compiled call dispatches over every visible declaration of the name that its arguments can reach, whichever component declares it, as walk does"), with the tie-rule review's ways for its five cases (`reviews/tie-rule-2026-11-24.md`, section 2, "(9) The decisions"): case A, the static error (R-1136); case B, the dispatch over the set (R-1141, R-1143); case C, a tie among coercions decided by a rule, the cover, or refused as 'Ambiguous coercion' (R-1144); case D, two imports of one signature refused by the No Duplicates Rule (R-1142, R-1147); case E, the error reported follows the decided declaration (R-1145).
- **The export rule and R-1098's repair:** P-182 ("The six declarations at `Number` and `Boolean` are struck"; the export check keeps the 2012 cover, "a component's wider declaration satisfies an api's narrower ones"; the way to repair R-1098 is that "the call names the api's wider declaration, whose header the component holds as its dispatch method over its own declarations", "no forwarder method is built; and the specification's text states the note's rule"), with the dispatch-way note's design of the call (`reviews/export-rule-616-dispatch-way-2026-12-07.md`, section 3.1) and its two rows: R-1265, a caller's overload method that bypasses another component's dispatch method, which P-182's way and P-181 settle, and R-1266, the cover's return type, which the export sentence's return clause settles (`Specification/basic/components/source-code.tex:356-361`: "each of whose return types is a subtype of the return type of the exported declaration"), a clause that the note does not touch.
- **A component's own declaration beside the library's at one signature** (R-1150): `Specification/basic/components/source-code.tex:257-259`, the declarations that a component declares or imports satisfy the overloading rules, and the No Duplicates Rule (`advanced/overloading.tex`, "Principles of Overloading"). Walk's departure stays R-237's, which no rung of this batch takes.
- **Each row's answer:** its row and the source the row cites: the specification for R-1156 (`try.tex`: the finally block's type "must be ()"), R-1162 (`functions.tex:519-522`, `outcome` bound to the return value), R-1128 (`typecase.tex`, the identifier bound at the clause's type), R-837 (`objects.tex`, "A field declaration in an object declaration is syntactically identical to a variable declaration"), R-1163 (`juxtameaning.tex:150-151`, by P-26 as for R-1006), R-1254 and R-1255 (`conversions-coercions.tex`, "Coercion Declarations"), R-1240 and R-1252 (`trait-parameters.tex`, "Where Clauses": the type "extends the entry's type exactly where the constraints hold"), R-1256 and R-1248 (`trait-parameters.tex`, "Where Clauses"; P-151); R-744 and its compiled sibling, the generic instance by P-26 over the type group's checker, which types a call that writes static arguments only against the declarations that they instantiate (`Functionals.scala:1741-1746`, `:1894-1919`), the coordinator's reading on the owed checks (`process-engineering/owed-checks-35b-2026-12-05.md`, section 2), which F-433 states and the curator has not decided; R-1120, the operators appendix's names, by the specification's own cross-references and P-26 (the same, section 3); P-45 for R-780, R-1133 and R-1134; the Meet Rule for R-1139 and R-1146; P-46 for R-579; P-173 for R-1151's agreeing cases; for R-1258, the checker's own typing of the clause, which binds the nested name, and walk's binding (F-417), since the program that the checker accepts dies at run time; `traits.tex`, "Value Traits", for R-1259 ("all objects extending that trait are required to be value objects"); `aggregate.tex`, "Array Expressions", for R-1260, the abbreviated array type as the trait that it abbreviates, which the checker's normalizer writes out (`compiler/typechecker/TypeNormalizer.java`, `forArrayTypeOnly`) and the type written out compiles; the library's api rule for R-1159, R-1167 and R-1168, as the component declares; an expected-failure test, which asserts the specification's answer, for each row that has one (section 4).
- **What stays the curator's:** R-1152. R-1098 left his list with P-182. R-744 and R-1120 left his list on the owed checks of 2026-12-05, each a default that informs him (section 2, "Your review list").

No rung edits a line of `explorations/run-c4/src/` or `explorations/apl/mg/`.

### Forks the batch takes

Each fork below builds within a decision on record or chooses where the record leaves an implementation open, and each can be undone.

1. **X1. One record, three runs.** Run 1 is K, W, G and L; run 2 is O, T, V and M on run 1's landed tree; run 3 is D, C and E on run 2's. **Default: so.** The reasons: the disk floor holds four rungs a run; the code generator's rungs G, M and D all edit `compiler/codegen/CodeGen.java`, the checker's K and T edit `scala_src/typechecker/impls/Functionals.scala`, and K, O and C edit `scala_src/typechecker/OverloadingChecker.scala`; walk's W, V and E edit `interpreter/evaluator/values/OverloadedFunction.java`, `Constructor.java` or the generic functions' classes. Run 1 takes the list's first items in their order. Ways not taken: two runs of larger rungs, which would put two code-generator rungs on `CodeGen.java` in one run; a fourth run, whose fixed roles cost a fourth landing. At the amendment for P-182, R-1098's repair joins D, which grows past the other rungs: as a rung of its own in run 3 it would edit `CodeGen.java`'s naming of a call and `OverloadSet.java`'s arms beside D's dispatch, which names its own arms through the same repair; in a fourth run after D, it would leave D's dispatch, landed without it, killing calls that print today (section 4, D, "The mission").
2. **X2. What the batch takes.** The list for the batch after, P-181's fixes and the small rows left, less the rows of section 5, "Left out, each with its home", with R-744, R-1120 and R-1257, and R-1258 and R-1259, filed after the plan; and, at the amendment for P-182, R-1098 with the two rows of its dispatch-way note, R-1265 and R-1266, and R-1260, offered to the record: 63 rows. **Default: so.** Two rows join a rung as one mechanism with a listed row, each run once after the listed row's fix and closed only if its test then passes: R-1097 with R-1108 and R-570 (rung O), R-760 with R-1126 (rung V), R-1265 with R-1141 (rung D), fixed in its own site only if its test still fails after R-1141's dispatch; and two as a check after a sibling's fix: R-643 after R-1138 and R-1140 with its new test (rung G).
3. **X3. One row at a time.** Each rung takes its rows in its section's order, each with its test first and its own commit. A row that turns out not to be small, because its fix reaches past the function its section names or its test cannot be written as the section gives it, is reported: its row stays open, with its whole new line in `record.md`, and the rung goes on to its next row. **Default: so.** The skeptic checks each row's commit as its own fix. For P-180's sentence "Each rung fixes the open ledger rows that cite the files that it edits and need no decision, or says in its report why a row stays", each rung lists the open rows that cite the files it edits (`ledger.py find --cites FILE`) and says in its report why each stays; it fixes no row beyond its section's. A row that the worker does not reach is reported as not started and stays open; no row is fixed without its test to save time.
4. **K1. The checker's ties under P-181.** A tie among a unit's own declarations that the overloading check accepts is 'Ambiguous call', as through an api; the branch that keeps the first by place for it goes, and the branches for P-60's tie, for a tie among arrows that no declaration gives and for duplicates stay. The error reported follows the declaration that the rules decide, and where the pair breaks a rule, that rule's refusal in both orders. Of a value's applicable coercions into one type, the one that the rules make most specific, or that covers the others by P-60, is named; otherwise 'Ambiguous coercion'. The No Duplicates Rule reads a name's declarations from every import, on demand and by name, and from the library's implicit import. A numeral at a functional method of the self-typed `Integral` runs the declaration that its default type reaches, by P-46. **Default: so.**
5. **W1. Walk's load check reads generic methods on their declared domains.** A pair of generic functional methods of a generic trait is read on its declared domains when the trait or object is loaded, not at an instance; the Meet Rule's readers read generic dotted methods as they read generic functions, and refuse an inherited set with nothing at its meet, as the checker does; a bound's key writes each name with its api, and each key's symbolic instance reads the bound in the environment that declares it. The five routed test files are respelled to what the specification allows, each keeping the value it checks. **Default: so.**
6. **G1. The compiled walls.** A closure made in a generic method holds `self` at the declaring object's type, or calls through the interface, whichever the code generator already writes for a method call on `self`; a narrowing bridge's target descriptor reads the trait's own static parameters; a method whose answer narrows the inherited one's gets a bridge at the inherited descriptor, as the narrowing bridges do. **Default: so.**
7. **L1. The apis and the front end.** Each api states the declaration that its component declares, at the component's header; the grammar tries `widens or coerces` before `widens`; the syntax check lets a coercion take the modifier `widens`; walk's harness counts a refusal of the syntax check as a refusal at load; the overview's three entries give the operators appendix's names, in the revision form (P-96). **Default: so.**
8. **O1. The overriding and export checks.** An object's redeclaration of a trait's dotted method is checked against it with each receiver read as the type that declares it, as a getter's already is; the overloading table reads an inherited declaration under its conditional extension's bound; each object expression is checked as a provider, as a named object is; the export check matches a trait's functional method where an object below it declares one of the same name. **Default: so.**
9. **T1. The typing of expressions.** A `try`'s type joins its block's and its `catch` clauses' types, and its `finally` clause is checked at `()`; a numerals' array literal joins its numerals to their default type, P-173's reading where nothing fixes an element's type, and the cases where that default is not the declared element type, a `QQ` array of radix-point numerals and integer numerals at a float or `QQ` element type, as `RR64[3] = [0 1 3]`, which walk binds by conversion, stay R-1151's, rewritten; a `typecase` over an identifier with no binding narrows it in each clause to its meet with the clause's type; a nested tuple pattern under `Any` is reachable; `outcome` is bound in an `ensures` clause at the declared return type; an object's field without a type takes its initializer's, as a local binding does. **Default: so.**
10. **V1. Walk's overrides and imports.** An object's `override` hides only the declarations that it overrides; the two excluding generic functional methods are both reachable; a generic method's parameter types are read with its own static parameters in scope; a unit's overload set at load holds its imported declarations of the name, and two imports of one signature are refused at load, by the No Duplicates Rule; a dotted call that writes static arguments runs the instances of the generic methods whose static parameters take them, and a plain method of the name is left out, as walk's top-level call already does. **Default: so.**
11. **M1. The code generator's five,** each the way its row gives: a functional method with static parameters in an object's overload set is converted as its own kind, not cast to a dotted method; a field's tuple binding to an expression that is no tuple evaluates it once and gives each field its element; a nested tuple or arrow static argument recurses as a top-level one; the `try`'s frames agree at the `catch`'s join; the wrapper generator's message names the method; each name inside a nested tuple pattern of a `typecase` clause is bound to its element, as the pattern's top-level names are. **Default: so.** If R-724 stays open, the rung adds its clause to Appendix I's entry "Overloading with static parameters", the judge-review.1 item of climb batch 36.
12. **D1. A compiled call's dispatch across components, and its call of an api declaration that the api's cover drops.** The one library's api loses its six prints at `Number` and `Boolean`, and nothing else of the library changes (P-182). A call whose chosen declaration is an api declaration that the api's cover drops names instead the api's uncovered declaration above it, at that declaration's descriptor, its result cast to the call's type where the two differ, as the dispatch-way note's section 3.1 designs it; the cover is read from one helper that the export check and the code generator both call; the direct call, the arms of a caller's overload method and the dispatch's arms name through it; no forwarder method is built (P-182). The cover drops a declaration only where the covering one's return type is a subtype of its own, as the export sentence's return clause asks. An arm of a caller's overload method for another component's member names that member's plain method, the component's dispatch method, not its renamed body. The call dispatches over the declarations of the name that its argument types can reach, the unit's own and every import's, by a dispatch method at the call over that set, as the tie-rule review's way 2a gives; the checker still names the call's type as today; a call that writes static arguments dispatches only over the declarations that they instantiate, as the checker types it. **Default: so.** The strike and the call's repair come first and land on their own. If the dispatch costs more than the rung, the worker reports with its measure and the dispatch's rows stay open with their new lines. Way not taken: R-1098's repair as a rung of its own (fork X1).
13. **C1. Conditional parents and a value trait's extenders.** Each reader of a type's parents and of its `excludes` clauses reads a conditional parent only at the instances where its clause's constraints hold, as the subtype relation does. A declared type without the modifier `value` that extends a value trait is refused in the checker's check of the type's `extends` entries, in walk's words, as the specification's section "Value Traits" asks of subtraits and objects and as walk refuses at load. An abbreviated array type in an `extends` entry is read as the trait that it abbreviates, as the checker's normalizer writes it out elsewhere. **Default: so.**
14. **E1. Walk's evaluator and `where` clauses,** each the way its row gives: the refusal of a postfix operator after an exponentiation in a math primary goes, as R-1006's did in an operator expression; an array literal in a tuple at an array element type is built at that type; an object whose `opr` parameter names its own operator method is instantiated; a generic function's key and symbolic instance read its `where` clause; a call checks the function's own `where` clause; a generic method of an object outside its bound gets the trait's type error. The export section states the team's note's rule in its text, for top-level functions: an exported function declaration is also satisfied by a declaration, or a set of declarations, whose parameter type is a supertype of the exported declaration's, where the api declares a function of the name whose parameter type is a supertype of theirs, each of their return types a subtype of the exported declaration's, as the sentence before it asks; in the revision form (P-96), the team's note kept as written. Its remark that the rule also applies to method declarations is not taken into the method sentence, which stands: the compiled check matches a trait's members header for header, and no run shows what either path does with a wider method. **Default: so.** Way not taken: the rule stated for method declarations too, whose departures no row holds.

## 4. The rungs

Each rung's section is its worker's brief. The briefing keys of section 1 give the decisions, rows and code that the rung rests on. A line citation of run 1's sections is of `main` at `0920e46a3b`, the planner's base, whose original tree is climb batch 37b's landing but for the five commits that the header names. A line citation of run 2's and run 3's sections is of the same commit, read again on the landed tree before each run (section 6, "Before the launch"); where a section cites a file that an earlier run edited, find its place by its member and its words. The record's forks are section 3's. The skill is cited by its sections.

Every rung works its rows in its section's order, one at a time (fork X3): for each row, its test first, seen failing on the base through the harness with the expected failure echoed (`tests-writing.md`, "The order"), then its fix, its test passing, and its own commit. A row that turns out not to be small is reported, not widened. Each promoted expected-failure test keeps its files, renamed without `XXX` and its keys rewritten to the behaviour after the fix (`tests-writing.md`, "Promoting an `XXX` test"). A walk test that asserts a refusal with a `load_` key passes only where the refusal comes at load: the program's call goes in a top-level variable's initializer, which the harness counts as load, not in `run()`. A compiled test that asserts a refusal, with a key on the compile's or the typecheck's errors as `compile_err_contains`, has an `XXX`-named `.test` file, also where the refusal is the fix: a plain-named compile test is red whenever the compile reports errors (F-383). Its program may keep a plain name, as `compiler_tests/XXXGenericTieImportedAmbiguous.test` drives `GenericTieImportedAmbiguous`. On the base, where the program compiles, the harness reports 'Saw wrong failure', red; after the fix, 'Saw expected failure'.

### K. The checker under P-181: a tie among a unit's own declarations, the error it reports, a tie among coercions, two imports of one signature, a program's own operator beside the library's, and a numeral's brackets (R-1136, R-1145, R-1144, R-1142, R-1150 and R-579)

**The mission.** Six defects of the compiled checker where the order of declarations, or a hash, decides a call or the error reported, against P-181: "The order of declarations never decides a call: a rule of the language decides it, or the call is a static error." Four are the tie-rule review's cases A, C, D and E (`reviews/tie-rule-2026-11-24.md`, section 2, "(9) The decisions"); R-1150 is case D's sibling against the library's implicit import; R-579 is the numeral half that climb batch 37b's rung N left. The sites are `scala_src/typechecker/impls/Functionals.scala` (the call's resolution), `scala_src/typechecker/CoercionOracle.scala` (the coercion named) and `scala_src/typechecker/OverloadingChecker.scala` (`checkOverloading`, the sets that the No Duplicates Rule reads). You fix them one at a time.

**The decisions this rung builds.** P-181; P-180; P-46 for R-579; P-148 for the checker's timing. Section 3's forks X3 and K1.

**What you build, in order.**
1. **R-1136, a tie among the unit's own declarations.** The test: `compiler_tests/GenericTieInUnitFirstByPlace` (`.fss`, `.test`) pins today's first by place, a link and a run of twelve such ties. Make it the error's test in its place: rename the program `GenericTieInUnitAmbiguous.fss` and its `.test` `XXXGenericTieInUnitAmbiguous.test` with `git mv` (a refusal's `.test` is `XXX`-named, above), keep one or two of its pairs and their `g`s, write `tests=GenericTieInUnitAmbiguous`, `compile` and `compile_err_contains=Ambiguous call to function f1`, and see it red on the base, 'Saw wrong failure': it compiles. Run `compiler_tests/XXXGenericTieImportedAmbiguous.test`, the api form, which the base already refuses, before and after: it stays as it is. The fix (fork K1): in `Functionals.scala`, the `head` of a call's resolution (`:1197-1222`) keeps `sorted.headOption` for `top.forall(ofThisUnit)` (`:1212-1213`); take that clause out, so such a tie reaches the static error below it (`:1216-1218`). Keep the clauses for P-60's tie (`tieType`), for a candidate with no declaration and for `duplicates(distinct)`. The comment above `ofThisUnit` (`:1185-1190`) says the overloading check's refusal is reported for a set that breaks its rules; run the compiled tests whose keys pin an overloading refusal (`grep -l 'Invalid overloading' ProjectFortress/compiler_tests/*.test`) and report each whose message changed, with its before and after.
2. **R-1145, the error reported.** The test first: a compiled test with two components, `compiler_tests/TieErrorOrderA` and `TieErrorOrderB`, the programs `DecA.fss` and `DecB.fss` of `explorations/compile-ladder/climb-batch-36/probes/tie-rule/` (`f[\T\](x: T): T` beside `f[\U\](x: Box[\U\]): U`, in the two orders), each driven by an `XXX`-named `.test` file, `XXXTieErrorOrderA.test` and `XXXTieErrorOrderB.test`, with the same `compile_err_contains`. The pair breaks the Return Type Rule (the more specific `f[\U\]`'s `U` is no subtype of `Box[\U\]`), so the key is that rule's message, which `DecB` reports today; `DecA` reports 'Right-hand side has type ZZ32' today, the failure seen first. The fix (fork K1): `callType` (`Functionals.scala:1019-1022`) takes `top.headOption`, the first by place, for the context check; take the declaration that the rules decide, as `decided` (`:1181-1184`) does. If `DecA`'s missing Return Type Rule error comes from the overloading check, not from `callType`, the cause is in `checkOverloading`'s pair loop (`OverloadingChecker.scala:490-`): fix it there if it is the order of the pair, else report the row as not small.
3. **R-1144, a tie among coercions.** The test first: a compiled test, `compiler_tests/CoercionTieAmbiguous.fss` with `XXXCoercionTieAmbiguous.test`, with an `object K` that declares `coerce(s: S)` and `coerce(t: T)`, a trait `M extends { S, T }` that nothing covers, and `m: M = Mo; show(m)` for `show(k: K)`: `compile_err_contains=Ambiguous coercion`. Seen red on the base, 'Saw wrong failure': it compiles, naming one coercion by the JVM's hashes. Beside it, `CoCovA.fss` of the same probe folder, where `M comprises { V }` and `K` also declares `coerce(v: V)`, as a plain compiled run test that prints `coercion from V`. If the base already refuses the first program, say so; the row's claim is then the method that the cover names, shown by `javap -c` of `CoCovA`'s `run` before and after, and the row closes with `--test none` and that note. The fix (fork K1): `checkCoercionTrait` (`CoercionOracle.scala:338-417`) takes `candidates.head` of a linear extension of a hash set of `Coercion`s (`:381-384`); take the candidate that every other is less specific than, or the one that covers the tie by P-60, else refuse 'Ambiguous coercion' with the message that `Functionals.scala:1338` gives a call.
4. **R-1142, two on-demand imports of one signature.** The test first: a compiled test, `compiler_tests/OnDemandImportsDuplicate` with `XXXOnDemandImportsDuplicate.test`, with two apis that each declare `pick(x: ZZ32): String` and their components (the probe's `DupApiA` and `DupApiZ`, renamed for the folder), and a component that imports both `{...}` and calls `pick(3)`: `compile_err_contains=There are multiple declarations of pick`. Seen red on the base, the key unmet: 'Likely bug in static analysis, apparently malformed overload set not rejected'. The fix (fork K1): `checkOverloading` (`OverloadingChecker.scala:276-429`) checks a name that the unit declares with its imports (`:286-339`) and a name imported by name (`:341-371`), but no name imported only on demand; add that set, every on-demand import's declarations of the name, checked by `checkFunctionOverloading` as the others are.
5. **R-1150, a component's own declaration at a library operator's types.** The test first: a compiled test, `compiler_tests/OwnOperatorAtLibraryTypes` with `XXXOwnOperatorAtLibraryTypes.test`, a component that declares `opr XOR(a: Boolean, b: Boolean): Boolean = false` and prints `true XOR true` through a variable: `compile_err_contains=There are multiple declarations of XOR`. Seen red on the base, the key unmet: 'malformed overload set not rejected'. The fix (fork K1): the same sets read the library's declarations of the name, which every component imports implicitly (F-429); `checkOverloading` reads only `ast.getImports` (`:281-283`), and the implicit import is the disambiguator's (`compiler/disambiguator/TopLevelEnv.java:967-975`: `FortressBuiltin` always, `FortressLibrary` unless something of it is imported explicitly); add the default library's declarations of a name that the unit declares to its set, by the same rule. Then grep the compiled and walk tests, the demos and microGPT's components (`explorations/run-c4/src/*.fss`, `explorations/apl/mg/*.fss`, which declare generic operators such as `opr SQRT[\I\]` and the multiplication sign's `opr` at `[\I\]` on their own array objects) for a component's own top-level declaration at a library operator's exact parameter types, and report each that the checker now refuses: no gated test's verdict may change silently, and microGPT compiled must not meet a new refusal.
6. **R-579, a numeral's brackets, `truncate` and `even`.** The test: promote `one_library_tests/XXXOneLibraryIntegralNumeral` (`.fss`, `.test`) to `OneLibraryIntegralNumeral`, a compile that passes, with a run where the program links. The fix (fork K1): the call's resolution with numerals (`numeralTie`, `Functionals.scala:1131-`) finds the brackets ambiguous between `QQ`'s and `RR32`'s coercions, 'Ambiguous coercion in call to operator |\_/|: ... QQ->ZZ; RR32->ZZ64.', and `even` not applicable, though the numeral's default `ZZ32` reaches `Integral`'s declarations, which by P-46 run; make the numeral's default reach the inherited declarations of the self-typed `Integral`. If the cure lies outside the call's resolution with numerals, report the row as not small, with what you found.
7. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, on your final code (`tests-running.md`, "When to run a whole suite").
8. **The stages** once on your final tree, and the checker's timing before and after (P-148; `compiler.md`, "The checker's time").

**The stages.** Both, once.

**Rows.** The gather closes each fixed row through `ledger.py close` with its commit and test: 1136, 1145, 1144, 1142, 1150 and 579.

**Specification.** `grep -rn '~1136\|~1145\|~1144\|~1142\|~1150\|~579\b' Specification --include=*.tex` prints nothing on the base. Grep Appendix I for the order of places and the first declaration (`grep -n -i 'first by place\|order of their places\|identity hash' Specification/appendices/changes.tex`; on the base it prints `:4575`, a past state that stays true); list any sentence that your change makes false, or none.

**For the landing.** FACTS entries that name your rows or teach a way around one: F-408 (R-1136, R-1145; "takes them in the order of their places"), F-429 (the sets that an import adds to). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `scala_src/typechecker/impls/Functionals.scala` (`head` in the call's resolution, `callType`, `numeralTie`); `scala_src/typechecker/CoercionOracle.scala` (`checkCoercionTrait`); `scala_src/typechecker/OverloadingChecker.scala` (`checkOverloading` only); the place where the library's implicit import enters the checker, if it is another file; your tests and the test renamed. Not: the code generator, rung G's; `OverloadingChecker.scala`'s per-provider loop and `checkOverridingReturnType`, rung O's in run 2; walk; the library; microGPT.

**Reserved points.** A model line: none. A line of the library or of a team test that the checker now refuses (the distance rising). A team test's pinned message changed.

**Overlaps by file.** W: `Specification/appendices/changes.tex`, only if your grep finds a sentence to change; W keeps to `:3158-3167` and `:6590`.

### W. Walk's load check of generic methods: two nested generic functional methods, an inherited pair with no meet, a pair covered by a third, two bounds of one simple name, and five test files (R-780, R-1139, R-1133 and R-1134)

**The mission.** Four defects of walk's check at load of generic methods, the second item of the list for the batch after since climb batch 36 (`reviews/batch-36-review.md`, Part 5: "Walk's load check of generic methods, one rung"). Since climb batch 36's rung G, walk keys an object's generic dotted methods by their static parameters' kinds and bounds and holds each at its symbolic instance (F-405); the load check's readers do not yet read them on their declared domains as the rules ask (P-45). The sites are `interpreter/evaluator/values/OverloadedFunction.java` (`methodPairValid`, the Meet Rule's readers) and `Constructor.java` (the object's overloaded methods and their keys). Beside them, five walk test files that assert what the specification and the checker refuse, routed to this rung by two reviews. You fix the rows one at a time.

**The decisions this rung builds.** P-45; P-180; the Meet Rule (`Specification/advanced/overloading.tex`, "Meet Rule"). Section 3's forks X3 and W1.

**What you build, in order.**
1. **R-780, two nested generic functional methods of a generic trait.** The test: promote `tests/XXXGenericTraitFunctionalMethodsNestedWalk.fss` to `GenericTraitFunctionalMethodsNestedWalk.fss`. The fix (fork W1): the object's overloaded method holds both symbolic instances (`Constructor.java:388`, `new OverloadedMethod`); the parameter check at the object's first instance refuses the pair, 'at least one pair of parameters must have excluding types', since it compares them at that instance, not on their declared domains. Read the pair on its declared domains at load, as `methodPairValid` does for generic dotted methods once step 3 lands, and as the top-level reader does for generic functions (F-26).
2. **R-1139, an inherited set with nothing at its meet.** The test: promote `tests/XXXGenericMethodBoundsInheritedNoMeetWalk.fss` with its `.test` (`load_exception_contains=Invalid overloading of tb`) to `GenericMethodBoundsInheritedNoMeetWalk`. If walk's refusal after your fix is in another words, keep the key to the part that names the method and the rule, and say so. The fix (fork W1): the Meet Rule for dotted methods asks for a declaration at the meet of `(Ta, U extends Number)` and `(Tb, U extends ZZ32)` (`Specification/advanced/overloading.tex:411-430`); walk's readers `genericMeetCovered` (`OverloadedFunction.java:1457-`) and `domainsExcludeTogether` (`:1203-`) read `FGenericFunction` only. Read generic methods there, and refuse the set at load.
3. **R-1133, generic dotted methods covered by a third.** The test: promote `tests/XXXGenericMethodBoundsMeetWalk.fss` to `GenericMethodBoundsMeetWalk.fss`. The fix (fork W1): `methodPairValid` (`OverloadedFunction.java:1126-1149`) reads two symbolic instances only where one declared domain lies inside the other; with step 2's readers, a third declaration that holds the overlap makes the pair valid, as for the same three top-level functions.
4. **R-1134, two bounds of one simple name.** The test: promote `tests/XXXGenericMethodBoundSameNameWalk.fss` to `GenericMethodBoundSameNameWalk.fss`. The fix (fork W1): `Constructor.genericKey` (`Constructor.java:906-925`) and its `BoundWriter` (`:933-`) write a bound's names without their apis; write each with its api, and make each key's symbolic instantiation read the bound in the environment that declares it (the instantiation is made in the object's environment, `:204-216`), so the trait's `Foo` stays the api's.
5. **The routed test files**, each a test edit with no fix, seen passing through the harness after the edit, each keeping the value it checks (`tests-writing.md`, "Names, comments, citations"):
   - `tests/NativeHelperFamilyUnsignedWalk.fss:7` and `tests/NativeHelperFamilyZZ32Walk.fss:7` write `f()`, of type `NN32` or `ZZ32`, as a block's non-last expression, which `Specification/basic/expressions/blocks.tex:49-50` and the checker refuse: write `ignore(f())` (climb batch 36b's review-routed.1).
   - `tests/FlatTowerRungF.fss:6` calls `v.asString` on `v: Any`, where `Any` declares no `asString`: take `v` at the types the test passes, or use the library's string conversion (the same).
   - `tests/ExclusionRemainderRungH.fss:102` asserts `relational[\ZZ32\](g.p)` on a `Generator2[\ZZ32\]`, which has no getter `p`: drop the assertion or respell it to what the test means, and say which (climb batch 37b's review-routed.1).
   - `tests/NativeHelperFloatMixedWalk.fss:54-57` pass a string literal, a `String`, to `flatConcat`, declared on `FlatString`: pass a value of static type `FlatString`, or test the helper through `||` (climb batch 37b's review-routed.2).
6. **Walk's suite once,** `ant testSystem`, on your final code.

**The stages.** None. List your files (`STAGE_BLIND`).

**Rows.** The gather closes each fixed row through `ledger.py close`: 780, 1139, 1133 and 1134.

**Specification.** `grep -rn '~780\|~1139\|~1133\|~1134' Specification --include=*.tex` prints four places on the base, all in Appendix I: `Specification/appendices/changes.tex:3158-3162` (R-780, "it refuses the pair that a trait with static parameters declares when an object that extends the trait is first made"), `:3163-3165` (R-1133), `:3165-3167` (R-1134), all in the entry "Overloading with static parameters", and `:6590` ("departs on two generic functional methods of one type (rows~779 and~780)"). Take out each clause that your fix makes false, keeping each sentence's other clauses whole, R-779's among them, and list it before and after. The entry also owes R-724's clause (climb batch 36's judge-review.1); rung M of run 2 fixes R-724 and adds the clause only if the row stays open, so you add none.

**For the landing.** FACTS entries that name your rows: F-405 (R-780, R-1139, R-1133, R-1134), F-26 (R-780, R-1134), F-257 and F-174 (R-780); and the decision P-45, whose list of where walk still judges a pair against the rules names R-780. Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS or POSITIONS entry. The workers' skill teaches R-780's departure in `interpreter.md`, "What walk checks", its first departure bullet ("At load, it does not check two functional methods of a generic trait or object on their declared domains"): name it in `record.md` for the landing.

**Files.** `interpreter/evaluator/values/OverloadedFunction.java` (`methodPairValid`, `genericMeetCovered`, `domainsExcludeTogether`); `interpreter/evaluator/values/Constructor.java` (the object's overloaded methods, `genericKey`, `BoundWriter`); `interpreter/evaluator/values/GenericMethod.java` if the symbolic instance's environment is read there; the clauses of `changes.tex` named; your tests and the five test files named. Not: `Constructor.java`'s override handling (`overridden`, R-1109), V's in run 2; `OverloadedFunction.java`'s check of imported declarations (R-1146), V's; the checker; the library; microGPT.

**Reserved points.** A model line: none. A program of walk's suite that changes its verdict, besides your tests. A demo that no longer reaches its end.

**Overlaps by file.** K: `Specification/appendices/changes.tex`, if K's grep finds a sentence to change; you keep to `:3158-3167` and `:6590`.

### G. The compiled one library's walls: a closure's self through a trait, a narrowing bridge's parameter name, a getter's narrower answer, and the failing assert's message (R-1137, R-1138, R-1149, R-1140 and R-643)

**The mission.** The compiled one library's next walls, the fourth item of the list for the batch after since climb batch 36 (`reviews/batch-36-review.md`, Part 5), each a program that the checker accepts and that the JVM then refuses at load or at a call. They stand between a compiled program and the one library's own code: a reduction over a zip of two lists, a `Vector`'s `copy`, a string's `s[2:]`, a failing `assert`. The sites are the code generator's bridges and function expressions in `compiler/codegen/CodeGen.java`. Beside them, four programs of the gate's step 7 that fail under the one library for causes no row holds: you trace each and give it a row. You fix the rows one at a time, with the JVM's verifier on, as `bin/fortress run` leaves it.

**The decisions this rung builds.** P-180; P-37: the prelude gains nothing. Section 3's forks X3 and G1.

**What you build, in order.**
1. **R-1138, a narrowing bridge's target.** The tests: promote `compiler_tests/XXXNarrowingBridgeTargetParameterName` with `NarrowingBridgeTargetParameterNameLink.test` to `NarrowingBridgeTargetParameterName`, a link and a run with `run_out_contains=PASS`. The fix (fork G1): `generateForwardingFor` (`compiler/codegen/CodeGen.java:815-921`), with `narrowing` true, computes the target's descriptor where a parent's binding of a static parameter of the same name replaces the trait's own (`Vc` narrows `tab` to `Vc[\T\]` and forwards to `Vc[\Ar[\ZZ32\]\]`); substitute the trait's own static parameters. Then run R-643's pair, `compiler_tests/XXXInheritedGenericMethodCalledByName.test` with `InheritedGenericMethodCalledByNameLink.test`, once: if it passes, promote it and close R-643 (fork X2); else leave it as it is and say what it prints.
2. **R-1137, a closure's `self` through a trait.** The tests: promote `compiler_tests/XXXGenericMethodClosureSelfThroughTrait` with `GenericMethodClosureSelfThroughTraitLink.test`, and `one_library_tests/XXXOneLibraryRunConditionalReduction.test` beside `OneLibraryConditionalReduction.test` (a `compile` test of the plain-named component, so the promotion renames the run file and rewrites its keys), each to a plain run that asserts its values and prints `PASS`. The fix (fork G1): the closure's class takes `self`'s type as its last static parameter, and the instance made at `p.gen[\ZZ32\](...)` for `p: Gen[\ZZ32\]` gives it the trait's type, while its body calls the object's method by `invokevirtual`; where a function expression's class is made (`forFnExpr`, `CodeGen.java:4026-4092`, and the closure's instantiation), give `self` the declaring object's type, or call through the interface.
3. **R-1149, a getter's narrower answer.** The test: promote `one_library_tests/XXXOneLibraryRunOpenRangeSubscript.test` with its pair to a plain run. The fix (fork G1): `LeftScalarRange` declares `getter left(): Just[\ZZ32\]` (`Library/RangeInternals.fss:682`) where `Range` declares `abstract getter left(): Maybe[\I\]` (`Library/FortressLibrary.fsi:2337`; the row's `:2328` is a comment block), and the class answers `left()` at `Just` only; write the method at the inherited descriptor too, as a narrowing bridge, where a class's method narrows an inherited declaration's return type. Not traced: if the cure is not a bridge of the code generator, report the row as not small. Edit no file of the library.
4. **R-1140, the failing `assert`'s message.** The row has no test. The test first: a one-library run pair, `one_library_tests/XXXOneLibraryRunAssertMessage.test` with `OneLibraryRunAssertMessageLink.test`, whose program prints `REACHED`, then calls `assert(x, y, "message")` with two unequal values inside a `try` that catches the library's failure and prints `PASS`; the `XXX` file checks `run_out_contains=REACHED`, which shows today's 'AbstractMethodError ... PrimImmutableArray ... map'. If the fixes above let it pass, promote it and close R-1140; else trace it as far as its first wrong class, and give R-1140 its whole new line with the test as its reproducer.
5. **The programs of the gate's step 7 that no row holds** (climb batch 36b's review-routed.2): `tests/ArrayListQuick.fss:163-166` ('No such method List.AnyList.drop', perhaps R-752), `tests/FlatTowerRungF.fss:84`, `:108-110` and `:132`, `tests/NumberOwnTypeArrayWalk.fss` ('NoClassDefFoundError: n#75$RTTIc' at link) and `tests/simpleBig.fss` ('ClassCastException ... CovariantCollection'). Run each once through step 7's runner under the one library (`gate.md`), trace each failure to its first cause, and give each in `record.md` its existing row or a new row, `NEW-G-<n>`, with its program and output. Fix none of them here unless it is one of your rows' causes. Edit none of these files: rung W edits `FlatTowerRungF.fss:6`, and `NativeHelperFloatMixedWalk.fss`, the fifth of that list, is W's test edit.
6. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, on your final code.

**The stages.** None. List your files (`STAGE_BLIND`). If a fix of yours edits a file under `Library/` or `ProjectFortress/LibraryBuiltin/`, report it as a file beyond those named.

**Rows.** The gather closes each fixed row through `ledger.py close`: 1138, 1137, 1149, and 643 and 1140 where their tests pass; each traced program's row added through `ledger.py add`.

**Specification.** `grep -rn '~1137\|~1138\|~1149\|~1140\|~643\b' Specification --include=*.tex` prints nothing on the base: list any sentence that your change makes false, or none.

**For the landing.** FACTS entries that name your rows: F-396 (R-1137, R-1138, R-643, R-1149, R-1140, among the walls a run meets), F-34 (R-1137). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `compiler/codegen/CodeGen.java` (`generateForwardingFor` and the bridges, `forFnExpr` and the closure's instantiation); any other class of the code generator that writes a bridge or a closure's class; your tests and the tests promoted. Not: the library, rung L's; the checker, rung K's; walk; microGPT.

**Reserved points.** A model line: none. A program of the compiled tracks that changes its verdict, besides your tests.

**Overlaps by file.** None.

### L. The one library's apis and the front end: PureList's subscripts, Condition's getDefault, QuickCheck's generate, a where constraint, a widening coercion, the harness's refusals at load and the overview's shorthands (R-1159, R-1167, R-1168, R-1254, R-1255, R-1160 and R-1120)

**The mission.** Six small defects: three of the one library's apis, each a declaration that its component holds and its api leaves out or states at the wrong type, so the checker refuses a program against the one library that walk runs; two of the front end, which both paths run, each a grammar rule or a check that refuses what the specification writes; and one of the harness that runs walk's tests. Beside them, a revision of the specification's overview, whose three ASCII names of operators the operators appendix that it defers to does not give (R-1120), settled by the owed checks of climb batch 35b's review (`coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, section 3). You fix them one at a time. The parser's grammar is Rats! (`parser/*.rats`): the build makes the parser again when a `.rats` file is newer, and the tracked generated files are committed with it, as climb batch 37's rung P committed `parser/Fortress.java` and `parser/templateparser/TemplateParser.java` (`build-and-caches.md`, "Two layers of code"; `toolchain.md`, "Generated sources").

**The decisions this rung builds.** P-180; P-37; the library's api rule (`library.md`, "Designing a change"); `Specification/basic/conversions-coercions.tex`, "Coercion Declarations", for R-1254 and R-1255; P-26 and the specification's cross-references for R-1120, and P-96 for its form. Section 3's forks X3 and L1.

**What you build, in order.**
1. **R-1159, PureList's subscripts.** The test: promote `one_library_tests/XXXOneLibraryPureListRangeSubscript` (`.fss`, `.test`) to `OneLibraryPureListRangeSubscript`. The fix (fork L1): the component's `List` declares `opr [n:ZZ32]: E` and `opr [n:Range[\ZZ32\]]: List[\E\]` (`Library/PureList.fss:67-68`); declare both in the api's `trait List` (`Library/PureList.fsi:41-74`) at the component's headers. Then run walk's `tests/PureListQuick.fss`, `PureListStridedSubscriptWalk.fss` and `PureListStridedSubscriptObjectsWalk.fss`.
2. **R-1167, Condition's `getDefault`.** The test first: a one-library compile test, `one_library_tests/OneLibraryMaybeGetDefault`, of `n: Maybe[\ZZ32\]` and `n.getDefault(7)`; seen failing on the base, 'No such method Maybe[\ZZ32\].getDefault.'. The fix (fork L1): `Condition`'s api (`Library/FortressLibrary.fsi:1015-1044`) states `getDefault(e:E): E`, as its component declares it (`Library/FortressLibrary.fss:1741`) and as `Just`'s and `Nothing`'s apis do (`.fsi:1094`). Edit no line of `tests/ExclusionRemainderRungH.fss`, the row's reproducer: rung W edits its line 102.
3. **R-1168, QuickCheck's `generate`.** The test first: a one-library compile test, `one_library_tests/OneLibraryQuickCheckImport`, of a program that imports `QuickCheck` and uses one generator, as `tests/GenZZPerturbWalk.fss` does; seen failing on the base with the Return Type Rule's error at `GenGenerator`'s `generate`. The fix (fork L1): `GenGenerator[\E,T extends Generator[\E\]\]` extends `Gen[\T\]`, whose `generate` answers `T`, and declares its own at `Generator[\E\]` (`Library/QuickCheck.fsi:112`, `Library/QuickCheck.fss:134`), whose body already answers `fromGenerator(...)`, a `T`; declare it at `T` in both. The row names 15 errors: if the compile then stops at another error of `QuickCheck`, the row is not small for its other errors; report each with its message, and give R-1168 its whole new line.
4. **R-1255, the modifier `widens` on a coercion.** The test: promote `parser_tests/XXXWideningCoercionModifier` (`.fss`, `.test`) to `WideningCoercionModifier`, a plain `compile`. The fix (fork L1): `SyntaxChecker.forFnDecl` refuses a method's modifier outside `Modifiers.MethodMod` (`parser_util/SyntaxChecker.java:300-301`), and a coercion is read as a method there; let a coercion (`isCoercion`, `:331`) take `Modifiers.Widens` (`nodes_util/Modifiers.java:137`). Run the program under walk too and say what it prints. This row comes before R-1254's because R-1254's test program also writes `widens` on its coercion, which this check refuses: with the grammar fixed alone, that test would still fail.
5. **R-1254, `widens or coerces`.** The test: promote `parser_tests/XXXWhereWidensOrCoerces` (`.fss`, `.test`) to `WhereWidensOrCoerces`, a plain `compile` with no error key; it passes only with step 4's fix in place. The fix (fork L1): in `WhereConstraint` (`parser/MayNewlineHeader.rats:151-185`), the alternative `a1:Type w widens w a2:Type` (`:162`) comes before `a1:Type w widens w or w coerces w a2:Type` (`:182`) and takes `or` as its second type; put the longer alternative before it. Say what the checker does with the constraint `T widens or coerces ZZ32` once it parses. Then the specification's own example, `coerce[\S extends Number\](x: Vector[\S\]) where { T widens or coerces S }` (`Specification/basic/conversions-coercions.tex:289-292`): run it once and say what it does; R-1237 holds what the checker then does with it.
6. **R-1160, the harness's refusals at load.** The test first: a walk test, `tests/SyntaxCheckRefusalAtLoad.fss`, whose object declares a method without a body, with `SyntaxCheckRefusalAtLoad.test`: `load_exception_contains=lacks a body.`; seen failing on the base, ' Failed after load'. The fix (fork L1): `FileTests.InterpreterTest.thrownAtLoad` (`tests/unit_tests/FileTests.java:870-885`) counts only a `StaticError` in the cause chain or a frame of `Driver.evalComponent`; count the parse's `ProgramError` that the syntax check raises too. Run the walk tests that have a `load_` key once (`ls ProjectFortress/tests/*.test`), through the harness, and report any whose verdict changed.
7. **R-1120, the overview's three shorthands.** No test: an edit of the specification's prose has none (`tests-writing.md`); `tests/NotEquivShorthandWalk.fss` with its `.test` already asserts the appendix's reading and stays as it is. The fix (fork L1): `Specification/preliminaries/overview.tex:401-405`, in the table of "other common ASCII shorthands" (`:385`), gives `NOTSUBSET`, `NOTSUBSETEQ` and `NOTEQUIV` for the three characters; give the operators appendix's names, `NSUBSET`, `NSUBSETEQ` and `NEQV` (`Specification/appendices/operators.tex:643`, `:645`, `:452`), in the revision form (P-96; `specification.md`, "Changing the text: the revision form"), and build the specification once to see the revision render. Leave the overview's other entries, and the character literals' names (`parser/Literal.rats:440-442`), as they are; name in `record.md` any other entry that you find in the same case.
8. **Walk's suite and the tracks once,** `ant testSystem`, `ant testOneLibrary` and the parser track, on your final code.
9. **The stages** once on your final tree.

**The stages.** Both, once.

**Rows.** The gather closes each fixed row through `ledger.py close`: 1159, 1167, 1168, 1254, 1255 and 1160; and 1120 with the revision's commit and `tests/NotEquivShorthandWalk.fss`.

**Specification.** `grep -rn '~1159\|~1167\|~1168\|~1254\|~1255\|~1160\|~1120' Specification --include=*.tex` prints nothing on the base. Your one edit of the specification is step 7's; list it before and after, and any other sentence that your change makes false, or none.

**For the landing.** FACTS entries that name your rows: F-285 (R-1159), F-383 (R-1160, what walk's harness counts at load). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `Library/PureList.fsi` (`trait List`); `Library/FortressLibrary.fsi` (`trait Condition` only); `Library/QuickCheck.fsi` and `Library/QuickCheck.fss` (`GenGenerator`'s `generate`); `parser/MayNewlineHeader.rats` (`WhereConstraint`) and the generated parser files it remakes; `parser_util/SyntaxChecker.java` (`forFnDecl`'s modifier check); `tests/unit_tests/FileTests.java` (`thrownAtLoad`); `Specification/preliminaries/overview.tex` (`:401-405`); your tests and the tests promoted. Not: `Library/FortressLibrary.fss`; the checker, rung K's; walk's evaluator; the code generator, rung G's; microGPT.

**Reserved points.** A model line: none. A line of the library or a team test that the parser or the checker now refuses. A walk test whose verdict changes under the harness.

**Overlaps by file.** None.

### O. The checker's overriding, object expressions and export check: a narrower return type, an override under a where clause, an object expression's overrides, and a functional method in an api (R-1094, R-1107, R-1108, R-570, R-1097 and R-770)

**The mission.** Six defects of the compiled checker's overloading and export checks, the fifth item of the list for the batch after since climb batch 36 with the forms of `override` that climb batch 35 left. The overloading check's per-provider loop and its return-type check are in `scala_src/typechecker/OverloadingChecker.scala`; the export check in `scala_src/typechecker/ExportChecker.scala`. R-1108, R-570 and R-1097 are one mechanism: the per-provider loop visits only the unit's named traits and objects. You fix them one at a time.

**The decisions this rung builds.** P-146 and P-157 for `self` in a signature and in the exclusion test; P-180; `Specification/basic/traits.tex`, "Method Declarations"; P-148 for the checker's timing. Section 3's forks X3 and O1.

**What you build, in order.**
1. **R-1094, a narrower return type over a self-typed or comprising trait.** The tests: promote `compiler_tests/XXXSelfTypedMethodNarrowedReturn` and `XXXComprisesDottedMethodNarrowedReturn` to plain compiles that pass, with a run where they link. The fix (fork O1): `toMethodArrows` (`OverloadingChecker.scala:208-`) takes a dotted method's receiver from the index's self type, the meet that the bodies read (`:214`); `checkOverridingReturnType` (`:722-753`) runs `returnTypeCheck` both ways at equal parameter types (`:735-736`). For the check between an object's redeclaration and the trait's dotted method, read each receiver as the type that declares it, as `getterArrow` (`:224`) does for a getter; the exclusion test keeps the meet (P-157).
2. **R-1107, an override under a conditional extension.** The test: promote `compiler_tests/XXXOverrideConditionalExtensionChecker` (today a `typecheck` test keyed 'Invalid overloading of f in trait G') to `OverrideConditionalExtensionChecker`, a compile that passes, with a run where it links that prints what walk prints, `G` (`tests/OverrideConditionalExtensionWalk.fss`). The fix (fork O1): the overloading table reads `A`'s `f(x: T)` with `T` unbounded, the condition of `trait G[\T\] extends A[\T\] where { T extends ZZ32 }` not held (`:405-411`, which call `allMethods` and `providedAndOverridden` of `scala_src/useful/STypesUtil.scala:1623`, `:1698-1747`, where the inherited declaration's instance is made); read it with the clause's bound.
3. **R-1108 and R-570, an object expression as a provider.** The tests: `compiler_tests/XXXFunctionalMethodMeetObjectExpression.test` (R-570) keeps its `XXX` name, since after the fix it asserts a refusal (above), and its key is rewritten from the code generator's 'emitDesc of type AND(A,B) failed' (`compile_exception_contains`) to the checker's refusal, `compile_err_contains=Invalid overloading of pick`, as walk refuses it (`tests/FunctionalMethodMeetObjectExpressionWalk`): red on the base with the new key; and, first, a test of R-1108, `compiler_tests/ObjectExpressionOverrideNothing.fss` with `XXXObjectExpressionOverrideNothing.test`, the row's `object extends A override f(y: String): String = "E" end` in `mk(): A`: `typecheck` and `typecheck_err_contains=Invalid override of f`, since a `compile` of an object expression stops in the code generator, 'Can't compile ObjectExpr' (R-375; F-394); seen red on the base, 'Saw wrong failure': `fortress typecheck` exits 0. The fix (fork O1): the per-provider loop (`:376-`) visits the unit's named traits and objects (`typeConses`); visit each object expression of the unit as a provider too. If visiting one needs R-375's lifting of object expressions, the rows are not small: report.
4. **R-1097, an object expression's getter.** After step 3, a `typecheck` test of the row's form, `compiler_tests/ObjectExpressionGetterReturnType.fss` with `XXXObjectExpressionGetterReturnType.test`: `mk(): T = object extends T getter g(): Number = 3 end` beside `T`'s `getter g(): ZZ32`, refused by the return-type check, `typecheck_err_contains=should be a subtype of the`. If it passes after step 3's fix, close R-1097 (fork X2); else leave the row as it is and say what the checker does.
5. **R-770, a functional method of an api's trait and of an object below it.** The test: promote `compiler_tests/XXXApiFunctionalMethodOfComprisedObject` (`.fsi`, `.fss`, `.test`) to `ApiFunctionalMethodOfComprisedObject`. The fix (fork O1): the export check matches no member of the component's `Q` with the api's `num` where `object R extends Q` also declares `num(self)`: 'Asbtract method num ... is not declared in the API' (`ExportChecker.scala:812`) and 'due to different method' (`handleOne`, `:850-`); make the match read the trait's own declaration. Untraced past those lines: if the cause is elsewhere, report the row as not small.
6. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, on your final code.
7. **The stages** once on your final tree, and the checker's timing before and after (P-148; `compiler.md`, "The checker's time").

**The stages.** Both, once.

**Rows.** The gather closes each fixed row through `ledger.py close`: 1094, 1107, 1108, 570, 1097 where its test passes, and 770.

**Specification.** `grep -rn '~1094\|~1107\|~1108\|~570\b\|~1097\|~770\b' Specification --include=*.tex` prints three places on the base, all in Appendix I: `Specification/appendices/changes.tex:4497-4501` and `:4597-4601` (R-1094, "One check departs from this ... so it refuses the object's narrower return type") and `:6603-6607` (R-1107, "the compiled type checker reads a declaration that a generic trait inherits under a where clause without that clause's bound"). Take out each clause that your fix makes false, keeping each sentence's other clauses whole, and list it before and after.

**For the landing.** FACTS entries that name your rows: F-225 (R-1094), F-394 (R-1094, R-1097), F-88 (R-1107, R-1108), F-80 (R-570). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry. The workers' skill states R-1094's departure in its part on how revived Fortress differs, under traits and objects ("In a departure, the checker also reads the intersection where an object redeclares an abstract dotted method of T at the same parameter types (R-1094). ... So it refuses a narrower return type in the object, which the rule accepts and walk runs."; its workaround, the object's method at T's return type, left the skill at climb batch 37's landing), and in `compiler.md`, "The checker's gaps", the Return Type Rule's bullet (R-1097 and R-1094): name both in `record.md` for the landing.

**Files.** `scala_src/typechecker/OverloadingChecker.scala` (`toMethodArrows`, `checkOverridingReturnType`, the per-provider loop); `scala_src/useful/STypesUtil.scala` (`allMethods`, `providedAndOverridden` and `allMethodsOfObjectExpr` only, where R-1107's bound is read; rung D of run 3 edits its `rewriteApplicand`); `scala_src/typechecker/ExportChecker.scala` (the matching of a trait's functional method, `handleOne` only for its message); the clauses of `changes.tex` named; your tests and the tests promoted. Not: `OverloadingChecker.scala`'s `checkOverloading`, which rung K of run 1 edited; `impls/Misc.scala` and `Functionals.scala`, rung T's; walk; the library; microGPT.

**Reserved points.** A model line: none. A line of the library or of a team test that the checker now refuses or now accepts. A team test's pinned message changed.

**Overlaps by file.** V and M: `Specification/appendices/changes.tex`, each at its own lines: you keep to `:4497-4501`, `:4597-4601` and `:6603-6607`.

### T. The checker's typing of expressions: a try with a finally, a numerals' array literal, a typecase that narrows, a nested pattern under Any, outcome in an ensures clause and a field without a type (R-1156, R-1151, R-1128, R-1165, R-1162 and R-837)

**The mission.** Six defects of the compiled checker's typing of expressions, each in one case of `scala_src/typechecker/impls/Misc.scala` or beside it: the checker refuses a program that the specification allows and walk runs. R-1128 alone is the cause of 17 of the 19 one-library refusals 'Any has no getter called asString' in the count of the interpreter's tests on the compiled path (`compile-ladder/suite-compiled-2026-11-24/REPORT.md`). You fix them one at a time.

**The decisions this rung builds.** P-173 for R-1151; P-180; the specification's sections in the briefing; P-148 for the checker's timing. Section 3's forks X3 and T1.

**What you build, in order.**
1. **R-1156, a `try` with a `finally`.** The test: promote `compiler_tests/XXXTryFinallyValueCompiled` to `TryFinallyValueCompiled`, a compile and a run that checks the value. The fix (fork T1): the `STry` case (`Misc.scala:780-831`) joins the `finally` block's type into the `try`'s (`:822-826`, as its comment says at `:786`); check the `finally` block at `()` and type the `try` by its block and `catch` clauses alone. The numeral joins of `Functionals.scala` take a `try` only without a `finally` (`numeralResult`, `joinNumerals`, `joinInto` and `tupleJoin`, their `STry(..., None)` cases at `:1427`, `:1457`, `:1480` and `:1513`); take a `try` with one alike, its block and `catch` clauses, so that `x = try 4 catch e Exception => 5 finally println("fin") end` binds 4.
2. **R-1151, a numerals' array literal at a declared number array type.** The test first: a one-library compile test, `one_library_tests/OneLibraryNumeralArrayLiteral`, of `g: RR64[3] = [0.0 1.0 3.14]` and `z: ZZ32[2] = [5 6]` in a block, with a run where it links; seen failing on the base, 'Right-hand side has type Array1[\OR(...)...'. The fix (fork T1): the array literal's case (`SArrayElements`, `Misc.scala:868-`) types its numeral elements at the union of their numeral types; join them to their default type, as the numeral joins do for a block's numerals. The cases where the two readings of R-1151 differ stay open: a `QQ` array of radix-point numerals, and integer numerals at a float or `QQ` element type, as `RR64[3] = [0 1 3]`, which the default reading types `Array1[\ZZ32,0,3\]` and refuses, while walk copies the literal into a library array of the declared element type (`interpreter/evaluator/LHSEvaluator.java:126-152`) and binds it. Give R-1151 its whole new line for those cases.
3. **R-1128, a `typecase` that narrows its variable.** The test first: a compiled test, `compiler_tests/TypecaseNarrowsVariable`, from `explorations/compile-ladder/suite-compiled-2026-11-24/repro/TypecaseNarrowAsString.fss`, a variable `v: Any` and the clause `ZZ32 => ...` that calls on `v` a method of `ZZ32` that the compiled library declares; seen failing on the base. The fix (fork T1): the `STypecase` case (`Misc.scala:664-`) types the clause's body with an identifier selector without a binding at its original type; give it its meet with the clause's type there, as the specification binds the identifier (`typecase.tex`, "Typecase Expressions").
4. **R-1165, a nested tuple pattern under `Any`.** The test: promote `compiler_tests/XXXTypecaseNestedTupleUnderAny` to `TypecaseNestedTupleUnderAny`. The fix (fork T1): the reachability test refuses `(ZZ32, q: (s: String, ZZ32))` for `(a, b)` with `b: Any`, 'is unreachable' (the messages at `Misc.scala:269-333`; `getTypeAndIdTyList`, `:305-308`, refuses a nested tuple pattern where the element's static type is no `TupleType`); a value of `Any` can be a tuple, so the clause's type meets the selector's. If the cure lies outside `Misc.scala`'s typecase cases, report the row as not small. The promoted test stays a `typecheck`: a compiled run of a name inside the nested pattern meets R-1258, which rung M fixes in this run.
5. **R-1162, `outcome` in an `ensures` clause.** The test: promote `compiler_tests/XXXEnsuresOutcomeBound` to `EnsuresOutcomeBound`, a `typecheck` that passes; the code generator's refusal of a contract is R-701's and stays. The fix (fork T1): the `SContract` case (`Misc.scala:183-197`) checks each `ensures` clause where `outcome` is not bound, and has no return type in reach; the function's contract is checked from the `SFnDecl` case (`scala_src/typechecker/impls/Decls.scala:217`, `newChecker.check(c)`), where the declared return type is at hand: bind `outcome` there at that type (`functions.tex:519-522`). The disambiguator already puts `outcome` in scope (`scala_src/disambiguator/ExprDisambiguator.scala:552`).
6. **R-837, an object's field without a type.** The test: promote `compiler_tests/XXXObjectFieldWithoutType` to `ObjectFieldWithoutType`, a compile and a run. The fix (fork T1): `Thunker.scala:91` throws 'Must provide type for initializer' for an object's field whose lvalue has no type; type it from its initializer, as a local binding's, where the initializer's type is known there. If the field's initializer cannot be typed at that point, report the row as not small. Then the one library's `PureList` component (`Library/PureList.fss:499`'s `ls`), which the row names: say what the checker does with it now.
7. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, on your final code.
8. **The stages** once on your final tree, and the checker's timing before and after (P-148; `compiler.md`, "The checker's time").

**The stages.** Both, once.

**Rows.** The gather closes each fixed row through `ledger.py close`: 1156, 1128, 1165, 1162 and 837; R-1151 is rewritten for its `QQ` case, as step 2 says.

**Specification.** `grep -rn '~1156\|~1151\|~1128\|~1165\|~1162\|~837\b' Specification --include=*.tex` prints nothing on the base: list any sentence that your change makes false, or none.

**For the landing.** FACTS entries that name your rows: F-380 (R-1156), F-396 (R-1151). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `scala_src/typechecker/impls/Misc.scala` (the `STry`, `SArrayElements`, `STypecase` and `SContract` cases and the typecase's reachability); `scala_src/typechecker/impls/Decls.scala` (the `SFnDecl` case's check of the contract, for `outcome`); `scala_src/typechecker/impls/Functionals.scala` (the numeral joins' `STry` cases only); `scala_src/typechecker/Thunker.scala` (the field's type); your tests and the tests promoted. Not: `Functionals.scala`'s call resolution, which rung K of run 1 edited; `OverloadingChecker.scala` and `ExportChecker.scala`, rung O's; the code generator; walk; the library; microGPT.

**Reserved points.** A model line: none. A line of the library or of a team test whose verdict under the checker changes (the distance moving).

**Overlaps by file.** None.

### V. Walk's overrides and imports: an override that hides other overloads, two excluding generic functional methods, an assumed receiver's generic methods, an imported cover, two imports of one signature and a dotted call's static arguments (R-1109, R-1123, R-1126, R-760, R-1146, R-1147 and R-744)

**The mission.** Six defects of walk's overload sets: three of an object's own methods and overrides, from the list for the later batch that climb batch 36 left, and two of a unit's imported declarations, which P-181 asks: "a rule of the language decides it, or the call is a static error". The sites are `interpreter/evaluator/values/Constructor.java` (what an object gathers from its traits), `OverloadedMethod.java` and `FunctionalMethod.java` (a functional method's choice), `DottedMethodApplication.java` and `GenericMethod.java` (a generic method's parameter types), and `OverloadedFunction.java` with the environment that a unit's imports build (the check at load). Run 1's rung W edited `OverloadedFunction.java` and `Constructor.java` before you, for generic methods' load check: find your places by their members and their words. R-744 is the last: a dotted call that writes static arguments, read for the generic instance by the owed checks of climb batch 35b's review (`coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, section 2), the rule that F-433 states, a reading of the coordinator's that the curator has not decided. You fix them one at a time.

**The decisions this rung builds.** P-181; P-180; `Specification/basic/components/source-code.tex:257-266`, one overload set from the declarations that a unit declares and imports; the Meet Rule and the No Duplicates Rule; P-26 with `Specification/basic/overloading.tex:149-151` for R-744. Section 3's forks X3 and V1.

**What you build, in order.**
1. **R-1109, an override that hides other overloads.** The test: promote `tests/XXXOverrideKeepsOtherOverloadsWalk.fss` to `OverrideKeepsOtherOverloadsWalk.fss`. The fix (fork V1): `Constructor` records each name that the object's own declarations override and gathers no declaration of that name from its traits (`Constructor.java:243-250`, `accumulateEnvMethods` with `overridden`, and its filter at `:833`); gather each declaration of the name that the override does not override, per declaration, as an override declared in a trait keeps them (`notInherited`).
2. **R-1123, the second of two excluding generic functional methods.** The test: promote `tests/XXXGenericFunctionalMethodsExcludingWalk.fss` to `GenericFunctionalMethodsExcludingWalk.fss`. The fix (fork V1): `fm(O, 4, "a")` fails in `OverloadedMethod.getApplicableMethod` (`OverloadedMethod.java:47-`), from `FunctionalMethod.getApplicableClosure` (`FunctionalMethod.java:64`), also when that method comes first; not traced further. Trace it; if its cure is not in these two classes, report the row as not small.
3. **R-1126, an assumed receiver's generic dotted methods, and R-760.** The test: promote `tests/XXXAsIfGenericMethodOverloadsWalk.fss` to `AsIfGenericMethodOverloadsWalk.fss`. The fix (fork V1): `DottedMethodApplication.asMethodOverloads` (`DottedMethodApplication.java:130-`) finishes the trait's members' overloaded function, which reads the generic methods' parameter types without their own static parameters, R-760's mechanism (`GenericMethod.finishInitializing`, called from `OverloadedFunction.finishInitializingFirstPart`); read them with the method's static parameters in scope. Then run R-760's `tests/XXXDispatchGenericMethodBesidePlain.fss` once: if it passes, promote it, dropping the record pointer "(ledger R-760)" from its comment line (`tests-writing.md`, "Names, comments, citations"), and close R-760 (fork X2); else leave it as it is and say what it prints.
4. **R-1146, an imported cover.** The test first: a walk test, `tests/ImportedCoverMeetRuleWalk.fss`, with an api in `ProjectFortress/test_library/` that declares `choose(v: V)`, the form of `explorations/compile-ladder/climb-batch-36/probes/tie-rule/CovSplitA.fss` and `CovV.fsi`: the unit declares `choose(s: S)` and `choose(t: T)`, imports `choose(v: V)`, and asserts that `choose` of a `V` answers the imported body; seen failing on the base, '... are unrelated (neither subtype, excludes, nor equal) and no excluding pair is present'. The fix (fork V1): the load check's Meet Rule reads only the unit's own declarations of the name (`OverloadedFunction.java:619`, `:2216`); read the unit's imported declarations of the name too, one set (F-429).
5. **R-1147, two imports of one signature.** The test first: a walk test, `tests/ImportsDuplicateSignatureWalk.fss`, with two apis in `test_library/`, each declaring `pick(x: ZZ32): String` (the probe's `DupApiA` and `DupApiZ`), imported on demand, and its call in a top-level variable's initializer, with `ImportsDuplicateSignatureWalk.test`: `load_exception_contains=` walk's No Duplicates message, the one that it gives two declarations of one name and parameter types ('fails because their parameter lists have the same types', as for R-1248's form); seen failing on the base: it loads and prints 'body of DupApiZ'. The fix (fork V1): with step 4's set, the check at load refuses two declarations of one signature from two imports.
6. **R-744, a dotted call's written static arguments.** The row has no test. The test first: a walk test, `tests/DottedStaticArgsPlainBesideGenericWalk.fss`, of the owed checks' dotted programs (section 4 of that note: `Ob`'s plain `m(x: ZZ32)` beside an inherited `m[\U\](x: U)`, called as `Ob.m[\ZZ32\](n)`, and the same through `o: Tr = Ob`), which asserts that each call answers the generic body; seen failing on the base, 'Don't actually resolve overloading of generic methods yet.'. The fix (fork V1): `DottedMethodApplication.genericOverloadsAt` (`DottedMethodApplication.java:181-`) gives up on an overload that is no generic method's instance (`:186`), and `typeApply` then stops (`:155-158`); instantiate the generic methods whose static parameters take the written arguments and leave a plain overload out, as walk's top-level call does (`OverloadedFunction.java:3101-3148`). Then run R-744's own form, `Sm[\ZZ32\].distribute[\Lifted[\ZZ32\]\](Mx[\ZZ32\])` (`explorations/perf-probes/generic-distribute/REPORT.md`, sections 3, 5, 7), once, and say what it prints.
7. **Walk's suite once,** `ant testSystem`, on your final code.

**The stages.** None. List your files (`STAGE_BLIND`).

**Rows.** The gather closes each fixed row through `ledger.py close`: 1109, 1123, 1126, 760 where its test passes, 1146, 1147 and 744.

**Specification.** `grep -rn '~1109\|~1123\|~1126\|~760\b\|~1146\|~1147\|~744\b' Specification --include=*.tex` prints six places on the base: `Specification/appendices/changes.tex:3168-3171` (R-1123, "it never chooses the one declared second"), in the entry "Overloading with static parameters"; `:2424` (R-760, the generic dotted method beside a plain one); `:2427-2429` (R-744, "and a dotted call that writes static arguments to a method name that its receiver overloads by a plain and a generic method still stops"); `:2429-2433` (R-1126, "A call on a receiver assumed at a trait ... stops"); and `Specification/basic/inference.tex:341` (R-760) and `:345-348` (R-1126, the same sentence in a `\revision` note). Take out each clause that your fix makes false, R-760's only where its test passes, keeping each sentence's other clauses whole, and list it before and after.

**For the landing.** FACTS entries that name your rows: F-400 (R-1109), F-405 (R-1123, R-1126, and R-744's "a call that writes static arguments stops"), F-242 (R-744, "would stop every fused pair under walk"), F-429 (R-1147, walk's run of one of two duplicate imports), F-433 (R-744, "walk stops at a dotted call whose receiver overloads the name by a plain method"). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `interpreter/evaluator/values/Constructor.java` (the gathering of inherited declarations under an override); `interpreter/evaluator/values/OverloadedMethod.java` and `FunctionalMethod.java`; `interpreter/evaluator/values/DottedMethodApplication.java` (`asMethodOverloads`, `typeApply`, `genericOverloadsAt`) and `GenericMethod.java`; `interpreter/evaluator/values/OverloadedFunction.java` (the check at load of a name's set) and the class that builds a unit's environment from its imports, if the set is built there; the clauses of `changes.tex` and `inference.tex` named; your tests, the tests promoted and the apis of your tests in `test_library/`. Not: the checker; the code generator, rung M's; the library; microGPT.

**Reserved points.** A model line: none. A program of walk's suite that changes its verdict, besides your tests; a value that walk prints that changes. A demo that no longer reaches its end.

**Overlaps by file.** O and M: `Specification/appendices/changes.tex`, each at its own lines: you keep to `:2424-2433`, `:3168-3171` and `inference.tex:341-348`.

### M. The code generator's object methods, fields and frames: a generic functional method beside a plain one, a field's tuple binding, a nested tuple in an extends clause, a try that ignores a pair, a native method's message, and a typecase pattern's nested names (R-724, R-1104, R-1158, R-1166, R-1250 and R-1258)

**The mission.** Six defects of the code generator, each a program that the checker accepts and that the compile, the class load, the JVM's verifier or the run then refuses, or a message that names the wrong thing. R-1258, filed after this record was planned from climb batch 37b's owed run of the gate's step 7, joined at the record's second check. The sites are `compiler/OverloadSet.java` (an object's overload set), `compiler/codegen/CodeGen.java` (an object's fields, a type reference, a `try`, a `typecase` clause's names) and `compiler/nativeInterface/FortressMethodAdapter.java` (the native-wrapper generator). Run 1's rung G edited `CodeGen.java` before you, at its bridges and closures: find your places by their members and their words. You fix them one at a time, with the JVM's verifier on, as `bin/fortress run` leaves it.

**The decisions this rung builds.** P-180; `Specification/basic/objects.tex`, "Field Declarations". Section 3's forks X3 and M1.

**What you build, in order.**
1. **R-724, a generic functional method beside a plain one.** The test: promote `compiler_tests/XXXGenericFunctionalMethodBesidePlain` to `GenericFunctionalMethodBesidePlain`, a compile, a link and a run that asserts which body each call runs and prints `PASS`. The fix (fork M1): `OverloadSet.ForTraitOrObject.getFunctionToCall` (`compiler/OverloadSet.java:2782-2793`) casts each member with static parameters to `Method` (`(Method)f.tagF`), assuming a dotted method's overload set, reached from `CodeGen.forObjectDeclPrePass` through `generateTopLevelOverloads`; convert a `FunctionalMethod` member as its own kind. Then run walk's `tests/XXXGenericFunctionalMethodsExcludingWalk.fss` program compiled once (R-1123's compiled half stopped at R-724) and say what it does. If R-724 stays open, add its clause to Appendix I's entry "Overloading with static parameters", in the code generator's part of its effect, the judge-review.1 item of climb batch 36.
2. **R-1104, a field's tuple binding to a call.** The test: promote `compiler_tests/XXXFieldTupleBindingCompiled` with `FieldTupleBindingCompiledLink.test` to `FieldTupleBindingCompiled`, a link and a run that asserts both fields and that the call ran once. The fix (fork M1): in `forObjectDeclPrePass`'s field initialisation (`CodeGen.java:5319-5324`), each field takes its element only where the right side is a tuple expression of as many elements, and any other right side goes whole to each field; evaluate it once into a local, then give each field its element.
3. **R-1158, a nested tuple or arrow in an `extends` clause.** The test: promote `compiler_tests/XXXExtendsGenericAtNestedTuple` to `ExtendsGenericAtNestedTuple`, a compile, and a link and a run with `PASS`. The fix (fork M1): `generateTypeReference` (`CodeGen.java:6709-`) gives an element of a tuple or arrow static argument that is neither a trait type, a type variable nor `Any` back to itself with a null name; build such an element as the top-level tuple or arrow argument is built, as climb batch 37's rung G built the `Any` case (F-268).
4. **R-1166, a `try` that ignores a pair.** The test: promote `one_library_tests/XXXOneLibraryTryIgnorePair` (`.fss`, `.test`, with `OneLibraryTryIgnorePairLink.test`: a run pair whose `XXX` file checks `run_out_does_not_contain=REACHED`) to `OneLibraryTryIgnorePair`, a run that prints `PASS`. The fix (fork M1): the failing frame at the `catch`'s join holds the `catch` variable and an `FBoolean` where the join expects `FValue` and `FBoolean` (`forTry`, `CodeGen.java:2485-`); make the frames agree. Not traced further: if the cure is not in `forTry`'s frames, report the row as not small.
5. **R-1250, the wrapper generator's message.** The test first: a compiled test, `compiler_tests/NativeHelperPublicUnmappedMessage.fss` with `XXXNativeHelperPublicUnmappedMessage.test`, that binds a public method of a helper class of its own under `nativeHelpers/` whose class also holds a public method with a `Class<?>` parameter, as `compiler_tests/NativeHelperPrivateUnmappedCompiled` does for a private one: `compile_err_contains=` the method's name; seen red on the base, the key unmet: 'No Fortress type (yet) for foreign Java type descriptor' with no method named. The fix (fork M1): `toImplFFFF` (`compiler/nativeInterface/FortressMethodAdapter.java:295-302`) is given the method's name and throws with the type's descriptor alone; name the method in the message. R-368's public half, the refusal of the whole import, stays its row's.
6. **R-1258, a name inside a nested tuple pattern of a `typecase` clause.** The test first: a compiled run test, `compiler_tests/TypecaseNestedPatternNameCompiled` (`.fss`, `.test`: `link`, `run`, `run_out_contains=PASS`), of the row's clause, `(ZZ32, q: (s: String, ZZ32)) => tag(s)` for `a: Any` and `b: (Any, Any)` (`tests/TypecaseTypeOnlyElementWalk.fss`, its `third`), whose `run()` asserts that `s` is `"k"` for `(3, ("k", 4))` and prints `PASS`; seen failing on the base, 'NoClassDefFoundError: TypecaseNestedPatternNameCompiled$s'. The fix (fork M1): `bindElementsAndGenerateClauseBody` (`CodeGen.java:2696-2718`), which `forTypecase` calls for a tuple pattern (`:2652`), binds each plain name at the pattern's top level, `q` here, and none inside `q`'s pattern; bind the names of a nested pattern to the elements of its element, recursively, as the top-level names are bound. The cause is read in the code, and no run shows it: if the cure is not there, report the row as not small. Then run `tests/TypecaseTypeOnlyElementWalk.fss` once through step 7's runner under both libraries (`gate.md`, "The suite on the compiled path") and say in `record.md` what it gives, for the coordinator: step 7's list leaves it off for this row (section 8). Rung T's R-1165 in this run makes such a clause reachable under `Any`; its test stays a `typecheck`, so neither rung needs the other.
7. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, on your final code.

**The stages.** None. List your files (`STAGE_BLIND`).

**Rows.** The gather closes each fixed row through `ledger.py close`: 724, 1104, 1158, 1166, 1250 and 1258.

**Specification.** `grep -rn '~724\b\|~1104\|~1158\|~1166\|~1250\|~1258\|~368\b' Specification --include=*.tex` prints nothing on the base: list any sentence that your change makes false, or none, and R-724's clause if you add it.

**For the landing.** FACTS entries that name your rows: F-399 (R-724), F-268 (R-1158); and F-417, whose compiled sentence, "`CodeGen.forTypecase` binds each name written with its type", R-1258's nested names break today. Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `compiler/OverloadSet.java` (`ForTraitOrObject.getFunctionToCall`); `compiler/codegen/CodeGen.java` (the field initialisation of `forObjectDeclPrePass`, `generateTypeReference`, `forTry`, and `forTypecase`'s `bindElementsAndGenerateClauseBody`); `compiler/nativeInterface/FortressMethodAdapter.java` (`toImplFFFF`); the helper class of your test under `nativeHelpers/`; R-724's clause of `changes.tex` if it stays; your tests and the tests promoted. Not: the checker, rungs O's and T's; walk, rung V's; the library; microGPT.

**Reserved points.** A model line: none. A program of the compiled tracks that changes its verdict, besides your tests.

**Overlaps by file.** O and V: `Specification/appendices/changes.tex`, only if R-724 stays open; then you add its clause to the entry "Overloading with static parameters", after V's lines `:3168-3171`. Two hunks that touch adjacent lines can conflict in the gather's merge: put the clause at the end of the entry's paragraph on the code generator, not on the line after V's, and say in your report where it stands.

### D. A compiled call dispatches over every visible declaration that its arguments reach, whichever component declares it, and names the api's wider declaration where the api's cover drops the one it chose; its written static arguments leave a plain one out; and the api's six prints at Number and Boolean are struck (R-1098, R-1266, R-1141, R-1265, R-1143 and R-1257)

**The mission.** One mechanism, P-181's fix on the compiled path: "A compiled call dispatches over every visible declaration of the name that its arguments can reach, whichever component declares it, as walk does." Today the checker names one declaration of a call (`STypesUtil.rewriteApplicand`, `scala_src/useful/STypesUtil.scala:1222-1262`), and the code generator calls it, or the overload set of that declaration's component with the call's statically applicable candidates (`CodeGen.callStaticSingleOrOverloaded`, `compiler/codegen/CodeGen.java:1758-1803`), each at the chosen declaration's own descriptor (`functionalRefToPackageClassAndMethod`, `:4588-4612`; `resolveMethodAndSignature`, `:1780-1800`). So a more specific declaration of another component never runs (R-1141), and a tie that a `comprises` clause covers across two components runs the body that the apis' file names put first (R-1143). The tie-rule review's way 2a, which P-181 took, is a dispatch at the call over the set's members from several components; its cost was not measured. Beside them, R-1257, the compiled sibling of R-744: a call that writes static arguments runs a plain declaration that its checker left out, the row that the owed checks of climb batch 35b's review filed (`coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, section 2). The same naming of a call meets P-182. The export check keeps the team's 2012 cover: an api declaration that a wider declaration of the api covers is met by the component's wider declaration (`uncoveredDeclarations`, `scala_src/typechecker/ExportChecker.scala:613-621`). A call that names the covered declaration's own method then dies, 'NoSuchMethodError' (R-1098). P-182's repair is the call's: it names instead the api's uncovered declaration above it, whose header the component holds as its dispatch method over its own declarations, and no forwarder is built (`reviews/export-rule-616-dispatch-way-2026-12-07.md`, sections 2 and 3). P-182 also strikes the one library's six api prints at `Number` and `Boolean`, and the note's two rows ride with the repair: the cover accepts a covering declaration of wider return type (R-1266), and a caller's overload method names another component's renamed body (R-1265).

Your dispatch needs that repair. By reading (the dispatch-way note, section 3.3, item 4), step 4's set as this section gives it, "every visible declaration of the name whose domain its argument types can reach", holds at `println(a)` for `a: Any = 3` each of the one library's four api declarations of `println` with one parameter, since every type lies below `Any`; an arm that names `println(Number)`, which the library's component lacks, dies at run time, where the call prints `3` today because it names `println(Any)`. No run shows it. With the six struck (step 1) the one library has no covered declaration among its fourteen components (`reviews/export-rule-616-probes-2026-12-07.md`, probe 3: the exact export check refuses only the six there), but another api can hold one, as step 2's program's does: so steps 1 to 3 come first, and step 4's arms name through step 2's helper. This rung is larger than the others; R-1098's repair stays in it because a rung of its own would edit `CodeGen.java` and `OverloadSet.java` beside you (fork X1). Run 2's rung M edited `CodeGen.java` and `OverloadSet.java` before you, and rung O `STypesUtil.scala` and `ExportChecker.scala`; run 1's rung L edited `Library/FortressLibrary.fsi`: find your places by their members and their words.

**The decisions this rung builds.** P-181; P-182 for the strike, the cover and the call's repair; P-60 for the covered tie and the call's type; P-26 over the team's checker for a call's written static arguments, as the owed checks read it; `Specification/basic/components/source-code.tex`, "Export Statements", for R-1266's return clause; P-180; P-148 for the checker's timing. Section 3's forks X3 and D1.

**What you build, in order.**
1. **The api's six prints, struck (P-182).** The test: promote `one_library_tests/XXXOneLibraryRunHalf.test` to `OneLibraryRunHalf.test`, its key rewritten to the half that walk prints, `run_out_contains=1/2`; seen failing on the base, 'NoSuchMethodError' after `REACHED`. The fix (fork D1): strike `print`, `println` and `errorPrintln` at `Number` and at `Boolean`, six lines (`Library/FortressLibrary.fsi:2735-2740`), and nothing else; the component is unchanged. The fourteen components then compile, and a compiled print of a number, a boolean or a program's own number type runs through `println(Any)` (the probes note, probe 1). Then run `one_library_tests/XXXOneLibraryRunVarargs.test`, which also dies at `println` of a number, once: promote it if it passes, its key rewritten to what walk prints; else it stays, with its wall in `record.md`.
2. **R-1098, a call of an api declaration that the api's cover drops.** The test first: a compiled test of the row's reproducer, `explorations/reviews/evidence/export-rule-616/p3/` (`CoveredApi.fsi`, `CoveredApi.fss`, `CoveredUse.fss`), its names made new for `compiler_tests/`: a compile of the api's component and a run of its user that asserts walk's three lines, `pick(o: Object = "s") = 2`, `pick(p: Object = 7) = 1` and `pick(k: ZZ32 = 3) = 1`; seen failing on the base, 'NoSuchMethodError' at `pick(k)`. The fix (fork D1): at a call whose chosen declaration `d` is an api declaration that the api's cover drops, name the api's uncovered declaration `w` above it, whose header the export check guarantees in the component, and cast the result to `d`'s return type where the two descriptors differ, as `forwardToPrincipal` casts (`CodeGen.java:8818-8840`); the checker's choice and the call's type stay `d`'s. Read the cover from one helper that the export check and the code generator both call, moved out of `uncoveredDeclarations`, so that the two cannot drift. Its sites: the direct call (`forFunctionalRef`, `CodeGen.java:4449-4568`, and `resolveMethodAndSignature`), and each arm of a caller's overload method that names an api declaration (`OverloadSet.AmongApis.invokeParticularMethod`, `compiler/OverloadSet.java:2803-2828`); step 4's arms name through the same helper. The note's limits stand (section 3.3, item 1): a tuple parameter, a generic declaration, varargs and a functional method; report each that you do not reach. A reference to the function as a value stays R-448's. No forwarder method in the component.
3. **R-1266, the cover's return type.** The test first: `compiler_tests/XXXExportCoverWiderReturn.test`, of the row's probe (`explorations/reviews/evidence/export-rule-616/p4/`, `NarrowRet.fsi` and `NarrowRet.fss`, its names made new for the folder): `compile` and `compile_err_contains=does not define all declarations in`; seen red on the base, 'Saw wrong failure': it compiles. The fix (fork D1): in step 2's helper, a declaration is covered only where the covering one's return type is a subtype of its own, as the text asks of each satisfying declaration (`Specification/basic/components/source-code.tex:356-361`). The exact export check, which asks every api declaration at its own header, refuses nothing of the compiler's prelude and of the compiled test folders that the plain check accepts, and only the six of step 1 among the one library's fourteen components (the probes note, probe 3), so by reading your check refuses nothing more there: report any that it does.
4. **R-1141, another component's more specific declaration.** The test first: a compiled test with two apis and their components, `compiler_tests/CrossComponentDispatch`, the probe `explorations/compile-ladder/climb-batch-36/probes/tie-rule/DispUse.fss` with `CovPa`, `CovPb` and `CovTraits` renamed for the folder: `s: S = Vo; choose(s)` asserts that `choose(v: V)` runs, and the program prints `PASS`; seen failing on the base, 'FAIL: the body at S ran'. Its walk twin beside it in `tests/`, with its apis in `test_library/`, passes on the base: say so. The fix (fork D1): build the overload set of a call over every visible declaration of the name whose domain its argument types can reach, the unit's own and every import's, and dispatch over it at the call, as walk does, each arm that names an api declaration naming it through step 2's helper; the checker's naming of the call's type stays. Step 2's test must still pass: its `pick(p)` at `p: Object = 7` reaches the api's `pick(x: ZZ32)` at run time. Measure the compiled tracks' time before and after, and report it.
5. **R-1265, a caller's overload method and another component's member.** The test first: a compiled test of each of the row's probes, `explorations/reviews/evidence/export-rule-616/p7b/` and `p7/` (`CovSet.fsi`, `CovSet.fss`, `CovSetUse.fss` in each), their names made new for the folder, asserting walk's `q(Narrow)` and `q(Any)`; seen failing on the base, `q(Any)` and 'NoSuchMethodError'. Run them after step 4's dispatch, and say whether they pass. If not, the fix (fork D1): an arm of the caller's overload method for another component's member names that member's plain method, the component's dispatch method, not its renamed body (`AmongApis.invokeParticularMethod`, `OverloadSet.java:2821-2823`, whose test reads the caller's own set).
6. **R-1143, a covered tie across components.** The test first: `CovUse.fss` and `CovUseQ.fss` of step 4's folder, the apis' file names in the two orders, as one compiled test each that asserts `PASS BothResult`; seen failing on the base in one order. With step 4's dispatch, both orders run the body that the rules decide. If the two orders still differ, the checker's head by place names the call (F-408): report it.
7. **R-1257, a call that writes static arguments, the compiled sibling of R-744.** Its row is the one that the owed checks of climb batch 35b's review gave for the compiled run time (`coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, section 2, "What follows", item 2). The test: the row's programs, `f[\ZZ32\](n)` beside `f(x: ZZ32)` and `f[\T\](x: T)`, and `Ob.m[\ZZ32\](n)` with `Ob`'s plain `m` beside an inherited `m[\U\]`, as a compiled run pair that asserts the generic body and prints `PASS`; seen failing on the base, 'plain'. The fix (fork D1): the checker types such a call only against the declarations whose static parameters take the written arguments (`scala_src/typechecker/impls/Functionals.scala:1741-1746`, `:1894-1919`); make the call's dispatch hold only those, as step 4's set is built. If the cure lies apart from step 4's dispatch, report the row as not small.
8. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, on your final code.
9. **The stages** once on your final tree, and the checker's timing before and after (P-148; `compiler.md`, "The checker's time").

**The stages.** Both, once.

**Rows.** The gather closes each fixed row through `ledger.py close`: 1098, 1266, 1141, 1265, 1143 and 1257. If the dispatch costs more than a rung, its rows stay open, each with its whole new line in `record.md` and your measure; steps 1 to 3 land without it.

**Specification.** `grep -rn '~1098\|~1266\|~1141\|~1265\|~1143\|~1257' Specification --include=*.tex` prints two places on the base: `Specification/appendices/changes.tex:4095-4100` and `:6592-6597`, each saying that a program compiled against the one library that prints a number by `println` stops, its call naming a declaration that the library implements only at a wider parameter type (R-1098). Steps 1 and 2 make both false. Rung E alone edits Appendix I in this run: list each in `record.md` before and after, with the words that make it true, for the gather, which corrects it. Rung E also adds Appendix I's entry on the export rule's text, whose effect names R-1098 and R-1266 as departures as they stand on your base: list each of its sentences that your fixes make false the same way. Appendix I says that the code generator "hands the static arguments that a call writes, by position, to whichever declaration dispatch reaches" (`changes.tex:3076-3079`): say whether step 7 makes it false. List any other sentence that your change makes false, or none.

**For the landing.** FACTS entries that name your rows: F-408 (R-1143; "the call that the code generator writes from it"), F-429 (what a compiled call reaches through an import), F-433 (R-1257, "the compiled run time runs the plain declaration, at a top-level and at a dotted call, where its checker typed the generic instance"), F-390 and F-396 (R-1098, a compiled `println` of a number), F-381 (the test that step 1 renames); P-182 ("A compiled call that names an api declaration whose component meets it only by a wider one dies today (R-1098)"). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS or POSITIONS entry.

**Files.** `Library/FortressLibrary.fsi` (the six prints only); `scala_src/typechecker/ExportChecker.scala` (`uncoveredDeclarations`, its cover made one helper that the code generator reads); `scala_src/useful/STypesUtil.scala` (`rewriteApplicand`, if the call's set is built there); `compiler/codegen/CodeGen.java` (`callStaticSingleOrOverloaded`, `forFunctionalRef`, `resolveMethodAndSignature` and the call's dispatch); `compiler/OverloadSet.java` (`AmongApis.invokeParticularMethod`, and a set over several components' declarations); your tests and their apis; the one-library run tests promoted. Not: `scala_src/types/TypeAnalyzer.scala`, `TypeHierarchyChecker.scala` and the checker's readers of a type's parents, rung C's; walk; `Specification/`, rung E's; the library's components and any other line of its apis; microGPT.

**Reserved points.** A model line: none. A program of the compiled tracks that changes its verdict or its output, besides your tests and the one-library run tests promoted. A compile of the one library's fourteen components that stops. A component of the library, the prelude or the compiled test folders that the export check now refuses.

**Overlaps by file.** None.

### C. The checker reads a conditional parent only where its where clause holds: the parents and the inherited excludes clauses; a reference object below a value trait; and an abbreviated array type in an extends clause (R-1240, R-1252, R-1259 and R-1260)

**The mission.** Two defects of the compiled checker, found by climb batch 18's rung X and run on 2026-12-04 (`coordinator/process-engineering/rows-by-reading-run-2026-12-04.md`). The checker's subtype relation reads conditional extension (F-255): a type "extends the entry's type exactly where the constraints hold" (`Specification/basic/trait-parameters.tex`, "Where Clauses"). Its other readers of a type's `extends` clause do not: those that go through the type's parents see a conditional parent at no instance (R-1240), and those that read the clause itself see it at every instance (R-1252). Section 10 of `compile-ladder/rung-checker-conditional-extension/REPORT.md` lists each reader and what it does today. Beside them, R-1259, filed after this record was planned from climb batch 37b's owed run of the gate's step 7, joined at the record's second check: the checker accepts a reference object below a value trait, which the specification forbids and walk refuses at load, and its place is the same check of a type's `extends` entries in `TypeHierarchyChecker` that R-1252's fix edits. And R-1260, offered to this record at its amendment of 2026-12-07: the same check refuses an object that extends a generic trait at an abbreviated array type, `object O extends Holder[\RR64[3]\]`, 'Type O excludes Holder but it extends Holder.' (`TypeHierarchyChecker.scala:305-308`), against either library, where the type written out, `Holder[\Array1[\RR64,0,3\]\]`, compiles and runs against the one library and walk runs the abbreviated form. You fix the four rows one at a time.

**The decisions this rung builds.** P-151; P-180; `Specification/basic/traits.tex`, "Value Traits", for R-1259; `Specification/basic/expressions/aggregate.tex`, "Array Expressions", for R-1260; P-148 for the checker's timing. Section 3's forks X3 and C1.

**What you build, in order.**
1. **R-1240, the readers of a type's parents.** The test: promote `compiler_tests/XXXConditionalParentExclusionChecker` (`.fss`, `.test`) to `ConditionalParentExclusionChecker`, a compile and a run that prints what the program prints with the parent written unconditionally, `3`. The fix (fork C1): `TypeAnalyzer.ancestors` (`scala_src/types/TypeAnalyzer.scala:1031-`), read by instantiation exclusion's `checkP` and by the overloading checker's `above` (`OverloadingChecker.scala:145-151`), gives a conditional parent at no instance, since `parents` (`:975-980`) drops every conditional entry (`filterNot(isConditional)`); give it where its clause's constraints hold at the instance, as the subtype relation reads them. No program runs the `above` reader: write a second case in your test for it if you can, else say so.
2. **R-1252, the inherited `excludes` clauses.** The test: promote `compiler_tests/XXXConditionalParentExcludesChecker` (`.fss`, `.test`) to `ConditionalParentExcludesChecker`, a compile that passes. The fix (fork C1): `TypeAnalyzer.excludesClause` (`:1066-`), `ExclusionOracle.transitivelyExcludes` (`scala_src/typechecker/ExclusionOracle.scala:184-`) and `TypeHierarchyChecker`'s checks apply an inherited `excludes` clause at every instance; apply it only where the conditional parent's constraints hold.
3. **R-1259, a reference object below a value trait.** The test first: a compiled test, `compiler_tests/NonValueBelowValueTraitChecker.fss` with `XXXNonValueBelowValueTraitChecker.test`, of the row's probe, `value trait T` with `getter f(): ZZ32` and `object O(x: ZZ32) extends T` that declares `getter f(): ZZ32 = x`: `compile` and `compile_err_contains=non-value subtype of value type`, walk's words ('O: non-value subtype of value type T', `interpreter/evaluator/types/FTraitOrObject.java`, `enforceValueness`); seen red on the base, 'Saw wrong failure': it compiles. Its walk twin, R-115's `tests/NonValueBelowValueTypeWalk.fss`, passes. The fix (fork C1): the checker reads the modifier `value` nowhere; in the check of each `extends` entry (`TypeHierarchyChecker.checkDeclComprises`, `scala_src/typechecker/TypeHierarchyChecker.scala:273-374`), refuse a declared type without `value` whose entry names a value trait, as walk does; a type parameter is no declared type. Not traced: if the cure lies outside that check, report the row as not small. Before the fix, list each type below a value trait in `Library/`, `ProjectFortress/LibraryBuiltin/` and the compiled test folders, and report each that the checker then refuses: walk refuses such a type at load, so the interpreter's library and walk's tests hold none.
4. **R-1260, an abbreviated array type in an `extends` clause.** The test first: a one-library test of the row's program, `one_library_tests/AbbreviatedArrayExtendsOneLibrary.fss` with its `.test`: `trait Holder[\T\] end`, `object O extends Holder[\RR64[3]\] end` and `name(h: Holder[\RR64[3]\]): String = "holder"`, whose `run()` prints `name(O)`, with `compile`, `run` and `run_out_contains=holder`, as walk prints; seen failing on the base, 'Type O excludes Holder but it extends Holder.' The compiler's prelude declares no array type (R-1087), so the test is the one library's. The fix (fork C1): `RR64[3]` abbreviates `Array1[\RR64,0,3\]`, which the checker's normalizer writes out (`compiler/typechecker/TypeNormalizer.java`, `forArrayTypeOnly`); the static checker runs the type hierarchy check before it (`compiler/StaticChecker.java:188-189`, the normalizer at `:210`), so by reading `checkDeclComprises` compares the entry as written; no run shows it. Read the entry as its normalized type; if the cure lies beyond that check and that order, report the row as not small.
5. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, on your final code.
6. **The stages** once on your final tree, and the checker's timing before and after (P-148; `compiler.md`, "The checker's time").

**The stages.** Both, once.

**Rows.** The gather closes each fixed row through `ledger.py close`: 1240, 1252, 1259 and 1260.

**Specification.** `grep -rn '~1240\|~1252\|~1259\|~1260' Specification --include=*.tex` prints nothing on the base: list any sentence that your change makes false, or none, Appendix I's entry on conditional extension among them.

**For the landing.** FACTS entries that name your rows: F-255 (R-1240, R-1252); F-268 (R-1260: "written abbreviated, as `RR64[3]`, the checker refuses the declaration against either library"); none names R-1259. Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `scala_src/types/TypeAnalyzer.scala` (`ancestors`, `excludesClause`); `scala_src/typechecker/ExclusionOracle.scala` (`transitivelyExcludes`); `scala_src/typechecker/TypeHierarchyChecker.scala` (`checkDeclComprises` and R-1252's checks); `scala_src/typechecker/OverloadingChecker.scala`'s `above` only if it reads the parents itself; `compiler/StaticChecker.java`, only where R-1260's cure is the order of its checks; your tests and the tests promoted. Not: `scala_src/useful/STypesUtil.scala` and `scala_src/typechecker/ExportChecker.scala`, rung D's; the code generator, rung D's; walk; the library; microGPT.

**Reserved points.** A model line: none. A line of the library or of a team test whose verdict under the checker changes (the distance moving). A type of the prelude that the checker now refuses.

**Overlaps by file.** None.

### E. Walk's evaluator and where clauses: a postfix after a subscripted power, a typed tuple's array literal, an opr parameter's own method, two where clauses, a call that breaks one, and a generic method outside its bound (R-1163, R-1105, R-1157, R-1248, R-1256 and R-1247); and the export rule's text

**The mission.** Six defects of walk, in its evaluator and in its generic functions and objects: each program runs on the compiled path or the specification settles it, and walk departs. Two are the `where` clause of a generic function, which walk keys and checks less than the checker does (R-1248, R-1256); one is a refusal that the team made in 2008 and its later word overrules, as R-1006's (R-1163, P-26). You fix them one at a time. Beside them, one revision of the specification's text that P-182 asks: its export rule is to state the rule of the team's note beside it, which the compiled export check builds. It is yours because you alone edit Appendix I in this run; the code that it describes is rung D's, which repairs two of the entry's departures in this run.

**The decisions this rung builds.** P-180; P-151 for a function's own `where` clause; P-26 for R-1163, with R-1006's dates; `Specification/basic/operators/juxtameaning.tex`, "Juxtaposition"; `Specification/basic/trait-parameters.tex`, "Where Clauses"; P-182 for the export rule's text, and P-96 for its form. Section 3's forks X3 and E1.

**What you build, in order.**
1. **R-1163, a postfix operator after a subscripted element's power.** The test: promote `tests/XXXPostfixAfterSubscriptPower.fss` to `PostfixAfterSubscriptPower.fss`. The fix (fork E1): `Evaluator.forMathPrimary` (`interpreter/evaluator/Evaluator.java:1231-`) refuses a math primary that ends in an exponentiation where a postfix operator follows (`:1255-1259`); take that refusal out, as climb batch 37b's rung W took R-1006's out of `forOpExpr`, and keep the refusals of a subscripting or an exponentiation after an exponentiation (`:1247-1250`). Then, in `tests/PostfixAfterExponentiation.fss`, add a case of a postfix operator after an unparenthesised postfix application, if the form can be written (`x!!` lexes as the operator `!!`); if it cannot, say so (climb batch 37b's review, Part 1, finding 2).
2. **R-1105, an array literal in a typed tuple.** The test: promote `tests/XXXTypedTupleArrayLiteralWalk.fss` to `TypedTupleArrayLiteralWalk.fss`. The fix (fork E1): walk builds an array literal only where it is the whole value at an array type (`interpreter/env/LazilyEvaluatedCell.java:71-74`); `Coercions.coerceTuple` (`interpreter/evaluator/values/Coercions.java:317-`) converts a tuple element by coercion and finds none for an array literal; build the literal at the element's array type there.
3. **R-1157, an object whose `opr` parameter names its own operator method.** The test: promote `tests/XXXOprParamMethodWalk.fss` to `OprParamMethodWalk.fss`. The fix (fork E1): `Opv[\+\](3) + Opv[\+\](4)` stops with a `NullPointerException` at `FTypeGeneric.java:101` (`tt.finishFunctionalMethods()`, `interpreter/evaluator/types/FTypeGeneric.java:95-103`), reached from `GenericConstructor$Factory.make` (`interpreter/evaluator/values/GenericConstructor.java:58`); not traced further. Trace it; if the cure is not in the instantiation's pending functional methods, report the row as not small. The gate's step 7 lists `tests/XXXOprParamMethodWalk.fss`, which joined it under the one library: the rename takes it off that list, so say so in `record.md` for the coordinator.
4. **R-1248, two `where` clauses that share one instantiation.** The test: promote `tests/XXXGenericWhereOverloadsSameParamNameWalk.fss` to `GenericWhereOverloadsSameParamNameWalk.fss`; today its `run()` only prints `loaded`, so add a call of `f` on an `A` and on a `B`, each asserting the body that its `where` clause admits. The fix (fork E1): the key of the shared symbolic instantiation, `GenericComparer` (`interpreter/evaluator/values/GenericFunctionOrMethod.java:44-74`), compares the name, the static parameters and their bounds but not the `where` clause; compare the clause too, and read it where the symbolic instance is made (`FGenericFunction.java:43-51`, the team's TODO; the same in `GenericConstructor.java:172`).
5. **R-1256, a call that breaks a function's `where` clause.** The test: promote `tests/XXXWhereBoundFunctionCallWalk.fss` with its `.test` to `WhereBoundFunctionCallWalk`. Its call is in `run()`, so the refusal would come after load, which a `load_` key does not count: move the call into a top-level variable's initializer, and set the key to walk's message after the fix, which today's key, 'Ob must subtype A', guesses. The fix (fork E1): walk instantiates the generic function without its own `where` clause's constraint (the mechanism is not traced; `EvaluatorBase.inferAndInstantiateGenericFunction`, `interpreter/evaluator/EvaluatorBase.java:72-`, is the first place to look); check the clause at the call, as R-777 asks for a dotted call. If the cure reaches R-777's dotted call too, say so and leave R-777 to its row.
6. **R-1247, a generic method of an object outside its bound.** The row's reproducer is a probe, `explorations/gap-ledger-probes/reproducers/GenericMethodBoundObjectWalk.fss`. The test first: a walk test, `tests/GenericMethodBoundObjectRefusedWalk.fss`, whose call `Holder().pick(n)` for `n: ZZ32` stands in a top-level variable's initializer, with its `.test`: `load_exception_contains=Cannot unify`, the trait's message (`GenericMethodBoundTraitWalk.fss` beside the probe); seen failing on the base, '** bug! Meet(ZZ32, Shape) not a singleton: []'. The fix (fork E1): the object's route is not traced; it has R-471's form. Give it the trait's type error. If the cure is R-471's, report it.
7. **The export rule's text (P-182).** No test: an edit of the specification's prose has none (`tests-writing.md`). In `Specification/basic/components/source-code.tex`, "Export Statements", a top-level function declaration is satisfied by a set of declarations the union of whose parameter types is the exported declaration's, and each of whose return types is a subtype of its return type (`:356-361`); the team's note beside it, Victor Luchangco's (`:362-370`), adds that it "may also be satisfied by a declaration or set of declarations whose parameter type is a supertype of the exported declaration's parameter type provided that there is an overloaded exported declaration whose parameter type is a supertype of the satisfying declarations". The compiled export check's cover builds that rule (`uncoveredDeclarations`, `scala_src/typechecker/ExportChecker.scala:613-621`). The fix (fork E1): state it in the text after the union sentence, for top-level functions, each satisfying declaration's return type a subtype of the exported declaration's, as the sentence before it asks; in the revision form (P-96; `specification.md`, "Changing the text: the revision form"): a `\revision` callout at the passage; an entry in Appendix I's revival section with its `\seclabel`, which quotes the original text from `Specification-1.0-frozen/basic/components/source-code.tex`, lines 355-370, gives P-182 as its decision and what a reversal would need, and whose effect names each departure with its row as it stands on your base, among them R-1098 and R-1266, which rung D's steps 2 and 3 repair in this run, the compiled check's R-769 and R-834, and walk's R-841, since walk compares no component with the apis it exports; the full reasoning in your folder's `decision-record.md`; and the front matter's paragraph on the revision (`Specification/fortress/preamble.tex`) corrected if the change makes it false. Keep the team's note as written, and leave the method sentence (`:413-418`) as it stands, though the note says that its rule applies there too (fork E1). Build the specification once to see the revision render.
8. **Walk's suite once,** `ant testSystem`, on your final code.

**The stages.** None. List your files (`STAGE_BLIND`).

**Rows.** The gather closes each fixed row through `ledger.py close`: 1163, 1105, 1157, 1248, 1256 and 1247.

**Specification.** `grep -rn '~1163\|~1105\|~1157\|~1248\|~1256\|~1247' Specification --include=*.tex` prints one place on the base: `Specification/appendices/changes.tex:6614-6616` (R-1157, "and the interpreter stops on an object whose \KWD{opr} static parameter names an operator method of that object"), in the list of what is not built. Take out the clause that your fix makes false, keeping the sentence's clause on `bool` whole, and list it before and after. Step 7's revision is your other edit of the specification: list its passage and its entry before and after. Rung D's steps make false two sentences of Appendix I on R-1098 (`:4095-4100`, `:6592-6597`), and may make false the effect of step 7's entry on R-1098 and R-1266: leave them to D's list and the gather.

**For the landing.** FACTS entries that name your rows: F-363 (R-1163), F-369 (R-1105), F-39 (R-1157), F-253 (R-1247). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `interpreter/evaluator/Evaluator.java` (`forMathPrimary`); `interpreter/evaluator/values/Coercions.java` (`coerceTuple`); `interpreter/evaluator/types/FTypeGeneric.java` and `interpreter/evaluator/values/GenericConstructor.java` (the instantiation); `interpreter/evaluator/values/GenericFunctionOrMethod.java` and `FGenericFunction.java` (the key and the symbolic instance); `interpreter/evaluator/EvaluatorBase.java` (the instantiation at a call); the clause of `changes.tex` named, and a new entry in its revival section for step 7; `Specification/basic/components/source-code.tex` (the export section's sentence on a top-level function and its note's lines only); `Specification/fortress/preamble.tex` only if step 7 makes its paragraph false; your folder's `decision-record.md`; your tests, the tests promoted and `tests/PostfixAfterExponentiation.fss`. Not: the checker, rungs C's and D's, the export check among them; the code generator, rung D's; the library; microGPT.

**Reserved points.** A model line: none. A program of walk's suite that changes its verdict, besides your tests; a value that walk prints that changes. A demo that no longer reaches its end.

**Overlaps by file.** None.

### The rule the rungs keep, and how they meet

- **Run 1.** No two rungs edit one file of the code, the library or the tests. W edits `Specification/appendices/changes.tex` at `:3158-3167` and `:6590`; K edits it only at a sentence that its grep finds; L edits `Specification/preliminaries/overview.tex:401-405`. K edits Scala of the checker; L the library's apis, the parser and the harness; G the code generator; W walk.
- **Run 2.** No two rungs edit one file of the code, the library or the tests. O, V and M edit `Specification/appendices/changes.tex`, each at its own lines: O at `:4497-4501`, `:4597-4601` and `:6603-6607`; V at `:2425-2433` and `:3168-3171`, and `Specification/basic/inference.tex:345-348`; M only R-724's clause, after V's lines, if R-724 stays. O and T both edit Scala of the checker, in different files. Their sections are read again on run 1's landed tree before the launch.
- **Run 3.** No two rungs edit one file of the code, the library or the tests. E alone edits `Specification/appendices/changes.tex`, at `:6614-6616`. It also adds an entry to its revival section for the export rule, beside which it revises `Specification/basic/components/source-code.tex:356-370`; D lists the sentences of Appendix I that its fixes make false, for the gather. D and C both edit Scala of the checker, in different files; D alone edits the library, six lines of `Library/FortressLibrary.fsi`, and D and C each add tests to `one_library_tests/`, in different files. Their sections are read again on run 2's landed tree before the launch.
- The gather's order is the script's: of two rungs that share a file, the one whose lowest edited line is lower goes first (`climb-batch-workflow.md`, "Gather", "The order").
- If a rung's cause lies in a member that another rung names, it reports it and builds its repair outside it.
- **They meet on the merged tree:** the suites, the atomic runs and the two stages; the gather's demos; the commit stage's microGPT quick checks.

## 5. The candidates, and what waits

### What the record owes

The planner's brief, piece by piece, with its home here.

- **The list for the batch after, P-181's fixes and the rows filed since 2026-12-04, each row read:** sections 1 and 4, and "The list, row by row" below.
- **Left out, each with one line:** "Left out, each with its home" below; section 2, "What the batch leaves out".
- **Rungs by the files that the fixes edit, no two rungs of a run on one file, four rungs a run, the runs that most reduce text first:** section 4 and its rule; fork X1; section 2, "The three runs".
- **For each row: its test, its fix with today's file and function, the tests whose asserts change, its close, the specification's sentences, the FACTS entries and skill passages for the landing:** each rung's section; section 6, "For the record-landing workflow" and "For the skill writer".
- **The forks:** section 3; none waits for him.
- **The briefings, the generator and the section on how it is run:** section 1; `compile-ladder/plan-38/manifest/`; section 6.
- **The curator's section:** section 2.
- **The two lists for the coordinator:** section 8.

### The list, row by row

Each item of the four lines of phase 4 and of their reviews, with its home.

- **Climb batch 36's line** (`reviews/batch-36-review.md`, Part 5): R-1136 (K); R-780, R-1139, R-1133 and R-1134 (W); R-1132 and R-1131 (left out); R-1137, R-1138 and R-643 (G); R-1149 and R-1140 (G); R-1150 (K); R-1151 (T); R-770 and R-1094 (O); R-724's clause in Appendix I (M, if R-724 stays open); P-181's other fixes: R-1141 and R-1143 (D), R-1144, R-1142 and R-1145 (K), R-1146 and R-1147 (V); the record's later list: R-996 (left out), R-1098 (D, by P-182 since the amendment of 2026-12-07; left out before it, item 616), R-1104 (M), R-1105 (E), R-1106 and R-1230 (left out), R-1107 and R-1108 (O), R-1109 (V), R-594 (left out), R-1123 and R-1126 (V), R-744 (V, settled by the owed checks of 2026-12-05 for the generic instance) and R-1120 (L, settled as a revision of the overview's text), R-1128 (T); R-1257, the owed checks' new row for the compiled run time (D). R-1118, R-1129 and R-1135 were closed by climb batch 37.
- **Climb batch 36b's line:** R-1152 (left out); review-routed.1, three walk test files (W); review-routed.2, five programs of step 7 (G traces four; `NativeHelperFloatMixedWalk.fss`, the fifth, is W's test edit).
- **Climb batch 37's line:** R-1156 (T), R-1158 (M), R-1159 (L), R-1160 (L); R-1157 (E); R-1161 (left out); R-368's public half (left out) and R-1250 (M); R-837 (T); R-1163 (E); R-579's numeral half (K); R-1167 and R-1168 (L); review-routed.1 and .2 of climb batch 37b (W). Climb batch 37's own review-routed.1, `NativeArraySubscriptBoundsWalk.fss:8`, went with that test, which `a2fdc0b4b` deleted with R-932's bounds check at the curator's ruling.
- **Climb batch 37b's line:** R-1162 and R-1165 (T); R-1164 (left out); R-1166 (M); the compiled run of the three promoted tests and step 7's filter (for the coordinator, section 8); a postfix case in `PostfixAfterExponentiation.fss` (E).
- **The triage's small rows that climb batch 37 did not take:** R-66, R-1117, R-357, R-327, R-878, R-384 and R-125 (left out); R-532, R-1110, R-1111 and R-1103 (closed since).
- **The rows filed since 2026-12-04:** R-1240 and R-1252 (C); R-1247, R-1248 and R-1256 (E); R-1254 and R-1255 (L); R-700 (left out).
- **The rows filed since the plan** (`0a7514778`), from climb batch 37b's owed run of the gate's step 7: R-1258 (M) and R-1259 (C).
- **The amendment for P-182** (2026-12-07): R-1098 (D); the dispatch-way note's two candidate rows, filed then as R-1265 and R-1266 (D); R-1260, offered to the record (C); the api's six prints struck and the export rule's text, which are no rows (D and E).
- **Rows that join a rung as one mechanism with a listed row** (fork X2): R-570 and R-1097 (O, with R-1108); R-760 (V, with R-1126); R-1265 (D, with R-1141).

### Rows filed by plan

None new: each defect that a rung takes has its row, but R-1140, R-1144's no-cover form, R-1142, R-1150, R-1145, R-1146, R-1147, R-1108, R-1128, R-1151, R-1167, R-1168, R-1160, R-1250 and R-1247, which gain their tests in their rungs, and R-744, whose walk test rung V writes. The owed checks' row for the compiled run time is filed: R-1257, rung D's (step 3). R-1258 and R-1259, filed after the plan, are rung M's (step 6) and rung C's (step 3): R-1259 has no reproducer and gains its test in C; R-1258's reproducer, a walk test that passes, gains its compiled test in M. At the amendment for P-182, R-1265 and R-1266 were filed from the dispatch-way note's candidates (`reviews/export-rule-616-dispatch-way-2026-12-07.md`, section 5), each with its probe programs copied from the note's scratch into `reviews/evidence/export-rule-616/` as its reproducer (`p7b/` and `p7/`, `p4/`), and R-1098's reproducer became its `pick` program there (`p3/`); each gains its test in D, and R-1260, which has no reproducer, gains its test in C. A rung's new rows go in its `record.md` as `NEW-<rung>-<n>`.

### Left out, each with its home

- **R-1131** (a numeral at another component's type not refused statically): its refusal needs the other component's lifted numeral coercions, which the checker reads only where that component was analyzed first; a reading that does not hang on the order of the compiles is a design that the record does not settle. Home: the checker's numeral rows, after the switch-over's one build.
- **R-1132** (a numeral coercion's number at a call resolved as a `ZZ`, `design limit`): the checker checks a coercion's body once for every numeral; a check at each numeral's instance is a change of the checker's numeral coercions that no probe measured. Home: with R-1131.
- **R-996** (the code generator's method order follows identity hashes): it changes bytes, not answers; no site is traced, and its test compares two compiles' bytes. Home: the code generator's medium rows.
- **The export rule's note for method declarations** (no row): the note's remark that its rule also applies to method declarations; the compiled export check matches a trait's members header for header (`ExportChecker.scala:844-871`), and no run shows what either path does with a wider method that an interface's narrower one asks. Home: a probe of that case, then the method sentence's revision (fork E1).
- **R-448** (a reference to an overloaded name as a value crashes the code generator): the third site that names an api declaration's method, a closure class named by its arrow, whose repair is the class loader's naming (`reviews/export-rule-616-dispatch-way-2026-12-07.md`, section 3.3, item 3). Home: the code generator's medium rows.
- **R-1106 and R-1230** (`override` with static parameters refused by the code generator): bridges for generic methods, which reach a closure finder, and a duplicate signature at some instances: a design of the code generator's bridges that no probe measured.
- **R-594** (a generic functional method with `self` second dies): not located; its first site is a guess (`CodeGen.functionalMethodWrapper`). Home: with R-724's area after rung M.
- **R-1152** (`QQ`'s `asRR64` divides two infinities): `CONTESTED`; how a `QQ` rounds into `RR64` the specification does not say, and the row is unreproduced.
- **R-1161** (`Array2`'s `shift` at the unsized type): its fix chooses the declared type of `shift`, a sized result or the subscripts on `Array`, which the row leaves untried.
- **R-368's public half** (an unmapped public method refuses the whole import): skipping such a method, or refusing it only where a program binds it, is a choice the record does not settle; R-1250, its message, is rung M's.
- **R-1164** (two `_` names in a `typecase` pattern stop the run): the specification says nothing of `_` in a pattern (its row's citation is `silent`; F-417 states the binding by position as a fact and names this stop as R-1164's, and gives as a brief's default only a non-tuple pattern's one name bound to the whole value); whether `_` binds no name there waits for a word.
- **R-700** (`LinearCongruential` wraps before it reduces): computing the step in `ZZ` and narrowing back into the generic `N` has several ways, a bound on `N`, an object at `ZZ64` only, or a conversion per type, that the record does not settle; the library builds it only at 2^48, where it is right.
- **R-66** (Fortify's rendering of `M1`): Fortify, off the revival's path by P-11.
- **R-1117** (the APL base passes a function to `fill`): the APL sub-language, closed by P-10, and a fix in a file under `explorations/`. For the coordinator: `tabulate` for `fill` at `explorations/apl/base/AplCore.fss:52`, `:54`, `:77`, `:350`, `:1053`, `:1071` and in the rung programs that the row names.
- **R-357** (`IntMap`'s api clause): it waits on R-354's part (a), a medium change of the checker's `comprises` check.
- **R-327** (`library_tests/ChooseTest3.fss:125`): no `.test` file names the team's file, and whether to gate it is a choice the record does not settle.
- **R-878** (a program named like a library component): its test would be a program whose component has a library component's name, which in a test folder could stand in for the library's component in other tests' runs; where it can stand is not settled.
- **R-384** (walk stringifies a rejected candidate's self argument): the message is discarded, so only a run's time shows the fix, and no gated test asserts a time.
- **R-125** (a `property` after a method): properties are not built (R-122); with the ordering check's clause dropped, the program still stops with a raw Java error, so no test can pass first; it goes with R-122.
- **The compiled run of three promoted tests and step 7's filter** (climb batch 37b's steps due, step 3): a tool under `explorations/`, done since this record was drafted; the one program left off the list, `TypecaseTypeOnlyElementWalk.fss`, fails compiled for R-1258, which rung M takes (section 8).

## 6. How it is run

The batch runs on the workflow of climb batches 22 to 37b: `coordinator/climb-batch-workflow.js` and its manual. Section 4 is each worker's brief word for word; section 1 holds the rest of the manifest.

### The generator

`compile-ladder/plan-38/manifest/` is made from `compile-ladder/plan-37/manifest/` for this record: `lists38.py` holds the briefings of section 1, `gen38.py --run 1|2|3` writes a run's block from the record, and `check38.js --run 1|2|3` checks the block in a scratch copy of the script and, with `--write`, splices it.

- run 1: `BATCH` `38`, the folder `compile-ladder/climb-batch-38/`, the rungs K, W, G, L in that order; run 2: `BATCH` `38b`, `compile-ladder/climb-batch-38b/`, the rungs O, T, V, M; run 3: `BATCH` `38c`, `compile-ladder/climb-batch-38c/`, the rungs D, C, E;
- no `landsOnlyWith`;
- the briefings and checks of section 1, with their reasons; no key holds a backtick, a backslash or a double quote;
- no rung declaring a count, a crash or a move;
- W, G, V, M and E `STAGE_BLIND`; K, L, O, T, D and C naming the two stages in a step of their sections, K, O, T, D and C with the checker's timing;
- section 4's characters: ASCII only.

### What every agent reads first

**Run 1.** This run is climb batch 38, the first of the three runs of the record CLIMB-BATCH-38.md: the list that climb batches 36 to 37b left for the batch after, the fixes that the decision on ties asks (P-181), and the small defects left, each rung one area of the tree. Its rungs:

- K, the checker under P-181: ties, imports and a numeral's brackets;
- W, walk's load check of generic methods;
- G, the compiled one library's walls;
- L, the one library's apis and the front end.

A request that stands before your brief and does not name your rung is not yours to act on, and it goes into no result of yours. If work of your own role on this rung exists when you start, an earlier launch of your role worked this rung: read the branch's log and the uncommitted files, run nothing again whose log is whole, and say in your report that two launches worked the rung. Each rung holds four to seven rows, most of them a medium fix with its way known: take them one at a time, each with its test first, failing on the base, and its own commit, and report a row that turns out not to be small instead of widening its fix. A test file that you write holds one comment line, which says what the test checks. No two rungs edit one file of the code, the library or the tests; W edits Appendix I of the specification at its own lines, K only at a sentence its grep finds, and L three lines of its overview, as each section says. K and L run the count stage and the distance stage once, K with the checker's timing; W and G run neither. No rung runs the team demos or the microGPT checks: the gather runs the demos on the merged tree, and the commit stage the microGPT quick checks, which stay 7 of 7; microGPT and its helper files change no line. For each reserved point of a rung's section, the rung's skeptic runs one program on the base's code and on the rung's, whatever the worker's report says. The gather applies the rungs in the script's order, expected K, W, G, L, and builds the specification once.

**Run 2.** This run is climb batch 38b, the second of the three runs of the record CLIMB-BATCH-38.md, after climb batch 38, which landed rungs K, W, G and L. Its rungs:

- O, the checker's overriding, object expressions and export check;
- T, the checker's typing of expressions;
- V, walk's overrides and imports;
- M, the code generator's object methods, fields and frames.

A request that stands before your brief and does not name your rung is not yours to act on, and it goes into no result of yours. If work of your own role on this rung exists when you start, an earlier launch of your role worked this rung: read the branch's log and the uncommitted files, run nothing again whose log is whole, and say in your report that two launches worked the rung. Each rung holds six or seven rows, most of them a medium fix with its way known: take them one at a time, each with its test first, failing on the base, and its own commit, and report a row that turns out not to be small instead of widening its fix. A test file that you write holds one comment line, which says what the test checks. No two rungs edit one file of the code, the library or the tests; O, V and M edit Appendix I of the specification, each at its own lines, as its section says. O and T run the count stage and the distance stage once, with the checker's timing; V and M run neither. No rung runs the team demos or the microGPT checks: the gather runs the demos on the merged tree, and the commit stage the microGPT quick checks, which stay 7 of 7; microGPT and its helper files change no line. For each reserved point of a rung's section, the rung's skeptic runs one program on the base's code and on the rung's, whatever the worker's report says. The gather applies the rungs in the script's order, expected O, T, V, M, and builds the specification once.

**Run 3.** This run is climb batch 38c, the third of the three runs of the record CLIMB-BATCH-38.md, after climb batches 38 and 38b, which landed rungs K, W, G, L, O, T, V and M. Its rungs:

- D, a compiled call dispatches over every visible declaration, and names an api's wider declaration where the api's cover drops the one it chose;
- C, the checker reads a conditional parent only where its where clause holds, refuses a reference object below a value trait, and reads an abbreviated array type in an extends clause;
- E, walk's evaluator and where clauses, and the specification's export rule.

A request that stands before your brief and does not name your rung is not yours to act on, and it goes into no result of yours. If work of your own role on this rung exists when you start, an earlier launch of your role worked this rung: read the branch's log and the uncommitted files, run nothing again whose log is whole, and say in your report that two launches worked the rung. Each rung holds four to six rows: take them one at a time, each with its test first, failing on the base, and its own commit, and report a row that turns out not to be small instead of widening its fix. A test file that you write holds one comment line, which says what the test checks. No two rungs edit one file of the code, the library or the tests; E alone edits Appendix I of the specification, at its own lines, as its section says. E also revises the export section of the specification's chapter on components; D lists the sentences of Appendix I that its fixes make false, and the gather corrects them. D and C run the count stage and the distance stage once, with the checker's timing; E runs neither. No rung runs the team demos or the microGPT checks: the gather runs the demos on the merged tree, and the commit stage the microGPT quick checks, which stay 7 of 7; microGPT and its helper files change no line. For each reserved point of a rung's section, the rung's skeptic runs one program on the base's code and on the rung's, whatever the worker's report says. The gather applies the rungs in the script's order, expected D, C, E, and builds the specification once.

### Before the launch

The coordinator, for run 1:

1. **The curator's go** for the batch: none is given in advance (the planner's brief, item 5). The Fable review of this record comes before it (`references/batch.md`, "The go").
2. **The check of this record by a fresh reader on Fable,** its changes in place.
3. **The generator** for `--run 1`, its checks and the splice, as the manual's "Before the launch", step 4, gives them; the keys checked with `python3 -B explorations/compile-ladder/plan-38/manifest/lists38.py --run 1`. The base is `main`'s head after that commit. At the planner's commit, `lists38.py` gives "bad lists 0" for all three runs; `gen38.py --run 1`, `--run 2` and `--run 3` each write their block; and `check38.js` on each in a scratch copy gave two problems, both of the gate's comparand (step 5), which `72bb0f818` has since fixed; run `check38.js --run 1` again after this record's check, since D's briefing gained `ledger:1257`. At the record's second check, V's and D's briefings gained F-433, M's `ledger:1258`, F-417 and R-1258's site, and C's `ledger:1259`, "Value Traits" and `checkDeclComprises`; `lists38.py --run 1`, `--run 2` and `--run 3` each give "bad lists 0" on `main`. `gen38.py --run 1` stopped there on a multiplication sign that the first check had put in K's step 5, outside ASCII, now spelt out; after it, `gen38.py` wrote each run's block into a scratch folder (`OUT38`), and `check38.js` gave run 1 "problems: 0" and runs 2 and 3 one each, the gate's comparand, which names climb batch 37b's gate until the run before lands. At the amendment for P-182 (2026-12-07, `main` at `e83ef9f4b`), with D's, C's and E's briefings and sections changed: `lists38.py` gives "bad lists 0" for all three runs; `gen38.py --run 1`, `--run 2` and `--run 3` each write their block into a scratch folder; and `check38.js` gives run 1 "problems: 0" and runs 2 and 3 one each, the gate's comparand, as before. Run the generator and the check for each run again before its launch, and splice with `--write` then.
4. **The base build** at that base, outside the main tree (the manual's step 2), and its trial seed (step 3).
5. **The gate's comparand:** done since this record was drafted. `last_landed_summary` took the first `summary.txt` in the newest commit that touched any, and `7fb5e256d` (the row citations' rewrite of 2026-12-02, 736 files) touched climb batch 12's among others, so it named climb batch 12's gate, not 37b's. `72bb0f818` (2026-12-05) made it read added files only (`--diff-filter=A`, `explorations/coordinator/tools/gate-functions.sh:59-63`), and it names `compile-ladder/climb-batch-37b/gate/summary.txt`.
6. **The disk:** 10 GiB or more free for four rungs, with the base build on the disk. 7.92 GiB were free at the planner's reading, 7.51 GiB at this record's check and 7.24 GiB at its second: about 3 GiB to free first, from the main tree's old scratch under `tmp/` (landed batches' gates and gathers, about 2.8 GiB) and `/home/user/fortress-skills-1204b`; never `/home/user/fortress-transcripts-blinded`, the transcript backup (the `cloud-container` skill); `git status --porcelain` empty in the main tree.
7. **The launch from a turn that no message of the curator's started,** a check-in's turn.
8. **Check-ins** for about 7 hours, 45 minutes apart; the check-in file `<scratchpad>/batch38/checkins.txt`.

For run 2, after run 1's landing and its post-batch review: sections O, T, V and M and "The rule the rungs keep" read again against the landed tree, with what run 1 changed in their files (O's `OverloadingChecker.scala`, which K edited; T's `Functionals.scala`, which K edited; V's `OverloadedFunction.java` and `Constructor.java`, which W edited; M's `CodeGen.java`, which G edited) and Appendix I's lines that O, V and M cite, which W's edits moved; the gate's comparand; any row of run 2 that run 1 closed or rewrote; the steps that run 1's review routes to a rung of run 2, folded into its section; a base build at run 1's landing; the generator's block for `--run 2`, checked and spliced; then steps 6 to 8 with 10 GiB free and check-ins for about 6 hours. For run 3, after run 2's landing, the same for D, C and E (D's `CodeGen.java` and `OverloadSet.java`, which M edited, `STypesUtil.scala` and `ExportChecker.scala`, which O edited, and `Library/FortressLibrary.fsi`, which L edited; C's readers, which O's edits of `OverloadingChecker.scala` touch; E's `changes.tex` line and the export section of `source-code.tex`), with R-1098, R-1265 and R-1266 read again against what runs 1 and 2 changed, 8.5 GiB free for three rungs and check-ins for about 7 hours.

### The launch arguments

`Workflow({scriptPath: 'explorations/coordinator/climb-batch-workflow.js', args: {base: '<the full hash of main after step 3>', baseBuild: '/home/user/fortress-base38'}})` for run 1, and the same with each run's base and base build for runs 2 and 3. The arguments of each are kept byte for byte.

### The gate, and what it should show

The comparands for run 1 are climb batch 37b's, in `compile-ladder/climb-batch-37b/gate/`, its figures read there before the launch: 3,834 tests in 65 suites, none failing, among them `CompilerJUTest` 1,890, `OneLibraryJUTest` 68, `OtherCompilerJUTest` 263, `LibraryJUTest` 86, `ParserJUTest` 188, the four system shards 925 and `SpecDataJUTest` 130 (`summary.txt`); 24 atomic programs, 72 of 72 runs `PASS`; the count 0 and the distance 0, each with `#crash none` (`checker-count.txt`, `distance.txt`); microGPT's quick pair 7 of 7 each. Step 7 judges each program of its list by the program's own verdict and has no comparand (P-103); at that gate it listed 296 programs, 293 passing and 3 gone, the three promoted tests of section 5, of which `a46708ebd` has since put two back on the list; the third, `TypecaseTypeOnlyElementWalk.fss`, stays off for R-1258, rung M's in run 2. Since that gate, five commits changed the tests: `a2fdc0b4b` deleted one walk test, and `3b4d8cfef` added four compiled, one one-library, two parser and four walk expected failures, so each of those tracks counts more tests than its comparand.

- `testFast`: the compiler track gains K's, G's tests and promotions; the onelibrary track G's and L's; the parser track L's two promotions.
- `testSystem`: W's and L's walk tests and promotions.
- The atomic runs: unchanged, the script's two lists as climb batch 37b leaves them.
- Step 7, the interpreter's suite on the compiled path: no rung declares a program leaving its list; a test that a rung adds to `tests/` and that passes compiled joins it.
- The checker count: 0; the distance: 0, `#crash none`; reported, never red.
- The team demos at the gather. microGPT's quick pair at the commit stage, 7 of 7 each.
- For run 2 the comparands are run 1's gate. `testSystem` gains V's walk tests and promotions; `testFast`'s compiler track O's, T's and M's tests and promotions, and its onelibrary track T's and M's.
- For run 3 the comparands are run 2's gate. `testSystem` gains D's walk twin and E's tests and promotions; `testFast`'s compiler track D's and C's tests and promotions.
- Since the amendment for P-182, run 3's onelibrary track gains too: D's promoted run tests, as `OneLibraryRunHalf`, and C's test of R-1260; the gate's comparison raises that track in every run.

### The ledger

New rows go into the ledger only through `ledger.py add`, by the gather.

- **Run 1, closed:** 1136, 1145, 1144, 1142, 1150 and 579 (K); 780, 1139, 1133 and 1134 (W); 1138, 1137, 1149, and 643 and 1140 where their tests pass (G), each traced program of step 7 added; 1159, 1167, 1168, 1254, 1255, 1160 and 1120 (L).
- **Run 2, closed:** 1094, 1107, 1108, 570, 1097 where its test passes, and 770 (O); 1156, 1128, 1165, 1162 and 837 (T), R-1151 rewritten; 1109, 1123, 1126, 760 where its test passes, 1146, 1147 and 744 (V); 724, 1104, 1158, 1166, 1250 and 1258 (M).
- **Run 3, closed:** 1098, 1266, 1141, 1265 where its test passes, 1143 and 1257 (D); 1240, 1252, 1259 and 1260 (C); 1163, 1105, 1157, 1248, 1256 and 1247 (E).
- A row that its rung reports not small stays open, with the rung's whole new line.

### After the landing

- **PLAN:** phase 4's line for each run, and "Next"; the list for the batch after, on climb batch 36's line, cut to what this batch leaves.
- **The review queue:** consequential forks only, by the queue's head; this record has none.
- **The post-batch review** of each run.
- **The coordinator's tools:** after run 2, one run of step 7's runner on `TypecaseTypeOnlyElementWalk.fss`, back on the list if rung M's fix of R-1258 lets it pass (section 8); R-1117's `fill` (section 5).

### For the record-landing workflow

No rung edits a FACTS or POSITIONS entry. After each run, these name a closed row as open or state a departure that the run removes:

- **After run 1:** F-408 (K, R-1136, R-1145: "takes them in the order of their places"); F-429 (K, R-1142, R-1150: what the No Duplicates Rule reads); F-405, F-26, F-257 and F-174 (W, R-780, R-1139, R-1133, R-1134); P-45 (W, R-780: "and stops at an extending object's first instance on such a pair in a generic trait"); F-396 and F-34 (G, R-1137, R-1138, R-1149, R-643, R-1140); F-285 (L, R-1159); F-383 (L, R-1160: what the harness counts at load).
- **After run 2:** F-225 (O, R-1094) and F-394 (O, R-1094, R-1097); F-88 (O, R-1107, R-1108); F-80 (O, R-570); F-380 (T, R-1156); F-396 (T, R-1151, its agreeing cases); F-400 (V, R-1109); F-405 (V, R-1123, R-1126, R-744); F-242 (V, R-744); F-433 (V, R-744); F-429 (V, R-1146, R-1147); F-399 (M, R-724); F-268 (M, R-1158); F-417 (M, R-1258: its compiled sentence on the names that `forTypecase` binds).
- **After run 3:** F-408 (D, R-1143: the call that the code generator writes from the head); F-433 (D, R-1257); F-390 and F-396 (D, R-1098: a compiled `println` of a number against the one library, "where the rule that decides the repair is open", which P-182 has since decided); F-381 (D, the test `XXXOneLibraryRunHalf.test` that it promotes); P-182 (D, R-1098: "A compiled call that names an api declaration whose component meets it only by a wider one dies today"); F-255 (C, R-1240, R-1252); F-268 (C, R-1260); F-363 (E, R-1163); F-369 (E, R-1105); F-39 (E, R-1157); F-253 (E, R-1247).

P-181, P-180, P-151 and P-37 stay true; P-45 does not after run 1, nor P-182's sentence on R-1098 after run 3 (above).

### For the skill writer: the passages of `fortress-repo` this batch makes false or needless

The batch writes no skill text. After each landing, the record-landing workflow's skill writer removes or rewrites these passages, each as on `main` at `67c779b2c`, after the skill's updates for climb batches 36b, 37 and 37b; the writer finds each by its words.

- After run 1: `references/interpreter.md`, "What walk checks", the first of walk's departures: "At load, it does not check two functional methods of a generic trait or object on their declared domains ... (ledger R-780)." Goes (W). `references/tests-writing.md`, "Where a test goes, and how it passes", the refusal at load: "A failure while the top-level variables are initialised, or a static error of a phase after the parse and before the run, such as the disambiguator's, counts as a refusal." Once the harness counts the syntax check's refusal too, its "after the parse" goes (L, R-1160).
- After run 2: `references/revival-changes.md`, "Traits and objects": "In a departure, the checker also reads the intersection where an object redeclares an abstract dotted method of `T` at the same parameter types (R-1094). There the intersection is the object's own type, so the two declarations have one domain, and the checker accepts them only with the same return type. So it refuses a narrower return type in the object, which the rule accepts and walk runs." Goes (O); its workaround left at climb batch 37's landing. `references/compiler.md`, "The checker's gaps", the Return Type Rule's bullet: its sentences on an object expression's getter (R-1097) and on R-1094 go, where rung O closes them (O). `references/compiler.md`, "What the compiled path cannot compile yet": "Where a tuple's element type, or an arrow's parameter or result type, there is itself a tuple or an arrow type, as in `Holder[\((String, ZZ32), ZZ32)\]`, the code generator crashes (ledger R-1158)." Goes (M).
- After run 3, each as on `main` at `e83ef9f4b`: `references/compiler.md`, "What the compiled path cannot compile yet": "Against the one library, a compiled `println` of a number or a boolean fails with 'NoSuchMethodError', where walk runs it (ledger R-1098). Write no such `println` in a one-library run test. A test of it is an `XXX` test that names the row (`tests-writing.md`)." Goes (D, the strike and R-1098's repair). The same section, its sentences on an abbreviated type in an `extends` clause: "With one there, the checker refuses the declaration on either library: `object O extends Holder[\RR64[3]\]` gives 'Type O excludes Holder but it extends Holder.' (ledger R-1260). Write the type in full, as `Array1[\RR64,0,3\]`, and compile against the one library." Goes where rung C closes R-1260 (C).

## 7. Files cited, with their links

- Records: [POSITIONS.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/POSITIONS.md), [FACTS.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/FACTS.md), [PLAN.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md), [the review queue](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/review-queue.md), [the gap ledger](https://github.com/palimondo/fortress/blob/main/explorations/fortress-gap-ledger.md), [CLIMB-BATCH-37.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/CLIMB-BATCH-37.md), [the planner's brief](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/plan-38/planner-brief.md), [the tie-rule review](https://github.com/palimondo/fortress/blob/main/explorations/reviews/tie-rule-2026-11-24.md), [the rows filed by reading, run](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/process-engineering/rows-by-reading-run-2026-12-04.md), [climb batch 36's review](https://github.com/palimondo/fortress/blob/main/explorations/reviews/batch-36-review.md), [36b's](https://github.com/palimondo/fortress/blob/main/explorations/reviews/batch-36b-review.md), [37's](https://github.com/palimondo/fortress/blob/main/explorations/reviews/batch-37-review.md), [37b's](https://github.com/palimondo/fortress/blob/main/explorations/reviews/batch-37b-review.md), [climb-batch-workflow.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/climb-batch-workflow.md), [item 616's probes](https://github.com/palimondo/fortress/blob/main/explorations/reviews/export-rule-616-probes-2026-12-07.md), [the dispatch-way note](https://github.com/palimondo/fortress/blob/main/explorations/reviews/export-rule-616-dispatch-way-2026-12-07.md), [its probe programs](https://github.com/palimondo/fortress/tree/main/explorations/reviews/evidence/export-rule-616).
- Code: [Functionals.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala), [Misc.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala), [OverloadingChecker.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala), [CoercionOracle.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/typechecker/CoercionOracle.scala), [ExportChecker.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala), [Thunker.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Thunker.scala), [TypeAnalyzer.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala), [STypesUtil.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala), [CodeGen.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java), [OverloadSet.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java), [StaticChecker.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java), [TypeNormalizer.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/compiler/typechecker/TypeNormalizer.java), [FortressMethodAdapter.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java), [OverloadedFunction.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java), [Constructor.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java), [Evaluator.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java), [MayNewlineHeader.rats](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/parser/MayNewlineHeader.rats), [SyntaxChecker.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java), [FileTests.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java), [PureList.fsi](https://github.com/palimondo/fortress/blob/main/Library/PureList.fsi), [FortressLibrary.fsi](https://github.com/palimondo/fortress/blob/main/Library/FortressLibrary.fsi), [QuickCheck.fsi](https://github.com/palimondo/fortress/blob/main/Library/QuickCheck.fsi).
- Specification: [overloading.tex](https://github.com/palimondo/fortress/blob/main/Specification/advanced/overloading.tex), [source-code.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic/components/source-code.tex), [trait-parameters.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic/trait-parameters.tex), [try.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic/expressions/try.tex), [typecase.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic/expressions/typecase.tex), [functions.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic/functions.tex), [conversions-coercions.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic/conversions-coercions.tex), [aggregate.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic/expressions/aggregate.tex), [changes.tex](https://github.com/palimondo/fortress/blob/main/Specification/appendices/changes.tex).

## 8. For the coordinator: two lists

### The rows found stale, or whose text is wrong

- **The gate's comparand, before any launch** (not a row): `explorations/coordinator/tools/gate-functions.sh:59-63`, `last_landed_summary`, printed `explorations/compile-ladder/climb-batch-12/gate/summary.txt` on `main` at `0920e46a3b` (`bash -c 'source explorations/coordinator/tools/gate-functions.sh && last_landed_summary'`), since `7fb5e256d` edited that file last among the summaries. Fixed in `72bb0f818` (`--diff-filter=A`): it names climb batch 37b's (section 6, "Before the launch", step 5).

- **R-1250** (the wrapper generator's message): the rows-by-reading run lists it and R-368 as citing no run and not saying "by reading" (`rows-by-reading-run-2026-12-04.md`, "Which rows"); both rest on `FortressMethodAdapter.java:257-302` by reading. Rung M's test runs it first.
- **R-1140** (a failing `assert` under the one library): reproducer `none`, seen at climb batch 36's gate, 'not traced further'; three batches have since changed the one library's run-time classes. Rung G writes its test first and finds whether it still shows.
- **R-1151:** its reproducer, `tests/sequivTest.fss`, is a walk test that passes; the defect shows only at the gate's step 7 under the one library, so no gated test fails for it. Rung T's test is its reproducer after.
- **R-1247:** its notes say "No gated form holds it: an `XXX` test of a refusal passes only on a clean run". A gated form exists: the call in a top-level variable's initializer, which the harness counts as a refusal at load (`tests-writing.md`; `FileTests.java:870-885`), with `load_exception_contains=Cannot unify`; rung E writes it.
- **R-1256's test, `tests/XXXWhereBoundFunctionCallWalk.test`:** its key `load_exception_contains=Ob must subtype A` stands on a call in `run()`, which the harness counts after load; once walk refuses the call, the `XXX` test turns red as it should, but the promoted test cannot pass in that form. Rung E moves the call.
- **R-1164:** its spec citation is `silent`; F-417 states the binding by position as a fact, and as a brief's default the curator has not decided only a non-tuple pattern's one name bound to the whole value; a word on `_` in a pattern settles it.
- **The skill's stale passages of climb batches 37 and 37b** (R-839, R-842, R-889, R-1043, R-1074, R-1075, R-1019, R-1024, R-1103 and R-1135, each a closed row named as open): gone since the late skill updates of climb batches 36b, 37 and 37b (`git log --oneline 13cf5acb8..67c779b2c -- .claude/skills/fortress-repo`), so run 1's "What every agent reads first" lost its sentence on them at the record's second check. R-1098's passage, now `references/compiler.md:59`, goes after run 3, which takes the row (section 6, "For the skill writer").
- **The gate's step 7 and its filter** (climb batch 37b's steps due, step 3): at the planner's reading, `tests/AsIfTupleWalk.fss`, `PostfixAfterExponentiation.fss` and `TypecaseTypeOnlyElementWalk.fss` were not on `compile-ladder/gate/suite-compiled.tsv`, and `explorations/coordinator/tools/suite-compiled/run.sh` read `--diff-filter=AM`, so step 7 would have tried none of the thirty tests that run 1 promotes by `git mv`. Done since: `193be9b97` reads `--diff-filter=AMR` (`run.sh:45`), and `a46708ebd` put `AsIfTupleWalk.fss` and `PostfixAfterExponentiation.fss` back on the list (`suite-compiled.tsv:22`, `:151`). `TypecaseTypeOnlyElementWalk.fss` stays off it: that run failed it under both libraries, 'NoClassDefFoundError: TypecaseTypeOnlyElementWalk$s', now R-1258, which rung M of run 2 takes; after run 2's landing, one run of the runner on it, and put back if it passes.
- **`tests/XXXOprParamMethodWalk.fss` on step 7's list:** rung E of run 3 renames it; the list's entry then reads it as gone.
- **R-1113** (a field's type follows the order of a bound's list): a P-181 case, a getter chosen by the order of `{ A, B }`, not on the list; its test exists (`compiler_tests/XXXGetterBoundOrderChecker`). Its fix chooses between the two getters' types or refuses the access as ambiguous: by P-181, the access with no most specific getter is a static error. A next batch's row (below).
- **F-390 and F-396** (found at the amendment for P-182): each says of R-1098 that the rule that decides its repair is open ("where the rule that decides the repair is open"; "where the rule that decides the repair, the export check's or the code generator's, is open"); P-182 decided it on 2026-12-07, before any run of this batch. After run 3 they change again (section 6, "For the record-landing workflow").

### The rows that would make a good next batch, by area

- **P-181's last cases:** R-1113 (the getter by a bound's order, `impls/Common.scala:69`, `:82`), with R-918 (the checker's Meet Rule against the library's operators) and R-237 (walk's own operator beside the library's, the walk half of R-1150).
- **The checker's numerals:** R-1131 and R-1132 once the switch-over's one build reads another component's coercions; R-1151's `QQ` case.
- **The code generator's bridges and overrides:** R-1106 and R-1230 with a probe of a bridge to a generic method's closure finder; R-594 after rung M's R-724; R-996 with a site traced.
- **Walk's `where`-clause variables and generic methods:** R-777 (a dotted call that breaks a method's `where` clause, beside E's R-1256), R-754, R-755, R-868, R-869, R-778; R-723, R-762, R-870.
- **The compiled one library's next walls:** whatever rung G's tracing of step 7's four programs files, with R-1161 once `shift`'s declared type is chosen.
- **The one library's apis against their components, after item 616's probes:** R-1263 (`String`'s `||` at tuples of four to six elements declared in the component and not in its api, so a compiled `println` of such a tuple dies) and R-1264 (the compiled export check accepts an unexported member that overloads an exported one), both filed on 2026-12-07 after this record was planned; rung L of run 1 and rung D of run 3 edit `Library/FortressLibrary.fsi`, which R-1263 cites, and list it among the open rows of their files (fork X3).
- **Small rows that wait only for a word:** R-1164 (`_` in a pattern), R-327 (whether to gate the team's `ChooseTest3.fss`), R-700 (the narrowing into `N`), R-368's public half.
