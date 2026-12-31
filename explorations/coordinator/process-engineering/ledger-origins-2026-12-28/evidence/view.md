<!-- Where our work lets bugs through: the bugs of ours, and the known rows that rungs worked beside and left, followed through the planner, the worker, the skeptic, the judge, the merge, the gate and the review after the landing. For each step what passed and what it stopped, by period and by kind of rung; what the numbers could come from instead; and the constraints that would have stopped the most, counted row by row. By one reader, 29 December 2026, from judged/, flow.txt, factors.txt, rungs.tsv, the batch records and the skeptics' commits. Three numbers of numbers.py come out differently here (section 6). -->

# Where our work lets bugs through

All numbers count rows of the ledger, not gaps. "(210 to 304)" is the interval at 95 % that comes from judging 200 of the 903 closed rows. For open rows there is no such interval, only the judges' errors. A row stands here as "free" if the judge gives `order` or `unplanned` as the reason why it is open: it waits for no decision and no design. "Since climb batch 11" goes by the batch that **wrote** the faulty line, not by the day the row was filed.

## 1. The main finding

**Of our 182 open bugs, 79 were known when the rung that wrote them landed.** Its own worker (34) or skeptic (42), or somebody else before the landing (3), found the hole and filed a row, and the change landed with the hole in it. 64 of the 79 are free. 98 were seen only later. Five could not have been found.
- With the closed rows: 183 known at the landing (149 to 229), 252 seen later (210 to 304), of 448 bugs of ours (395 to 509).
- How: the judges' `check: found`, held against the batch of the finder and the batch of the origin. I moved 12 rows from "found" to "seen later", since a later batch found them (R-663, R-1148, R-1152, R-1314, R-1430, R-1449, R-1451, R-1558, R-1582, R-1591, R-1643, R-1732), and 3 the other way, since the rung that wrote them filed them (R-999, R-1228, R-1302).

## 2. Through the steps

Bugs in behaviour only: a wrong value, a death, a wrong refusal, a wrong acceptance. Without tests that show nothing, words and tools. Written since climb batch 11, 281 rungs. Found faults are from `judged/faults-*`, as listed. Rows seen later are weighted to the whole ledger.

**The planner.** 196 times a rung worked in the method of a known row and nobody dealt with the row. In one of the 196 the briefing had named it.
- By period, missed of all times that a row was left (missed and kept): climb batches 11 to 36, 65 of 178 (37 %); 36b to 42d, 39 of 353 (11 %); 43 to 46, 77 of 155 (50 %).
- Rungs of our own work: 39 %, 10 %, 49 %. Rungs with a finished patch: 34 %, 18 %, 50 %. So the kind of rung is not the reason.
- For 128 of the 196 the row cites a file that the change edited, so `ledger.py find --cites FILE` lists it. For the other 68 a search by file does not.
- The same rows are passed again and again. Three or more rungs left 79 of the open rows, 70 of them free. R-446 was missed by 7 changes, R-507 by 6, R-691 by 5.

**The worker** handed over some 438 bugs that nobody had named (241 listed, 197 seen later) and 59 rows (44 to 90) that he had named himself and left.

**The skeptic** found 220 of the 438, or half.
- 11 to 26: 34 of 84. 27 to 37b: 40 of 148. 38 to 46: 146 of 207, which is a ceiling, since the late batches' bugs are still coming up: of the bugs seen later, a quarter took more than 45 days, half more than 30.
- What the checks found and left as a row: 71 (52 to 105).

**The judge of a rung** ruled on 26 of the 281 rungs and found 2 bugs. A known hole that stays needs no ruling, so he never sees it.

**The merge (5), its review (7) and the gate (4)** with the judge stopped 18 of the 218 that passed the skeptic, 8 %. By thirds: 2 of 50, 5 of 108, 11 of 61. The gate runs the programs that exist, and these bugs are in programs that nobody had written.

**The review after the landing** found 3 in the lists, and 17 of the 132 judged rows that were seen later. Other rungs' skeptics (43) and workers (40), who came upon them by the way, found most of these.

**Caught before the landing, in all: 57 % (52 to 62).** 11 to 26: 46 % (36 to 55). 27 to 37b: 34 % (27 to 41). 38 to 46: 77 % (67 to 84), a ceiling. Caught and also mended: about 37 % (32 to 42).

## 3. Finished patches, and our own work

- Bugs in behaviour that the checks found: a patched rung 0.96, own work 0.78. For 1,000 changed lines 1.6 and 4.1.
- Seen later: a patched rung 1.0 (95 rows), own work 0.55 (102 rows). For 1,000 lines 1.7 and 2.9.
- The difference is one design. 28 of the 42 judged ones from patched rungs were written in climb batches 27 to 37b, by 13 rungs, nearly all in the numerals and the compiled varargs.
- **Not the patch decides, but whether the rung builds a new mechanism.** 11 of the 281 rungs, with 8 % of the lines, wrote 52 of the 102 judged bugs that were seen later: 29/C (9), 32/N (7), 29/N, 29b/A, 33b/G (5 each), 13/N, 29/F, 39b/W (4 each), 17/A, 17/L, 39b/N (3 each). They built the numerals, the varargs and the variables of `where` clauses. Five of the 11 had a finished patch.

## 4. What the numbers could come from instead

**"The new code is getting worse."** Not shown.
- The bugs found for each rung went up: 0.51, 0.56, then 0.76 (38 to 42c) and 1.96 (42d to 46). I checked this with a source that does not depend on the lists: the skeptics' commits "Skeptic's fix" that touch code, 216 of them on the rungs' branches. They give 0.33, 0.44, 0.78 and 1.88.
- Not the size of the rungs alone: among rungs of 61 to 150 lines the fixes are 0.32, 0.36, 0.88 and 1.45 each, among those of 151 to 400 lines 0.55, 0.50, 0.74 and 1.83.
- But for 1,000 lines of our own work it stood at 3.7, 3.4 and 3.3 up to climb batch 42c, and is 8.3 since 42d. Between 21 and 22 December, as 42d's skeptics worked, they went from Opus 5.5 to Opus 5.6 (the transcripts on this machine). Worker and skeptic changed together. So worse code and sharper eyes can't be told apart here.
- The skeptics' reports did not get longer (2,000 to 2,600 words in the median, since 42d 1,600) and name fewer programs, which speaks against more work, not against better work.

**"The checks got better": 34 % to 77 %.** Mostly not shown. Bugs that came up within a week of the landing: 0.18, 0.11 and 0.54 a rung (6, 2 and 15 cases). But some 19, 25 and 46 rungs landed in a week, and it is the next rungs that come upon them. For each rung that was there to look the numbers are 0.009, 0.004 and 0.012, on too few cases.

**"The rungs of 43 to 46 passed more rows because they moved much code."** In part.
- For 1,000 lines the missed ones are 2.2, 1.7 and 2.0, so nearly flat.
- Without the consolidations (44/C, 44/D, all of 46) 53 of 95 are still missed, 56 %.
- What changed on 23 December is that the reports no longer name the rows.

**"The order to list the rows worked."** Only on paper. While it stood, missed fell to 11 %, but the batches closed 8 % of the open rows that cite their files, after 6 % and before 10 % (`factors.txt`). The rows went from "missed" to "kept". In 214 of the 392 kept times since climb batch 36b the reason is the rung's own section: "fixes no row beyond its section's".

## 5. The constraints, by what they would have stopped

The counts are upper limits: they take it that the constraint is kept and that each repair succeeds. They overlap. Together they reach 151 of our 182 open bugs, and 277 of the 625 open rows.

### A. No rung lands with a hole that it knows of in its own change: 64 open rows

- 64 free ones of the 79. The other 15 wait for a decision (6) or a design (8), or have no reason named (1). 50 of the 64 were written since climb batch 11, 22 since P-180's sentence of 24 November. Two (R-331, R-381) go with the prelude and need no repair.
- **The rule was there.** Since 8 October the skeptic mends what he finds, "a sibling site its own repair owes" named among it (`e020159857`). P-180: a row "is no place to leave one".
- **Why it did not hold:** `rung-new.md`, step 6, says "One that stays gets its row too", and nobody has to approve that. Examples: R-1312, the value-trait check just built, not carried to object expressions, one function further in the same file; R-1571, the operator check, not carried to a type that is written; R-1579, the dotted-method check, not carried to names that are only inherited.
- **The constraint:** mend it, or refuse the case with a message, or a judge rules that it stays, for a decision or a design that he names. A script can hold it: a new row whose fault lies in the rung's own diff needs a ruling, or the gather doesn't take the rung.
- **Cost:** climb batch 38 measured 146K to 166K tokens a row, worker with skeptic (`climb-batch-workflow.md`). 64 rows are some 10M. With the file in hand it is less.

### B. The open rows of the methods that a rung changes are its work: 184 open rows

- 209 open rows were missed, or left for the section's sake, by rungs since climb batch 36b. 184 are free: 101 bugs of the team's, 58 of ours, 16 missing things, 9 wrong tests, tools or texts. A and B together: 217 rows.
- **The rule was there, and our own records took it back.** P-180: "Each rung fixes the open ledger rows that cite the files that it edits and need no decision, or says in its report why a row stays." The records of climb batches 37 to 42 turned it into fork X3: list them, and "the rung fixes no row beyond its section's" (`CLIMB-BATCH-37.md:495`, `-38.md:693`, `-39.md:878`, `-40.md:593`, `-41.md:388`, `-42.md:1548`). The record of 43 says "none takes an open row beyond its section's, whatever file it edits" (`:54`). The role files of 23 December left it out, until 28 December (`af119126ac`).
- **The constraint:** the planner gives each rung the rows of the methods that it will change, by script, and each is mended or waits for a decision, a design or a named rung. "Not in my section" is no reason. A row that a third rung meets is planned at once (70 rows).
- **Cost:** upper limit some 30M tokens at the same rate. Rungs get longer, and a finished patch has to carry its rows.

### C. A table of forms before the code, for a rung that builds a mechanism: 82 open rows

- 102 of the 132 judged ones that were seen later (82 open, 20 closed; 172 rows, 141 to 217) are a mechanism that works for the forms its worker thought of and passes over another. I read claim and evidence of all 132 and gave each one class:
  - the **place** of a value or a type, 21: a block, `if`, `typecase`, `label`, a return, a field, a tuple assignment, a function expression. R-946 R-1008 R-1060 R-1176 R-1317 R-1318 R-1324 R-1370 R-1375 R-1381 R-1384 R-1396 R-1406 R-1443 R-1449 R-1452 R-1453 R-1699 R-1737 R-1769 R-1843
  - the **kind of declaration**, 20: generic, dotted, functional, inherited, overridden, from another component, without a written type. R-728 R-936 R-1271 R-1290 R-1362 R-1364 R-1407 R-1482 R-1574 R-1598 R-1643 R-1646 R-1648 R-1655 R-1658 R-1663 R-1666 R-1682 R-1760 R-1817
  - a **tuple**, 18: R-663 R-1030 R-1048 R-1258 R-1315 R-1334 R-1345 R-1412 R-1558 R-1670 R-1705 R-1714 R-1770 R-1771 R-1776 R-1781 R-1801 R-1840
  - a **`where` clause**, 18: R-1314 R-1394 R-1395 R-1430 R-1587 R-1588 R-1689 R-1732 R-1743 R-1752 R-1753 R-1755 R-1756 R-1757 R-1821 R-1825 R-1851 R-1852
  - **varargs**, 13: R-1320 R-1505 R-1506 R-1507 R-1509 R-1510 R-1581 R-1669 R-1672 R-1726 R-1764 R-1792 R-1810
  - the **kind of static argument**, 8: R-714 R-751 R-1083 R-1277 R-1432 R-1454 R-1754 R-1767
  - a **program's own number type**, 4: R-1356 R-1624 R-1625 R-1627
- The other 30: a program that ran before the change, and none of the forms, 7; a value out of range, 7; a program to be refused that nobody tried, 3; threads and `atomic`, 3; other, 10.
- **A table finds them.** Two were made, both after the landings. The audit of the places of a numeral, a month after climb batch 29, 215 cells, says why so many are missing: "Each converts it at a list of places that it enumerates". The ledger names it as the finder of 16 rows. The design for dispatch and overloading (17 December), 100 cases of which 42 had no test, is named by 13.
- **It is no cure-all.** Rungs 39b/N and 39b/W had the first table in their briefing, and 7 of their bugs still came up later: quotients, negated numerals and pairs, which it had not crossed.
- **This rule is new.** Until 25 December nothing asked for it. Since then the worker and the skeptic try "one program for each kind of caller", and four are named: a binding, a type parameter, a lone declaration, an overloaded name.
- **The constraint:** one standing table (places, kinds of declaration, kinds of static argument, tuples, varargs, `where` clauses), and a rung that builds or widens a mechanism fills it on both paths and against the old code before it lands. The cells become tests in the suite.
- **Cost:** the first table took 63 programs and 25 minutes of running; its tokens are not on record. It is owed by few rungs: the 11 above (4 % of all) wrote half of the bugs that were seen later, and 46 of their 52 are of these forms.

### What would not help much

- **More at the gate or the merge.** They see 218 and stop 16, since nobody has written the program. Each table of C gives the gate such programs.
- **Smaller rungs.** Within one period the fixes for each rung grow more slowly than its lines.
- **Another sentence to look at sibling sites.** It stands in the skeptic's brief since 27 September. All the same 105 judged rows (214 in all, 175 to 265) are left over from a repair shortly before, 68 of them bugs of ours. 36 of those 68 were known at the landing, so A takes them, and 24 are of C's forms.

## 6. Where numbers.py says something else

- **"Missed, by no rung of a batch: 92"** was wrong, and is mended. The script knew a rung only for the commits of its own list, not for those that a judge added. It asks git now: 175 of the 196 are of rungs since climb batch 11, 6 of repairs and other changes since then, which this reader had given to the rungs beside them, and 15 of the time before.
- **"Escaped: 226 rows"** goes by the day of filing. 55 of all rows that were seen later (38 to 87) were written before climb batch 11, by the batches of 26 September to 3 October. Its caught ones are all of later rungs, and hold tests, words and tools too. By one measure for both it is 57 %, not 62 %. The reading of the plan, under 80 %, stays "shown".
- **"Found"** holds 12 rows that a later batch found (section 1).

## 7. What the data can't carry

- **Any number of a single period that rests on closed rows:** each closed row judged stands for 4.5. Seen later by thirds: 47 (34 to 76), 102 (76 to 142), 49 (32 to 81).
- **The raise of the early lists.** "The lists hold 12 of 14" is 60 to 96 %. With 60 % the first third would have 1.4 faults a rung in place of 0.97, and most of the rise to 1.7 would be gone.
- **Our own work since 42d:** 24 rungs. **Bugs within a week of the landing:** 6, 2 and 15 cases.
- **Which rung wrote a bug** is the first commit that the judge names as ours, for some 50 rows set by hand from his words and the finder's. For one row (R-1130) nobody knows it.
- **The classes under C are one reader's,** from the claim and the judge's evidence, without the code.
- **"Kept" is generous.** A row that a report only lists among those of an edited file counts as kept, though the rung may not have touched its method. In the pilot the two models agreed on 14 of the 17 and 22 that each called missed.

How it was counted: the scripts in `tools/view/` (`klass.py` the classes, `c2.py` the rows left beside, `fun.py` the steps, `sk.py`, `periods.py` and `effort.py` the skeptics' commits, `orig.py` the origins). `run.sh` there runs them all. They read what `numbers.py` reads.

**What the second reader of the report counts otherwise** (`tools/view/second.py`): 142 of the 196 rows, and not 128, cited a file of the change as they stood then. 175 of the 196, and not 181, are of rungs since climb batch 11, and 6 of repairs and other changes since then. The 82 rows under C were written by 38 rungs and by the time before climb batch 11, so the constraint is not owed by the eleven alone. And larger rungs do not surely let fewer bugs through: until climb batch 37b the checks found a smaller share in them.
