<!-- The record of climb batch 39, in two runs (climb batch 39 and 39b), for the coordinating session, the curator and the batch's workers: the walls under the one library on microGPT's path, toward phase 4's first milestone, a matrix and the library's DOT compiled on the one library in a landed tree, under the gate. The curator's go of 19:33 UTC on 2026-12-08 took seven rows, in the order of his point of 13:05 UTC: rank 1, R-1169, R-643 and R-1170; ranks 2 and 3, R-1054 in the library's Array2 and Array3, then R-1234 and R-1171; R-1173. His words of 19:4x and 19:5x UTC that day took the timing against Java and the separate milestone tests out, and added C5's findings where they fit. Run 1, four rungs: the code generator's generic methods and inherited bridges (G: R-1169, R-643, R-1170 and R-1234, with R-1281, R-1140 and R-1280); a dispatch method's arm for a pair (P: R-1054 and R-1278); the library's sized scalar extension and its float reader (L: R-1343, R-1342 and R-1263); the checker's forms that C5 met (K: R-837, R-1174, R-1341, R-1339 and R-1332). Run 2, one rung on run 1's landed tree: the pair subscript, the size made at run time, a closure's capture and the cover's generic declaration (S: R-1171, R-1173, R-1335 with R-983, and R-1333). -->
<!-- History. Drafted 2026-12-08 by the planning worker of climb batch 39, on Opus, against `main` at `2469cae745`, whose original tree is climb batch 38c's landing `690f0eaa69` (`git log --oneline 690f0eaa69..origin/main -- . ':!explorations' ':!docs' ':!.claude' ':!research'` prints nothing). PLAN's phase 4, step 2 was rewritten first, in its own commit `2469cae745`, at his go. -->
<!-- Checked 2026-12-08, from 20:2x UTC, by the Fable review before the launch, `coordinator/climb-batch-39-review.md`, on `main` at `7783d34f4e`, whose original tree is still `690f0eaa69`: its corrections are in place, each with its reason in the review's section 2. -->
<!-- The go. The curator's go of 19:33 UTC on 2026-12-08 ("Yes, launch the planner and the Fable review"; `coordinator/BOOT.md`) is for this target, the coordinator's proposal of 13:10 UTC that day; the launch waits for his weekly reset and his go. One fork reads a decision on record anew, and the batch takes its default (section 3, "The consequential fork"). -->
<!-- Sources: the planner's brief, `compile-ladder/plan-39/planner-brief.md`, and the coordinator's three messages after its launch (no timing, 19:4x UTC; no separate milestone tests, 19:5x UTC; C5's findings, 19:5x UTC); PLAN's phase 4 and phase 5; the ladder run again, `compile-ladder/plan-39/probes/ladder.md`; the probes of 2026-12-08, `plan-39/probes/owed-rows/REPORT.md` and `plan-39/probes/static-hyperparameters/REPORT.md`; C5's report, `explorations/run-c5/REPORT.md`, "The gaps"; the array note, `coordinator/array-discussion-2026-12-08.md`; the review queue's triage of 2026-12-08; POSITIONS P-27, P-41, P-51, P-85, P-102, P-156, P-157, P-172, P-180, P-182; FACTS F-129, F-181, F-270, F-282, F-370, F-377, F-378, F-436, F-443, F-444, F-449, F-450, F-451; the ledger rows that each rung takes or names; `CLIMB-BATCH-38.md`, its form; the manual `climb-batch-workflow.md`, "The manifest and the scatter", "Preparing a batch record" and "Before the launch". -->
<!-- The planner's reads and runs: each site that a rung's fix edits, by `grep -n` and a bounded `sed -n` at `690f0eaa69`; the one library's jar of the base build by `javap`; two pairs of small programs and the count stage on a library with sixteen declarations added, in a worktree seeded from the base build (section 9, "The planner's probe"); every expected-failure test that a rung promotes, by `git ls-files`; the specification by `grep -rn '~<row>\b' Specification --include=*.tex` for each row taken; FACTS, POSITIONS and the `fortress-repo` skill by the rows' numbers; `ledger.py find --open --all --cites` on each file that a rung edits. The probe's notes are this record's section 9, since the harness refused a subagent's write of a file named as a report; its programs are in `compile-ladder/plan-39/probes/rung-causes/`. -->

# Climb batch 39

## 1. The manifest, rung by rung

The batch's generator writes each run's manifest from this section. Each rung's `section` is its section 4 heading, word for word without its backticks. Run 1, climb batch 39, holds G, P, L and K in that order; run 2, climb batch 39b, holds S. No two rungs of a run edit one file of the code, the library, the tests or the specification (section 4, "The rule the rungs keep"). The expected minutes order the scatter only. REC stands for `doc:explorations/coordinator/CLIMB-BATCH-39.md#`, SPEC for `doc:Specification/`, and SRC for `code:ProjectFortress/src/com/sun/fortress/`. A briefing key marked (check) is also in the rung's `checks` list, which its skeptic, a judge and a repair round read. Every key was checked with `facts-extract.sh --check` on `main`, each key matching one place, REC's on this record as committed.

| run | id | slug | title | expected minutes |
|---|---|---|---|---|
| 1 | G | `rung-compiled-generic-bridges` | The code generator's generic methods and inherited bridges | 240 |
| 1 | P | `rung-compiled-pair-dispatch` | A dispatch method's arm for a pair | 150 |
| 1 | L | `rung-library-scalar-float` | The library's sized scalar extension and its float reader | 170 |
| 1 | K | `rung-checker-c5-forms` | The checker's forms that C5 met | 200 |
| 2 | S | `rung-compiled-pair-read-run-size` | The pair subscript, a size made at run time, a closure's capture and a generic cover | 280 |

Fields common to the five rungs:

- **path:** `/home/user/fortress-<slug without its rung- prefix>`, as `/home/user/fortress-compiled-generic-bridges`; **branch:** `wip/<slug>`.
- **writes state:** no. **joins the gate:** none: every new or promoted test is in a gated folder. **expected moves:** none.
- **lands only with:** none. In each run every rung lands on its own. Run 2 is written on run 1's landed tree; no rung needs another rung of its own run.
- **its test is the stage:** no. **the stages:** L and K run the count stage and the distance stage once on their final trees, as a step of their sections: K edits Scala of the checker under `scala_src/` and a class of the checker's index, L the library that the stages read and, where R-1342's refusal is small, the checker's exclusion test; G, P and S run neither and list their files (`STAGE_BLIND`): their edits are in the code generator, the run time and one sentence of the specification, which the stages do not read.
- **expected checker count:** none declared; the count stays 0 and the distance 0 with `#crash none`, as the last landed gate leaves them (F-53). **expected checker crash:** none.

### G
- **slug:** `rung-compiled-generic-bridges`
- **worktree:** `/home/user/fortress-compiled-generic-bridges`
- **section:** `G. The code generator's generic methods and inherited bridges: a nullary big operator as an argument, an inherited generic method called by name, and the narrowing and tuple bridges of a later supertrait (R-1169, R-643, R-1170 and R-1234, with R-1281, R-1140 and R-1280)`
- **blurb:** four walls of the compiled ladder, rank 1 and the matrix write: a nullary big operator as another call's argument leaves a unit value on the stack, so SUM and BIG MAX over an array die (R-1169); a call of an inherited generic method names its finder by the subtrait's instance, so a Vector's + and - die (R-643); a trait's class does not forward a later supertrait's generic narrowing finders, so map and ivmap through Array die (R-1170), nor its tuple-joining bridges, so a matrix's write dies at offset (R-1234). The override bridge of R-1281 and the walls of R-1140 and R-1280 are run once after the forwarding's fix. One row at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each ladder program of your rows, its verdict before (the ladder note's) and after, from ladder.sh on your final tree.
  - Each line of a test whose asserted value changed, before and after.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - The files you edited, for STAGE_BLIND; a file edited beyond those named.
- **briefing** (18 keys, 11 checks):
  - ledger:1169 (check): a nullary big operator as another call's argument, which closes.
  - ledger:643 (check): an inherited generic method called by name inside another trait, as a Vector's + and -, which closes.
  - ledger:1170 (check): an array's generic map or ivmap called through the type Array, which closes.
  - ledger:1234 (check): the write m[i,j] := on the library's Matrix at offset of a pair, which closes.
  - ledger:1281 (check): an override bridge reached through a supertrait not the first, run once after R-1234's fix.
  - ledger:1140: a failing assert with a message, run once after R-1170's fix.
  - ledger:1280: a rank-2 range's every at BoundedRange's descriptor, run once after R-1234's fix.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-436 (check): the bridges at a narrower return type, and the limits that your rows remove.
  - F-378 (check): a compiled method takes a declared tuple parameter as its elements, and the bridges join them.
  - SPEC `basic/traits.tex#Method Declarations`: which declarations a trait's extenders inherit.
  - SPEC `basic/expressions/reductions.tex#Summations and Other Reduction Expressions`: the big operators whose nullary form R-1169's site compiles.
  - SRC `compiler/codegen/CodeGen.java#public void forOpExpr(OpExpr x) {` (check): R-1169's site; evaluateSubExprsAppropriately follows it.
  - SRC `compiler/codegen/CodeGen.java#private void narrowingBridges(TraitType tt) {` (check): the object pass of the bridges, which leaves out generic methods.
  - REC `The probe: bridges not forwarded through a later supertrait` (check): the cause of R-1170 and R-1234 in the library's classes and in two pairs of small programs.
  - REC `The probe: the call names the finder by the subtrait's instance`: R-643's two names.
  - REC `The probe: a unit operand of a nullary operator`: R-1169's bytecode.
  - REC `Forks the batch takes` (check): the defaults you build.

### P
- **slug:** `rung-compiled-pair-dispatch`
- **worktree:** `/home/user/fortress-compiled-pair-dispatch`
- **section:** `P. A dispatch method's arm for a pair: an object's or a trait's method overloaded at a pair, the library's Array2 and Array3, and a generic arm's answer (R-1054 and R-1278)`
- **blurb:** the model's first wall: every matrix and rank-3 array of the library fails the JVM's verification as its class loads, because the dispatch method of a method overloaded at a pair takes the pair as one value and its arm reads two locals (R-1054); 32 of the ladder's 75 programs stop there. Beside it, a dispatch method's generic arm that casts its answer at the template's parameter, so CovariantCollection's APPCOV dies (R-1278), checked and repaired where small. One row at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each ladder program of your rows, its verdict before (the ladder note's) and after, from ladder.sh on your final tree, and the first wall of each that still fails.
  - Each line of a test whose asserted value changed, before and after.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - The files you edited, for STAGE_BLIND; a file edited beyond those named.
- **briefing** (8 keys, 5 checks):
  - ledger:1054 (check): an object's dotted method overloaded at a pair and at another type, and its form in the library's Array2 and Array3, which closes.
  - ledger:1278 (check): a dispatch method's generic arm cast at the arm's own static parameters, which closes where small.
  - ledger:1171: the read at the pair's elements, which stands behind your arm on the library's matrices and is run 2's.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-378 (check): a compiled method takes a declared tuple parameter as its elements, and the bridges join them.
  - SPEC `basic/overloading.tex#Applicability to Dotted Method Calls`: the rule your dispatch builds.
  - REC `The probe: the arm of a dispatch method for a pair` (check): the arm's bytecode in Array2's class.
  - REC `Forks the batch takes` (check): the defaults you build.

### L
- **slug:** `rung-library-scalar-float`
- **worktree:** `/home/user/fortress-library-scalar-float`
- **section:** `L. The library's sized scalar extension and its float reader: strToFloat's exponent, a Vector or Matrix and a number that keep the size, and String's || at tuples of four to six (R-1343, R-1342 and R-1263)`
- **blurb:** three defects of the one library that the C5 draft and item 616's probes met: strToFloat reads no exponent, so microGPT's weights in E-notation read wrong with no error (R-1343); a Vector or a Matrix plus a number answers the unsized Array, so the checker loses the size (R-1342), whose sized declarations, the library's own pattern of DOT, the checker refuses today beside AdditiveGroup's own, a refusal that the rung traces and repairs first where small; and the api's String lacks the component's || at tuples of four to six, so a compiled println of such a tuple dies (R-1263). One row at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member, each declaration added to the api and the component.
  - Each test, failing on the base and passing after.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - R-1342's refusal by the checker: its cause, its row, and its repair or why it stays.
  - Each line of a test or of the library whose asserted value or text changed, before and after.
  - The two stages' tables on your final tree against the comparand, and the checker's timing before and after where you edited the checker.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - A file edited beyond those named.
- **briefing** (12 keys, 10 checks):
  - ledger:1343 (check): strToFloat takes an exponent's characters for digits, which closes.
  - ledger:1342 (check): the scalar extension answers the unsized Array, which closes once the sized declarations land.
  - ledger:1263 (check): the api's String lacks the component's || at tuples of four to six, which closes.
  - P-27 (check): a form that the library has for one rank and lacks for another goes into the library, in its own way.
  - P-157 (check): the arrays' scalar + and - stand beside the vectors' own, and the exclusion test that reads it.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - P-172: a decimal converts into RR64 with one rounding, the reading strToFloat's exact sum keeps.
  - `code:Library/FortressLibrary.fss#strToFloat(s: String): RR64 = do` (check): R-1343's site.
  - `doc:explorations/perf-probes/self-type-exclusion/REPORT.md#In short` (check): how the exclusion test came to accept the array block, and where it reads the self type and the bounds.
  - REC `The probe: the sized scalar extension under the checker` (check): the sixteen declarations, walk's run and the checker's refusal.
  - REC `The check's probe: the shape of fork L1's refusal` (check): the shape that the refusal needs and the one that passes, on the base build.
  - REC `Forks the batch takes` (check): the defaults you build.

### K
- **slug:** `rung-checker-c5-forms`
- **worktree:** `/home/user/fortress-checker-c5-forms`
- **section:** `K. The checker's forms that C5 met: a field without a type, a pair subscript assignment on the unsized Array, an exported varargs function without its return type, a generic function passed beside a generic call, and the cover's return clause at a generic declaration (R-837, R-1174, R-1341, R-1339 and R-1332)`
- **blurb:** five refusals or misses of the compiled checker that the C5 draft and the owed-rows probe met: an object's field without a type (R-837); a[p,q] := on the unsized rank-2 Array (R-1174); an exported varargs function that leaves out the return type that its api gives (R-1341); a generic function passed at an arrow parameter beside an argument that is itself a generic call (R-1339, fork K1); and the export check's cover, which reads no return clause at a generic declaration (R-1332). One row at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each line of a test whose asserted value or pinned message changed, before and after; each team test or library line that the checker now refuses or accepts.
  - The two stages' tables on your final tree against the comparand, and the checker's timing before and after.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - A file edited beyond those named.
- **briefing** (19 keys, 14 checks):
  - ledger:837 (check): an object's field declared without a type, which closes.
  - ledger:1174 (check): a rank-2 subscripted assignment on the unsized Array, which closes.
  - ledger:1341 (check): an exported varargs function without its return type, which closes.
  - ledger:1339 (check): a generic function passed beside a generic call, which closes at fork K1's default.
  - ledger:1332 (check): the export check's cover reads no return clause at a generic declaration, which closes.
  - ledger:1333: the code generator's half under the same reading of the cover, run 2's.
  - P-51 (check): the checker retries a call written as another call's argument, to unify inference across contexts.
  - P-156 (check): a tuple of Index types is an Index, so m[i, j] passes one index.
  - P-182 (check): the export check keeps the 2012 cover, a wider declaration satisfying the api's narrower ones.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-370 (check): the checker takes each type a declaration leaves out from the exported api's declaration of it.
  - SPEC `basic/objects.tex#Field Declarations`: a field declaration is syntactically a variable declaration.
  - SPEC `basic/inference.tex#The Static Arguments of a Call`: how a call's static arguments are inferred, R-1339's citation.
  - SPEC `basic/components/source-code.tex#Export Statements`: the cover and its return clause.
  - SRC `scala_src/typechecker/Thunker.scala#Must provide type for initializer` (check): R-837's first site.
  - SRC `scala_src/typechecker/impls/Operators.scala#case SSubscriptExpr(info @ SExprInfo(span, paren, _), obj, subs, Some(op), sargs) =>` (check): R-1174's site, where the subscripts and the value become the arguments.
  - SRC `scala_src/typechecker/impls/Functionals.scala#private def retypedApplication(preCandidates: List[PreAppCandidate],` (check): the argument retry of P-51, R-1339's site.
  - SRC `scala_src/typechecker/ExportChecker.scala#private def returnBelow(ta: TypeAnalyzer, g: JavaFunction, f: JavaFunction): Boolean =` (check): R-1332's site.
  - REC `Forks the batch takes` (check): the defaults you build.

### S
- **slug:** `rung-compiled-pair-read-run-size`
- **worktree:** `/home/user/fortress-compiled-pair-read-run-size`
- **section:** `S. The pair subscript, a size made at run time, a closure's capture and a generic cover: w[i,j] below Matrix, a call that opens a reflected size, a closure that captures a sized local, and an api declaration that a generic one covers (R-1171, R-1173, R-1335 with R-983, and R-1333)`
- **blurb:** run 2's rung, on run 1's landed tree: the read w[i,j] of the library's matrices and of an object below Matrix names a method at the pair's elements that no class answers (R-1171); a call that opens a reflected size to its static argument writes the checker's opened size name into class names and dies at load, so array of E at a size read at run time dies, which every microGPT needs for its corpus (R-1173), vectors first, then ranks 2 and 3; a closure in a generic body that captures a local whose type names a size dies where it is made (R-1335, with R-983's unread capture); and a compiled call of an api declaration that a generic one covers names the dropped one (R-1333). One row at a time, each with its test first.
- **points to report:**
  - Each row's fix as made, by file and member.
  - Each test, failing on the base and passing after; each expected failure promoted, by its old and its new name.
  - Each row that turned out not to be small, with what you found and the row's whole new line.
  - Each ladder program of your rows, its verdict before (the ladder's run on run 1's landed tree) and after, from ladder.sh on your final tree, and the first wall of each that still fails.
  - Each line of a test whose asserted value changed, before and after.
  - Each sentence of the specification that your change makes false, before and after.
  - Each open row that cites a file you edited, beyond your section's, and why it stays (P-180; fork X3).
  - The files you edited, for STAGE_BLIND; a file edited beyond those named.
- **briefing** (20 keys, 11 checks):
  - ledger:1171 (check): the read w[i,j] below Matrix, which closes.
  - ledger:1173 (check): a call that opens a reflected size dies at load, which closes.
  - ledger:1335 (check): a closure that captures a sized local it does not read, which closes.
  - ledger:983: the unread capture of a variable named as a static parameter, which closes with R-1335.
  - ledger:1333 (check): an api declaration that a generic one covers, called compiled, which closes.
  - ledger:1332: the checker's half under the same reading, run 1's.
  - P-41 (check): a size travels at run time as a descriptor, as a type argument does.
  - P-85: the array design's questions, which this rung leaves as they are.
  - P-182: the export check keeps the 2012 cover.
  - P-180: a defect fixed as the work goes, and its workaround dropped.
  - F-378 (check): a compiled method takes a declared tuple parameter as its elements, and the bridges join them.
  - F-270 (check): the checker opens a value of a trait whose comprises clause lists a type at a where-clause size.
  - F-129 (check): a size travels as a descriptor, and a reflected size runs compiled when dispatched on.
  - F-451: sized vectors run compiled, and the walls that this rung's rows are.
  - F-444: a compiled call names an api's uncovered declaration where the cover drops one.
  - SPEC `basic/trait-parameters.tex#Nat and Int Parameters`: the opening of a NatParam to its size.
  - SRC `compiler/codegen/CodeGen.java#public void forFnExpr(FnExpr x) {`: R-1335's site, the closure's class and its captures.
  - SRC `compiler/codegen/CodeGen.java#Function apiDeclarationAbove(APIName api, Functional d) {` (check): R-1333's site.
  - REC `The probe: the subscript at the pair's elements` (check): which classes answer the subscript, and at which descriptors.
  - REC `Forks the batch takes` (check): the defaults you build.

## 2. For the curator

### The words this record uses

- **Walk** is the interpreter. The **compiled path** first checks a program's types with the **checker**, then writes JVM bytecode with the **code generator**, and the **run time** runs it.
- The **one library** is the interpreter's library. At the **switch-over**, the compiled path moves onto it for good. Until then a compile reads it with `FORTRESS_LIBRARY=one`.
- A **row** is one known defect in the gap ledger. An **expected-failure test** is a test known to fail and marked so; to **promote** it is to make it a plain test once the fix lands.
- A **rung** is one piece of work, built by one worker and checked by a second, the skeptic. A **run** is one launch of the batch workflow. The **gate** is the full test pass before a run lands.
- The **ladder** is 53 microGPT-shaped programs, from one printed line to one forward step of the model, each run under walk and then compiled on the one library (`compile-ladder/plan-39/probes/ladder.md`). A **wall** is the first failure a program meets there.
- A **fork** is a choice that the batch makes. Its **default** is the way it builds unless you say otherwise.
- The **milestone** is phase 4's first: a matrix and the library's `DOT` compiled on the one library, in a landed tree, under the gate.

### The go

Your go of 19:33 UTC took the seven rows of the coordinator's proposal, in the order of your point of 13:05 UTC: the ranks in increasing complexity, sizes on the small case first. Your words of 19:4x and 19:5x UTC took out the timing against Java and the separate milestone programs, and added C5's findings where they fit. So:

- Each wall's rung adds its own gated test, failing before its fix and passing after (P-102). No rung writes a matrix or `DOT` program apart from its rows.
- After each landing, the ladder runs again on the landed build (`compile-ladder/plan-38/probes/ladder.sh`, the script of the plan-39 note). Its new count shows how far the batch reached toward the milestone.
- C5's library and checker findings join run 1 as two rungs of their own, L and K, since no rung of the target edits their files.
- No rung changes a line of microGPT.

One fork reads a decision on record anew, R-1339's at P-51; the batch builds its default (section 3).

### The two runs

- **Run 1, climb batch 39, four rungs:** G, the code generator's generic methods and inherited bridges; P, a dispatch method's arm for a pair; L, the library's sized scalar extension and its float reader; K, the checker's forms that C5 met. 17 rows, 3 of them run once after a sibling's fix, and one new row that L files.
- **Run 2, climb batch 39b, one rung:** S, the pair subscript, a size made at run time, a closure's capture and a generic cover. 5 rows. It runs on run 1's landed tree.
- **Why two runs.** Six of the seven target rows have their fix in one file, the code generator's `CodeGen.java`. No gather can merge two rungs' edits of one file, so the target runs as one code-generator rung a run. Run 1 takes rank 1 and the matrix write in G, and the matrices' load wall in P, whose fix sits in another file, `OverloadSet.java`. Run 2 takes the matrix read and the run-time size, which rest on run 1's fixes: the read goes through P's repaired dispatch, and the run-time size's matrix cases need the matrices to run.
- **One change from the brief's grouping.** The brief put R-1234, the matrix write, in run 2 behind R-1054. The planner's probe found its cause apart from R-1054 and the same as R-1170's: a trait passes on the bridges of its first supertrait only (section 9). So G repairs both at once in run 1; a second worker in run 2 would repair the same code again. The library's own matrix write is seen once P's fix lands too, at run 1's landing (fork X1).

### Run 1, rung by rung

Each program is shortened to the lines that matter. "Today" is the base, `690f0eaa69`.

**G. The code generator's generic methods and the bridges of a later supertrait.**

- What it changes: the code generator only.

      a: Vector[\RR64,4\] = vector[\RR64,4\]()
      b: Vector[\RR64,4\] = vector[\RR64,4\]()
      (fill a and b)
      s: RR64 = SUM a
      c = a + b

- Today, compiled on the one library: `SUM a` dies, 'IncompatibleClassChangeError: Class FVoid does not implement the requested interface Arrow…'. Written with the clause form, `SUM[x <- a] x`, it runs. And `a + b` dies, 'NoSuchMethodError … Vector⟦RR64,4⟧.ivmap…'.
- After: both print what walk prints.
- Its other rows: a vector's `map` or `ivmap` called through the type `Array`, as each of microGPT's seven elementwise operators does, which dies today; and a matrix's write `m[i,j] := x`, which dies at `offset` once the matrix loads. The last two have one cause: a trait passes on to its objects the hidden helper methods of its first parent only, and `Vector`'s and `Matrix`'s array parent is their second. Three rows of the same family are run once after that fix, and closed where it cures them: an inherited `override` through a later parent; a failing `assert` with a message; and `every` on a rank-2 range.

**P. A dispatch method's arm for a pair.**

- What it changes: the code generator's dispatch methods only.

      m: Matrix[\RR64,3,4\] = matrix[\RR64,3,4\]()
      (r, c) = m.sizes
      println(r " " c)

- Today, compiled on the one library: the run dies before its first line, 'VerifyError: Bad local variable type … Array2⟦RR64,0,3,0,4⟧ … @37: aload_2'. Every matrix and every rank-3 array of the library dies so as its class loads: 32 of the ladder's 75 programs stop there first.
- After: it prints `3 4`. Four ladder programs that stop only there run: the sizes of a matrix, a rank-3 transpose in two spellings, and a rank-3 row view.
- Its other row: a dispatch method that casts a generic declaration's answer to a class named at the declaration's own type parameter, so the library's `APPCOV` dies compiled; repaired where the cure is small.

**L. The library's sized scalar extension and its float reader.**

- What it changes: the one library, and the checker's overloading check where it refuses the library's new declarations.

      x = strToFloat("4.760494799422893E-5")

- Today, on both paths: `x` is `4.760494799422895`, with no error. The reader takes `E`, `-` and `5` for digits. microGPT's weight files write such numbers, so C5's loader splits the exponent off itself.
- After: `x` is the number written, read exactly and rounded once.
- Its other rows: `v + 1.0` for a `Vector[\RR64,3\]` answers the unsized `Array[\RR64,ZZ32\]` to the checker, so `z: Vector[\RR64,3\] = v + 1.0` is refused; the library gains `+`, `-`, `MIN` and `MAX` between a `Vector` or a `Matrix` and a number that keep the size, in the pattern of its own `DOT` there. The checker refuses those declarations today beside `AdditiveGroup`'s own `+`, though by your rule P-157 they stand: the rung traces that refusal and repairs it first, where small (fork L1). And a compiled `println` of a tuple of four to six elements dies, since the library's interface lacks `String`'s `||` at those tuples; the interface gains them.

**K. The checker's forms that C5 met.**

- What it changes: the checker only.

      object Box(a: ZZ32)
        sz = a + 1
      end

- Today, compiled: refused, 'Must provide type for initializer'. Walk runs it.
- After: `sz` takes the type of `a + 1`, as a local binding does.
- Its other rows: `a[p,q] := v` on the unsized rank-2 `Array` that `array[\E\](r, c)` answers, refused though the read `a[i,j]` passes; an exported function with a varargs parameter that leaves out the return type that its interface gives, refused; a generic function passed as an argument beside an argument that is itself a generic call, as C5's `rows(sm, x4 lm^T)`, refused though `rows(sm, v)` passes (fork K1); and a component whose generic declaration answers `Object` where its interface's narrower declaration answers `ZZ32`, which compiles today and whose caller then dies: after, the export check refuses it.

### Run 2, the one rung

**S. The pair subscript, a size made at run time, a closure's capture and a generic cover.**

- What it changes: the code generator and the run time's instantiation of a generic call, and one sentence of Appendix I.

      n = |documents|                (a count read from a file)
      a = array[\RR64\](n)
      a[0] := 1.0

- Today, compiled on the one library: it dies at load, 'NoClassDefFoundError: n#86$RTTIc'. The checker names the size that it reads off `reflect(n)` with a private name, and the code generator writes that name into class names.
- After: `a` is an array of `n` numbers, its size read off the reflected value when the call runs; vectors first, then matrices and rank-3 arrays.
- Its other rows: the read `m[i,j]` of the library's matrices and of a program's object below `Matrix`, which names a method at the pair's two elements that no class answers, while `m.get((i,j))` runs; a closure in a generic body, where a local named `n`, `m`, `r` or `v` has a sized type, that dies where it is made, as Adam's `m` and `v` may; and a compiled call of an interface's `f(x: ZZ32)` that a generic `f[\T\](x: T): T` covers, which names the dropped declaration and dies, where walk prints its value.

### The merge

- In each run, no two rungs edit one file of the code, the library, the tests or the specification.
- In run 1 no rung edits the specification: no sentence of Appendix I or of a note names a row of run 1, by grep. In run 2, S rewrites one sentence of Appendix I, on the opening of a reflected size, which its fix makes false.

### The measures

- **The checker count and the distance** stay 0 and 0. L and K run them, since they change what the two read.
- **microGPT:** no line changes. Its quick checks under walk stay 7 of 7, checked at each commit stage. L adds declarations of `+`, `-`, `MIN` and `MAX` between a sized array and a number, which walk chooses at microGPT's `v + c` and `c - v` in place of the generic ones. They compute the same values (section 9's walk run), and the quick checks are the cover.
- **The ladder:** 11 of 53 rungs run as written today. If no wall stands behind the ones taken, run 1 can bring it to 25: rungs 10 and 11 (R-1169), 14 (R-643), 22 to 28 (R-1170), and 13, 31, 33 and 36 (R-1054). Run 2 can bring it near 45: the matrix programs behind R-1234 and R-1171, and the six of R-1173. The other 8 stand at the model's own types under the checker (7, F-58, phase 5) and at `File` (1, R-1172). A fix of one wall can show another behind it (F-443), so these are bounds, not forecasts. The ladder's run after each landing gives the true count.
- **The milestone:** the library's `DOT` over two vectors already runs compiled (ladder rung 8). After run 1, a matrix's class loads and its sizes run, and a matrix's write reaches its store. After run 2, a matrix is written and read, and the products `m v` and `m n` are the next ladder programs to try (rungs 15 and 16).
- **Rows closed:** run 1 up to 17, and L's new row where its repair lands; run 2 up to 5; if each row stays small. A row that turns out larger is reported and stays open with its text corrected.
- **The record's text:** 13 FACTS entries name a row that the batch closes, and F-370 states the rule that R-1341's fix extends; two passages of the workers' skill name a row (section 6).

### What the batch leaves out

Each with one line; section 5 gives each its home.

- **R-405**, an untyped parameter, refused 'Missing parameter type for': the specification asks for its type to be inferred and describes no rule, so it needs a design.
- **R-1340**, C5's helper typed `Any` under the count: its cause is not found; a probe comes first.
- **R-1181 and R-13**, an import alias that binds nothing: the parser, off the model's path; the batch after.
- **C5's elementwise operations by rank** (`/`, `×`, `SQRT`, `exp`, `log`, `>`, `MAX` between arrays): no row; moving them into the library is P-27's work and needs a design of its own.
- **R-1334**, an array literal of numerals in a typed tuple, and **R-1336**, a call inside an object that runs a top-level function its method shadows: checker rows outside K's sites; R-1334's fix is R-1151's, with the numerals rungs.
- **R-1337 and R-1338**, two walk defects of the static-hyperparameters probe: no rung of this batch edits walk.
- **R-1172**, `File` against `FileSupport`: not this target, and no rung edits `FileSupport.fsi`; with **R-1279, R-1161 and R-995**, the step's other walls, it stays on PLAN's step 2.
- **PLAN's list "Into climb batch 39, beside its target"**, written at 09:39 UTC that day (the numerals' three rungs, the two transaction rungs, R-770's follow-ups, the triage's 33 fixes, R-1130, `ExclusionOracle`, R-1314 with R-871, R-1334, R-980): your go of 19:33 UTC took the seven rows, so each stays on that list for the batch after. R-1332's test is K's.
- **The model's own types under the checker** (F-58): phase 5.
- **The open rows that cite the rungs' files and are not taken:** each with its reason in section 5.

### The forks that wait for you

None waits. One reads a decision on record anew, and the batch builds its default:

- **K1, R-1339:** a generic function passed as an argument beside an argument that is itself a generic call, as `rows(sm, x4 lm^T)`. The row leaves to you whether the checker infers the passed function's static arguments from the other argument's type. The coordinator reads your P-51 as settling it ("the curator wants the type inference rules unified across contexts"). Default: the checker infers them, and C5 drops `[\vocabSize\]` there. The other way: the checker refuses it, and a program writes the static argument, as C5 does today. No line of microGPT changes either way.

### Cost and time

The agents run on the regular tiers.

- **Run 1: about 4.3 million tokens written, 5.5 million with the reserve. The range is 3.4 to 6.5 million. About 7 hours, 9 hours with the reserve; 11 if the table's minutes hold.**
  - The rungs with their skeptics, about 3.0 million: G about 1.1 million (four walls of the code generator and three checks, at 250 thousand a wall, above climb batch 38's 146 to 166 thousand a row, since each wall is a code-generator trace); P about 0.5 million; L about 0.6 million, of which R-1342's checker refusal is the unknown, about 0.25 million; K about 0.8 million (five checker rows at about 150 thousand, and the checker's timing).
  - The fixed roles at climb batch 38's, about 1.3 million (the gather 485 thousand, the review 457 thousand, the first gate about 145 thousand, the commit stage 130 thousand, the disk check 66 thousand), and about 1 hour 45 minutes from the gather's start.
  - The reserve: two rulings, two repairs and two gates, about 1.2 million and 2 hours 20 minutes.
  - The rung stage: the table's 760 expected minutes at two agents at a time are about 6 hours 20 minutes before the skeptics' share; climb batch 38c's rows ran at about a quarter of their table minutes (its rung D, 74.5 minutes against 280), so about 4 hours 30 minutes with the skeptics' share is the likely figure, and the table's about 9 hours the bound. The check-ins cover the bound (section 6).
- **Run 2: about 2.5 million tokens written, 3.7 million with the reserve. The range is 1.9 to 4.5 million. About 6 hours, 8 hours with the reserve.** S about 1.2 million, R-1173 its largest and least known part (0.5 million, a guess); the fixed roles about 1.3 million; the reserve as run 1's. One rung runs alone, so its worker's time is the run's path, about 4 hours 40 minutes with its skeptic.
- **Each landing's own work** comes on top, about 1.5 to 6 million a landing by the last reviews.
- **The disk.** The script stops a run under 1.5 GiB a rung plus 4 GiB: 10 GiB for run 1, 5.5 GiB for run 2. At the planner's reading, 19:37 UTC, `df -P /home/user` showed 41,729,068 blocks of 1,024 bytes available, which the `cloud-container` skill warns can mislead.

### Your review list from this record

Nothing waits for your answer. For your sight, once they land:

- **A program the checker will refuse that compiles today** (R-1332, K): a component whose generic declaration answers a wider type than its interface's narrower declaration that it covers, as `f[\T\](x: T): Object` for `f(x: ZZ32): ZZ32`. By the coordinator's reading of the cover at the call's instance (R-1333's notes), the cover holds only where the generic's answer at that instance lies below the interface's; `Object` never does.
- **A compiled call that runs where it dies today** (R-1333, S): under the same reading, a call of an interface's `f(x: ZZ32)` that `f[\T\](x: T): T` covers names the generic declaration.
- **Programs the checker will accept that it refuses today** (K): a field without a type; `a[p,q] :=` on the unsized `Array`; an exported varargs function without its return type; and, at fork K1's default, R-1339's call.
- **The library's interface gains declarations** (L): `+`, `-`, `MIN` and `MAX` between a `Vector` or a `Matrix` and a number, keeping the size, and `String`'s `||` at tuples of four to six; the interface's comment that the scalar extension loses the size is rewritten. Walk now chooses the sized declarations at a vector or a matrix; the values do not change.

## 3. The forks, with their defaults

**Consequential** means what the `coordinator` skill's `SKILL.md`, "The curator's role and decisions", gives: it reverses, bends or reads anew a decision on record; it touches microGPT's lines, speed or readability; it chooses among ways that the record does not settle, where the three principles split or are silent; or it cannot be undone.

### The consequential fork

- **K1, R-1339, the static arguments of a function passed beside a generic call.** The row: "Whether the rule should instantiate by those arguments' types is the curator's to decide." P-51's decision is that the checker retries a call written as another call's argument against each declaration's parameter type, "Why: the curator wants the type inference rules unified across contexts, which covers cases that the team did not build." The retry instantiates a candidate's parameter types "by the other arguments (writesStaticArgs) and the call's expected type alone" (`Functionals.scala`, the comment above `retypedApplication`), so the arguments that it types again never instantiate the passed function's parameter type. Ways: (a) the retry instantiates the candidate's parameter types also by the types of the arguments that it typed again, so `app(half, same(v))` checks as `app(half, v)` does; (b) as built: refused, and the program writes the static argument. **Default: (a),** the coordinator's reading of P-51. What each way changes for microGPT: no model line; C5's `rows(sm[\vocabSize\], x4 lm^T)` can drop its static argument under (a). It is reversible: one test's verdict.

What the record settles, and so is no fork:

- **That these defects are fixed now:** the curator's go of 19:33 UTC on the seven rows; P-180 for each row that a rung's file holds and that needs no decision; his word of 19:5x UTC for C5's findings.
- **R-1342's declarations:** P-27 ("a form that the library has for one number type, rank or sibling trait and lacks for another is the plainest case"), in the library's way, its `DOT` and juxtaposition between a `Vector` or `Matrix` and a `T` (`Library/FortressLibrary.fss:2888-2898`, `:3301-3311`); P-157 for their standing beside `AdditiveGroup`'s own.
- **R-1343:** the decimal's exact value rounded once, as a numeral with a radix point converts (P-172).
- **R-1174:** review-queue item 579, settled by the triage of 2026-12-08: "`m[i, j] := v` passes `(i, j)` to a subscripted assignment's tuple index, as `m[i, j]` passes it to the subscript", by P-156.
- **R-1332 and R-1333:** the cover read at the call's instance, the coordinator's reading in R-1333's notes, from P-48 and the Return Type Rule read per instance; R-1332's `Object` is refused under either reading of the owed-rows probe (`compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "Questions for the curator"), and R-1333's call runs under the coordinator's.
- **R-1173's sizes at run time:** P-41, a size travels as a descriptor; F-270, the checker's opening, way 4a of the array design, is built and stays; P-85's third question, whether a factory for a size known only at run time answers the unsized `Array`, is untouched, since `array[\E\](n)` already answers `Array[\E,ZZ32\]`.
- **R-837:** the specification's `FldDecl` lets a field leave out its type (`basic/objects.tex`, "Field Declarations": "A field declaration in an object declaration is syntactically identical to a variable declaration").
- **R-1341:** F-370, a declaration takes the types that it leaves out from its api.

No rung edits a line of `explorations/run-c4/src/` or `explorations/apl/mg/`.

### Forks the batch takes

Each fork below builds within a decision on record or chooses where the record leaves an implementation open, and each can be undone.

1. **X1. One record, two runs.** Run 1 is G, P, L and K; run 2 is S, on run 1's landed tree. **Default: so.** The reasons: six of the seven target rows are fixed in `compiler/codegen/CodeGen.java`, so each run holds one code-generator rung; P's file is `compiler/OverloadSet.java`; L's and K's files are the library and the checker. Run 1 takes rank 1 (R-1169, R-643, R-1170), the matrices' load wall (R-1054) and the matrix write (R-1234); run 2 the matrix read (R-1171), whose library form goes through P's dispatch, and the run-time size (R-1173), whose matrix cases need matrices that run. Ways not taken: R-1234 in run 2, as the brief first placed it, since the planner's probe found its cause the same as R-1170's, a forwarding that G repairs once for both (section 9); a third run for R-1173 alone, which costs a third landing's fixed roles, about 1.3 million tokens and 2 hours, for a row that S takes after its first.
2. **X2. What the batch takes.** The seven target rows; with them, by P-180 and as one mechanism, R-1281 and R-1280 (G, after R-1234's fix), R-1140 (G, after R-1170's), R-1278 (P), R-983 (S, with R-1335); the probes' rows that sit in a rung's file, R-1332 (K), R-1333 and R-1335 (S); C5's rows at the coordinator's reading of his word, R-1343, R-1342 (L), R-837, R-1174, R-1341 and R-1339 (K); and R-1263 (L), which cites the api that L edits. **Default: so.** A row run once after a sibling's fix is closed only if its test then passes; otherwise it is repaired in its own site only where small, else reported.
3. **X3. One row at a time.** Each rung takes its rows in its section's order, each with its test first and its own commit. A row that turns out not to be small, because its fix reaches past the members that its section names or its test cannot be written as the section gives it, is reported: its row stays open, with its whole new line in `record.md`, and the rung goes on to its next row. **Default: so.** For P-180, each rung lists the open rows that cite the files it edits (`ledger.py find --open --all --cites FILE`) and says in its report why each stays; section 5 gives the planner's reading of each, and the rung fixes no row beyond its section's. A row that the worker does not reach is reported as not started and stays open.
4. **G1. The code generator's names and bridges.** A call of an inherited generic method names its finder by the declaring trait's own schema, as the finder is written; each trait's class forwards, for each supertrait that its class does not extend, that supertrait's narrowing finders and tuple-joining bridges as it forwards its declared methods, and every object below inherits them; a nullary operator's one operand `()` is no operand, as a function call's is. **Default: so.**
5. **P1. A pair at a dispatch method of one value.** Where the dispatch method takes the pair as one value, the arm tests that value against the pair's type and passes its elements to the member's method at its elements' descriptor (F-378). A generic arm's answer is cast to the dispatcher's range where its own return type names the arm's static parameters. **Default: so.**
6. **L1. R-1342's refusal by the checker.** The rung first writes a test of a program's own sized operator beside a self-typed group's `+` that P-157's reading accepts and the checker refuses, traces the refusal in the exclusion test, and repairs it where small, with its row; then the sixteen sized declarations. **Default: so.** The shape that the refusal needs, by this check's probes on the base build (section 9, "The check's probe: the shape of fork L1's refusal"): the sized declaration's first parameter type is itself an instance of the self-typed trait, as `Vector[\T,n\]` extends `AdditiveGroup[\Vector[\T,n\]\]`; without that extension the pair passes, and neither the size parameter nor the bound is the cause. Way not taken: R-1342 left out with the refusal filed as a row, which the coordinator named as the fallback where the rules refuse it; by P-157's reading they do not (section 9). If the refusal is not small, the rung reports it, files its row, and R-1342 stays open.
7. **K2. The checker's five forms.** A field without a type takes its initializer's type, at each site of R-837's row; a subscripted assignment, whose argument tuple is the value and then the subscripts, nests the subscripts as one tuple where a candidate takes one index, so that `(v, (i, j))` fits as the read's argument tuple `(i, j)` fits the one index, and keeps them flat for a candidate that takes them apart, as `Array2`'s subscripts at an open range and an index; `ApiTypeExtractor` matches a varargs parameter with the api's; the cover's return clause at a generic declaration is read at the instance that the exported declaration's parameter types give. **Default: so.**
8. **S1. A size made at run time.** Where a call's static arguments hold a size that the checker opened (its fresh name `n#k`), the code generator instantiates the callee when the call runs, its size's descriptor read off the opened value (P-41), as a dispatch method's generic arm instantiates its declaration (`RTHelpers.loadClosureClass`, from `OverloadSet.java:1776-1840`); no class name that it writes holds an opened size, and a type that names one is written without it, at its nearest supertype that names none. **Default: so.** Ways not taken: the checker no longer opening such a value, which undoes way 4a (F-270); a size made by `reflect` as a field of the array's store, which is P-85's second question, open.
9. **S2. The pair read and the closure's capture.** The read `w[i,j]` finds a method at the pair's elements: each trait that fixes a generic supertrait's index at a tuple answers the generic subscript at the tuple's elements too, forwarded as G forwards a later supertrait's bridges. A closure captures no variable that its body does not read (R-983), which removes R-1335's mismatch; where a captured local is read, its type's sizes name the closure's class as its call site does. **Default: so.**

## 4. The rungs

Each rung's section is its worker's brief. The briefing keys of section 1 give the decisions, rows and code that the rung rests on. A line citation of run 1's sections is of `main` at `2469cae745`, whose original tree is `690f0eaa69`; a line citation of run 2's section is of the same tree, to be read again on run 1's landed tree before run 2's launch: where a section cites a file that run 1 edited, find its place by its member and its words. The record's forks are section 3's. The skill is cited by its sections.

Every rung works its rows in its section's order, one at a time (fork X3): for each row, its test first, seen failing on the base through the harness with the expected failure echoed (`tests-writing.md`, "The order"), then its fix, its test passing, and its own commit. A row that turns out not to be small is reported, not widened. Each promoted expected-failure test keeps its files, renamed without `XXX` and its keys rewritten to the behaviour after the fix (`tests-writing.md`, "Promoting an `XXX` test"). A one-library run test goes in `one_library_tests/`, as a plain `compile` and `run` test with `run_out_contains=PASS`, its program asserting its values inside; it runs against the one library's fourteen jars, which a build that empties the caches sends you to compile again (`tests-running.md`, "Compiled tests"). A ladder program is run with `explorations/compile-ladder/plan-38/probes/ladder.sh <your tree> <Program>...`, after those jars are in your tree's caches; its verdicts before are the ladder note's, `compile-ladder/plan-39/probes/ladder.md`, section 2, for run 1, and the ladder's run on run 1's landed tree for run 2.

### G. The code generator's generic methods and inherited bridges: a nullary big operator as an argument, an inherited generic method called by name, and the narrowing and tuple bridges of a later supertrait (R-1169, R-643, R-1170 and R-1234, with R-1281, R-1140 and R-1280)

**The mission.** Rank 1 of the compiled ladder, and the matrix write behind the load wall. Four walls stand between a compiled program and the one library's vectors and matrices: `SUM a` and `BIG MAX a` over an array, a `Vector`'s `+` and `-`, an array's `map` and `ivmap` called through the type `Array`, which each of microGPT's elementwise operators calls, and a matrix's `m[i,j] :=`. Their sites are in the code generator's `compiler/codegen/CodeGen.java`: the operands of an operator, the name that a call of a generic method gives its finder, and the bridges that a trait's class passes on to the objects below it. The last two walls have one cause, read in the library's jar and shown by two small programs: a trait's class of default methods extends its first supertrait's class only, and for each later supertrait it forwards the declared methods but not that supertrait's bridges. You fix the rows one at a time, with the JVM's verifier on, as `bin/fortress run` leaves it.

**The decisions this rung builds.** P-180; P-37: the prelude gains nothing. Section 3's forks X2, X3 and G1.

**What you build, in order.**
1. **R-1169, a nullary big operator as another call's argument.** The tests: `compiler_tests/NullaryBigOperatorArgument.fss` with `NullaryBigOperatorArgument.test` (`link`, `run`, `run_out_contains=PASS`), the row's reproducer as a test that asserts the name it gets, red on the base with 'IncompatibleClassChangeError'; and `one_library_tests/OneLibraryRunReductionOverArray.fss` with its `.test`, asserting `SUM a` and `BIG MAX a` over a `Vector[\RR64,4\]` (the ladder's rungs 10 and 11). The fix (fork G1): `forOpExpr` (`CodeGen.java:6075-6108`) evaluates its operands through `evaluateSubExprsAppropriately` (`:6114-6136`), which visits an operand `()` and pushes its value, where `evalArg` pushes nothing for it (`:8427-8428`); give a nullary operator's `()` no operand. Ladder: `L10SumArr`, `L11MaxArr`.
2. **R-643, an inherited generic method called by name.** The tests: promote `compiler_tests/XXXInheritedGenericMethodCalledByName` with `InheritedGenericMethodCalledByNameLink.test` to `InheritedGenericMethodCalledByName`, a link and a run with `run_out_contains=PASS`; and `one_library_tests/OneLibraryRunVectorSum.fss` with its `.test`, asserting `a + b`, `a - b` and `-a` of two `Vector[\RR64,4\]` (the ladder's rung 14). The fix (fork G1): the generic branch of `forMethodInvocation` names the finder from the checker's overloading schema (`CodeGen.java:7838-7856`, `NamingCzar.genericMethodName(method, (ArrowType) overloading_schema, thisApi())`), the schema as the receiver's instance of the declaring trait writes it, while `generateGenericMethod` names the finder from the declaration with its trait's own static parameters (`:3183`); name the call's finder as the declaration's is named. Ladder: `L14VecArith`.
3. **R-1170, a later supertrait's generic narrowing finders.** The tests: `compiler_tests/GenericNarrowThroughLaterSupertrait.fss` with its `.test`, a link and a run, the probe's program `compile-ladder/plan-39/probes/rung-causes/GenericNarrowNotFirst.fss` under that name, red on the base with 'AbstractMethodError'; and `one_library_tests/OneLibraryRunArrayMapThroughArray.fss` with its `.test`, the row's reproducer asserting both of its values. The fix (fork G1): `dumpOverloadedMethodChaining`'s generic narrowing branch (`CodeGen.java:1759-1792`, the finder written at `:1765-1787`) writes the forwarding finder in the declaring trait's class; a class that does not extend that trait's class, as `Vector`'s, which extends `AnyVector`'s (`forTraitDecl`, `:6292`: a trait's class extends its first supertrait's), gets the declared methods forwarded by `dumpMethodChaining` (`:1090-1218`, which leaves out the first supertrait's methods, `:1112-1120`) and not that finder. Forward it too, through each supertrait that a class does not extend, so that every object below answers at the inherited schema. Then run R-1140's pair, `one_library_tests/XXXOneLibraryRunAssertMessage.test` with `OneLibraryRunAssertMessageLink.test`, once: if it passes, promote it and close R-1140; else leave it and say what it prints. Ladder: `V05Times`, `V06DivArr`, `V07DivScalar`, `V08Greater`, `V09Sqrt`, `V10Exp`, `V11Log`.
4. **R-1234, a later supertrait's tuple-joining bridges.** The tests: `compiler_tests/TupleBridgeThroughLaterSupertrait.fss` with its `.test`, a link and a run, the probe's `TupleBridgeNotFirst.fss` under that name, red on the base with 'AbstractMethodError ... off'. The fix (fork G1): the same forwarding for the bridges that `joinsTupleElements` asks of `generateForwardingFor` in the shadowed branch (`CodeGen.java:1750-1758`): `Array2`'s class holds `offset` and `toIndex` at the boxed pair, and `Matrix`'s, which extends `AnyMatrix`'s, does not. The library's matrix write still stops at the load wall, P's row, until both rungs land; run `L07Mat2` with the verifier off, as `ladder.sh` does after a load failure, and report where it stops then (the ladder note: R-1234; after your fix, R-1171 is expected). Then, each once: R-1281's pair, `compiler_tests/XXXOverrideBridgeInheritedTarget.test` with `OverrideBridgeInheritedTargetLink.test`: if it passes, promote it and close R-1281; if it fails and its cure is the same forwarding in `overrideBridges`, make it with the pair as its test; else report it. And R-1280's program, `tests/RangeBoundedEveryForward.fss`, compiled on the one library: if it runs, write `one_library_tests/OneLibraryRunRangeEvery.fss` with its `.test` from it and close R-1280; else say where it stops.
5. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, on your final code.

**The stages.** None: your edits are in the code generator. List your files (`STAGE_BLIND`). If a fix of yours edits a file under `Library/` or `ProjectFortress/LibraryBuiltin/`, report it as a file beyond those named.

**Rows.** The gather closes each fixed row through `ledger.py close`: 1169, 643, 1170 and 1234, and 1140, 1281 and 1280 where their tests pass.

**Specification.** `grep -rn '~1169\b\|~643\b\|~1170\b\|~1234\b\|~1281\b\|~1140\b\|~1280\b' Specification --include=*.tex` prints nothing on the base: list any sentence that your change makes false, or none.

**For the landing.** FACTS entries that name your rows: F-443 (R-643, R-1140, R-1280, among the runs that die), F-451 (R-643's kind at `scale`), F-436 (its limits: generic methods left out of the object pass, R-1170 and R-1140; the bridge through a supertrait not the first, R-1281). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `compiler/codegen/CodeGen.java` (`forOpExpr`, `evaluateSubExprsAppropriately`, the generic branch of `forMethodInvocation`, `dumpOverloadedMethodChaining`, `narrowingBridges`, `overrideBridges` and `dumpMethodChaining`, the forwarders that a class writes for a supertrait that it does not extend); `compiler/NamingCzar.java` only if a finder's name is formed there; your tests and the tests promoted. Not: `compiler/OverloadSet.java`, rung P's; the library, rung L's; the checker, rung K's; walk; microGPT.

**Reserved points.** A model line: none. A program of the compiled tracks that changes its verdict, besides your tests.

**Overlaps by file.** None.

### P. A dispatch method's arm for a pair: an object's or a trait's method overloaded at a pair, the library's Array2 and Array3, and a generic arm's answer (R-1054 and R-1278)

**The mission.** The model's first wall. Every matrix and rank-3 array of the one library fails the JVM's verification as its class loads, and 32 of the ladder's 75 programs stop there. The cause is R-1054's: a method overloaded at a pair parameter and at another type gets a dispatch method that takes one value, and its arm for the pair reads the pair's elements from two locals that the method does not have. In `Array2` it is the subscript, overloaded at the pair index, at a range of pairs and at the open range. The arms are written by `compiler/OverloadSet.java`, which a compiled object's or trait's dispatch method and a top-level overloaded function's share. Beside it, a dispatch method's generic arm that casts its answer to a class named at the template's own parameter. You fix the rows one at a time, with the JVM's verifier on.

**The decisions this rung builds.** P-180; P-37. Section 3's forks X3 and P1.

**What you build, in order.**
1. **R-1054, the arm for a pair.** The tests: promote `compiler_tests/XXXOverloadedMethodTupleParameterCompiled` with `OverloadedMethodTupleParameterCompiledLink.test` to `OverloadedMethodTupleParameterCompiled`, a link and a run that asserts walk's values, 12 and 99, and prints `PASS`; and two one-library run tests, each red on the base with 'VerifyError': `one_library_tests/OneLibraryRunMatrixSizes.fss`, a `Matrix[\RR64,3,4\]`'s `sizes` and `|m|` (the ladder's rung 13), and `one_library_tests/OneLibraryRunRankThreeArray.fss`, a rank-3 array written by `t[p,i,j] :=` and read by `t.get((p,i,j))` (the ladder's rung 36's own lines). The fix (fork P1): in `generateCall` (`OverloadSet.java:1436-1904`), an arm whose member has one parameter of a tuple type makes its type tests from the tuple's elements (`:1468-1485`) and loads each element from `argumentLocal(j, firstArgIndex)` (`:1877-1882`); where the dispatch method takes the pair as one value, test that value as the pair and unpack its elements before the call at the member's descriptor. The dispatch method takes one value because `partitionByMethodArgCount` groups the members by their number of parameters (called at `CodeGen.java:1797`, rung G's file): repair the arm, not the partition. Read `Array2`'s subscript dispatch with `javap -p -c` before and after (section 9). The one library's `RangeInternals` has the form too, at `FullRange2D`'s and `FullRange3D`'s `opr[ ]` (the row): run one of them once. Ladder: the 32 programs whose first wall is R-1054 (the ladder note, section 3, wall 1), with the verifier on; `L13Sizes`, `V14Transpose3`, `V16TransposeOp3` and `V19Row3` are expected to run, and the others to stop at a wall behind, as R-1234's, which rung G repairs in its own tree, or R-1171's: report each one's first wall.
2. **R-1278, a generic arm's answer.** The test: `one_library_tests/OneLibraryRunCovariantAppend.fss` with its `.test`, `APPCOV` of `CovariantCollection` as `tests/simpleBig.fss` calls it, asserting the result's size and elements, red on the base with 'ClassCastException'. The fix (fork P1): `generateCall` casts an arm's answer to the arm's return type (`OverloadSet.java:1860-1869`) wherever `armResultIsCastToRange` (`:2058-2065`) says no; where that return type names the arm's own static parameters, leave the cast to `castArmResultToRange`, the dispatcher's range. Not traced past the row: if the cure is not that cast, report the row as not small.
3. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, on your final code.

**The stages.** None: your edit is in the code generator's dispatch methods. List your files (`STAGE_BLIND`).

**Rows.** The gather closes each fixed row through `ledger.py close`: 1054, and 1278 where its test passes. R-1054's row is rewritten by your report if its one-library sites are wider than it names: it names `RangeInternals` only.

**Specification.** `grep -rn '~1054\b\|~1278\b' Specification --include=*.tex` prints nothing on the base: list any sentence that your change makes false, or none.

**For the landing.** FACTS entries that name your rows: F-378 ("Still failing: an object's method overloaded at a pair (R-1054), where the one library's matrices stop first with the verifier on"), F-449 and F-450 (R-1054 stopping a run), F-451 (its limits), F-443 (R-1278). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `compiler/OverloadSet.java` (`generateCall` and the members it calls for an arm's tests and call); your tests and the test promoted. Not: `compiler/codegen/CodeGen.java`, rung G's; the library; the checker; walk; microGPT.

**Reserved points.** A model line: none. A program of the compiled tracks that changes its verdict, besides your tests.

**Overlaps by file.** None.

### L. The library's sized scalar extension and its float reader: strToFloat's exponent, a Vector or Matrix and a number that keep the size, and String's || at tuples of four to six (R-1343, R-1342 and R-1263)

**The mission.** Three defects of the one library on microGPT's path, met by the C5 draft and by item 616's probes. `strToFloat` reads no exponent, so a weight written in E-notation reads as another number, with no error. A `Vector` or `Matrix` plus a number answers the unsized `Array`, so the checker loses the size, which a program written with its sizes in its types needs. And the api's `String` lacks the component's `||` at tuples of four to six elements. Each is fixed in the library, in the library's own way: the sized scalar operators as its `DOT` and juxtaposition between a `Vector` or `Matrix` and a `T` are declared. The checker refuses the sized operators today beside `AdditiveGroup`'s own `+`, though they stand by P-157's reading (section 9); you trace that refusal first, and repair it where it is small.

**The decisions this rung builds.** P-27; P-157; P-172; P-180. Section 3's forks X3 and L1.

**What you build, in order.**
1. **R-1343, `strToFloat`'s exponent.** The tests: the exponent cases added to `ProjectFortress/tests/StrToFloatWalk.fss`, the test that already asserts `strToFloat`'s cases (`tests-writing.md`, "Names, comments, citations": a new case goes into the test of its kind): `strToFloat` of `"4.760494799422893E-5"`, `"-2.5E+2"`, `"1e3"`, `"0.0625"` and `"7"` against the numerals `0.00004760494799422893`, `-250.0`, `1000.0`, `0.0625` and `7.0`, each compared at `RR64`; the test red on the base, as the row's probe shows; and `one_library_tests/OneLibraryRunStrToFloatExponent.fss` with its `.test`, `compile` and `run` with `run_out_contains=PASS`, the same asserts compiled. The fix: `strToFloat` (`Library/FortressLibrary.fss:4873-4885`) sums the code points of every character but a sign and the point; split off an exponent at `E` or `e`, with its sign, read it with `strToInt`, and scale the exact quotient by its power of ten before the one conversion into `RR64`. A string with no exponent reads as before.
2. **R-1342, the sized scalar extension.** First its refusal by the checker (fork L1): a compiled `typecheck` test under a plain name, whose program declares its own self-typed group with an operator over `self` and a `T`, and its own sized type that extends that group at itself and an array trait that excludes the element bound, beside a sized declaration of the operator between that type and a `T`: the shape of the library's pair and of this check's probe `SizedCombineOwn.fss` (section 9, "The check's probe: the shape of fork L1's refusal"), red on the base, 'Invalid overloading of'. Trace the refusal in the overloading check's exclusion test (`scala_src/overloading/OverloadingOracle.scala`, `excludes`; `scala_src/types/TypeSchemaAnalyzer.scala`, `reduceED`; P-157's probe in your briefing), where the sized type's own instance of the group is what the refusal needs (the probe), and file it in `record.md` as `NEW-L-1`, with the test as its reproducer. Where the cure is small, make it and see the test pass; else rename the test `XXX`, with the refusal's message as its `typecheck_err_contains` key (`tests-writing.md`, "Writing an `XXX` test"), the row's reproducer. Then the declarations: `+`, `-`, `MIN` and `MAX` between a `Vector[\T,n\]` or a `Matrix[\T,n,m\]` and a `T`, each way round, each answering the sized type, in the api (`Library/FortressLibrary.fsi`, the block "Scalar extension" at `:2864-2880`, its comment rewritten) and in the component beside the `DOT` declarations (`Library/FortressLibrary.fss:2888-2898`, `:3301-3311`); the probe's text is in section 9. Their tests: `ProjectFortress/tests/SizedScalarExtensionWalk.fss`, asserting the values and that `z: Vector[\RR64,3\] = v + one` and a matrix alike bind; and `one_library_tests/SizedScalarExtensionChecked.fss` with a `.test` that compiles it, C5's probe `explorations/run-c5/probes/C5ScalarSize.fss` in a test's form. If the refusal is not small, report it with its row, and leave R-1342 open with the declarations unwritten.
3. **R-1263, `String`'s `||` at tuples of four to six.** The test: `one_library_tests/OneLibraryRunPrintTupleFour.fss` with its `.test`, printing `t: Any = (1, 2, 3, 4)` and a five- and a six-element tuple and checking the lines with `run_out_contains`, red on the base with 'AbstractMethodError'. The fix: the api's `trait String` (`Library/FortressLibrary.fsi:2655-2657`) declares `||` at `()`, pairs and triples; give it the component's three declarations at four, five and six elements (`Library/FortressLibrary.fss:4695-4700`).
4. **The stages** once on your final tree, and the checker's timing before and after (P-148; where your fix edits the checker).
5. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, on your final code.

**The stages.** Both, once, on your final tree, after your last commit: you edit the library that they read, and the checker if fork L1's cure is small. Your declarations must leave the count at 0 and the distance at 0, `#crash none`.

**Rows.** The gather closes each fixed row through `ledger.py close`: 1343, 1342 and 1263, and `NEW-L-1` where its repair lands; a refusal left open is added through `ledger.py add`.

**Specification.** `grep -rn '~1343\b\|~1342\b\|~1263\b' Specification --include=*.tex` prints nothing on the base; the library chapters typeset from `Library/FortressLibrary.fsi` gain your declarations as the build gives them. List any sentence that your change makes false, or none.

**For the landing.** No FACTS entry names your rows. Quote in `record.md` any sentence of FACTS that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `Library/FortressLibrary.fss` and `Library/FortressLibrary.fsi`; for fork L1 only, `scala_src/overloading/OverloadingOracle.scala`, `scala_src/types/TypeSchemaAnalyzer.scala` and `scala_src/typechecker/OverloadingChecker.scala`; your tests. Not: the checker's other files, rung K's; the code generator, rungs G's and P's; walk; microGPT.

**Reserved points.** A model line: none. A program of the gated tracks that changes its verdict or its printed value, besides your tests; walk's choice of your declarations at microGPT's `v + c` and `c - v`, which the commit stage's quick checks cover.

**Overlaps by file.** None.

### K. The checker's forms that C5 met: a field without a type, a pair subscript assignment on the unsized Array, an exported varargs function without its return type, a generic function passed beside a generic call, and the cover's return clause at a generic declaration (R-837, R-1174, R-1341, R-1339 and R-1332)

**The mission.** Five forms of the compiled checker that the C5 draft and the owed-rows probe met, each a program that the specification allows and the checker refuses, or one it accepts and whose run then dies. They stand between a concise canonical microGPT and the compiled path: an object's field without a type, `a[p,q] :=` on the unsized `Array`, an exported varargs function without its return type, a generic function passed beside an argument that is itself a generic call, and a component whose generic declaration covers an api's narrower one at a wider answer. Each fix is in the checker's Scala, one site a row.

**The decisions this rung builds.** P-51; P-156; P-182; P-180. Section 3's forks X3, K1 and K2.

**What you build, in order.**
1. **R-837, a field without a type.** The test: promote `compiler_tests/XXXObjectFieldWithoutType` to `ObjectFieldWithoutType`, its keys rewritten to a passing compile, link and run. The fix (fork K2): type such a field from its initializer at the row's three sites, `scala_src/typechecker/Thunker.scala:91`, `impls/Decls.scala:163-164` and `:177-178`, and `compiler/index/FieldGetterMethod.java:31-34`, as the row's probe did; then compile `Library/PureList.fss` under the one library once, which stops at `:499`'s `ls` today, and say what it gives.
2. **R-1174, a pair subscript assignment on the unsized `Array`.** The test: `one_library_tests/UnsizedRankTwoSubscriptAssign.fss` with a `.test` that compiles it, `a[p,q] := v` and `a[i,j]` on `array[\ZZ32\](3, 4)`, refused on the base. A run waits for run 2's R-1173, since `array[\E\](r, c)` makes its sizes by `reflect`. The fix (fork K2): in `impls/Operators.scala`, the subscripted assignment's case (`:502-528`) passes the value and each subscript as separate arguments; where a candidate takes one index, nest the subscripts as one tuple after the value, so that the argument tuple `(v, (i, j))` fits, as the read's argument tuple `(i, j)` fits the one index (`impls/Functionals.scala:1888-1915`); keep them flat for a candidate that takes them apart, as `Array2`'s subscripts at an open range and an index. Review-queue item 579 settles the rule (section 3).
3. **R-1341, an exported varargs function without its return type.** The test: `compiler_tests/VarargsReturnFromApi.fss` with its api and a `.test`, C5's probe `explorations/run-c5/probes/C5VarargsApi.fss` in a test's form, red on the base with 'does not define all declarations'; and its generic form, which reports the varargs parameter 'not found' in the body (the row). The fix (fork K2): `scala_src/typechecker/ApiTypeExtractor.scala` handles no varargs type (`:33`, `:147-153`, `:191`, `:208`); match a varargs parameter with the api's, as the export check matches it, so the function takes the api's return type (F-370).
4. **R-1339, a generic function passed beside a generic call** (fork K1). The test: `compiler_tests/GenericReferenceBesideGenericCall.fss` with a `typecheck` `.test`, C5's probe `explorations/run-c5/probes/C5GenericRef.fss` in a test's form, refused on the base. The fix: `retypedApplication` (`impls/Functionals.scala:1313-1359`) instantiates a candidate's parameter types by the other arguments and the call's expected type only; instantiate them also by the types of the arguments that it typed again, so the passed function's static arguments are inferred.
5. **R-1332, the cover's return clause at a generic declaration.** The test: `compiler_tests/XXXExportCoverGenericWiderReturn.test` with the probe's api and component (`compile-ladder/plan-39/probes/owed-rows/ExportCoverGenericWiderReturn.fsi`, `.fss`), `compile` and `compile_err_contains=does not define all declarations`, beside `XXXExportCoverWiderReturn`; on the base it compiles, 'Saw wrong failure', red. The fix (fork K2): `returnBelow` (`scala_src/typechecker/ExportChecker.scala:634-639`) answers true wherever either declaration has static parameters; read the return clause at the instance that the exported declaration's parameter types give the generic one, so `f[\T\](x: T): Object` does not cover `f(x: ZZ32): ZZ32` and `f[\T\](x: T): T` does, R-1333's reading, whose code-generator half is run 2's.
6. **The stages** once on your final tree, and the checker's timing before and after (P-148).
7. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, on your final code.

**The stages.** Both, once, on your final tree, after your last commit. Each refusal that your fixes remove must leave the count at 0 and the distance at 0, `#crash none`; a site of the library that the checker now reads further and refuses is a point to report.

**Rows.** The gather closes each fixed row through `ledger.py close`: 837, 1174, 1341, 1339 and 1332.

**Specification.** `grep -rn '~837\b\|~1174\b\|~1341\b\|~1339\b\|~1332\b' Specification --include=*.tex` prints nothing on the base: list any sentence that your change makes false, or none.

**For the landing.** FACTS entries that name your rows: F-282 (its limit on the generic cover, "read in the code ... and no run shows it", R-1332), F-370, which names no row but states the rule that R-1341's fix extends to a varargs parameter. Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `scala_src/typechecker/Thunker.scala`, `scala_src/typechecker/impls/Decls.scala`, `compiler/index/FieldGetterMethod.java`, `scala_src/typechecker/impls/Operators.scala`, `scala_src/typechecker/ApiTypeExtractor.scala`, `scala_src/typechecker/impls/Functionals.scala`, `scala_src/typechecker/ExportChecker.scala`; your tests and the test promoted. Not: `OverloadingOracle.scala`, `TypeSchemaAnalyzer.scala` and `OverloadingChecker.scala`, rung L's for fork L1; the library, rung L's; the code generator, rungs G's and P's; walk; microGPT.

**Reserved points.** A model line: none. A program of the gated tracks that the checker now accepts or refuses, besides your tests.

**Overlaps by file.** None.

### S. The pair subscript, a size made at run time, a closure's capture and a generic cover: w[i,j] below Matrix, a call that opens a reflected size, a closure that captures a sized local, and an api declaration that a generic one covers (R-1171, R-1173, R-1335 with R-983, and R-1333)

**The mission.** Run 2's rung, on run 1's landed tree, where the library's matrices load and are written. Four walls stand between a compiled program and microGPT's arrays. The read `m[i,j]` of the library's matrices, and of a program's own object below `Matrix`, names the subscript at the pair's two elements, and no class answers it there: `Array2` fixes `ReadableArray`'s index at the pair by its `extends` clause, so the class loader writes no method at the elements. A call that opens a value of `NatParam` to its size, as `array[\E\](n)` does through `reflect(n)`, writes the checker's opened size name, as `n#86`, into the classes that it names, and dies at load; every form of microGPT needs it for its corpus's row count. A closure in a generic body that captures a local whose type names a size gets one constructor at its class and another at its call. And a compiled call of an api declaration that a generic declaration covers names the dropped one. Take R-1173 on the small case first: a vector, then matrices and rank-3 arrays.

**The decisions this rung builds.** P-41; P-182; P-180. Section 3's forks X3, S1 and S2, and K2's reading of the cover.

**What you build.** The order: R-1171 (step 1), then R-1335 with R-983 (step 3) and R-1333 (step 4), the two small rows, then R-1173 (step 2), the least known, last, so that no small row is left unstarted behind it (fork X3); the heading names the rows, not the order.
1. **R-1171, the read at the pair's elements.** The tests: `one_library_tests/OneLibraryRunMatrixRead.fss` with its `.test`, a `Matrix[\RR64,3,4\]` written by `m[i,j] :=` and read by `m[i,j]` (the ladder's rung 7); and `one_library_tests/OneLibraryRunViewBelowMatrix.fss`, the ladder's `V17bViewSized`, a program's object below `Matrix` read by `w[i,j]`. The fix (fork S2): `Array2`'s and `Matrix`'s classes answer the subscript at the boxed pair and at the dispatch methods, never at the pair's elements (section 9); each trait that fixes a generic supertrait's index at a tuple answers the generic subscript at the tuple's elements too, as a bridge to the boxed method, forwarded to every class below as rung G of run 1 forwards a later supertrait's bridges. Ladder: `L07Mat2`, `L15MatVec`, `L16MatMul`, `L17MatT`, `V17bViewSized` and the other programs whose wall was R-1234 or R-1171 (the ladder note, section 3, walls 2 and 6), each's first wall reported.
2. **R-1173, a size made at run time.** The tests: promote `compiler_tests/XXXNatOpenRun` with `NatOpenRunLink.test` to `NatOpenRun`, a link and a run with `run_out_contains=PASS`; then the small case, `one_library_tests/OneLibraryRunArrayRunTimeSize.fss`, `array[\RR64\](n)` for an `n` that the program computes at run time, written and read, its size asserted; then ranks 2 and 3 in the same test, `array[\RR64\](r, c)` and `array[\RR64\](p, r, c)`. The fix (fork S1): where a call's static arguments hold a size that the checker opened, the code generator instantiates the callee when the call runs, its size's descriptor read off the opened value (P-41), as a dispatch method's generic arm instantiates its declaration through `RTHelpers.loadClosureClass` (`compiler/OverloadSet.java:1776-1840`); no class name that it writes holds an opened size, and a type that names one is written at its nearest supertype that names none. The three messages of the row each mark a site: the factory's class names, `XXXNatOpenRun`'s cast, and `MethodInstantiater`'s reading of `n#1`. Appendix I's sentence on the opening's compiled call (`Specification/appendices/changes.tex:1738-1740`) becomes false: rewrite it, and its `row~307` cites R-1173. Ladder: `V01Vec`, `V02Zeros`, `V03Keys`, `V04Mat`, `V17View`, `V30Onehot`, and `V21Unheads`, whose wall behind R-1054 is this one.
3. **R-1335 with R-983, a closure's sized capture.** The test: `one_library_tests/OneLibraryRunClosureSizedCapture.fss` with its `.test`, the probe's `compile-ladder/plan-39/probes/static-hyperparameters/ShpCaptureV.fss` in a test's form, red on the base with 'NoSuchMethodError ... init'. The fix (fork S2): `forFnExpr` (`compiler/codegen/CodeGen.java:4241-4307`) names the closure's class by the sizes that its body names, and `getFreeVars` captures each variable in scope named as a static parameter of a called function's type, read or not (R-983, `compiler/codegen/FreeVariables.java:98`); capture no variable that the body does not read, and where a read local's type names a size, give the class that size as its call site does. R-983 closes with R-1335's test where its unread capture goes.
4. **R-1333, an api declaration that a generic one covers.** The test: a run pair under plain names over the probe's `GenericCoverCall` (`compile-ladder/plan-39/probes/owed-rows/GenericCoverCall.fss` with `GenericCoverCallApi.fsi` and `.fss`), `GenericCoverCallLink.test` with `link`, and `GenericCoverCall.test` with `link`, `run` and `run_out_contains=PASS`, the program asserting `f(3)` and printing `PASS`; red on the base, 'NoSuchMethodError' (`tests-writing.md`, "The order": a test that comes with its fix takes its plain name first). The fix (fork K2's reading): `apiDeclarationAbove` (`CodeGen.java:1920-1936`) answers null where either declaration is not plain (`plainForCover`); name the generic declaration at the call's instance, as the export check's cover reads it since run 1's rung K (R-1332).
5. **The whole tracks once,** `ant testQuick` and `ant testOneLibrary`, on your final code.

**The stages.** None: your edits are in the code generator, the run time and one sentence of the specification. List your files (`STAGE_BLIND`).

**Rows.** The gather closes each fixed row through `ledger.py close`: 1171, 1173, 1335 and 983, and 1333.

**Specification.** `grep -rn '~1171\b\|~1173\b\|~1335\b\|~983\b\|~1333\b\|row~307\b' Specification --include=*.tex` prints three lines for `row~307`: `Specification/appendices/changes.tex:1740`, R-1173's sentence, which you rewrite to what your fix builds, in the revision form; and `changes.tex:6688` and `basic/inference.tex:508`, R-307's own `bool` case, which stand. List any other sentence that your change makes false.

**For the landing.** FACTS entries that name your rows: F-129, F-181, F-270, F-377 and F-450 (R-1173: "a compiled call that opens its value to the size dies at load"), F-378 and F-451 (R-1171: the pair subscript below `Matrix`), F-450 and F-451 (R-1335), F-393 (R-983), F-444 (R-1333). Quote in `record.md` each sentence of theirs that your change makes false, with the words that make it true; edit no FACTS entry.

**Files.** `compiler/codegen/CodeGen.java` (the bridges at a tuple's elements, the call of a generic function, `forFnExpr`, `getFreeVars`, `apiDeclarationAbove`); `compiler/codegen/FreeVariables.java`; for R-1173, `compiler/OverloadSet.java`, `runtimeSystem/RTHelpers.java`, `runtimeSystem/InstantiatingClassloader.java` and `runtimeSystem/MethodInstantiater.java` where its call needs them; `Specification/appendices/changes.tex:1738-1740`; your tests and the tests promoted. Not: the checker; the library; walk; microGPT.

**Reserved points.** A model line: none. A program of the compiled tracks that changes its verdict, besides your tests.

**Overlaps by file.** None.

### The rule the rungs keep, and how they meet

- **Run 1.** No two rungs edit one file of the code, the library or the tests. No rung edits the specification. G edits the code generator's `CodeGen.java`; P its `OverloadSet.java`; L the library, and the checker's exclusion test only for fork L1; K the checker's other files and one class of its index.
- **Run 2.** S alone. It edits `Specification/appendices/changes.tex` at `:1738-1740`. Its section is read again on run 1's landed tree before the launch.
- The gather's order is the script's: of two rungs that share a file, the one whose lowest edited line is lower goes first (`climb-batch-workflow.md`, "Gather", "The order").
- If a rung's cause lies in a member that another rung names, it reports it and builds its repair outside it.
- **They meet on the merged tree:** the suites, the atomic runs and the two stages; the gather's demos; the commit stage's microGPT quick checks; and the ladder's run after the landing, which shows a matrix program past P's and G's walls together.

## 5. The candidates, and what waits

### What the record owes

The planner's brief, piece by piece, with its home here.

- **PLAN first:** `2469cae745`, phase 4's step 2 rewritten to this target, R-1173 out of step 3 and of phase 5's paragraph, the timing and the milestone's own tests out at his words; each old line word for word in `PLAN-history.md`, "Moved at his go for climb batch 39's target, 2026-12-08".
- **The seven rows, P-180's, the probes' and C5's:** sections 1 and 4, and "The rows, one by one" below.
- **Left out, each with one line:** "Left out, each with its home" below; section 2, "What the batch leaves out".
- **Rungs by file, no two rungs of a run on one file, four rungs a run, what each run rests on:** section 4 and its rule; fork X1; section 2, "The two runs".
- **For each row: its test, its fix with today's file and function, the tests whose asserts change, its close, the specification's sentences, the FACTS entries and skill passages for the landing, its ladder programs before and after:** each rung's section; section 6, "For the record-landing workflow" and "For the skill writer".
- **Probes:** section 9; its programs in `compile-ladder/plan-39/probes/rung-causes/`.
- **The forks:** section 3; one consequential, at its default.
- **The briefings, the generator and the section on how it is run:** section 1; `compile-ladder/plan-39/manifest/`; section 6.
- **The curator's section:** section 2.
- **The two lists for the coordinator:** section 8.

### The rows, one by one

- **The target:** R-1169, R-643 and R-1170 (G); R-1054 (P); R-1234 (G, fork X1); R-1171 and R-1173 (S).
- **By P-180, one mechanism with a target row:** R-1281 and R-1280 (G, after R-1234), R-1140 (G, after R-1170), R-1278 (P), R-983 (S, with R-1335).
- **The probes of 2026-12-08:** R-1332 (K); R-1333 and R-1335 (S); R-1334, R-1336, R-1337 and R-1338 left out.
- **C5's findings, at his word of 19:5x UTC:** R-1343 and R-1342 (L); R-837, R-1174, R-1341 and R-1339 (K); R-405, R-1340, R-1181 and R-13 left out; the elementwise operations by rank, no row, left out.
- **By P-180, in a file that a rung edits and needing no decision:** R-1263 (L).
- **PLAN's other walls of step 2:** R-1278 and R-1280 taken as above; R-1172, R-1279, R-1161 and R-995 left out.

### Rows filed by plan

None. Rung L files the checker's refusal of the sized scalar operators as `NEW-L-1` (fork L1), with its test, since the planner's probe met it (section 9); a rung's new rows go in its `record.md` as `NEW-<rung>-<n>`.

### Left out, each with its home

- **R-405** (an untyped parameter): the specification asks for the type to be inferred and describes no rule; a design. Home: the checker's design rows.
- **R-1340** (C5's helper typed `Any` under the count): cause not found; a probe first. Home: C5's follow-up.
- **R-1181 and R-13** (an import alias that binds nothing): the parser, off the model's path. Home: the batch after.
- **C5's elementwise operations by rank** (no row): P-27's work, a design of its own. Home: the array design's preparation.
- **R-1334** (an array literal of numerals in a typed tuple): its fix is R-1151's, the numerals at their places. Home: PLAN's "beside" list, the numerals' rungs.
- **R-1336** (a naked call inside an object runs the shadowed top-level function): not traced; no rung edits its file. Home: the checker's rows.
- **R-1337 and R-1338** (walk): no rung edits walk. Home: PLAN's walk line.
- **R-1172** (`File` against `FileSupport`): not this target; no rung edits `FileSupport.fsi`. Home: PLAN's step 2.
- **R-1279** (a tuple's run-time type named `ConcreteTuple`): not traced (`NEGATIVE-BOUNDED`); no rung of run 1 edits the class loader. Home: PLAN's step 2.
- **R-1161** (`Array2`'s `shift`): its fix chooses `shift`'s declared type, which the row leaves open. Home: PLAN's step 2.
- **R-995** (a carried type's second name): no program shows it. Home: PLAN's step 2.
- **PLAN's list "Into climb batch 39, beside its target"**: not this target; each item stays on that list.
- **The model's own types under the checker** (F-58, no row): phase 5.
- **A fix in a tool under `explorations/`:** none needed. The ladder's script already links (`1a06e1754e`).

### The open rows of the rungs' files, by P-180

Each rung lists in its report the open rows that cite the files it edits and says why each stays (fork X3). The planner's reading, `ledger.py find --open --all --cites FILE` on `main` at `2469cae745`:

- **`compiler/codegen/CodeGen.java`** (G in run 1, S in run 2; 44 open rows at the planner's read, 46 at this check). Taken: R-1054 (P, its arm in `OverloadSet.java`), R-1140, R-1169, R-1170, R-1234, R-1281 (G); R-1173, R-1333, R-1335, R-983 (S). Left:
  - a construct or modifier the code generator has no case for, a feature of its own: R-375 (object expression), R-353 (`tryatomic`), R-1245 (array literal), R-304, R-1203 and R-1204 (local function forms), R-701 (contracts), R-1255's half (`widens`);
  - the type assumption's forms (R-818's family): R-1088, R-1217, R-1218, R-1219, R-1251;
  - `typecase` and `try` on the compiled path, PLAN's code-generator line: R-964, R-1067, R-1070, R-526, R-890, R-891;
  - the tuple convention at a call or a constructor of one value, PLAN's line beside R-1054: R-1055 (and R-1080, R-1166, which cite other lines); their cure is at the call, apart from S's callee bridge;
  - dispatch across components or at written static arguments, PLAN's line (R-1141's mechanism): R-1257, R-1310, R-1300;
  - generic overrides and functional methods, a bridge design that no probe measured: R-1106, R-1230, R-565, R-594;
  - settled by the triage but not small: R-957 (a numeral's place in the instantiated class, item 450), R-876 (`drandom`'s pedigree, item 511);
  - not the code generator's fix: R-406, R-1328 and R-352 (the checker), R-377 (the prelude's natives, P-38), R-320 (the switch-over, P-33), R-1082 (a static error on both paths, item 599);
  - another site of its own, not traced: R-448 (an overloaded function as a value, the class loader's naming), R-1001 (a local without an initial value);
  - no program shows it: R-995;
  - filed after the planner's read, by plan 39's owed probes (`61d7e4b299`): R-1344 and R-1345, a top-level variable or wildcard binding that nothing reads never runs its initialiser compiled, where the text initializes every top-level variable; with R-1011, the team's lazy class initialisation against the text, a design of its own, not small; PLAN's code-generator line.
- **`compiler/OverloadSet.java`** (P in run 1, S in run 2 for R-1173 only; 13 open rows). Taken: R-1054, R-1278 (P). Left: R-509 (deliberate); R-854 and R-851 (`CONTESTED`); R-538 and R-699 (the instance rule, phase 5's dispatcher); R-495, R-496 and R-499 (generic dispatch arms, phase 5's code-generator line); R-724 (a functional method with static parameters in an object's set, M's area of climb batch 38); R-448 (above); R-1086 and R-1228 (the varargs expansion's arity, `partitionByArgCount`, with R-1308).
- **`Library/FortressLibrary.fss` and `.fsi`** (L; about 100 open rows). Taken: R-1343, R-1342, R-1263. Left, by group:
  - no defect: the `POSITIVE-VERIFIED` rows, R-120, R-138, R-150, R-160, R-162, R-170, R-174, R-189, R-192, R-214, R-224, R-225, R-246, R-249, R-281, R-298, R-299, R-300;
  - deliberate or a design the record does not settle: R-141, R-145, R-795, R-54, R-58, R-221, R-255, R-293, R-294, R-458, R-923, R-928, R-1079, R-1161, R-25, R-639, R-986, R-30, R-147;
  - `CONTESTED`: R-913, R-880, R-1152, R-729, R-792;
  - the prelude's, which the switch-over closes (P-38): R-314, R-316, R-463, R-965, R-76, R-75, R-305, R-344, R-381, R-383;
  - another area's fix, the library cited as context: walk's R-254, R-343, R-465, R-716, R-735, R-785, R-857, R-1040, R-1077; the checker's R-747, R-918, R-1232, R-1264, R-1277; the code generator's R-643, R-1140, R-1169, R-1170, R-1234 (G), R-1173 (S), R-1280 (G); the run time's R-525; the parser's R-1209; the specification's R-1115; the tests' R-1275, R-1276;
  - a gap of the specification's library that is a deliverable of its own, not small: R-35 and R-1183 and R-1184 (matrix transpose, power and norm), R-37 (algebraic constraints), R-123 (`TestSuite`), R-797 and R-429 (saturating and unary wrapping operators), R-53 (a user element type), R-292 (rank 3's algebra), R-798 (`ReadableArray2`, PLAN's phase 5);
  - a library row of its own mechanism, beside L's declarations but not small or needing a word: R-1000 and R-330 (a float's `round`, `floor` and `ceiling`, P-68's rung), R-1159 and R-1273 (a list's subscripts, PLAN's library line), R-357 (R-354's part (a)), R-462, R-609, R-914, R-1148, R-661, R-56, R-169, R-436, R-440, R-100, R-1207, R-369, R-374, R-807, R-466, R-700.
- **The checker's files of K** (`Thunker.scala`, `impls/Decls.scala`, `compiler/index/FieldGetterMethod.java`, `impls/Operators.scala`, `ApiTypeExtractor.scala`, `impls/Functionals.scala`, `ExportChecker.scala`). Taken: R-837, R-1174, R-1341, R-1339, R-1332. Left:
  - `Functionals.scala`: the numerals at their places, PLAN's "beside" list, R-1325, R-1324, R-1017, R-1328; walk's R-705, R-1296, R-1008; his word, R-1286 and R-1292 (item 632); `CONTESTED`, R-756; R-579, PLAN's checker line with fork K1 of climb batch 38; a check or a feature of its own, not small, R-470, R-506, R-507, R-764, R-805 (P-156's tuple in the subtype relation), R-1007, R-1012, R-1015, R-400, R-1009 (a reference to an overloaded generic name, beside R-1339 but not its retry), R-482, R-1085, R-1298; the run time's R-446; the prelude's branch, R-480.
  - `impls/Decls.scala`: R-773 (settled by item 177, the condition's scope in the declaration check, not small), R-1010 (a reference to a generic function bound without a type, R-1009's family), R-781 (the disambiguator).
  - `impls/Operators.scala`: R-320 (the switch-over), R-290 (the parser's templates).
  - `ExportChecker.scala`: R-769, R-835, R-836 and R-1264, the export check's other rules, each its own; R-834 (`CONTESTED`); R-844 and R-770, the specification's export text, R-770 PLAN's item 636.
  - `Thunker.scala`, `FieldGetterMethod.java` and `ApiTypeExtractor.scala`: no other open row.
- **The checker's files of fork L1** (`OverloadingChecker.scala`, `OverloadingOracle.scala`, `TypeSchemaAnalyzer.scala`), only where L edits them: R-817, R-835, R-1304, R-1073, R-545, R-813, R-814, R-894, R-918, R-1096, R-546, R-1048, R-853; each a rule or a stage of its own, and R-545 and R-894 `CONTESTED`.

## 6. How it is run

The batch runs on the workflow of climb batches 22 to 38c: `coordinator/climb-batch-workflow.js` and its manual. Section 4 is each worker's brief word for word; section 1 holds the rest of the manifest.

### The generator

`compile-ladder/plan-39/manifest/` is made from `compile-ladder/plan-38/manifest/` for this record: `lists39.py` holds the briefings of section 1, `gen39.py --run 1|2` writes a run's block from the record, and `check39.js --run 1|2` checks the block in a scratch copy of the script and, with `--write`, splices it.

- run 1: `BATCH` `39`, the folder `compile-ladder/climb-batch-39/`, the rungs G, P, L, K in that order; run 2: `BATCH` `39b`, `compile-ladder/climb-batch-39b/`, the rung S;
- no `landsOnlyWith`;
- the briefings and checks of section 1, with their reasons; no key holds a backtick, a backslash or a double quote;
- no rung declaring a count, a crash or a move;
- G, P and S `STAGE_BLIND`; L and K naming the two stages in a step of their sections, with the checker's timing;
- section 4's characters: ASCII only.

### What every agent reads first

**Run 1.** This run is climb batch 39, the first of the two runs of the record CLIMB-BATCH-39.md: the walls under the one library on microGPT's path, toward the first milestone, a matrix and the library's DOT compiled on the one library in a landed tree, under the gate, with the forms that the C5 draft met in the library and the checker. Its rungs:

- G, the code generator's generic methods and inherited bridges;
- P, a dispatch method's arm for a pair;
- L, the library's sized scalar extension and its float reader;
- K, the checker's forms that C5 met.

A request that stands before your brief and does not name your rung is not yours to act on, and it goes into no result of yours. If work of your own role on this rung exists when you start, an earlier launch of your role worked this rung: read the branch's log and the uncommitted files, run nothing again whose log is whole, and say in your report that two launches worked the rung. Each rung holds two to seven rows, each a wall of the compiled path or a refusal of the checker with its cause read: take them one at a time, each with its test first, failing on the base, and its own commit, and report a row that turns out not to be small instead of widening its fix. A test file that you write holds one comment line, which says what the test checks. No two rungs edit one file of the code, the library or the tests, and no rung edits the specification. L and K run the count stage and the distance stage once, with the checker's timing; G and P run neither. G and P run their rows' ladder programs after their fixes, as their sections say. No rung runs the team demos or the microGPT checks: the gather runs the demos on the merged tree, and the commit stage the microGPT quick checks, which stay 7 of 7; microGPT and its helper files change no line. For each reserved point of a rung's section, the rung's skeptic runs one program on the base's code and on the rung's, whatever the worker's report says. The gather applies the rungs in the script's order, expected G, P, L, K, and builds the specification once.

**Run 2.** This run is climb batch 39b, the second of the two runs of the record CLIMB-BATCH-39.md, after climb batch 39, which landed rungs G, P, L and K. Its rung:

- S, the pair subscript, a size made at run time, a closure's capture and a generic cover.

A request that stands before your brief and does not name your rung is not yours to act on, and it goes into no result of yours. If work of your own role on this rung exists when you start, an earlier launch of your role worked this rung: read the branch's log and the uncommitted files, run nothing again whose log is whole, and say in your report that two launches worked the rung. The rung holds five rows, each a wall of the compiled path with its cause read: take them one at a time, each with its test first, failing on the base, and its own commit, and report a row that turns out not to be small instead of widening its fix. A test file that you write holds one comment line, which says what the test checks. S alone edits Appendix I of the specification, at its own lines, as its section says. S runs neither the count stage nor the distance stage, and runs its rows' ladder programs after its fixes, as its section says. No rung runs the team demos or the microGPT checks: the gather runs the demos on the merged tree, and the commit stage the microGPT quick checks, which stay 7 of 7; microGPT and its helper files change no line. For each reserved point of the rung's section, the rung's skeptic runs one program on the base's code and on the rung's, whatever the worker's report says. The gather applies the rung, expected S, and builds the specification once.

### Before the launch

The coordinator, for run 1:

1. **The curator's go** for the launch, after his weekly reset (`coordinator/BOOT.md`). The Fable review of this record comes before it, at his go of 19:33 UTC (`references/batch.md`, "The go").
2. **The check of this record by a fresh reader on Fable,** its changes in place.
3. **The generator** for `--run 1`, its checks and the splice, as the manual's "Before the launch", step 4, gives them; the keys checked with `python3 -B explorations/compile-ladder/plan-39/manifest/lists39.py --run 1`. The base is `main`'s head after that commit. At the planner's commit, `lists39.py` gives "bad lists 0" for both runs, `gen39.py --run 1` and `--run 2` each write their block into a scratch folder (`OUT39`), and `check39.js` gives run 1 "problems: 0" and run 2 one, the gate's comparand, which names climb batch 38c's gate until run 1 lands. Run the generator and the check for each run again before its launch, and splice with `--write` then.
4. **The base build:** `/home/user/fortress-base39`, built at `690f0eaa69` for the ladder's run (`compile-ladder/plan-39/probes/ladder.md`, section 1), serves, since `main`'s original tree has not changed since that commit (`git log --oneline 690f0eaa69..<base> -- . ':!explorations' ':!docs' ':!.claude' ':!research'` printing nothing), with its trial seed (the manual's step 3). Its caches hold the ladder's programs, compiled and walked, and the one library's fourteen jars in `caches-one`, which the rungs' seeded worktrees inherit. If the check prints a commit, build a new base build at the base.
5. **The gate's comparand:** climb batch 38c's, which `last_landed_summary` names.
6. **The disk:** 10 GiB or more free for four rungs; `git status --porcelain` empty in the main tree; the probe worktree `/home/user/fortress-plan39` removed, which `git worktree list` showed done at the check of this record.
7. **The launch from a turn that no message of the curator's started,** a check-in's turn.
8. **Check-ins** for about 9 hours, 11 if the table's minutes hold (section 2, "Cost and time"), 45 minutes apart; the check-in file `<scratchpad>/batch39/checkins.txt`.

After run 1's landing and its post-batch review: the ladder run again on the landed build, as the curator asked, and its count reported to him; section S and "The rule the rungs keep" read again against the landed tree, with what run 1 changed in S's files (`CodeGen.java`, G's; `OverloadSet.java`, P's) and the walls that the ladder now shows behind R-1054 and R-1234; any row of run 2 that run 1 closed or rewrote; the steps that run 1's review routes to S, folded into its section; a base build at run 1's landing; the generator's block for `--run 2`, checked and spliced; then steps 6 to 8 with 5.5 GiB free and check-ins for about 8 hours.

### The launch arguments

`Workflow({scriptPath: 'explorations/coordinator/climb-batch-workflow.js', args: {base: '<the full hash of main after step 3>', baseBuild: '/home/user/fortress-base39'}})` for run 1, and the same with run 2's base and base build. The arguments of each are kept byte for byte.

### The gate, and what it should show

The comparands for run 1 are climb batch 38c's, in `compile-ladder/climb-batch-38c/gate/`, its figures read there before the launch: 3,985 tests in 65 suites, none failing, among them `CompilerJUTest` 1,994, `OneLibraryJUTest` 85, `OtherCompilerJUTest` 263, `LibraryJUTest` 86, `ParserJUTest` 191, the four system shards 952 and `SpecDataJUTest` 130 (`summary.txt`); 72 of 72 atomic runs `PASS`; the count 0 and the distance 0, each with `#crash none` (`checker-count.txt`, `distance.txt`); microGPT's quick pair 7 of 7 each. Step 7 judges each program of its list by the program's own verdict and has no comparand (P-103). No test has changed since that gate.

- `testFast`: the compiler track gains G's, P's and K's tests and promotions; the onelibrary track G's, P's, L's and K's.
- `testSystem`: L's walk tests.
- The atomic runs: unchanged, the script's two lists as climb batch 38c leaves them.
- Step 7, the interpreter's suite on the compiled path: no rung declares a program leaving its list; a test that a rung adds to `tests/` and that passes compiled joins it.
- The checker count: 0; the distance: 0, `#crash none`; reported, never red.
- The team demos at the gather. microGPT's quick pair at the commit stage, 7 of 7 each.
- For run 2 the comparands are run 1's gate. `testFast`'s compiler track gains S's tests and promotions, and its onelibrary track S's.

### The ledger

New rows go into the ledger only through `ledger.py add`, by the gather.

- **Run 1, closed:** 1169, 643, 1170 and 1234, and 1140, 1281 and 1280 where their tests pass (G); 1054, and 1278 where its test passes (P); 1343, 1342 and 1263, and `NEW-L-1` added, closed where its repair lands (L); 837, 1174, 1341, 1339 and 1332 (K).
- **Run 2, closed:** 1171, 1173, 1335, 983 and 1333 (S).
- A row that its rung reports not small stays open, with the rung's whole new line.

### After the landing

- **The ladder** run again on each landed build (`compile-ladder/plan-38/probes/ladder.sh`, linking since `1a06e1754e`), its count and its walls reported to the curator: how far the batch reached toward the milestone.
- **PLAN:** phase 4's line for each run, and "Next"; step 2's walls cut to what the batch leaves.
- **The review queue:** consequential forks only, by the queue's head: fork K1, at its default.
- **The post-batch review** of each run.

### For the record-landing workflow

No rung edits a FACTS or POSITIONS entry. After each run, these name a closed row as open or state a departure that the run removes:

- **After run 1:** F-443 (G, R-643, R-1140, R-1280; P, R-1278); F-451 (G, R-643's kind at `scale`; P, R-1054); F-436 (G, R-1170, R-1140, R-1281, its limits); F-378 (P, R-1054); F-449 and F-450 (P, R-1054 stopping a run); F-282 (K, R-1332, its limit "read in the code ... and no run shows it"); F-370 (K, R-1341).
- **After run 2:** F-129, F-181, F-270, F-377 and F-450 (S, R-1173); F-378 and F-451 (S, R-1171, R-1335); F-393 (S, R-983); F-444 (S, R-1333).

P-27, P-41, P-51, P-157, P-180 and P-182 stay true.

### For the skill writer: the passages of `fortress-repo` this batch makes false or needless

The batch writes no skill text. After each landing, the record-landing workflow's skill writer removes or rewrites these passages, each as on `main` at `2469cae745`; the writer finds each by its words.

- After run 1: `references/compiler.md`, "Traps of the compiled path", the tuple forms: "an object's method overloaded at a pair and at another type fails the JVM's verification (ledger R-1054). Give the two methods two names;" Goes (P).
- After run 2: `references/compiler.md`, "The checker's gaps", the bullet on a `comprises` clause at a `where`-clause variable: "Where the variable is a size, a compiled call that passes a value of such a trait where a listed type is expected fails the JVM's verification (ledger R-1173)." Rewritten to what S builds (S).

## 7. Files cited, with their links

- Records: [POSITIONS.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/POSITIONS.md), [FACTS.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/FACTS.md), [PLAN.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/PLAN.md), [the gap ledger](https://github.com/palimondo/fortress/blob/main/explorations/fortress-gap-ledger.md), [CLIMB-BATCH-38.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/CLIMB-BATCH-38.md), [the planner's brief](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/plan-39/planner-brief.md), [the ladder](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/plan-39/probes/ladder.md), [the owed-rows probe](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md), [the static-hyperparameters probe](https://github.com/palimondo/fortress/blob/main/explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md), [C5's report](https://github.com/palimondo/fortress/blob/main/explorations/run-c5/REPORT.md), [the planner's probe programs](https://github.com/palimondo/fortress/tree/main/explorations/compile-ladder/plan-39/probes/rung-causes), [climb-batch-workflow.md](https://github.com/palimondo/fortress/blob/main/explorations/coordinator/climb-batch-workflow.md).
- Code: [CodeGen.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java), [OverloadSet.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java), [NamingCzar.java](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java), [Thunker.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Thunker.scala), [Operators.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Operators.scala), [Functionals.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala), [ApiTypeExtractor.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ApiTypeExtractor.scala), [ExportChecker.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala), [OverloadingOracle.scala](https://github.com/palimondo/fortress/blob/main/ProjectFortress/src/com/sun/fortress/scala_src/overloading/OverloadingOracle.scala), [FortressLibrary.fss](https://github.com/palimondo/fortress/blob/main/Library/FortressLibrary.fss), [FortressLibrary.fsi](https://github.com/palimondo/fortress/blob/main/Library/FortressLibrary.fsi).
- Specification: [changes.tex](https://github.com/palimondo/fortress/blob/main/Specification/appendices/changes.tex), [trait-parameters.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic/trait-parameters.tex), [objects.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic/objects.tex), [inference.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic/inference.tex), [source-code.tex](https://github.com/palimondo/fortress/blob/main/Specification/basic/components/source-code.tex).

## 8. For the coordinator: two lists

### The rows found stale, or whose text is wrong

- **R-1234's place behind R-1054.** The brief and the ladder note put R-1234 behind R-1054, and its row says that the library's matrices stop first at R-1054. Its cause is apart from R-1054: the same forwarding as R-1170's, shown without the library by `rung-causes/TupleBridgeNotFirst.fss` (section 9). Its claim stands; its notes can name the cause once G's report confirms it.
- **R-643: "Not traced."** Traced by reading: the call names the inherited generic method's finder by the subtrait's instance of the schema, the finder by the declaring trait's own (section 9). Its notes are full, so G's report gives the row's whole new line if it changes.
- **R-1140's notes** read its cause in `dumpOverloadedMethodChaining`'s `toConsider`, "for `map` not traced". The probe's reading for R-1170 is the forwarding through a later supertrait; R-1140's array, `PrimImmutableArray`, may meet either. G runs it once after its fix.
- **R-1054's sites** name `RangeInternals`' `FullRange2D` and `FullRange3D` only; the ladder's wall is the same form in `Array2` and `Array3` (the ladder note, section 3, wall 1: "its row names, as one-library sites, only `RangeInternals`"). P's report gives the row's whole new line.
- **Appendix I cites the old row number:** `Specification/appendices/changes.tex:1740`, "fails the JVM's verification (row~307)": R-307 was split, and the defect is R-1173's (R-307's row: "a call that opens one is R-1173"). S rewrites the sentence.
- **PLAN's "Into climb batch 39, beside its target"** (phase 4, "Beside the steps", its first sub-list, written at `acc43285f3`, 09:39 UTC): it names numerals, transaction and triage rungs as going into climb batch 39, where his go of 19:33 UTC took the seven rows and his word of 19:5x UTC C5's findings. The planner's PLAN change rewrote step 2 only, as the brief asked; that heading wants the coordinator's word, "for the batch after", or the items' own home.
- **The ladder's script path** in the coordinator's message of 19:5x UTC, `plan-39/probes/ladder.sh`: the script is `compile-ladder/plan-38/probes/ladder.sh`, which the plan-39 note runs unchanged. The record names that path.
- **R-1342's class** is `design limit (library)`, `NEGATIVE-BOUNDED`, "silent": by P-27 and the library's own `DOT` at `Vector` and `Matrix`, it is a library gap with a known form, and the checker's refusal of that form is a defect of its own (section 9). L's report rewrites the row.
- **R-1263's row** cites `Library/FortressLibrary.fsi:2653-2655` for `String`'s `||` at `()`, pairs and triples, which are `:2655-2657` at the base. L's close carries it.
- **R-1344 and R-1345**, filed after this record was drafted (`61d7e4b299`), cite `CodeGen.java` and are not this batch's: a design of top-level initialisation (section 5).

### The walls that the next batch would take, in the ladder's order

After this batch, the ladder's walls that stand, in the order of the plan-39 note, section 3, less the ones taken:

1. Whatever the ladder's runs after each landing show behind R-1054, R-1234 and R-1171 on the library's matrices: the matrix products `m v`, `m n` and `m^T` (rungs 15 to 17), the views and heads of the vocabulary (rungs 30 to 48).
2. The model's own types under the checker (wall 8, no row; F-58): `diag`, the batched product, the four `rows` and `flat` at unsized arrays, phase 5's step 3, with decision D or C5's sized form.
3. R-537's kind, the two generic `^T` from an api: no gap (F-449); off the list.
4. R-1172, `File` against `FileSupport`, the loaders: a one-line api fix of `FileSupport.fsi:100` once its `characters` type is chosen by the doc comment beside it.
5. Beside the ladder: R-1279, R-1161 and R-995 of step 2; C5's R-1340 (a probe), R-405 (a design), R-1181 and R-13 (the parser); the elementwise operations by rank into the library (P-27, a design); and PLAN's "beside" list.

## 9. The planner's probe

The causes behind the target's walls, read on code equal to `690f0eaa69`, for the rungs' sections. No edit of the original tree.

### The probe: how it was run

- Tree: `/home/user/fortress-plan39`, seeded from `/home/user/fortress-base39` at `690f0eaa69` with `explorations/coordinator/tools/seed-worktree.sh`, detached. No build ran. Every program ran with the `fortress-repo` skill's setup lines and `FORTRESS_THREADS=1`. "Prelude" is a compile without `FORTRESS_LIBRARY`, "one" with `FORTRESS_LIBRARY=one`.
- The library's classes were read with `javap -p` and `javap -p -c` on copies, under plain names, of classes in `default_repository/caches-one/bytecode_cache/fortress.FortressLibrary.jar`, the one library's jar that the base build compiled.
- The programs are in `compile-ladder/plan-39/probes/rung-causes/`. `sized-scalar-decls.py <tree>` writes the sixteen sized declarations below into a tree's `Library/FortressLibrary.fsi` and `.fss`; the tree was restored with `git checkout` after each run.

### The probe: bridges not forwarded through a later supertrait

A trait's class of default methods extends the class of its first supertrait:

    Vector⟦T,s0⟧$DefaultTraitMethods extends AnyVector$DefaultTraitMethods
    Matrix⟦T,s0,s1⟧$DefaultTraitMethods extends AnyMatrix$DefaultTraitMethods
    Array1⟦T,b0,s0⟧$DefaultTraitMethods extends ReadableArray1⟦T,b0,s0⟧$DefaultTraitMethods
    Array2⟦T,b0,s0,b1,s1⟧$DefaultTraitMethods extends Indexed1⟦s0⟧$DefaultTraitMethods

`Vector` extends `{ AnyVector, Array1[\T,0,s0\], AdditiveGroup[...] }`, and `Matrix` extends `{ AnyMatrix, Array2[...], AdditiveGroup[...] }` (`Library/FortressLibrary.fss:2793-2794`, `:3121-3122`). `__DefaultVector` and `__DefaultMatrix` extend `Vector`'s and `Matrix`'s classes.

- `Array1`'s class holds the finders of `map` and `ivmap` at `Array1`'s schema, and at `Array`'s (`\=map☝✖Arrow⟦Arrow⟦Object,Object⟧,Array⟦Object,Index⟧⟧`), the generic narrowing forwarders of `dumpOverloadedMethodChaining` (`compiler/codegen/CodeGen.java:1755-1785`). `Vector`'s class holds those at `Array1`'s schema only. So `a.map[\RR64\](f)` for `a: Array[\RR64,ZZ32\]` holding a `__DefaultVector` dies, 'AbstractMethodError', R-1170.
- `Array2`'s class holds `offset(Tuple⟦FZZ32,FZZ32⟧)` and `toIndex(Tuple⟦FZZ32,FZZ32⟧)`, the tuple-joining bridges to its `offset(FZZ32, FZZ32)` and `toIndex(FZZ32, FZZ32)` (`joinsTupleElements`, the shadowed branch, `CodeGen.java:1747-1753`). `Matrix`'s class holds `offset(FZZ32, FZZ32)` and `toIndex(FZZ32, FZZ32)` only. So `Array`'s `opr[i:I]:=`, which calls `offset(i)` boxed, dies on a `__DefaultMatrix`, 'AbstractMethodError ... offset(Tuple⟦FZZ32,FZZ32⟧)', R-1234.

Without the library, each pair differs only in the order of the object's supertraits:

    TupleBridgeNotFirst.fss    trait Q extends { Other, P }   prelude and one: REACHED, then 'AbstractMethodError: Receiver class TupleBridgeNotFirst$O does not define or inherit ... off(\=Tuple⟦FZZ32,FZZ32⟧)'
    TupleBridgeFirst.fss       trait Q extends { P, Other }   prelude: REACHED, w =  2   3
    GenericNarrowNotFirst.fss  trait K extends { Other, H }   prelude: REACHED, then 'AbstractMethodError: Receiver class GenericNarrowNotFirst$O does not define or inherit ... \=m☝✖Arrow⟦Arrow⟦FZZ32,...'
    GenericNarrowFirst.fss     trait K extends { H, Other }   prelude: REACHED, m answered
    walk, all four: REACHED and their second line

The commands, in that folder: `bin/fortress compile P.fss`, then `bin/fortress run P`; `bin/fortress P.fss` for walk. R-1281's row (an inherited `override` through a supertrait not the first) names the same shape for the override bridge; it was not run here.

### The probe: the call names the finder by the subtrait's instance

`Vector`'s `+` calls `ivmap[\T\](...)` on `self` (`FortressLibrary.fss:2804-2805`). The ladder's `L14VecArith` on the base build dies:

    NoSuchMethodError: '... Vector⟦FRR64,4⟧.\=ivmap☝✖Arrow⟦Arrow⟦Tuple⟦FZZ32,T⟧,Object⟧,Array1⟦Object,0,s0⟧⟧(long, String)'

`Array1`'s interface declares the finder as `\=ivmap☝✖Arrow⟦Arrow⟦Tuple⟦FZZ32,Object⟧,Object⟧,Array1⟦Object,b0,s0⟧⟧(long, String)` (`javap -p`). The call writes `T` where the finder writes `Object`, and `0` for `b0`. The call's name is `NamingCzar.genericMethodName(method, overloading_schema, ...)` of the checker's overloading schema (`CodeGen.java:7838-7856`); the finder's is `NamingCzar.genericMethodName(new FnNameInfo(x, trait_static_parameters, ...), self_index, ...)` of the declaration (`:3183`). R-643's own test, `compiler_tests/XXXInheritedGenericMethodCalledByName`, shows `H` for `E` in the same way (its row). Read in the code and the jar; no fix was tried.

### The probe: a unit operand of a nullary operator

R-1169's reproducer, `NullaryBigOprArgument.fss`, compiled against the prelude, dies: 'IncompatibleClassChangeError: Class ...FVoid does not implement the requested interface \=Arrow⟦Tuple⟦NullaryBigOprArgument\%Red⟦FZZ32⟧,...'. The generic `BIG OPLUS`'s body, `javap -p -c`:

    0: getstatic     ... use⟦T⟧ ... closure field
    3: invokestatic  FVoid.make:()FVoid
    6: invokestatic  "...BIG OPLUS⟦T⟧...".the_function:()Red⟦T⟧
    9: aload_0
    10: invokeinterface ... apply:(Red⟦T⟧;T)String

`BIG OPLUS[\T\]()` is an `OpExpr` whose one argument is `()`. `CodeGen.forOpExpr` evaluates it through `evaluateSubExprsAppropriately` (`CodeGen.java:6075-6136`), which visits the `VoidLiteralExpr` and pushes `FVoid`, where `evalArg` pushes nothing for it (`:8427-8428`). The callee takes no parameter, so the `FVoid` stays, and `apply`'s receiver is it.

### The probe: the arm of a dispatch method for a pair

`Array2`'s class holds a dispatch method `_{_}(Any)` over its subscripts of one argument: `TrivialOpenRange`, `Range[\(ZZ32,ZZ32)\]` and the pair index. `javap -p -c` of its arm for the pair:

    18: aload_0
    19: instanceof    FZZ32
    25: aload_1
    26: instanceof    FZZ32
    32: aload_0
    33: aload_1
    34: checkcast     FZZ32
    37: aload_2
    38: checkcast     FZZ32
    41: invokeinterface "Array2⟦T,b0,s0,b1,s1⟧"."\=_\{_\}":(FZZ32;FZZ32;)T

The method takes one value, local 1. The arm tests locals 0 and 1, `self` and the boxed pair, and loads locals 1 and 2. The JVM refuses it at load, 'Bad local variable type ... @37: aload_2', the ladder's wall 1. `OverloadSet.java:1466-1486` makes the arm's type structures from the pair's elements, where the member has one parameter of a tuple type, and `:1873-1880` loads each element from `argumentLocal(j, firstArgIndex)`. The arm calls the method at the elements on the `Array2` interface, which no class of the library's matrices answers (below): after P's repair, a pair that reaches this dispatch on a library matrix meets R-1171 until run 2.

### The probe: the subscript at the pair's elements

The read `w[i,j]` names `_{_}(FZZ32, FZZ32)` on the receiver's class (R-1171's row). `Array2`'s class holds `_{_}(Tuple⟦FZZ32,FZZ32⟧)`, `ReadableArray`'s `opr[i:I]` at the pair, boxed; `_{_}(TrivialOpenRange, FZZ32)` and `_{_}(FZZ32, TrivialOpenRange)`; and the dispatch methods `_{_}(Any)` and `_{_}(Any, Any)`; and no `_{_}(FZZ32, FZZ32)`. `Matrix`'s class holds `_{_}(Tuple⟦FZZ32,FZZ32⟧)` and the two-argument ones, and no dispatch method. F-378's method at the elements, which the class loader writes, is written only in a class instantiated at the tuple; `Array2` fixes `ReadableArray`'s `I` at the pair by its `extends` clause.

### The probe: the sized scalar extension under the checker

`sized-scalar-decls.py` adds to the api and the component sixteen declarations after the library's pattern for `DOT` at `Vector` and `T` (`FortressLibrary.fss:2888-2898`): `+`, `-`, `MIN` and `MAX` between a `Vector[\T,n\]` or a `Matrix[\T,n,m\]` and a `T`, each way round, each answering the sized type, as

    opr +[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](x: Vector[\T,n\], y: T): Vector[\T,n\] =
        cast[\Vector[\T,n\]\](x.map[\T\](fn (e: T): T => e + y))

`MIN` and `MAX` add `StandardMin[\T\]` and `StandardMax[\T\]` to the bound.

- **Walk:** `SizedScalarWalk.fss` prints `5.0 -3.0 5.0 2`. Walk loads the library with them, `z: Vector[\RR64,3\] = v + one` binds, and `(m MAX one) + 2.0` stays a `Matrix[\RR64,2,2\]`.
- **The count stage:** `FortressLibrary 32`, `#total 16`, `#crash none` (`explorations/coordinator/tools/checker-count/run.sh`, 46 s). The 16 are the eight declarations of `+` and `-`, each refused twice beside `AdditiveGroup`'s own: 'Invalid overloading of + in API FortressLibrary: [\T extends AdditiveGroup[\T\]\](AdditiveGroup[\T\], T)->T @ ...FortressLibrary.fsi:272:5-37 and [\T extends Number MultiplicativeRing[\T\], nat n\](Vector[\T,n\], T)->Vector[\T,n\] @ ...'. `MIN` and `MAX` pass.
- **At a literal size:** one declaration, `opr +[\T extends { Number, MultiplicativeRing[\T\] }\](x: Vector[\T,4\], y: T): Vector[\T,4\]`, gives `#total 1`, the same message. So the `nat` parameter is not the cause.

By reading, the pair is valid as P-157's are. The first argument is a `Vector[\T,n\]`, whose one `AdditiveGroup` instance is `AdditiveGroup[\Vector[\T,n\]\]`, so `AdditiveGroup`'s `X` is that vector; then the second argument would be both a `Vector` and a `T`, and `T` extends `Number`, which `Array1`, above every `Vector`, excludes (`FortressLibrary.fss:2698-2701`). The library's generic block between an `Array` and a scalar passes the same check (P-157), and the checker's exclusion test (`OverloadingOracle.excludes`, with `TypeSchemaAnalyzer.reduceED`; `perf-probes/self-type-exclusion/REPORT.md`) does not reach this case. No row holds it. Not traced further: rung L's first step.

### The check's probe: the shape of fork L1's refusal

Run at the check of this record, on the base build `/home/user/fortress-base39` with a private copy of its `default_repository/caches-one`, `FORTRESS_LIBRARY=one`, `bin/fortress typecheck <P>.fss`, about 3 s each, no build and no compile. The programs are in `compile-ladder/plan-39/probes/rung-causes/`.

- `SizedPlusLib.fss`, the sized `+` of the probe above in a program against the one library: accepted, exit 0. The checker does not check a program's operator against the library's (R-918), so a test of fork L1 holds both declarations in the program.
- `SizedCombineOwn.fss`, the pair without the library: a self-typed `Grp[\T extends Grp[\T\]\]` with `abstract combine(self, other: T): T`, a `Rng[\T\]` below it, an `Arr[\T, nat n\] excludes { Num }`, a `Vec[\T extends { Num, Rng[\T\] }, nat n\] extends { Arr[\T,n\], Grp[\Vec[\T,n\]\] }`, and `combine[\T extends { Num, Rng[\T\] }, nat n\](x: Vec[\T,n\], y: T): Vec[\T,n\]`: refused, exit 255, 'Invalid overloading of combine in component SizedCombineOwn: [\T extends Grp[\T\]\](Grp[\T\], T)->T ... and [\T extends Num Rng[\T\], nat n\](Vec[\T,n\], T)->Vec[\T,n\]'. The library's refusal, without the library.
- `SizedCombineOwnG.fss`, the same with `Grp[\T\]` written in both bounds, as the library's unsized block writes `AdditiveGroup[\T\]`: refused alike. The bound's indirectness, `MultiplicativeRing[\T\]` extending `AdditiveGroup[\T\]` (`Library/FortressLibrary.fss:374-375`), is not the cause.
- `SizedCombineOwnNoNat.fss`, the same without the size parameter: refused alike. The size is not the cause, as the literal-size run above found.
- `SizedCombineOwnNoGrp.fss`, the same with `Grp[\Vec[\T,n\]\]` taken out of `Vec`'s `extends` clause: accepted, exit 0.

So the refusal needs the sized declaration's first parameter type to be itself an instance of the self-typed trait, as `Vector[\T,n\]` extends `AdditiveGroup[\Vector[\T,n\]\]` and the unsized block's `Array[\T,I\]` does not. It agrees with the count stage's run above: `MIN` and `MAX` passed, since `Vector` extends no `StandardMin` or `StandardMax`. By reading, the exclusion test's reduction meets two instances of the trait on the first argument, `AdditiveGroup[\X\]` and `AdditiveGroup[\Vector[\T,n\]\]`; the rules make `X` the vector, and then the second argument a vector and a `T extends Number` at once, which `Array1`'s `excludes { Number, String }` (`FortressLibrary.fss:2700`) empties. Where the reduction loses that step is rung L's trace.

### The probe: defects

- R-1170, R-1234, R-643, R-1169, R-1054 and R-1171: their causes, above. Each row's claim stands.
- A new defect, for rung L to file as `NEW-L-1`: the compiled checker refuses a sized scalar operator at `Vector` or `Matrix` beside `AdditiveGroup`'s own, which P-157's reading accepts; walk runs it.
