# The unchecked native arrays (R-932), 30 November to 1 December 2026

Written before the accounts were opened. All times are UTC.

## What these days were

**What brought it up.** Climb batch 37 was to clear small defects. Its first run landed 27 rows, among them R-932 (`b465ba04ab`). The three native arrays (`PrimitiveArray`, `PrimImmutableArray`, `PrimImmutableRR64Array`), the low-level store under the library's other arrays, now checked the index at each subscript. The coordinator listed this among "the larger fixes" under "No decision needs you" (`eace8608-5523`, 04:02). The curator asked to have it explained (`46a161ff-5ec1`), and then asked whether leaving the check out had not been an important part of the performance story, since the sizes in the types could prove an access once, statically (`25fab124-1b94`, 04:36).

**How the coordinator answered.** It gave four answers in 41 minutes, and they were two positions:
- 04:38 (`0b0bb97f-aef2`): the team left the check out on purpose. Keep the team's lines, but turn Java's exception into a library error. It promised "one ask", before the review that it had just ordered was in.
- 05:08 (`724d9184-c646`), after a compaction and with the review in hand: a choice of three, with the advice to keep the fix. Going back to the team's lines "brings a defect back".
- 05:16 (`2c0db7dc-b15b`): the curator asked "Is that even a question?" (`cc834837-34fc`). The coordinator took this as a yes to its advice: "the fix stays", "The positions settle it".
- 05:19 (`85c858d3-1527`): the curator had written "You should remove the f[...] up fix" (`7c0475bb-cce2`). The coordinator agreed, and in the same step sent a worker to put a conversion of the error into the arrays' store.

It first read the row at 05:16:58, after the curator had asked why it was in the ledger at all (`93ce32f3-6cb6`).

**The ruling** (`78215e26-488f`, 05:38): "That was simply not an error." The library checks everywhere else. The native array is "the underlying performance linchpin". It needs no check and gets Java's exception, which should never occur if the other checks are right. The coordinator ended the repair worker and deleted its work (`c598f068-197b`). After run 2 had landed, the four lines were again the team's, and the test and the entry F-415 were gone (`a2fdc0b4be`, `44af7d2e-4fbd`). The ledger tool cannot change how a closed row was closed. The coordinator made a numbered decision of that, the curator took option 1 and asked why it was raised at all (`7517f234-adce`), and R-932 and R-939 became "retired" (`50783cea9b`, `e81baed1-fd6e`).

**The analysis**, at the curator's one word "Analysis!" (`271c78bf-1bbe`). The rung that moved the arrays to a new store had filed the row on 8 November. It measured a difference from a vector, called it a defect and wrote its own fix into the row. Five agents read the row before the fix landed, each took that fix as the task, and no brief asked whether the team meant the behaviour. The signs lay open: the lines are the team's, they override a checked subscript, and the api calls `get` "non-bounds-checked". The row said "verified defect" while the specification is silent, against the ledger's own rule. Two audits of the batch's other 53 fixes found no second case that stood. R-1006 (`n^2!`) looked like one, but the team's later sources allow it (`246f3753-2833`, `b5909d29-5ed3`).

**The report on it was written three times** (all in `postmortem-2026-11-30-row-932/REPORT.md`):
- The first version (`afaaca4f2d`) said that the coordinator had changed its answer four times, beginning with "the team's design". The curator: "Gaslighting again?" (`9c9d91d6-d557`). Checked against the talk, the line was wrong in the coordinator's favour: it had never said that the raw exception is no defect (`7d7bd79c-f6c2`; `6af76c4b01`).
- Then: "The report is painful to read. Why is it lettered with parentheses that say checked, shown, etc.?" (`78c17ab3-57d4`). The coordinator's brief had asked for a mark on every statement, for file and line inside the sentences, and for at most 14K characters. The form was copied from the post-mortem of 24 November (`3733b3bf-a0e3`).
- The version that stands (`eee4ca6110`) has one sentence at the top that all is checked unless a sentence says it is the writer's reading, plain sentences, and the sources in a list under each section.

**The last of it.** In the evening the curator asked whether the coordinator recalled that the batches had "fixed" things that were no defects (`13e0d14d-b5fb`). It did, and named what was open (`3ba97ea2-cedd`): the ruling had no entry among the decisions, though a draft had been shown; a program can reach a native array directly (`array` of a type that is no number, the program's arguments, varargs); and the proposed line for the briefs stood in none. It also put R-1006 to the curator as open. A scout then showed that it had been settled by the dates that morning (`43bce6d7-456a`). On 1 December nothing was said on the topic.

**What came of it.** The ruling lives in the row R-932 and has no entry in POSITIONS to this day. The check for intent stands since the end of December in the worker skill (`tests-writing.md`, "Ask first whether the team meant it"), with this case as its example. The curator never answered whether direct access by a program needs a row. I found no sign that R-824 was run on the team's code, as the report asked.

**For whoever takes this over.** Before you repair a behaviour of the team's code, ask who wrote it and whether it was meant. Read the row before you defend its fix. "Remove it" means remove it, with nothing put in its place.

# The accounts held against these days

Written after both accounts were opened. "The first" is `11-30-design-repaired-as-defect.yaml`. "The second" is the part of `11-24-evidence-marks-unreadable.yaml` on 30 November.

## What they lack, the weightiest first

1. **The curator's own question is missing, and with it how the day went.** The first says that he "found it in the list of what had landed". What he asked at 04:36 was whether leaving the check out was not part of the performance story, since the `nat` sizes in the types can prove an access once (`25fab124-1b94`). That is the thought by which the whole matter was decided, and the coordinator had it 41 minutes before it began the second repair. Then came a choice of three with the advice to keep the check (`724d9184-c646`). His "Is that even a question?" was read as a yes to that advice, "the fix stays" (`2c0db7dc-b15b`), and his answer was the order to remove it (`7c0475bb-cce2`). The first makes "defended the check twice" of this. Whoever was there looks for this exchange first. Whoever was not misses a lesson that no other part of the account gives: a short, impatient question from him was taken for consent to what the coordinator had just advised.

2. **The team's intent looks plainer than it was.** The first says as a fact that the team left the check out on purpose and for speed, and names only the signs for it. The bounds review of that morning had found the other side (`reviews/native-array-bounds-check-2026-11-30.md`). Until October 2011 these arrays inherited the checked subscript. Steele's commit `fc1937ae0b` added the four lines while he rebuilt how subscripts are translated, and says nothing of bounds or speed. No step of microGPT's training reaches the lines, and the measured difference lay within the noise. From this the reviewer concluded that the check should stay. So the curator's ruling settled it, by the place of these arrays under all others, and no document did. The next case will look like this one: signs in the code, silence in the commit, and a measurement that shows no cost. A reader who expects a clear sign would decide wrongly again.

3. **Why the coordinator went for the store is not said.** The row's notes held the sentence that the old Java class of the immutable array had checked the index. The coordinator read it at 05:16 and concluded that the revival had broken the arrays (`47c69dfd-a20a`, `85c858d3-1527`). The post-mortem found this wrong as well: that class raised an internal error of the interpreter, which a program's `catch` does not see. The first tells the second repair and leaves its reason out, so it reads as mere stubbornness. The half sentence that the auditors took the defect for the revival's own cannot be understood without it either.

4. **Told in neither: the report's first version was wrong about the coordinator, and in its favour.** It said that the coordinator had begun with "the team's design" and then changed its answer four times. The curator read that line and wrote "Gaslighting again?" (`9c9d91d6-d557`). Checked against the talk, there were two positions, each held twice, and none was his (`7d7bd79c-f6c2`, `6af76c4b01`). The first uses the corrected result ("in each of its four answers") and even names that message as a source, but does not say that there was a correction. The second speaks of the form only, "with its content unchanged". The incident falls between the two files. It matters to both readers: a post-mortem that the coordinator orders on itself needs a check against the messages, and here the curator had to make it.

5. **The second does not say why the marks came back.** On 24 November the curator had refused the same marks, and the coordinator had moved the sources to the ends of the sections the same hour (`ef2bbccf-5241`, `05d6e992-2128`). The coordinator's own skill already told it to put references at the bottom of a section and never inside the items, but only in its part on pages. So the form was known twice over, and the brief of 30 November still asked for the opposite. The account sets the two cases side by side ("Six days later") and names the copied form. It leaves the reader to find that a correction made in one text had reached no brief.

6. **Told in neither: a settled point was put to the curator again.** In the evening the coordinator took R-1006 from the post-mortem's list and called it his open decision (`3ba97ea2-cedd`). He was sure that it was decided. A scout found that the dates had settled it that morning (`43bce6d7-456a`). The report still lists it as open in its section 7, with a note at the top that it is not. Whoever quotes the report walks into the same trap, and the account sends its readers to that report without a warning.

7. **"Open" has aged.** The first says that the line for the briefs had not been acted on. Since 28 December the worker skill says "Ask first whether the team meant it", with this case as its example (`tests-writing.md`, commit `ee673777c7`). The ledger's tool still accepts a confirmed defect beside a silent specification, as far as its check of that cell shows. A reader of today could propose again what exists.

## What is wrong, or not of these days

- "The coordinator had it taken out, but told the same worker to change the store": at that hour nothing had been taken out. One worker was to do both in its own tree, and was stopped. Another took the check out three and a half hours later, after the second run had landed. This is a small matter, but the sentence lets the reader think that the order had been carried out.
- I found nothing else wrong in the first. The numbers (27, 24, 20 and 4, 76 rows, 26 rows), the dates for R-1006 and the commits agree with the sources.
- The part of the second on these days is right in all that it says. The rest of that account belongs to 24 November and I did not judge it.

## What they have better than my page

- The first explains why six stages passed the row on: what each brief asked, the status that it wrongly had, and the clean-up of 23 November that closed the question by P-180. My page has this only in short.
- It says that the audit had itself taken R-932 for a defect, because its brief said so. I had missed that. It is one of the best points in the account.
- It counts the audit rightly. My page says that no second case stood. In fact R-1116 was put in the same class and judged harmless, and R-824 was never settled.
- It follows the question into the rules for sorting FACTS, on 1 December (`853c1241-f7a7`, rule 7) and 3 December (`588160287c`). My page says that nothing was said on the topic on 1 December, and that is wrong.
- The second says for whom such marks are good: for the one who checks a text, not for the one who reads it.

## The three answers

**Would somebody who was there find the days again?** The matter, yes, at once. The talk, only in part. The four answers in 40 minutes are named, but the curator's question, the choice of three, the misread reply and the anger are gone. So is his second objection to the report.

**What would somebody with the like work do differently?** Before repairing a behaviour of the team's, they would ask who wrote it and whether it was meant, would distrust a row that brings its own repair, and would not take P-180 for an answer to either. That is the main thing, and the first gives it well. They would write a report without marks and with its sources at the end. They would not learn to read a short question from the curator as a doubt, to put nothing in the place of what he orders out, though the case is told, or to check a report on their own conduct against the messages.

**Grade.** The first: 4. The second, for its part on these days: 3.

**What in the way they are built brought this about.** The first follows the post-mortem, and `why` is the post-mortem's section on the stages. So it is strong on the briefs and thin on the talk. What spoke against the ruling stands in the review, which is not among its `docs`. The fixed fields (`wrong`, `why`, `done`) sort by kind and not by time, so an exchange of five messages in which each answer missed the last has no place. The cut into two files, one on the defect and one on the form of texts, left out what was neither: that the report told a false story and had to be corrected. The second joins two cases by their likeness, and so tells each of them and not what lies between them.
