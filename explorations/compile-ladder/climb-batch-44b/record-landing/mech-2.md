<!-- The record-landing workflow's mechanical checks, round 2, in the worktree /home/user/fortress-landing-44b at 4c2932f31: one line per check, then each command with its output, written by checks.sh. -->

# The mechanical checks, round 2

- reset: the six record files at 4c2932f31
- cut-only.txt: 2 of the 2 entries that cut-only.txt names have a line in the apply file
- words-subset.py, the cut-only lines (P-46 P-49): pass
- words-subset.py, every POSITIONS line of record.apply: exit 1 (information)
- record.py apply record.apply: pass
- ledger-clarity/apply.py rows.rewrite: pass
- ledger.py add: no rows.add, no row added
- record.py check --base 4c2932f31: pass
- ledger.py check: pass
- ledger.py landing-check a45ec22de: pass
- check-index.sh: pass
- plan-moves.py: pass
  - plan-moves.py lists 4 PLAN lines to look at (its LOOK lines below)
- queue-check.py: pass
- lengths.py: pass
  - lengths.py: already over 600, and grew: F-36 (+85), F-71 (+254), F-118 (+47), F-129 (+125), F-131 (+87), F-147 (+184), F-151 (+216), F-158 (+224), F-173 (+429), F-174 (+81), F-181 (+488), F-237 (+15), F-240 (+321), F-255 (+79), F-280 (+91), F-283 (+138), F-294 (+10), F-339 (+365), F-345 (+110), F-366 (+111), F-390 (+328), F-443 (+863), F-473 (+371), F-562 (+7), F-586 (+238), F-589 (+544), F-596 (+53), F-597 (+84), F-599 (+54), F-602 (+17), F-606 (+40), F-630 (+505), F-638 (+16), F-639 (+37), F-644 (+90), P-165 (+117), P-173 (+155), P-210 (+4), P-211 (+134)
  - lengths.py: FACTS.md, at 4c2932f31 and now: 916424 to 915813 characters (-611); 518 to 515 entries (-3); openings 79075 to 77417 characters (-1658); 494 to 492 entries over 600 (-2)
- openings with a number, record.apply: pass
  - openings with a number: none
- git diff --stat 4c2932f31: pass

Every check passes.

## words-subset.py, the cut-only lines (P-46 P-49)

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../record-clarity/words-subset.py /home/user/fortress-landing-44b/tmp/cut-only.ZrJ9bL --root /home/user/fortress-landing-44b`, exit 0.

```
words-subset: 2 entries, 0 add words

```

## words-subset.py, every POSITIONS line of record.apply

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../record-clarity/words-subset.py /home/user/fortress-landing-44b/tmp/positions.HIzuNk --root /home/user/fortress-landing-44b`, exit 1.

```
P-39: adds rungs, three
P-79: adds demo, is x2, a, holds, how, run
P-165: adds ` x2, it x2, two, so, is, since, value, between, both x2, one, numbers, library's, by, compare, does, paths, same, answer, p-209, gives, all, them, how, worker's, choice, declared
P-210: adds three, whose
P-211: adds by, step, of, the x3, what, it, once, not, coordinator's, reading, curator's, word, build's, own, this, kind, goes, `fortress, run`, checks, runs
P-173: adds a x3, numeral, type, where, beside, value, takes x3, the, for, only, counts, as, declaration, both, at, so, `10, n`, `zz64`, `n`, stays, `zz32`, since, power, an, exponent, any, integer, f-599, is, `any`, wider, `seqv`, which, team's, later, decision, wins
words-subset: 9 entries, 6 add words

```

## record.py apply record.apply

`python3 /home/user/fortress-landing-44b/explorations/coordinator/tools/record.py apply /home/user/fortress-landing-44b/explorations/compile-ladder/climb-batch-44b/record-landing/record.apply --by climb batch 44b landing workflow (Opus)`, exit 0.

```
F-17: merged into F-589
F-589: F-17 merged in, rewritten
F-25: rewritten
F-36: rewritten
F-37: rewritten
F-71: rewritten
F-97: rewritten
F-133: rewritten
F-147: rewritten
F-173: rewritten
F-174: rewritten
F-229: rewritten
F-237: rewritten
F-240: rewritten
F-255: rewritten
F-283: rewritten
F-294: rewritten
F-334: rewritten
F-345: rewritten
F-354: rewritten
F-366: rewritten
F-443: rewritten
F-449: rewritten
F-522: rewritten
F-562: rewritten
F-583: merged into F-630
F-630: F-583 merged in, rewritten
F-586: rewritten
F-596: rewritten
F-597: rewritten
F-606: rewritten
F-620: merged into F-444
F-444: F-620 merged in
F-623: rewritten
F-624: rewritten
F-625: rewritten
F-633: rewritten
F-634: rewritten
F-644: rewritten
F-131: rewritten
F-390: rewritten
F-602: rewritten
F-610: rewritten
F-129: rewritten
F-181: rewritten
F-280: rewritten
F-339: rewritten
F-473: rewritten
F-151: rewritten
F-158: rewritten
P-39: rewritten
P-79: rewritten
P-165: rewritten
P-209: rewritten
P-210: rewritten
P-211: rewritten
P-46: rewritten
P-49: rewritten
P-173: rewritten
F-599: rewritten
F-118: rewritten
F-603: rewritten
F-631: rewritten
F-637: rewritten
F-638: rewritten
F-639: rewritten
F-640: rewritten
F-643: rewritten

```

## ledger-clarity/apply.py rows.rewrite

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../ledger-clarity/apply.py /home/user/fortress-landing-44b/tmp/rows.9UPwAa --root /home/user/fortress-landing-44b`, exit 0.

```
row 1079: rewritten (895 characters); its earlier line is in fortress-gap-ledger-history.md
apply.py: 1 changes

```

## record.py check --base 4c2932f31

`python3 /home/user/fortress-landing-44b/explorations/coordinator/tools/record.py check --base 4c2932f31`, exit 0.

```
reported, not failing:
  FACTS.md: size: 492 entries over 600 characters: F-7 1123, F-9 654, F-11 2241, F-12 1745, F-18 2042, F-19 923, F-20 1630, F-21 980, F-22 1978, F-23 879, F-24 1262, F-25 1438, F-26 1634, F-27 4051, F-28 619, F-29 1899, F-269 2255, F-291 1430, F-301 1192, F-302 2029, F-348 1849, F-350 4777, F-351 2483, F-355 2233, F-356 1679, F-357 1476, F-358 2213, F-395 1265, F-418 804, F-449 2223, F-460 2711, F-466 2903, F-467 2259, F-480 1042, F-488 2096, F-489 3965, F-497 3838, F-498 1665, F-499 1900, F-500 5237, F-501 2809, F-502 2649, F-505 4274, F-506 2858, F-507 1854, F-508 1349, F-512 1393, F-513 2738, F-514 2118, F-515 1176, F-516 2337, F-517 2711, F-518 1276, F-519 3585, F-520 1865, F-521 3914, F-525 1350, F-526 2816, F-527 1803, F-528 1589, F-529 1273, F-530 2124, F-531 1369, F-532 2150, F-533 1175, F-534 2196, F-535 1234, F-536 2247, F-537 1615, F-538 2104, F-541 752, F-542 650, F-543 800, F-544 882, F-545 1073, F-546 751, F-548 1188, F-556 2595, F-557 1172, F-558 1384, F-574 1568, F-575 1978, F-584 1140, F-585 1321, F-592 1510, F-593 1281, F-605 1004, F-613 1759, F-618 979, F-625 732, F-626 734, F-629 1578, F-645 1166, F-32 2381, F-34 1948, F-35 1360, F-36 1137, F-37 656, F-39 1324, F-41 1285, F-42 945, F-43 1188, F-44 1762, F-45 1588, F-46 1870, F-47 2068, F-48 620, F-49 990, F-50 1180, F-52 844, F-53 1906, F-57 1714, F-58 2181, F-59 1578, F-60 927, F-61 863, F-62 1855, F-63 1615, F-64 777, F-65 1428, F-67 1681, F-69 1750, F-70 1619, F-71 3267, F-72 821, F-73 2964, F-75 3133, F-76 1456, F-77 730, F-78 1778, F-79 1223, F-80 1173, F-81 867, F-82 631, F-83 1374, F-84 1199, F-85 1668, F-86 772, F-87 1789, F-88 2274, F-89 1805, F-90 1038, F-91 1245, F-92 1979, F-93 1021, F-221 1001, F-225 2728, F-226 1241, F-227 1738, F-231 873, F-232 1915, F-235 1132, F-236 921, F-237 2493, F-240 1416, F-242 1741, F-250 2987, F-251 1871, F-255 4356, F-256 2236, F-265 954, F-266 884, F-267 846, F-268 3091, F-276 931, F-277 3150, F-278 1506, F-281 810, F-282 4519, F-285 1193, F-286 2406, F-287 813, F-290 3135, F-293 1456, F-294 3018, F-296 1620, F-297 1310, F-298 2822, F-299 1849, F-303 1027, F-306 1020, F-307 1497, F-308 1478, F-309 1396, F-310 756, F-311 866, F-312 2009, F-313 1296, F-314 1780, F-320 1551, F-321 1627, F-322 911, F-323 1298, F-325 3353, F-327 1433, F-328 903, F-332 2724, F-333 2808, F-334 939, F-335 1514, F-336 1638, F-337 1143, F-338 711, F-342 3541, F-344 1305, F-364 2080, F-365 3475, F-370 2352, F-376 2672, F-381 1256, F-390 2393, F-391 1377, F-392 1686, F-393 718, F-394 1683, F-396 2198, F-408 6984, F-409 1210, F-410 1315, F-426 970, F-427 814, F-428 1258, F-429 4109, F-431 828, F-436 1451, F-438 1020, F-442 1444, F-443 4038, F-444 6252, F-445 1340, F-448 3136, F-450 2985, F-452 1720, F-455 3499, F-458 2377, F-469 2216, F-473 2915, F-474 2178, F-475 1062, F-476 1167, F-477 1282, F-478 1966, F-479 1945, F-481 883, F-482 885, F-483 4011, F-484 1310, F-487 1852, F-490 3445, F-491 1995, F-492 1777, F-493 1550, F-495 1070, F-496 1354, F-503 2045, F-504 1592, F-509 993, F-522 2413, F-553 3419, F-562 3156, F-572 2435, F-573 2763, F-577 1480, F-580 1588, F-582 1752, F-586 3292, F-587 908, F-588 1327, F-596 1821, F-597 2013, F-598 1323, F-599 3109, F-603 3106, F-604 1128, F-606 2457, F-607 2119, F-611 2531, F-612 1696, F-614 1589, F-619 1588, F-621 1667, F-622 2045, F-633 2555, F-634 825, F-635 803, F-637 1024, F-638 1440, F-642 1706, F-643 2152, F-97 1793, F-98 672, F-99 916, F-100 2048, F-102 851, F-103 749, F-104 844, F-106 1495, F-107 821, F-108 686, F-109 748, F-111 1903, F-113 1202, F-114 630, F-203 1374, F-234 1247, F-283 1222, F-295 1052, F-354 9825, F-383 1530, F-404 1232, F-565 3254, F-566 1014, F-570 3431, F-589 3402, F-590 1727, F-591 1209, F-623 1239, F-632 2582, F-117 1119, F-118 1184, F-119 2935, F-122 1139, F-123 1873, F-124 1119, F-125 663, F-128 1889, F-129 2520, F-130 1355, F-131 1729, F-132 1378, F-133 2271, F-134 744, F-135 1800, F-136 1882, F-137 3473, F-138 1087, F-139 613, F-140 3970, F-141 2716, F-142 1154, F-143 1433, F-144 1226, F-145 1174, F-146 1287, F-147 3393, F-228 2533, F-230 1004, F-239 1164, F-249 1070, F-252 5700, F-253 1632, F-257 3607, F-258 3482, F-259 1218, F-262 1320, F-263 1717, F-270 1644, F-274 1319, F-275 1810, F-280 1289, F-305 1392, F-316 1061, F-318 1776, F-324 1945, F-326 2072, F-329 948, F-331 1613, F-339 4313, F-340 2068, F-341 5160, F-343 1521, F-347 3102, F-349 1993, F-362 1125, F-363 3110, F-366 3796, F-367 2136, F-369 3273, F-372 2497, F-373 2602, F-374 1696, F-375 2241, F-377 3515, F-378 1960, F-380 5403, F-382 1789, F-384 767, F-385 1349, F-386 1611, F-388 2096, F-389 1300, F-397 1210, F-399 1315, F-400 1547, F-401 1697, F-402 784, F-403 1568, F-405 2847, F-406 1238, F-407 1463, F-411 1471, F-416 1234, F-417 3462, F-419 684, F-420 895, F-432 1043, F-433 3865, F-435 6726, F-437 1670, F-440 681, F-446 1933, F-447 1601, F-451 1883, F-453 1964, F-456 3217, F-464 944, F-468 1352, F-470 1344, F-472 1347, F-486 1652, F-511 4988, F-547 7471, F-549 2469, F-550 2284, F-551 604, F-559 1211, F-561 3611, F-563 3671, F-564 3920, F-567 2162, F-569 2477, F-571 2864, F-600 1688, F-601 1341, F-602 2294, F-610 785, F-615 1297, F-616 710, F-617 723, F-630 2387, F-636 1761, F-639 1666, F-640 962, F-641 1670, F-151 1989, F-152 943, F-154 954, F-155 1041, F-157 1148, F-158 846, F-229 2457, F-264 2433, F-279 871, F-317 753, F-368 4687, F-379 1312, F-421 1568, F-510 1939, F-608 1212, F-624 858, F-163 770, F-165 892, F-166 636, F-167 1122, F-168 1264, F-169 1178, F-170 686, F-171 2179, F-172 1737, F-173 2744, F-174 3063, F-176 1248, F-223 1624, F-271 871, F-272 1162, F-273 1765, F-319 1243, F-345 2407, F-371 1471, F-523 1882, F-524 1036, F-594 1869, F-631 1107, F-644 1223, F-180 1936, F-181 1988, F-182 931, F-183 1043, F-184 902, F-185 879, F-627 1048, F-628 786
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
  FACTS-history.md:20329: from: F-573: explorations/compile-ladder/rung-checker-operator-parameter-refusals/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20333: from: F-556: explorations/compile-ladder/rung-compiled-overload-tag-once/record.md is no file from the repositor
... (cut at 12000 characters)
```

## ledger.py check

`python3 /home/user/fortress-landing-44b/explorations/coordinator/tools/ledger.py check --summary`, exit 0.

```
ledger.py check: fortress-gap-ledger.md, 1744 rows, 0 fail the template

```

## ledger.py landing-check a45ec22de

`python3 /home/user/fortress-landing-44b/explorations/coordinator/tools/ledger.py landing-check a45ec22de`, exit 0.

```
ledger.py landing-check: a45ec22de..HEAD: no finding

```

## check-index.sh

`bash explorations/coordinator/check-index.sh`, exit 0.

```
INDEX.md check — 4c2932f31f
notes in scope: 662   index entries: 755

== studies with three new notes or more (1) ==
One line for the result. The notes that only feed it go into the folder's evidence/ by git mv, and get no line; a note that answers a question of its own keeps its line.
explorations/coordinator/process-engineering/workbench: 4 new
  the result: none named REPORT, RESULTS or RANKED
  the others: DESIGN.md, README.md, REQUIREMENTS.md, STUDIES.md

== notes missing from INDEX.md (0) ==

== index lines naming a file that does not exist (0) ==

== index lines outside the note set, informational (84) ==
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

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/plan-moves.py --root /home/user/fortress-landing-44b --base 4c2932f31 --since a45ec22de`, exit 0.

```
plan-moves: 46 lines taken out of PLAN.md; PLAN-history.md gained 68 lines, under 14 headings
  gained heading: ### Where we stand
  gained heading: ### Pavol's answers, in the order they are needed
  gained heading: ### Work that can start now, with no decision
  gained heading: ### Phase 5. microGPT compiles
  gained heading: ### Phase 4. The switch-over
  gained heading: ### Phase 3's candidates at its end
  gained heading: ### Phase 6. microGPT fast
  gained heading: ### The dispatch suite's later rungs, and the collision review's leftovers
  gained heading: ### From PLAN's lists of rows, each row its own home
  gained heading: ### Left out of batch 42, each with its reason
  gained heading: ### Climb batch 42's content, and the list for the next planning
  gained heading: ## Climb batch 44b's landing, 2026-12-24
  gained heading: ### The designs and the probe that the research of 2026-12-20 places (`coordinator/CLIMB-BATCH-42.md`, section 5)
  gained heading: ### Climb batch 43, listed for his review
LOOK PLAN.md:80, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 34, 461. The line: - Q-walk, walk's work in the batch whose step gives walk the checker's static types, after the switch-over (P-12: walk runs the checker and uses the static coer
LOOK PLAN.md:85, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 632. The line: - The checker: R-579, a numeral's floor and ceiling brackets, `truncate` and `even` through the self-typed `Integral`, and its cure by fork K1 of `coordinator/C
LOOK PLAN.md:86, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 34, 461, 698. The line: - Walk: R-1268, R-1269, R-1270, R-1271 and R-1272 with R-762, and R-1289 and R-1291, walk's generic methods and overrides, as one walk rung (R-1271 with review-
LOOK PLAN.md:262, under "Work that can start now, with no decision": list: it names items in (a) among open ones: 21, 281, 680, 689. The line: - Sources checks, each by a research worker that reads the specification, the restart, the papers, the library and his decisions, at his point of 00:48 UTC on 2
plan-moves: pass; 0 finished lines left in PLAN; 4 PLAN lines to look at

```

## queue-check.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/queue-check.py --root /home/user/fortress-landing-44b --base 4c2932f31`, exit 0.

```
queue-check: 694 items, 2 new (717, 718); open 58, consequential 58, routine 0; pass

```

## lengths.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/lengths.py --root /home/user/fortress-landing-44b --base 4c2932f31`, exit 0.

```
lengths: 67 entries changed
- F-17: 476 to gone characters (-476)
- F-25: 1518 to 1438 characters (-80), over 600
- F-36: 1052 to 1137 characters (+85), grew past 600
- F-37: 806 to 656 characters (-150), over 600
- F-71: 3013 to 3267 characters (+254), grew past 600
- F-97: 2063 to 1793 characters (-270), over 600
- F-118: 1137 to 1184 characters (+47), grew past 600
- F-129: 2395 to 2520 characters (+125), grew past 600
- F-131: 1642 to 1729 characters (+87), grew past 600
- F-133: 2284 to 2271 characters (-13), over 600
- F-147: 3209 to 3393 characters (+184), grew past 600
- F-151: 1773 to 1989 characters (+216), grew past 600
- F-158: 622 to 846 characters (+224), grew past 600
- F-173: 2315 to 2744 characters (+429), grew past 600
- F-174: 2982 to 3063 characters (+81), grew past 600
- F-181: 1500 to 1988 characters (+488), grew past 600
- F-229: 2961 to 2457 characters (-504), over 600
- F-237: 2478 to 2493 characters (+15), grew past 600
- F-240: 1095 to 1416 characters (+321), grew past 600
- F-255: 4277 to 4356 characters (+79), grew past 600
- F-280: 1198 to 1289 characters (+91), grew past 600
- F-283: 1084 to 1222 characters (+138), grew past 600
- F-294: 3008 to 3018 characters (+10), grew past 600
- F-334: 1002 to 939 characters (-63), over 600
- F-339: 3948 to 4313 characters (+365), grew past 600
- F-345: 2297 to 2407 characters (+110), grew past 600
- F-354: 11193 to 9825 characters (-1368), over 600
- F-366: 3685 to 3796 characters (+111), grew past 600
- F-390: 2065 to 2393 characters (+328), grew past 600
- F-443: 3175 to 4038 characters (+863), grew past 600
- F-449: 2949 to 2223 characters (-726), over 600
- F-473: 2544 to 2915 characters (+371), grew past 600
- F-522: 2884 to 2413 characters (-471), over 600
- F-562: 3149 to 3156 characters (+7), grew past 600
- F-583: 891 to gone characters (-891)
- F-586: 3054 to 3292 characters (+238), grew past 600
- F-589: 2858 to 3402 characters (+544), grew past 600
- F-596: 1768 to 1821 characters (+53), grew past 600
- F-597: 1929 to 2013 characters (+84), grew past 600
- F-599: 3055 to 3109 characters (+54), grew past 600
- F-602: 2277 to 2294 characters (+17), grew past 600
- F-603: 3152 to 3106 characters (-46), over 600
- F-606: 2417 to 2457 characters (+40), grew past 600
- F-610: 989 to 785 characters (-204), over 600
- F-620: 1390 to gone characters (-1390)
- F-623: 1252 to 1239 characters (-13), over 600
- F-624: 946 to 858 characters (-88), over 600
- F-625: 828 to 732 characters (-96), over 600
- F-630: 1882 to 2387 characters (+505), grew past 600
- F-631: 1121 to 1107 characters (-14), over 600
- F-633: 2602 to 2555 characters (-47), over 600
- F-634: 1155 to 825 characters (-330), over 600
- F-637: 1063 to 1024 characters (-39), over 600
- F-638: 1424 to 1440 characters (+16), grew past 600
- F-639: 1629 to 1666 characters (+37), grew past 600
- F-640: 994 to 962 characters (-32), over 600
- F-643: 2156 to 2152 characters (-4), over 600
- F-644: 1133 to 1223 characters (+90), grew past 600
- P-39: 1416 to 1239 characters (-177), over 600
- P-46: 1715 to 1569 characters (-146), over 600
- P-49: 1146 to 1072 characters (-74), over 600
- P-79: 1017 to 922 characters (-95), over 600
- P-165: 3786 to 3903 characters (+117), grew past 600
- P-173: 5580 to 5735 characters (+155), grew past 600
- P-209: 908 to 908 characters (+0), over 600
- P-210: 1554 to 1558 characters (+4), grew past 600
- P-211: 1135 to 1269 characters (+134), grew past 600
lengths: 39 already over 600 grew: F-36 (+85), F-71 (+254), F-118 (+47), F-129 (+125), F-131 (+87), F-147 (+184), F-151 (+216), F-158 (+224), F-173 (+429), F-174 (+81), F-181 (+488), F-237 (+15), F-240 (+321), F-255 (+79), F-280 (+91), F-283 (+138), F-294 (+10), F-339 (+365), F-345 (+110), F-366 (+111), F-390 (+328), F-443 (+863), F-473 (+371), F-562 (+7), F-586 (+238), F-589 (+544), F-596 (+53), F-597 (+84), F-599 (+54), F-602 (+17), F-606 (+40), F-630 (+505), F-638 (+16), F-639 (+37), F-644 (+90), P-165 (+117), P-173 (+155), P-210 (+4), P-211 (+134)
lengths: FACTS.md, at 4c2932f31 and now: 916424 to 915813 characters (-611); 518 to 515 entries (-3); openings 79075 to 77417 characters (-1658); 494 to 492 entries over 600 (-2)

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
sys.exit(1 if hit else 0) /home/user/fortress-landing-44b/explorations/compile-ladder/climb-batch-44b/record-landing/record.apply`, exit 0.

```
openings with a number: none

```

## git diff --stat 4c2932f31

`git diff --stat 4c2932f31 -- explorations/`, exit 0.

```
 .../compile-ladder/climb-batch-44b/JUDGE-gate.md   |   1 +
 explorations/coordinator/FACTS-history.md          | 354 +++++++++++++++++++++
 explorations/coordinator/FACTS.md                  | 113 ++++---
 explorations/coordinator/INDEX.md                  |   6 +-
 explorations/coordinator/PLAN-history.md           | 104 ++++++
 explorations/coordinator/PLAN.md                   |  90 +++---
 explorations/coordinator/POSITIONS-history.md      |  54 ++++
 explorations/coordinator/POSITIONS.md              |  18 +-
 .../coordinator/map/spec-to-implementation.md      |   4 +-
 .../coordinator/pages/checker-explained.html       |   1 +
 .../process-engineering/build-efficiency.md        |   4 +-
 .../process-engineering/cache-sharing.md           |   2 +
 .../process-engineering/record-growth/rungs.csv    |  13 +
 explorations/coordinator/review-queue.md           | 101 ++----
 .../coordinator/tools/link-check/known.tsv         |   2 -
 explorations/coordinator/tools/old-fortress.sh     |   3 +-
 explorations/fortress-gap-ledger-history.md        |   6 +
 explorations/fortress-gap-ledger.md                |   2 +-
 18 files changed, 681 insertions(+), 197 deletions(-)

```

