<!-- The record-landing workflow's evidence of the record's checks in the worktree at 2109f3d16, before any change: the record tool's check against the batch's base, the ledger's landing check, the notes without an INDEX line, and the citations of PLAN by line number, written by evidence.py. -->

# The checks at 2109f3d16, before any change

## record.py check --base ad3f58c98

Exit 0.

```
reported, not failing:
  FACTS.md: size: 507 entries over 600 characters: F-7 1123, F-9 654, F-11 2241, F-12 1770, F-18 1997, F-19 923, F-20 1630, F-21 980, F-22 1978, F-23 879, F-24 1262, F-25 1438, F-26 1634, F-27 4326, F-28 619, F-29 1899, F-269 2255, F-291 1333, F-301 1268, F-302 2029, F-348 3435, F-350 4803, F-351 2406, F-355 2233, F-356 1679, F-357 1476, F-358 2213, F-395 1265, F-418 804, F-449 2018, F-460 2711, F-466 2903, F-467 2259, F-480 1042, F-488 2123, F-489 3627, F-497 4064, F-498 2207, F-499 2082, F-500 5237, F-501 2809, F-502 2986, F-505 5062, F-506 2859, F-507 1807, F-508 1347, F-513 3331, F-514 2404, F-515 1589, F-516 2892, F-517 2980, F-519 3151, F-520 2179, F-521 4094, F-525 1348, F-526 3527, F-528 2352, F-530 3094, F-531 2046, F-532 2150, F-533 1233, F-534 1684, F-536 1522, F-537 2109, F-538 1884, F-543 1433, F-544 1663, F-548 1188, F-556 2595, F-557 1167, F-558 1391, F-574 1573, F-575 2083, F-584 1355, F-585 1557, F-592 1717, F-593 2499, F-605 999, F-613 1753, F-618 979, F-625 698, F-626 1128, F-629 1578, F-645 1100, F-646 1911, F-647 1259, F-667 3292, F-668 2289, F-669 2199, F-670 1174, F-671 1189, F-674 1184, F-675 1524, F-676 1662, F-32 2430, F-34 1940, F-35 1360, F-36 1867, F-37 656, F-39 1324, F-41 1285, F-42 4149, F-43 1188, F-44 1762, F-45 1588, F-46 1870, F-47 2068, F-48 620, F-49 990, F-50 1209, F-52 844, F-53 1760, F-57 1714, F-58 2181, F-59 1578, F-60 927, F-61 863, F-62 1855, F-63 1615, F-64 777, F-65 1428, F-67 1681, F-69 1750, F-70 1619, F-71 3535, F-72 821, F-73 4148, F-75 3133, F-76 1456, F-77 730, F-78 1778, F-79 1223, F-80 1173, F-81 867, F-82 631, F-83 1464, F-84 1199, F-85 1668, F-86 772, F-87 1789, F-88 2274, F-89 1808, F-90 1038, F-91 1245, F-92 1979, F-93 1021, F-221 1001, F-225 2728, F-226 1661, F-227 1738, F-231 873, F-232 1962, F-235 1189, F-236 775, F-237 2493, F-240 1452, F-242 1741, F-250 2987, F-251 1871, F-255 4199, F-256 2590, F-265 954, F-266 884, F-267 846, F-268 3091, F-276 931, F-277 3150, F-278 1506, F-281 810, F-282 5723, F-285 1193, F-286 2406, F-287 813, F-290 3067, F-293 1456, F-294 3018, F-296 1611, F-297 1310, F-298 3037, F-299 3223, F-303 1031, F-306 1020, F-307 1509, F-308 1912, F-309 1396, F-310 760, F-311 866, F-312 2009, F-313 1081, F-314 1780, F-320 1551, F-322 1070, F-323 1298, F-325 3445, F-327 1433, F-328 903, F-332 2593, F-333 2823, F-334 762, F-335 1514, F-336 1638, F-337 1143, F-342 3541, F-344 1305, F-364 2080, F-365 3387, F-370 2701, F-376 2828, F-381 1256, F-390 2730, F-391 1377, F-392 1686, F-393 718, F-394 1683, F-396 2198, F-408 7165, F-409 1663, F-410 1315, F-426 970, F-427 814, F-428 1258, F-429 4320, F-431 828, F-438 1020, F-442 1444, F-443 2112, F-444 5544, F-445 1340, F-448 3136, F-450 2985, F-452 1720, F-455 6122, F-458 2377, F-469 2217, F-473 3464, F-474 2205, F-475 1062, F-476 1167, F-477 1282, F-478 1966, F-479 1945, F-481 883, F-482 885, F-483 4003, F-484 1310, F-487 1832, F-491 1496, F-492 1788, F-493 1518, F-495 1476, F-496 1354, F-503 1668, F-504 1461, F-522 2413, F-553 3430, F-562 3156, F-572 2435, F-573 2763, F-577 1480, F-580 1588, F-582 1779, F-586 3303, F-587 1092, F-588 1268, F-596 1469, F-597 2230, F-598 1323, F-599 3453, F-603 3243, F-604 1128, F-606 2239, F-607 2119, F-611 2588, F-612 2253, F-614 1589, F-619 2105, F-621 2043, F-622 2856, F-633 2555, F-634 1173, F-635 922, F-637 1024, F-638 1379, F-642 2127, F-643 1956, F-648 1411, F-649 1523, F-650 1542, F-651 965, F-652 1300, F-653 2173, F-661 1719, F-662 1156, F-663 1536, F-664 1714, F-665 3425, F-666 4094, F-677 2301, F-97 2243, F-98 672, F-99 951, F-100 2556, F-102 851, F-103 749, F-104 844, F-106 1927, F-107 833, F-108 686, F-109 748, F-111 1853, F-113 1202, F-114 630, F-203 1374, F-234 1247, F-283 1222, F-354 8550, F-383 1530, F-404 1321, F-565 3254, F-566 1014, F-570 3431, F-589 4164, F-590 2329, F-591 1496, F-623 1473, F-632 2582, F-654 732, F-655 879, F-673 2944, F-117 1170, F-118 1184, F-119 2935, F-122 1139, F-123 1873, F-124 1119, F-125 663, F-128 2063, F-129 2520, F-130 1355, F-131 1729, F-132 1378, F-133 2271, F-134 744, F-135 1800, F-136 1744, F-137 3766, F-138 1087, F-139 613, F-140 3970, F-141 2716, F-142 1154, F-143 1433, F-144 1226, F-145 1174, F-146 1287, F-147 3393, F-228 2533, F-230 1004, F-239 1164, F-249 1070, F-252 5783, F-253 1632, F-257 3607, F-258 3482, F-259 1218, F-262 1320, F-263 1717, F-270 1644, F-274 1319, F-275 2000, F-280 1289, F-305 1392, F-316 1344, F-318 1776, F-324 1945, F-326 2072, F-329 948, F-331 1613, F-339 4313, F-340 2181, F-341 5676, F-343 1521, F-347 3553, F-349 1993, F-362 1125, F-363 3110, F-366 4827, F-367 2136, F-369 3273, F-372 2384, F-373 2526, F-374 1696, F-375 2241, F-377 2763, F-378 2386, F-380 6963, F-382 1789, F-384 767, F-385 2459, F-386 1611, F-388 2096, F-389 1300, F-397 1210, F-401 1697, F-402 784, F-403 1568, F-405 2847, F-406 1238, F-407 1463, F-411 1471, F-416 1234, F-417 3501, F-419 684, F-420 895, F-432 1043, F-433 3865, F-435 6726, F-437 1670, F-440 681, F-446 1933, F-447 1601, F-451 1883, F-453 2269, F-456 3216, F-464 944, F-468 1352, F-470 1344, F-472 1347, F-486 1652, F-511 3100, F-547 7664, F-549 2424, F-550 2284, F-551 604, F-559 1211, F-561 3651, F-563 3661, F-564 4560, F-567 1981, F-569 2477, F-571 2864, F-600 1688, F-601 1341, F-602 2294, F-610 785, F-615 1297, F-616 710, F-617 723, F-630 2755, F-636 2216, F-639 1566, F-640 4080, F-641 1670, F-656 1745, F-657 982, F-658 1179, F-659 2004, F-660 1002, F-672 2736, F-151 2075, F-152 943, F-154 954, F-155 1041, F-157 1148, F-158 813, F-229 2424, F-264 2433, F-279 871, F-317 753, F-368 4687, F-379 1312, F-421 1568, F-510 1939, F-608 1212, F-624 858, F-163 770, F-165 892, F-166 636, F-167 1122, F-168 1264, F-169 1178, F-170 686, F-171 2179, F-172 1737, F-173 3008, F-174 2969, F-176 1248, F-223 1624, F-271 871, F-272 1162, F-273 1765, F-319 1243, F-345 2407, F-371 1471, F-523 1588, F-524 833, F-594 1942, F-631 1107, F-644 1223, F-180 1885, F-181 1988, F-182 931, F-183 1043, F-184 902, F-185 879, F-627 1593, F-628 1367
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
  FACTS-history.md:9630: from: F-332: explorations/coordinator/process-engineering/queue-triage-2026-11-23.md is no file from the reposito
... (cut at 8000 of 26750 characters)
```

## ledger.py landing-check ad3f58c98

Exit 0.

```
ledger.py landing-check: ad3f58c98..HEAD: no finding
```

## check-index.sh

Exit 1. The studies with several new notes, then the notes without an INDEX line:

```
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

== notes missing from INDEX.md (1) ==
explorations/reviews/batch-46-review.md
```

## The citations of PLAN by line number

0 in the record's own files (PLAN.md, review-queue.md, FACTS.md, POSITIONS.md, INDEX.md, BOOT.md, HELD.md); 10048 in the whole tree, the rest in reports, reviews and batch records, which cite PLAN as it stood when they were written.
