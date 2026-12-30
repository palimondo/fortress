<!-- What each period of the work added to the gap ledger and of what sort, from 9 October to 30 December 2026, and which open rows are debt now: the chain of questions from two triggers of the ledger study's report, "Is it too loose?" (one verdict over periods with different aims) and "It hardly grows any more". Found: the total stands still only because the new rows are mended; of the 511 rows that were open when microGPT compiled, the first four runs of the clean-up mended 15. PLAN had given them a list of 65 old rows, and one of these was mended. 364 open rows are debt, and no plan names 169 of them. By a clone of the coordinator, by script (tools/by_period.py), with no new judging. The numbers whole: by-period.txt. -->

# What did each period add to the ledger, and what of it is debt?

**Answer.** "Too loose" is true of one stretch above all: the ten days after microGPT compiled, when cleaning up became the aim. The old gaps, set aside for the sake of the path, stayed where they were. The clean-up mostly mended what it had just found itself. The total hides this, since it counts a row found and mended this week like one that has waited since October.

All numbers count rows, not gaps. A range as in "60 (49 to 79)" is what comes from judging 200 of the 903 closed rows. Times are UTC.

## The words, so that a script can decide them

- **Set aside:** a rung worked at the place and left the row with a reason; or PLAN or the review queue names the row. The script can't tell if the reason was a good one, or if a line on PLAN is a decision or only a list.
- **Overlooked:** a rung worked at the place, and nobody in that change dealt with the row, though it was on file.
- **Our own hole:** a bug of ours. *Known:* the rung that wrote it, or a check before the landing, had filed it. *Seen later:* all the others.
- **Split:** the row was cut out of an older row. It adds no gap.
- **Debt:** a row from before microGPT compiled that waits for no decision and no design by the judge's word, and that doesn't go with the compiler's prelude.

## The periods

| | Climb batches | What his words asked for | Open rows | Mended for each rung | Opened | Of these by a split |
|---|---|---|---|---|---|---|
| A | 11 to 29 | a defect may wait in a row | 301 to 420 | 2.1 | 342 | 0 |
| B | 29b to 34b | microGPT's path first | 420 to 465 | 2.3 | 129 | 0 |
| C | 35 to 38c | clean up as we go | 465 to 514 | 4.1 | 193 | 48 |
| D | 39 to 41 | back to the path | 514 to 511 | 5.0 | 160 | 0 |
| E | none, 12 to 18 December | – | 511 to 549 | – | 42 | 0 |
| F | 42 to 42d | clean house before the optimization | 549 to 609 | 1.9 | 141 | 0 |
| G | 43 to 46 | the same | 609 to 618 | 4.1 | 176 | 0 |

## The chain

**1. What did each period add?** (Trigger: one verdict over all of them.)
In A and B the ledger grew by 164, and that was the way we worked: a defect outside the task goes into a row, and the work goes on. In C it grew by 49, and 48 of the new rows are splits, so in gaps it stood still. In D it stood still too, with the most rows mended for each rung of all periods: the path's walls were rows. Then it grew by 98 in ten days, in E and F, just when cleaning up became the aim. So the question is not whether we are too loose, but what happened there.

**2. Did our new code bring these rows?**
Hardly. Of the 80 judged bugs of ours that were opened in E to G, 58 had been written before microGPT compiled. In F, 75 of the 140 rows are bugs of the team's (57 to 91), and 54 bugs of ours (38 to 72). Known holes of our own became fewer: 59 for 100 rungs in A, 37 in B, 77 in C, 53 in D, 23 in F, 17 in G. These rates rest on few closed rows. Counting only those that are still open, it's about 25 in A to D, 12 in F and 17 in G.
In E there was no batch: reviews, probes and a designed test suite for dispatch filed 42 rows. So the number of opened rows shows how much we looked. It doesn't show how well we work.

**3. Then what became of the old rows, once cleaning up was the aim?**
511 rows were open when microGPT compiled. After climb batch 42's four runs 496 of them were still open. After climb batch 46 it was 445, and today it's 439. Of the 81 rows that F mended, 46 had been opened in F itself and 20 in the six days before. That leaves 15 old ones. The median age of a mended row was two days. In C, the earlier clean-up, it was 14.

**4. Had nobody planned the old rows?**
They were planned. On 18 December he ordered that everything discussed and planned belongs to climb batch 42 unless he had said that it waits (`651e9868-5226`). PLAN then listed the batch's content. Under "From PLAN's lists of rows, each row its own home" it names 65 open rows, up to seven of them with a clause that lets them wait. The four runs mended one of the 65. By climb batch 46 it was 14, and 51 are open today.

**5. What took their place?**
What the runs found themselves. Of run 4's eleven rungs, the record gives nine as finishing a rung of an earlier run or repairing what an earlier run or its gate had shown: "Z4 ... (Z3's skeptic and run 3's review)", "A3 ... (A2's skeptic)" (`CLIMB-BATCH-42.md`, section 5). The list of old rows moved behind each run. In the plan of 18 December it stood for runs 4 and 5 (`fc1b8cb8f4`), on 20 December for "5 and after" (`167c372bc3`), and at the end it was "cut by area when a batch takes them". On 22 December he saw it: "not as an ever-growing self-feeding loop" (`48d18d5b-455e`). The batch closed after run 4, and the list stayed outside.

**6. Who saw that the old rows weren't moving?**
Nobody said it. In that same message he asked if opened against closed "had this even tendency to converge down to 0". I answered with the total, "no, they don't converge", and added: "zero is the wrong target. Many entries are small corner cases, so we should pick by what matters" (`fa0897a0-3253`). That was my view and not his. I didn't say that the old rows had hardly moved, nor that the list of 65 existed. In the records of climb batches 42 to 46, searched by a few words, I found none that names the number of open rows, or of old ones, as something the batch is to bring down. On 29 December he made fewer bugs the aim of phase 6.

**7. So what does "it hardly grows any more" say?**
Only that in G as many rows came as went: 176 opened, 167 mended. 60 of the mended ones had been opened in G itself, 50 in F. The old rows did move in G, by 51, more than in F, and slowly against 496.

**8. Which open rows are debt now?**
Of the 617 open rows, 34 wait for a decision, 23 for a design, and 36 go with the prelude. 524 wait for nothing, by the judges' word.
- **364 of them are debt.** They were filed before microGPT compiled, so the path was a reason to leave them, and it ended on 12 December. On 17 December I wrote to him myself: "that reason has lapsed. Each needs a new reason or a new place in the plan" (`bf5f77e8-589e`).
- That was then done for the lines of PLAN, and not for the ledger. **169 of the 364 are named neither on PLAN nor in the review queue:** 94 bugs of the team's, 38 missing things, 22 bugs of ours, 15 wrong tests, tools or texts. 48 others still stand under "Off the path, parked".
- What the 364 are: 197 bugs of the team's, 90 of ours, 57 missing things, 20 wrong tests, tools or texts. 118 lie in the interpreter, 86 in the checker, 47 in the library, 42 in the code generator.
- A rung of climb batches 42 to 46 worked right beside 124 of them and left them.
- **The other 160** were filed since. No path ever gave them a reason to wait. 148 are on PLAN or in the queue.

## Set aside or overlooked, by period

Times that a rung worked beside a row and left it. Open rows, then the closed ones by estimate:
- **A:** set aside 62 + 54, overlooked 32 + 18. **B:** 29 + 36, and 15 + 27. **C:** 64 + 27, and 13 + 5. **D:** 114 + 14, and 12 + 0.
- **F:** 118 + 59, and 21 + 0. **G:** 75 + 14, and 76 + 5.

The reason is the rung's own section in 6 of 10 cases in C, in two of three in D, in half in F and in a third in G. The script finds that by words.

## The root

Two things, and the second kept the first out of sight:
1. **"Cleaning up" had two meanings, and only one was carried out.** One is that each decision of the compiler stands in one place. The other is that the gaps get fewer. PLAN held both. The runs of climb batch 42 took the first, and then their own finds. Nothing held a run to the list of old rows.
2. **We looked at the total.** It mixes the old rows with this week's, so a standstill looks like balance.

## What this can't carry

- **The ranges within a period** rest on 4 to 45 judged closed rows each. The counts of opened, mended and old rows are exact, and so is what PLAN names.
- **"Waits for nothing"** is one judge's word for each row. The second reader differed on 1 of 15. Some of the 364 can have a reason that stands only in PLAN's text. Ten of them stand in a line that names the switch-over as their time.
- **PLAN is searched by row number.** A row that it means without its number counts as not named.
- **Nobody ran the 364 again.** Of nine that the judges called gone, eight were.
- **On question 6** I read his message, my answer and the plan. I searched my other messages of 18 to 23 December only by a few words for old or listed rows.
