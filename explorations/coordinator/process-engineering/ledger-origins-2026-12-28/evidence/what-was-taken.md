<!-- What was taken of Fable's second reading of the ledger study's plan on 28 December 2026, point by point, with each of its counts checked, and what came in on another ground. The judges of the study leave this closed. -->

# What was taken of Fable's second reading, and why

The coordinator weighed each point by the ledger's rules in `records.md`, by `how-the-ledger-came-about.md` and by the curator's messages. A clone of the coordinator checked each count and built the changes. "Holds" means that a script gave the same number.

**Overtaken in part on 29 December.** Points 1 and 3 below ended in seven letters and a mark `uncovered`. The curator's word on them: "We don't play this blame game. We wrote it, it has a bug in it, it's ours." (`d51aa533-a6d7`) And, on the version after that: "Theirs is only bug in the original code." (`75a7fb4d-55bf`) So a row is a bug, by whose line it is, or a missing thing, and beside it stands who worked there and left it (`../PLAN.md`, section 2). Every open row is judged, and a sample of the closed ones. Point 2's second set of numbers, `reach`, `weight` and the ruling by Fable are gone with the rest. This text stands as it was written on 28 December.

## Fable's points

1. **The letters mixed who left a gap with whether the team's tree could reach it.** Taken. A letter now says only who left it. R-1288 and R-1083 are as Fable says, by their packets.
   - A feature that the specification has and the team never built: Fable would count all of it as the team's. Taken for what our build leaves out. What our build answers wrongly is ours, since that code is ours.
   - `uncovered`: the number is shown by itself, because such a program did run before us.
2. **Rows without a test that runs.** Taken: every number also for rows with and without such a test, and for open and fixed rows.
   - The count holds: 275 of 554 open rows, 433 of all 1,457. But it is about the team's code. 27 of the 275 have a test in the suite for the interpreter's library, which the team's tree could not compile.
   - So the finding on our own work is smaller: 248 of the 554 open rows have no test in a suite, and 176 of them nothing in the tree.
3. **A wrong test of ours was no fault of ours by its letter, and one by the count of our faults.** Taken. It has the letter O and counts as ours in both.
4. **Quotations that are none.** Taken: only a message of three words or more counts as the row's own words.
   - Fable's split does not hold. It says that 44 of 261 are backticks and 25 bare names of exceptions. The script finds 59 bare names, 16 backticks and 10 quotations of under three words.
   - After the change, 114 rows quote the team's message and 60 only name its exception. R-1486 is no quotation any more.
5. **36 tests that were read the wrong way round.** Holds, and taken. Their `load_` key names a refusal that walk owes. They ran again on the team's code: 22 load and run there too, so the gap is the team's by its own test. The other 14 stop there with other words, and stay for a judge.
6. **Causes by script.** Taken. No judge fills in other rows of the same cause any more.
   - 804 fixed rows were closed by 609 repairs, if siblings that one commit closed count as one.
   - 420 rows name as a sibling a row that was closed shortly before. But siblings are only neighbours: they need not have one cause. So the judge gets each such pair from the script and says yes or no to one question, if one repair should have covered both. This step is the clone's.
   - Splits: 48 by the messages of their commits, not 50.
7. **One reader in place of three.** Taken. The third reader's question on the number of runs is gone. The other explanations are numbers by script.
8. **"Nobody needs it" and "not scheduled" are no reasons by P-180.** Taken. The first is gone. The second counts as a departure. Rows that a judge finds gone on `main` come back as a list to close.
9. **"Not fixing as we go" was measured only by a detour.** Taken, in place of the explanation that few rows are worth closing. 399 of 1,133 rows opened by probes, reviews and others: holds. With it stands what each batch closed of the open rows that cite the files it edited.
10. **Age by row number misdates splits.** Holds for R-1209, and taken: the batch that the finder names decides.
11. **Fixed rows were counted over all classes.** Holds, and taken. It isn't negligible: 25 rows too many since climb batch 11, 846 in place of 821. Now opened less fixed gives the growth to the row, 1,133 less 821 being the 312 from 306 to 618.

Kept as Fable advises: the fixed rows in the sample, R-1 to R-309 and the limits of the design out of it, `reach`, `weight` and the numbers by age. The plan now begins with what the flow says to the question.

## On other ground

The first reading had named these too. They stand on what the curator said:
- **A fault that a check of the batch found and that was put off counts as caught.** By his order each issue found goes on the ledger, so such a row is right and no sign of a poor check.
- **The trial judges all 40 rows twice and measures if the judges agree on the side,** the team's, ours or neither. The side is what he asks.
- **The faults of our own rungs start from the list of 25 December.** His words: "Amortizing the cost of previous work and avoiding redoing it".
- **Rows for each rung,** as a plain number beside the rows for each landing.

## Left out

- **That filing every find makes the ledger grow,** and everything else that would make the count smaller without mending a gap.
- **A second fraction by whose lines hold the fault,** from the first reading. H and N now go by the lines themselves. For T the question is only if the gap was there before us.
- **The 24 rows judged by hand as examples for the judges.** They were judged by the old letters. They can be drawn again, and the judges leave them closed.

## From the first reading's tools

Its scripts were taken over from git where they still fit: the flow against the work, the size of each rung, the list of 203 faults, the draw and the frame of the numbers.
