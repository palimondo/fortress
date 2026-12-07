<!-- The record-landing checker's verdict on climb batch 38's first round (base da7e3d7eb, landing 31a63ffb3, worktree at 85592da64): each change of owed.md and each writer's line outside it, pass or each failure with its class, passage, source and correction, then the causes of mech-1.md's failures. -->

# The check of the first round, climb batch 38

Read: `owed.md`, `entries-report.md`, `routing-report.md`, `record.apply` (no `rows.rewrite`; `cut-only.txt` empty), `mech-1.md`, and `git diff 85592da64 -- explorations/ ':!explorations/coordinator/PLAN-history.md'`, with the evidence files where a change names them. Old entries through `facts-extract.sh` in the worktree; rows through `rows.md` and `ledger.py show`.

No entry of C1 to C20 stands in the worktree: `record.py apply` refused the whole file at its line 36 (C13). The entries below are judged as `record.apply` writes them. A trial apply of `record.apply` with that one line corrected, on a scratch clone at 85592da64 outside the repository, wrote all 22 changes (F-?1 as F-438), and `record.py check --base 85592da64` there gave 0 failures and moved no pointer, since no entry points to F-434.

## FACTS, POSITIONS, histories and rows

### C1, F-26 split into F-128
Pass. F-26 keeps the choice on declared domains and points to F-435 for the generic trait's pair read in an extending object. F-435 covers functional methods too ("a nested pair of a generic trait's generic functional methods is read on its declared domains in an extending object"). F-128 takes the second dispatch, its two exceptions, `DispatchConvertedAgain.fss` and section 5.2. "that generic instance" in place of "the chosen instance" keeps section 5.2's meaning. `facts-extract.sh 'F-26+'` lists F-253 ("walk chooses as F-26 gives") and P-45 ("on the instance", F-26). Neither means the moved claim, and no line of the skills' sources cites F-26 for the conversion. Added sentences: F-26's clause "save two ... (F-435, ...)" (question 1); F-128's two moved sentences (question 2, a worker who sees a converted call run another declaration; the second gives the limits); its test and Detail (question 4). "It builds P-45" stands after the limits.

### C2, F-34
Pass. The test sentence now stands with the evidence. The clause on the patch is cut (question 5), and the section that the entry names holds it ('`git apply --check measure-hacks.patch` fails'). The `git grep` finds the clause only in batch records of climb batch 34b and later and in history. "On the code of `f3439cf7ce`" and "Measured once on each code" stay. No sentence added.

### C3, F-53
- Content: pass. The Detail's skill pointer is cut, and the gate's figures are unchanged.
- **direction.** The provenance line reads `from: .claude/skills/coordinator/references/record.md, "What an entry is"`. A provenance names the report section that grounds the change, and text runs one way, from the record into the skills. Source: record.md, "The pass", step 2 ("Give each change its provenance: the report section, the commit, and why") and "What an entry is" ("Text runs one way"). Correction: drop the `from:` and keep the `note:`, which by record.py's header is enough ("Each write needs --from or --note").

### C4, F-174
Pass. The conflict is stated without taking a side, and its source checks: `overloading.tex:644-652` reads "The compiled implementation adds one restriction that is not a rule of the language", and P-45 reads "One rule of the old sentence survives". "It states P-45 and P-42" stands after the limits. The Appendix I list matches owed.md. Added sentences: the conflict (question 2, a worker who meets the positional rule asks the curator; entries on one subject state their conflict); "Evidence: read in the specification." (question 4).

### C5, F-240
- Content: pass. The account of climb batch 37b's and climb batch 16's gates is cut, and the load clause is grounded by its Detail (`reviews/batch-16-review.md`, section 2). The gate's figures stay: about 110 s; 169 s, 107 s for `FortressLibrary`; load 0.70; beside `testFast`. No sentence added.
- **direction.** The provenance's `from:` is the skill's `record.md`, as in C3. Correction: as C3.

### C6, F-257
Pass. The dotted-method pointer goes to F-435, which owns the reading. R-1270 is named beside R-539 and R-779, and rows.md agrees: the set is valid, the checker accepts it, and walk refuses it with 'fails the Meet Rule'. Added: the R-1270 clause (question 2, a worker who sees the Meet Rule refuse a valid set knows that it is a defect); the repointing (question 1).

### C7, F-285
Pass. The cut sentence is held by `OneLibraryPureListRangeSubscript` and R-1159 (question 1). The writer's search: `R-1159+` finds only F-285 and the row, and no live line cites the words. The entry now holds one subject. C9 has the consequence for F-396.

### C8, F-383
- Content: pass. The compiled `XXX` mechanism is F-103's. `git grep` finds no live skill, test or tool line that states it at F-383. The skill's `sources.md` cites F-383 at lines 1436, 1741 and 1775 only for walk's refusal at load. The entry holds one subject. No sentence added.
- **direction.** The provenance's `from:` is the skill's `record.md`, as in C3. Correction: as C3.

### C9, F-396
- Content: pass. Each new item is in rows.md: R-1278, R-1279, R-1280, R-1273, R-1283, R-1233 and R-1277. The split into what dies at run and what the checker refuses holds: R-1098, R-643 and R-1140 die at run (`ledger.py show`: 'NoSuchMethodError', 'AbstractMethodError'), and R-1151 is the checker's refusal. "which no program shows yet" stays. The Detail adds "Step 7 on the rung's list". Added: each new item (question 2, what stands between the jars and a run); the two lead-ins (question 3); the Detail (question 4).
- **coverage (the sort).** The checker's list lacks R-1159's open-range half. Rows.md, R-1159: "under the one library, the compiled checker types a pure list's open-range subscript `l[#]` at `Indexed`'s ... `chkPop(li[#],i)` ... is refused", and walk runs the program. This is a departure of the same shape as R-1273. After C7's cut, no entry names R-1159, and the list reads as whole ("each at a row"). Correction: "a list's or a pure list's open-range subscript `l[#]` (R-1273, R-1159)".
- **direction.** Two items restate their rows' causes where the number and a few words would do. The entry reads "a dispatch method's generic arm, which casts its answer to a class named at the arm's own static parameters", where R-1278's claim reads "a dispatch method's generic arm casts its answer to the arm's return type at the arm's own static parameters". It also reads "a class made from a tuple's run-time type, which names the tuple `ConcreteTuple`, so a cast fails", which is R-1279's claim. Source: "What an entry is": "The row's message, cause and workaround stay in the row." Correction: write what the reader meets, as "`CovariantCollection`'s `APPCOV`, a dispatch method's generic arm, 'ClassCastException' (R-1278)" and "`tests/StrictEquivalenceRuleWalk.fss`, 'ClassCastException' at a class named at `ConcreteTuple` (R-1279)".

### C10, F-405
Pass. The load check's rules and limits are cut to a pointer to F-435, which holds them: the Meet Rule refusal, R-1268, R-1269 and R-1270 (question 1). The call's choice with R-1271 stays. R-1272 is named by what the reader meets, 'Missing api name', and its mechanism stays in the row ("evaluates the first method's bounds in the object's environment"). Added: the pointer sentence (question 1); R-1272's sentence (question 2).

### C11, F-408's opening and order
Pass, with C13. The opening states the decided or refused call. The order of places is now "How it works", and the account of the identity hashes is stated as the present. "It builds" stands after the limits.

### C12, F-429
Pass. R-918 comes from F-434's limits, and rows.md agrees (R-918's notes: `OverloadingChecker.scala:296-301`, "this pair still passes"). The refusal of a component's own declaration at a library declaration's types, with its message, is F-429's No Duplicates refusal. The rule of work "name it otherwise" is kept because no skill states it: no line of `fortress-repo` holds "multiple declarations" for this case. It is listed for the skill writer (C82). Added: the refusal and its rule of work (question 2); R-918's sentence (question 2, a worker who adds an overload beside the library's); the Detail section (question 4).

### C13, F-434 merged into F-408
- Content: pass. Every claim of F-434 lands once. F-408 takes the order of decision, the held tie, the tie at excluding types, the judging type, the coercions' choice, the override clause with its width, R-579, R-1286, R-1143, the review's finding 1, the tests and the Details. F-429 takes R-918, the implicit library, the on-demand imports and their tests. R-1267 was already F-429's. Finding 1 matches `reviews/batch-38-review.md`, Part 1, finding 1 (`println(f(B, 17))`, `String & ZZ32`; "read in the code and from the skeptic's run, not run here"). "It builds ... P-181" matches P-181 ("a rule of the language decides it, or the call is a static error"), with R-1143's departure kept. The entry holds one subject, how the compiled checker decides or refuses a call. Added: the order of decision, the judging type, the held tie, the coercions' choice, the limits (the override clause, R-1286, finding 1), "It builds ... P-181" (question 2); "How it works" with "(F-42, the early returns)" (question 3); the tests and the Details (question 4).
- **coverage.** `record.apply:36` reads `- merge F-434 into F-408`. `record.py` takes `merge F-434 into F-408` alone (its regex `merge ([FP]-\d+) into ([FP]-\d+)\s*$`), so it refused the line and line 37's provenance, and with them the whole file (mech-1.md, "record.py apply record.apply": "line 36: not a heading, an entry line ..."). So no change of C1 to C20 is applied (lengths.py: "0 entries changed"). Correction: drop the leading `- ` on line 36. The rest of the file then applies as written (the trial above).

### C14, F-435
Pass. The cut limit (R-1271) is a call's choice, which F-405 states (question 1). The entry holds one subject, the load check. No sentence added.

### C15, F-436 split into a new entry (F-?1, F-438 in the trial)
- Content: pass. F-436's opening states the bridges alone. The account of R-1138 and R-1149 goes to the history (question 6): the live limit of the generic branch stays as R-1170 and R-1140. No line outside the history and the batch records cites F-436, and `git grep` of "R-1138's defect" finds only F-436. The new entry matches `rung-compiled-one-library-walls/REPORT.md`, "What changed and why", item 2. It holds one subject in "The checker and the one library", F-436's section. Added (new entry): the opening and its mechanism (question 2 and 3); "So a function expression ... passes the JVM's verifier." (question 3); "Either library; ... (F-396)" (question 2); the tests and the Detail (question 4).
- **form.** In the new entry, "Either library; against the one library it lets a reduction over a zip of two lists run (F-396)" stands after the mechanism ("A generic method compiles to a generic function ..."; "So a function expression ..."). It is the entry's scope and a further claim, which come before how it works. Source: "What an entry is", the body's order: "further claims ...; limits, such as conditions ...; how it works". Correction: put "Either library; ..." right after the opening, as F-436 put "Compiled path, either library".

### C16, F-437
Pass. The opening states the front end alone. The checker's acceptance is in the body, and the code generator's refusal is with the open defects (R-1255). P-74's pointer is right: P-74 reads "The specification's `widens` declaration ... is deferred". The rule of work stays until a skill states it: no line of `compiler.md` names `widens` (C81). Added: "as P-74 defers the `widens` declaration" (question 1).

### C17, P-45
- Content: pass. Before and after, the decision is "Overloaded declarations may differ in their static parameters". The reach is the same: "The specification drops its sentence ...; ... the compiled checker ...; At load, walk judges each pair ...". So is the requirement: "Walk and the checker must accept the same pairs. The library repairs, by declarations of its own, the overload sets that the checker refused, and no line of microGPT's two programs changes." These sentences are word for word the same in `record.apply` and at 85592da64. Only the list of departures grows, by R-1268, R-1269 and R-1270, each faithful to its row. "One rule of the old sentence survives" stays. The pointer to F-174 would lose R-786 to R-788, as the writer says. mech-1.md's words-subset lists only the words of that clause.
- **coverage (the sort).** The same list's first clause, "walk compares two functional methods of a generic trait or object on the instance that a call makes (F-26)", now reads as every such pair. Since rung W, two with static parameters of their own in a generic trait are read on their declared domains (F-26 after C1; F-435). At the base the cut R-780 clause told the reader of that case, and nothing does now. The writer names this in "Decisions not taken". Correction, by the curator's rule of 2026-10-31 (the fewest words): "walk compares two functional methods of a generic trait or object on the instance that a call makes, save two with static parameters of their own in a generic trait (F-26)". C102 tells him of it.

### C18, F-42
- Content: pass. The exception matches `StaticChecker.java:253-261` and `:282-298` at 85592da64. It holds the type check's errors only where all are held and `errors` is empty. `TypeWellFormedChecker`'s errors report them with it. The overloading check's refusal replaces them, else they are reported. The evidence stays "read in the code". Added: the exception (question 3, the old sentence is false without it).
- **coverage (the sort).** F-53 holds the same false clause: "The checker count checks only the `FortressLibrary` component, ..., and each unit stops at its first failing checker stage (F-42)". With a held tie, the type check fails and the unit goes on to the overloading check. C77 corrects the skill's copy of the same claim (`compiler.md:246`), and no change corrects F-53's. Correction, without touching the gate's figures: "... each unit stops at its first failing checker stage, save a held tie (F-42)".

### C19, F-76
Pass. The added condition matches rung K's skeptic's fix `c397e67ba` and F-408's sentence. Added: the condition (question 3).

### C20, F-366
- **fidelity.** The new departure reads "the checker counts no declaration whose parameter at the numeral has a trait type that the numeral's default extends, as `AnyIntegral`, so where a coercion reaches another declaration the call is 'Ambiguous coercion'". That states a mechanism of the checker as fact. Rows.md, R-1277, observed only the outcome ('Ambiguous coercion in call to function k', `fortress typecheck` under the one library at 9262c7c41) and ends "Not traced in the checker." Source: "What an entry is": "A claim says no more than that kind shows." Correction: state the observed outcome only (below).
- **direction.** The same sentence restates R-1277's claim, its cause and its example where the row's number and a few words would do. F-396 already says it so: "a numeral at an `AnyIntegral` parameter beside a declaration that a coercion reaches (R-1277 ...)". Correction: "and, compiled under the one library, a numeral at an `AnyIntegral` parameter beside a declaration that a coercion reaches is 'Ambiguous coercion' (R-1277)". The example `widen(1) LSHIFT 40` may stay.

### C21, row 1285
Pass (nothing owed).

### C22, F-408's and F-429's history
Pass (nothing owed).

## PLAN, PLAN-history, the queue, INDEX and notes

### C23, PLAN.md:9
Pass. "to climb batch 38" holds, and so does the new run since climb batch 38 (`OneLibraryRunConditionalReduction`, `OneLibraryRunOpenRangeSubscript`). R-643, R-1140 and R-1278 to R-1280 still stop. The old text is in PLAN-history.

### C24, PLAN.md:10
Pass. It names the last gate, `31a63ffb3`, run 1, and `compile-ladder/climb-batch-38/gate/`. The review's heading is first (`batch-38-review.md:586`).

### C25, PLAN.md:11
Pass.

### C26, PLAN.md:13
- Content: pass. Run 1 landed and its review is committed (`47f614fe0`). Run 2 is climb batch 38b (`CLIMB-BATCH-38.md:14`). The steps due are listed, R-1098's repair is P-182 (item 616 answered), and R-1120 is closed (`c199610c6`).
- **fidelity.** "the base build at run 1's landing after `/home/user/fortress-base38` is removed, since 10.25 GiB are free" drops the condition that makes the removal needed. The old text read "since 9.58 GiB are free, under the 10 GiB that four rungs need". The review reads "10.25 GiB are free ..., so four rungs' 10 GiB need that removal" (Part 4, step 1a). As written, the free space reads as the reason for the removal. Correction: "... after `/home/user/fortress-base38` is removed, which four rungs' 10 GiB need with 10.25 GiB free".

### C27, PLAN.md:60
Pass. R-1123 and R-1120 leave the list, their closes are named (`b4361557d`, `c199610c6`), and the rest stays.

### C28, PLAN.md:61
Pass. The thirteen rows leave, with commits that match rows.md: 9dac09d54 for R-1136, R-1142, R-1144, R-1145 and R-1150; b4361557d for R-780, R-1139, R-1133, R-1134 and R-1123; d6d3485be for R-1137, R-1138 and R-1149; c199610c6 for R-1120. R-643 and R-1140 stay, with R-1170's missing finder.

### C29, PLAN.md:62
- Content: pass. R-1149 and R-1150 are closed (`d6d3485be`, `9dac09d54`), the two routed steps are done, and R-1151 and R-1152 stay.
- **fidelity.** The rewrite dropped the colon. "Its review adds to the list for the batch after: R-1152, ..." now reads "Its review adds to the list for the batch after R-1152, `QQ`'s getter `asRR64`, ...", which reads as "the batch after R-1152". Correction: restore the colon after "after".

### C30, PLAN.md:63
Pass.

### C31, PLAN.md:64
Pass. Review-routed.1 goes to run 2's rung V after R-1147's fix (review Part 4, "Rung V (run 2)"). Review-routed.2 stays with the library rung after the three runs.

### C32, PLAN.md, climb batch 38's line
Pass. It names "phase 4's 23rd batch" (the ordinal form of the 21st and 22nd lines), `31a63ffb3`, and his go of 02:1x UTC (boot note `bf9a822df`). It names the two items that stay, R-1285 closed, R-1284 the coordinator's, and the homes of Part 4, step 2, R-1233 among them.

### C33, PLAN.md:77
Pass.

### C34, PLAN.md:96
Pass (stays).

### C35, PLAN.md:102
Pass (stays). This is the line that plan-moves.py lists at :103 (item 91), and C35 gives the reason.

### C36, PLAN.md:106
Pass.

### C37, PLAN.md:108
Pass.

### C38, PLAN.md:149
Pass. The answer moves with its reason: settled by P-180 and `source-code.tex:257-259`, `:306`, not by his word.

### C39, PLAN.md:246
Pass. It is built, by `40302280c` and `5114bfece`.

### C40, PLAN.md:295
Pass.

### C41, PLAN.md:301
Pass.

### C42, PLAN.md:305
Pass.

### C43 to C50, PLAN lines that stay
Pass, each (weight none).

### C51, PLAN.md:776
- Content: pass. The group moves with item 616's answer, his words at 01:1x UTC and "OK" at 01:4x UTC, as `review-queue.md:1264` at 85592da64 holds them on that same item.
- **coverage (the sort).** The answer to item 616 (`5316d5a05`, "Review queue: item 616 answered by P-182") took the item out of (b)'s "Code generation and the run time". That theme's count stayed at 17, and queue-check.py fails on it. The same check on the queue at 85592da64, before this round, fails the same way: 616 items, "counts 17 and holds 16". No change of owed.md lists the count. Correction: the routing writer sets the heading to "### Code generation and the run time (16)".

### C52, PLAN.md:795
Pass. It is built by rung L (`c199610c6`).

### C53, PLAN.md:807
Pass.

### C54, PLAN.md:808
Pass. It is not consequential, so it closes as landed. The allow rule is his only if he wants one, and no queue item is filed.

### C55, PLAN.md:809 (W.skeptic.5)
Pass. "No default on record" becomes the review's default (finding 5): as landed, both accept, by P-45 and F-75, with R-1271. The item stays open and points to item 60.

### C56, PLAN.md:810
Pass. It is not consequential and closes as landed with no row, by P-74 and `preamble.tex:77`.

### C57, PLAN.md:811 (judge-review.1)
Pass. Finding 1's second residue, options 1 to 3, and "Default: 1, now; and his choice between (a) and (c) ... made with both residues in view" are the review's words (Part 1). Item 632 is named.

### C58, PLAN.md:812
Pass.

### C59, PLAN.md:813
Pass.

### C60, PLAN.md:814
Pass. The false clause is corrected in the reason: 'DISTANCE DOWN 253 -> 0' against climb batch 10's table, 'DISTANCE SAME 0' against 37b's.

### C61, RECORD.md
Pass. The new paragraph matches `gate/summary.txt:164-165` and finding 3.

### C62, review-queue item 374
Pass. It moves to (a), under a new "Settled or stale at a landing", citing P-180 and the specification's text. None of it goes under "Answered by a decision of his". The line under "Before the switch-over" is gone, and that count goes from 17 to 16.

### C63, review-queue.md:15 and :8
Pass.

### C64 to C69, queue items that stay
Pass, each (weight none).

### C70, review-queue item 632
Pass. It is filed in (b), "Overloading and the Meet Rule", which counts 9 again, and its parts are all there. What is asked, landed, the default (the review's option 1, not his word), the other ways (b), (c) and option 3, the cost with both residues, the home, and "Needed by" (set by the landing workflow). A head group "Run 2 of climb batch 38" holds it, and the head adds up to 98.

### C71, review-queue item 60
Pass. W.skeptic.5's pair is its case, with the revision box, the default for the case as landed, its homes, and the case's "Needed by" (set by the workflow).

### C72 to C74, INDEX lines
Pass, each (weight none). No INDEX line was owed (check-index: no note missing).

## For the coordinator (writer none)

### C75 to C81
Pass, each (the line in owed.md).

### C82, compiler.md:186
- **coverage (the sort).** Its ground names "F-434's rule of work". After C12 and C13, F-434 is merged into F-408, and the rule with its fact stands in F-429, not in F-408 (entries-report.md, "Not in owed.md"). Correction: C82 reads "F-429's rule of work".

### C83 to C101
Pass, each (the line in owed.md).

### C102, the landing's one line
- **coverage (the sort).** It tells him only "P-45's cut clause" as a POSITIONS change. C17 also adds a clause to P-45 (R-1268, R-1269, R-1270), and C17's correction above changes its first clause. Correction: the line names P-45's cut clause, its added clause of three departures, and the first clause's few added words.

### C103 to C105
Pass, each. In C105, the new entry is F-438 if numbered as in the trial.

## Not in owed.md

### Entries writer: the rule of work and its fact from F-434 into F-429, not F-408
Pass. C13 names its fact as F-429's No Duplicates refusal against the library, so F-429 owns it. It is checked under C12.

### Entries writer: F-396's R-1151 moved to the checker's refusals
Pass. R-1151 is a checker refusal ('Right-hand side has type Array1[...]', `ledger.py show 1151`).

### Routing writer: PLAN.md:147, the lead of answer 70, moved with it
Pass. Kind stale. Answer 70 was its only item, so the lead names nothing after the move.

### Routing writer: PLAN.md:60 and :61, "R-1098 by P-182 (review-queue item 616, answered)"
Pass. Kind answered: item 616 reads "Answered 2026-12-07: P-182", and C26 and C63 make the same change.

### Routing writer: review-queue item 621's "Needed by"
Pass. Kind stale. It follows C63's head group.

## The failures of mech-1.md

- record.py apply: FAIL. Cause: `record.apply:36` reads `- merge F-434 into F-408`, with a bullet that the apply grammar refuses, so the whole file is refused and no entry change is applied. It belongs to C13. Correction: drop the `- `.
- queue-check.py: FAIL, "Code generation and the run time" (b) counts 17 and holds 16. Cause: `5316d5a05` moved item 616 out of the theme and left its count. It fails the same on the queue at 85592da64, so this round did not cause it. It belongs to C51 (item 616), which the sort did not list. Correction: count 16.
- words-subset.py on POSITIONS: exit 1, information. The added words are C17's clause on R-1268 to R-1270, judged under C17.
- plan-moves.py: pass, with one PLAN line to look at, PLAN.md:103 (Q-walk, item 91). C35 gives the reason that it stays.
