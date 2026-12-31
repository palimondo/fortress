<!-- Why bugs of ours that were known landed all the same, followed question by question for the new form of the ledger study's report, 30 December 2026. Who chose it: the worker or the skeptic who found the hole, row by row, by a rule of the skill that says how a deferred defect is recorded and not who may defer it, on which ground and until when. The curator was never asked: on 19 September the question was about tests. In 35 of 62 rows the case failed in the same way before the change, in 8 the program was better off before it. The reasons given: the section, the size of the repair, an open question, or none. The rule stayed the same while the aim changed five times. -->

# Known when it landed

**The trigger.** The report: "79 of our 182 open bugs were known when the change that wrote them landed."

**The answer in short.** It holds for the number, and not for what it suggests.

- **We seldom landed something worse than before.** Mostly a repair came out narrower than the gap, and the case that it left had failed in the same way before.
- **Nobody chose this as a way of working.** Whoever found the hole decided alone, row by row. Our rule says how a deferred defect is recorded. It never says who may defer one, on which ground, or until when.
- **You were never asked.** On 19 September the question put to you was about tests. I told you tonight that you had said yes to letting a defect wait in a row. That was wrong.

The cause that can be changed is that rule. Dates are UTC, "I" is the coordinator, and a row's sorting below is one reader's, by the words of the reports. No row was judged anew.

## 1. Did we make things worse, and know it?

I followed the 62 of the 79 rows whose rung is in climb batches 12 to 46. The other 17 are from before batch 11.

- **The same before and after: 35.** The report or the judge says that the case failed, or was let through, on the code before the change too. "On the base and the head alike" (R-1164), "each alike on da7e3d7eb" (R-1270).
- **Nothing to compare: 11.** The rung built something new, and this form was missing in it (R-682, R-755, R-805, R-1297).
- **Worse than before: 8.** R-729, R-754, R-756, R-773, R-867, R-893, R-1131, R-1736. An example: the interpreter used to refuse an object that extends a self-typed trait at a wrong type. Since rung W of batch 26 it loads, and a call quietly runs one of two methods. The skeptic wrote: "a loud refusal turned into a quiet value, against the specification. Not fixed here" (R-893).
- **Can't tell from the reports: 2** (R-787, R-1727).
- **Not known at the landing, or not as this case: 6.** R-1850 was found after the push. R-999, R-1214, R-1221, R-1228 and R-1232 were split out of wider rows later.

That the faulty line is ours stands in all of them. What falls is the picture of a rung that brings in a bug and lands it knowingly. That happened about eight times.

*Why the next question:* mostly the repair stopped short. So who said that it may stop there?

## 2. Who decided that the hole stays?

**The one who found it, alone.** For the 79 rows that is the skeptic 42 times and the worker 34 times.

- Every report has a list in which each defect gets one of three "homes": mended, a test that is expected to fail, or a row. The prompts asked worker and skeptic for it until 23 December, and the role files after that say "The defects found have a home": "Every defect you measure gets one of the three homes of the skill's tests-writing.md, and REPORT.md says which and why."
- A judge ruled on the hole in some four of the 56 cases (R-693, R-754, R-1294, R-1456). He is called only for a contested repair, a refusal, a finding in the merged tree or a red gate. A hole with a row is none of these.
- At least five were marked as questions for you (R-683, R-754, R-1044, R-1131, R-1469).
- A script put the rows into the ledger when the rungs were merged.

*Why the next:* the finder needs a ground. Which did they give?

## 3. With which reasons?

For the 56 rows that were known one by one:

- **It lies outside the section: 15.** The files, the steps or a ruling of the batch's plan don't name it. R-805, R-864, R-867, R-893, R-1044, R-1164, R-1294, R-1312, R-1369, R-1408, R-1465, R-1538, R-1571, R-1579, R-1580.
- **The repair is larger, or another one has to come first: 13.** R-693, R-716, R-1007, R-1009, R-1131, R-1390, R-1438, R-1445, R-1647, R-1716, R-1722, R-1736, R-1807.
- **The specification leaves it open: 7.** R-682, R-683, R-729, R-754, R-756, R-1015, R-1469.
- **None: 21.** The report names the test and the row, and often adds that the defect is "none of the change" or "the same on the base". R-665, R-717, R-725, R-755, R-773, R-779, R-787, R-806, R-813, R-956, R-1012, R-1018, R-1086, R-1114, R-1270, R-1291, R-1297, R-1308, R-1456, R-1727, R-1820.

In what I read, nobody weighed the hole against the goal, or said what waiting would cost.

**Often the finder did what the prompt said.** Batch 38c, a check that a type may not extend a value trait. The skeptic saw that it passes over objects written as an expression: "Fork C1 names declared types, so I file it and do not fix it" (R-1312). Batch 38b, a judge: "The skeptic did what X3 asks: it narrowed the fix and filed the remainder" (R-1294). Batch 40b: the repair's reach "is the count stage's, which a skeptic does not run after a fix" (R-1438). The prompt forbade him that run.

*Why the next:* since 8 October the skeptic had to mend what he finds. Why didn't that hold?

## 4. Which sentence let the hole through?

Two sentences stood side by side in the skeptic's prompt, from 8 October to 23 December:

- "A defect of the change: it is wrong, or **incomplete**, a sibling site its own repair owes … Fix it, test first."
- Under "A correction": "a home-2 or home-3 test, a ledger row … Make it, and commit it."

By the first, a repair that stops short is his to mend. By the second, writing it down is also a proper end. Nothing says which one holds when. So "not a defect of the change" became the test, and what had failed before counted as not ours.

He did mend most: by the study he found some 220 of our bugs, and about 71 stayed as rows.

From 29 November the plan added a narrower one (batch 37, fork X3): a row whose fix "reaches past the function its section names" is reported, not mended. Ten of the 15 "outside the section" are from after it.

*Why the next:* the homes come from the skill. What was that rule for, and who agreed to it?

## 5. Where does "it is deferred" come from?

**From a proposal about tests.**

- 19 September: skeptics had measured 22 bugs, and two had a test in the suite. I proposed that each repaired one gets a test. "A defect deferred to a ledger row gets a probe file only" stood in it as a half sentence (`653cbf40`). Your answer: "One, yes", and "I'm not sure whether I am seeing all the consequences" (`73c26132`).
- After a review I sent the amended set. You: "this is a wall of text that I cannot absorb" (`d18ec6b7`). Then the plain version: "If the bug is not fixed but the spec says what the right answer is, the worker adds a test that is expected to fail" (`893e4b94`). You: "I am not reading this, but go" (`34534a08`).
- That evening it became the three homes (`a0fcf0a966`). The first text still warned: the third home "is here because the specification is silent, not because it was easier". By 10 October the skill's text no longer had that.

The rule sorts by how clear the specification is. Whether a defect may wait, it takes for granted: "It is deferred". Nobody is named who defers.

On 24 November you asked: "Why aren't we fixing things as we go?" (`c7bf1876`). I answered with the planning and the skill writer (`dd0c078c`), and did not name this rule.

*Why the next:* a rule from the climb can be right for the climb. What did it buy then, and what later?

## 6. What did it buy, and did it stop when its reason ended?

By the aim of the time when the rung landed, the 79 rows:

- **Before batch 11: 17.** Not followed here.
- **Batches 12 to 33b, until 18 November: 33.** The way to one library and microGPT. For these, leaving a neighbour alone was cheap and kept the rung on its way. An example: rung C of batch 32 freed line 43 of the model, and filed nine rows for what it didn't reach.
- **Batches 36 to 37b, clean up as we go: 3.** In batch 36 the skeptic quoted your order, "a defect is fixed, not only recorded", and still left R-1131: "larger than a repair round".
- **Batches 38 to 41, back to the path: 14.**
- **Batches 42 to 46, the consolidation: 12,** one of them found after the push.

**What it bought:** the price of a repair was measured once, 146,000 to 166,000 tokens for a row (batch 38). So the 50 rows from before 23 November saved some 8 million tokens, less than one batch. Whether they would have held up the path, no source says.

**Many came back.** Of some 183 such holes, closed rows included, 79 are still open. So about 100 were mended later (70 to 150, by the sample).

**In the consolidation the reasons are the same as in the climb:** the section doesn't name it (R-1571, R-1579, R-1580), or another repair comes first (R-1647, R-1716, R-1722). The aim had changed, and the sentences by which a hole may stay had not. The skill's rewrite of 25 December put "a repair comes first" before the three homes. The role files say since 28 December: "One that stays gets its row too." Neither asks for a ground.

*Why it ends here:* the next question would be how the rule should read, and that is a remedy.

## The cause

**No text of ours ever asked whether a known hole may stay.** The rule for recording it was taken as the leave to let it stay. The finder decided, nobody after him looked, no term was set, and when the aim changed, nothing ended.

The plans tightened it: a section names files, steps and rows, and what lies next to them is "not in my section" (`../what-a-rung-gets.md`, and `../../../prompt-layers-2026-12-30/evidence/the-two-sentences.md`).

## What the sources don't say

- What a skeptic thought when he left a hole. The transcripts that I opened (R-1312, R-1369, R-1579) hold his calls and no thought, so the reasons are those of the reports.
- Whether a hole that was left ever held up the path to microGPT.
- Why the first text's warning, "not because it was easier", left the rule.
- The 17 rows from before batch 11 have other reports and other prompts.
