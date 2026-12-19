<!-- The combined post-batch review of climb batch 42b, run 2 of `coordinator/CLIMB-BATCH-42.md`, nine rungs (K1, tuple spreading decided in one run-time function with descriptors chosen by role; Q, an overloaded function value at a generic arrow refused where it fits at two instances; G, a getter beside an inherited method of its name refused on both paths; S, the comparisons' meet renamed SQCAP; B, the saturating operators in the one library and the prelude's swapped spellings fixed; W2, walk's choice at a call; Z2, a size's fit to its kind and its postfix spelling decided once; M1 and M2, 198 test files moved onto the one library), all approved by their skeptics, B's two contested fixes upheld and G's reverted by their judges, the gate green at its one run, by a review worker reading only: the landed changes against the decisions on record and the library's way, each decision in one line, the team's tests rewritten, the count's table, the gate and microGPT, the decision sites that rungs added where code elsewhere decides, the misses by kind, the briefing's use, re-measuring and the rungs' size, the cost in three spans, events, the routing check, the skill sentences made false, a section for the curator, and the list for run 3, from which run 3's record is amended. -->
<!-- Base `2350a5d511c4210636eaf4522940b0dbe9884a6d`; base build `/home/user/fortress-base42b`, built at `083f4d17c3` and checked out at the base; launched from the coordinator's check-in turn of 06:35 UTC on 2026-12-19 (trigger `trig_01HiWMq8PfZuZ7TQmK4dF5td`, task `wroy34sad`), run `wf_e708c9eb-11a`, whose first agent's first record is at 06:35:35.568 (the disk check); the journal holds one `launched` line and 25 agents, each started once; the VM had booted at 06:20:08 (`uptime -s`), 15 minutes before the launch, and no stop came during the run. The gather started at 14:34:29 from `a87e3c3c7f` (its `headBefore`). Landed on `main` as K1 `472524637b`, Q `55dce8308d`, G `69834f5f9c`, W2 `ca0ddd1fcb`, M1 `cc3fbfa7bc`, M2 `ad11144a60`, S `686aec2953`, Z2 `89bfdbb971`, B `6fbe7d22d1`, the closes `888cf29b30`, the gather's record `335031191a`, the review's corrections `10798f12cd` and the commit stage's `09528d13be` (16:37:26), pushed with no hold (`pushHeld` false). Read against the landed tree `09528d13be`, `main`'s head while this review ran. Sources: P-30, P-37, P-38, P-46, P-58, P-73, P-91, P-102, P-148, P-180, P-181, P-188, P-189, P-192; F-53, F-240, F-354, F-372, F-378, F-522, F-561 to F-569; the batch record's sections 1 to 9 and its Fable read of run 2's amendment, `coordinator/climb-batch-42b-review-2026-12-19.md` (by its citations in the record); `compile-ladder/climb-batch-42b/` (`RECORD.md`, `gate/`); the nine rungs' `REPORT.md` and `SKEPTIC.md`, rung G's and rung B's `JUDGE.md`; the run's results as the journal holds them, read by key with python; the 25 transcripts of the run's folder; the coordinator's transcript for the launch; the check-in file `batch42/checkins.txt` in the scratchpad; run 1's review, `reviews/batch-42-review.md`, for the form and the measures before. The gate's results are cited as its agents returned them and as `gate/` holds them, and were not run again. The measures are `batch-measures.py` on the run's folder, `spend.py` over the folders named in section 9, and scratch scripts in /tmp/claude-0/s/942566632896/scratchpad/batch42b/rev42b/ (copied from run 1's reviewer and adapted: agents42b.py, spans42b.py, coord42b.py, brief42.py, brief42c.py, ef42b.py, events.py, skill.py, teamlines2.py, calls.py). Tokens are writes only (input plus cache creation, one count per message id). Each claim carries its kind: (o) observed, a command's output or a transcript; (c) read in the code or a text of the tree; (h) read in the history, git or the record; (i) inferred. Besides reading, this review ran those scripts, `ledger.py heads` (on copies of the ledger at seven commits) and `landing-check`, grep, sed, diff and git. It ran no build, suite, stage, JVM or Fortress program. -->

# Climb batch 42b, run 2: nine of nine rungs landed; two of B's skeptic fixes upheld and one of G's reverted by their judges; the gate green at its one run, 4,488 tests; 8 rows closed and 9 opened, so the open rows rose from 655 to 656, with R-1513 rewritten CONTESTED for a fork of the curator's; tuple spreading decided in one run-time function with 25,548 classes unchanged, the saturating operators in the one library with the prelude's swapped spellings fixed, and 198 test files moved onto the one library; microGPT's quick checks 7 of 7 each under walk in 91 s against the base's 87 s on the same host and compiled in 154 s; 9.06M written in 10 h 3 min against 8.15M and 10 h 45 min to 11 h 45 min; one decision site added where code elsewhere decides, not yet routed; no finding changes a decision of the curator's

## What came up in this run

### 1. The landed changes against the decisions, rung by rung

Lines are those of `main` at `09528d13be`. Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`. The gather applied the rungs in the order K1, Q, G, W2, M1, M2, S, Z2, B: three files are shared (`Library/FortressLibrary.fsi` and `.fss` by S and B, `explorations/compile-ladder/gate/suite-compiled.tsv` by M2, S, Z2 and B), each rung's lowest edited line ordered them, no pair both ways, so S waited for M2 and B for Z2; every hunk applied with `git apply --3way --index` with no hand resolution, and the merged tree built at once ('BUILD SUCCESSFUL', 'Total time: 36 seconds') (h, `climb-batch-42b/RECORD.md`, "The rungs applied, in order", "Conflicts"). The batch changed no file under `.claude/` or `docs/` and no line of POSITIONS between the gather's start and the landing: `git diff --name-only a87e3c3c7f 09528d13be -- .claude docs explorations/coordinator/POSITIONS.md` prints nothing (o). No model line changed: `git diff --name-only 2350a5d511 09528d13be -- explorations/run-c4 explorations/apl explorations/run-c5` prints nothing (o). Outside `explorations/`, `.claude/` and `docs/`, 579 files changed, 502 of them renames, 1,604 lines in and 894 out; the code, the libraries and Appendix I, 31 files, 1,017 in and 745 out (o, `git diff --shortstat`, with renames found).

**K1, the code generator and the class loader: no row closed, as planned; R-1556 filed by the skeptic; F-561 added, F-378, F-354 and F-521 rewritten. Fork X4; the curator's "Yes" of 01:24 UTC on 2026-12-16; P-192.**
- One run-time class, `runtimeSystem/Flatten` (`Flatten.java:14`), its imports `java.util` alone, decides whether a tuple-typed position travels as its elements; the six places call it, one commit each (`NamingCzar`'s `forTupleType` and its splice variant, `CodeGen`'s bridges and the factory's count, `OverloadSet`'s count and tuple arms, `Instantiater.visitMethod`); `InstantiationMap`'s dead flag and the closure field's second form are deleted; `jvmMethodDesc` is folded into `Flatten.Role.METHOD` (h, RECORD.md, "Points to report"; c).
- Every descriptor call of the four call files names a role, 102 lines, none with a flag, where the base had 51 lines, 40 with a flag; three one-value lines keep PARAMETERS so that no answer changes (`OverloadSet.java:687`, `:749`; `CodeGen.java:8408`), routed (h).
- The byte oracle, base build against the rung's tree, both sides cold: 'TOTAL jars 243, entries 32835, classes 25548, jars differing 0', the negative control caught, by the worker and again by the skeptic (h, the skeptic's result). The skeptic's first base side compiled the head's library with the base build and differed in 31 jars; it was its setup, removed (K1.skeptic.4) (h).
- The guard, K1's first commit `4937c1795f`, renames the revival's `tests/OverloadSingleParamUnbounded.fss` to `tests/DispatchArgumentShape.fss` with the suite's A13 to A15; the team's pair `h` of `XXXtupleTypeParam3` stands there as `byCount(a, b)` beside `byCount(t: (ZZ32, ZZ32, ZZ32))` (`DispatchArgumentShape.fss:24-25`) (c).
- The skeptic measured the report's read-in-code defect: an imported top-level variable of a tuple type stops compiled at class load, `ClassFormatError`, on the base and the head alike (R-1556, `compiler_tests/XXXImportedTupleVariableCompiled.test`) (h).
- **Within the record and the decisions:** yes (X4, P-192, the curator's ruling that a consolidation has no test first) (h).

**Q, the checker: R-1491 closed; F-562 added. P-181; fork X20.**
- `Functionals.ambiguousInstances` (`scala_src/typechecker/impls/Functionals.scala:380-443`) infers a generic call's static arguments once for each choice of one arrow of an overloaded function value, inside a tuple argument too, on both inference paths, and more than one distinct instance is `AmbiguousInstanceError` (`exceptions/ApplicationError.scala:190-208`), refused where the declaration is the call's most specific (`resolved`, `Functionals.scala:1404-1411`) (c, h).
- The skeptic's `1c847e4aef`, a defect of the change: where only the attempt with coercion finds the instances, as through a numeral's, the call was refused with subtyping's words; it now reports the refusal's (`:1331-1340`), seen red on the worker's head and green after (h, the review's `fixesChecked`).
- **Within the record and the decisions:** yes (P-181, X20) (h).

**G, the disambiguator: R-1494 closed; R-1557 filed; R-1513 rewritten `CONTESTED`; F-563 added. Fork X15; the skeptic's fix contested and reverted.**
- The refusal 'Getter/setter declarations should not be overloaded with method declarations.' (the constant `accessorBesideMethod`, `scala_src/disambiguator/ExprDisambiguator.scala:999`) reaches the members that a trait, object or object expression provides, its own and those it inherits (`checkAccessorsBesideInherited`, `:1011-1046`), read by `STypesUtil.exprProvidedMembers` (`scala_src/useful/STypesUtil.scala:2311-2342`), level by level by the traits chapter's "inherits" (`Specification/basic/traits.tex:584-591`), on both paths (c, h).
- **The section's third shape is not built.** Its default read "an object's own `x()` beside an inherited getter `x`" as invalid and planned R-1513's close (`coordinator/CLIMB-BATCH-42.md:1348`, `:1353`). The worker's first code state, reading every member of every supertrait, refused 215 declarations of the one library, which redeclare `Object`'s getters `asString` and `toString` as methods, the team's `compiler_tests/Compiled17ddd`, `dddd` and `ddddd`, and 9 walk tests; it reported the step as not small and did not widen it (fork X3), kept an own redeclaration at the member's parameter type from being inherited, and wrote its third test over `x(n)`, which both readings refuse (h, G's `REPORT.md`, section 1 and decision 2).
- The skeptic's `166d493167` read a redeclaration as hiding the member along every line of the extends clause; the judge reverted it (`a18527077a`, `48f6080b6d`): F-372 reads "inherits" by the letter for two methods, and the overloading check's premise that a getter and a method never share a name (`scala_src/typechecker/OverloadingChecker.scala:635-641`) holds only under the worker's reading (h, G's `JUDGE.md`, section 2).
- `compiler_tests/TypecaseBinderMethodCall.fss`, the revival's, respelled (G.reserved.1, section 5) (h).
- **Within the record and the decisions:** R-1494 yes (X15). The third shape departs from the section's text, reported as fork X3 asks; its reading is the curator's fork, filed with the tree as landed as its default, (a) with (a1), where the section's default was (b) (`PLAN.md:461`) (h, c).

**S, the library: R-1473 closed; R-1559 and R-1560 filed, R-1561 and R-1562 by the skeptic; F-567 added, F-522 rewritten. P-189; fork X6.**
- `SYMMETRIC_PARTIAL` is `SQCAP` on 41 lines in five files, 30 of them the team's (`Library/FortressLibrary.fsi`, `Library/FortressLibrary.fss:145-218`, `Library/RangeInternals.fss`, `compiler_tests/Compiled17ee.fss`, `CompilerLibrary/FortressLibrary.fsi`); `git grep -nw SYMMETRIC_PARTIAL` outside `explorations/` prints nothing; the promoted `tests/ComparisonSqcapWalk.fss` passes under walk and joins step 7 under the one library (h, S's `REPORT.md`; c).
- **The section's proof was not reached.** The team's `ComparisonTest1` moved unchanged to `one_library_tests/` by X6's fall-back, since the harness runs no program named by a path (R-1560); there it links and does not run: its run stops at `:28`, where the one library's `Comparison` has no `asExprString` (R-1559), and would stop again at `:33-36`, four asserts of the prelude's `asDebugString` (R-363, the curator's ask). Its other asserts, the 16 of `SQCAP` among them, pass in a probe copy (h).
- **Within the record and the decisions:** the rename yes (P-189, X6); P-188's and P-189's sentence that the test then "runs on the one library as written" is no longer true (section 3, (B)).

**B, the library, the prelude and two helpers: R-797 and R-348 closed; F-569 added, F-130, F-306 and F-313 rewritten. P-73, P-38, P-58; forks X7 and X10; two contested fixes upheld.**
- `BOXPLUS`, `BOXMINUS` (binary and prefix), `BOXDOT` and `BOXTIMES` declared abstract on `Integral` and bound on `ZZ32`, `ZZ64`, `NN32` and `NN64` to the existing saturating helpers beside their wrapping siblings, as the plain operations on `ZZ` (`Library/FortressLibrary.fsi:478-491` and on), 25 bindings, each a `builtinPrimitive` of a helper of `nativeHelpers/` (h, c).
- The prelude's box spellings now saturate and its dot spellings wrap, `BOXCROSS` and `DOTCROSS` becoming `BOXTIMES` and `DOTTIMES`, no declaration added (`LibraryBuiltin/CompilerBuiltin.fss:586-598`, `:671-683`, `:765-777`, `:831-843`); 89 test lines in nine programs respelled to the meaning each asserts, 80 of them the team's (section 5); `XXXBoxDotSpellingsRungW` promoted (h, c).
- The skeptic's `6fb22a0234` and `b48d2d0c1d`, defects of the rung's own operators through two team helpers: `NN64`'s saturating product by 0 died with `ArithmeticException` (`nativeHelpers/simpleUnsignedLongArith.java:150`), and `NN32`'s `MAX BOXDOT MAX` answered 1 (`simpleUnsignedIntArith.java:138`); each seen red first; the worker had left the first unfixed since the section put `nativeHelpers/` under "Not"; the judge upheld both by P-38 and P-180 (h, B's `JUDGE.md`).
- The gather corrected Appendix I's natives Effect, '402 of the 430' bindings and thirty-seven and thirty-six on `ℕ64` and `ℕ32` (`Specification/appendices/changes.tex:5111-5114`, `:5126-5127`) (h).
- **Within the record and the decisions:** yes (P-73, P-38, P-58, X7, X10); prefix `BOXPLUS` on `ZZ`, which the specification lists, is not declared (R-429 stays) (h).

**W2, walk: R-1309, R-1508 and R-1550 closed; R-1558 filed by the skeptic; R-1308 and R-1553 rewritten; F-564 added, F-435 and F-366 rewritten. Forks X19, X28; P-46, P-181.**
- Walk's choice compares two declarations as they read at the call (`OverloadedFunction.atCall`, `interpreter/evaluator/values/OverloadedFunction.java:3547-3556`): a varargs parameter at its expansion to the call's arguments, one tuple parameter as its elements, and two dotted methods without static parameters of their own with their receivers (`plainDottedMethod`, `:3563`; `Overload.MethodOverload.withReceiver`, `Overload.java:50-52`); a numeral's own coercion reaches a declaration of one pair parameter element by element (`belowByNumerals`, `:3027-3044`) (c).
- The skeptic's `a72e2d6a8d`, a defect of the change: the tuple branch converted every element, so `wideFirst(z, 1)` ran `(ZZ64, NN32)` beside `(Any, Any)`; `numeralsAlone` (`:3622-3633`) admits only numerals, by P-46 (h).
- `XXXVarargsBesidePlainWalk` promoted to `tests/VarargsExpansionDispatch.fss`; R-1550's case, `tests/DottedVarargsMethodChoiceWalk.fss`, off step 7's list while the checker refuses its call (R-1553); `tests/ReturnRuleTupleInstanceRefused.test`'s key respelled for the checker's line break (run 1's review-routed.1), the program owed a line on step 7's list (section 5) (h).
- **Within the record and the decisions:** yes (X19, X28, P-46, P-181) (h).

**Z2, the run time, the checker and walk: no row closed, as planned; R-1563 and R-1564 filed; F-568 added. Fork X27.**
- A size's fit to its kind is one function, `Naming.sizeOutOfKind` (`runtimeSystem/Naming.java:1309-1317`), and a size's postfix spelling one reader, `Naming.readPostfix` (`:1406-1427`, `PostfixSize` `:1375-1394`), which the class loader (`refusedInstance`), the checker (`sizeOutOfRange`, `sizesReadAsValues`) and walk (`bindGenericParameters`, `forIntBase`, `forIntBinaryOp`) call; `Naming.NN32_MAX`, the checker's three constants and words, walk's literal bounds and words and both stack walks deleted, +128 and -92 lines (h, c). Run 1's review's decision sites 1 and 2 are so moved (section 7).
- Walk's refusal takes the checker's words (Z2.reserved.1); the guard `compiler_tests/IntArithBeyondRun.test`, the loader's `int` kind at 2147483648, passes on the base and the final tree (h).
- **Within the record and the decisions:** yes (X27; item 701's refusal type unchanged) (h).

**M1 and M2, the tests' move: no row closed, as planned; R-343, R-514, R-1000, R-661, R-701, R-604, R-73, R-330 and R-747 rewritten, R-1277 and R-1482 noted, the notes of R-19, R-322 and R-340 repointed; F-565 and F-566 added, F-522, F-496, F-122 rewritten, and 28 entries' citations repointed. P-37; the move's rule; fork X9.**
- M1 moved 169 of `compiler_tests/`' 1,225 test files, 383 files with their programs and helpers, by `git mv`, seven team `.test` files' `STATIC_TESTS_DIR` lines rewritten and no program line changed; run before the move under the one library at the old place, 'OK (522 tests)' (h).
- M2 moved 29 test files of `other_compiler_tests/` and `library_tests/` (111 files), three of the four real gaps as expected failures with keys rewritten to the one library's failures, held R-343 in place by an in-place expected failure since its api is shared with an `XXX` test that stays, turned 107 lines of step 7's list to `one`, and gave R-1277 and R-747 in-place expected failures; R-1482 has none, since the harness runs no program named by a path (h). Its skeptic moved two test files back whose citations clause 5 keeps (`50af132a61`; F-265's `Go1a.fss`, R-346's `IntConversionsRungW.test`) (h).
- **Within the record and the decisions:** yes (P-37, the move's rule, X9), with R-343 and R-1482 not done as the section wrote them, each reported (h).

**The stages after the rungs** (h, the run's results; RECORD.md).
- **The gather** (14:34:29 to 15:22:12): merged with no conflict, one build, the batch's 11 walk programs 'OK (11 tests)', the compiled tests 'OK (14 tests)', 'OK (29 tests)' and, with `FORTRESS_LIBRARY=one`, 'OK (22 tests)', the 52 demos ('52 run, 52 reached their end'), the specification built once; numbered nine rows; closed eight; cleared two landing-check findings (R-1130's reproducer, which K1 renamed, and a match on R-661's stem, gather.1); filed G's fork and S's ask in a new PLAN list, "Climb batch 42b, listed for his review".
- **The merged-diff review** (15:22:14 to 16:31:18) approved with no blocking finding. Its corrections `10798f12cd`: F-568's citation of `MethodInstantiater.java:241`, Z2's cite of a file of K1's, re-mapped to `:226`, which the gather's re-map missed since it reads shared files only; F-566's and F-522's library track, 69 not 71; F-563's citation of "inherits"; G's fork in PLAN cut to two sentences beside the record's default (b); two PLAN clauses.
- **The gate** ran once, green (section 6). **The commit stage** wrote F-53 and F-240, ran the walk check against the base on the same host and then the compiled check, copied the gather's PDF, and pushed.

### 2. Whether each fixed row was a defect, by the team's intent

**How it was read.** `teamlines2.py` on each rung's commit, widened to the prelude, `CompilerLibrary/` and the test folders: every line that a hunk removed, kept where it stands verbatim in the same file at the team's `a874948ac` and the commit does not add back (o). Then the team's words on those lines.

**The answer: no fix took out behaviour that the team stated as its rule, but where a decision of the curator's changes it.**
- K1: 311 team lines of the six places, among them the team's own marks of stopgaps: "Clone of above, to clean things out, TYPE DESCRIPTORS != METHOD DESCRIPTORS", "TODO CASES BELOW OUGHT TO JUST FAIL, WILL TEST SOON.", `unwrap_expanded_tuples_in_arrows = false; // Quit flattening tuples!` and "This is a hack; when a closure looks different depending on ..." (o); the byte oracle shows no class changed.
- Q: four lines, the team's return of the first solvable candidate ("We've reached a fixed point and all args are checked!") (o). The team's solver takes one branch of an `Or` (`Formula.scala:566-573`), and the type group's paper lets a checker take any applicable instance (`Papers/Variance/resolve.tex:920-922`, Q's revival change); P-181 makes the order of declarations decide no call (c, h).
- G: two lines, the `case SObjectExpr` pattern and the refusal's `error(...)` line, its words kept in a constant (o): the team's rule, widened to what a type inherits by `traits.tex:555`.
- W2: one line, `params = Useful.prepend(mc.getDefiner(), super.getParams())`, now `withReceiver`, the same value (o).
- Z2: three lines, walk's 'Negative nats are unNATural' and its comment "// Move this check into the param-specific binding code." (o): the team asked for the move that Z2 makes.
- S: 22 team lines of code renamed and 8 of `Compiled17ee`, the team's 2007 spelling replaced by its 2011 one (P-189); `library_tests/Comparison.test:10` changed (o).
- B: the prelude's 48 lines (`CompilerBuiltin.fsi` 10, `.fss` 38), whose reversal "comes from one commit that states no reason" (B's revival change), P-73 reading it as a mistake and P-38 fixing it in the prelude; 80 lines of the team's tests (section 5); one line of the team's `simpleUnsignedIntArith.java`, wrong past 2^63 (o, h).
- M1 and M2: moves; the seven team `.test` lines of section 5 (o).

### 3. The decisions that landed, each in one line, and whether each is a real fork

The four kinds, as in run 1's review: **(A)** it would change a decision of the curator's, or an entry the curator is to decide; **(B)** a reason in the record that is no longer true; **(C)** a correction of an entry's ground that changes no decision; **(D)** a confirmation, settled by the source named.

1. K1: tuple spreading decided in one run-time function, `Flatten`, with a role at every descriptor call and `jvmMethodDesc` folded; 25,548 classes unchanged: (D), X4, P-192, the curator's "Yes" of 01:24 UTC on 2026-12-16.
2. K1's guard: the suite's A13 to A15 in `tests/DispatchArgumentShape.fss`, the team's pair `h` among them as `byCount`: (D).
3. K1's skeptic: R-1556 filed with its expected failure: (D).
4. Q: a generic call whose overloaded function value fits at more than one instance refused, the call to write its static arguments (R-1491): (D), P-181, X20.
5. Q's skeptic: the refusal's words where only the attempt with coercion finds the instances: (D).
6. G: a getter, setter or field beside a dotted method of its name among what a type provides refused on both paths, read level by level (R-1494): (D), X15; an own redeclaration of the other kind at the member's parameter type not refused (R-1513 `CONTESTED`): (A), the curator's fork, at the tree's default (a) with (a1), where the section's default was (b).
7. G's judge: the skeptic's reading along every line reverted: (A), inside the same fork, (a2) the way not taken.
8. S: `SYMMETRIC_PARTIAL` renamed `SQCAP` everywhere, `ComparisonSqcapWalk` promoted, `ComparisonTest1` moved to `one_library_tests/` and linked, not run (R-1473): (D), P-189, X6; and (B) for P-188's last sentence and P-189's sentence that the test then runs on the one library as written.
9. S's ask on `ComparisonTest1`'s four `asDebugString` asserts (R-363): (A), the curator's, at its default, the test linked and unrun.
10. B: the saturating operators declared in the one library over the existing helpers, plain on `ZZ` (R-797): (D), P-73, P-58, X7; the prelude's box and dot spellings given the specification's meaning, `BOXTIMES` and `DOTTIMES` for its crosses, R-348's lines respelled once (R-348): (D), P-38, X10; and (B) for P-73's "The saturating operators are not in the interpreter's library" and P-38's "So the prelude's swapped spellings of them (R-348) take the specification's meaning", both now done.
11. B's skeptic, upheld by the judge: two team helpers fixed, `NN64`'s saturating product by zero and `NN32`'s past 2^63: (D), P-38, P-180.
12. W2: walk's choice reads a varargs declaration at its expansion, one tuple parameter as its elements, a numeral's coercion through it, and two plain dotted methods by their receivers (R-1309, R-1508, R-1550): (D), P-46, P-181, X19, X28.
13. W2's skeptic: only numerals convert to reach a pair parameter: (D), P-46.
14. Z2: a size's fit to its kind and its postfix spelling each decided once, in `Naming`; walk's words the checker's: (D), X27; item 701 unchanged.
15. M1: 169 test files of `compiler_tests/` moved onto the one library as written: (D), P-37, the move's rule.
16. M2: 29 test files moved, three gaps as expected failures, R-343 held in place, step 7's 107 lines turned to `one`, R-1277 and R-747 in-place expected failures: (D), P-37, X9.
17. The gather: Appendix I's natives Effect corrected: (D).
18. The review: F-568, F-566, F-522 and F-563 corrected, G's fork cut to two sentences: (D).

**The workers' decisions** (`decisions`, 89 in all: K1 11, Q 13, G 12, S 9, B 11, W2 9, Z2 10, M1 7, M2 7) are (D), each within its section's fork, but G's decision 2, the third shape, which is the fork of line 6 (h). **The skeptics'** 21 fix commits (K1 4, Q 2, G 3, S 1, B 3, W2 2, Z2 2, M1 1, M2 3), 5 of them defects of the change that landed (Q 1, B 2, W2 1, M2 1) and one, G's, contested and reverted (o, the results' `fixes`; h).

**The count.** 18 decisions landed: (D) all but two; (A) two of the curator's, G's fork and S's ask, each at its default; (B) for four sentences of P-188, P-189, P-73 and P-38. Real forks put to the curator by this run: two, G's fork and S's ask.

### 4. What the fixes let go, and the open rows

**FACTS.** `ledger.py landing-check 2350a5d511c4210636eaf4522940b0dbe9884a6d` prints 'ledger.py landing-check: 2350a5d51..HEAD: no finding' on `main` today (o). The gather folded the record's list "For the record-landing workflow" (F-378, F-354, F-522, F-130, F-496, F-366, F-435 rewritten; F-140 and F-547 needing none), moved 21 entries' citations and repointed M1's 28 (h, RECORD.md, "FACTS entries").

**FACTS's size, rung by rung** (o, `git show <commit>:explorations/coordinator/FACTS.md | wc -c`): 730,862 characters and 440 entries at the base, 759,832 and 449 at the landing: **+28,970 (+4.0 %), nine entries more (F-561 to F-569) while 8 rows closed.**
- K1 +4,844; Q +2,759; G +3,025; W2 +3,230; M1 +3,766; M2 +2,752; S +2,957; Z2 +3,130; B +2,151; the gather's record −2; the review +353; the commit stage +5.
- So nine of nine rungs added an entry, four of them for rungs that close no row (K1, Z2, M1, M2): the eleventh run in a row (Part 1, process finding 10).

**The `XXX` tests** (o, `git diff --name-status 2350a5d511 09528d13be`). New: K1's skeptic's `compiler_tests/XXXImportedTupleVariableCompiled.test` with its link file (R-1556), passing; Q's refusal test `compiler_tests/XXXOverloadedFnValueGenericArrow.test`, passing; M2's in-place expected failures `one_library_tests/XXXExportVarRungX.test` (R-343), `XXXOneLibraryEmptyLoop.test` (R-747) and `XXXOneLibraryFixedWidthOverflowRungB.test` (R-1277), its moved `XXXRR64FunctionsRungF` (R-1000), and the moved `XXXStridedRangeRungT` (R-661) and `XXXVarargsContractUse` (R-701), each keyed on the one library's failure. Promoted: `XXXBoxDotSpellingsRungW` (R-348), `XXXComparisonSqcapWalk` (R-1473), `XXXVarargsBesidePlainWalk` (R-1309). Since the move, R-514 has no gated test, its notes say so (h, the review's `respelled`).

**The open rows**, by `ledger.py heads` on the ledger at each commit (o).
- At the base `2350a5d511`: **655** open (597 `NEGATIVE-VERIFIED`, 32 `NEGATIVE-BOUNDED`, 26 `CONTESTED`), `FIXED` 731; run 1's landing held 655.
- After the rungs' commits `6fbe7d22d1`: 664; after the closes `888cf29b30` and at the landing `09528d13be`: **656** (597, 32, 27), beside 129 `POSITIVE-VERIFIED`; `FIXED` 731 to 739.
- Closed 8: 348, 797, 1309, 1473, 1491, 1494, 1508, 1550. Opened 9: R-1556 to R-1564. R-1513 from `NEGATIVE-VERIFIED` to `CONTESTED`. Net +1 (o).
- By rung: K1 filed 1 (the skeptic's); Q closed 1; G closed 1, filed 1, rewrote R-1513; W2 closed 3, filed 1 (the skeptic's); S closed 1, filed 4 (two the skeptic's); B closed 2; Z2 filed 2; M1 and M2 none. The skeptics filed 3 of the 9 (o, h). B's two draft rows were not filed, since the judge upheld the fixes that repair them (h).
- Against the record's 9 (`CLIMB-BATCH-42.md`, "The measures"): 8, R-1513 not closed (section 1, G) (h).

### 5. The team's tests, the count's table, the distance and step 7

**Each line of the team's tests that a rung rewrote** (o, `git diff -U0 2350a5d511 09528d13be` on each changed test file that exists at `a874948ac`; h, the review's `respelled`).
- **B, to keep each assert's value under the specification's spellings (P-38), 80 lines in eight team files** (`6fbe7d22d1`):

      library_tests/Integer3.fss and Integer4.fss, 23 lines each, for example:
        before: assert((huge BOXPLUS huge) = twiceHuge)      after: assert((huge DOTPLUS huge) = twiceHuge)
        before: assert((huge DOTPLUS huge) = maxValue)       after: assert((huge BOXPLUS huge) = maxValue)
        before: assert(BOXMINUS minValue = minValue)          after: assert(DOTMINUS minValue = minValue)
        before: assert((huge BOXDOT huge) = 0)               after: assert((huge DOTTIMES huge) = 0)
        before: assert((huge DOTCROSS huge) = maxValue)      after: assert((huge BOXTIMES huge) = maxValue)
        before: assert((seven BOXCROSS five) = 35)           after: assert((seven BOXTIMES five) = 35)
      library_tests/NN32.fss 4, NN64.fss 8, ZZ.fss 2: the same exchanges (NN32: 'maxValue BOXPLUS 1 = 0' to 'maxValue DOTPLUS 1 = 0')
      library_tests/AverageTest.fss 8, ShiftTest2.fss 10: 'BOXCROSS' to 'DOTTIMES' in the seeds' wrapping products
      compiler_tests/IntegerLiteralsFolding.fss 2: '3 BOXCROSS 3' and '3 DOTCROSS 3' to 'BOXTIMES' and 'DOTTIMES'

  Every value is kept. In `Integer3.fss` and `Integer4.fss` the three `BOXDOT` asserts at `:115-117`, whose wrapped 0 the prelude's old `BOXDOT` gave, became `DOTTIMES` and now repeat the three at `:121-123`, so neither team test asserts `BOXDOT` any more (B.reserved.2) (c); `BOXDOT`'s saturating values are asserted by B's new `tests/SaturatingOperatorsWalk.fss` (h).
- **S (P-189, X6, `686aec2953`):** `library_tests/Comparison.test:10`, 'tests=ComparisonTest1 ComparisonTest2' to 'tests=ComparisonTest2'; `compiler_tests/Compiled17ee.fss:40-41`, `:51`, `:79-80`, `:90-91`, `:103`, `opr SYMMETRIC_PARTIAL` to `opr SQCAP` (a file that no `.test` names, which does not parse at `:21`, R-1470); the team's `ComparisonTest1.fss` moved unchanged. **The team's `ComparisonTest1`, which ran and passed under the prelude at the base (`library_tests/Comparison.test`: `link`, `run`, `run_out_WIcontains=PASS`), now runs on neither library** (o): it is linked only (`one_library_tests/ComparisonTest1OneLibrary.test`), until R-1559 and the curator's ask let it run.
- **M1, the folder line, seven team `.test` files** (`cc3fbfa7bc`): `AsString`, `DiamondOverriding`, `MultipleOverriding`, `Overriding`, `RedundantOverriding`, `api` and `parse`, each 'STATIC_TESTS_DIR=${FORTRESS_AUTOHOME}/ProjectFortress/compiler_tests' to '.../one_library_tests', their tests and values unchanged (o).
- No team demo changed (o).

**The revival's own test lines respelled, kept for the record** (h, the review's `respelled`, each read there against its rule; o): G, `compiler_tests/TypecaseBinderMethodCall.fss:34`, `:37`, `:42`, `:47`, `:56` (`Flagged`'s `side(n: ZZ32)` to `tag(n: ZZ32)` with `tag()` added to `Sided`, every value kept, by `traits.tex:555`); W2, `tests/ReturnRuleTupleInstanceRefused.test:1` ('should be a subtype of the\\s+return type of'); Z2, `tests/NatPowerOutOfRangeWalk.test:1` ('Static argument' to 'The static argument'); B, `compiler_tests/IntSemanticsRungB.fss`, nine lines, and `XXXBoxDotSpellingsRungW` promoted; M2, `one_library_tests/XXXStridedRangeRungT.test:3` and `XXXVarargsContractUse.test:3`, keyed on the one library's failures (R-661, R-701), and `RR64FunctionsRungF` moved as `XXXRR64FunctionsRungF` (R-1000); K1, `tests/OverloadSingleParamUnbounded.fss` renamed into `DispatchArgumentShape.fss`. No rule asks another value at any of them.

**The count's table and the distance.** **No row is new or risen:** `diff climb-batch-42/gate/checker-count.txt climb-batch-42b/gate/checker-count.txt` prints nothing; 'COUNT SAME   0, declared none' (o). The distance's table equals run 1's but for `#seconds`, 187 (`FortressLibrary` 116) against 172 (106), and `#machine`, '@ 2.30GHz', load at start 0.12, against '@ 2.10GHz', 0.40 (o, `diff`); 'DISTANCE SAME   0'. So no row needs tying to a rung edit; neither B's declarations on `Integral` nor S's renamed overloads brought a site into the one library. Q, G and Z2 change the checker: each worker ran both stages with P-148's timing (Q 95.4 s base, 87.1 s change; G 83.9 s and 85.6 s; Z2 87.4 s and 85.0 s), and each skeptic ran the count stage on base and head, the rule's exception (Q 88.1 s and 85.3 s; G 114.9 s and 89.3 s; Z2 104.0 s and 113.3 s in one session); S and B ran both stages; every table equals the last landed gate's (h). At the gate the distance stage ran beside `testFast`'s first minutes, to 15:26:09, and the count stage from 16:27:16 to 16:29:02, about 106 s, after step 7, 'real 1m45.8s', load 2.07 at its start (o, the gate's files and result). F-240's words hold.

**Step 7.** 'LISTED 439 PASS 438 FAIL 0 LEAVES 0 GONE 1', 'CANDIDATES 5 JOINS 4', one `RENAMED` (o, `gate/summary.txt`): the one gone is K1's renamed `tests/OverloadSingleParamUnbounded.fss`, whose new name `DispatchArgumentShape` joined; the renamed is W2's promotion, kept under `one`; G's three refusal programs joined; the fifth candidate, W2's `DottedVarargsMethodChoiceWalk`, failed under both libraries, 'File DottedVarargsMethodChoiceWalk.fss has 3 errors.', R-1553's case, as the record expected (o, h). S, Z2 and B added their programs to the list themselves (`suite-compiled.tsv:57`, `:168`, `:245` on the gather's tree), and M2's 107 turned lines all passed. After the landing the list holds 442 programs, 439 under the one library and 3 under the prelude (o, `suite-compiled.tsv`). **`tests/ReturnRuleTupleInstanceRefused.fss` did not join** though it passes the driver under the one library with W2's key: step 7 tries as a candidate only a program whose `.fss` changed (`explorations/coordinator/tools/suite-compiled/run.sh:48-54`), so its line is owed (W2.worker.1) (h). It ran from about 15:50:39 to 16:26:58, about 36 minutes, against run 1's 29 (o, the gate's files).

### 6. The gate and microGPT

**The gate, green at its one run** (o, the run's result `gate`; `gate/summary.txt`). On code head `6fbe7d22d1`, from 15:22:12 to 16:29:48, beside the review: `compileAll` with both caches kept (3 s), the distance stage, `testFast` (18 min 28 s), `testSystem` (4 min 58 s), `testSpecData` (59 s), the onelib copy, the 72 atomic runs, step 7 and the count stage.
- **4,488 tests in 78 suites, none failing**, against run 1's 4,474 in 78 with 3 failing in one answered program: `testFast` 3,269 (`CompilerJUTest` 2,146 to 1,688, `OneLibraryJUTest` 250 to 892, `OtherCompilerJUTest` 263 to 105, `LibraryJUTest` 86 to 69, the misc track's unit classes), 'COUNT SUMMED compiled-tracks 2745 -> 2754', no count down; `testSystem` 1,089 (272, 275, 268, 274; from 1,084); `testSpecData` 130; 72 of 72 atomic runs `PASS` (o).
- **`testFast` took 18 min 28 s against run 1's 13 min 11 s.** The onelibrary track now holds 892 tests, 'Tests run: 892, ... Time elapsed: 907.578 sec', against run 1's 250 in 496.6 s, and it starts when another track ends, so that its 907.6 s, begun about 200 s in, make the suite's time; the compiler track ran 1,688 in 664.9 s (o, `tmp/gate-batch-42b/testFast.txt`). The moves of M1 and M2 made the onelibrary track the longest (Part 3, item 6).

**microGPT under walk, against the base on the same host** (o, the commit stage's `microgptWalk`; `gate/summary.txt`). On the 2.30 GHz Xeon, family 6, model 167, booted 06:20Z, each landed program right after the base's (`/home/user/fortress-base42b` at `2350a5d511`):

    MicroGptAplQuick   7 of 7   landed secs=37 step2=3538ms load=1.88 | base secs=37 step2=3677ms load=1.23 | x1.00 secs, x0.96 step2
    MicroGptFlatQuick  7 of 7   landed secs=30 step2=3850ms load=0.92 | base secs=27 step2=3447ms load=0.17 | x1.11 secs, x1.12 step2
    MicroGptQuick      7 of 7   landed secs=24 step2=3202ms load=2.16 | base secs=23 step2=3736ms load=1.98 | x1.04 secs, x0.86 step2
    all 3: secs=91 passed=3 of 3 | under P-30's two minutes | base: secs=87 passed=3 of 3, wall 178 s

No FAIL and no SLOWER. Each ratio is one pair taken in one run on one host, with no repeat (o). The flat program's ×1.11 is the only ratio above 1.05; its base ran at load 0.17 and the landed program at 0.92; W2 is the run's one change at walk's choice of a declaration, which also leaves out of walk's dispatch cache a choice where a tuple's numerals reach a pair parameter (`OverloadedFunction.java:3038`); whether the flat program makes such a call is not read. This review reads no slowdown into one pair; run 3's pair on one host shows whether it holds (i).

**microGPT compiled** (o, `microgptCompiled`): 57, 46 and 50 s, 154 s, 7 of 7 each, `link=0`, step 2 at 94, 76 and 59 ms, the JIT's warm-up, on the gate's onelib jars; run 1's lines were on the 2.10 GHz host, so 'host differs: no ratio', and the compiled check has no same-host base run (c).

### 7. Decision sites that the rungs added where code elsewhere already decides

The check of `coordinator/references/batch.md`, "The landing", step 3, over the five kinds (a value's representation or a boxing; a mangled name or a naming-table entry; a dispatch arm; a rewrite that the class loader makes; the code that a `builtinPrimitive` binding is compiled to). Read from each skeptic's "The drift check", every one of which now searched `ProjectFortress/src` for what its sites decide (run 1's process finding 2, adopted), and then in the landed code (h, c). **One is added and not routed; one is added and routed; Z2 removed two.**

1. **W2: `OverloadedFunction.atCall` expands a varargs declaration for a comparison of two declarations** (a dispatch arm: the declaration a call runs). `atCall` (`interpreter/evaluator/values/OverloadedFunction.java:3547-3556`) builds a declaration's domain at a call of n arguments, a varargs parameter repeated to n, one tuple parameter as its elements, for `moreSpecificDeclaration` (`:3531-3532`); the comparison with coercion, `coercedMoreSpecific`, reads positions by its own idiom, `Useful.clampedGet(c, j).deRest()` in `Coercions.moreSpecific` (`interpreter/evaluator/values/Coercions.java:438-447`), and the load check expands two varargs declarations in its own terms (`OverloadComparisonResult`, `OverloadedFunction.java:344-425`) (c). At the base the choice had no expansion: it read declared domains by `FTypeTuple.moreSpecificThan` (W2's revival change) (h). W2's decision 9 kept `Coercions.moreSpecific` as it was, since rewriting it over `atCall`'s lists "changes the coercion comparison beyond the section's need"; its skeptic named the two forms and left them; the gather routed W2's other drift items and not this one (h, W2's `REPORT.md:136`, `SKEPTIC.md`, "The drift check"; `PLAN.md:88`). **Move:** one reading of a declaration's domain at a call, `atCall`'s, which the comparison with coercion reads too, or the section that makes the move says why the two must differ; walk only, shown by `testSystem` and W2's three tests.
2. **W2: `OverloadedFunction.plainDottedMethod` decides which methods a call reads with their receivers** (a dispatch arm), where the load check decides the same split by `selfParameterIndex` in `Constructor` (`interpreter/evaluator/values/Constructor.java:399-403`) and by its own generic tests in `methodPairValid` (`OverloadedFunction.java:1349-1362`), and reads the receiver by `getDefiner()` at `:1361-1362`, `:1406-1407`, `:1413`, `:1847-1848`, `:1854` (c). **Routed** by the gather to walk's line, "the load check's own reads of a dotted method's receiver and its plain/generic split ... made calls of `withReceiver` and `plainDottedMethod`" (W2.worker.3, W2.skeptic.3; `PLAN.md:88`) (h).

**Moved by Z2, run 1's sites 1 and 2:** the fit of a size to its kind is `Naming.sizeOutOfKind` alone, and the postfix spelling is read by `Naming.readPostfix` alone (c). Z2's skeptic found a third place for one fit, a size read as a value fitting `ZZ32`, decided by `bi.bitLength() <= 31` in the class loader (`runtimeSystem/MethodInstantiater.java:226` on the merged tree) and `b.bitLength() > 31` in `compiler/runtimeValues/FZZ32.java:36`, older than the batch, routed to the code generator's line (Z2.skeptic.3) (h). **Run 1's sites 3 and 4** (the lifted coercion's prefix; the springboard's name and descriptor) are placed with K2 in run 3 (`CLIMB-BATCH-42.md`, section 5), since K1 held `NamingCzar.java` and `CodeGen.java` alone in run 2 (h).

**Checked and not added** (h, c): K1's `Flatten` is the one place for the spread and its 102 roles replace flags at lines that already chose a form; `CodeGen.pushTupleElements` (`CodeGen.java:1068`) makes two emitters one; the three one-value lines that keep PARAMETERS give their old answers and are routed (K1.worker.1, K1.worker.2, K1.skeptic.3); the sites that still decide a lone tuple parameter's spread by their own tests are older than K1 and routed (K1.skeptic.1). Q's `ambiguousInstances` picks no instance and refuses; its skeptic found no second place. S widened one overload set and added no place. B's 25 bindings go through the existing rewriter, and saturation is decided by the helpers alone. M1 and M2 add none. Outside the five kinds: G's `exprProvidedMembers` decides what a type provides at name binding, which `STypesUtil.providedAndOverridden` (`:1926`), `STypesUtil.allMethodsNotReplaced` (`:2021`) and walk's `Constructor.checkOverrides` (`Constructor.java:755-775`) decide for the overloading check, the code generator's forwarders and walk, each with types that name binding lacks; routed as one reading with R-1557 (G.worker.2, G.skeptic.2).

### 8. Misses, the briefing, re-measuring, and the rungs' size

**Misses** are listed by kind in Part 1: 8 kinds found inside the batch (1707 to 1714) and 7 by this review (1715 to 1721).

**The expected-failure rule, rung by rung** (`ef42b.py`, the first call that echoes an expected failure and the first edit of a file of `ProjectFortress/src`, `Library` or the prelude; times UTC) (o).
- B: 06:42:48, 'Expected failure: the harness reports SaturatingOperatorsWalk red (FAILURES!!! Tests run: 1, Failures: 1), walk refusing the program before its run because the one library declares no saturating opera...'; the first edit at 07:02:39.
- G: 07:43:16, '... each of the three tests red, ' Missing expected refusal at load', and ends FAILURES!!! with Tests run: 3, Failures: 3 ...'; the first edit at 07:45:44.
- Q: 09:29:44, '... the harness reports XXXOverloadedFnValueGenericArrow red, 'Saw wrong failure', since the checker compiles every call of the program (0 errors) ...'; the first edit at 09:33:25.
- W2: 10:01:05, '... NumeralMostSpecificWalk red (FAILURES!!!, Tests run: 1, Failures: 1): walk runs onePair(a: Any, b: Any) at onePair(1, 2) ...'; the first edit at 10:05:52.
- S, with no test first: its promoted expected failure echoed red at 08:54:09, the rename at 08:54:31. K1's and Z2's guards pass on the base by design; M1 and M2 changed no code.
- **Four of four rungs that wrote a test first held it at the first edit,** the nineteenth batch of the rule. The script's test-first prompts, as P-102 reads, landed at 06:29:46, before the launch (`b052d72a28`); no skeptic counted K1's or Z2's guard, green on both sides, as a defect (h).

**The briefing's use.** **20 of 20 briefed launches read their briefing (the nine rungs, the nine skeptics and the two judges); none in its first call; the earliest at call 4** (o, `brief42.py`, `brief42c.py`, by the first key of each brief's `facts-extract.sh` block): skeptic Z2 at call 4, 14 s; skeptic B at 4, 33 s; judge G at 4, 9 s; judges B and skeptics S and W2 at 5; the latest rung Z2 at call 23, 42 s, and rungs K1 and B at 20. **Its cost: about 0.48M by the tool's own counts, a sibling's count for the five that wrote their parts to files, 5.3 % of the run's writes** (o, i), against 5.4 % in run 1.

**Re-measuring** (o, h).
- No stage ran a build, a suite or a measurement again on a code state that another stage ran: the gate's `compileAll` kept both caches after the gather's build (3 s); the commit stage's compiled check used the gate's onelib jars; the review read the gate's log for the library track's 69, and ran no suite.
- Each skeptic that fixed code ran its whole suites once, after its last code fix: Q (`ant testQuick`, 17 min 59 s, then `ant testOneLibrary`, 8 min 33 s), B (`testQuick` 11 min 16 s, `testOneLibrary`, `testSystem`, the demos), W2 (`testSystem` 9 min 59 s, the demos), and G, on `166d493167`, a code state that the judge reverted, so its three suites describe no landed state (h, the results' `suiteRun`). Run 1's process finding 4 did not recur.
- K1's byte oracle ran twice, by its worker and its skeptic, as the record asked; the checker rungs' skeptics ran the count stage on base and head, the rule's exception.
- **Builds per worker** (`batch-measures.py`): rung K1 5, rung G 3, rungs Q, W2 and Z2 2 each, rungs B, S, M1 and M2 none; skeptic B 2, skeptics G, Q and W2 1 each; the gather 1; the gate 1 (o).
- **One call refused** (`events.py`): rung Q's removal at 09:27:10, by the built-in safety check. No foreground call ran past 250 s; no agent received text from outside its brief (o).

**The rungs' size, worker with skeptic and judge, per row closed** (o, the transcripts' writes and times):

| Rung | Written | Agent-minutes | Rows closed | Per row | The record's price |
|---|---|---|---|---|---|
| K1 | 1.03M (532K, 498K) | 120.5 | 0 | | 1.20M |
| Q | 0.70M (377K, 321K) | 95.9 | 1 | 698K | 0.70M |
| G | 1.24M (704K, 352K, judge 180K) | 159.3 | 1 | 1,236K | 0.75M |
| S | 0.67M (350K, 322K) | 80.9 | 1 | 672K | 0.55M |
| B | 1.11M (468K, 427K, judge 214K) | 137.3 | 2 | 555K | 0.85M |
| W2 | 0.81M (461K, 344K) | 128.3 | 3 | 268K | 0.75M |
| Z2 | 0.72M (405K, 312K) | 111.5 | 0 | | 0.60M |
| M1 | 0.62M (327K, 298K) | 53.1 | 0 | | 0.65M |
| M2 | 0.72M (395K, 326K) | 61.5 | 0 | | 0.70M |

- **The nine: 7.61M against the record's 6.75M; the workers wrote 4.02M, the skeptics 3.20M, 298K to 498K each, 355K on average, and the two judges 0.39M** (o, `batch-measures.py`; h). Three rungs came under or at their price (K1, Q, M1); G (+0.49M: its judge, and a first code state undone, i), B (+0.26M, its judge), S and Z2 (+0.12M each), W2 and M2 over. Without the judges, which the record priced in its reserve, the rungs wrote 7.22M.
- **The rung stage's clock:** 7 h 58 min 51 s (06:35:38 to 14:34:29), the workers launched K1, B, G, M1, M2, S, Q, W2, Z2 two at a time, then the skeptics, then the judges; the lanes held 469.7 and 478.6 agent-minutes against the record's longer lane of 980 table minutes: 0.49; all 948.3 against 1,870: 0.51; below run 1's 0.57 and the record's band of 0.52 to 0.58 (o, h).

### 9. The cost in three spans

Each span is `spend.py` from its start less `spend.py` from its end, over the same folders: the project's folder (`-home-user-fortress`, where the headless writers and the Fable reads write), the session's `subagents/` folder, its three workflow folders whose transcripts changed after the first span's start (`wf_01a86230-e03`, run 1; `wf_980b0de1-9ba`, run 1's record-landing; `wf_e708c9eb-11a`, this run), and `-home-user-fortress-landing-42`; every transcript that changed after the first span's start is in one of them (o, `find -newermt`). A transcript counts in the span where it last changed. `spend.py` leaves out the coordinator's own transcript, counted apart by message time (`coord42b.py`); this review's transcript (`agent-a2e2cbbec730972f2`) last changes after every span's end and cancels in each difference. Printed totals, one call after another: 'TOTAL files=84 written=21.66M' from 23:37:58 on 2026-12-18, 'files=51 written=15.35M' from 02:37:24, 'files=45 written=13.54M' from 06:35:35.568, 'files=2 written=0.58M' from 16:37:26 (o).

- **Span 1, run 1's landing work, from its commit stage's last commit `a2c2e06c74` (23:37:58 on 18 December) to the end of its record-landing workflow (`083f4d17c3`, 02:37:24): 6.31M** (o; 6.15M by message time). By transcript (o, `spans42b.py`):
  - **Run 1's post-batch review, 642K** (to 00:15:20).
  - **Run 1's record-landing workflow `wf_980b0de1-9ba`, 4,174K over 26 agents** (sort 507K, page 451K, check 417K, admission 347K, the two judges 304K and 177K, cold reads 150K and 74K, preserve 149K, quiz author 144K, quiz readers 127K and 138K, quiz grades 54K and 68K, skill cold read 135K, reread 123K, revival publish 103K, the other nine 707K), **and its headless writers 1,098K** (two streams in `-home-user-fortress-landing-42`, 423K and 398K; the skill writer's two in the project's folder, 70K and 208K).
  - **The coordinator's worker:** the draft of the script's test-first prompts, 227K; and run 1's commit agent's tail, 167K, already in run 1's 9.81M.
  - So run 1's landing cost 5.27M in its record-landing with its writers, 5.91M with its review, against climb batch 41's 6.10M (run 1's review, section 9) and the record's "about 6.5M" a landing (h, o); the coordinator's estimate in the check-in file, "about 2.2M to 2.5M tokens written, 1.5 to 2 h", was under half of it, and the workflow ran 2 h 22 min (00:15 to 02:37) (h, o). The coordinator wrote 0.30M over 62 messages in the span (o).
- **Span 2, the preparation of run 2, from 02:37:24 to the launch at 06:35:35.568: 1.80M by the rule, 1.80M by message time** (o): run 2's amendment 699K (02:39 to 03:14); its Fable read 445K, on Fable 5.1 (03:15 to 03:37); the skill's onelibrary rule with its writer 52K, its cold read 64K and the page of `fortress-repo` changes 290K; the test-first script patches 255K (03:38 to 03:50). Against the record's "about 1.0M to 1.2M on Opus" for an amendment and "about 0.3M to 0.4M" for its Fable read: 0.70M and 0.45M. The coordinator wrote 0.16M over 92 messages (o).
- **Span 3, the run, from the launch at 06:35:35.568 to the commit stage's last commit `09528d13be` at 16:37:26: 12.96M by the rule, 13.11M by message time** (o):
  - **The run's agents that ended in the span, 8.91M over 24 transcripts;** with its commit agent, 147K, last changed at 16:38:39, **the run 9.06M** (`batch-measures.py`: 'wf_e708c9eb-11a: 25 agents, 9.06M written'); no launch lost.
  - **The coordinator's workers, 4.05M over 19 transcripts, all from 06:08 to 11:56,** none touching the run: the readable-draft rule's cold read, writer and page (343K); the curator's questions of 09:3x, the docs finder on Haiku, the test-first archaeology on Sonnet, the workflow explained and the map of the test rules (1,007K); the source trace on Sonnet and the map of the processes (456K); the self-forking research, `turn-spend.py` and a pilot fork (681K); the self-check readers on Sonnet and Haiku and their judge (810K); the skill writer on the day's points with its cold read, the self-check's finds applied and the page of skill drafts (749K) (o, i for the groups).
  - The coordinator wrote 0.80M over 255 messages (o).

So run 1's landing work cost 6.31M in its span by the rule (5.91M its review and record-landing with the writers, 0.39M the draft worker and the commit agent's tail), the preparation 1.80M over four hours, and the run 12.96M, 8.91M of it the run's agents and 4.05M the coordinator's workers beside it; 9.06M the run with its commit agent. **No coordinator message in the three spans wrote more than 50K** (the largest 49.6K at 11:33:54, after the compaction of 11:2x), so run 1's process finding 5 did not recur (o, `coord42b.py`).

**By role, the whole run** (writes, then share; `batch-measures.py`) (o): rung workers (9) 4.02M, 44.3 %; skeptics (9) 3.20M, 35.3 %; judges on a rung (2) 393K, 4.3 %; gather 599K, 6.6 %; review 491K, 5.4 %; gate 148K, 1.6 %; commit 147K, 1.6 %; disk 69K, 0.8 %. First calls 1.32M, 14.6 %, 8 cold. No cache refill. Every agent on Opus 5.5 (o, the meta files' model fields).

**Against the record:** "about 8.15 million tokens, 9.45 with the reserve; the range 7.0 to 10.5. About 10 hours 45 minutes to 11 hours 45 minutes, 13 with the reserve" (`CLIMB-BATCH-42.md`, "Cost and time") (h). **9.06M: 11 % over the estimate, under the estimate with the reserve and inside the range; of the 1.3M reserve, 0.39M spent (the two rulings). 10 h 3 min (06:35:35 to the commit agent's last record, 16:38:39), 42 minutes under the estimate's low end** (o, h). By part (o): the rungs 7.61M against 6.75M (section 8); the fixed roles 1.45M against about 1.4M; the fixed roles' clock 2 h 4 min 10 s from the gather's start (14:34:29) against "about 2 h 15 min after".

### 10. Events

**The VM restarted at 06:20:08** (`uptime -s`), in an idle gap of the coordinator's conversation (06:09:06 to 06:24:31), 15 minutes before the launch (o). The coordinator's launch message of 06:32:37 said the run "runs through the platform's stop at about 13:00 UTC", counted from the process start of 00:02:51, and armed a check-in at 13:06 for it; no stop came; the 13:06 check-in read the process start of 06:20:09 and put the next stop at about 19:18 UTC (o, the coordinator's transcript; the check-in file). The run had no stop and no resume; each of its 25 agents was launched once (o, the journal). No commit was lost (o, `git log`). Part 1, process finding 1.

**The test-first change and the launch.** The curator's "Apply the whole change now and launch run 2" came at 06:29:06; the script's test-first prompts landed at 06:29:46 (`b052d72a28`), the splice at 06:30:23 (`2350a5d511`), and the launch from the check-in of 06:35 (o). The launch message sent the curator the seven principle candidates with item 694 named, as the record's step 2 asked (o).

**The main tree during the run.** 36 commits from 07:32:48 to 11:56:44, all before the gather's start, none after it but the run's 13 (o, `git rev-list --first-parent`). `fortress-repo` took no commit during the run. The coordinator skill took two (`399a56f11f` at 11:18:48, `4e796e4987` at 11:44:42), which no run agent loads as its skill (five grep it for citations); P-197 lost two sentences at 07:32:48 (`aa8922841b`), which no rung of run 2 cites; the batch record took two (`c4556b42b3` at 10:49:40, `6f56e184a0` at 11:42:48), in "The go", the review list, "Before run 2's launch" and section 8, which no run agent reads (o). Run 1's process finding 3 did not recur.

**Leftovers** (o, `git worktree list`; the commit stage's `cleanedUp`): none of the nine rung worktrees, each removed without `--force`; `/home/user/fortress-base42b` at `2350a5d511`; `/home/user/fortress-base42c` at `09528d13be`, built after the landing (its log 'walk rc=0', 'EXIT=0'); the probe trees `/home/user/fortress-sizeprobe` and `/home/user/fortress-wordprobe`; `/home/user/fortress-transcripts-blinded`; 242 remote `wip/` branches.

## Part 1. The findings, sorted by what each needs

No departure from a decision of the curator's landed. Every rung built its fork's default within the decisions it names (X4, X6, X7, X9, X10, X15, X19, X20, X27, X28), but G's third shape, which the worker left unbuilt where the library's own declarations meet it, as fork X3 asks, and whose reading is now the curator's fork (sections 1 and 3). The other departures from the record's text are each reported: S's proof not reached (`ComparisonTest1` linked, not run), M2's R-343 held in place and R-1482 left without an expected failure.

### Findings that would change a decision of the curator's

**None.** No finding of this run bears new evidence on a decision on record. G's fork concerns the section's default, the planner's reading, not a decision of the curator's (`POSITIONS.md` holds none on a getter beside an inherited method) (c).

### The curator's to word or to answer, with no decision changed

1. **G's fork (R-1513, `CONTESTED`; `PLAN.md:461`)**: whether an own member that redeclares an inherited member of the other kind at its parameter type, as an object's own `x()` beside an inherited getter `x`, breaks "Getter names may not overlap ordinary method names" (`Specification/basic/traits.tex:555`); default the tree as landed, (a) with (a1), which keeps the one library's 215 redeclarations of `Object`'s getters as methods, where the section's default was (b), which refuses them and the team's `Compiled17ddd` series (h, c).
2. **S's ask (R-363; `PLAN.md:462`)**: the four `asDebugString` asserts of the team's `ComparisonTest1`; default the test linked and unrun. With it, for his sight: the team's test that ran and passed under the prelude at the base now runs on neither library until R-1559, a settled fix, and this answer (section 5) (o, h).
3. **Four sentences of POSITIONS are no longer true** (section 3, (B)) (c): P-188's last, "the team's test `library_tests/ComparisonTest1.fss` then runs on the one library as written"; P-189's on `ComparisonTest1`; P-73's "The saturating operators are not in the interpreter's library; they come in a step of their own (R-797), ..." (`POSITIONS.md:101`); P-38's "So the prelude's swapped spellings of them (R-348) take the specification's meaning, ..." (`POSITIONS.md:41`). S's and B's records give the true words (RECORD.md, "Left for the coordinator"); each a ground, in the past or cut, at the record-landing, the decision unchanged.
4. **Item 694 meets run 3's launch**: no default on record; run 2's launch message sent the candidates; the item's "Needed by" names run 2's launch, which has passed (`review-queue.md:524`) (o).

### Corrections owed in the record, at the record-landing

5. **The review queue's head is stale again** (o, `review-queue.md:5-40`): the group "Before the amendment of climb batch 42's run 2" holds items 685, 690 and 689, and the group "... and at the latest before the prelude's deletion rung" items 663 to 669 and 319, whose own "Needed by" lines say run 3's amendment since `c97a88c2bd`; "Before the launch of climb batch 42's run 2" holds item 694 (finding 4); the count "68 open items" follows. Run 1's finding 5, recurring.
6. **PLAN's line for run 2 names eight rungs, without Z2** (`PLAN.md:129`, "K1, Q, G, S, B, W2, M1 and M2"); its landed form in `PLAN-history.md` names nine (o).
7. **The PLAN lines that name a closed row**: the eleven of RECORD.md, "PLAN.md and review-queue.md lines that name a closed row"; no queue line (h).
8. **Step 7's list owes `tests/ReturnRuleTupleInstanceRefused.fss<TAB>one`** (section 5; W2.worker.1): a line of the coordinator's, which passes the driver under the one library (W2's `REPORT.md`, section 3) (h).
9. **POSITIONS, FACTS:** F-53 and F-240 are written; the rungs' entries are in; the four sentences of finding 3.

### For the coordinator's practice, the manual and the script

Numbered for the coordinator, who improves the batch script and the practice from them between batches.

1. **The launch's stop forecast was stale** (section 10). The VM restarted 15 minutes before the launch; the record's step 13 had read the process start at the Fable read (03:37), and the launch turn did not read it again; the launch message told the curator of a stop at 13:00 that could not come (o, h). It cost nothing this time: the run ended at 16:38, before the real stop of about 19:18. Proposed (mine): the launch turn reads `uptime -s` and the `claude` process's start, and the launch message and the check-ins take the stop from them.
2. **A section stated a reading as settled that the library then overturned** (section 1, G). G's section called the own-redeclaration shape invalid and planned R-1513's close; the worker's first code state refused 215 declarations of the one library, the team's `Compiled17ddd` series and 9 walk tests. The section named such a refusal as a reserved point, but gave no default for it. Cost: G 1.24M against 0.75M, a judge 0.18M, and a skeptic's three suites on a fix that was reverted (o, h). Proposed: where a section widens a refusal, it gives the default for the case where the widened reading refuses a declaration of either library, a fork stated as one, not "The program is invalid, and both paths must refuse it".
3. **A section's "Not" overrode the skill's rule** (B.judge.1). B's section put `nativeHelpers/` under "Not" with a reason for a missing helper; the worker left a defect of its own operators unfixed (NEW-B-1), and its skeptic's fixes were contested; the judge upheld them by P-38 (0.21M) (h). `fortress-repo`'s `compiler.md:37` already says "If a helper of `nativeHelpers/` that the one library binds is wrong, fix the helper's Java" (c). Proposed: a section's "Not" list excludes no file that a rule of the skill asks a worker to edit; run 3's rung I, which binds helpers, says so (the list for run 3, item 7).
4. **The gather's re-map of moved lines reads only shared files** (section 1; the review's fix). Z2 cited a file of K1's, `MethodInstantiater.java:241`, which K1's deletions moved to `:226` on the merged tree; the review caught it (h). Proposed: the gather's re-map reads every file that any rung edited against each record line a later rung's report cites (`climb-batch-workflow.md`, "Gather").
5. **Step 7 tries no program whose `.test` alone changed** (section 5; W2's rule). `ReturnRuleTupleInstanceRefused` passes under the one library with W2's key and stays off the list (h). Proposed: `suite-compiled/run.sh` tries a program whose `.test` changed since the base, or the gather adds the line where a rung's report shows the program passing the driver.
6. **`ledger.py landing-check`'s `xxx-gone` matches a deleted `XXX` test by its file name wherever a file of its stem remains** (gather.1; `explorations/coordinator/tools/ledger.py:1332-1355`): it reported R-661 after M2 moved its test, and the gather cleared it by a rewrite (h). Proposed: compare whole paths.
7. **The move's clause 5 was checked by each mover's own script, and M2's missed every citation written from `ProjectFortress/`** (M2.skeptic.4, `50af132a61`; M1.worker.1, M1.skeptic.1 and M1.skeptic.2 on live texts and lists headed by a path) (h). Proposed: the record gives clause 5's check as one command that the next move rung runs.
8. **The record-landing's estimate was under half its cost** (section 9): 2.2M to 2.5M estimated, 5.27M with its writers, 2 h 22 min (o, h). Proposed: price a record-landing at about 5.3M with its writers and 2.5 h, by runs 41's and 42's.
9. **The moves made the onelibrary track the suite's longest** (section 6): 892 tests in 907.6 s, `testFast` 18 min 28 s against 13 min 11 s, step 7 about 36 minutes against 29, the gate 67.6 minutes (o). A checker rung's `ant testOneLibrary`, the skill's rule since `68a92f5fa4`, now runs about 15 minutes, where Q's skeptic's took 8 min 33 s on its tree before the moves (i, from the track's time). Proposed: price run 3's checker rungs and its gate by these times; the skill's times are Part 3, item 6.
10. **Fixed defects still grow FACTS:** +28,970 characters and nine entries while 8 rows closed, four entries for rungs that close no row (section 4), the eleventh run. Climb batch 40's process finding 4, 41's finding 7 and run 1's finding 8, not adopted.
11. **The script still cites the removed P-114** (run 1's process finding 9, not adopted): `climb-batch-workflow.js:1397`, `:1784` and `:2233` cite POSITIONS' "A tests-only repair does not rerun the gate." (o). Proposed as before: repoint them to `coordinator/references/batch.md`, "Reserved points and repairs", and `fortress-repo`'s `gate.md`.
12. **Of run 1's process findings:** 1 adopted, the skill's onelibrary rule (`68a92f5fa4`, `158614116f`), Q's, G's and Z2's workers ran `ant testOneLibrary`, and no program of the 892 failed at the gate; 2 adopted, every skeptic's drift check searched the tree, which found W2's two sites and Z2's third place; 3 not recurring (section 10); 4 not recurring (section 8); 5 not recurring (section 9); 6 adopted, every row with a PLAN line, the landing check clean; 7 not arising, no finished patch in run 2; 8 not adopted (finding 10); 9 not adopted (finding 11); 10 not recurring, the commit stage removed all nine worktrees, the demo driver unchanged (`compile-ladder/rung-team-demos/REPORT.md:120`); 11 adopted, run 2 priced by run 1's actuals, 9.06M against 8.15M.

### Misses, by kind

Numbered on from `batch-42-review.md`'s 1706.

Found inside the batch:
- **Defects of the change, found by their skeptics:** 1707, five in four rungs: Q's words where only the attempt with coercion finds the instances (`1c847e4aef`); B's two operators wrong at the bounds through two team helpers (`6fb22a0234`, `b48d2d0c1d`, contested and upheld); W2's tuple branch converting a non-numeral (`a72e2d6a8d`); M2's two moved tests whose citations clause 5 keeps (`50af132a61`).
- **A skeptic's fix contested and reverted:** 1708, G's reading of a redeclaration along every line (`166d493167`), against the letter of "inherits" as F-372 reads it and the overloading check's premise.
- **A section's default overturned by the library's own declarations:** 1709, G's third shape, 215 declarations of the one library (R-1513, the curator's fork).
- **A worker held back from a defect of its own operators by its section's "Not":** 1710, B's NEW-B-1 (B.judge.1).
- **Defects of the tree found and filed:** 1711, R-1556 to R-1564, nine, three by the skeptics.
- **The record's words short or wrong, caught by rungs, the gather and the review:** 1712, B's walk test "with its .test" (B.worker.4), B's Overlaps missing `suite-compiled.tsv` (B.skeptic.5), clause 5 over live texts and headed lists (M1.worker.1, M1.skeptic.1, M1.skeptic.2), P-188's and P-189's "runs as written" (S.worker.4), `lists42.py:196`'s anchor on a deleted declaration (K1.skeptic.5), the oracle's base side (K1.skeptic.4), the landing check's `xxx-gone` (gather.1), the gather's re-map of cross-rung citations and F-566's library count (the review).
- **A program that passes off step 7's list since only its `.test` changed:** 1713, `ReturnRuleTupleInstanceRefused` (W2.worker.1).
- **Refused calls:** 1714, one, rung Q's removal (the built-in safety check).

Found by this review:
- 1715, a decision site added where code elsewhere decides and not routed, W2's `atCall` beside `Coercions.moreSpecific` (section 7);
- 1716, the review queue's head stale for thirteen items (finding 5), run 1's 1702 recurring;
- 1717, PLAN's line for run 2 without Z2 (finding 6);
- 1718, the team's `ComparisonTest1`, passing at the base, now run on neither library (finding 2; section 5);
- 1719, the launch's stop forecast stale after a VM restart (process finding 1);
- 1720, skill sentences that the rungs' records missed: `tests-running.md:14`, `:16`, made false by the moves, and `interpreter.md:22-25`, `:60`, short of W2's rule (Part 3);
- 1721, the record-landing's estimate under half its cost (process finding 8).

**Against the earlier notes.** Eight kinds of miss inside the batch, against nine in run 1. No departure from a decision of the curator's landed; no finding changes one.

## Part 2. Did the practice hold

### The practice's measures, the last five runs

(B40 run 1; B40 run 2; B41; B42 run 1; B42 run 2.) The figures before B42 run 2 are `reviews/batch-42-review.md`'s, Part 2 (h); B42 run 2's are this review's (o).
- Written: 6.24M; 8.42M; 7.02M; 9.81M; 9.06M (nine rungs).
- The tier: Opus each time; rulings: one on Opus; two on Opus; none; two on Opus (D's, the gate's); two on Opus (B's, G's).
- Launches lost: 2 by one VM restart, 0.47M; 1 by a VM restart, 0.30M, and 1 by a process stop, 0.15M; 2 by one VM restart, 0.84M; 2 by the platform's process stop, 0.51M; none.
- Per landed rung: 1.56M; 1.40M; 1.17M; 0.89M; 1.01M.
- Rows closed against rows opened: 18 against 13; 40 against 23; 17 against 13; 23 against 20; 8 against 9.
- Written per row closed: 0.35M; 0.21M; 0.41M; 0.43M; 1.13M, four of the nine rungs closing no row by design.
- First calls: 0.86M, 8 cold; 1.43M, 12 cold; 1.02M, 8 cold; 1.66M, 11 cold; 1.32M, 8 cold.
- Cache refills: 0 each time. Rulings on a rung: 1, 0.20M; 1, 0.20M; 0; 1, 0.19M; 2, 0.39M. Rulings and repairs on the merged tree: 0; 0.81M with the second gate; 0; 0.45M, no second gate; 0.
- Skeptic fix commits (defects of the change): 15 (3); 24 (8); 11 (1); 33 (8); 21 (5).
- Distance: 0 each time.
- Count stage at the gate: 76 s on a 2.30 GHz placement; about 113 s on a 2.10 GHz one, alone; 80 s on 2.30 GHz, alone; 89 s on 2.10 GHz, alone; about 106 s on 2.30 GHz (model 167), alone after step 7, load 2.07 at its start.
- Distance stage at the gate: 129 s; 173 s, alone; 165 s, beside `testFast`'s first minutes; 172 s, beside them; 187 s, beside them.
- Skill's load: 13.7 %; 12.7 %; 15.8 %; 16.3 %; 3,145K characters read over 25 launches, about 1.31M tokens at 2.41 characters a token, 14.4 % (`skill.py`); `revival-changes.md` read whole by 22 of 25 launches.
- Briefing: 2.4 %; 3.2 %; about 3.3 %; about 5.4 % for 23 of 23 launches; about 5.3 % for 20 of 20.
- The statement of the expected failure before the rung's first edit: 4 of 4; 5 of 5; 6 of 6; 7 of 7; 4 of 4.
- microGPT's walk check: 7 of 7 each time; B40 run 2 123 s on a 2.10 GHz host; B41 89 s on a 2.30 GHz host; B42 run 1 75 s on a 2.10 GHz host, the base 80 s beside it; B42 run 2 91 s on a 2.30 GHz host, the base 87 s beside it. Compiled, from B41 on: 143 s; 136 s; 154 s.
- Items put on the curator's list that are no real fork: none put each time since B40 run 1.

The process findings and the misses are in Part 1.

## Part 3. The skill sentences that the landing made false, for the skill writer

Read on `main` at `09528d13be`; the batch changed no file under `.claude/` (o). The rungs' proposed words are in `climb-batch-42b/RECORD.md`, "The skill's sentences that the rungs' records name, for the skill writer", and the revival changes in its "Revival changes, for the skill writer"; the writer keeps the skill's form.

**Made false by the landing** (c, grep on `main`):
1. `fortress-repo/references/compiler.md:51`, the last bullet of what the prelude lacks: "Its `BOXPLUS`, `BOXMINUS`, `BOXDOT` and `BOXCROSS` wrap. Its `DOTPLUS`, `DOTMINUS` and `DOTCROSS` saturate, where the one library's `DOTPLUS`, `DOTMINUS` and `DOTTIMES` wrap. It declares no `DOTTIMES` (ledger R-348)." Since B the prelude's box spellings saturate and its dot spellings wrap, with `BOXTIMES` and `DOTTIMES` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:586-598`, `:671-683`, `:765-777`, `:831-843`); R-348 is fixed.
2. `compiler.md:37`: "The case on record is the saturating and wrapping operators, whose spellings the prelude swaps (ledger R-348, P-73). The last item of the list below gives them." The case is done; the paragraph's rule stands.
3. `references/tests-writing.md:123`: "Example: `compiler_tests/XXXBoxDotSpellingsRungW.test` and `BoxDotSpellingsRungWLink.test`." The `XXX` file is gone, promoted to `BoxDotSpellingsRungW.test` (B). A pair of the same form now stands in `compiler_tests/ImportedTupleVariableCompiledLink.test` and `XXXImportedTupleVariableCompiled.test` (R-1556), with `run_out_does_not_contain=REACHED` (c).
4. `references/tests-running.md:14`, "`ant testFast` runs its tests in five tracks, four at once, in about 11 minutes:", and `:16`, "compiler: ... It is the longest track, so it sets the total time." Since M1 and M2 the onelibrary track is the longest, 892 tests in 907.6 s, begun when another track ended, and `testFast` took 18 min 28 s at this gate (section 6) (o).
5. `references/sources.md:1422`, "Tests: `compiler_tests/SelfTypeArmRun`, `SelfTypeFromClosureRun`, ...": `SelfTypeFromClosureRun` stands in `one_library_tests/` since M1 (M1's skeptic's item). `sources.md:168` names `compiler_tests/XXXBoxDotSpellingsRungW.*` in a dated record of a check of 2026-10-08; the file is gone, and whether a dated record keeps its name is the writer's call.

**Short of the landed rule, named by the rungs' records or found here** (c):
6. `tests-writing.md:58`, the bullet on `one_library_tests/`: it also holds the team's compiled tests moved there (F-565, F-566), and in-place expected failures of programs of other folders named by a relative path, which compile and link there but cannot run (R-1560) (M1, M2).
7. `references/interpreter.md:22-25`, "Walk chooses among overloads in two ways": since W2 each declaration's domain at the call is read with a varargs parameter expanded to the call's arguments, one tuple parameter as its elements, and two dotted methods without static parameters of their own with their receivers (F-564). W2's record's grep (`'reads no receiver\|choice at a call'`) missed these lines.
8. `interpreter.md:60`, "Walk keeps each choice of a declaration in a dispatch cache, except a choice that asked a program's own type for its numeral coercion": the code also leaves out a choice where a tuple's numerals reach a pair parameter (`OverloadedFunction.java:3038`, W2) and, from before the batch, a coercion of a tuple that holds a numeral (`:3105`).
9. `compiler.md`, the code generator's part: tuple spreading is one function, `runtimeSystem/Flatten`, its roles `Flatten.Role`; three older kinds of site still test the syntax tree (K1's revival change, the curator's proposal of 11:51 UTC on 2026-12-14). `compiler.md:146`, "A parameter of a declared tuple type is one JVM parameter for each element (F-378).", holds.
10. `compiler.md`, "The checker's gaps", "Inference:": Q's words for an overloaded function value whose arrows give more than one instance (RECORD.md, "Rung Q"); and W2's rule for a `.test` key that names the checker's words, `\\s+` between them where the message breaks its line (RECORD.md, "Rung W2").

**False before the run, and further from true after it** (o, c): `references/gate.md:3`, "in about 30 minutes" (this gate 67.6 minutes, run 1's 55); `gate.md:74`, step 7 "takes about 8 minutes" (about 36 minutes, run 1's 29); `gate.md:72`, "each program of `ProjectFortress/tests/` that changed since the base": the tool tries a program only where its `.fss` changed (`suite-compiled/run.sh:48-54`; process finding 5).

**New rules, for the coordinator's judgement, not the writer's:** K1.skeptic.4, a byte oracle's base side is the base build's own tree, or 31 jars differ for reasons outside the rung; process finding 3's rule on a section's "Not" list, which belongs to the planner's practice, not `fortress-repo`.

**Sentences that hold, met by the batch** (c): `interpreter.md`, "What walk checks", says nothing of a getter beside a method (G); no sentence names where a size's fit to its kind is decided (`grep -rn 'unNATural\|NN32_MAX\|sizeOutOfRange\|refusedInstance\|foldSize' .claude/skills` prints nothing, Z2); no sentence names `SYMMETRIC_PARTIAL` (S); `library.md:27`, the wrapping operators, holds and could name the saturating ones beside them (B). In the coordinator skill and the `cloud-container` skill no sentence names what this run changed (a grep of its renamed names, closed rows and tracks).

## Part 4. Routing

The routing check of the manual's "After the landing: the coordinator's routing", step by step (`coordinator/climb-batch-workflow.md:315-330`). Each row and item below was checked against POSITIONS and INDEX first: no POSITIONS entry and no INDEX line names R-1556 to R-1564 or R-1513, and POSITIONS holds no decision on a getter beside an inherited method (o, `grep -c -w` of each; `grep -i getter`).

**Step 1, each decision named in one line:** section 3. **Step 1a, the base build of the landed tree:** `/home/user/fortress-base42c` at `09528d13be`, built after the landing, its log 'walk rc=0', 'EXIT=0' (o).

**Step 2, every open row and item filed.**

*The run's 72 items for the curator, sorted by what each needs* (o, the gather's `curatorItems`, `curatorUnrouted` empty; RECORD.md, "Items for the curator, and where each is in `PLAN.md`"):

| What it needs | Items | Home |
|---|---|---|
| A fork for the curator | G.worker.1, G.skeptic.1, G.judge.1 (R-1513) | PLAN.md, "Off the path, parked", "Climb batch 42b, listed for his review" |
| An ask for the curator | S.worker.1, S.skeptic.1 (R-363) | the same list |
| A settled fix for the batch after | K1.worker.1, K1.worker.2, K1.skeptic.3; K1.skeptic.1; K1.skeptic.2 (R-1556); Q.worker.1, Q.skeptic.1; Q.skeptic.2; G.worker.2, G.skeptic.2 (R-1557); S.worker.2, S.skeptic.4 (R-1559); S.skeptic.2 (R-1561); S.worker.3, S.skeptic.5 (R-1560); S.skeptic.3 (R-1562); W2.worker.1, W2.skeptic.1; W2.worker.2, W2.skeptic.2; W2.worker.3, W2.skeptic.3; W2.skeptic.4 (R-1558); Z2.worker.1, Z2.skeptic.1 (R-1563); Z2.worker.2, Z2.skeptic.2 (R-1564); Z2.skeptic.3; Z2.worker.3, Z2.skeptic.4; M1.worker.2, M1.skeptic.3; M1.worker.3, M1.skeptic.4; M2.worker.1, M2.skeptic.1; M2.skeptic.3; M2.worker.2, M2.skeptic.2 | PLAN.md, phase 4's lines for the checker, walk, the code generator, the library, the test edits and the specification |
| Done in the batch | B.worker.1; B.worker.2, B.skeptic.1; B.skeptic.3 | `6fbe7d22d1` |
| For the landing's skill writer | B.worker.3, B.skeptic.2 | RECORD.md, "The skill's sentences ..."; Part 3, items 1 and 2 |
| A question of form for the coordinator | K1.worker.3, K1.skeptic.6; K1.skeptic.4; K1.skeptic.5; S.worker.4, S.skeptic.6; B.worker.4, B.skeptic.4; B.skeptic.5; B.judge.1; M1.worker.1, M1.skeptic.1; M1.skeptic.2; M2.skeptic.4; gather.1 | RECORD.md, "Left for the coordinator" |
| A reserved point landed with its default, for the curator's sight | G.reserved.1, W2.reserved.1, S.reserved.1, S.reserved.2, B.reserved.1, B.reserved.2, Z2.reserved.1 | RECORD.md, "Points to report"; "For the curator" below |

So the 72 items hold 47 distinct points: one fork and one ask, 23 settled fixes, three pieces of work done, one for the skill writer, eleven questions of form and seven reserved points (i).

*The rows the run opened, each with its PLAN line* (o, `grep -n -w "R-<n>" PLAN.md`): R-1557 on the checker's line (`:87`); R-1558 and R-1564 on walk's (`:88`); R-1556, R-1562 and R-1563 on the code generator's (`:89`); R-1559 and R-1561 on the library's (`:90`), R-1559 also beside S's ask (`:462`); R-1560 on the test edits' (`:91`); R-1513 on the checker's line and in G's fork (`:87`, `:461`). Every row has its line.

*Record defaults.* X4, X6, X7, X9, X10, X15, X19, X20, X27 and X28 landed as their record wrote them, X6 by its fall-back; G's section default (b) did not land, and is the curator's fork (h).

*Queue and PLAN lines that the landing built or made stale.* RECORD.md's eleven PLAN lines (`PLAN.md:56`, `:64`, `:88`, `:90`, `:92`, `:136`, `:162`, `:163`, `:165`, `:166`, `:167`); run 2's line (`:129`, finding 6) into `PLAN-history.md` in its landed form; the queue's head (finding 5) (h, o).

**Step 3, FACTS:** the commit stage wrote F-53 and F-240 (o, `git show --stat 09528d13be`); F-240's count of about 105 s holds; the rungs' entries are in (section 4). **POSITIONS:** the four sentences of finding 3.

**Step 4, the skills:** Part 3, for the record-landing's skill writer.

**Step 5, the next run after step 4,** so that its workers read the updated skill: the list for run 3.

**Step 6:** this review.

**The manual and the script:** process findings 4, 5, 6, 7 and 11. **The record's form, for the planner:** process findings 2 and 3. **The coordinator's practice:** process findings 1, 8 and 9.

**Housekeeping:** `/home/user/fortress-base42b` once run 3 needs no comparison with run 2's base; the probe trees `/home/user/fortress-sizeprobe` and `/home/user/fortress-wordprobe` once their branches are merged or dropped (section 10).

## What I did not do

- I built nothing and ran no build, suite, stage, JVM or Fortress program. I changed no code, test, specification text or entry of the record. I wrote this file and its line of `INDEX.md`.
- I read the run's transcripts through scripts, the journal's results by key, and printed none whole. For the spans I read the transcripts' labels, times, models and writes, and grouped the coordinator's workers by their labels; the groups in section 9 are mine (i).
- These are by reading, not run: the decision site of section 7 and its move (no program observes them); that W2's uncached choice is or is not on microGPT's path; the onelibrary command's time for a checker rung (from the gate's track time).
- I did not judge each rung's code line by line beyond its rows' fixes, the skeptics', the judges' and the review's checks as the transcripts and the results show them, the team lines removed (section 2), and the members whose lines I opened.

## For the curator

Climb batch 42's second run ran from 06:35 to 16:37 UTC on 19 December; in your time that is 07:35 to 17:37. It is pushed. All nine tasks landed. Two judges ruled: one kept a skeptic's two fixes, one reverted a skeptic's fix. The full check passed at its one run. No decision you have made was reversed, and no finding of this review would change one.

The words this section uses:
- **Walk** is the interpreter. The **compiled path** checks a program with the **checker**, then writes JVM class files with the **code generator**; the **run time** runs them, and its **class loader** makes a class for each instance of a generic declaration.
- The **one library** is the interpreter's library, which the compiled path is moving onto. The **prelude** is the compiler's own small library, deleted at the switch-over.
- A **task** is one change of the run; the record calls it a rung. A **worker** does one task. A **skeptic** examines the worker's change and fixes what it finds. A **judge** rules when they disagree.
- A **row** is one known defect in the project's list of bugs.
- A **decision site** is a place in the code that decides one thing; two places that decide the same thing can drift apart.

**What landed.**
- **K1. Tuple spreading decided in one place.** Whether a tuple travels as its elements was decided in six places and chosen by true-or-false flags at about a hundred lines; now one function decides it and each line names what it computes. All 25,548 compiled classes came out byte for byte the same. This is the consolidation you asked for before the representation work.
- **B. The saturating operators ⊞, ⊟, ⊡ and ⊠** (your P-73) in the one library, and the prelude's swapped spellings fixed (your P-38), so each test means the same under either library. Two of the team's Java helpers that these operators use gave wrong answers at the extremes; they are fixed.
- **S. The comparisons' meet renamed `SQCAP` everywhere** (your P-189).
- **Q, G, W2.** The checker refuses a generic call that an overloaded function could fit two ways; both paths refuse a getter beside a method of the same name inherited from another trait; walk now chooses between overloads as the specification does in three more cases.
- **Z2.** Two decisions about sizes that run 1 left in several places are each made once.
- **M1 and M2.** 198 test files moved from the prelude onto the one library, unchanged, and the gate's list of walk programs run compiled now uses the one library for 439 of its 442 programs.

**What the full check found.** 4,488 tests, none failing. The checker count and the distance stayed 0. 8 rows were fixed and 9 new ones recorded, so the open rows rose from 655 to 656.

**How fast.** Under walk the three quick checks took 91 seconds against the base's 87 on the same machine, under your two minutes; the flat program alone was 11 % slower, in one pair of runs, which this review does not read as a change. Compiled, they took 154 seconds, 7 of 7 each.

**For your sight.** Team lines changed: the prelude's operator spellings swapped to the specification's meaning, and 80 lines of the team's tests respelled so that each keeps its value; in two of them three `BOXDOT` checks became exact repeats of the lines below, so those two tests no longer check `BOXDOT`, which the new test does. 30 team lines renamed to `SQCAP`. Seven team test files point to their new folder. The team's `ComparisonTest1`, which passed under the prelude, was moved and now only links, so it runs nowhere until a missing declaration is added and you answer the ask below. Two team helpers were fixed.

**What is yours, none of it a reversal.**
1. **A getter beside an inherited method (task G).** The specification says a getter's name may not be a method's name. Should an object's own method `x()` be allowed beside a getter `x` it inherits, when it redeclares it? The one library does this 215 times, for `Object`'s `asString` and `toString`. As landed: allowed. The plan's default was to refuse them, which would have refused those 215 declarations and three team tests.
2. **`ComparisonTest1`'s four `asDebugString` checks (task S).** They expect the prelude's text, which the one library does not give. As landed: the test is linked and not run.
3. Four sentences of your P-188, P-189, P-73 and P-38 describe the tree before this run; the coordinator proposes past tense or the true words at the landing.
4. Item 694, whether your go waives the principle candidates reaching POSITIONS before a launch, has no default and meets the next run's launch again.

**The cost.** The run wrote 9.1 million tokens, 11 % over its estimate but inside its reserve, in 10 hours 3 minutes, under its estimate. The two judges took 0.4 million of the reserve. Run 1's landing work wrote 6.3 million; the four hours of preparation for this run 1.8 million. The coordinator's other work during the run, for your questions of the day, wrote 4.1 million beside it.

## The list for run 3 of climb batch 42

For the planner's amendment of `CLIMB-BATCH-42.md` before run 3, and for the coordinator's steps around it. Each item names what it needs and where its evidence is.

**Before the splice.**
1. **The skill writer's changes of Part 3 landed before the launch,** the prelude's spellings, the tracks' times and the folder bullet above all, since run 3's rung I edits the libraries and the prelude's neighbours and its checker rungs run `ant testOneLibrary`.
2. **Item 694 at run 3's launch:** no default on record; send the candidates with the launch message, or put the item to the curator (Part 1, finding 4).
3. **The record's "Before run 3" steps:** the check of the inventory's Q-B against the team's sources, the audit probe of every dotted call's choice in the one library for R-1535, and rung I's section read again on run 2's landed tree (`CLIMB-BATCH-42.md`, section 6, "Before each later run", step 3).
4. **The base build** `/home/user/fortress-base42c`, built at `09528d13be`, checked out at run 3's base; **the stop** read in the launch turn from `uptime -s` and the `claude` process's start, the current process's next stop about 19:18 UTC on 19 December (process finding 1); **housekeeping:** `/home/user/fortress-base42b`.
5. **The queue's head and PLAN's run 2 line** corrected at the record-landing (findings 5 and 6), so that the amendment reads the items needed by run 3 where they stand.

**Into the rungs' sections.**
6. **`lists42.py:196`'s briefing anchor** on `NamingCzar`'s deleted `jvmMethodDesc` re-anchored before `lists42.py --run 3` (K1.skeptic.5).
7. **Rung I binds helpers of `nativeHelpers/`:** its section's Files name a wrong helper that it binds as fixed in the helper, test first, by P-38 and `compiler.md:37`, never under "Not" (process finding 3; B.judge.1).
8. **K2 with run 1's sites 3 and 4** (the lifted coercion's prefix, the springboard's name and descriptor), now that K1 has landed: and K1's settled fixes on the code generator's line, placed by the amendment in K2's or the code generator's rung: R-1556 (the FIELD role at `CodeGen.java:8408`, `XXXImportedTupleVariableCompiled` promoted); the one-value positions at `OverloadSet.java:687`, `:749` (RESULT) and `:957`, `:969` (ELEMENT), each with a program first; and the sites that still decide a lone tuple parameter's spread by their own tests (`CodeGen.addParams` `:4353`, `generateFunctionalBody` `:4214-4219`, `evalArg` `:9435` from `forOpExpr` `:7065-7067`, `OverloadSet.generateCall` `:1557`, `:1569`), each made to ask `Flatten` (K1.skeptic.1).
9. **The byte oracle for K2 and K4:** `rung-compiled-flatten-one-function/oracle/oracle.sh`, its base side the run's base build's own tree (K1.skeptic.4), both sides cold (R-1540).
10. **The decision site that W2 added** (section 7, site 1): one reading of a declaration's domain at a call, `atCall`'s, which `coercedMoreSpecific` reads too, or the section's reason why the two forms differ; walk only, a consolidation shown by `testSystem` and W2's three tests; with it W2's routed items, the load check's receiver reads and plain/generic split made calls of `withReceiver` and `plainDottedMethod` (W2.worker.3, W2.skeptic.3). Run 3's W3 edits the same file's load check, so the amendment places them there or beside it by the run's rule.
11. **The suite's C3 builds on G's collection** (`STypesUtil.exprProvidedMembers`, `:2311-2342`, read level by level, (a) with (a1) as landed): its section says what it does if the curator answers G's fork (b) or (a2) before its launch; with it G's settled fix, one reading of what a type provides (`providedAndOverridden` `:1926`, `allMethodsNotReplaced` `:2021`, walk's `Constructor.checkOverrides` `:755-775`), and R-1557, the setter case that the count of parameters misses.
12. **Z2's settled fixes:** a size read as a value fitting `ZZ32` decided by `sizeOutOfKind` at `MethodInstantiater.java:226` and `FZZ32.java:36` (Z2.skeptic.3, with K2 or the run time's rung); R-1563, one display of a condition; R-1564, walk's size operations through `Naming.sizeOp`; the number types' ranges in three tables (`Numerals.java:248`, `CoercionOracle.scala:679-683`, `CoercionDesugarer.scala:39-42`).
13. **S's rows:** R-1559 (`Comparison`'s `asExprString`) and R-1561 (the lazy meet in the api) on the library's line, R-1562 (`CMP` of an extent range, `VerifyError`) on the code generator's, R-1560 (the harness runs no program named by a path) on the test edits'; R-1559's fix with the curator's answer on R-363 returns the team's `ComparisonTest1` to a run (section 5).
14. **Q's two read-in-code defects** (a program's own generic coercion from an arrow type; past 64 choices of arrows): a probe each before any rung (RECORD.md, "Defects ... with no run that shows them"); and K1's two of the same kind (`OverloadSet.java:687`, `:749`; `:957`, `:969`), the programs first of item 8.
15. **The tests' move's next rung** (run 4 in section 5's plan): the eight cited tests that pass as written, `Compiled5.ax.A1.fss` with its family, `ExportVarRungX` with its helpers and two `XXX` tests, `Go.test` and `IntConversionsRungW.test` with their citations repointed; clause 5's check as one command in the record (process finding 7).
16. **Step 7's owed line** `tests/ReturnRuleTupleInstanceRefused.fss<TAB>one`, by the coordinator before the launch or by run 3's gather (finding 8; process finding 5).
17. **The rest of run 2's settled fixes on PLAN's phase 4 lines, weighed against run 3's files:** W2's R-1558 and the specification's rewording of `basic/overloading.tex:365-367` with `appendices/changes.tex:4648-4649` (W2.worker.2); B's R-429, prefix `BOXPLUS` on `ZZ`.

**For the gate, the cost and the clock.**
18. **The gate's comparands** are run 2's (`compile-ladder/climb-batch-42b/gate/`): 4,488 tests in 78 suites, none failing; `CompilerJUTest` 1,688, `OneLibraryJUTest` 892, `OtherCompilerJUTest` 105, `LibraryJUTest` 69, the compiled tracks summed 2,754, the four system shards 1,089, `SpecDataJUTest` 130; 72 of 72 atomic runs; step 7's list 442 programs, 439 under the one library and 3 under the prelude; the count 0 and the distance 0, `#crash none`; microGPT 7 of 7 each, under walk 91 s against the base's 87 s on one host, compiled 154 s.
19. **The clock:** `testFast` 18 min 28 s, its onelibrary track 907.6 s; step 7 about 36 minutes; the gate 67.6 minutes; a checker rung's `ant testOneLibrary` about 15 minutes (process finding 9).
20. **The price, by run 2's actuals** (sections 8 and 9): a rung with its skeptic 0.62M to 1.24M, 0.85M on average; a worker 0.33M to 0.70M; a skeptic 0.30M to 0.50M, 0.36M on average; a ruling 0.18M to 0.21M; a consolidation 0.72M (Z2) to 1.03M (K1); a move of tests 0.62M to 0.72M; a one-row checker rung 0.70M (Q); the fixed roles about 1.45M for nine rungs with no stop and no repair, 2 h 4 min; the rung stage at 0.49 to 0.51 of the table minutes; a record-landing with its writers about 5.3M, 5.9M with its review. Run 3's estimate in the record, about 11M with the reserve, all but I's 1.5M a guess, stands against these.
21. **The walk check's flat program:** ×1.11 in one pair; run 3's commit stage pair on one host shows whether W2's choice costs walk anything; no step before it.
