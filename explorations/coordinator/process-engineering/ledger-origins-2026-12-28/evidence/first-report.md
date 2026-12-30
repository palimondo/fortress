<!-- The report of the ledger study for the curator, 29 December 2026: is our way of working too loose, and where has it to be constrained before the work on speed begins? Yes, in three places: rungs land with holes that they know of, rungs work beside known gaps and leave them, and new mechanisms are built for the forms that their worker thought of. With what each let through and the constraint that would have stopped it, whose the bugs of the ledger are (of 625 open rows 182 bugs of ours, 330 of the team's, 88 missing things), the rows that we worked beside and left, by number, why the ledger still grows, the rows to close, the limits, and what a second reader doubts. The evidence for the first part is evidence/view.md. -->

*The first form of the report, of 29 December 2026. The one that holds is [`../SUMMARY.md`](../SUMMARY.md), which says what is wrong here. This one keeps the lists of all rows by number. Its paths count from the folder above.*

# Is our way of working too loose?

29 December 2026. All numbers count rows of the ledger, not gaps: one gap can have several rows. All 625 open rows were judged. Of the 903 closed ones from R-310 on, 200 were drawn and judged, so a number that rests on them has its range at 95 % in brackets. The range holds the chance of the draw, and not the judges' errors. A second reader judged 20 rows anew and tried to break this report. Where he was sure, the text is mended, and the rest stands under "What a second reader doubts".

## The answer

**Yes. It is too loose in three places.** 182 of the 625 open rows are bugs of ours. Three constraints would have stopped up to 151 of them. For the first we had a rule already, and did not hold it. For the second we had one that left a way out, and we took it.

"Up to" means: if each constraint is kept, and each repair succeeds. The three overlap.

**What follows from that:** the first needs no new rule. It needs something that stops a rung, such as a script, since the sentence alone did not. The second needs that too, and a limit on the reasons for which a row may stay. The third is new. Of its 82 rows, 38 of the 281 rungs since climb batch 11 wrote 66, so at least one rung in seven owes it, and not only the few that wrote the most.

### 1. We land changes with holes that we know of

- **What got through:** 79 of our 182 open bugs were known when the change that wrote them landed. By the rows' own words its worker had found 34 of them, its skeptic 42, others 3. Each got a row, and the change landed with the hole in it.
- **An example:** we built a check that refuses an object that extends a value trait. It looks at declared objects, and passes over one that is written as an expression. The rung's skeptic saw that and filed it (R-1312). The rung landed, and the hole is open today.
- **The rule stood already.** P-180 says of a row and a defect: "it is no place to leave one." And since 8 October the skeptic has to mend what he finds. But the worker's instructions also say: "One that stays gets its row too." Nobody has to approve that.
- **The constraint:** a rung does not land with a hole that it knows of in its own change. It mends the hole, or a judge rules that it waits, and names the decision or the design that it waits for. A script can hold this when the rungs are merged.
- **What it would have stopped: 64 open rows.** The other 15 wait for a decision or a design, or give no reason. Of the 64, 50 were written since climb batch 11, when the skeptic got that duty, and 22 since P-180.
- **If the hole is too large to mend,** the code can refuse the case with a message. That is better than a wrong answer, but it mends no gap. The row stays open, as a missing thing.
- **A danger:** a rung that is stopped by its own rows files fewer. So the skeptic's findings have to count, and not only the rows.

### 2. We work beside known gaps and leave them

- **What got through:** at 332 of the 625 open rows at least one change of ours met the gap and left it. For 198 of them a change worked in the very method. For the other 134 a judge found only a rung whose section or report takes the row up, or just lists it, and leaves it. In 196 cases, 182 of them at open rows, nobody in the change dealt with the row at all, by the judges' reading. The rung's briefing had named the row in one of the 196.
- **An example:** a call with four arguments to a generic function of three compiles, and the fourth is dropped without a word (R-691, ours). I ran it today: `g(a, a, a, a)` still answers as `g(a, a, a)`. Five rungs have reworked that very method since the row was filed, in climb batches 29, 40b, 42b, 43 and 45. None of them says a word about the row.
- **The rule stood already, with a way out.** P-180 says that each rung fixes the open rows that cite the files that it edits and need no decision, "or says in its report why a row stays". It doesn't say which reasons count. The records of climb batches 37 to 42 then said that a rung "fixes no row beyond its section's", and the one of 43 forbade it outright. No role file held the rule until 28 December. Since climb batch 36b a row was left 392 times with a reason, and in some 214 of these, counted by their words, the reason is the rung's own section.
- **The constraint:** the planner hands each rung the open rows of the methods that it will change, found by a script. Each one is mended, or waits for a decision, a design or a rung that is named. "Not in my section" is no reason. A row that a third rung meets is planned at once. That holds for 70 open rows today.
- **What it would have stopped: 184 open rows.** 101 are bugs of the team's, 58 of ours, 16 missing things, 9 wrong tests, tools or texts. So it mends mostly what the team left. Of our 58, the other two constraints reach all but 5.
- **What stands today:** since the evening of 28 December the role files ask for these repairs again. No batch has run by them yet. They still accept any reason for a row that stays. And a rung that brings a finished patch is told that these rows are not its own.

### 3. We build a mechanism only for the forms that we thought of

- **What got through:** 98 of our 182 open bugs were seen only after the landing. 82 of them are of one sort: the mechanism works where its worker tried it, and passes over another form of the language.
- **The forms:** the last value of an `if` or a block, a tuple, a call with any number of arguments, a `where` clause, a generic or inherited method, an unusual static argument such as a computed size, a program's own number type.
- **An example:** compiled, a call with the number 2 runs the right one of two generic functions. If an `if` gives the 2, it runs the wrong one (R-1843). Our choice by numerals asks if the argument is a numeral, and nobody had tried one that comes out of an `if`.
- **A few rungs do much of it.** 11 of the 281 since climb batch 11 wrote 52 of the 102 judged bugs of this period that were seen late, and 36 of the 82 open rows. The other 46 come from 27 more rungs and from the time before. The 11 built the numerals, the calls with any number of arguments, and the variables of `where` clauses.
- **The constraint:** a rung that builds or widens a mechanism first writes a table of all these forms. It runs each cell on both paths and against the old code before it lands, and the cells stay in the suite as tests.
- **What it would have stopped: up to 82 open rows.** If only the 11 rungs had made the table, 36. The forms were read off these same rows afterwards, and a table made beforehand would have lacked some of them. Three of the 82 are gone by now (see "Rows to close").
- **This rule is new.** Since 25 December we name four kinds of caller to try, no more.
- **It is no cure-all.** Two rungs had such a table for numerals in their briefing, and 7 of their bugs still came up later, in forms that the table lacked.

### What the first two cost

- Climb batch 38 measured 146,000 to 166,000 tokens for each row that a rung mends, worker and skeptic together.
- At that rate the 64 rows cost some 10 million tokens and the 184 up to 30. They share 31 rows, so together it is some 34 million. That is as much as three batches like climb batch 46, which took 12 to 13 million, not quite 5 % of a week.
- That is the price of today's open rows. What the constraints add to each later rung is not measured, and neither are the tokens of a table of forms.
- Repairs bring bugs too. In climb batches 11 to 46 we closed 927 rows, and some 200 bugs of ours landed unseen. By that rate the 217 rows would bring some 46. That is a high guess, since those rungs did other work as well.

### How much each step lets through

Bugs of ours that make a program go wrong, written in climb batches 11 to 46 and seen by now:

- **The workers** handed over some 440 that nobody had named.
- **The skeptics** found 220 of them, so half.
- **The judges, the merge, its review and the gate** found 18 of the other 218. The gate runs the programs that exist, and nobody had written one for these.
- **So some 200 landed unseen** (160 to 246).
- **Found before the landing: 57 %** (52 to 62). Found and also mended: some 37 % (32 to 42). Both are upper limits: a bug that nobody has seen yet is in neither, and the last batches have had only days to show theirs.

### What would help little

- More checks at the gate, for the reason above.
- One more sentence that tells people to look for the same fault elsewhere. It has stood since September.

**On smaller rungs the data say nothing sure.** For 1,000 lines a large rung shows fewer faults. But that can also mean that a skeptic finds a smaller part of them there. In climb batches 27 to 37b the checks found 19 % of the faults in the ten rungs of over 400 lines, and 32 to 67 % in the smaller ones. Since climb batch 38 there is no such difference.

### Is our code getting worse?

The data can't say. From climb batch 42d on, the skeptics find more than twice as many faults in 1,000 lines of our own work as before. But they changed from Opus 5.5 to Opus 5.6 at that very point. Worse code and sharper eyes look the same here.

## What the ledger holds

**A bug is ours if we wrote or changed the faulty line, and the team's if the line stands as they wrote it.** A missing thing is what nobody has built yet, and it's nobody's bug.

### The 625 open rows

- **Bugs of ours: 182, or 29 %.** A function for sizes over 5, `where { n > 5 }`, runs compiled at size 3 and answers wrongly. The interpreter chooses the right function (R-1587; I ran both today).
- **Bugs of the team's: 330, or 53 %.** Compiled with the old library, `3^2` on unsigned 64-bit integers is 5. The helper is marked as not yet implemented and adds its two arguments (R-525).
- **Missing things: 88, or 14 %.** The specification promises the matrix transpose `M^T`. The library has only a method `t()` (R-35).
- **Wrong tests, tools or texts: 25, or 4 %.** 5 are ours, 20 the team's. Their integer chapter names an exception `IntegerDivisionByZero`, which no library declares. Its name is `DivisionByZero` (R-792).

Of our 182, 74 lie in the compiled checker, 65 in the interpreter, 22 in the code generator and 21 elsewhere.

### The 903 closed rows, from 200 judged

- **Bugs of ours: 59 of the 200,** so some 266 in all (213 to 327). `strToFloat("4.76E-5")` read the exponent as more digits. The team's line did that too, but we had rewritten the line and kept the hole (R-1343).
- **Bugs of the team's: 125,** so some 564 (502 to 622). In their `IntMap` the symmetric difference of {0, 1, 2} and {5} was {2, 5} (R-671).
- **Missing things: 9,** so some 41 (22 to 75). The 8- and 16-bit integers were declared nowhere (R-1526).
- **Wrong tests, tools or texts: 7.** 5 are ours, so some 23 (10 to 51), and 2 the team's, so some 9 (3 to 33). Two of the team's tests pass a number to `fail`, which takes a text. The interpreter never comes to that line (R-1419).

**Our share is larger among the younger rows.** Of the oldest quarter of the rows 17 % are bugs of ours (12 to 24), of the youngest 34 % (28 to 42). That alone doesn't show worse work: the later a row was filed, the more code of ours there was to find a bug in.

## Rows that we worked beside and left

The judges read each change of ours that touched the method around a known gap, and each that they found themselves in a rung's section or report. 273 of these changes did not work at the place after all, and are in no count.

- **Kept with a reason: 278 open rows,** and 37 of the 200 closed ones. In all 545 times.
- **Missed: 125 open rows,** and 11 of the 200 closed ones. In all 196 times. Nobody in the change dealt with the row, though it was on file.
- 71 open rows were kept by one change and missed by another.
- Of the 1,528 rows of the study, open and closed, that makes 29 % kept (26 to 33) and 11 % missed (10 to 14).

**Whose failure the 196 are:**

- **The worker's: 1.** R-1370 stood in the section of climb batch 40b's rung N. He left it as "not started" and gave no reason.
- **The planner's: 193.** The briefing did not name the row. For 142 of the 196 the row, as it stood then, cites a file that the change edited, so one search of the ledger by the file finds it. In 15 cases the batch's own record names the row, mostly in a list of those that stay. So there the planner knew of it.
- **Nobody's: 2.** R-1625 was filed after climb batch 42d had been launched. R-1579 was found by climb batch 42c itself, three hours before the repair that passed it.

Twice the change mended the gap, and nobody noticed: R-377 and R-1509.

**When.** Of all the times that a row was left, it was missed:

- in 37 % in climb batches 11 to 36, before P-180;
- in 11 % in 36b to 42d, while the records asked each rung to list the rows;
- in 50 % in 43 to 46, after climb batch 43's record had dropped that order. No role file had ever held it (`evidence/after-batch-42.md`).

The list alone mended little. While it was asked for, the batches closed 8 % of the open rows that cite their files. Before, it was 6 %, and since then 10 %. The rows were named, and still left. So "missed" shows if somebody named the row, and not if anybody mended it.

**What was missed:** 69 bugs of the team's, 50 of ours, 11 missing things, 6 wrong tests or texts.

### The missed rows

In brackets: the climb batch and the rung that missed the row. A date means a change before climb batch 11, or one outside the rungs. 13b was a single change outside a batch, and a repair is that of a batch's merged tree.

**Bugs of ours, 48 open rows:** R-400 (29/C), R-436 (28 September, 42c/I), R-487 (18/K), R-489 (13/N, 18/K), R-490 (18/K), R-507 (13/N, 29/C, 29b/A, 43/N, 2 October, 45/T), R-513 (29/N), R-597 (13/N, 17/A), R-598 (17/A), R-613 (39b/W), R-691 (29/C, 40b/N, 42b/Q, 43/N, 45/T), R-693 (44b/W), R-729 (42d/I2, 44b/K), R-751 (18/X, 18/K), R-805 (29/C, 29b/A), R-813 (44b/M), R-867 (46/E), R-936 (42c/W3), R-956 (29b/A), R-1044 (44b/W), R-1083 (39b/W), R-1131 (44/C), R-1148 (44b/B), R-1214 (44b/W), R-1232 (44b/B), R-1291 (44b/W), R-1315 (39b/N, 40b/N, 43/N, 45/T), R-1345 (46/A, 46/C), R-1346 (39/K), R-1356 (42d/I2, 44b/K), R-1369 (41/K, 46/C), R-1370 (40b/N), R-1390 (44/D), R-1408 (42b/Z2), R-1438 (42/C), R-1452 (44/D), R-1456 (44/D), R-1509 (43/N), R-1538 (45/D), R-1558 (43/N), R-1579 (42c's repair), R-1581 (44/D), R-1625 (42d/I2), R-1655 (44/D), R-1669 (45/T), R-1672 (44b/W), R-1700 (45/T), R-1764 (46/A).

**Bugs of the team's, 61 open rows:** R-237 (38b/V), R-258 (29/N), R-330 (27/F), R-339 (44b/P), R-342 (3 October), R-354 (13/N, 18/K), R-371 (37b/L), R-374 (21/S), R-377 (44b/P), R-384 (29 September, 30 September, 3 October, 17/W), R-391 (30 September, 2 October, 21/X, 21b/C), R-414 (13/N), R-416 (30 September, 3 October), R-430 (35b/L), R-440 (44b/B), R-446 (29 September, 30 September, 29b/A, 44b/Z, 42b/Q, 45/N, 46/M), R-528 (29b/A, 30/N, 33b/N, 36/N), R-538 (46/M), R-559 (45/N), R-579 (20/I, 21/S, 21b/E), R-587 (40b/W2), R-589 (17/W, 43/N), R-694 (38/K), R-699 (46/E), R-735 (35b/L), R-762 (35b/L), R-769 (44b/E, 45/X), R-772 (29b/A, 30/N), R-781 (44b/M, 45/Q), R-785 (44b/W), R-807 (32/N, 43/N, 44b/B), R-814 (44b/M), R-835 (44b/E), R-868 (38b/V), R-869 (42/Z), R-870 (35b/L), R-878 (45/L), R-1001 (46/A, 46/C), R-1034 (45/F), R-1049 (42c/W3), R-1071 (40b/N), R-1081 (38b/T), R-1093 (44b's repair), R-1096 (42/C), R-1155 (44b/B), R-1182 (45/L), R-1226 (45/F), R-1257 (41/C), R-1264 (45/X), R-1304 (44b/W), R-1305 (42c/W3, 44b/W), R-1338 (44b/B), R-1360 (42/C, 44b/W), R-1389 (44b's repair, 46/E), R-1393 (42/Z), R-1437 (46/M), R-1467 (42/Z), R-1486 (45/O), R-1498 (46/E), R-1544 (44b/W), R-1659 (45/X).

**Missing things, 10 open rows:** R-53 (20/A, 13b), R-94 (29/N), R-349 (29b/A), R-350 (29 September, 36b/Y), R-529 (29b/A, 30/N, 33b/N, 36/N), R-1059 (33b/N, 36/N), R-1092 (42d/I2), R-1218 (46/E), R-1282 (44b's repair), R-1483 (46/R).

**Wrong tests, tools or texts, 6 open rows:** R-67 (15 December), R-268 (44/C), R-792 (28/V, 42d/I2), R-1115 (42d/I2), R-1200 (44/C), R-1276 (39c/V).

**Closed rows, 11 of the 200 judged:** R-315 (33/Q), R-345 (27 September), R-460 (11/E), R-506 (2 October), R-573 (31/X, 33b/G), R-650 (24/G), R-877 (27/W, 28/R, 31b/O), R-891 (30/X), R-1038 (33b/G), R-1091 (35/O), R-1298 (44/D).

### The rows kept with a reason

A star marks a row that another change missed. Each reason stands in `judged/`, under the row's number.

**Bugs of ours, 84 open rows:** R-381, R-387, R-400\*, R-436\*, R-489\*, R-490\*, R-507\*, R-513\*, R-546, R-597\*, R-611, R-615, R-663, R-665, R-682, R-691\*, R-693\*, R-717, R-725, R-747, R-755, R-773, R-779, R-787, R-805\*, R-806, R-813\*, R-864, R-893, R-999, R-1000, R-1007, R-1008, R-1009, R-1012, R-1018, R-1044\*, R-1086, R-1152, R-1176, R-1214\*, R-1221, R-1228, R-1268, R-1270, R-1271, R-1277, R-1291\*, R-1308, R-1317, R-1318, R-1346\*, R-1369\*, R-1375, R-1390\*, R-1394, R-1395, R-1407, R-1430, R-1438\*, R-1449, R-1451, R-1452\*, R-1456\*, R-1469, R-1482, R-1505, R-1509\*, R-1530, R-1533, R-1538\*, R-1571, R-1574, R-1582, R-1587, R-1627, R-1643, R-1647, R-1669\*, R-1689, R-1699, R-1705, R-1760, R-1792.

**Bugs of the team's, 158 open rows:** R-13, R-42, R-75, R-76, R-91, R-104, R-164, R-202, R-237\*, R-286, R-320, R-321, R-323, R-330\*, R-339\*, R-342\*, R-354\*, R-363, R-368, R-374\*, R-376, R-384\*, R-391\*, R-392, R-405, R-406, R-407, R-414\*, R-416\*, R-430\*, R-440\*, R-441, R-446\*, R-462, R-466, R-471, R-481, R-498, R-523, R-524, R-525, R-527, R-538\*, R-539, R-551, R-555, R-559\*, R-579\*, R-589\*, R-591, R-604, R-612, R-640, R-694\*, R-697, R-699\*, R-705, R-735\*, R-745, R-762\*, R-772\*, R-774, R-777, R-781\*, R-785\*, R-817, R-830, R-835\*, R-845, R-846, R-850, R-851, R-854, R-870\*, R-878\*, R-880, R-896, R-908, R-912, R-914, R-918, R-919, R-931, R-948, R-964, R-982, R-995, R-1001\*, R-1010, R-1011, R-1036, R-1071\*, R-1081\*, R-1085, R-1093\*, R-1096\*, R-1146, R-1147, R-1155\*, R-1157, R-1159, R-1179, R-1181, R-1188, R-1207, R-1212, R-1233, R-1242, R-1243, R-1255, R-1257\*, R-1262, R-1264\*, R-1267, R-1269, R-1272, R-1273, R-1283, R-1289, R-1310, R-1313, R-1331, R-1337, R-1338\*, R-1344, R-1360\*, R-1365, R-1367, R-1389\*, R-1393\*, R-1425, R-1427, R-1437\*, R-1462, R-1466, R-1472, R-1478, R-1480, R-1503, R-1513, R-1520, R-1544\*, R-1553, R-1568, R-1569, R-1572, R-1621, R-1629, R-1639, R-1649, R-1659\*, R-1690, R-1693, R-1695, R-1708, R-1713, R-1724, R-1791.

**Missing things, 30 open rows:** R-53\*, R-56, R-71, R-74, R-82, R-121, R-123, R-177, R-288, R-304, R-307, R-349\*, R-353, R-429, R-442, R-463, R-701, R-767, R-818, R-841, R-1218\*, R-1219, R-1225, R-1238, R-1245, R-1251, R-1282\*, R-1420, R-1483\*, R-1725.

**Wrong tests, tools or texts, 6 open rows:** R-596, R-792\*, R-838, R-1190, R-1261, R-1274.

**Closed rows, 37 of the 200 judged:** R-315\*, R-362, R-365, R-366, R-388, R-431, R-438, R-443, R-486, R-496, R-506\*, R-517, R-533, R-547, R-550, R-650\*, R-685, R-695, R-839, R-866, R-875, R-877\*, R-935, R-946, R-957, R-1040, R-1047, R-1106, R-1108, R-1211, R-1250, R-1298\*, R-1307, R-1417, R-1439, R-1640, R-1707.

## Why the ledger still grows

**It hardly grows any more.** From 9 October to 26 December 1,133 rows were opened and 821 fixed, and the open ones went from 306 to 618. But the last five landings, climb batches 43 to 46, opened 188 and fixed 179. They lie within four days, 23 to 26 December, so that is a short stretch to judge by. More than half of the growth, 173 of 312, came in three stretches in which reviews and probes ran, before the landings of climb batches 38, 42 and 42d. 48 rows of the first stretch were made by splitting rows that held two gaps.

The plan named six explanations and set the limits for each before the run:

1. **The new code is poor: mixed.** 29 % of the 1,528 rows of the study are bugs of ours (26 to 33). "Shown" begins at a third, "not shown" lies under 15 %. The other test counts the faults of ours that our checks and reviews found, the mended ones too. From the first third of the batches to the last they went up from 0.97 to 1.71 for each rung, and down from 6.1 to 3.6 for each 1,000 changed lines. For "shown" both had to rise. Most of that fall is climb batch 46, which mostly moved code, and a moved line counts twice. Without it the last third stands at 5.0.
2. **Our checks are poor: shown.** By the plan's count they found 62 % of our own faults before the landing (57 to 66). The limit was 80 %. The 57 % above measures both sides alike and says the same.
3. **We look harder, and find what was in the original code: shown.** A skeptic found 0.37 bugs of the team's for each rung in climb batches 11 to 26 (0.23 to 0.71), and 0.63 in 38 to 46 (0.50 to 0.87). "Shown" begins at three quarters of the first number. The ranges overlap, so the rise itself is not sure. For each 1,000 changed lines it's a fall, from 2.3 to 1.3, since the rungs grew. By that count it would be "mixed". This growth is no loss: these gaps were there before, and nobody knew of them.
4. **We count more finely: mixed.** 1.32 rows for each repair. "Shown" begins at 1.5, "not shown" lies under 1.15. This adds rows and no gaps.
5. **We repair narrowly: mixed.** For 14 % of the rows (11 to 17) an earlier repair should have covered the case too. "Shown" begins at 15 %, "not shown" lies under 5 %.
6. **We don't mend as we go: mixed.** For 186 of the 625 open rows, 30 %, nobody has planned the repair, by the judges. 18 of them are named on PLAN, so it can be 27 %. "Shown" begins at a third, "not shown" lies under a tenth.

## Rows to close

The judges saw nine open rows gone on `main`. I ran all nine again today. **Eight are gone, and one is not.** That leaves 617 open rows, 179 of them bugs of ours.

- **R-377,** the team's: passing `()`, a tuple or a function to a native helper no longer stops the compiler.
- **R-471,** the team's: a tuple at a parameter bounded by `Object` now gets a type error, and no "bug!" from the interpreter.
- **R-789,** the team's: an invalid pair of functions is now refused with the right message.
- **R-1176,** ours: a generic function in a field is now held to the field's declared size.
- **R-1179,** the team's: `e: RR32 = -0.0` compiles.
- **R-1337,** the team's: a method that computes with its own size in its declared type runs in the interpreter.
- **R-1482,** ours: a generic method called with a numeral no longer dies against the one library.
- **R-1509,** ours: numerals reach a function that takes any number of arguments, in the interpreter.

Before they are closed, each case needs its test in the suite. Only R-1482 names one there, and the gate runs that one with the old library alone.

**R-1010 stays open.** A generic function is bound to a name without a type, `g = count`. If `Box` is declared with the bound `F extends Object`, as in our own test of this kind, the compiler still stops with "F is not in the kind env". The judge had declared `Box` without the bound. Then the program compiles, and the specification calls it a static error all the same (`Specification/basic/inference.tex`, "A reference to a generic function"). So the row needs both cases.

## The limits

- **The judges.** Sonnet judged 745 rows, Opus 80. In the first pilot Sonnet was wrong on 6 of 40 rows. It said "missing" where our code or the team's passes over a case. The brief was mended, and in the second pilot both models agreed on all 40. Both can still be wrong together, and of the nine rows called gone one is not. The second reader judged 20 rows anew before he opened the answers, and has another verdict on one of them: 5 % (1 to 24). It's R-254, for the judge a missing thing and for him a bug of the team's. On whether a bug is ours they never differ (0 to 16 %).
- **Who worked beside a gap is less sure than whose bug it is.** The two models gave different answers on that for 25 of the 80 pilot rows. "Kept" is generous: some of these changes only edited the same file. "Missed" lacks what a script can't find, since it knows only the places that a row cites. And it holds some that are none. The second reader read 11 of the missed rows in the code. All 11 were on file. In 8 the change worked at the place and said nothing. In R-430 and R-1338 it worked in the same method on something else, and R-1672 the planner of climb batch 44 had put off, "a probe first".
- **The three numbers of the answer are upper limits.** One reader counted them. The forms under 3 are his reading of the row and the judge's evidence, without the code. I read 30 of the 102 rows of these forms, open and closed, again and agree. Of the reasons for leaving a row under 2 I read 45, and nearly all fit.
- **Which rung wrote a bug** was set by hand for some 50 rows. Who found it, worker or skeptic, is taken from the row's own words, and these are rough: R-1312 names only the rung, and it was the skeptic.
- **The lists of faults from the early batches are thin.** So part of the rise from 0.97 to 1.71 for each rung can come from better lists.
- **At least one fault of ours is in no count:** R-1797, a program that hung. It belongs to climb batch 44. The counter of 45 left it to 44, and the one of 44 didn't have it.
- **Who made the change that missed a row:** by git, 175 of the 196 times it was a rung since climb batch 11, 6 times a repair or another change since then, and 15 times a change from the time before.
- **The judges' list of changes had some wrong ones on it.** Where a row cites a chapter of the specification, a report or a log after a file of code, the script took its line numbers for lines of that code. So 113 of the 825 judged rows had a wrong place in the code, 89 of them open. It put 67 changes on the list for that alone. The judges set 54 of them aside, and those are in no count here. For the other 13 a judge gave a reason that speaks of the row, so they count as if the judge had added them. If all 13 were wrong, the rows worked beside and left would be 331 and not 332, with 277 kept and 124 missed. No judge rests his verdict on such a place. The script is mended, and the evidence with it.
- **The limits of the six explanations** are the coordinator's. Nobody has compared our rate of faults with that of another project.
- **What the study can't see:** how many gaps nobody has found yet.

## What a second reader doubts

He made nothing of the study. He drew 20 of the 825 judged rows with a script, judged them by the judges' brief, and then held this report against the data and the code. His answers lie in `judged/checker-opus-1.jsonl`, and his counts in `tools/view/second.py`. R-691, R-1587 and five of the nine rows called gone he ran again, and they are as this report says.

**How far his answers and the judges' lie apart**

- The verdict: another one on 1 of 20 rows. He then read what the judges say of all 88 open rows called missing. None looks like a bug of ours, and R-78 and R-1209 can be read as bugs of the team's, as R-254 can.
- The commits that the script lists: another answer on 2 of 13. Both times the judge says missed, and he doesn't.
- The check that would have shown a bug of ours: another answer on 4 of 6. Mostly the judge says a test of the worker's own, and he the other path. So the table of these checks in `evidence/numbers.json` carries nothing. This report uses only if a check had found the bug by then. There they differ on 1 of the 6, R-1449, which `evidence/view.md` had moved already.

**What the numbers leave open**

- **"Known when it landed" doesn't mean that the rung could have mended it.** 45 of the 64 rows of the first constraint wait for their turn on PLAN, and nobody has asked how large each repair is.
- **The third constraint hasn't been tried.** Which rung builds a mechanism has to be said before its bugs are known, and here it was read off them. A trial would settle it: the next rung of this kind makes the table, and a skeptic who hasn't seen the table searches for what it lacks.
- **The price of a repair comes from two runs of climb batch 38,** whose rows had been picked as small. Among the 184 are large ones, such as the library's `TestSuite` (R-123). And no file of the tree gives the 12 to 13 million tokens of climb batch 46.
- **The skeptics changed their model in the third explanation too.** They found more of the team's bugs in climb batches 38 to 46, and from 42d on they were Opus 5.6.
- **55 of the 241 judged bugs of ours, 41 of them open, were written before climb batch 11.** We worked in another way then. So it's a guess that the constraints would have stopped those among them that are counted here.
- **The lists of faults rest on three batches.** They held 12 of 14 there, so between 60 and 96 %. That the skeptic finds half depends on it.

**What the study has not looked at**

- If the repairs that we did make hold, and how often one broke something else. By the judges, 14 % of the rows are what an earlier repair left out.
- If rungs that did mend the rows beside them came out worse or later than the others.
- Bugs that a program doesn't show, such as code that is only slow.
- Closed rows before R-310, and faults that neither a review nor a row wrote down.

## The rows behind the first two constraints

The 82 rows of the third stand in `evidence/view.md`, section 5, sorted by form, together with 20 closed ones.

**Known at the landing, 64:** R-331, R-381, R-387, R-400, R-480, R-487, R-489, R-490, R-507, R-513, R-597, R-598, R-611, R-613, R-665, R-683, R-693, R-716, R-717, R-754, R-755, R-773, R-779, R-787, R-805, R-813, R-864, R-867, R-893, R-956, R-999, R-1007, R-1009, R-1012, R-1015, R-1018, R-1044, R-1114, R-1164, R-1214, R-1221, R-1228, R-1232, R-1270, R-1291, R-1297, R-1312, R-1369, R-1408, R-1438, R-1445, R-1456, R-1465, R-1538, R-1571, R-1579, R-1580, R-1647, R-1722, R-1727, R-1736, R-1807, R-1820, R-1850.

**Left beside, and free to be mended, 184:** R-67, R-104, R-121, R-123, R-164, R-177, R-202, R-237, R-268, R-288, R-320, R-323, R-339, R-342, R-349, R-350, R-354, R-368, R-371, R-376, R-384, R-392, R-406, R-407, R-414, R-416, R-440, R-441, R-442, R-489, R-490, R-507, R-525, R-538, R-551, R-559, R-587, R-589, R-591, R-612, R-613, R-665, R-691, R-693, R-694, R-699, R-705, R-735, R-755, R-762, R-769, R-777, R-779, R-781, R-785, R-787, R-792, R-805, R-807, R-813, R-814, R-818, R-835, R-845, R-850, R-867, R-868, R-869, R-870, R-878, R-893, R-914, R-919, R-931, R-936, R-964, R-999, R-1001, R-1007, R-1008, R-1009, R-1018, R-1034, R-1044, R-1049, R-1071, R-1083, R-1085, R-1092, R-1093, R-1096, R-1115, R-1146, R-1155, R-1181, R-1182, R-1190, R-1200, R-1207, R-1214, R-1218, R-1219, R-1221, R-1225, R-1226, R-1228, R-1232, R-1233, R-1238, R-1243, R-1245, R-1255, R-1257, R-1261, R-1264, R-1268, R-1269, R-1270, R-1271, R-1272, R-1273, R-1274, R-1276, R-1282, R-1283, R-1289, R-1291, R-1304, R-1305, R-1310, R-1313, R-1315, R-1318, R-1331, R-1338, R-1344, R-1345, R-1346, R-1356, R-1360, R-1367, R-1369, R-1370, R-1389, R-1393, R-1394, R-1408, R-1425, R-1427, R-1437, R-1438, R-1452, R-1456, R-1467, R-1472, R-1480, R-1483, R-1486, R-1498, R-1520, R-1530, R-1533, R-1538, R-1544, R-1553, R-1558, R-1569, R-1571, R-1572, R-1579, R-1581, R-1621, R-1625, R-1627, R-1629, R-1643, R-1649, R-1655, R-1659, R-1669, R-1672, R-1705, R-1760, R-1764.
