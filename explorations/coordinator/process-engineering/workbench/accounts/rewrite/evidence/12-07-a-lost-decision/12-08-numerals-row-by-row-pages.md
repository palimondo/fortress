# Numerals and their places, 8 December 2026

## The days, told before the account was opened

**What brought it up.** Climb batch 38b had landed in the night. Its message (b2b2d457, 04:54) named three "decisions that landed" for the curator. Two were about numerals: 637, whether a typed binding's array type fixes the numerals in its literal, and 638, what an untyped `if` with the ends `4` and `5.5` gives. The curator wanted to learn what had landed (ff03a45f, 06:44). The coordinator wrote them into the boot note as open questions, sent scouts, and settled 638 by itself in a message that the curator did not take in (1d9b3fc6, 07:02). He corrected the frame at 07:08 (941314d9).

**637.** The checker refused `g: RR64[3] = [0 1 3]`, and walk bound 0.0, 1.0, 3.0. The coordinator said that "no text settles it", and still recommended walk's way (da61a3ad, 07:16). The curator: "Of course, on 637, the type of the numerals is RR64. There is no rational reading that would say otherwise" (8fbf52db, 07:26); the declaration on the variable "is the fixing the numeral" (3d8e78b9, 07:29). For 638 the compiled path's `4.0` is right, and walk's `4` is a bug; the revised specification says so by name (ae85c943, 07:18). So each path had one bug, under one rule.

**Why nobody had seen it.** The curator asked three times (15b4e13c, b7f8509a, 3d5c1f04). What came out (29338b62, 3219f792, 0ea5d32f):
- P-173, the numerals decision, said that numerals which fix a type parameter take the narrowest default. The specification adds "and no other argument and no expected type". The entry had never held this, from its first writing on 8 November. No consolidation lost it.
- The review of batch 36b filed R-1151 as the curator's question. The planner of batch 38 made it fork T1 with the default "keep open", and the coordinator approved. The Fable review widened the open case and wrote "it decides nothing". Rung, skeptic and post-batch review passed it on.
- Each role checked that the record was accurate. None asked whether the open question was open. He called the case a "failure to apply correct judgement" (99c629b7, 07:34).

**From one row to all cases.** At R-1295, the next row of the same kind, the curator asked whether this must be designed "once and for all, by specifying expected behavior for all combination of cases", and whether it was the myopia of agents without supervision (6b165ccf, 07:46). The answer: no new design is needed, because the rule covers every case. What was missing was one mechanism that applies it, since each rung had fixed only the rows in its brief (7585eff4, 07:47). An audit was sent at once. He put the fixes under his standing go: obvious errors that a landing's review finds go into the next batch, beside its target (3259407e, 07:49; P-180).

**The audit** (725217b4, 08:36; `explorations/reviews/numeral-places-audit-2026-12-08.md`; 49 minutes). It ran 215 cells in 19 forms, with and without an expected type, on both paths. Walk departed in 44, the checker in 45, and compiled runs in 12 more; 32 had no row. The worst was silent: `q: QQ = -0.5` ran compiled as 1/2. The cause: walk, the checker and the specification each list places one by one, so each construct outside a list is a new gap. The checker types a numeral by its own type and converts it afterwards, by a list of shapes. The cure is to pass the expected type down, one rung per path, with one more rung for small fixes. The planned rung of three rows would have left 14 checker cells and 41 walk cells open. Nine walk cells depend on a branch that did not run, and wait until walk has the checker's types. The audit also found that `fortress typecheck` skips the numeral fold, so its verdicts differ from `compile`'s, and a row and a fact had been wrong through it.

**What came of it.**
- P-173 got the condition and the array sentence (`ffa439fb41`, `cd0cbc25bf`), and R-1151 and R-1296 became bugs (`7514cd1961`). The curator had asked why this should wait for run 3 (375c2b82).
- The same test, "is it really open?", was put to the whole review queue: 77 of 102 items left it, 33 of them wrong defaults (20e19bce, 08:58). The batch agents' briefs then got the question whether two defensible answers remain (e60fda77, 262053c2).
- The audit's 16 draft rows were filed as R-1316 to R-1331 (de19d086). R-1323 was already fixed when it was filed: it had been measured on the tree before batch 38c, and nobody ran it again (d0a7bc8c, 16:47).
- The planner of batch 39 left the numerals out, because the coordinator's brief named only the seven walls. The coordinator noticed at 20:43 (e08d8ed9), and they became the rungs N, W and B of run 2 (64f6e4c4, 21:19).
- They landed on 9 December in batch 39b. N closed ten rows, W thirteen, and B closed `typecheck`'s missing fold. Walk's half of the tuple assignment and one `if` beside a typed value stayed open (`batch-39b-review.md`).

**What I would hand to a colleague.** When a second row of the same kind turns up, write down the rule and run the whole matrix before fixing a row. Before a question goes to the curator, read the source behind the record's sentence, and ask whether two answers can be defended. Rerun a draft row on the tree on which it is filed.

## The account, held against these days

The account tells one part of the day: the curator's question of 07:46, the audit, and what it found. I checked its numbers against the audit, the worker's report and the talk, and they are right: 215 cases, 44 and 57 wrong, 32 without a row, 39 of 45 and 30 of 44 closed, 14 and 41 left by the planned rung, 50 minutes, 0.58M tokens.

**1. What it says is open was refuted the next day.** It says that nine wrong cases of the interpreter "cannot be closed by its rung", and wait until the interpreter runs the checker first. Two things stand against this.
- The audit named a second way, a pass over the program's tree before it runs, and advised against it. The account leaves this out, and turns advice into an impossibility.
- On 9 December rung W closed eight of the nine. It reads the results of an `if` from the tree where the evaluator meets it, and gives the narrowest default when all of them are numerals. Only `if c then 1 else k end` with a typed `k` stayed open (R-1317). In all, 40 of the 44 walk cases then gave the rule's answer (`explorations/compile-ladder/rung-walk-numeral-places/REPORT.md`, lines 125 to 135 and 184).

A reader with a like case in the interpreter would leave it alone for a reason that did not hold. "Nothing was built yet" is true of the day, but the account doesn't say that all three rungs landed a day later. For the reader of months later, the proof that the method worked is missing.

**2. The first half of the matter is missing, and with it one of the causes.** The question of 07:46 did not come from `[k 2 3]` alone. For 40 minutes the talk had been about `g: RR64[3] = [0 1 3]`, which the checker refused, and which six steps had carried on as an open question for the curator. The curator settled it at 07:26 and 07:29. The account's `matter` begins after that, so it reads as if the curator met the broken rule first in `[k 2 3]`.

The missing cause is that P-173 lacked the specification's condition "no other argument and no expected type", so that workers who read only the entry did not see the answer. The coordinator names this in 7585eff4, the very message on which the account's `why` stands. The account keeps the two other causes, the lists in the code and the batches made to close rows. Another account may tell why the question stayed open, since it is a matter of its own. I did not look, as the brief forbids it. Even so, one sentence here is needed: the record's wording of the rule was incomplete, and it was repaired before the audit began. Without it, the next worker trusts the entry and doesn't open the source behind it.

**3. The curator's decision is missing.** At 07:49 the curator put these fixes under a standing go: an obvious error that a landing's review finds goes into the next batch, beside its target (3259407e, P-180). The account says only that the three rungs "went into the plan of climb batch 39". A reader doesn't learn that no question was needed, which is what they would have to know in the like case.

**4. Two slips on the way from the audit to the work are missing.** Both would help somebody who does such an audit again.
- The coordinator's brief for batch 39 named only the seven walls, so the planner left the numerals out. The coordinator noticed at 20:43, and the rungs came back at 21:19. The account cites the message of 21:19 as a source and doesn't say what it repaired.
- The draft rows were filed two hours after they were measured, on a tree that had changed meanwhile. R-1323 was already fixed when it was filed, and a later probe had to find that out.

**5. A small error.** "Five commits had each added one" kind of expression: by the audit's own list, `bdee2a4c65` added three and `d3095ca77f` two. It changes nothing in the lesson.

**What it has better than my page.** It describes the method so that it can be done again: every kind of expression with a declared type and without one, a small program for each, what each path gives beside what the rule gives, a row for each wrong case, then the cause from the code and the price against the repairs row by row. It tells of the two cases in which the words of the rule and its intent part, and who settled them; I had left these out. It says which of the 12 compiled failures the rungs would not close. It also says honestly that no rule came of the audit for when such a table is due. Nothing in it is foreign to the day's matter.

## The three answers

**Would somebody who was there find the days again?** They would find the audit and the question that set it off. They would not find the morning around it: the refused `[0 1 3]`, the curator's anger over a question that was none, and the condition missing from P-173.

**What would somebody with the like work do differently?** At the third or fourth row of one kind they would have the whole table made before they plan a rung, and they could brief the worker from this account. That is worth much. But they would also take the nine interpreter cases for impossible without the checker, and they would not be warned to rerun the draft rows or to see that the fixes reach the planner's brief.

**Grade: 3.** The core is right, clear and usable, and its numbers hold. The false "cannot be closed", the missing outcome and the missing cause in P-173 have to be mended.

**What in its build brought this about.** The account stands on four messages of the coordinator and one of the curator. The coordinator's summary of 08:36 says that nine cases "wait", without the audit's second way, and the account took this over and sharpened it, though it names the audit under `docs`. It ends with its day, so `open` holds what was open that evening, and nobody looked whether the next days had closed it. And it begins at the message in which the curator asked the large question, so what led to that question fell outside.
