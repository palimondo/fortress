<!-- The checker's report on round 2's chunk "r2-tree" of the FACTS re-sort, 2026-12-04: each rewritten entry and row against FACTS and the ledger on main, the findings, the assessment, the code and the reports; the cold reader's answers against the source meaning; each failure classed (fidelity, wording, concept, uncertain fidelity, coverage, rule); the mechanical checks and what the text adds. -->

# Check: chunk "r2-tree" (facts, re-sort)

Read: `plan.md`, `findings.md`, `assessment.md`, `proposals.md`, `proposals.apply`, `proposals.rewrite`, `clean.txt` (equal to the apply lines), `concepts.md`, `cold-read.md`; `resort.md` (its rules and "The checker's part"); each entry on `main` (`facts-extract.sh`), F-373 and F-374 at `eaa08de31^`, round 1's lines (`runs/chunks/*/proposals.apply`, `export/` and `arrays/proposals.rewrite`); R-308, R-833, R-1172, R-1079 and the rows they and the entries name; the code and reports cited below. Nothing was run but `grep`, `sed`, `git show`, `git log`, `facts-extract.sh` and a Python count of the row cells.

## Verdicts

| Entry | Verdict |
|---|---|
| F-373 | pass (the changed sentence is faithful and read right); cold-read points in landed text, for a later pass: concept 1, wording 3, fidelity 1 |
| F-374 | pass; one concept the reader lacked, for a later pass |
| F-112 | fidelity 1 (claim 2's evidence scope); uncertain fidelity 1 (claim 3's owner, the curator's question, stands); concept 1; wording 1 (minor) |
| F-162 | pass; wording 1 (minor: evidence of "not in the tree") |
| F-283 | wording 2 (R-986's few words; `trips.fss` one of the 52) |
| F-23 | fidelity 1 (a limit the source states); wording 2; concept 2 |
| F-235 | wording 3; concept 2 (beyond the two `concepts.md` lists); coverage 0 (claim 5's removal passes, with a note) |
| F-290 (R-308, R-833, R-1172) | pass; wording 1 (minor, R-308's tense) |
| F-229 (R-1079) | rule 1 (notes 705 bytes by `wc -c`, past 700) |

## Mechanical checks

Both commands of `resort.md`, "The mechanical checks", run in this folder, print nothing: no opening in `proposals.apply` holds `R-N`, `P-N` or `F-N` (there is no `splits/`), and no row line in `proposals.rewrite` holds `F-N` or `P-N` (there is no `proposals.add`).

## F-373

**Fidelity: pass.** The one change: "The two paths answer two cases differently. The specification settles neither, and the curator has not decided the compiled answers: ... (R-1042); and ... (R-1041)." Source: the line before `eaa08de31` ("Three of the compiled answers were chosen as the path was built, and the curator has not decided them"), `findings.md` (F-373), R-1041 and R-1042 `CONTESTED` ("Unsettled: whether such an exit is a `LabelException` ..."; "Unsettled: which reading stands"), review-queue item 562 open (`review-queue.md:725`, "No entry of POSITIONS speaks of `exit`"). "Settles neither": R-1041's row "The specification is silent"; R-1042's row "scopes the target statically, and says that a label completes normally where its body completes abruptly ... which the innermost evaluation's body does". The compiled answer of R-1042 is fork L1's, the planner's (`rung-label-exit/REPORT.md`, "Decisions" 2 and "Questions for the curator" 4). R-1040 stays walk's gap, as `tests/runtime/gate.md` gate 1 ruled. Coverage: claims 1 to 16 stand where round 1 placed them (7's closed R-81 cut, its property kept; 14's workaround in R-340's notes, "bind it first", read).

**Comprehension.** The reader has the changed sentence right ("the curator has not decided them"). Where the reader departs from the source, all in text that landed at round 1 and that no finding names (`writer.md`: "Change nothing that no finding names"; `assessment.md`: "Nothing else changes"), so for a later pass, not this fix round:

- *Concept:* "arm", "a group of forked arms". The reader guessed right (the forked parts of a parallel construct). Define it in the `fortress-repo` core, "Parallelism and mutable state", beside "tasks": an arm is one forked part of a parallel group (a loop's iteration range, a tuple element, an argument, a `do ... also` block), and a group joins its arms (`CodeGen.joinForkedArms`).
- *Wording:* "at four threads every forked iteration of a parallel `for` runs to its end" read two ways. The source is reading (b): "an arm that was forked runs to its end or to its own exit before the label takes the exit, and an arm that was never forked does not run"; at four threads the probe ran all 1,000 bodies, at one thread 901 (`rung-label-exit/REPORT.md`, "Points to report reached" 1). Proposed: "an arm already forked runs to its end or to its own exit, and an arm never forked does not run: in the probe, at four threads every iteration ran, at one thread none after the exit."
- *Wording, and evidence kind:* "the label's value is the exit of the first arm in the arms' order": the source is "the first arm, in the arms' order, that exited, as `joinForkedArms` gives for exceptions; the test asserts only that it is one of the exiting values" (same section). Proposed: "the label's value is the exit of the first arm, in the arms' order, that exited (observed in the probe; the test asserts only that it is one of the exiting values)". A worker who writes a test would otherwise assert the first arm's value.
- *Wording:* "So the one library's `Indexed.indexOf` compiles in its own form (the test's `Holder.indexOf`)": the reader could not tell whether the library's own method compiles or only a copy. Source: the rung lifted the refusal of every declaration that holds a label (R-81, `FIXED`; report, problem line), and the test holds the method's form. Proposed: "So the code generator now compiles the one library's `Indexed.indexOf`; the test's `Holder.indexOf` holds its form."
- *Fidelity (a dropped condition, landed text):* "a label block as a call's later argument fails verification (R-322)". R-322: "as a call's argument after the first, where the arguments run in order"; "Not met in an arm of a `do … also`, nor in an argument that forks". The reader noticed the skill's condition. Proposed few words: "(R-322, where the arguments run in order)".
- Not a failure: the reader assumed "Assert neither path's answer in a test" for R-1041 and R-1042; their rows' reproducers, `ExitAfterLabelCompletedCompiled` and `LabelEvaluationIdentityCompiled`, assert today's compiled answer. The rows carry it; a pointer's few words could say so ("R-1042, whose test asserts today's compiled answer") only if a reader would decide otherwise without them.

## F-374

**Fidelity: pass.** "The cell is the batch planner's default, which the curator has not decided (choice A1 of `coordinator/CLIMB-BATCH-31.md`, "Forks the batch takes")." Source: the line before `eaa08de31` ("The batch's planner chose the cell as a default, and the curator has not decided it"); `CLIMB-BATCH-31.md:615`, "**A1. A `var` field is kept in a cell ...** **Default: so.**", under the heading "Forks the batch takes" (`:600`); no POSITIONS entry decides it (`tests/runtime/gate.md`, gate 1). Coverage: claims 1 to 6, 9, 10, 12, 13 kept; 7 and 8 in F-351 (read: "`forAtomicBlock` on the block that holds `e`, with the block's limits (R-322 ...); F-380 ..."); 11 in R-112's notes (`Lazy`, read).

**Comprehension.** The reader has the mark right ("The design is provisional: the curator has not decided it"). For a later pass:

- *Concept:* "the batch planner", "Forks the batch takes", "choice A1": a climb batch, its planner, and a fork as the planner's default choice, which the curator may overturn. The reader read "fork" as the parallel fork. Define it in the short orientation that will replace the revival part (with "rung", below), or in the core beside "curator". The writer's `concepts.md` lists "default that the curator has not decided" (core); this concept sits beside it.

## F-112

**Fidelity.**

- *Fidelity, claim 2 and its new evidence:* "A test names the heading of the section that it cites." with "Evidence: ... that a test names the heading, read in the message of `dc0eee2fe`, the commit that replaced each line number of the specification in the tests with its heading." The message (`git show -s dc0eee2fe`, read) covers "the test corpus (ProjectFortress/tests, compiler_tests, library_tests)", 823 citations on 2026-09-30, and leaves one. It is no evidence for tests written since, and some of those cite a file without its heading: `tests/NumberMixedEqualityWalk.fss:111-112` ("numbers.tex and conversions-coercions.tex, section \"Coercion Resolution\"", `numbers.tex` with no heading) and `tests/LexicoUnorderedWalk.fss:1` ("as the LEXICO table of comparison.tex gives"), added after the strip (`a97d60dc6`, 2026-11-07, and `c94f7cefc`, 2026-11-30; `grep` and `git log`, read). `other_compiler_tests` and `parser_tests` cite no `.tex` at all. So the entry lets a reader conclude more than the evidence: a worker who renames a section and searches the tests by its heading (claim 3's work) misses a file-only citation. The cold reader caught half of it ("That half is taken from a commit message, not checked on the tests"). Proposed: "Evidence: the grep, observed; that a test names the heading, read in the message of `dc0eee2fe`, which gave each line citation of `tests`, `compiler_tests` and `library_tests` its heading; not checked over the tests written since, some of which cite a file alone." The fix round checks the two examples at their files before writing.
- Keeping claim 5 as claim 2's evidence departs from the map (cut) and from `judge/FJ-harness.md` (to the history); `resort.md` ("a claim of history that a decision needs ... stays as evidence"; "Each entry states its evidence and its kind") and `assessment.md` allow it, and `proposals.md` says why. Not a failure; the judge rules it.
- *Uncertain fidelity, claim 3:* "A rung that renames or removes a cited section updates the citation in the same commit." Kept word for word, as `findings.md` asks. Its owner is unsettled: `sources.md:161` gives "the manual "Shared prefix"", which `climb-batch-workflow.md` no longer holds; the first form of the entry (`FACTS-history.md:1781`) states it as a rule of the work ("and a new test cites the same way"). No bounded read settles whose it is. The question in `proposals.md` stands.
- Coverage: claims 1 to 4 kept (4 without `:12-14`, verified: the bare `:400-401` is at line 14 of `IntLiteralWrapRepairR2.fss`); 5 as evidence; 6 removed. The removal's decision (a worker who writes a test comment has the skill loaded) holds; `sources.md:161` and `:483` cite F-112 by title for the rule, not for the pointer, and `git grep -w F-112` over `.claude`, PLAN, the review queue, POSITIONS, the ledger, the tools and `ProjectFortress` finds no other citer.

**Comprehension.**

- *Concept:* "rung" (also F-23, F-283's report and the skill's references). The core never defines it; the reader inferred it from folder names. Define it in the short orientation or the core: a rung is one worker's task in a batch, which lands with the batch's others (P-79's own words: "A batch is a set of tasks, each called a rung, that agents build at once and land together").
- The reader read claim 3 as a rule and asked whether it is one: that is claim 3's open owner, above.
- *Wording, minor:* "`ProjectFortress/tests`, `compiler_tests`, ..." gives the prefix once; the reader assumed it. Proposed: "over `ProjectFortress/`'s `tests`, `compiler_tests`, `library_tests`, `other_compiler_tests` and `parser_tests`".
- "left as it was": the reader asked whether a worker may fix it. No source says it was kept on purpose (it came through each rewrite from the first form's other citation, `FACTS-history.md:1781`). No decision turns on it; no change.

## F-162

**Fidelity: pass.** `Specification/library/structure.tex:12` is `\chapter{Structure of the Fortress Libraries}` and holds "largely automatically generated from the API code"; `default-libraries.tex:27`, `:39` input `\home/library/apis/FortressLibrary.tex` and `FortressBuiltin.tex`; `fortress/build.xml:34-37` set `library.api.home` to `${fortress.home}/Library` and `library.builtin.home` to `${compiler.home}/LibraryBuiltin`, whose `*.fsi` the `fortex` tasks render and move into the listings' folder (`:130-157`); `Specification/library/apis/` is absent. Coverage: claims 1 to 4 kept, 5 removed (no live citer for the pointer; `sources.md:401` cites the title).

- *Wording, minor:* the evidence sentence covers the three files read, not "the listings are not in the tree", which is observed (`ls`). Proposed, at the end: "; `Specification/library/apis/` is absent, observed".

**Comprehension:** matches the source. The reader's two notes ("generated by the build"; "Cite the `.fsi` line" against F-112's rule) need no change.

## F-283

**Fidelity: pass** for round 1's text and the two changes. "The demos run in no suite; P-79 keeps them running." (P-79: "Every team demo is kept running as the tree changes"; `judge/FJ-harness.md`). `PLAN.md:242` cites "(F-283, by P-79)" for the gather's proposal, which P-79 still carries; `sources.md:860` cites F-283 for the skill's passage, which states its own "after which changes". The three files of `tennisRanking` are named in `FileTests` (`assessment.md`, read). Coverage: claims 1 to 6 kept; 4's cause in R-986 ("draws 400 numbers from -5 to 4 and multiplies each prefix", read).

**Comprehension.**

- *Wording (the few words of a pointer):* "one such stop in a run is not a regression (R-986, its cause)". The reader could not tell what to do with a run that reads 51 (the skill's `tests-running.md:62` asks for '52 run, 52 reached their end'). R-986's notes answer it: "the 52 demos then reach 51 ends"; "Workaround: run it again." The reader's decision turns on the workaround, which the few words do not name, so the reader does not know to follow the pointer. The workaround's text stays in the row (`resort.md`); the few words name it: "(R-986, its cause and its workaround)".
- *Wording:* "The compiled checker refuses `trips.fss` (R-817)": the reader could not tell why it is here. `trips.fss` is one of the 52 (`rung-team-demos/REPORT.md` section 3: the 52 are every demo but `Syntax`, `DynamicSemantics`, `Satisfiability` and the seven `GenomeUtil*`). Proposed: "Of the 52, the compiled checker refuses `trips.fss` (R-817)."

## F-23

**Fidelity.** "and" for "so": right (`findings.md`; D1 gives no cause for "one ending in `end` is not affected"). Coverage: claims 1 to 3 kept.

- *Fidelity (a limit that the source states):* "So a library edit that changes only comments can change the syntax tree, and a before-and-after comparison ... maps the positions back first." The source bounds the change: D1, "Nothing but diagnostics and location-derived names depends on it: in this rung it widened three spans and changed no answer"; R-359, "Only diagnostics and location-derived names (`_unambiguousName`, ...) change." The reader asked exactly this ("Does the changed span or name change behaviour ...? Not said"). A worker who weighs a comment-only edit of the library decides by it. Proposed: "So a library edit that changes only comments can change the syntax tree, though only diagnostics and the names derived from a location change, and a before-and-after comparison ...".
- *Wording, and evidence kind:* "Evidence: observed by the rung's probe; which productions take in the comment was not traced." The mechanism is read in the code, not observed: D1 cites `createSpan` (`Fortress.rats:145-157`), which steps back "over space characters only" (read: `while ( i >= 0 && yyData[i] == ' ' )`). The reader asked whether the cause was read or inferred. Proposed: "Evidence: the spans observed by the rung's probe; `createSpan` read in the code; which productions take in the comment was not traced."
- *Wording:* "steps back over spaces only" and "placed after": the reader asked whether newlines count and whether a comment on a later line is taken in. The code tests the space character alone; D1's probe shows a comment after a blank line taken in too (`f` "followed by a blank line and a block comment, spans `6:1~8:41`"). Proposed body words: "`createSpan` steps back over the space character only, so a comment after the declaration, on its line or after a blank line, stays in the span; a declaration that ends in `end` is unaffected (R-359, ...)". The opening stays.

**Comprehension.**

- *Concept:* "unambiguous name": the name that the parser derives from a declaration's span, `_unambiguousName` (R-359), which tells overloads apart. The skill's `library.md:62` repeats the phrase undefined. Define it in the `fortress-repo` core, "The phases", at the parse or binding step, since both paths use it.
- *Concept:* "rung" (F-112).

## F-235

**Fidelity.** Each sentence was read against the code (`scala_src/types/TypeAnalyzer.scala`, `typechecker/TraitTable.scala`) and the reports:

- "The first three memos' keys hold every input that their answers read." and the three memos' sentences, with `cacheReduce` (`:633`), `cacheExclusions` (`:430`), `sharedExclusions` (`TraitTable.scala:153`), `cacheTypeCons` (`TraitTable.scala:37`): true.
- "These two memos mark an answer that read the context, and keep none that opened a size.": true of `reduced` (`:641-644`) and `dExc` (`:441-447`); the lookup by name reads only its key (`TraitTable.scala:34-36`'s comment, `typeCons`, `declaredTypeCons`), so "these two", not the finding's "the first three", is right; `proposals.md` says why.
- The arrow memo's key, from the giver's words (F-365 on `main`, read): true (`normalizeArrowTypeMemo` keyed with `List[StaticParam]`, `:653-654`).
- "It marks an answer that read the context, but keeps every answer, opened size or not.": true (`walkArrowType`, `:747-766`: `markNorm`, no `openedSizeCount` test).
- "The first three memos are a worker's choice that the curator has not decided (... section 13).": section 13, decision 1, "No decision of the curator covers the choice among these"; decisions 2 to 5 are the rung's with ways not taken; POSITIONS holds no memo decision (`grep -i memo`, only P-148's speed rule). True. The arrow memo is the team's (its switch and map added in `5a68404fd`, 2012, by the team; its static-parameter key by `d159b7197`).
- Claim 5's removal, "A new memo of the checker follows the same rule": passes. It has no source as a rule for later work (it entered at climb batch 16's gather; the report's decision 5 gives a switch to the rung's own three memos only), and no live file cites F-235 (`git grep -w F-235` over `.claude`, PLAN, the review queue, POSITIONS, the ledger, the tools and `ProjectFortress`: nothing). Note for the judge: the export gate's E5 trace, the writer's ground, was read on round 1's text, whose context and size rule stood after all four memos; round 2's text scopes them to named memos and says the arrow memo keeps sized answers. E5's (b) rests on "Each memo has a switch, default on", unchanged; its (a) now rests on the two memos' rule as a pattern and on the skill's audit step (`compiler.md:277`). I find no decision that changes; the judge may weigh it.
- Coverage: claims 1 to 4, 6 and 7 kept (1 in the opening and three sentences; 2 split into the key sentence and the two memos' rule; 4 scoped "with the first three"); 5 removed (above); F-365's claim 7 in, with its test and report pointer, its words quoted in `proposals.md` for the applier's cut. The scope sentence settles the check of 2026-11-24 (beyond its support).

**Comprehension.**

- *Wording:* "An exclusion question is memoized ..., from an empty cycle history": the reader read it two ways. The code takes reading (a): `dExc` neither reads nor writes the memo where the history is not empty (`:434`); report section 13, decision 4, "keeps answers only from an empty cycle history". Proposed: "An exclusion question asked from an empty cycle history is memoized with its inference variables renamed apart (`cacheExclusions`), ...".
- *Wording:* "the analyzer's memos of subtype and exclusion answers ... are not stated here": the reader could not tell this "exclusion" memo from `cacheExclusions`. They are two: the analyzer's formula memos `pSubMemo` and `pExcMemo`, keyed with their cycle history, switches `fortress.analyzer.subtype.cache` and `fortress.analyzer.excludes.cache` (`:64-65`, `:98`, `:476`). Proposed: "the analyzer's subtype and excludes memos (`fortress.analyzer.subtype.cache`, `fortress.analyzer.excludes.cache`) and its other normalize memos are not stated here".
- *Wording (evidence kind of an added sentence):* "It marks an answer that read the context, but keeps every answer, opened size or not." No test and no report holds it; it was read in the code. Add "(read in `walkArrowType`)". Without it the entry states the claim with no evidence (`resort.md`, "Each entry states its evidence and its kind").
- The reader asked the arrow memo's status ("decided, or simply not mentioned?") and whether its key holds every input. The first is answered above (the team's memo); a few words, "the arrow memo is the team's", change a decision only for a worker who weighs removing it, so the fix round applies the test of "What stays". The second: no source states it either way; no change.
- *Concept:* "formula reduction" (`Formula.reduce` simplifies a conjunction or disjunction of the inference's constraints, report section 1, "The change") and "cycle history" (the set of comparisons in progress, each two types and two flags, `hType` at `:72`, that `pSub` and `pExc` carry to stop a cycle). Define both in `references/compiler.md`, beside the checker's speed list, with the writer's "memo", "context read" and "opened size". To "context read", add what the mark does: a hit on a marked answer counts as a read too, and only an unmarked exclusion answer is shared through the trait table (`:424-429`, `:637-640`).

## F-290: its rows

F-290's line is not in `proposals.apply` and equals round 1's; the cold read did not cover the rows.

- **R-308: pass.** "Under the bound `Object`, the extends-`Object` switch on, they gave 685 on climb batch 22's code (R-412)": F-111, "With the switch on, on climb batch 22's code, the twelve gave 685 errors"; `Shell.useCompilerLibraries()` begins `setExtendsObjectPreDesugaring(false)` (`Shell.java:378`, read). No `F-N`. 826 characters, notes 475. *Wording, minor:* "climb batch 22's landing cleared the last: the distance stage reads `#total 0` ... over the twelve" reads as today's value, while the distance now checks fourteen (F-290); "read" for "reads".
- **R-833: pass.** Claim 292 characters, row 1,177, notes 655. "the curator's step after the switch-over" (P-12); "the curator accepts this limit until the switch-over" (P-59, "The curator accepts this as the interpreter's limit, and walk is not changed for it before the switch-over"); "siblings: R-69" (R-69 names R-833 back); R-731 `FIXED` and R-470 `NEGATIVE-VERIFIED` (read), so "its open departure R-470" is right; no file of `interpreter/` names `CoercionInvocation` and `StaticChecker.java:229` throws the message (read); F-7 agrees.
- **R-1172: pass.** The cut sentence was false: `File`'s one counted error is the export check's (`plan-31/probes/model-closure-check.md`, "1. The counts", table row "`Library/File.fss` | 1 | the export check: `FileReadStream` at `File.fsi:19`"). The rehearsal's `FlatData` error stays (`switch-rehearsal.md:222`, read).

## F-229: its row

- **R-1079.** The new sentence is true: R-994 and R-1091 `FIXED` at `3a0bae976`; R-1091's notes name both tests; `one_library_tests/OneLibraryArr.test` (running `OneLibraryArray1`) and `OneLibraryDot.test` exist. The pin `Library/FortressLibrary.fss:2854-2865` at `835caab15` holds `array1`'s `typecase`, `ZZ32` first and `RR64` last (`git show`, read), so cutting "in turn, `ZZ32` first" loses nothing that F-229's branch list and the claim cell ("one arm after another, `RR64` last") do not hold.
- *Rule:* the notes cell is 697 characters and 705 bytes (`⟦` and `⟧` take 3 bytes each). `resort.md` says "its notes cell at most 700; count them with `wc -c` on the file that holds the line", which gives 705; the template and `ledger.py` (`LIMITS`, `len`) count characters, which gives 697. By the rule as written it fails. Cut at least 5 bytes so that both counts pass, such as "which saves the classes it makes" → "which saves its classes" (9 bytes), or say in `proposals.md` that the template's characters govern, for the judge to rule.

## What the text adds

Characters of each line, `main` → new (round 1's text in brackets where it was held):

| Entry | main | new | Opening |
|---|---|---|---|
| F-373 | 2,004 | 2,054 | 177, unchanged |
| F-374 | 1,352 | 1,388 | 70, unchanged |
| F-112 | 798 | 808 | 75, unchanged |
| F-162 | 580 | 758 | 81, unchanged |
| F-283 | 985 | 933 (1,047) | 69, unchanged |
| F-23 | 524 | 669 (668) | 176 → 181 ("that") |
| F-235 | 1,157 | 1,995 (1,667) | 189 → 127 |
| F-290 | 1,395 | 1,395 | line unchanged |
| F-229 | 2,869 | 2,869 | line unchanged |
| Total | 11,664 | 12,869 | |

The seven written lines: 7,400 → 8,605 (`proposals.md` says 7,407 and 8,612, counting line ends).

Each sentence or clause the new text adds, with where it came from and the test of "What stays":

- F-373, "the curator has not decided the compiled answers": the few words of whose a decision is (`findings.md`); the reader leaves both cases to the curator. Stays.
- F-374, "which the curator has not decided": the same. Stays.
- F-112, "Evidence: the grep, observed; that a test names the heading, read in the message of `dc0eee2fe` ...": a part of the shape, from claim 5; stays, scoped as above (fidelity).
- F-162, "Read in `structure.tex`, in ... `default-libraries.tex` ..., and in ... `build.xml` ...": a part of the shape (`assessment.md`); true. Stays.
- F-283: none; "(R-986, its cause)" replaces "(R-986: the cause; run it again)" (wording above).
- F-23, "Evidence: observed by the rung's probe; which productions take in the comment was not traced." (round 1): a part of the shape, from R-359's notes and D1; stays, with the code reading added (wording above). "(R-359, the defect and its example)": a pointer's few words.
- F-235: "The memo of normalized arrow types keys ..." (a claim that came in, F-365's claim 7); "the arrow memo's key by `GenericFunctionAsValueSameNameCompiled`" and the skeptic's file (its test and report, from the giver); `fortress.analyzer.normalize.arrow.cache` (a part of the switch sentence, read at `:69`); "It marks an answer that read the context, but keeps every answer, opened size or not." (a condition that the moved claim needs: without it a reader takes the two memos' size rule for the arrow memo too; true, read in the code; lacks its evidence kind, above); "The first three memos are a worker's choice that the curator has not decided (... section 13)." (the shape's mark, `resort.md`'s rule; true); "The trait table's other memos are F-65's ...; ... not stated here." (round 1, a limit that settles the check of 2026-11-24; stays, worded as above); "With the first three," (a condition of the timing; true, the arrow memo is older). Every other sentence restates the old line's claims with the memos' names for its line numbers.
- Rows: R-308's corrected sentence (true, above); R-1079's "`Arr` and `Dot` run against the one library ...; their classes there are not counted." (true, above).

No added sentence says more than its source except F-112's evidence scope (fidelity, above). No added sentence changes no decision.

## Concepts the reader lacked, beyond `concepts.md`

| Term | Entries | Where to define it |
|---|---|---|
| rung | F-112, F-23 (and F-283's report) | the short orientation, or the `fortress-repo` core beside "brief" |
| climb batch, its planner, a fork (the planner's default choice) | F-374 | the short orientation, beside "default that the curator has not decided" |
| arm (a forked part of a parallel group), a group's join | F-373 | the `fortress-repo` core, "Parallelism and mutable state" |
| unambiguous name | F-23 | the `fortress-repo` core, "The phases" |
| formula reduction; cycle history | F-235 | `references/compiler.md`, beside the writer's "memo", "context read" and "opened size" |

## For the skill writer, beyond `concepts.md`

- `.claude/skills/fortress-repo/references/library.md:62`: "So a comment-only edit changes the syntax tree" says more than F-23 and D1: it can change it, where a comment follows a declaration that ends in an expression or a type, and only diagnostics and location-derived names change (R-359).
- `.claude/skills/fortress-repo/references/tests-running.md:62` asks for '52 run, 52 reached their end' and does not say that one `Generator2Demo` stop with `IntegerOverflow` is no regression and is run again (F-283, R-986). Not false; incomplete, and the cold reader met the conflict.

## For the coordinator

- `proposals.md`'s note on `review-queue.md:111` is right: item 562's default line says "on R-1042 and R-1040 the compiled path takes the specification's reading"; R-1042's row says "Unsettled: which reading stands".
