<!-- The record-landing workflow's mechanical checks, round final, in the worktree /home/user/fortress-landing-46 at 2109f3d16: one line per check, then each command with its output, written by checks.sh. -->

# The mechanical checks, round final

- reset: the six record files at 2109f3d16
- words-subset.py: no cut-only.txt, nothing to check
- words-subset.py, every POSITIONS line of final.apply: exit 1 (information)
- record.py apply final.apply: pass
- ledger-clarity/apply.py final.rewrite: pass
- ledger.py add, row line 1 of rows.add, in "12. The compiled path: constructs, crashes and the switch-over": pass
  - row 1853, in "12. The compiled path: constructs, crashes and the switch-over"
- record.py check --base 2109f3d16: pass
- ledger.py check: pass
- ledger.py landing-check ad3f58c98: pass
- check-index.sh: pass
- plan-moves.py: pass
  - plan-moves.py lists 3 PLAN lines to look at (its LOOK lines below)
- queue-check.py: pass
- lengths.py: pass
  - lengths.py: already over 600, and grew: F-18 (+95), F-78 (+90), F-106 (+36), F-180 (+345), F-183 (+300), F-278 (+434), F-333 (+139), F-347 (+197), F-348 (+471), F-350 (+162), F-354 (+198), F-366 (+412), F-383 (+12), F-386 (+29), F-408 (+108), F-433 (+247), F-442 (+179), F-443 (+230), F-455 (+1013), F-456 (+130), F-483 (+771), F-487 (+18), F-492 (+69), F-493 (+52), F-503 (+209), F-504 (+48), F-508 (+416), F-547 (+109), F-558 (+16), F-561 (+226), F-562 (+21), F-563 (+113), F-565 (+141), F-572 (+290), F-574 (+147), F-603 (+135), F-629 (+222), F-639 (+97), F-671 (+169), P-39 (+42), P-186 (+30)
  - lengths.py: FACTS.md, at 2109f3d16 and now: 985511 to 991197 characters (+5686); 528 to 529 entries (+1); openings 76385 to 75580 characters (-805); 507 to 508 entries over 600 (+1)
- openings with a number, final.apply: pass
  - openings with a number: none
- git diff --stat 2109f3d16: pass

Every check passes.

## words-subset.py, every POSITIONS line of final.apply

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../record-clarity/words-subset.py /home/user/fortress-landing-46/tmp/positions.Og3J0b --root /home/user/fortress-landing-46`, exit 1.

```
P-186: adds and, of, use, tex`, definition, generators
P-188: adds fss`, fsi`
P-189: adds fss` x2, fsi`
P-39: adds of, a, errors, holds, that, programmer, is, shown, `fortresslibrary`, also, those, only, follow, from, another, fourteen, their, two
P-175: adds it
words-subset: 5 entries, 5 add words

```

## record.py apply final.apply

`python3 /home/user/fortress-landing-46/explorations/coordinator/tools/record.py apply /home/user/fortress-landing-46/explorations/compile-ladder/climb-batch-46/record-landing/final.apply --by climb batch 46 landing workflow (Opus)`, exit 0.

```
F-333: rewritten
F-483: rewritten
F-492: rewritten
F-493: rewritten
F-140: rewritten
F-183: rewritten
F-350: rewritten
F-354: rewritten
F-373: rewritten
F-383: rewritten
F-404: rewritten
F-408: rewritten
F-456: rewritten
F-521: rewritten
F-525: rewritten
F-547: rewritten
F-549: rewritten
F-556: rewritten
F-557: rewritten
F-558: rewritten
F-561: rewritten
F-562: rewritten
F-563: rewritten
F-564: rewritten
F-565: rewritten
F-567: rewritten
F-572: rewritten
F-574: rewritten
F-602: rewritten
F-603: rewritten
F-18: rewritten
F-282: rewritten
F-487: rewritten
F-504: rewritten
P-186: rewritten
P-188: rewritten
P-189: rewritten
F-278: rewritten
F-366: rewritten
F-443: rewritten
F-671: rewritten
F-675: rewritten
F-629: rewritten
F-348: rewritten
F-283: rewritten
F-433: rewritten
F-78: rewritten
F-386: rewritten
F-639: rewritten
F-347: rewritten
F-442: rewritten
P-39: rewritten
P-175: rewritten
F-503: rewritten
F-106: rewritten
F-180: rewritten
F-290: rewritten
F-97: rewritten
F-508: rewritten
F-372: merged into F-455
F-455: F-372 merged in, rewritten
F-83: rewritten
F-678: added
F-679: added

```

## ledger-clarity/apply.py final.rewrite

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../ledger-clarity/apply.py /home/user/fortress-landing-46/tmp/rows.s70xNK --root /home/user/fortress-landing-46`, exit 0.

```
row 1843: rewritten (1115 characters); its earlier line is in fortress-gap-ledger-history.md
row 773: rewritten (1105 characters); its earlier line is in fortress-gap-ledger-history.md
row 1442: rewritten (939 characters); its earlier line is in fortress-gap-ledger-history.md
row 699: rewritten (1104 characters); its earlier line is in fortress-gap-ledger-history.md
apply.py: 4 changes

```

## ledger.py add, row line 1 of rows.add, in "12. The compiled path: constructs, crashes and the switch-over"

`python3 /home/user/fortress-landing-46/explorations/coordinator/tools/ledger.py add /home/user/fortress-landing-46/tmp/adds.FZEN7W/row-1.txt --section 12. The compiled path: constructs, crashes and the switch-over`, exit 0.

```
row 1853, in "12. The compiled path: constructs, crashes and the switch-over"
rows that cite the same files: 406, 446, 518, 537, 538, 682, 712, 751, 752, 756, 767, 773, 803, 850, 905, 1212, 1241, 1346, 1377, 1442 and 2 more

```

## record.py check --base 2109f3d16

`python3 /home/user/fortress-landing-46/explorations/coordinator/tools/record.py check --base 2109f3d16`, exit 0.

```
reported, not failing:
  FACTS.md: size: 508 entries over 600 characters: F-7 1123, F-9 654, F-11 2241, F-12 1770, F-18 2092, F-19 923, F-20 1630, F-21 980, F-22 1978, F-23 879, F-24 1262, F-25 1438, F-26 1634, F-27 4326, F-28 619, F-29 1899, F-269 2255, F-291 1333, F-301 1268, F-302 2029, F-348 3906, F-350 4965, F-351 2406, F-355 2233, F-356 1679, F-357 1476, F-358 2213, F-395 1265, F-418 804, F-449 2018, F-460 2711, F-466 2903, F-467 2259, F-480 1042, F-488 2123, F-489 3627, F-497 4064, F-498 2207, F-499 2082, F-500 5237, F-501 2809, F-502 2986, F-505 5062, F-506 2859, F-507 1807, F-508 1763, F-513 3331, F-514 2404, F-515 1589, F-516 2892, F-517 2980, F-519 3151, F-520 2179, F-521 4048, F-525 1219, F-526 3527, F-528 2352, F-530 3094, F-531 2046, F-532 2150, F-533 1233, F-534 1684, F-536 1522, F-537 2109, F-538 1884, F-543 1433, F-544 1663, F-548 1188, F-556 2529, F-557 1140, F-558 1407, F-574 1720, F-575 2083, F-584 1355, F-585 1557, F-592 1717, F-593 2499, F-605 999, F-613 1753, F-618 979, F-625 698, F-626 1128, F-629 1800, F-645 1100, F-646 1911, F-647 1259, F-667 3292, F-668 2289, F-669 2199, F-670 1174, F-671 1358, F-674 1184, F-675 1496, F-676 1662, F-32 2430, F-34 1940, F-35 1360, F-36 1867, F-37 656, F-39 1324, F-41 1285, F-42 4149, F-43 1188, F-44 1762, F-45 1588, F-46 1870, F-47 2068, F-48 620, F-49 990, F-50 1209, F-52 844, F-53 1760, F-57 1714, F-58 2181, F-59 1578, F-60 927, F-61 863, F-62 1855, F-63 1615, F-64 777, F-65 1428, F-67 1681, F-69 1750, F-70 1619, F-71 3535, F-72 821, F-73 4148, F-75 3133, F-76 1456, F-77 730, F-78 1868, F-79 1223, F-80 1173, F-81 867, F-82 631, F-83 633, F-84 1199, F-85 1668, F-86 772, F-87 1789, F-88 2274, F-89 1808, F-90 1038, F-91 1245, F-92 1979, F-93 1021, F-221 1001, F-225 2728, F-226 1661, F-227 1738, F-231 873, F-232 1962, F-235 1189, F-236 775, F-237 2493, F-240 1452, F-242 1741, F-250 2987, F-251 1871, F-255 4199, F-256 2590, F-265 954, F-266 884, F-267 846, F-268 3091, F-276 931, F-277 3150, F-278 1940, F-281 810, F-282 5720, F-285 1193, F-286 2406, F-287 813, F-290 2640, F-293 1456, F-294 3018, F-296 1611, F-297 1310, F-298 3037, F-299 3223, F-303 1031, F-306 1020, F-307 1509, F-308 1912, F-309 1396, F-310 760, F-311 866, F-312 2009, F-313 1081, F-314 1780, F-320 1551, F-322 1070, F-323 1298, F-325 3445, F-327 1433, F-328 903, F-332 2593, F-333 2962, F-334 762, F-335 1514, F-336 1638, F-337 1143, F-342 3541, F-344 1305, F-364 2080, F-365 3387, F-370 2701, F-376 2828, F-381 1256, F-390 2730, F-391 1377, F-392 1686, F-393 718, F-394 1683, F-396 2198, F-408 7273, F-409 1663, F-410 1315, F-426 970, F-427 814, F-428 1258, F-429 4320, F-431 828, F-438 1020, F-442 1623, F-443 2342, F-444 5544, F-445 1340, F-448 3136, F-450 2985, F-452 1720, F-455 7135, F-458 2377, F-469 2217, F-473 3464, F-474 2205, F-475 1062, F-476 1167, F-477 1282, F-478 1966, F-479 1945, F-481 883, F-482 885, F-483 4774, F-484 1310, F-487 1850, F-491 1496, F-492 1857, F-493 1570, F-495 1476, F-496 1354, F-503 1877, F-504 1509, F-522 2413, F-553 3430, F-562 3177, F-572 2725, F-573 2763, F-577 1480, F-580 1588, F-582 1779, F-586 3303, F-587 1092, F-588 1268, F-596 1469, F-597 2230, F-598 1323, F-599 3453, F-603 3378, F-604 1128, F-606 2239, F-607 2119, F-611 2588, F-612 2253, F-614 1589, F-619 2105, F-621 2043, F-622 2856, F-633 2555, F-634 1173, F-635 922, F-637 1024, F-638 1379, F-642 2127, F-643 1956, F-648 1411, F-649 1523, F-650 1542, F-651 965, F-652 1300, F-653 2173, F-661 1719, F-662 1156, F-663 1536, F-664 1714, F-665 3425, F-666 4094, F-677 2301, F-679 998, F-97 2205, F-98 672, F-99 951, F-100 2556, F-102 851, F-103 749, F-104 844, F-106 1963, F-107 833, F-108 686, F-109 748, F-111 1853, F-113 1202, F-114 630, F-203 1374, F-234 1247, F-283 1155, F-354 8748, F-383 1542, F-404 1236, F-565 3395, F-566 1014, F-570 3431, F-589 4164, F-590 2329, F-591 1496, F-623 1473, F-632 2582, F-654 732, F-655 879, F-673 2944, F-678 912, F-117 1170, F-118 1184, F-119 2935, F-122 1139, F-123 1873, F-124 1119, F-125 663, F-128 2063, F-129 2520, F-130 1355, F-131 1729, F-132 1378, F-133 2271, F-134 744, F-135 1800, F-136 1744, F-137 3766, F-138 1087, F-139 613, F-140 3956, F-141 2716, F-142 1154, F-143 1433, F-144 1226, F-145 1174, F-146 1287, F-147 3393, F-228 2533, F-230 1004, F-239 1164, F-249 1070, F-252 5783, F-253 1632, F-257 3607, F-258 3482, F-259 1218, F-262 1320, F-263 1717, F-270 1644, F-274 1319, F-275 2000, F-280 1289, F-305 1392, F-316 1344, F-318 1776, F-324 1945, F-326 2072, F-329 948, F-331 1613, F-339 4313, F-340 2181, F-341 5676, F-343 1521, F-347 3750, F-349 1993, F-362 1125, F-363 3110, F-366 5239, F-367 2136, F-369 3273, F-373 2515, F-374 1696, F-375 2241, F-377 2763, F-378 2386, F-380 6963, F-382 1789, F-384 767, F-385 2459, F-386 1640, F-388 2096, F-389 1300, F-397 1210, F-401 1697, F-402 784, F-403 1568, F-405 2847, F-406 1238, F-407 1463, F-411 1471, F-416 1234, F-417 3501, F-419 684, F-420 895, F-432 1043, F-433 4112, F-435 6726, F-437 1670, F-440 681, F-446 1933, F-447 1601, F-451 1883, F-453 2269, F-456 3346, F-464 944, F-468 1352, F-470 1344, F-472 1347, F-486 1652, F-511 3100, F-547 7773, F-549 2419, F-550 2284, F-551 604, F-559 1211, F-561 3877, F-563 3774, F-564 4516, F-567 1875, F-569 2477, F-571 2864, F-600 1688, F-601 1341, F-602 2284, F-610 785, F-615 1297, F-616 710, F-617 723, F-630 2755, F-636 2216, F-639 1663, F-640 4080, F-641 1670, F-656 1745, F-657 982, F-658 1179, F-659 2004, F-660 1002, F-672 2736, F-151 2075, F-152 943, F-154 954, F-155 1041, F-157 1148, F-158 813, F-229 2424, F-264 2433, F-279 871, F-317 753, F-368 4687, F-379 1312, F-421 1568, F-510 1939, F-608 1212, F-624 858, F-163 770, F-165 892, F-166 636, F-167 1122, F-168 1264, F-169 1178, F-170 686, F-171 2179, F-172 1737, F-173 3008, F-174 2969, F-176 1248, F-223 1624, F-271 871, F-272 1162, F-273 1765, F-319 1243, F-345 2407, F-371 1471, F-523 1588, F-524 833, F-594 1942, F-631 1107, F-644 1223, F-180 2230, F-181 1988, F-182 931, F-183 1343, F-184 902, F-185 879, F-627 1593, F-628 1367
  FACTS-history.md:833: from: F-58: explorations/reviews/numerics-plan-fable.md is no file from the repository root or from explorations/
  FACTS-history.md:881: from: F-66: no heading of explorations/coordinator/climb-batch-workflow.md holds "The checker count, and a rung whose test is that stage"
  FACTS-history.md:905: from: F-70: explorations/reviews/numerics-plan-coordinator/measure-C.md is no file from the repository root or from explorations/
  FACTS-history.md:1193: from: F-121: explorations/coordinator/process-engineering/facts-slice-2.md is no file from the repository root or from explorations/
  FACTS-history.md:1459: from: F-169: explorations/reviews/numerics-plan-coordinator/measure-C.md is no file from the repository root or from explorations/
  FACTS-history.md:1771: from: F-111: no heading of explorations/coordinator/climb-batch-workflow.md holds "Rules weighed by what they cost against what they protect"
  FACTS-history.md:2757: from: F-245: explorations/coordinator/postmortem-2026-10-19-haiku/part-1-evening-and-morning.md is no file from the repository root or from explorations/
  FACTS-history.md:9578: from: F-342: no heading of explorations/coordinator/HELD.md holds "Held in chat (2026-11-23)"
  FACTS-history.md:9584: from: F-345: no heading of explorations/coordinator/HELD.md holds "Held in chat (2026-11-23)"
  FACTS-history.md:9590: from: F-323: no heading of explorations/coordinator/HELD.md holds "Held in chat (2026-11-23)"
  FACTS-history.md:9596: from: F-324: no heading of explorations/coordinator/HELD.md holds "Held in chat (2026-11-23)"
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
 
... (cut at 12000 characters)
```

## ledger.py check

`python3 /home/user/fortress-landing-46/explorations/coordinator/tools/ledger.py check --summary`, exit 0.

```
ledger.py check: fortress-gap-ledger.md, 1852 rows, 0 fail the template

```

## ledger.py landing-check ad3f58c98

`python3 /home/user/fortress-landing-46/explorations/coordinator/tools/ledger.py landing-check ad3f58c98`, exit 0.

```
ledger.py landing-check: ad3f58c98..HEAD: no finding

```

## check-index.sh

`bash explorations/coordinator/check-index.sh`, exit 0.

```
INDEX.md check — 2109f3d16f
notes in scope: 681   index entries: 792

== studies with three new notes or more (3) ==
One line for the result. The notes that only feed it go into the folder's evidence/ by git mv, and get no line; a note that answers a question of its own keeps its line.
explorations/compile-ladder/plan-46: 3 new
  the result: none named REPORT, RESULTS or RANKED
  the others: LAUNCH.md, ask-720.md, before-the-launch.md
explorations/coordinator/process-engineering/workbench: 4 new
  the result: none named REPORT, RESULTS or RANKED
  the others: DESIGN.md, README.md, REQUIREMENTS.md, STUDIES.md
explorations/coordinator/process-engineering/workbench/reading-blocks: 7 new
  the result: none named REPORT, RESULTS or RANKED
  the others: ACROSS.md, NEW-TALK.md, OLD-TALK.md, PILOT.md, READING.md, SCHEME.md, TRIAL.md

== notes missing from INDEX.md (0) ==

== index lines naming a file that does not exist (0) ==

== index lines outside the note set, informational (100) ==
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
explorations/compile-ladder/plan-46/LAUNCH.md
explorations/compile-ladder/plan-46/ask-720.md
explorations/compile-ladder/plan-46/before-the-launch.md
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
explorations/perf-probes/all-errors/REPORT.md
explorations/perf-probes/anyintegral-comprises-where/REPORT.md
explorations/perf-probes/batch-44-trials/REPORT.md
explorations/perf-probes/bound-any-compiled/REPORT.md
explorations/perf-probes/checker-bound-defects/REPORT.md
explorations/perf-probes/checker-library-growth/REPORT.md
explorations/perf-probes/checker-speed-2/REPORT.md
explorations/perf-probes/checker-speed/REPORT.md
explorations/perf-probes/class-check-gate/REPORT.md
explorations/perf-probes/class-plan/REPORT.md
explorations/perf-probes/codegen-distance/REPORT.md
explorations/perf-probes/component-summary/REPORT.md
explorations/perf-probes/condition-zeroindexed/REPORT.md
explorations/perf-probes/dead-code/REPORT.md
explorations/perf-probes/disk-cache-record/REPORT.md
explorations/perf-probes/dispatch-functional-methods/REPORT.md
explorations/perf-probes/dying-programs/REPORT.md
explorations/perf-probes/entry/REPORT.md
explorations/perf-probes/existential-reduction/REPORT.md
explorations/perf-probes/export-abstract-codegen/REPORT.md
explorations/perf-probes/export-check-full/REPORT.md
explorations/perf-probes/facts-fields/REPORT.md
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
explorations/perf-probes/native-node/REPORT.md
explorations/perf-probes/one-evaluator/REPORT.md
explorations/perf-probes/place-and-form/REPORT.md
explorations/perf-probes/prelude/natives-binding-probe.md
explorations/perf-probes/prelude/natives-shape.md
explorations/perf-probes/rational-compile/REPORT.md
explorations/perf-probes/readbit-cost/REPORT.md
explorations/perf-probes/runtime-alone/REPORT.md
explorations/perf-probes/self-type-exclusion/REPORT.md
explorations/perf-probes/self-type-idiom/REPORT.md
explorations/perf-probes/switchover-inventory/REPORT.md
explorations/perf-probes/switchover-inventory/probe-x/REPORT.md
explorations/perf-probes/symbolic-operators-2/REPORT.md
explorations/perf-probes/symbolic-operators/REPORT.md
explorations/perf-probes/symbolic-operators/SORT.md
explorations/perf-probes/team-demos/REPORT.md
explorations/perf-probes/together/REPORT.md
explorations/perf-probes/trait-generic-method-inference/REPORT.md
explorations/perf-probes/transactions/REPORT.md
explorations/perf-probes/tree-check/REPORT.md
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

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/plan-moves.py --root /home/user/fortress-landing-46 --base 2109f3d16 --since ad3f58c98`, exit 0.

```
plan-moves: 39 lines taken out of PLAN.md; PLAN-history.md gained 55 lines, under 11 headings
  gained heading: ### Where we stand
  gained heading: ### Work that can start now, with no decision
  gained heading: ### Phase 5. microGPT compiles
  gained heading: ### Phase 4. The switch-over
  gained heading: ### Phase 3's candidates at its end
  gained heading: ### Phase 6. microGPT fast
  gained heading: ### The dispatch suite's later rungs, and the collision review's leftovers
  gained heading: ### The consolidation rungs, before the representation program (`representation-design/00-rungs.md`; `reviews/compiler-architecture-review-2026-12-14.md`, section 4)
  gained heading: ### From PLAN's lists of rows, each row its own home
  gained heading: ## Climb batch 46's landing, 2026-12-26
  gained heading: ### Work that can start now, with no decision: a line that the landing of climb batch 46 found built, `b9612da229`, `90d118d8c4` and `a74b8bbc1f`
LOOK PLAN.md:98, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 34, 461. The line: - Q-walk, walk's work in the batch whose step gives walk the checker's static types, after the switch-over (P-12: walk runs the checker and uses the static coer
LOOK PLAN.md:104, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 34, 461, 698, 720. The line: - Walk: R-1268, R-1269, R-1270, R-1271 and R-1272 with R-762, and R-1289 and R-1291, walk's generic methods and overrides, as one walk rung (R-1271 with review-
LOOK PLAN.md:279, under "Work that can start now, with no decision": list: it names items in (a) among open ones: 21, 281, 680, 689. The line: - Sources checks, each by a research worker that reads the specification, the restart, the papers, the library and his decisions, at his point of 00:48 UTC on 2
plan-moves: pass; 0 finished lines left in PLAN; 3 PLAN lines to look at

```

## queue-check.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/queue-check.py --root /home/user/fortress-landing-46 --base 2109f3d16`, exit 0.

```
queue-check: 701 items, 1 new (725); open 58, consequential 58, routine 0; pass

```

## lengths.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/lengths.py --root /home/user/fortress-landing-46 --base 2109f3d16`, exit 0.

```
lengths: 64 entries changed
- F-18: 1997 to 2092 characters (+95), grew past 600
- F-78: 1778 to 1868 characters (+90), grew past 600
- F-83: 1464 to 633 characters (-831), over 600
- F-97: 2243 to 2205 characters (-38), over 600
- F-106: 1927 to 1963 characters (+36), grew past 600
- F-140: 3970 to 3956 characters (-14), over 600
- F-180: 1885 to 2230 characters (+345), grew past 600
- F-183: 1043 to 1343 characters (+300), grew past 600
- F-278: 1506 to 1940 characters (+434), grew past 600
- F-282: 5723 to 5720 characters (-3), over 600
- F-283: 1222 to 1155 characters (-67), over 600
- F-290: 3067 to 2640 characters (-427), over 600
- F-333: 2823 to 2962 characters (+139), grew past 600
- F-347: 3553 to 3750 characters (+197), grew past 600
- F-348: 3435 to 3906 characters (+471), grew past 600
- F-350: 4803 to 4965 characters (+162), grew past 600
- F-354: 8550 to 8748 characters (+198), grew past 600
- F-366: 4827 to 5239 characters (+412), grew past 600
- F-372: 2384 to gone characters (-2384)
- F-373: 2526 to 2515 characters (-11), over 600
- F-383: 1530 to 1542 characters (+12), grew past 600
- F-386: 1611 to 1640 characters (+29), grew past 600
- F-404: 1321 to 1236 characters (-85), over 600
- F-408: 7165 to 7273 characters (+108), grew past 600
- F-433: 3865 to 4112 characters (+247), grew past 600
- F-442: 1444 to 1623 characters (+179), grew past 600
- F-443: 2112 to 2342 characters (+230), grew past 600
- F-455: 6122 to 7135 characters (+1013), grew past 600
- F-456: 3216 to 3346 characters (+130), grew past 600
- F-483: 4003 to 4774 characters (+771), grew past 600
- F-487: 1832 to 1850 characters (+18), grew past 600
- F-492: 1788 to 1857 characters (+69), grew past 600
- F-493: 1518 to 1570 characters (+52), grew past 600
- F-503: 1668 to 1877 characters (+209), grew past 600
- F-504: 1461 to 1509 characters (+48), grew past 600
- F-508: 1347 to 1763 characters (+416), grew past 600
- F-521: 4094 to 4048 characters (-46), over 600
- F-525: 1348 to 1219 characters (-129), over 600
- F-547: 7664 to 7773 characters (+109), grew past 600
- F-549: 2424 to 2419 characters (-5), over 600
- F-556: 2595 to 2529 characters (-66), over 600
- F-557: 1167 to 1140 characters (-27), over 600
- F-558: 1391 to 1407 characters (+16), grew past 600
- F-561: 3651 to 3877 characters (+226), grew past 600
- F-562: 3156 to 3177 characters (+21), grew past 600
- F-563: 3661 to 3774 characters (+113), grew past 600
- F-564: 4560 to 4516 characters (-44), over 600
- F-565: 3254 to 3395 characters (+141), grew past 600
- F-567: 1981 to 1875 characters (-106), over 600
- F-572: 2435 to 2725 characters (+290), grew past 600
- F-574: 1573 to 1720 characters (+147), grew past 600
- F-602: 2294 to 2284 characters (-10), over 600
- F-603: 3243 to 3378 characters (+135), grew past 600
- F-629: 1578 to 1800 characters (+222), grew past 600
- F-639: 1566 to 1663 characters (+97), grew past 600
- F-671: 1189 to 1358 characters (+169), grew past 600
- F-675: 1524 to 1496 characters (-28), over 600
- F-678: none to 912 characters (+912), over 600
- F-679: none to 998 characters (+998), over 600
- P-39: 1239 to 1281 characters (+42), grew past 600
- P-175: 1699 to 1675 characters (-24), over 600
- P-186: 1476 to 1506 characters (+30), grew past 600
- P-188: 1056 to 1018 characters (-38), over 600
- P-189: 1319 to 1204 characters (-115), over 600
lengths: 41 already over 600 grew: F-18 (+95), F-78 (+90), F-106 (+36), F-180 (+345), F-183 (+300), F-278 (+434), F-333 (+139), F-347 (+197), F-348 (+471), F-350 (+162), F-354 (+198), F-366 (+412), F-383 (+12), F-386 (+29), F-408 (+108), F-433 (+247), F-442 (+179), F-443 (+230), F-455 (+1013), F-456 (+130), F-483 (+771), F-487 (+18), F-492 (+69), F-493 (+52), F-503 (+209), F-504 (+48), F-508 (+416), F-547 (+109), F-558 (+16), F-561 (+226), F-562 (+21), F-563 (+113), F-565 (+141), F-572 (+290), F-574 (+147), F-603 (+135), F-629 (+222), F-639 (+97), F-671 (+169), P-39 (+42), P-186 (+30)
lengths: FACTS.md, at 2109f3d16 and now: 985511 to 991197 characters (+5686); 528 to 529 entries (+1); openings 76385 to 75580 characters (-805); 507 to 508 entries over 600 (+1)

```

## openings with a number, final.apply

`python3 -c 
import re, sys
hit = []
for ln in open(sys.argv[1], encoding="utf-8"):
    m = re.match(r"- ([FP]-\d+) \*\*(.+?)\*\*", ln)
    if m and re.search(r"\b[RPF]-\d+", m.group(2)):
        hit.append(m.group(1)); print("%s: %s" % (m.group(1), m.group(2)))
print("openings with a number: " + (", ".join(hit) if hit else "none"))
sys.exit(1 if hit else 0) /home/user/fortress-landing-46/explorations/compile-ladder/climb-batch-46/record-landing/final.apply`, exit 0.

```
openings with a number: none

```

## git diff --stat 2109f3d16

`git diff --stat 2109f3d16 -- explorations/`, exit 0.

```
 explorations/coordinator/FACTS-history.md         | 350 ++++++++++++++++++++++
 explorations/coordinator/FACTS.md                 | 115 +++----
 explorations/coordinator/INDEX.md                 |   5 +-
 explorations/coordinator/PLAN-history.md          |  81 +++++
 explorations/coordinator/PLAN.md                  |  77 +++--
 explorations/coordinator/POSITIONS-history.md     |  30 ++
 explorations/coordinator/POSITIONS.md             |  10 +-
 explorations/coordinator/review-queue-history.md  |  16 +-
 explorations/coordinator/review-queue.md          |  18 +-
 explorations/fortress-gap-ledger-history.md       |  24 ++
 explorations/fortress-gap-ledger.md               |   9 +-
 explorations/representation-design/05-variance.md |   8 +-
 12 files changed, 618 insertions(+), 125 deletions(-)

```

