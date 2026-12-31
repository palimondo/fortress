# Two stale points before climb batch 39: R-1323 and the two generic `^T` (8 December)

## The days, before the account was opened

**What brought it up.** Climb batch 38c had landed at 09:30 UTC, and batch 39 waited for the curator's word. Two loose points stood beside its target.

- *The `^T` pair.* The compiled ladder is 53 small programs on the way to microGPT. Its first run, on 30 November (`plan-38/probes/ladder.md`, wall 12), saw rung 33b die with 'Unable to read serialized data … relink' and called it "R-537's kind", because R-537 has the same message. The rerun of 8 December (`d47293ff7c`) saw it again. Its note already said that R-537 does not fit the pair and that no row names it. The coordinator reported it as a wall without a row, "I owe a row for it" (`121047e2-f598`, 12:40). At 13:10 the curator objected to another wall's being left to phase 5. The coordinator then moved this one along with it, as "a defect too", into batch 39's proposed target (`fa029b04-62a8`).
- *R-1323.* Walk refused `t: (RR64[2], ZZ32) = ([1 2], 3)`. The numerals audit had measured this on batch 38c's base. Rung E of that batch repaired it at 08:20 (`d371fc0b91`). The audit's sixteen draft rows were filed on `main` at 09:48, after the landing, with no new run (`997e7f2ed6`, `de19d086-e270`). The landing workflow noticed that the row looked fixed and left a probe owed (`climb-batch-38c/record-landing/diff.md:74`).

**How it went on.** At 16:03 the curator wanted the weekly quota used up (`49b38a4c-3f18`). The coordinator started three workers on owed work that needed no go. One was a probe for "three owed ledger gaps": these two and the export check's generic cover (`7b1d4c43-e3b1`). Its brief told it to file a row for the `^T` pair, but also to reduce the program first. The probe came back at 16:21 (`f03c8ca9-1365`, report in `plan-39/probes/owed-rows/REPORT.md`):

- The `^T` pair is no defect. The ladder's script compiled only the program and never the component behind the imported api, so that component had no jar, and "relink" was meant literally. With `LadderT` compiled, the rung runs with the verifier off, and with it on stops at R-1054, the known matrix wall. Batch 39 lost that target.
- R-1323 is closed by rung E's commit. The compiled checker still refuses the same line, which became R-1334. The third gap became R-1332 and R-1333.

**The curator's question.** At 16:46 the curator quoted the two results (`fd681e6e-d667`): why did the landing of 38c not close the row, why had it to be done by hand, how did the transpose come to need a check, was the boot note or FACTS misleading? "There is some process gap here, or something." The coordinator answered with a timeline for each (`d0a7bc8c-d71d`): "Both came from stale evidence entering the record unchecked." The rung could not close a row that did not exist yet, and the row was stale when it was filed. The ladder's guess from a message had gone on into PLAN and the boot note, and no step on that way asked for a reproducer.

One detail of that answer is not borne out. It reads as if PLAN had carried the wall for eight days, and the skills' source note says so. The ladder's note is eight days old, but PLAN first names the pair in the consolidation of 7 December, 18:48 (`394fac7795`); the versions of 4 December and of earlier on the 7th have neither the pair nor the ladder's note.

**What came of it.**

- The ladder script links instead of compiling (`1a06e1754e`, `33914d0a-fe53`). F-449 states the difference between `fortress compile` and `fortress link`. PLAN dropped the wall (`503a3f801a`).
- Two rules landed after a cold read with eleven flags (`979ac74797`, `41a66589-d4bf`). A draft row's reproducer is run on the present tree before the row is filed. A failure goes into PLAN or a batch's target only when a probe has reduced it to its cause; a like message is no cause, and a slip of the run is no wall. Both stand in the skills today in other words (`records.md:141`, `road.md:17`). A third rule of the same landing, that an Agent-tool worker gives its report in its final message, came from the harness's refusal of the probe's report file, not from this question.
- The last word on the topic is the notice with the pages (`96f13ae0-f15d`, 17:11). I found no reply of the curator's to the explanation itself.

## The account held against the days

I checked the account against the messages, the commits, the briefs and the reports. I found no false statement of weight. What follows is in order of weight.

**What it lacks**

1. *It never says what the two points were about.* The row is "R-1323" and the wall is "one of them died with a message". The account does not say that the row was walk's refusal of an array literal inside a typed tuple, `t: (RR64[2], ZZ32) = ([1 2], 3)`, nor that the wall was the two generic `^T` declarations imported from an api (rung 33b). The curator's word for it was "the transpose point" (`fd681e6e-d667`). Somebody who was there looks for these words, and somebody who meets either subject again does not find the account by them. One clause for each would do.
2. *The second run of the ladder did more than repeat the first.* Its note says in so many words that R-537's description does not fit this pair and that no row names it (`plan-39/probes/ladder.md:152`). The coordinator took from this that a row was owed, and at 13:10, three hours before the probe, called it "a defect too" (`fa029b04-62a8`). The account says only that the run "repeated it". So the reader misses the most useful moment: the likeness to the known row had already been doubted in writing, and the doubt led to the promise of a row and not to a look at the cause.
3. *What was left open is not told.* The row was closed for the interpreter only. The compiled checker still refuses the same line, and the same probe filed that as R-1334. A reader of "the row was closed" can take the whole program for repaired.

**What it has a little wrong**

4. "With that component compiled the program ran as under the interpreter, up to another wall that was known" joins two runs in one. With the verifier off it ran to its end; with it on it stopped at R-1054 (the probe's report, section 1). The coordinator's message has the same blur. It changes little for either reader.

**What it has better than my page**

- It tells why the filing worker did not notice: its brief said to file each draft and to change one only where the tool refuses it. I confirmed this in the brief of `af02c6392d8ae3106`; I had not looked there.
- It tells that the rung's skeptic had run the very same program on the old and the new code that morning, so the answer already lay in a report when the row was filed. My page has only that the landing noticed the row.
- It shows the first rule at work the same evening, with three drafts run again before filing. The brief and the report of `a93feb34ce7e2175c` bear it out: one went into R-24, two became R-1346 and R-1347. My page ends too early for this.
- It dates PLAN's part rightly to 7 December, where the coordinator's answer and the skills' source note read as if PLAN had held the wall for eight days.

It has nothing that is foreign to these days' matter. It rightly leaves out the third rule of the same landing, on workers' reports, which has another cause.

## The three things

**Would somebody who was there find the days again?** Yes, once they have read as far as "wrong": the curator's question, the timeline of the row and the unlinked component are all there and true. They would recognise it sooner if the transpose were named.

**What would somebody with the like work do differently?** They would run a drafted row's program on the present tree before filing it, and look in the reports of the batch just landed for a run of the same program. They would have a failure reduced to its cause before planning against it, and would think of the script that ran it as a possible cause. The account gives the reason with each rule, so it can be carried over to other cases.

**Grade: 4.** The additions under 1 to 3 are a sentence or a clause each.

**What in the way it is built brought the shortfall about.** The account is told as a lesson about stale evidence, and what does not serve the lesson was generalised away: the subjects of the two points, and the remaining defect. Its fields also cut each of the two stories into three pieces, "wrong", "why" and "done", so the reader has to join the row's story and the wall's story again. The statement that the second run "repeated" the first comes from the coordinator's own answer (`d0a7bc8c-d71d`), which is the source given for "wrong"; the ladder's second note is not among the account's documents.
