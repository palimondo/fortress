<!-- The combined post-batch review of climb batch 37b, run 2 of `coordinator/CLIMB-BATCH-37.md`, 27 small defects of the gap ledger in four rungs (W, walk's evaluator; L, walk's load checks, a coercion and a spawned thread; U, characters past U+FFFF and `ZZ`'s `CHOOSE`; N, the library's numbers and comparisons and Appendix I's citations), by a review worker reading only: each row fixed or left with its test against the decisions on record and the library's way; whether each fixed row was a defect by the team's intent, by `git blame` of the lines each fix replaced and the team's own words on them; each decision of a worker, a skeptic or the judge sorted; what the fixes let go in FACTS, the skill, the `XXX` tests and the ledger, with FACTS's characters before and after; the team's tests, the count's table and step 7; the misses, the briefing's use, re-measuring and the rungs' size; the cost in three spans, the process stop's among them; the routing; and a section for the curator that shows each task on small programs. -->
<!-- Base `39d7718690aa330a46633730e5804a5f20e4cfd6`; base build `/home/user/fortress-base37b`; launched 04:32:05.714 UTC on 2026-11-30 (the coordinator's Workflow call); run `wf_aefc0d66-39d`, 16 agents, rungs L and N killed by a process stop at 05:14:45 and relaunched at 05:15:47 on their worktrees; one ruling (N's judge), no repair; landed on `main` as W `6fdfb985db`, L `7ae58b5efe`, U `8eb16ab541`, N `c94f7cefc4`, the closes `05540014c6`, the gather's record `49908a8c1f`, the review's corrections `17b4485d90` and the gate's tables `d56b64bcb0` (08:22:17), pushed by the commit stage at 08:22:32 (origin's reflog) with no hold. Read against `main` at `eee4ca6110`, whose one commit after the landing is the post-mortem of row 932. Sources for the decisions: P-26, P-180, P-174, P-37, P-165; F-363, F-417 to F-421; the batch record's sections 1 to 6 and its forks X1 to X3, W1, L1, U1 and N1; the check before run 1's launch (`coordinator/climb-batch-37-review.md`); the post-mortem of row 932 (`coordinator/postmortem-2026-11-30-row-932/REPORT.md`, sections 1, 3, 4 and 7) and its audit of this run's plan (`.../evidence/audit-run2.md`); the run's journal and transcripts. The gate's results are cited as its agent returned them and as `compile-ladder/climb-batch-37b/gate/` holds them, and were not run again. The measures are `batch-measures.py`'s on the run's directory, `spend.py` over the live folders, and scratch scripts in /tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/scratchpad/batch37b/rev37b/ (copied from climb batch 37's review: calls_mod.py, agents.py, brief2.py, brief3.py, ef36.py, runs3.py, skill.py, usertext.py, taskrem.py, coordw.py, longcalls.py; new: blamehunks.py, factsrows.py, spans37b.py). Tokens are writes only (input plus cache creation, one count per message id). Besides reading, this review ran only those scripts, facts-extract.sh, `ledger.py count` (the two ledgers copied to the scratch folder), `uptime`, `df`, `date`, grep, sed, diff, git and the journal reads, which write nothing in the tree. It ran no build, suite, stage, JVM or Fortress program. -->

# Climb batch 37b, run 2: four of four rungs, 26 rows closed and row 579's `ZZ32` half, seven rows opened; one fix took out a rule the team meant in 2008, row 1006's, which P-26 settles by the team's later word, and no other fixed row shows a sign that the team meant its behaviour; a green first gate, the count and the distance 0, step 7 293 of 296 with three promoted tests dropped untried; a run of 3.14M in 3 h 51 min, 2 % under its estimate, about 82K and 9.5 agent-minutes a row; the process stop's killed launches 0.49M; no decision is consequential, though three entries reached his list, each settled by the record; FACTS grew by 5,135 characters while 26 rows closed

## What came up in this run

### 1. The landed changes against the decisions, rung by rung and row by row

Lines are `main`'s at `d56b64bcb0`, the merged tree. Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`. The gather applied W, L, U, N, the manifest's order; two files are shared, `Specification/appendices/changes.tex` and `explorations/compile-ladder/gate/suite-compiled.tsv`, each by L, U and N, and every hunk applied cleanly (`compile-ladder/climb-batch-37b/RECORD.md`, "The rungs applied, in order", "Conflicts"). The prelude, microGPT and the skill are untouched: `git diff --stat 39d7718690 d56b64bcb0 --` the prelude's six files, `explorations/run-c4/src` and `explorations/apl/mg` prints nothing, and its one line under `.claude/` is `.claude/settings.json`, the coordinator's allow rule `c455506e49` of 05:02, before the gather. Two test files that the batch changed exist at `a874948ac`, `tests/compoundArray.fss` and `tests/XXXNonValueOfValue.fss` (section 5).

**W, walk's evaluator: seven rows, seven closed (F-417 added; F-325 and F-368 rewritten). Fork W1 as the plan says, with one form more and one form less than its words.**
- **1006, fixed.** `tests/PostfixAfterExponentiation.fss` (promoted from `XXXPostfixAfterExponentiation`): `n^2!` is 1009 and `n^T!` 1103, the compiled path's values. `Evaluator.forOpExpr`'s postfix branch that refused an exponentiation operand, the comment sentence above it and the helper `isExponentiation` that only it called are deleted (`interpreter/evaluator/Evaluator.java:954-962` now). One form more: the helper also answered true for a postfix application, so a postfix operator after an unparenthesised postfix application is no longer refused either (the worker's REPORT.md, item 1, gives `x!!`); no row named that form and no test asserts it. One form less: fork W1 kept "the other two refusals of that rule"; the second, `:1255-1259`, refuses a postfix operator after a math primary's exponentiation, `a[1]^2!`, which the specification's rule does not name. The skeptic filed it as row 1163 with `tests/XXXPostfixAfterSubscriptPower.fss` (`4d2bcbbe53`). Section 2 weighs both against the team's intent.
- **1068, fixed.** `tests/TypecaseTypeOnlyElementWalk.fss` (promoted), with the skeptic's nested case `third(3, ("k", 4))` (`aa030d084d`). `forTypecase` binds a tuple pattern's names by position through `isTuplePattern`, `bindByPosition` and `bindNested` (`:1485-1517`, `:1554-1555`).
- **1065, fixed by the same edit.** `tests/TypecaseTupleArmMixedBinderWalk.fss:18` now asserts the element, `SEQV "s"`, where it pinned the whole pair. Whether the form `(first, ZZ32)` stands is row 1064 and review-queue item 592; the fix does not decide it, as the record said (`CLIMB-BATCH-37.md:485`).
- **1022 and 1024, fixed.** `tests/BlockArrayLiteralSize.fss` with its `.test` (`load_exception_contains=Type mismatch`) and `tests/ArrayLiteralLocalVar.fss`, both promoted. `LHSEvaluator.forLValue` refuses a block's literal of another size with `forVarDecl4`'s message and binds a `var` by `putVariable` (`interpreter/evaluator/LHSEvaluator.java:205-217`). Walk's suite then refused the team's `compoundArray` (W.reserved.1; section 5).
- **920, fixed.** `tests/AsIfTupleWalk.fss` (promoted). `BuildLetEnvironments.forLocalVarDecl` unwraps an `FAsIf` before its tuple test (`interpreter/evaluator/BuildLetEnvironments.java:105-106`), as row 919's rule asks.
- **119, fixed.** `tests/EnsuresWithoutProvidedWalk.fss` (new). `translateEnsures` desugars a bare `ensures` without a `provided` part (`interpreter/rewrite/DesugarerVisitor.java:1588-1601`). The checker's unbound `outcome` met on the way is row 1162, with `compiler_tests/XXXEnsuresOutcomeBound`.
- The specification: no sentence made false (W's grep of the seven rows and of Appendix I's effects). `STAGE_BLIND`: the four Java files are walk's; the skeptic checked the list against the diff.

**L, walk's load checks, a coercion and a spawned thread: six rows, six closed (F-418 and F-419 added; F-341 and F-367 rewritten). Fork L1 as the plan says.**
- **372, fixed.** `tests/CyclicTraitHierarchyWalk.fss`, `CyclicGenericTraitHierarchyWalk.fss` and `CyclicSelfInstanceTraitHierarchyWalk.fss`, each with `load_exception_contains=Cyclic type hierarchy`. `FTraitOrObject.visitTrait` keeps the traits on its path and raises the checker's message (`interpreter/evaluator/types/FTraitOrObject.java:244-265`). A generic pair that no object instantiates still loads (F-419).
- **761, fixed.** `tests/BoolStaticArgMethod.fss` (promoted). A new `NodeComparator.compare(BoolArg, BoolArg)` orders two `BoolBase` values, else 0, as `compare(IntArg, IntArg)` does (`nodes_util/NodeComparator.java:337-347`), and the team's commented-out call is restored (`:424`).
- **1135, fixed.** `tests/NumeralTypeBoundWalk.fss` and `NumeralTypeTypecaseWalk.fss`, with their `.test` files (promoted). `checkNumeralTypesWritten` gains `forStaticParam` and `forTypecaseClause` (`interpreter/evaluator/BuildEnvironments.java:1229-1239`). P-174's sentence that names row 1135 as a departure is now false (L.skeptic.1; Part 4).
- **1019, fixed.** `tests/GenericFunctionTopLevelVariableWalk.fss` with its `.test` (promoted). `Coercions.coerceToDeclared` returns `Fcn.received(ft, v)` (`interpreter/evaluator/values/Coercions.java:346`). Row 1036's two forms, an object's field and a declared arrow return type, stay.
- **938, fixed.** `tests/SpawnAbruptCompletionWalk.fss` (new), green at four threads through the harness and at one by a direct run. `SpawnTask` keeps the body's `RuntimeException` or `Error` and `result()` throws it (`interpreter/evaluator/tasks/SpawnTask.java:28-47`, `:64-72`). The row was rewritten before its close: `ready()` already answered `true` on the base.
- **1045, fixed.** The team's `tests/XXXNonValueOfValue.fss` is `NonValueOfValue.fss`, its `:18` respelled, with `NonValueOfValue.test` (`load_exception_contains=non-value subtype of value type T`) (L.reserved.1; section 5).
- The specification, each in the revision form: `changes.tex:2423-2426`, `:2725-2732`, `:5541-5545` (the skeptic's correction `c8dd72af50` made it a list again), the entry at `:6542` and the effect sentence `:6609-6611`; `basic/inference.tex:265-268`, `:512-515`; a `revival-supported` box beside the team's note in `basic/evaluation/parallelism.tex:16-22`; `fortress/preamble.tex:111-112`. Beyond the named files: `suite-compiled.tsv`, the two promoted names and the three cyclic programs.

**U, characters past U+FFFF and `ZZ`'s `CHOOSE`: six rows, six closed (F-420 added; F-314, F-316, F-323 and F-329 rewritten). Fork U1 as the plan says.**
- **925, fixed.** `tests/CharLiteralShortName.fss` (promoted). `CharLiteralContent` tries a hexadecimal code after the last short name (`parser/Literal.rats:446`).
- **924, fixed.** `tests/CharLiteralSupplementary.fss` (promoted) and `compiler_tests/CharLiteralSupplementaryCompiled`. A new `SupplementaryCharacter` production (`Literal.rats:459-461`) and `ExprFactory.makeCharLiteralExpr` by code point (`nodes_util/ExprFactory.java:687-712`).
- **872, fixed.** `tests/CharAsStringSupplementaryWalk.fss:6-7`, whose two asserts pinned the low 16 bits, now assert the whole character; `compiler_tests/CharAsStringSupplementaryCompiled`. `simpleChar.charToString` and walk's `FChar.getString` write `new String(Character.toChars(x))` at a valid code point (`nativeHelpers/simpleChar.java:16-21`, `interpreter/evaluator/values/FChar.java:97-102`).
- **915, fixed.** `tests/ConcatenateCharSupplementaryWalk.fss` (new) and its compiled twin; `simpleConcatenate.nativeConcatenateChar` (`nativeHelpers/simpleConcatenate.java:20-25`). Two plain asserts that pinned the defect are respelled to the whole character: `tests/NativeHelperFloatMixedWalk.fss:57-58` and `compiler_tests/NativeHelperFamilyFloatMixedCompiled.fss:74-75`.
- **927, fixed.** `tests/WriterCharSupplementaryWalk.fss` (promoted) and its compiled twin; `fileOps.jbwWriteChar` (`nativeHelpers/fileOps.java:105-111`).
- **887, fixed.** `tests/ChooseZZOutOfRangeWalk.fss` (promoted) and its compiled twin; `simpleArbitraryPrecisionArith.choose` answers 0 at `k < 0`, or `n >= 0` and `k > n` (`nativeHelpers/simpleArbitraryPrecisionArith.java:174-192`); a negative `n` stays review-queue item 333's.
- The specification: `changes.tex:5165-5167`. The three generated parsers are committed as the build wrote them, `parser/preparser/PreFortress.java` beyond the two named. The worker's sweep of 1,000 files read every literal alike but the rung's three tests, and the helpers' digests are equal below U+10000 and at invalid code points.

**N, the library's numbers and comparisons, and Appendix I: eight rows, seven closed and row 579's `ZZ32` half (F-421 added). Fork N1, with two fixes of the skeptic's beyond its words, one of them upheld by the judge.**
- **881, fixed.** `tests/DivRemDivModWalk.fss` (promoted), with the skeptic's three cases at a fixed width's edge. `Integral`'s `DIVREM` and `DIVMOD` (`Library/FortressLibrary.fss:786-791`, `.fsi:493-494`). The section's step-1 body for `DIVMOD`, `(self - self MOD b) DIV b`, raised `IntegerOverflow` where the pair fits, as for `ZZ32`'s least value `DIVMOD 3`; the skeptic's body (`933c2d5238`) steps the truncating quotient down by one where `MOD` and `REM` differ, the operators chapter's definition (`Specification/basic/operators/opr-overview.tex:139-140`, `:155`).
- **579, half fixed.** `one_library_tests/OneLibraryIntegralBrackets`: the api's `Integral` states `|\self/|`, `|/self\|` and `round` (`Library/FortressLibrary.fsi:509-511`). A numeral's brackets, `truncate` and `even` are still refused against the one library, 'Ambiguous coercion', a checker gap; the row is rewritten to that half with `one_library_tests/XXXOneLibraryIntegralNumeral`.
- **456, fixed.** `tests/ExclusionRemainderRungH.fss:24`, `:25`, `:29`, `:30` and `:55` now assert the answers that agree with `<`; `LessThan`'s and `GreaterThan`'s `CMP` (`Library/FortressLibrary.fss:189`, `:201`).
- **457, fixed.** `tests/LexicoUnorderedWalk.fss` in place of `XXXLexicoUnorderedRungH.fss`; `LEXICO` at `Unordered` in `TotalComparison` and `EqualTo` (`.fss:179`, `:215`; `.fsi:137`, `:170`).
- **140, fixed.** `tests/StrToFloatWalk.fss` (new). `strToFloat` strips a leading sign and sums at `ZZ` (`.fss:4873-4885`). The skeptic's `aa58ca3ef1` reads a leading `+` too, which fork N1 does not name; contested, and the judge upheld it (`compile-ladder/rung-library-numbers-comparisons/JUDGE.md`).
- **332, fixed.** `tests/MaybeIsNothingWalk.fss`; `getter isNothing(): Boolean = NOT self.holds` (`.fss:1833`, `.fsi:1081`).
- **431, fixed.** `tests/GenZZPerturbWalk.fss`; `perturb(obj RSHIFT 32, ...)` (`Library/QuickCheck.fss:322`).
- **905, fixed, no test** (Appendix I's prose): 24 citations name the declaration and file in place of lines (N's REPORT.md, "Citations rewritten (row 905), before and after").
- Met on the way: row 1166, a compiled `try` that ignores a pair-valued call fails the JVM's verification, with `one_library_tests/XXXOneLibraryTryIgnorePair` and its link test. The integer chapter's `IntegerDivisionByZero` against the library's `DivisionByZero` is row 792's, already held.

**The rows that turned out not to be small.** One: row 579's numeral half, a checker gap beyond the api, left open with its new line (fork X3). Row 1006 landed one form narrower than the 2008 rule it removes (row 1163) and one form wider than its row (the postfix after a postfix application).

**What the two paths still do differently after this run.**
- A postfix operator after a subscripted element's power, `a[1]^2!`: compiled, it runs; walk refuses it (row 1163).
- `outcome` in an `ensures` clause: walk binds it; the checker refuses 'Variable 'outcome' not found' (row 1162).
- A `typecase` tuple pattern that nests a tuple at an element of static type `Any`: walk takes it; the checker calls it unreachable (row 1165). Two `_` in one tuple pattern stop walk, 'Redefinition of Var/value _' (row 1164).
- A `try` that ignores a pair-valued call with a `catch` of `DivisionByZero`: walk runs it; compiled, its class fails verification (row 1166).
- Against the one library, the checker refuses `Maybe`'s `getDefault` (row 1167), the `QuickCheck` component (row 1168), and a numeral's brackets, `truncate` and `even` (row 579); walk runs each.
- A method over a `bool` static argument: walk now loads it; the compiled checker still stops (row 764). A spawned thread: walk defers its exception; the compiled path compiles no `spawn` (row 82). `DIVREM`, `DIVMOD` and `strToFloat`: the one library has them; the prelude has none until the switch-over (P-37), and compiled `strToFloat` dies against the one library (row 1149).
- Now the same, where the base differed: `n^2!` is 1009 on both; a `typecase` tuple pattern binds by position on both; a character past U+FFFF is one code point on both; `ZZ`'s `CHOOSE` out of range is 0 on both; a cyclic hierarchy and a numeral type as a bound or a `typecase` arm's type are refused on both, walk at load; a typed top-level variable of arrow type takes the generic function's instance on both.

### 2. Whether each fixed row was a defect, by the team's intent

**How it was read.** For each rung's commit on `main`, `blamehunks.py` blamed on the commit's parent every line that a hunk replaced; a line whose commit is an ancestor of `a874948ac` is the team's (here each such line blames to `^5a68404fdf`, the conversion's cut of 2012-07-19, so no later commit touched it), any other the revival's. The parent equals the base in every file a rung edits: the 14 commits between them touch none of those files. Then the team's commit messages on those lines, their comments, the api's text and the library's pattern beside them. Pure additions replace no line.

**The answer.**
- **The team meant it: row 1006 alone, and only in its earlier word.** The deleted branch, its comment sentence and the helper are the team's (`a874948ac:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:833-840`, helper `:790`), and Sukyoung Ryu's commit `db28b3291e` of 2008-01-17 states the rule they build: "It is a static error if an exponentiation is immediately followed by a non-expression element. For example, a^b! and a^b^c." Her `d115a03b46` of the same day states its second case: "It is a static error if an exponentiation is immediately followed by a postfix operator. For example, f(x)^y+." The team's later word says otherwise: the specification's sentence, "a static error if an exponentiation is immediately followed by a subcripting or an exponentiation" (`Specification/basic/operators/juxtameaning.tex:150-151`), in the tree from `0f49d86983` (2009-11-06); the compiled checker's `exponentiationStaticCheck`, "Check for ^ followed by ^ or ^ followed by [], both static errors" (`scala_src/typechecker/impls/Operators.scala:207-224`), present from `9ac5af5401` (2011-12-05); and the 2012 restart's same sentence (`Documentation/Specification/Prose/Language/Operators/juxtameaning.tick:149-150`). P-26 settles the pair: "The team's later decision wins over its earlier one, in a text or in code ... Code counts as a decision where the team ... stated its rule in a commit message, a comment or the checker ... 'Later' is the date of the team's work on the point at issue." So the coordinator's reading of the dates (the post-mortem's note) rests on a decision on record, and the landed change agrees with it for the form it names: it deletes the 2008 branch and its comment sentence, and keeps both the `f(x)!` sentence and the specification's own refusal (`Evaluator.java:1247-1250`).
- **What row 1163 means for it.** The 2008 rule stood in two places and a helper. The batch took out the operator expression's branch and the helper; it left the math primary's refusal (`:1255-1259`, the team's, `d115a03b46`'s second case). So walk now holds the later word for `n^2!` and the 2008 word for `a[1]^2!`, two readings of one rule. Row 1163 is the same question as row 1006 with the same dates, so P-26 answers it the same way. W.skeptic.1's default on his list, "the refusal goes", is right; its ground should be P-26 and these dates, not P-180 alone, which says only that a defect is fixed and is the reading the post-mortem faults (`postmortem-2026-11-30-row-932/REPORT.md`, section 4). The helper's second refusal, a postfix operator after a postfix application, is `db28b3291e`'s own (its first text, `isExponentiation` answering true for `^` or a postfix operator), and the later word does not refuse it either, so it goes by the same reading; but no row named it and no test pins it (Part 1, finding 2).
- **Not established: none.** Row 1065 comes nearest, and the doubt is not about intent: the team's own compiled test binds a tuple pattern by position, `typecase (3, 4) of (x, y) => println x` (`a874948ac:ProjectFortress/compiler_tests/Compiled7.PatternMatching.a.fss:28-29`), so binding a name to the whole pair is no design; whether the form `(first, ZZ32)` stands at all is queue item 592's open question, which the fix leaves open.
- **The other 24 rows: no sign that the team meant the behaviour.** In fourteen a team comment, test, sibling or text points to the fix; in six the team left no word either way; three are the revival's own lines; one is a team test that failed before its own check. The table gives, per row, whose lines the fix replaced and the team's word on them.

| Row | Lines the fix replaced, by `git blame` on its parent | The team's word on them |
|---|---|---|
| 1068 | team: `Evaluator.java:1535` (`ids.size() == 1` binds the whole value) | against: the team's `Compiled7.PatternMatching.a.fss:28-29` binds `(x, y)` by position; the checker types each name by its element |
| 1065 | team: the same line | none for the whole-value binding; the form is item 592's |
| 1022, 1024 | team: `LHSEvaluator.java:206` (the paste stored with `putValue`); the revival's `:204-205` kept | against: the team's own top-level check refuses a literal of another size, its `typeMatch` test and message team lines (`BuildEnvironments.java:796`, `:800-807`) |
| 920 | none (additions in the team's `forLocalVarDecl`) | none |
| 119 | team: `DesugarerVisitor.java:1593-1599` | none; the grammar lets `provided` be left out (`basic/functions.tex:519-522`) |
| 372 | team: `FTraitOrObject.java:224`, `:244`, `:253` | against: the team's checker refuses a cycle with the message walk now gives (`TypeHierarchyChecker.scala:199-201`) |
| 761 | team: `NodeComparator.java:412`, the call commented out | against: an unfinished case, a commented-out call above the throw "is not implemented!", and the sibling's comment "Commented out cases haven't had their methods implememnted yet" |
| 1135 | none (additions in the revival's visitor) | the revival's check; numeral types are the revival's (P-174) |
| 1019 | revival: `Coercions.java:346` (`b628871a26`) | the revival's gap; the team's cell checked nothing (the audit) |
| 938 | team: `SpawnTask.java:35` | against: the team's note "deferred exceptions are not yet supported" (`parallelism.tex:15`) marks the feature unbuilt, beside its text that `val` throws them |
| 1045 | team: the test's `:18` | the test's own purpose, a refusal of a non-value object below a value trait, now checked |
| 925 | team: `Literal.rats:200` | none; eleven names the parser lists could never be read |
| 924 | team: `Literal.rats:449`, `ExprFactory.java:694-703` | none |
| 872 | team: `simpleChar.java:17`, `FChar.java:97-99` | against: the team's comments "This implementation is incorrect for supplementary characters!" and "This needs to get fixed; right now val is an int type, but the String.valueOf only handles 16-bit chars" |
| 915 | none (additions in the revival's copy `simpleConcatenate.java`, `e4872ad938`) | the copy of `FChar`'s conversion, whose comment says it needs fixing |
| 927 | team: `fileOps.java:106` (`w.write(c)`) | none |
| 887 | revival: `simpleArbitraryPrecisionArith.java:175`, a comment of `d85bac271c` over the copy of the team's `BigNum.choose` | none in the team's algorithm; the specification and the fixed widths give 0 |
| 881 | none (additions) | for the fix: the team's incomplete library declares both (`Library/incomplete/basic/Fortress.Number.fsi:130-131`) |
| 456 | team: `FortressLibrary.fss:188`, `:200` | against: the team's `<` is `LessThan = (self CMP other)` (`a874948ac:Library/FortressLibrary.fss:221`), and the team's prelude answers `LessThan` and `GreaterThan` (the audit) |
| 457 | none (additions) | for the fix: the team's comment on `LEXICO`, "First non-equal comparison dictates result" (`a874948ac:Library/FortressLibrary.fss:137`) |
| 140 | revival: `FortressLibrary.fss:4868-4869` (`3de571bac7`, `dad1b1c96f`), inside the team's body | against: the team's own comment "Quick and dirty implementation"; its `strToInt` beside it strips both signs (`:4853-4859`, team lines) |
| 332 | none (additions) | for the fix: the specification and the team's incomplete library (`Library/incomplete/basic/Fortress.Convenience.fss:42-48`) |
| 431 | revival: `QuickCheck.fss:322` (`45868b1137`), over the team's `perturb(obj LSHIFT 32, ...)` | against: the team's sibling `genZZ64.perturb` shifts right (`a874948ac:Library/QuickCheck.fss:292-293`) |
| 905 | revival: Appendix I's citations | n/a |

**The audit's points, checked on the landed change** (`evidence/audit-run2.md`).
- 1006: the diff deletes the branch and the comment's `a^b!` sentence and keeps `:964-965`; it also deletes the helper (above), which the audit did not foresee. The refusal at the old `:1270-1273` was kept and reported, as row 1163; the test reaches only `forOpExpr`. The record does not say that a team comment and commit message state the opposite reading: W's REPORT.md calls it a comment "that read the specification as refusing `a^b!`", and its revival change gives the specification as the reason, not P-26 and the dates (Part 1, finding 1).
- 431: the line is the team's form with `RSHIFT`; no other line of `genZZ` changed.
- 579: only the three declarations went into the api's `Integral` (with row 881's two operators in the same trait).
- 887 and 915: each fix edits the revival's copy that runs; 872's fix edits the team's `FChar.getString`, whose own comment asks for it.
- 1019: the fix is in the revival's `coerceToDeclared`, as the audit found the gap the revival's.
- 1065: not run on a build of `a874948ac` by anyone; by the team's compiled test above, nothing turns on it.
- 1045: the test's purpose is kept: it now fails for its own check.

**Two team lines beyond the rows.** The team's test `compoundArray.fss:33` was respelled for row 1022's check, and its first text shows what it meant (section 5). The helper's second refusal (above). Neither is a design that the batch broke.

**Against the post-mortem's other faults.** Eight of the closed rows named their fix when filed (372, 1019, 1045, 887, 332, 431, 905 and 579; the audit's column 4); in each, a team source agrees with the fix, so the row's own text was not its only ground. Six rows stood `NEGATIVE-VERIFIED` with a silent specification (456, 140, 431, 372, 1045, and 1019's partly); each fix follows the team's own code or comment named above, which P-26 counts as the team's decision.

### 3. The decisions that landed, each in one line, sorted

Three kinds: **settled** by a decision or a text on record (named); a **worker's choice** that FACTS must state (the entry, or "none" where it is a test's or record's form); or **consequential** by the `coordinator` skill's rule, which would need a review-queue item. None is consequential, so no queue item is needed.

**The record's forks.**
- X1, two runs of one record; X2, the small rows; X3, one row at a time with its test first: settled (his go of 29 November; P-180); held, row 579's half staying by X3.
- W1: settled by the specification, row 919's rule and P-26 (row 1006); FACTS: F-417, F-368, F-325.
- L1: settled by `parallelism.tex`, `trait-parameters.tex`, P-174 and the checker's message; FACTS: F-418, F-419, F-341, F-367.
- U1: settled by `lexical-structure.tex` and `basic-integers.tex`; FACTS: F-420, F-314, F-316, F-323, F-329.
- N1: settled by the operators chapter, `comparison.tex`, `convenience.tex`, the objects' own `<` and the library's siblings; FACTS: F-421.

**Rung W's worker** (`rung-walk-evaluator-small-defects/REPORT.md`, "Decisions").
- Row 1006's branch deleted: settled by W1 and P-26 (section 2).
- Its helper deleted, taking a postfix after a postfix application with it: settled by the same P-26 reading; a worker's choice beyond the row that FACTS must state, and none does (Part 1, finding 2).
- Bind by position only where the pattern is a tuple and the value an `FTuple`; nested patterns by the same rule: settled by W1; FACTS: F-417.
- Refuse a block's literal of another size without a coercion: settled by W1; FACTS: F-368.
- Unwrap only the outer `FAsIf`: settled by W1 and row 919's rule; FACTS: F-325.
- A separate desugaring for a bare `ensures`: a worker's choice of the code's form; FACTS: none.
- `compoundArray` respelled `RR64[2,4]`: settled by `tests-writing.md`'s rule for a team test; W.reserved.1 at its default (section 5).
- `EnsuresWithoutProvidedWalk`'s `try` and `ignore(...)`: a worker's choice of test.
- The `ZZ32` literal case written into row 1151: settled by `records.md` (a row states its gap as it stands).

**Rung W's skeptic.** The nested-pattern test (`aa030d084d`): settled by the test-first rule. Rows 1163, 1164 and 1165 with their tests: settled by X3 and `tests-writing.md`'s homes. W.skeptic.1 to his list: settled by P-26 (section 2).

**Rung L's worker** (`rung-walk-load-coercion-spawn/REPORT.md`, "Ways, and the choice").
- A path set in `visitTrait`, the checker's message: settled by L1; FACTS: F-419.
- `BoolBase` by value, else 0: settled by L1 and the `IntArg` precedent.
- Two visitor methods for row 1135: settled by L1 and P-174; FACTS: F-341.
- `Fcn.received` in `coerceToDeclared`: settled by L1; FACTS: F-367.
- Keep a `RuntimeException` or `Error`, not a checked `Throwable`: a worker's choice within L1; FACTS: F-418.
- Row 938 rewritten before its close: settled by `records.md`.
- The team's test respelled `self.f` and promoted: settled by L1 and `tests-writing.md`; L.reserved.1 at its default.
- The compiled list's two renames and three additions: settled by the brief's step 10.

**Rung L's skeptic.** Two corrections of text (`c8dd72af50`): settled by the brief. L.skeptic.1, P-174's sentence false: settled by `records.md`, which keeps POSITIONS to the present; a POSITIONS edit for the record-landing, told to him (Part 4).

**Rung U's worker** (`rung-characters-past-ffff/REPORT.md`, "Decisions").
- The hexadecimal choice after the last name: settled by U1.
- A new `SupplementaryCharacter` production: a worker's choice of the grammar's form; FACTS: F-420.
- `makeCharLiteralExpr` by code point: settled by the brief's way.
- The guarded `Character.toChars` in each helper, today's form at an invalid code point: settled by U1 and row 857; FACTS: F-420.
- `jbwWriteChar` through `write(String)`: settled by the brief's way.
- `CHOOSE` 0 at `k < 0` for every `n`, at `k > n` for `n >= 0`: settled by U1 and item 333; FACTS: F-316.
- Compiled twins for rows 924 and 925 too: a worker's choice of test.
- Two plain asserts respelled to the whole character: settled by "keep every assertion".
- One build for rows 927 and 887: a worker's choice; FACTS: none.

**Rung U's skeptic.** None.

**Rung N's worker** (`rung-library-numbers-comparisons/REPORT.md`, "Decisions").
- Each row's way, from the ways the library offers: settled by N1 and `library.md`; FACTS: F-421.
- Row 579's numeral half left open with an `XXX` test: settled by X3.
- Row 1166 at home 2: settled by `tests-writing.md`.
- `StrToFloatWalk`'s compiled failure left to row 1149: settled by that row.
- The comparand, climb batch 37's gate: settled by the manual.

**Rung N's skeptic and judge.**
- `DIVMOD`'s body (`933c2d5238`): settled by N1's own source, the operators chapter's definition; FACTS: F-421.
- The leading `+` (`aa58ca3ef1`), upheld by the judge: settled by row 140's claim, "mis-parses a sign", and the library's way, the team's `strToInt` beside it; FACTS: none states `strToFloat`; N.reserved.1 at its default.
- Corrections of citations (`e642cdd967`): settled by the brief.

**The gather and the merged-diff review.**
- FACTS's citations re-anchored in 24 entries: settled by climb batch 37's process finding 3, which held.
- His list: the review took two of the gather's entries out and put W.skeptic.1 in: settled by the manual's rule for reserved points and by row 792's home.
- Rows 1167 and 1168, review-routed.1 and review-routed.2 of step 7's candidates: settled by the routing rule; their homes are owed in PLAN (Part 4).

**The reserved points.** W.reserved.1, `compoundArray`; L.reserved.1, `NonValueOfValue`; N.reserved.1, the `+`: each reversible, no model line, landed at its default.

**Whether the batch raised no question for him.** For the decisions, it held: none is consequential, none needs his answer, and the push was not held. For his list, it did not, for the sixth batch running: three entries went under "Climb batch 37b, listed for his review" (`PLAN.md:807-813`). By my sort each is settled by the record: W.skeptic.1 by P-26 with the dates of row 1006; N.judge.1 with N.reserved.1 by row 140's claim and the team's `strToInt`; L.skeptic.1 by the rule that POSITIONS states the present. So the group empties at the routing, unless he reopens row 1006, in which case row 1163 goes with it.

### 3a. Row 1006 on the record before the landing

The review queue's clean-up had closed item 536, "is walk's refusal of `n^2!` a defect (row 1006)?", as not consequential, keeping "the specification's reading" (`review-queue.md:949`), with no word of the team's 2008 rule. The post-mortem then put row 1006 to him before run 2 landed (its section 7, first finding), and the coordinator's note dated the sources and took the later word. P-26 is the decision on record that makes that reading the rule, so the landing acted within the record; the record's own text should now carry the dates (Part 1, finding 1).

### 4. What the fixes let go, and the open rows

**FACTS.** The landing did this part. At the base, eight entries named one of this run's rows as a departure, each on the record's list (`CLIMB-BATCH-37.md`, "After run 2"): F-325 (920), F-368 (1022, 1024), F-341 (1135), F-367 (1019), F-329 (924), F-323 (872), F-314 and F-316 (887). Each rung rewrote its own in its commit, and at the landing no entry names a closed row (`factsrows.py`); F-417 names the new row 1164. The gather re-anchored the citations of 24 entries that the batch's hunks moved (F-19, F-35, F-63, F-79, F-85, F-175, F-276, F-279, F-285, F-286, F-303, F-305, F-306, F-312, F-324, F-327, F-329, F-330, F-332, F-356, F-363, F-379, F-397, F-398), each the same length; the commit stage wrote F-53 and F-240. Owed by the record-landing: none in FACTS; P-174's sentence in POSITIONS (Part 4).

**FACTS's size, rung by rung.** 436,951 characters at the base, 442,086 at the landing: **+5,135 (+1.2 %), 344 entries to 349.**
- W: +920. Removed: the departures "a tuple under one cannot be taken apart (row 920)", "a block binds a literal of another size (row 1022)", "a `var` bound in a block to a literal is immutable (row 1024)". Added: F-417 (816 characters); F-325 +42 and F-368 +61, each departure replaced by a longer sentence of the fixed behaviour.
- L: +1,473. Removed: the departures of rows 1135 and 1019. Added: F-418 (639), F-419 (684); F-341 +40, F-367 +108.
- U: +1,295. Removed: the departures of rows 924, 872 and 887. Added: F-420 (1,162); F-314 +40, F-316 +45, F-323 +18, F-329 +29.
- N: +1,445. Removed: nothing (no entry named its rows). Added: F-421 (1,444).
- So the curator's aim held for the closed rows' mentions, all eight out, and not for the size: no entry left, every rewrite grew, and each rung added one or two entries that state the fixed behaviour (process finding 4).

**The skill.** The landing changed nothing under `.claude/skills/` (its last change is `1959157fb4`, 2026-11-24). Three passages describe or work around a closed defect, each on the record's list, all owed: `references/interpreter.md:18` (rows 1019, 1036), `:29` (row 1135) and `:34` (row 1024) (Part 3). The update for climb batches 36b and 37 waits beside them.

**The `XXX` tests.**
- Sixteen expected failures promoted, each to a plain name: W's `XXXPostfixAfterExponentiation`, `XXXTypecaseTypeOnlyElementWalk`, `XXXBlockArrayLiteralSize`, `XXXArrayLiteralLocalVar`, `XXXAsIfTupleWalk`; L's `XXXBoolStaticArgMethod`, `XXXNumeralTypeBoundWalk`, `XXXNumeralTypeTypecaseWalk`, `XXXGenericFunctionTopLevelVariableWalk`, the team's `XXXNonValueOfValue`; U's `XXXCharLiteralShortName`, `XXXCharLiteralSupplementary`, `XXXWriterCharSupplementaryWalk`, `XXXChooseZZOutOfRangeWalk`; N's `XXXDivRemDivModWalk`, and `XXXLexicoUnorderedRungH`, deleted and replaced by `LexicoUnorderedWalk`.
- Five plain tests that pinned a defect's answer rewritten to the right one: `TypecaseTupleArmMixedBinderWalk.fss:18` (1065), `CharAsStringSupplementaryWalk.fss:6-7` (872), `NativeHelperFloatMixedWalk.fss:57-58` and `compiler_tests/NativeHelperFamilyFloatMixedCompiled.fss:74-75` (915), `ExclusionRemainderRungH.fss:24`, `:25`, `:29`, `:30`, `:55` (456).
- Five new expected failures for open rows: `compiler_tests/XXXEnsuresOutcomeBound` (1162), `tests/XXXPostfixAfterSubscriptPower.fss` (1163), `compiler_tests/XXXTypecaseNestedTupleUnderAny` (1165), `one_library_tests/XXXOneLibraryIntegralNumeral` (579), `XXXOneLibraryTryIgnorePair` (1166).
- No other test named `XXX` worked around a closed defect: `ledger.py landing-check 39d7718690` printed 'no finding' at the gather (RECORD.md, "Rows closed"), and each closed row's reproducer names its plain test, or `none` for row 905.

**The open rows**, by `ledger.py count` on the ledger at each commit.
- At the base `39d7718690`: **546** (`NEGATIVE-VERIFIED` 475, `NEGATIVE-BOUNDED` 30, `CONTESTED` 41), beside 117 `POSITIVE-VERIFIED`.
- At the landing `d56b64bcb0`: **527** (457, 29, 41), beside 117.
- Closed 26 (25 `NEGATIVE-VERIFIED`, and 1065, `NEGATIVE-BOUNDED`); opened 7, all `NEGATIVE-VERIFIED`; net 19 fewer. Rewritten: 579, 938 (before its close) and 1151.
- By rung: W closed 7 and opened 4 (1162 by the worker; 1163, 1164 and 1165 by its skeptic); L closed 6; U closed 6; N closed 7, opened 1 (1166) and narrowed 579; the merged-diff review opened 2 (1167, 1168).
- The open rows' text: 560,386 characters to 541,231 (−19,155); the whole ledger 909,750 to 900,619.

### 5. The team's tests, the count's table, the distance and step 7

**Each line of the team's tests that a rung rewrote to keep its checked value.** Two files exist at `a874948ac`:
- `tests/compoundArray.fss:33` (W, row 1022). Before: `  b : RR64[2,2] = [ 7.07106781186547462 10^(-1)  7.07106781186547462 10^(-1)`. After: `  b : RR64[2,4] = [ ...`, the rest of the literal unchanged. The test asserts nothing; it is green when it runs without `fail` or an exception. The base printed `7.071067811865475 0.1` twice for `b`'s four reads, and so does the respelled test (W's REPORT.md, "Programs run old against new"). Its history says what the team meant: the first text in this history, `72ae6881b1` (2007-01-04), wrote `b`'s elements `7.07106781186547462*10^(-1)`, a 2 by 2 of products, the same matrix as `a`; `687db24e1e` (2007-05-17, "'juxtaposition' is implemented") replaced each `*` by a space, which an array literal reads as two elements. So the respelling keeps what the base ran, not what the team first wrote; the form that keeps the team's matrix is each product in parentheses, as `a` writes it, the worker's way not taken (decision 6), which changes printed values only. Reversible; no check reads the values.
- `tests/XXXNonValueOfValue.fss:18`, now `tests/NonValueOfValue.fss:18` (L, row 1045). Before: `    g(self, other:ZZ32): ZZ32 = other + f()`. After: `    g(self, other:ZZ32): ZZ32 = other + self.f`, the component line renamed, and `NonValueOfValue.test` with `load_exception_contains=non-value subtype of value type T`. The team's expected failure passed on any failure and failed at the disambiguator, 'Variable f is not defined.'; the test now fails for the check it is named for.
- Every other rewritten line is the revival's (section 4).

**The count's table and the distance.** No row of the count's table is new or risen: the gate's `checker-count.txt` equals climb batch 37's byte for byte (`diff` prints nothing), every component 0, `#total 0`, `#crash none`, 'COUNT SAME   0, declared none'. The distance's table equals 37's but for its seconds and load line, 'DISTANCE SAME   0', `#seconds 199` (`FortressLibrary` 128). L, U and N each ran both stages once on their final code, each table equal to the comparand; W is stage-blind, checked by its skeptic.

**Step 7, what is owed.** 'LISTED 296 PASS 293 FAIL 0 LEAVES 0 GONE 3' and 'CANDIDATES 9 JOINS 0'. The three gone are W's promoted `tests/XXXAsIfTupleWalk.fss`, `XXXPostfixAfterExponentiation.fss` and `XXXTypecaseTypeOnlyElementWalk.fss`, each on the list under the prelude (`climb-batch-37/gate/suite-compiled/list.tsv:174`, `:199`, `:203`): renamed, so `run.sh` dropped the old names, and it picks candidates by `git diff --name-only --diff-filter=AM` (`explorations/coordinator/tools/suite-compiled/run.sh:44`), which leaves out a rename, so the new names were never tried. The list at `d56b64bcb0` holds 293. L, U and N put their own promoted programs on the list by hand (step 10), W did not. Owed:
- one run of step 7's runner on `tests/AsIfTupleWalk.fss`, `PostfixAfterExponentiation.fss` and `TypecaseTypeOnlyElementWalk.fss` under both libraries, and each that passes put back on `explorations/compile-ladder/gate/suite-compiled.tsv` under its new name; by reading, they passed compiled under the prelude as `XXX` names, and the batch changed only walk's code for them;
- `run.sh`'s filter widened to `--diff-filter=AMR`, so that a promotion keeps its program on the list (process finding 1).
The nine candidates that failed were each routed by the merged-diff review (RECORD.md, "The review's corrections"): rows 1162, 1149, 1151, 1064 and 82, the new rows 1167 and 1168, and review-routed.1 and review-routed.2.

### 6. The gate and microGPT

**The gate, green at its first run,** on `49908a8c1f`'s code (07:30:45 to 08:19:19; the review's corrections after it changed records only): 0 failures in 3,834 tests in 65 suites, against climb batch 37's 3,808. `CompilerJUTest` 1,878 to 1,890 (U's five compiled pairs, W's two `XXX` files), `OneLibraryJUTest` 64 to 68 (N's), the system shards 915 to 925 (238, 224, 232, 231), `OtherCompilerJUTest` 263, `LibraryJUTest` 86, `ParserJUTest` 188, `RatsTempDirJUTest` 1, `SpecDataJUTest` 130. 24 atomic programs, 72 of 72 `PASS`. `gate_compare` printed nothing. `testFast` 13 min 21 s, `testSystem` 4 min 47 s, `testSpecData` 1 min 3 s, step 7 about 25 minutes, the count stage about 110 s alone after step 7 (F-240), the distance stage 199 s beside `testFast` at a start load of 0.23.

**microGPT's walk check** at the commit stage: 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' for both programs (61 s and 54 s). **The demos** ran once at the gather, 52 of 52 to their end; **the specification** built once, 730 pages, no warning counted.

### 7. Misses, the briefing, re-measuring, and rungs of six to eight rows

**Misses** are listed by kind in Part 2: 10 found before the launch or inside the batch (1506 to 1515), 7 by this review (1516 to 1522).

**The expected-failure rule, rung by rung** (`ef36.py`, and by reading where a wrapped harness command escapes its pattern; the call ids are the last six characters).
- W: `J4Poaq` (05:32:08), seven `Expected failure:` lines in the call that first ran the tests through the harness; first build 05:32:51.
- L: `3A8ADH` (04:33:59), the three cyclic tests, 'Tests run: 3,  Failures: 3'; then each row's line before its build, the first at 04:36:38.
- U: `oZQVv1` (05:32:15), 'Tests run: 1,  Failures: 1'; first build 05:33:18.
- N: its call 21 (04:33:40), 'Operator DIVMOD is not defined.' through the harness, before its first library edit (call 22).
- The relaunched L and N verified their predecessors' runs and logs and ran none again whose log was whole. The skeptics of W and N echoed before their own tests; W's skeptic saw its row 1163 test fail another way than echoed and said so. **Four of four held,** the seventh batch running.

**The briefing's use.**
- **10 of 11 briefed launches read their briefing, 91 %; none in its first turn** (each first turn loaded the skill). The briefed launches are the six worker launches, the four skeptics and the judge; the disk check, the gather, the review, the gate and the commit stage have none by design.
- **The one that did not:** rung L's relaunch (`a5c2bd42`), whose brief held the same briefing command. It read its predecessor's transcript, record and logs in its place (its calls 7 to 15), and finished in 14 minutes.
- When, by call and seconds after the start (`brief2.py`, `brief3.py`): judge N at call 4, 16 s; skeptic L at 5, 18 s; skeptic N at 5, 21 s; skeptic W at 6, 23 s; skeptic U at 7, 26 s; rung N's first launch at 14, 36 s; rung L's first at 13, 47 s; rung W at 15, 64 s; rung U at 16, 67 s; rung N's relaunch at 13, 76 s. The judge read one part of two.
- **Its cost: about 129K, 4.1 % of the run's writes**, against climb batch 37's 92K, 3.1 %: eleven briefed launches against eight, and the relaunched N read it again.

**Re-measuring: a build, a suite or a measurement on a code state that another stage ran.** None found (`runs3.py`).
- Suites: W ran `testSystem` on `2609d14228`, its last code (the `compoundArray` respelling after it is a test); L's first launch `testSystem` and `testQuick` on `0178b2e91b`, and its relaunch waited for that `testQuick` to end; U `testSystem` and `testQuick` on `a0c67c8125`; N's first launch `testSystem` and `testOneLibrary` on `504acc27e4`; N's skeptic started `testOneLibrary` after its first fix, stopped it after a minute when it made its second, and ran it once on `aa58ca3ef1`; the gate each track once.
- Stages: L, U and N each ran the count and the distance once on their final code (N's count by its first launch, its distance by its relaunch). U's and N's skeptics read those logs and ran no stage: U changed the parser, not the checker, so the manual's one exception does not apply.
- Builds: W 5 and U 5 (one for each row's edit; U's rows 927 and 887 shared one), with U's 4 library orders after its grammar edits; L's first launch 5; N none (library edits); the gather 1; the gate 1, both caches kept (4 s).
- The gather's tests ran once each on the merged code, in three calls: 31 walk tests, 8 compiled `.test` files, 5 one-library files with `OneLibraryComponents.test` first. The demos once, the specification once, the microGPT pair once at the commit stage.

**Did rungs of six to eight rows work? Yes, again, by time and tokens a row.** Worker with skeptic, and N's judge, per row of the rung:
- W 424K and 49.0 agent-minutes, 7 rows: 61K and 7.0 a row.
- L 593K and 70.1, 6 rows (its two launches 349K and 56.5): 99K and 11.7 a row.
- U 430K and 63.2, 6 rows: 72K and 10.5 a row.
- N 755K and 73.7, 8 rows (two launches 461K and 57.5; judge 91K): 94K and 9.2 a row.
- **The four: 2.20M and 256 agent-minutes for 27 rows, 82K and 9.5 agent-minutes a row, a row every 4.8 minutes of the rung stage's clock** (04:32:17 to 06:41:53, 2 h 10 min, the stop's minute inside).
- Run 1: 75K and 11.8 agent-minutes a row, a row every 5.9 minutes (`reviews/batch-37-review.md`, section 7). So 9 % more tokens and 20 % fewer agent-minutes a row; the two relaunches' 316K are 12K a row of the difference.
- The whole run: 121K a row closed, against run 1's 115K.

### 8. The cost in three spans

Each span is `spend.py` from its start less `spend.py` from its end, over the same 49 folders: the session's Agent-tool workers, every workflow folder of the session, the project's folder of headless runs, `-home-user-fortress-landing-36`, `-36b` and `-37`, `-home-user-fortress-pilot` and the scratchpad's project folders. A transcript counts in the span where it last changed. `spend.py` leaves out the coordinating session's own transcript, counted apart by its messages' times (`coordw.py`). The bounds are the brief's: `5e0ff14a7a` at 03:32:40; `c7e861c9f2` at its author time, 04:30:18 (its commit time is 04:31:11); the launch at 04:32:05.714; `d56b64bcb0` at 08:22:17. `spend.py` printed, from each bound in order: 9.31M (42 files), 7.14M (31), 6.97M (29), 0.65M (3).

- **Span 1, climb batch 37's landing work, 03:32:40 to 04:30:18: 2.17M over 11 transcripts (2.165M unrounded), and the coordinating session's own 34K over 19 messages.** Run 1's commit agent 110K (last changed 03:34:15); run 1's post-batch review 575K; the record-landing workflow `wf_0e466a41-3a5` to its fix stage, 670K (sort 276K, write 79K and fix 69K on Sonnet, cold read 54K, check 192K), with its two headless writers in the landing-37 folder, 405K; and, inside this span by their times, run 2's preparation, 367K, and its base build, 37K. Against run 1's span 1, climb batch 36b's landing, 2.09M.
- **Span 2, the preparation, 04:30:18 to the launch at 04:32:05.714: 0.17M over 2 transcripts, and the coordinating session's own 14K over 9 messages.** Both are the record-landing's last agents, its judge 101K and its land agent 71K on Sonnet, which last changed at 04:30:25 and 04:30:48, between the commit's author time and its commit time. The preparation itself ran beside the record-landing and fell in span 1. With the commit time as the bound, span 1 is 2.34M and span 2 holds nothing. Against run 1's span 2, 0.85M.
- **Span 3, the run, 04:32:05.714 to 08:22:17: 6.32M over 26 transcripts, and the coordinating session's own 403K over 104 messages.**
  - **The batch, by its own Workflow folder: 3.03M over 15 transcripts.** Its commit agent, 111K, last changed at 08:23:16 and counts after the span; with it the run wrote **3.14M** (`batch-measures.py`).
  - **The others of the session, beside the batch: 3.29M over 11 transcripts:** the post-mortem of row 932 and its repair, 2.44M (its writer 1,055K; four scouts on row 932's transcripts and chain, climb batch 36's purpose and row 1006's dates, 727K on Sonnet; two audits, 397K; the repair at the store, 263K); the reviews of the grammar parser's reuse, 166K, and of the native arrays' bounds check, 461K; and the scout of the refused pushes, 226K on Sonnet.
  - **What the process stop cost: 493K,** the two killed launches' writes to 05:14:45, rung L's 224K and rung N's 269K. Their commits were kept, so the loss is what their relaunches spent to verify them and finish: 316K (L 125K, N 191K) and about 15 minutes of the rung stage.

So climb batch 37's landing work cost 2.17M, this run's preparation 0.17M by the brief's bounds (0.40M of it ran inside span 1), and the run 6.32M, of which the batch 3.03M, the session's other work 3.29M.

**By role, the whole run** (writes, then share; `batch-measures.py`): rung workers (6 launches) 1.28M, 40.8 %, N 461K, L 349K, U 254K, W 217K; skeptics (4) 830K, 26.4 %, L 244K, W 207K, N 203K, U 176K; gather 366K, 11.6 %; review 277K, 8.8 %; gate 119K, 3.8 %; commit 111K, 3.5 %; judge 91K, 2.9 %; disk 66K, 2.1 %. Every agent ran on Opus.

**Against the record:** "Run 2: about 3.2 million tokens written. The range is 2.6 to 4.2 million. About 4 hours 30 minutes." (`CLIMB-BATCH-37.md:452`). **3.14M: 2 % under; 3 h 51 min (04:32:05 to the commit stage's last record, 08:23:16): 14 % under.** By rung, against "a rung about 0.5 million": W 0.42M (−15 %), L 0.59M (+19 %), U 0.43M (−14 %), N 0.76M (+51 %; two launches, two skeptic fixes, a judge); the four 2.20M against "its 27 rows about 2.2 million"; the fixed roles 0.94M against "about 1.0 million" (gather 366K, review 277K, gate 119K, commit 111K, disk 66K, against run 1's 322K, 362K, 115K, 110K and 66K); the reserve, 91K of 0.8M, no repair and no second gate. Run 1's process finding 1, the repricing, held.

### 9. Events

**A process stop at 05:14:45 killed rungs L and N.** The machine did not restart (`uptime -s`: 2026-11-29 16:18:28). The coordinator resumed the run at 05:15:47; the journal holds one `launched` line, two `started` lines for each of `rung:L` and `rung:N` under one key each, and one `result` for each. Both relaunches built on their worktrees' commits: L's seven, `e5827c9951..3ed5510fd5`, N's eight, `698942eece..504acc27e4` (their REPORT.md files, "Two launches").

**No commit other than the batch's fell between the gather's start and the batch's push.** The gather started at 06:41:53 from `6af76c4b01` (06:36:42, the post-mortem), its first commit `6fdfb985db` at 06:46:38; `main`'s reflog from then to the push holds only the batch's eight commits, no amend. `origin/main` moved from `6af76c4b01` to `d56b64bcb0` by the commit stage's push at 08:22:32; the next commit, the post-mortem's `eee4ca6110`, came at 08:24:16.

**The permission check refused two calls:** W's worker's overwrite of a test file through `cat >` ('Destructive or Unwanted Actions'), and W's skeptic's call of the base build's harness ('Undermining Oversight'), which it ran through `old-fortress.sh` instead. Neither was retried by another route.

**No agent received text from outside its brief.** The first record of each transcript is the harness's computed task; each agent but the disk check received one more text as the user, the skill's text after its own load (`usertext.py`). No marker '<agent-message', 'Another Claude session' or 'sent a message while you were working' stands in any of the 16 transcripts; the task list's reminders were empty (`taskrem.py`). No foreground call ran past 242 s (`longcalls.py`).

## Part 1. Conformance

No departure from a decision of the curator's landed. **No finding of this review would change a decision of his.** The near ones, and why each is not one:
- Row 1006's fix deletes a refusal that the team stated as a rule in 2008: P-26 makes the team's later word the rule, and the later word is the narrow one (section 2).
- Row 1065's fix moves the value of a form that queue item 592 holds open: it decides nothing of 592, and under its default, 1a, the form stays and binds by position (section 1).
- Row 887's fix reverses the default of an older entry on his list, PLAN's "N.worker.1 of climb batch 25's rung N (row 887) ... Default: as landed, the glue's 1" (`PLAN.md:661`; review-queue item 348, closed as learning on 2026-11-05): an entry's default is not his decision, and his P-180 came after it; the line is stale (Part 4).

### Findings for the record, with no decision of his changed

1. **The record does not say that row 1006's fix overrules a rule the team stated.** W's REPORT.md calls the deleted sentence a comment "that read the specification as refusing `a^b!`", its revival change gives the specification and the compiled path as the reason (RECORD.md, "Rung W"), and W.skeptic.1's entry gives P-180 as the ground for row 1163. The team's 2008 commits `db28b3291e` and `d115a03b46` state both refusals as rules, and P-26 with the dates is what overrules them (section 2). Owed: the revival change for the skill writer and W.skeptic.1's line to name P-26 and the dates; F-363, which states walk's postfix forms, to say that `n^2!` runs and `a[1]^2!` is refused until row 1163's fix; row 1163's notes to cite the two commits.
2. **A second refusal of the team's 2008 rule went with the helper, unrecorded.** The helper `isExponentiation` answered true for a postfix application since its first text (`db28b3291e`), so a postfix operator after an unparenthesised postfix application was refused; the worker deleted the helper and says so in one sentence of its REPORT.md. No row, test or FACTS entry holds it. By P-26 it goes with row 1006; owed: one clause in F-363 or in row 1163's notes, and a case in `PostfixAfterExponentiation.fss` if the form can be written, which the worker's `x!!` may not show, since `!!` is itself an operator name (`compiler_tests/PostfixOperatorTupleOperandCompiled.fss:6`).
3. **The batch made stale lines in PLAN and the review queue that the gather did not list.** The gather listed `PLAN.md:67`, `:69`, `:83`, `:95` and `:102`. Also stale: `:258` (rows 456 and 457 "not repaired"), `:288` (rows 1022 and 1024), `:661` (row 887's default), `:689` with review-queue item 409 (row 431's `.asZZ64`, which the right shift removes, so the question of keeping 64 bits or raising is gone), `:730` (row 1019 in review-routed.1 of climb batch 32), `:757` with item 592 (row 1065 "goes with them"), `:758` with item 593 (row 1068's expected failure "stands"), and `:61` (row 1135 in climb batch 36's list). Part 4 routes each.
4. **The team's `compoundArray` meant a 2 by 2 of products.** Section 5. The respelling is within `tests-writing.md`'s rule, since the test checks no value; the record should say which matrix the team wrote, and the coordinator may restore it.
5. **Step 7 lost three programs to a filter** (section 5; process finding 1).
6. **The skeptics' work was right:** two defects of the change fixed, both N's (`DIVMOD`'s overflow, the leading `+`), one change that no test reached given a test (W's nested patterns), four rows filed with their programs (1163 to 1165, and 1166 by N's relaunch), and three corrections of record text. The judge's ruling holds by the library's way.

### Corrections owed in the record

- **POSITIONS:** P-174's sentence on row 1135 (L.skeptic.1), told to him as a POSITIONS change.
- **FACTS:** F-363's postfix forms (finding 1, finding 2); none false otherwise.
- **The ledger:** row 1163's notes (finding 1). `ledger.py landing-check` printed 'no finding' at the gather; nothing else owed.
- **PLAN and the queue:** finding 3; the homes of rows 1162 to 1168, review-routed.1 and review-routed.2 (Part 4).

## Part 2. Did the practice hold

### The practice's measures, the last five runs

(B35 run 2; B36 run 1; B36 run 2; B37 run 1; B37 run 2.) The figures before B37 run 2 are `reviews/batch-37-review.md`'s, Part 2.
- Written: 3.94M; 5.35M; 2.62M; 3.00M; 3.14M.
- The tier: Opus each.
- Launches lost to restarts or the disk: 0; 0; 0; 0; 2 killed by a process stop, relaunched.
- Per landed rung: 1.31M; 1.34M; 0.66M; 0.75M; 0.79M.
- Rows closed against rows opened: 7 against 10; 14 against 8; 6 against 3; 26 against 6; 26 against 7.
- Written per row closed: 0.56M; 0.38M; 0.44M; 0.12M; 0.12M.
- First calls: 0.63M, 7 cold; 0.87M, 9 cold; 0.68M, 7 cold; 0.72M, 7 cold; 0.85M, 8 cold.
- Cache refills: 1, 398K; 0; 1, 144K; 0; 0.
- Refusal cycles: 0; 0; 0; 0; 1 rung (N), 91K.
- Rulings and repairs on the merged tree: 0; 0.36M, no second gate; 0; 0; 0.
- Skeptic fix commits (defects of the change): 12 (2); 15 (1); 7 (1); 10 (2); 6 (2).
- Distance: 0 each time.
- Count stage at the gate: about 69 s; about 66 s; about 140 s, beside step 7; about 105 s, alone; about 110 s, alone.
- Distance stage at the gate: 130 s; 117 s; 188 s; 196 s; 199 s.
- Skill's load: about 15 %; about 15 %; about 18 %; about 18 %; about 18 % (`skill.py`, about 564K; `revival-changes.md` read by 12 of 16 launches).
- Briefing, estimated: 1.4 %; 2.2 %; 2.1 %; 3.1 %; 4.1 %.
- The statement of the expected failure in the call that first runs a test: 3 of 3; 4 of 4; 4 of 4; 4 of 4; 4 of 4.
- microGPT quick pair: 7 of 7 both, each time.

### Process findings

Numbered for the coordinator, who improves the batch script and the practice from them between batches.

1. **Step 7 drops a promoted test from the compiled list without trying it.** `run.sh` takes candidates by `--diff-filter=AM`, and a promotion is a rename. Proposed (mine): `--diff-filter=AMR`, so the new name is a candidate; and the gate's summary names a program that leaves as gone with its rename, so that the review sees it.
2. **The intent check has no home in the batch's own steps yet.** The post-mortem proposes it for the triage and the Fable check (`REPORT.md`, section 7). This run shows the landing needs it too: the one row with a team rule (1006) was weighed only by the coordinator's note, outside the record, and the record's text kept the "misreading" account. Proposed (mine): where a fix deletes or changes a behaviour that a team comment, commit message or api text states, the worker's REPORT.md, its revival change and its ledger close name that text and the decision that overrules it (P-26 with the dates), and the skeptic checks it; `blamehunks.py`'s form, blame on the fix's parent of each replaced line, is cheap enough for every rung.
3. **The gather lists stale PLAN lines by a narrower search than the batch's reach.** It listed 5; 12 PLAN lines and 3 queue items name a row the batch closed or a question it answered (Part 1, finding 3). Proposed (mine): the gather greps `PLAN.md` and `review-queue.md` for each closed row's number, as `factsrows.py` does FACTS, and lists every hit with what it now says.
4. **Fixed defects still grow FACTS.** The eight entries that named a closed row each lost the row and gained a longer sentence of the fixed behaviour, and each rung added an entry: +5,135 characters for 26 rows closed. Proposed (mine): where a fixed behaviour is the rule that a decision, the specification or the skill already states, the rung deletes the departure's sentence and adds no sentence of the rule; a new entry only for a behaviour that nothing on record states, such as F-419's generic pair that still loads.
5. **His list took three entries that the record settles, for the sixth batch running.** Proposed (mine, as before): an item that a decision on record settles is not filed under "listed for his review"; its line names the decision.
6. **A relaunched rung read its predecessor in place of its briefing.** It worked, but the share fell to 91 %. Proposed (mine): the brief of a resumed rung says to read the briefing's checks first, then the predecessor's `record.md`.
7. **Of climb batch 37's process findings:** 1 held (the repricing; section 8); 2 did not (process finding 5 above); 3 held (the gather re-anchored 24 entries); 4 did not arise as such, but its kin did: W1's words named a refusal "of that rule" that the code shows is not (row 1163); 5 held (no routed step owned by a section that lacks it; review-routed.1 of run 1, `NativeArraySubscriptBoundsWalk.fss:8`, goes with row 932's removal).

### Misses, by kind

Numbered on from `batch-37-review.md`'s 1505.

Found inside the batch:
- **The record's words wrong or short, caught by a rung:** 1506, fork W1's "the other two refusals of that rule" (one is not the rule's: row 1163, W's skeptic); fork N1's step-1 body for `DIVMOD`, which overflows at a fixed width's edge (N's skeptic); N1's "a leading minus", which leaves the `+` misread (N's skeptic and the judge); row 938's claim that `ready()` stays false (L, rewritten before its close).
- **Defects of a change, caught before landing:** 1507, N's `DIVMOD` (`933c2d5238`) and its leading `+` (`aa58ca3ef1`).
- **A change that no test reached, caught:** 1508, W's `bindNested` (`aa030d084d`).
- **Defects of the tree found and filed, not the batch's:** 1509, rows 1162 (W), 1163, 1164, 1165 (W's skeptic), 1166 (N), 1167 and 1168 (the merged-diff review).
- **A row not small:** 1510, row 579's numeral half (N).
- **Record text corrected by the skeptics:** 1511, L's Appendix I list and paths (`c8dd72af50`), N's citations (`e642cdd967`), W's account of the kept refusals (`4d2bcbbe53`).
- **A team test that a fix made fail, caught by the worker's suite:** 1512, `compoundArray` (W.reserved.1).
- **Programs dropped from the compiled list untried:** 1513, W's three promoted tests (the gate).
- **Entries on his list that the manual keeps off it:** 1514, the gather's entries for N.worker.2 (already held by row 792) and for W.reserved.1 with L.reserved.1 (the review took them out).
- **Step 7's failing candidates, read and routed:** 1515, all nine (the review).

Found by this review:
- 1516, the record's account of row 1006 omits the team's stated rule and P-26, and W.skeptic.1 rests on P-180 alone (finding 1);
- 1517, the helper's second refusal removed with no row, test or entry (finding 2);
- 1518, twelve PLAN lines and three queue items stale, seven of the lines unlisted by the gather (finding 3);
- 1519, an older default on his list, row 887's "the glue's 1", reversed with no word in the batch record, which cited only item 333 (Part 1; Part 4);
- 1520, `compoundArray`'s respelling keeps the base's run, not the team's first matrix (finding 4);
- 1521, the briefing unread by one relaunch (process finding 6);
- 1522, FACTS grew by 5,135 characters while 26 rows closed (process finding 4).

**Against the earlier notes.** 10 misses were found inside the batch (1506 to 1515), against run 1's 11. No departure from a decision of his landed, and no finding goes to him as an ask.

## Part 3. For the skill writer

The sentences of `fortress-repo` that the landing makes false or needless, read on `main` at `eee4ca6110`; the batch changed no file under `.claude/skills/`. Climb batch 36b's and 37's lists (their reviews, Part 3) still wait beside this one. The proposed wording is mine; the writer keeps the skill's form. The revival changes are in `compile-ladder/climb-batch-37b/RECORD.md`, "Revival changes, for the skill writer", W's, L's, U's and N's, with the review's note under W's.

**On the record's list, checked at their lines:**
1. `references/interpreter.md:34`: "A `var` declared in a block with an array type and bound to an array literal ... is immutable ... (ledger row 1024). Bind the literal to an immutable name, and initialize the `var` from it." Goes whole: such a `var` is mutable, and a block's literal of another size is refused at load (F-368).
2. `references/interpreter.md:18`: "An immutable top-level variable of arrow type, an object's field of arrow type and a declared arrow return type keep the generic value ... (ledger rows 1019, 1036)." Rewritten: an object's field of arrow type and a declared arrow return type keep the generic value (row 1036); a typed top-level variable takes the instance (F-367).
3. `references/interpreter.md:29`: "A numeral type written as a static parameter's bound or a `typecase` arm's type loads and runs ... (ledger row 1135)." Its first sentences go; the list of places walk refuses at load gains the two (F-341).

**On no list:**
4. The revival change for W should name P-26 and the dates for row 1006 (Part 1, finding 1), so that the skill, if it ever states walk's postfix forms, does not teach the team's 2008 rule as a misreading.

**New traps and rules, which by the rule since `403a0e60cb` go to the coordinator, not the skill:** rows 1162 to 1168; `a[1]^2!` refused under walk (row 1163); a compiled `try` that ignores a pair (row 1166).

**Sentences that hold, met by the batch:** `references/tests-writing.md`'s order (section 7) and its rule for a team test's line ("respell the line and keep the value that it checks"), which `compoundArray` shows can keep a line that the team itself had already bent.

## Part 4. Routing

The routing check of the manual's "After the landing: the coordinator's routing", step by step.

**Step 1, each decision named in one line:** section 3. **Step 1a, the base build of the landed tree:** none is owed while no batch is planned; `/home/user/fortress-base37b` stands at run 2's preparation, and 9.58 GiB are free (`df -P /home/user`, 10,049,236 blocks available), under the 10 GiB that four rungs need, so the next batch's base build follows its removal.

**Step 2, every open row and item filed.**

*Items for him, `PLAN.md:807-813`, "Climb batch 37b, listed for his review". By my sort none is a question, so the group holds nothing after the routing, and no review-queue item opens.*
- W.skeptic.1 (row 1163): settled by P-26 with row 1006's dates (section 2); its line rewritten to that ground; row 1163 a small walk row for the next batch of walk, with the helper's second form beside it.
- N.judge.1 with N.reserved.1 (row 140): settled by row 140's claim and the team's `strToInt`; closes as landed, the landing's one line.
- L.skeptic.1 (P-174's sentence): settled by `records.md`; the record-landing cuts the sentence, keeping rows 1132 and 1131, and he is told of the POSITIONS change.

*Open rows, each with a home that a list must give.* No batch is planned, so each takes a parked line of `PLAN.md`: 1162 (the checker's `outcome`, home 2) and 1165 (the checker's nested pattern under `Any`), with the checker's small rows; 1163 and 1164, walk's small rows; 1166, the code generator's verification, with run 1's 1158; 1167 (`Condition`'s api, two lines) and 1168 (`QuickCheck` against the checker), with the one library's walls on climb batch 36's line; 579's numeral half, with the checker's mediums; 1151, rewritten, where it stood; review-routed.1 and review-routed.2 of this run's merged-diff review (`ExclusionRemainderRungH.fss`'s assertion that the specification refuses; `NativeHelperFloatMixedWalk.fss`'s `flatConcat` at a `String`), each a test edit for the next batch that edits its file.

*Record defaults.* Forks X1 to X3, W1, L1, U1 and N1, none consequential: F-417 to F-421 and the rewritten entries state what each rung built, and the batch record keeps the forks. The three reserved points close as landed.

*Queue items that the landing built or made stale.*
- Item 409 (row 431's `.asZZ64`): answered by the right shift, which keeps every value without raising; closes, built.
- Item 592 (row 1064, with row 1065 "beside them"): stays open; its text drops row 1065, now binding by position.
- Item 593 (row 1068): stays, narrowed to the specification's text; its "row 1068's expected-failure walk test stands" is answered, the test promoted.
- Items 110 and 348 are closed already; their PLAN lines go (below). Item 333 stays (row 887's negative `n`).

*PLAN lines that the batch built or made stale, each into `PLAN-history.md` word for word or rewritten where it holds an open part:* `:67` (rows 872, 915, 927 out; 931 stays); `:69` (row 881 out); `:83` (row 938 out; row 82 stays); `:95` (row 579 narrowed to the numeral); `:102` (row 920 out; 919 and 922 stay); `:258` (rows 456 and 457, built); `:288` (rows 1022 and 1024 out); `:661` (row 887's default, reversed by the fix); `:689` (item 409, built); `:730` (row 1019 out; row 1036's forms stay); `:757` (row 1065 out); `:758` (row 1068's test promoted); `:61` (row 1135 out of climb batch 36's list). "Next" and "Where we stand" name climb batch 37b as the last landing; phase 4 gains its line, with `d56b64bcb0` and this review; "Runs" can say 7 of 7 through climb batch 37b.

**Step 3, FACTS:** none owed but F-363's clause (Part 1, findings 1 and 2); the commit stage has written the landed count, the distance and the stages' seconds (F-53, F-240). POSITIONS: P-174's sentence.

**Step 4, the skills:** Part 3, three passages, with climb batch 36b's and 37's lists, for the record-landing's skill writer when his word allows.

**Step 5, the next batch after step 4:** no batch is planned.

**Step 6:** this review.

**The manual and the script:** process findings 1 to 6.

## What I did not do

- I built nothing and ran no Fortress program, suite, stage or JVM. I changed no code, test, specification text or entry of the record. I wrote this file and its line of `INDEX.md`.
- I read the run's transcripts through scripts and the journal's results, and printed none. For climb batch 37's landing work and the preparation, I read only the transcripts' labels, times, models and writes.
- A workflow's journal holds no times. The run's times are the agents' first and last records, the commits' times and the reflogs.
- These are by reading, not run: that the three promoted programs would pass compiled under their new names; that `x!!` lexes as the operator `!!`, so the helper's second form may need another spelling to be written; the dates of the specification's sentence before 2009 and of the checker's check before its 2011 root commit, which this history does not reach (both cut by the conversion).
- I did not check each rung's reported runs against its logs; the skeptics, the gather and the merged-diff review did, and I cite them. I read the four rungs' source diffs whole, and of the tests those that the decisions and findings name.
- The skill's load is a rough count, not `skill-load.py`'s. The split of the spans by purpose is by each transcript's label and times.

## The steps due before the batch after

No batch is planned after this one. These steps are due before any batch:

1. **The landing's own steps** (`references/batch.md`, "The landing"): the batch's to-dos swept (`sweep-tasks.py --delete`); each decision named in one line: forks X1 to X3, W1, L1, U1, N1, the workers', skeptics' and judge's decisions of section 3, row 1006 by P-26 and the dates, and the three reserved points.
2. **The record-landing workflow for run 2** (`tools/record-landing/README.md`, with `batch: '37b'`, `base: '39d7718690aa330a46633730e5804a5f20e4cfd6'`, `landing: 'd56b64bcb0a84548ab18eaddc8b07f682c574eb1'`), with: P-174's sentence cut, told to him; F-363's clause and row 1163's notes on the team's 2008 rule and P-26 (Part 1, findings 1 and 2); the group "Climb batch 37b, listed for his review" emptied, each entry with what settles it; queue item 409 closed and items 592 and 593 rewritten; the twelve stale PLAN lines moved or rewritten; homes for rows 1162 to 1168, 579, review-routed.1 and review-routed.2; "Next", phase 4's line for climb batch 37b and "Runs".
3. **Step 7's three programs and its filter** (section 5; process finding 1): one run of the runner on `AsIfTupleWalk`, `PostfixAfterExponentiation` and `TypecaseTypeOnlyElementWalk` under both libraries, each that passes put back on the list; `run.sh` to `--diff-filter=AMR`.
4. **Row 932's removal**, by the worker on `main` now, with run 1's review-routed.1 (`NativeArraySubscriptBoundsWalk.fss:8`), which goes with its test.
5. **The skill passages** (Part 3), with climb batch 36b's and 37's, when his word allows the record-landing's skill writer.
6. **`compoundArray`'s `b`**, if the coordinator so chooses: the team's 2 by 2 of products restored in parentheses, or a line in the record that the respelling keeps the base's run (Part 1, finding 4).
7. **The script and the manual** (process findings 1 to 6), before the next launch.
8. **The base build** for the next batch, after `/home/user/fortress-base37b` is removed, when one is planned.

## For the curator

Run 2 of climb batch 37 ran from 04:32 UTC to 08:23 UTC on 30 November. In your time that is 05:32 to 09:23. It is pushed. All four tasks landed. No line of the model program changed. You gave the go on 29 November for small fixes. Every decision took the planner's default or a rule already on record. None needs your answer. This section is your review of them.

The words that this section uses:
- **Walk** is the interpreter. The **compiled path** checks a program with the **checker** and then writes JVM bytecode. The **parser** reads the program's text; both paths share it.
- The **one library** is the interpreter's library. The compiled path still has its own small library, the **prelude**, until the switch-over.
- A **task** is one change of the run; the record calls it a rung. A **worker** is the agent that does one task. A **skeptic** is a second agent that examines the worker's change and fixes what it finds. A **judge** rules when the skeptic's fix goes beyond the plan.
- A **row** is one known defect in the ledger, the project's list of bugs. An **expected-failure test** is a test that is known to fail and is marked so; to **promote** it is to make it a plain test once the fix lands.
- The **team** is the Sun Labs group that wrote Fortress from 2003 to 2012. The **team's later word** is your rule P-26: where the team decided a point twice, its later decision is the rule.
- A **fork** is a design question with more than one way. A **default** is the way that the record chose before the run. A **reserved point** is a change the record asked to see before it lands. The **gate** is the full check before a run lands.

**Was each fix a defect by the team's intent?** This was checked for every fixed row, line by line, against the team's commits, comments and library.
- One fix removed something the team meant. Walk refused a postfix operator after a power, such as `n^2!`. The team wrote that refusal on purpose in January 2008, and said so in its commit messages. From 2009 its specification, from 2011 its checker, and in 2012 its restarted specification all allow the form. So the later word holds, and the fix follows it.
- The fix took out only part of that 2008 rule. Walk now runs `n^2!` but still refuses `a[1]^2!`, a power of an array element followed by the same operator. That is row 1163. By the same dates it should go too. Its entry on your list asks this, and needs no answer from you unless you want to reopen the first.
- No other fixed row shows any sign that the team meant the old behaviour. In fourteen of them the team's own comments, tests, sibling code or texts point to the fix. Two examples: the team's own comment on the old character code says "This implementation is incorrect for supplementary characters!", and the team's own definition of `<` disagrees with the old `CMP`.

**What each task fixed.** Each program is shortened from the tests that landed.

- **W. Walk's evaluator: seven defects, all fixed.** Only walk changed.

      opr (x: ZZ32)! : ZZ32 = x + 1000
      n: ZZ32 = 3
      assert(n^2!, 1009)

  - Before, under walk: refused, 'Syntax Error: an exponentiation should not be immediately followed by a non-expression element.'
  - Now: 1009, as the compiled path gives.

      first(a: Any, b: Any): String =
        typecase (a, b) of
          (s: String, ZZ32) => "string " || s
          else => "other"
        end
      first("m", 1)

  - Before: walk gave `s` the whole pair and the call failed. Now: "string m". Each name in a tuple pattern takes its own element.

      var t: ZZ32[2] = [5 6]
      t := u

  - Before, inside a block: 'Cannot assign to immutable t'. Now it assigns. An array literal of the wrong size in a block is now refused, as at the top level.
  - The others, in a few words: a pair under a type assumption can be taken apart; a contract with `ensures` and no `provided` no longer crashes.

- **L. Walk's checks when it loads a program, and a thread: six defects, all fixed.** Only walk and its text in the specification changed.

      trait X extends Y end
      trait Y extends X end

  - Before: a Java stack overflow that named no line. Now: refused when the program loads, 'Cyclic type hierarchy', as the checker already said.

      z: ZZ32 = 0
      h = spawn do 1 DIV z end
      h.wait()
      h.val()

  - Before: `wait` and `val` never returned. Now `wait` returns, and `val` throws the division by zero, as the specification says.
  - The others: a method over a `bool` type parameter loads; a number literal's type written as a type parameter's bound is refused; a top-level variable of function type takes the function's instance at its type; one of the team's tests, which failed before its own check, now checks it.

- **U. Characters past U+FFFF, on both paths, and `CHOOSE`: six defects, all fixed.** The parser and four Java helpers that both paths run changed.

      c = char(128512)
      c.asString

  - 128512 is U+1F600, a smiling face. Before: U+F600, another character, since only the low 16 bits were kept. Now: the face, also in a concatenation, in a file written through a `Writer`, and written in quotes in a program.

      'BETA'.codePoint

  - Before: refused, since `BE` reads as the start of a hexadecimal code. Now 914.
  - The other: `3 CHOOSE 5` for two big integers gave 1; now 0, as the specification and the other integer types give.

- **N. The library's numbers and comparisons: seven defects fixed, and half of an eighth.** The one library and the specification's appendix of changes changed.

      m: ZZ32 = -8
      m DIVMOD 3

  - Before: refused, 'Operator DIVMOD is not defined.' Now: `(-3, 1)`, the floor division's quotient and remainder. `DIVREM` gives the truncating pair.

      LessThan CMP EqualTo

  - Before: `GreaterThan`, the opposite of `LessThan < EqualTo`. Now `LessThan`.

      strToFloat("-1.5")

  - Before: -28.5, since the minus sign was summed as a digit. Now -1.5. A long number no longer overflows, and "+1.5" reads 1.5, where it gave -48.5.
  - The others: `LessThan LEXICO Unordered` is `LessThan`, as the specification's table says; `Maybe` has `isNothing`; QuickCheck's test data for big integers now uses every part of the number; the integer interface states the floor, ceiling and rounding that its code has; the appendix of changes names library declarations instead of line numbers that each edit moved.
  - The half left: the floor and ceiling of a bare number literal, such as `|\7/|`, are still refused by the checker against the one library. That is a checker defect, left open.

**The full check.** The first full check passed: 3,834 tests, no failure. The interpreter's tests on the compiled path passed 293 of 296; the three missing are three of this run's own promoted tests, which a filter in the runner skipped, so they are owed one run. The two measures of the checker on the one library stay at 0. The quick microGPT check passed 7 of 7 for both programs. 26 rows closed and 7 opened, so the ledger holds 527 open rows, 19 fewer.

**The decisions that took a default.** Each one can be undone.
- **The four tasks' ways.** Each defect was fixed the way its row gave. No other way was proposed.
- **Row 1006**, by the team's later word, as above.
- **`compoundArray`, a test of the team's.** Its second matrix was written in 2007 as four products, then a mechanical edit by the team turned each product into two elements. The size check now refuses that. The worker changed the declared size to fit what the line reads, so the test prints what it printed before. The team's first meaning would be the four products in parentheses. The test checks no value either way.
- **`NonValueOfValue`, a test of the team's.** It called a getter with parentheses and so failed before its own check. It now calls it without, and checks what its name says.
- **`strToFloat` and a plus sign.** The plan named only the minus. The skeptic made the plus read too, as the library's `strToInt` beside it does, and the judge agreed.
- **`DIVMOD` at the edges.** The plan's formula overflowed at the smallest 32-bit number. The skeptic used the specification's own definition instead.
- **Half of one row left open**, as the plan says for a row that turns out larger.

**The items on your list.** None is a question for you. The record settles each, and the coordinator takes them off your list:
- Whether walk's refusal of `a[1]^2!` goes: the team's later word says yes, as for row 1006.
- Whether `strToFloat` reads a plus: as landed.
- Whether one of your decisions should stop naming a defect that is now fixed: yes; its sentence is cut, and you are told.

**What the two paths still do differently after this run.**
- `a[1]^2!`: compiled, it runs; walk refuses it.
- An `ensures` contract that names `outcome`: walk runs it; the checker refuses it.
- A `typecase` pattern with a pair inside a pair, at an element whose type is `Any`: walk takes it; the checker calls it unreachable.
- A `try` that ignores a function's pair and catches a division by zero: walk runs it; compiled, its class fails to load.
- Against the one library the checker refuses `Maybe`'s `getDefault`, the QuickCheck library, and the floor of a bare number literal; walk runs each.
- A method over a `bool` type parameter, and a spawned thread: walk runs them; the compiled path does not yet.
- Now the same on both paths, where they differed: `n^2!`; a pattern's names in a pair; characters past U+FFFF; `CHOOSE` out of range; a cyclic hierarchy and a literal's type as a bound, both refused.

Sources for this section:
- The intent check: section 2 of this review; the team's commits `db28b3291e` and `d115a03b46` of 2008-01-17; `Specification/basic/operators/juxtameaning.tex:150-151`; `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Operators.scala:207-224`; `Documentation/Specification/Prose/Language/Operators/juxtameaning.tick:149-150`; `explorations/coordinator/POSITIONS.md:24` (P-26); the team's comment at `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleChar.java:17` before `8eb16ab541`.
- Row 1163: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:1255-1259`; `ProjectFortress/tests/XXXPostfixAfterSubscriptPower.fss`; `explorations/coordinator/PLAN.md:807-813`.
- The programs: `ProjectFortress/tests/PostfixAfterExponentiation.fss`, `TypecaseTypeOnlyElementWalk.fss`, `ArrayLiteralLocalVar.fss`, `BlockArrayLiteralSize.fss`, `CyclicTraitHierarchyWalk.fss`, `SpawnAbruptCompletionWalk.fss`, `CharAsStringSupplementaryWalk.fss`, `CharLiteralShortName.fss`, `ChooseZZOutOfRangeWalk.fss`, `DivRemDivModWalk.fss`, `ExclusionRemainderRungH.fss`, `StrToFloatWalk.fss`, `LexicoUnorderedWalk.fss`, `MaybeIsNothingWalk.fss`; `ProjectFortress/one_library_tests/XXXOneLibraryIntegralNumeral.fss`; the "before" messages from each row's text in `explorations/fortress-gap-ledger-history.md` and the rungs' REPORT.md files.
- The defaults: `explorations/coordinator/CLIMB-BATCH-37.md:501-504`; `explorations/compile-ladder/climb-batch-37b/RECORD.md`, "The reserved points filed"; `explorations/compile-ladder/rung-library-numbers-comparisons/JUDGE.md` and `SKEPTIC.md`; `compoundArray.fss` at `72ae6881b1` and `687db24e1e`.
- The full check: `explorations/compile-ladder/climb-batch-37b/gate/summary.txt`; `explorations/coordinator/tools/suite-compiled/run.sh:44`; `ledger.py count` at `39d7718690` and `d56b64bcb0`.
- The differences: rows 1162 to 1168, 579, 764 and 82 of `explorations/fortress-gap-ledger.md`; F-417 to F-421 of `explorations/coordinator/FACTS.md`.
