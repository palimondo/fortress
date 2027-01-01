<!-- What this study counted itself, from August 2026 to 1 January 2027: the curator's reproaches, named mistakes and the coordinator's thinking by the size of its context; what the yardstick of named mistakes can tell at all; what his compactions brought and lost. Made by scripts/data.py and scripts/count.py. -->

# The counts

Made after the questions, and before the count of 25 December was opened, but for parts 3 and 6. "K" is a thousand tokens of context. A cell with fewer than ten cases is left empty.

## 1. What he found fault with

Of 100 of his messages, how many hold a reproach by the readers' marks (`negative`: a named fault). In brackets the messages. The first message after an opening is left out.

| Reproach | under 200K | 200 to 300K | 300 to 400K | 400 to 500K | 500 to 600K | 600 to 700K | over 700K |
|---|---|---|---|---|---|---|---|
| 2026-08 | 30 (127) | 38 (29) | 30 (33) | 21 (14) | - | 50 (10) | - |
| 2026-09 | 37 (116) | 28 (186) | 23 (220) | 22 (147) | 28 (102) | 29 (101) | 27 (74) |
| 2026-10 | 52 (23) | 38 (63) | 32 (248) | 37 (291) | 33 (220) | 29 (196) | 38 (94) |
| 2026-11 | 27 (26) | 41 (111) | 38 (151) | 46 (178) | 33 (264) | 35 (215) | 44 (71) |
| 2026-12 | - | 28 (80) | 32 (291) | 33 (467) | 34 (378) | 24 (208) | 21 (131) |
| all | 34 (300) | 33 (483) | 31 (945) | 34 (1097) | 33 (968) | 30 (730) | 31 (377) |

For each further 100K, in points of 100:

- a reproach: -1.0 (-2.7 to +0.4) in the same context, -0.3 (-1.6 to +1.0) on the same day with the same model.
- "you misread me": -0.1 (-0.6 to +0.4) in the same context, +0.0 (-0.4 to +0.3) on the same day with the same model.
- "I don't follow": -0.6 (-1.6 to +0.3) in the same context, -0.1 (-0.9 to +0.7) on the same day with the same model.
- praise: -0.1 (-0.6 to +0.4) in the same context, -0.4 (-0.9 to +0.2) on the same day with the same model.

## 2. Mistakes that somebody named, at the answer that holds them

From the lens `mistakes` (2,605 over all months). Of 100 turns that answer him, how many end in a text with such a mistake.

| Named mistake | under 200K | 200 to 300K | 300 to 400K | 400 to 500K | 500 to 600K | 600 to 700K | over 700K |
|---|---|---|---|---|---|---|---|
| 2026-08 | 28 (107) | 14 (28) | 28 (32) | 13 (15) | - | - | - |
| 2026-09 | 29 (114) | 27 (185) | 22 (221) | 26 (146) | 14 (100) | 21 (99) | 15 (71) |
| 2026-10 | 50 (22) | 41 (58) | 26 (205) | 29 (254) | 25 (161) | 21 (126) | 26 (61) |
| 2026-11 | 23 (26) | 28 (94) | 31 (117) | 30 (149) | 27 (208) | 28 (164) | 29 (55) |
| 2026-12 | - | 26 (76) | 28 (283) | 22 (436) | 27 (346) | 15 (192) | 29 (118) |
| all | 29 (277) | 27 (459) | 26 (860) | 26 (1000) | 25 (818) | 21 (590) | 25 (311) |

- any: -2.3 (-3.6 to -1.0) points for each further 100K in the same context.
- a rule or a word that stood in the context: -0.0 (-0.6 to +0.5) points for each further 100K in the same context.
- something settled before the last compaction: -1.0 (-1.6 to -0.5) points for each further 100K in the same context.

## 3. What the yardstick can tell

| Model of the coordinator | turns | named mistake in 100 | his reproach in 100 |
|---|---|---|---|
| Fable 5 | 355 | 30 (25 to 35) | 33 (29 to 38) |
| Fable 5.1 | 909 | 27 (24 to 30) | 33 (30 to 36) |
| Opus 5 | 50 | 38 (26 to 52) | 37 (25 to 50) |
| Opus 5.5 | 1911 | 25 (23 to 27) | 29 (27 to 31) |
| Haiku 5.5 | 32 | 34 (20 to 52) | 36 (22 to 53) |
| Fable 5.2 | 336 | 29 (24 to 34) | 44 (40 to 49) |
| Opus 5.6 | 710 | 19 (16 to 22) | 32 (29 to 36) |

Opus 5.5 in the days around Haiku's three (13 to 23 October): 27 (23 to 32) of 341 turns hold a named mistake.

## 4. Thinking, which nobody has to notice

Thinking tokens from his message to the end of the answer, the median.

| Thinking | under 200K | 200 to 300K | 300 to 400K | 400 to 500K | 500 to 600K | 600 to 700K | over 700K |
|---|---|---|---|---|---|---|---|
| 2026-08 | 847 (107) | 1090 (28) | 674 (32) | 1035 (15) | - | - | - |
| 2026-09 | 1876 (114) | 1459 (185) | 1021 (221) | 884 (146) | 957 (100) | 615 (99) | 489 (71) |
| 2026-10 | 3498 (22) | 2050 (58) | 1426 (205) | 1568 (254) | 1282 (161) | 1234 (126) | 506 (61) |
| 2026-11 | 2670 (26) | 1277 (94) | 1551 (117) | 1236 (149) | 1294 (208) | 1240 (164) | 1396 (55) |
| 2026-12 | - | 2074 (76) | 1042 (283) | 923 (436) | 741 (346) | 612 (192) | 584 (118) |
| all | 1473 (277) | 1399 (459) | 1108 (860) | 1060 (1000) | 928 (818) | 858 (590) | 621 (311) |

Without very short messages and without talk of compactions, boots and usage (3281 turns), at equal length of his message:

- for each further 100K in the same context: -17 % (-22 to -12) over the whole answer, -7 % (-10 to -4) before the first step.
  - Fable 5.1: -12 % (-21 to -2) over the whole answer.
  - Opus 5.5: -23 % (-29 to -18) over the whole answer.
  - Fable 5.2: -9 % (-28 to -0) over the whole answer.
  - Opus 5.6: -18 % (-27 to -9) over the whole answer.
- size and place in the talk side by side, on the same day with the same model: -5 % (-12 to +0) for each 100K; -23 % (-30 to -12) each time that the count of his messages since the opening grows 2.7-fold. So it goes with the place more than with the size.
- does less thinking go with more named mistakes? No: 15 in 100 in the third with the least thinking, 25 in the middle, 36 in the third with the most. Long answers to hard matters hold more that can be wrong.

## 5. Does his anger cut the bad contexts short?

If it did, those that reach 700K would be the good ones, and a level line would hide a rise. Share of his messages after which he ended the context within three more, by compaction or `/clear`:

| Context | after a reproach | after none |
|---|---|---|
| 0 to 250K | 3 % (104) | 14 % (218) |
| 250 to 400K | 3 % (303) | 9 % (686) |
| 400 to 550K | 10 % (427) | 12 % (779) |
| 550 to 700K | 21 % (276) | 22 % (616) |
| 700 to 1000K | 36 % (44) | 57 % (92) |

No: he ends it no sooner after a reproach.

## 6. After the compactions that he made in anger or worry

- 24 contexts ended so within an hour. His reproaches: 44 in 100 of his last ten messages before (227), 37 of the first ten after the boot (204).
- In 13 of the 24 contexts that followed, something settled before the cut came back as a mistake, 33 things in all.
- Such losses for 100 answers, after these: 6.7 (24 contexts).
- Such losses for 100 answers, after his other compactions since September: 7.1 (140 contexts).
- Such losses for 100 answers, after automatic ones since September: 7.4 (33 contexts).

## 7. How full the contexts were when they ended

| Month | his compactions, median | by itself, median |
|---|---|---|
| 2026-08 | 470K (3) | 142K (50) |
| 2026-09 | 415K (36) | 784K (4) |
| 2026-10 | 622K (43) | 783K (11) |
| 2026-11 | 642K (37) | 783K (9) |
| 2026-12 | 619K (42) | 783K (12) |
