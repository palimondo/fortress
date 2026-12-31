# 8 December 2026: a row that was fixed before it was filed, and a wall that was no wall

## The days, read before the account

**What brought it up.** On the afternoon of 8 December the curator wanted the rest of the week's quota used (about 21%) before the reset. Climb batch 39 had no planner yet, and the curator had said not to be asked for its launch again. So at 16:05 UTC the coordinator started owed work that needed no go (`7b1d4c43-e3b1`). One of these workers was an Opus probe of three owed points of the gap ledger (agent `a3f89d056780b0a83`): the "new row" for two generic `^T` declarations imported from an api, which batch 39 was to have as a target; R-1323; and a reproducer for the export check's generic cover (C151).

**What it found** (16:23, `f03c8ca9-1365`; commit `48e9c5919e`; report `explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md`).
- The `^T` pair is no defect. The compiled ladder's script ran `fortress compile` on the program alone, so the component behind the imported api, `LadderT`, had no jar. With that component compiled, or with `fortress link`, the program runs as walk does with the verifier off. With it on, it stops at the known matrix-load wall, R-1054. The target was dropped.
- R-1323 (walk refuses `t: (RR64[2], ZZ32) = ([1 2], 3)`) is closed: climb batch 38c's rung E had fixed it (`d371fc0b91`).
- Three real gaps came out beside these: R-1332 and R-1333 from the cover, and R-1334, the compiled checker's refusal of the same tuple.

**The curator's question** (16:46, `fd681e6e-d667`). The curator quoted the two points and asked: if batch 38c fixed it, why did its landing not close the row? What was the transpose point, how did it come to need a check, and was the boot note, a fact or another part of the record misleading? "There is some process gap here, or something."

**The answer** (16:47, `d0a7bc8c-d71d`): stale evidence had entered the record unchecked, in two ways.
- *R-1323.* The numerals audit, launched at 07:47, ran on batch 38c's base code. Rung E committed the fix at 08:20 on the batch's branch, when no row existed to close. The batch landed at 09:30. At 09:48 the audit's draft rows were filed on `main` (`997e7f2ed6`), which now held the fix, and nobody ran them again. The coordinator called this its own fault; the brief of the filing worker (`af02c6392d8ae3106`) indeed says only to file each draft. The landing workflow then noticed that the row looked fixed, since rung E's skeptic had run the very case. It may not change a row's status without a run, so it left a probe owed. That part of the process worked.
- *The `^T` pair.* The first ladder run, on 30 November, met 'Unable to read serialized data … recommend you delete the Fortress bytecode cache and relink'. That is R-537's message, and the note classed the failure as "R-537's kind" by the message alone. The rerun of 8 December used the same script and repeated it. PLAN took it over, and at 13:10 (`fa029b04-62a8`) the coordinator called it "a defect too", moved it from phase 5 into batch 39's target and promised a row, while admitting in the same message that it had repeated PLAN's line on R-1173 unchecked. The boot note only repeated the ladder's note.

**One correction to what was said afterwards.** The wrong class stood for eight days in the ladder's note. In PLAN it stood by name for less than a day: it came in with the consolidation of 7 December, 18:48 (`394fac7795`), and went out on 8 December, 16:41 (`503a3f801a`). The skill's source note, and today's `road.md`, say eight days in PLAN.

**What came of it, the same day.**
- The ladder's script links instead of compiling (`1a06e1754e`, 16:49).
- Two rules, after a cold read with eleven flags, all kept (`979ac74797`, 16:57; told to the curator at 17:11, `96f13ae0-f15d`). In `fortress-repo`, `records.md`: before a draft row is added, its reproducer is run on the tree as it stands, unless the report shows that run. In the coordinator skill, `road.md`: before a failure goes into PLAN as a wall or into a batch's target, a probe reduces it to its cause, which is a row of its own, a known row whose gap the reduced program shows, or a fault of the run, which is no wall. "A message like a known row's message is not a cause."
- A third rule landed with them, on a worker's report in its final message. It came from the harness's refusal of report files and is another topic.
- Batch 39's planner was briefed in the evening without the `^T` target.

The curator did not come back to the subject on that day; I found no answer to the explanation. Both rules still stand in the skills, reworded on 25 December. The first was widened on 30 December to the parts of a divided row (`eedd705b97`).

## The account held against them

The account and my page tell the same two stories, with the same causes, the same order and the same result. I checked its particular claims against the briefs, reports, commits and messages. Nothing that it says of 8 December turned out wrong. The differences, weightiest first:

1. **Its `open` part is out of date, and reads as if it held today.** It says of the repaired `RR64[2]` case: "was seen only in runs: the test that stands in the suite has `ZZ32[2]`". That was true on 8 December. Since 9 December the test holds the `RR64[2]` case too (`0bd4e6a5ba`, `ProjectFortress/tests/TypedTupleArrayLiteralWalk.fss`, line 8). The same day R-1332, R-1333 and R-1334 were fixed (`412121e44a`, `c27be39363`, `ea661910b2`), while the account leaves them at "went into PLAN". Somebody who reads this months later could write a test that exists, or take three closed gaps for open. The ledger's line for R-1323 has the same old sentence, so looking there does not correct it.

2. **It has the right date for the wall's entry into PLAN, but does not say that the skills have another.** The account says that the ladder's note named the failure on 30 November and that PLAN took it over on 7 December. This is right: the commits show it in PLAN by name from 7 December, 18:48, to 8 December, 16:41. `road.md`, line 17, tells the same case as "the obstacle stood in PLAN for eight days", and `sources.md`, line 738, says the same. The coordinator's words to the curator were only that nobody had checked it in eight days. A reader who has both the skill and the account meets a contradiction and cannot tell which is right. One clause would settle it.

3. **It leaves out, for the first ladder run, that the failure showed only with the bytecode verifier off.** "Rung 33b died with 'Unable to read serialized data'" sounds like an ordinary run. In an ordinary run the rung stopped at R-1054, and this failure lay behind it; both ladder notes say so. The condition comes only later, in the probe's part. The effect is small: the failure looks more visible than it was.

4. **The second story takes a little patience.** A reader learns only in the fourth paragraph of the course what the ladder and a wall are, although `matter` already speaks of the failure. The paragraph on the workers who bring FACTS in line is the hardest to follow, since neither the entry (F-368) nor the list (`owed.md`, C10) is named. The commits and documents at the end make up for part of this.

**What it has better than mine.**
- It tells what the stale row did in the hour and a half after it was filed: the landing's list of corrections used it against a true sentence of FACTS, and the writer of the entry caught this by comparing the audit's commit with the skeptic's runs. I had only that the landing left a probe owed. This is the best evidence of what a stale row costs, and of how one is recognised.
- It gives what each worker was asked. The audit was to draft and not to file, the filing worker to add, the ladder's worker to name walls by rows and not to look for causes. The probe was to reduce first, "and that order brought the answer". This shows where the check could have stood, and somebody who writes a brief can use it.
- It says why the first wording of each rule would have failed, in its own case or in the next one. I had only the number of the cold read's flags.
- It shows the first rule's practice at work the same night, on three drafts (`8def37eda6`). I had missed this.
- It names F-449, the entry on `fortress compile` against `fortress link`.

**What is not of this matter.** Almost nothing. The third rule that landed with the two, on a worker's report file, is rightly left out. The account says "two rules" and does not mention it, which is no loss.

## The three things

**Would somebody who was there find the days again?** Yes. The curator's question stands in its substance, the hours are right, the coordinator's own mistake of 13:10 is told plainly, and so is the fact that the landing had done its part. The curator's tone, "massively confused", is gone, but the question behind it is kept.

**What would somebody with the like work do differently?** They would run a draft's program on the present tree before filing it. They would not take a familiar message for a known cause. In a brief for a failure without a row they would ask for the smallest program before the row. They would look for a fault of the script itself, and for a component that `fortress compile` left out. The skills give the first two rules already; the account adds how the errors came about, and the point about the brief.

**Grade: 4.** It is accurate, whole and readable. What keeps it from 5 is the `open` part, which needs one or two sentences changed, and the missing word on the skills' "eight days".

**What in its making brought this about.** The account closes on its last day and writes its `open` part in the present tense, as if nothing came after. Nobody looked at what stands in the tree now for the things that it leaves open. A look at each named row and test on the day of writing, or a date in the sentence ("on 8 December no test held it"), would prevent this. The contradiction with the skill went unnoticed for a similar reason: the account was checked against the days, and not against the rule in the skill that tells the same case.
