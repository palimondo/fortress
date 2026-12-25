<!-- The record-landing workflow's mechanical checks, round 1, in the worktree /home/user/fortress-landing-45 at f66edcb33: one line per check, then each command with its output, written by checks.sh. -->

# The mechanical checks, round 1

- reset: the six record files at f66edcb33
- cut-only.txt: 1 of the 1 entries that cut-only.txt names have a line in the apply file
- words-subset.py, the cut-only lines (P-194): pass
- words-subset.py, every POSITIONS line of record.apply: pass
- record.py apply record.apply: pass
- ledger-clarity/apply.py: no rows.rewrite, no row changed
- ledger.py add, row line 1 of rows.add, in "5. Overloading on the compiled path: checker and dispatch": pass
  - row 1796, in "5. Overloading on the compiled path: checker and dispatch"
- ledger.py add, row line 2 of rows.add, in "12. The compiled path: constructs, crashes and the switch-over": pass
  - row 1797, in "12. The compiled path: constructs, crashes and the switch-over"
- ledger.py add, row line 3 of rows.add, in "7. Numerals, floats and comparisons": pass
  - row 1798, in "7. Numerals, floats and comparisons"
- record.py check --base f66edcb33: pass
- ledger.py check: pass
- ledger.py landing-check 4b11603ba: pass
- check-index.sh: pass
- plan-moves.py: pass
  - plan-moves.py lists 4 PLAN lines to look at (its LOOK lines below)
- queue-check.py: pass
- lengths.py: pass
  - lengths.py: already over 600, and grew: F-27 (+209), F-36 (+87), F-71 (+69), F-73 (+70), F-97 (+71), F-128 (+121), F-137 (+205), F-173 (+264), F-232 (+47), F-252 (+214), F-256 (+213), F-282 (+194), F-316 (+92), F-340 (+174), F-341 (+72), F-347 (+275), F-348 (+280), F-366 (+687), F-378 (+56), F-380 (+232), F-390 (+262), F-408 (+337), F-417 (+14), F-455 (+20), F-473 (+194), F-505 (+1), F-536 (+55), F-547 (+25), F-558 (+18), F-592 (+16), F-612 (+111), F-640 (+93), F-642 (+22), F-646 (+230), F-653 (+332), F-660 (+55)
  - lengths.py: FACTS.md, at f66edcb33 and now: 945644 to 952899 characters (+7255); 530 to 533 entries (+3); openings 79529 to 80139 characters (+610); 507 to 510 entries over 600 (+3)
- openings with a number, record.apply: pass
  - openings with a number: none
- git diff --stat f66edcb33: pass

Every check passes.

## words-subset.py, the cut-only lines (P-194)

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../record-clarity/words-subset.py /home/user/fortress-landing-45/tmp/cut-only.e9WWJD --root /home/user/fortress-landing-45`, exit 0.

```
words-subset: 1 entries, 0 add words

```

## words-subset.py, every POSITIONS line of record.apply

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../record-clarity/words-subset.py /home/user/fortress-landing-45/tmp/positions.NSMqQd --root /home/user/fortress-landing-45`, exit 0.

```
words-subset: 1 entries, 0 add words

```

## record.py apply record.apply

`python3 /home/user/fortress-landing-45/explorations/coordinator/tools/record.py apply /home/user/fortress-landing-45/explorations/compile-ladder/climb-batch-45/record-landing/record.apply --by climb batch 45 landing workflow (Opus)`, exit 0.

```
F-27: rewritten
F-348: rewritten
F-505: rewritten
F-536: rewritten
F-538: rewritten
F-558: rewritten
F-592: rewritten
F-646: rewritten
F-36: rewritten
F-71: rewritten
F-73: rewritten
F-232: rewritten
F-256: rewritten
F-282: rewritten
F-390: rewritten
F-408: rewritten
F-429: rewritten
F-455: rewritten
F-473: rewritten
F-611: rewritten
F-612: rewritten
F-642: rewritten
F-653: rewritten
F-97: rewritten
F-354: rewritten
F-126: rewritten
F-128: rewritten
F-137: rewritten
F-252: rewritten
F-316: rewritten
F-340: rewritten
F-341: rewritten
F-347: rewritten
F-366: rewritten
F-378: rewritten
F-380: rewritten
F-417: rewritten
F-547: rewritten
F-564: rewritten
F-640: rewritten
F-659: rewritten
F-660: rewritten
F-173: rewritten
P-194: rewritten
F-661: added
F-662: added
F-663: added

```

## ledger.py add, row line 1 of rows.add, in "5. Overloading on the compiled path: checker and dispatch"

`python3 /home/user/fortress-landing-45/explorations/coordinator/tools/ledger.py add /home/user/fortress-landing-45/tmp/adds.D3pDWJ/row-1.txt --section 5. Overloading on the compiled path: checker and dispatch`, exit 0.

```
row 1796, in "5. Overloading on the compiled path: checker and dispatch"
rows that cite the same files: 19, 79, 146, 315, 387, 388, 389, 390, 392, 393, 394, 395, 401, 435, 443, 449, 454, 484, 506, 507 and 31 more

```

## ledger.py add, row line 2 of rows.add, in "12. The compiled path: constructs, crashes and the switch-over"

`python3 /home/user/fortress-landing-45/explorations/coordinator/tools/ledger.py add /home/user/fortress-landing-45/tmp/adds.D3pDWJ/row-2.txt --section 12. The compiled path: constructs, crashes and the switch-over`, exit 0.

```
row 1797, in "12. The compiled path: constructs, crashes and the switch-over"
rows that cite the same files: 51, 79, 94, 95, 317, 325, 328, 338, 360, 361, 364, 437, 454, 477, 862, 943, 944, 945, 957, 960 and 47 more

```

## ledger.py add, row line 3 of rows.add, in "7. Numerals, floats and comparisons"

`python3 /home/user/fortress-landing-45/explorations/coordinator/tools/ledger.py add /home/user/fortress-landing-45/tmp/adds.D3pDWJ/row-3.txt --section 7. Numerals, floats and comparisons`, exit 0.

```
row 1798, in "7. Numerals, floats and comparisons"
rows that cite the same files: 51, 79, 94, 95, 317, 325, 328, 338, 360, 361, 364, 437, 454, 477, 862, 943, 944, 945, 957, 960 and 48 more

```

## record.py check --base f66edcb33

`python3 /home/user/fortress-landing-45/explorations/coordinator/tools/record.py check --base f66edcb33`, exit 0.

```
reported, not failing:
  FACTS.md: size: 510 entries over 600 characters: F-7 1123, F-9 654, F-11 2241, F-12 1745, F-18 2042, F-19 923, F-20 1630, F-21 980, F-22 1978, F-23 879, F-24 1262, F-25 1438, F-26 1634, F-27 4260, F-28 619, F-29 1899, F-269 2255, F-291 1430, F-301 1192, F-302 2029, F-348 2129, F-350 4777, F-351 2483, F-355 2233, F-356 1679, F-357 1476, F-358 2213, F-395 1265, F-418 804, F-449 2223, F-460 2711, F-466 2903, F-467 2259, F-480 1042, F-488 2096, F-489 3965, F-497 3838, F-498 1665, F-499 1900, F-500 5237, F-501 2809, F-502 2649, F-505 4955, F-506 2858, F-507 1854, F-508 1349, F-512 1393, F-513 2738, F-514 2118, F-515 1176, F-516 2337, F-517 2711, F-518 1276, F-519 3631, F-520 1865, F-521 3914, F-525 1350, F-526 2816, F-527 1803, F-528 1589, F-529 1273, F-530 2124, F-531 1369, F-532 2150, F-533 1175, F-534 2196, F-535 1234, F-536 2302, F-537 1615, F-538 2141, F-541 752, F-542 650, F-543 800, F-544 882, F-545 1073, F-546 751, F-548 1188, F-556 2595, F-557 1172, F-558 1402, F-574 1568, F-575 1978, F-584 1140, F-585 1321, F-592 1526, F-593 1281, F-605 1004, F-613 1759, F-618 979, F-625 732, F-626 734, F-629 1578, F-645 1166, F-646 2393, F-647 1259, F-32 2381, F-34 1948, F-35 1360, F-36 1674, F-37 656, F-39 1324, F-41 1285, F-42 945, F-43 1188, F-44 1762, F-45 1588, F-46 1870, F-47 2068, F-48 620, F-49 990, F-50 1180, F-52 844, F-53 1904, F-57 1714, F-58 2181, F-59 1578, F-60 927, F-61 863, F-62 1855, F-63 1615, F-64 777, F-65 1428, F-67 1681, F-69 1750, F-70 1619, F-71 3447, F-72 821, F-73 3961, F-75 3133, F-76 1456, F-77 730, F-78 1778, F-79 1223, F-80 1173, F-81 867, F-82 631, F-83 1374, F-84 1199, F-85 1668, F-86 772, F-87 1789, F-88 2274, F-89 1805, F-90 1038, F-91 1245, F-92 1979, F-93 1021, F-221 1001, F-225 2728, F-226 1241, F-227 1738, F-231 873, F-232 1962, F-235 1189, F-236 775, F-237 2493, F-240 1414, F-242 1741, F-250 2987, F-251 1871, F-255 4356, F-256 2449, F-265 954, F-266 884, F-267 846, F-268 3091, F-276 931, F-277 3150, F-278 1506, F-281 810, F-282 5411, F-285 1193, F-286 2406, F-287 813, F-290 3135, F-293 1456, F-294 3018, F-296 1620, F-297 1310, F-298 2822, F-299 1849, F-303 1027, F-306 1020, F-307 1497, F-308 1478, F-309 1396, F-310 756, F-311 866, F-312 2009, F-313 1296, F-314 1780, F-320 1551, F-321 1627, F-322 911, F-323 1298, F-325 3353, F-327 1433, F-328 903, F-332 2724, F-333 2808, F-334 1002, F-335 1514, F-336 1638, F-337 1143, F-338 711, F-342 3541, F-344 1305, F-364 2080, F-365 3475, F-370 2701, F-376 2853, F-381 1256, F-390 2655, F-391 1377, F-392 1686, F-393 718, F-394 1683, F-396 2198, F-408 7321, F-409 1210, F-410 1315, F-426 970, F-427 814, F-428 1258, F-429 4168, F-431 828, F-436 1451, F-438 1020, F-442 1444, F-443 4038, F-444 6252, F-445 1340, F-448 3136, F-450 2985, F-452 1720, F-455 3519, F-458 2377, F-469 2217, F-473 3106, F-474 2178, F-475 1062, F-476 1167, F-477 1282, F-478 1966, F-479 1945, F-481 883, F-482 885, F-483 4011, F-484 1310, F-487 1852, F-490 3445, F-491 1995, F-492 1777, F-493 1550, F-495 1070, F-496 1354, F-503 2045, F-504 1592, F-509 993, F-522 2413, F-553 3419, F-562 3156, F-572 2435, F-573 2763, F-577 1480, F-580 1588, F-582 1779, F-586 3303, F-587 908, F-588 1327, F-596 1821, F-597 2013, F-598 1323, F-599 3109, F-603 3213, F-604 1128, F-606 2239, F-607 2119, F-611 2561, F-612 2120, F-614 1589, F-619 1588, F-621 1667, F-622 2045, F-633 2555, F-634 825, F-635 803, F-637 1024, F-638 1379, F-642 2140, F-643 1956, F-648 1411, F-649 1523, F-650 1542, F-651 965, F-652 1300, F-653 2096, F-661 1582, F-662 1352, F-663 1086, F-97 2081, F-98 672, F-99 916, F-100 2048, F-102 851, F-103 749, F-104 844, F-106 1665, F-107 821, F-108 686, F-109 748, F-111 1903, F-113 1202, F-114 630, F-203 1374, F-234 1247, F-283 1222, F-295 1052, F-354 8796, F-383 1530, F-404 1232, F-565 3254, F-566 1014, F-570 3431, F-589 3614, F-590 1727, F-591 1209, F-623 1473, F-632 2582, F-654 732, F-655 879, F-117 1119, F-118 1184, F-119 2935, F-122 1139, F-123 1873, F-124 1119, F-125 663, F-128 1998, F-129 2520, F-130 1355, F-131 1729, F-132 1378, F-133 2271, F-134 744, F-135 1800, F-136 1882, F-137 3678, F-138 1087, F-139 613, F-140 3970, F-141 2716, F-142 1154, F-143 1433, F-144 1226, F-145 1174, F-146 1287, F-147 3393, F-228 2533, F-230 1004, F-239 1164, F-249 1070, F-252 5914, F-253 1632, F-257 3607, F-258 3482, F-259 1218, F-262 1320, F-263 1717, F-270 1644, F-274 1319, F-275 1810, F-280 1289, F-305 1392, F-316 1344, F-318 1776, F-324 1945, F-326 2072, F-329 948, F-331 1613, F-339 4313, F-340 2242, F-341 5612, F-343 1521, F-347 3377, F-349 1993, F-362 1125, F-363 3110, F-366 4483, F-367 2136, F-369 3273, F-372 2497, F-373 2602, F-374 1696, F-375 2241, F-377 3515, F-378 2319, F-380 6300, F-382 1789, F-384 767, F-385 1342, F-386 1611, F-388 2096, F-389 1300, F-397 1210, F-399 1315, F-400 1547, F-401 1697, F-402 784, F-403 1568, F-405 2847, F-406 1238, F-407 1463, F-411 1471, F-416 1234, F-417 3454, F-419 684, F-420 895, F-432 1043, F-433 3865, F-435 6726, F-437 1670, F-440 681, F-446 1933, F-447 1601, F-451 1883, F-453 1964, F-456 3217, F-464 944, F-468 1352, F-470 1344, F-472 1347, F-486 1652, F-511 4988, F-547 7846, F-549 2469, F-550 2284, F-551 604, F-559 1211, F-561 3851, F-563 3671, F-564 4466, F-567 2162, F-569 2477, F-571 2864, F-600 1688, F-601 1341, F-602 2294, F-610 785, F-615 1297, F-616 710, F-617 723, F-630 2387, F-636 1723, F-639 1666, F-640 2555, F-641 1670, F-656 1745, F-657 982, F-658 1179, F-659 1435, F-660 937, F-151 1989, F-152 943, F-154 954, F-155 1041, F-157 1148, F-158 813, F-229 2424, F-264 2433, F-279 871, F-317 753, F-368 4687, F-379 1312, F-421 1568, F-510 1939, F-608 1212, F-624 858, F-163 770, F-165 892, F-166 636, F-167 1122, F-168 1264, F-169 1178, F-170 686, F-171 2179, F-172 1737, F-173 3008, F-174 3063, F-176 1248, F-223 1624, F-271 871, F-272 1162, F-273 1765, F-319 1243, F-345 2407, F-371 1471, F-523 1882, F-524 1036, F-594 1942, F-631 1107, F-644 1223, F-180 1936, F-181 1988, F-182 931, F-183 1043, F-184 902, F-185 879, F-627 1048, F-628 786
  FACTS-history.md:833: from: F-58: explorations/reviews/numerics-plan-fable.md is no file from the repository root or from explorations/
  FACTS-history.md:881: from: F-66: no heading of explorations/coordinator/climb-batch-workflow.md holds "The checker count, and a rung whose test is that stage"
  FACTS-history.md:905: from: F-70: explorations/reviews/numerics-plan-coordinator/measure-C.md is no file from the repository root or from explorations/
  FACTS-history.md:1193: from: F-121: explorations/coordinator/process-engineering/facts-slice-2.md is no file from the repository root or from explorations/
  FACTS-history.md:1459: from: F-169: explorations/reviews/numerics-plan-coordinator/measure-C.md is no file from the repository root or from explorations/
  FACTS-history.md:1771: from: F-111: no heading of explorations/coordinator/climb-batch-workflow.md holds "Rules weighed by what they cost against what they protect"
  FACTS-history.md:2757: from: F-245: explorations/coordinator/postmortem-2026-10-19-haiku/part-1-evening-and-morning.md is no file from the repository root or from explorations/
  FACTS-history.md:9618: from: F-366: :1117 is no file from the repository root or from explorations/
  FACTS-history.md:9624: from: F-330: explorations/coordinator/process-engineering/queue-triage-2026-11-23.md is no file from the repository root or from explorations/
  FACTS-history.md:9630: from: F-332: explorations/coordinator/process-engineering/queue-triage-2026-11-23.md is no file from the repository root or from explorations/
  FACTS-history.md:9636: from: F-335: explorations/coordinator/process-engineering/queue-triage-2026-11-23.md is no file from the repository root or from explorations/
  FACTS-history.md:9642: from: F-333: explorations/coordinator/process-engineering/queue-triage-2026-11-23.md is no file from the repository root or from explorations/
  FACTS-history.md:9648: from: F-343: explorations/coordinator/process-engineering/queue-triage-2026-11-23.md is no file from the repository root or from explorations/
  FACTS-history.md:9654: from: F-319: explorations/coordinator/process-engineering/queue-triage-2026-11-23.md is no file from the repository root or from explorations/
  FACTS-history.md:9660: from: F-402: explorations/coordinator/process-engineering/queue-triage-2026-11-23.md is no file from the repository root or from explorations/
  FACTS-history.md:14737: from: F-408: explorations/compile-ladder/rung-checker-ties-imports/record.md is no file from the repository root or from explorations/
  FACTS-history.md:14743: from: F-429: explorations/compile-ladder/rung-checker-ties-imports/record.md is no file from the repository root or from explorations/
  FACTS-history.md:15391: from: F-342: no heading of explorations/coordinator/review-queue.md holds "Answered by a decision of his (116)"
  FACTS-history.md:15391: from: F-342: no heading of explorations/coordinator/review-queue.md holds "Settled at the triage of 2026-12-08 (76)"
  FACTS-history.md:15421: from: F-408: no heading of explorations/coordinator/review-queue.md holds "Settled at the triage of 2026-12-08 (76)"
  FACTS-history.md:15433: from: F-443: no heading of explorations/coordinator/review-queue.md holds "Answered by a decision of his (116)"
  FACTS-history.md:15487: from: F-448: no heading of explorations/coordinator/review-queue.md holds "Answered by a decision of his (116)"
  FACTS-history.md:17987: from: F-380: CoercionOracle.rejects is no file from the repository root or from explorations/
  FACTS-history.md:18743: from: F-511: no heading of explorations/cc64-stress/REPORT.md holds "5. Timings: the boxed baseline"
  FACTS-history.md:19047: from: F-293: explorations/coordinator/process-engineering/week-review-2026-12-18/w3.md is no file from the repository root or from explorations/
  FACTS-history.md:20261: from: F-131: explorations/compile-ladder/rung-library-small-integer-types/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20267: from: F-312: explorations/compile-ladder/rung-library-small-integer-types/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20273: from: F-314: explorations/compile-ladder/rung-library-small-integer-types/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20279: from: F-316: explorations/compile-ladder/rung-library-small-integer-types/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20285: from: F-327: explorations/compile-ladder/rung-library-small-integer-types/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20291: from: F-331: explorations/compile-ladder/rung-library-small-integer-types/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20297: from: F-308: explorations/compile-ladder/rung-library-small-integer-types/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20303: from: F-340: explorations/compile-ladder/rung-library-small-integer-types/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20309: from: F-472: explorations/compile-ladder/rung-library-small-integer-types/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20315: from: F-571: explorations/compile-ladder/rung-library-small-integer-types/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20319: from: F-483: explorations/compile-ladder/rung-checker-varargs-lone-parameter-refusals/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20325: from: F-572: explorations/compile-ladder/rung-checker-varargs-lone-parameter-refusals/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20329: from: F-573: explorations/compile-ladder/rung-checker-operator-parameter-re
... (cut at 12000 characters)
```

## ledger.py check

`python3 /home/user/fortress-landing-45/explorations/coordinator/tools/ledger.py check --summary`, exit 0.

```
ledger.py check: fortress-gap-ledger.md, 1797 rows, 0 fail the template

```

## ledger.py landing-check 4b11603ba

`python3 /home/user/fortress-landing-45/explorations/coordinator/tools/ledger.py landing-check 4b11603ba`, exit 0.

```
ledger.py landing-check: 4b11603ba..HEAD: no finding

```

## check-index.sh

`bash explorations/coordinator/check-index.sh`, exit 0.

```
INDEX.md check — f66edcb33f
notes in scope: 675   index entries: 769

== studies with three new notes or more (2) ==
One line for the result. The notes that only feed it go into the folder's evidence/ by git mv, and get no line; a note that answers a question of its own keeps its line.
explorations/coordinator/process-engineering/workbench: 4 new
  the result: none named REPORT, RESULTS or RANKED
  the others: DESIGN.md, README.md, REQUIREMENTS.md, STUDIES.md
explorations/coordinator/process-engineering/workbench/reading-blocks: 8 new
  the result: none named REPORT, RESULTS or RANKED
  the others: ACROSS.md, NEW-TALK.md, OLD-TALK.md, PILOT-PLAN.md, PILOT.md, READING.md, SCHEME.md, TRIAL.md

== notes missing from INDEX.md (0) ==

== index lines naming a file that does not exist (0) ==

== index lines outside the note set, informational (85) ==
explorations/compile-ladder/climb-batch-15b/RECORD.md
explorations/compile-ladder/climb-batch-3/RECORD.md
explorations/compile-ladder/climb-batch-4/RECORD.md
explorations/compile-ladder/climb-batch-5/followup-calculi/NOTE.md
explorations/compile-ladder/plan-30/probes/draft-numerals.md
explorations/compile-ladder/plan-31/probes/number-object-merge.md
explorations/compile-ladder/plan-31/probes/probe-y.md
explorations/compile-ladder/plan-31/probes/switch-rehearsal.md
explorations/compile-ladder/plan-32/probes/model-diffs.md
explorations/compile-ladder/plan-34/probes/rehearsal.md
explorations/compile-ladder/plan-39/probes/ladder.md
explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md
explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md
explorations/compile-ladder/plan-41/probes/r1435/REPORT.md
explorations/compile-ladder/plan-41/probes/r1436/REPORT.md
explorations/compile-ladder/plan-42/probes/type-aliases/REPORT.md
explorations/compile-ladder/plan-n/probe-q/PROBE-Q.md
explorations/compile-ladder/rung-integral-ops/shift-history.md
explorations/compile-ladder/rung-library-defects/REPORT.md
explorations/compile-ladder/rung-rr64-functions/round-history.md
explorations/compile-ladder/suite-compiled-2026-11-24/REPORT.md
explorations/compiler-probes/maybe-inference/inference.md
explorations/compiler-probes/vectors/vectors.md
explorations/coordinator/tools/ledger-pass/README.md
explorations/coordinator/tools/record-landing/README.md
explorations/coordinator/tools/record-test/README.md
explorations/coordinator/tools/spec-html/README.md
explorations/coordinator/tools/spec-html/curator-notes.md
explorations/coordinator/tools/transcript-study/README.md
explorations/perf-probes/abstract-sibling-body/REPORT.md
explorations/perf-probes/anyintegral-comprises-where/REPORT.md
explorations/perf-probes/batch-44-trials/REPORT.md
explorations/perf-probes/bound-any-compiled/REPORT.md
explorations/perf-probes/checker-bound-defects/REPORT.md
explorations/perf-probes/checker-library-growth/REPORT.md
explorations/perf-probes/checker-speed-2/REPORT.md
explorations/perf-probes/checker-speed/REPORT.md
explorations/perf-probes/codegen-distance/REPORT.md
explorations/perf-probes/component-summary/REPORT.md
explorations/perf-probes/condition-zeroindexed/REPORT.md
explorations/perf-probes/disk-cache-record/REPORT.md
explorations/perf-probes/dispatch-functional-methods/REPORT.md
explorations/perf-probes/dying-programs/REPORT.md
explorations/perf-probes/existential-reduction/REPORT.md
explorations/perf-probes/export-abstract-codegen/REPORT.md
explorations/perf-probes/export-check-full/REPORT.md
explorations/perf-probes/frames-probe/REPORT.md
explorations/perf-probes/generic-distribute/REPORT.md
explorations/perf-probes/generic-equals/REPORT.md
explorations/perf-probes/helper-calls/REPORT.md
explorations/perf-probes/immutable-arrays/REPORT.md
explorations/perf-probes/integer-power/REPORT.md
explorations/perf-probes/loader-declaring-type/REPORT.md
explorations/perf-probes/microgpt-compiled/REPORT.md
explorations/perf-probes/names/REPORT.md
explorations/perf-probes/nan-check-cost/REPORT.md
explorations/perf-probes/nat/opr-kind-history.md
explorations/perf-probes/nat/size-cost.md
explorations/perf-probes/prelude/natives-binding-probe.md
explorations/perf-probes/prelude/natives-shape.md
explorations/perf-probes/rational-compile/REPORT.md
explorations/perf-probes/readbit-cost/REPORT.md
explorations/perf-probes/self-type-exclusion/REPORT.md
explorations/perf-probes/self-type-idiom/REPORT.md
explorations/perf-probes/switchover-inventory/REPORT.md
explorations/perf-probes/switchover-inventory/probe-x/REPORT.md
explorations/perf-probes/symbolic-operators-2/REPORT.md
explorations/perf-probes/symbolic-operators/REPORT.md
explorations/perf-probes/symbolic-operators/SORT.md
explorations/perf-probes/team-demos/REPORT.md
explorations/perf-probes/trait-generic-method-inference/REPORT.md
explorations/perf-probes/transactions/REPORT.md
explorations/perf-probes/unboxed-store/REPORT.md
explorations/perf-probes/valhalla-ea/REPORT.md
explorations/perf-probes/valhalla-mixed/REPORT.md
explorations/perf-probes/walk-check-time/REPORT.md
explorations/perf-probes/walk-conditional-extension/REPORT.md
explorations/perf-probes/walk-generic-static/REPORT.md
explorations/perf-probes/walk-plain-bound/REPORT.md
explorations/perf-probes/where-clauses/REPORT.md
explorations/reviews/mie-probes/flat-world-for-users.md
explorations/reviews/mie-probes/literature.md
explorations/reviews/mie-probes/patents-forest-rule.md
explorations/reviews/mie-probes/route-c-experiment.md
explorations/run-c4/probes/vocabulary/diag-override.md

== paths named in a line's prose that resolve nowhere (2) ==
library-scalar-extension-review-probes/run-all.sh
tests/ComprisesOwnTypeParameter.fss

```

## plan-moves.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/plan-moves.py --root /home/user/fortress-landing-45 --base f66edcb33 --since 4b11603ba`, exit 0.

```
plan-moves: 27 lines taken out of PLAN.md; PLAN-history.md gained 41 lines, under 9 headings
  gained heading: ### Where we stand
  gained heading: ### Work that can start now, with no decision
  gained heading: ### Phase 5. microGPT compiles
  gained heading: ### Phase 4. The switch-over
  gained heading: ### Phase 6. microGPT fast
  gained heading: ### The consolidation rungs, before the representation program (`representation-design/00-rungs.md`; `reviews/compiler-architecture-review-2026-12-14.md`, section 4)
  gained heading: ### From PLAN's lists of rows, each row its own home
  gained heading: ### The designs and the probe that the research of 2026-12-20 places (`coordinator/CLIMB-BATCH-42.md`, section 5)
  gained heading: ## Climb batch 45's landing, 2026-12-25
LOOK PLAN.md:81, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 34, 461. The line: - Q-walk, walk's work in the batch whose step gives walk the checker's static types, after the switch-over (P-12: walk runs the checker and uses the static coer
LOOK PLAN.md:86, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 632. The line: - The checker: R-579, a numeral's floor and ceiling brackets, `truncate` and `even` through the self-typed `Integral`, and its cure by fork K1 of `coordinator/C
LOOK PLAN.md:87, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 34, 461, 698. The line: - Walk: R-1268, R-1269, R-1270, R-1271 and R-1272 with R-762, and R-1289 and R-1291, walk's generic methods and overrides, as one walk rung (R-1271 with review-
LOOK PLAN.md:262, under "Work that can start now, with no decision": list: it names items in (a) among open ones: 21, 281, 680, 689. The line: - Sources checks, each by a research worker that reads the specification, the restart, the papers, the library and his decisions, at his point of 00:48 UTC on 2
plan-moves: pass; 0 finished lines left in PLAN; 4 PLAN lines to look at

```

## queue-check.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/queue-check.py --root /home/user/fortress-landing-45 --base f66edcb33`, exit 0.

```
queue-check: 699 items, 2 new (722, 723); open 62, consequential 62, routine 0; pass

```

## lengths.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/lengths.py --root /home/user/fortress-landing-45 --base f66edcb33`, exit 0.

```
lengths: 47 entries changed
- F-27: 4051 to 4260 characters (+209), grew past 600
- F-36: 1587 to 1674 characters (+87), grew past 600
- F-71: 3378 to 3447 characters (+69), grew past 600
- F-73: 3891 to 3961 characters (+70), grew past 600
- F-97: 2010 to 2081 characters (+71), grew past 600
- F-126: 586 to 556 characters (-30)
- F-128: 1877 to 1998 characters (+121), grew past 600
- F-137: 3473 to 3678 characters (+205), grew past 600
- F-173: 2744 to 3008 characters (+264), grew past 600
- F-232: 1915 to 1962 characters (+47), grew past 600
- F-252: 5700 to 5914 characters (+214), grew past 600
- F-256: 2236 to 2449 characters (+213), grew past 600
- F-282: 5217 to 5411 characters (+194), grew past 600
- F-316: 1252 to 1344 characters (+92), grew past 600
- F-340: 2068 to 2242 characters (+174), grew past 600
- F-341: 5540 to 5612 characters (+72), grew past 600
- F-347: 3102 to 3377 characters (+275), grew past 600
- F-348: 1849 to 2129 characters (+280), grew past 600
- F-354: 10151 to 8796 characters (-1355), over 600
- F-366: 3796 to 4483 characters (+687), grew past 600
- F-378: 2263 to 2319 characters (+56), grew past 600
- F-380: 6068 to 6300 characters (+232), grew past 600
- F-390: 2393 to 2655 characters (+262), grew past 600
- F-408: 6984 to 7321 characters (+337), grew past 600
- F-417: 3440 to 3454 characters (+14), grew past 600
- F-429: 4325 to 4168 characters (-157), over 600
- F-455: 3499 to 3519 characters (+20), grew past 600
- F-473: 2912 to 3106 characters (+194), grew past 600
- F-505: 4954 to 4955 characters (+1), grew past 600
- F-536: 2247 to 2302 characters (+55), grew past 600
- F-538: 2204 to 2141 characters (-63), over 600
- F-547: 7821 to 7846 characters (+25), grew past 600
- F-558: 1384 to 1402 characters (+18), grew past 600
- F-564: 4484 to 4466 characters (-18), over 600
- F-592: 1510 to 1526 characters (+16), grew past 600
- F-611: 2964 to 2561 characters (-403), over 600
- F-612: 2009 to 2120 characters (+111), grew past 600
- F-640: 2462 to 2555 characters (+93), grew past 600
- F-642: 2118 to 2140 characters (+22), grew past 600
- F-646: 2163 to 2393 characters (+230), grew past 600
- F-653: 1764 to 2096 characters (+332), grew past 600
- F-659: 1594 to 1435 characters (-159), over 600
- F-660: 882 to 937 characters (+55), grew past 600
- F-661: none to 1582 characters (+1582), over 600
- F-662: none to 1352 characters (+1352), over 600
- F-663: none to 1086 characters (+1086), over 600
- P-194: 816 to 783 characters (-33), over 600
lengths: 36 already over 600 grew: F-27 (+209), F-36 (+87), F-71 (+69), F-73 (+70), F-97 (+71), F-128 (+121), F-137 (+205), F-173 (+264), F-232 (+47), F-252 (+214), F-256 (+213), F-282 (+194), F-316 (+92), F-340 (+174), F-341 (+72), F-347 (+275), F-348 (+280), F-366 (+687), F-378 (+56), F-380 (+232), F-390 (+262), F-408 (+337), F-417 (+14), F-455 (+20), F-473 (+194), F-505 (+1), F-536 (+55), F-547 (+25), F-558 (+18), F-592 (+16), F-612 (+111), F-640 (+93), F-642 (+22), F-646 (+230), F-653 (+332), F-660 (+55)
lengths: FACTS.md, at f66edcb33 and now: 945644 to 952899 characters (+7255); 530 to 533 entries (+3); openings 79529 to 80139 characters (+610); 507 to 510 entries over 600 (+3)

```

## openings with a number, record.apply

`python3 -c 
import re, sys
hit = []
for ln in open(sys.argv[1], encoding="utf-8"):
    m = re.match(r"- ([FP]-\d+) \*\*(.+?)\*\*", ln)
    if m and re.search(r"\b[RPF]-\d+", m.group(2)):
        hit.append(m.group(1)); print("%s: %s" % (m.group(1), m.group(2)))
print("openings with a number: " + (", ".join(hit) if hit else "none"))
sys.exit(1 if hit else 0) /home/user/fortress-landing-45/explorations/compile-ladder/climb-batch-45/record-landing/record.apply`, exit 0.

```
openings with a number: none

```

## git diff --stat f66edcb33

`git diff --stat f66edcb33 -- explorations/`, exit 0.

```
 explorations/coordinator/FACTS-history.md     | 270 ++++++++++++++++++++++++++
 explorations/coordinator/FACTS.md             |  89 +++++----
 explorations/coordinator/INDEX.md             |   9 +-
 explorations/coordinator/PLAN-history.md      |  63 ++++++
 explorations/coordinator/PLAN.md              |  51 +++--
 explorations/coordinator/POSITIONS-history.md |   6 +
 explorations/coordinator/POSITIONS.md         |   2 +-
 explorations/coordinator/review-queue.md      |  37 +++-
 explorations/fortress-gap-ledger.md           |   3 +
 9 files changed, 449 insertions(+), 81 deletions(-)

```

