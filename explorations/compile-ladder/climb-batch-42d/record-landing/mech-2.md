<!-- The record-landing workflow's mechanical checks, round 2, in the worktree /home/user/fortress-landing-42d at 8d28c2eb3: one line per check, then each command with its output, written by checks.sh. -->

# The mechanical checks, round 2

- reset: the six record files at 8d28c2eb3
- cut-only.txt: 1 of the 1 entries that cut-only.txt names have a line in the apply file
- words-subset.py, the cut-only lines (P-74): pass
- words-subset.py, every POSITIONS line of record.apply: exit 1 (information)
- record.py apply record.apply: pass
- ledger-clarity/apply.py rows.rewrite: pass
- ledger.py add: no rows.add, no row added
- record.py check --base 8d28c2eb3: pass
- ledger.py check: pass
- ledger.py landing-check e95e207f4: pass
- check-index.sh: pass
- plan-moves.py: pass
  - plan-moves.py lists 3 PLAN lines to look at (its LOOK lines below)
- queue-check.py: pass
- lengths.py: pass
  - lengths.py: already over 600, and grew: F-27 (+244), F-47 (+358), F-59 (+105), F-113 (+6), F-119 (+274), F-123 (+634), F-135 (+68), F-138 (+103), F-151 (+68), F-172 (+32), F-173 (+315), F-257 (+459), F-341 (+186), F-342 (+108), F-366 (+225), F-370 (+110), F-421 (+100), F-429 (+386), F-435 (+118), F-444 (+143), F-479 (+107), F-486 (+32), F-519 (+93), F-550 (+60), F-564 (+32), F-571 (+680), F-586 (+842), F-589 (+55), F-594 (+153), F-599 (+114), F-600 (+130), F-611 (+75), P-62 (+80), P-78 (+22), P-165 (+31)
  - lengths.py: FACTS.md, at 8d28c2eb3 and now: 856395 to 857606 characters (+1211); 488 to 491 entries (+3); openings 74735 to 74374 characters (-361); 463 to 466 entries over 600 (+3)
- openings with a number, record.apply: pass
  - openings with a number: none
- git diff --stat 8d28c2eb3: pass

Every check passes.

## words-subset.py, the cut-only lines (P-74)

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../record-clarity/words-subset.py /home/user/fortress-landing-42d/tmp/cut-only.my6L3V --root /home/user/fortress-landing-42d`, exit 0.

```
words-subset: 1 entries, 0 add words

```

## words-subset.py, every POSITIONS line of record.apply

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../record-clarity/words-subset.py /home/user/fortress-landing-42d/tmp/positions.fyp4bx --root /home/user/fortress-landing-42d`, exit 1.

```
P-204: adds twelve
P-62: adds the, with, a x3, no, and x2, in, call, `typecase`, dispatch, miss, value, error, f-592
P-188: adds that, to, on, with, runs, both, paths, four, respelled, library's, form
P-189: adds that, with, to, on, runs, both, paths, four, respelled, library's, form
P-78: adds a, with x2, or, both, on, paths, terms, none
P-165: adds `zz8`, `zz16`, `nn8`, `nn16`, twelve
words-subset: 7 entries, 6 add words

```

## record.py apply record.apply

`python3 /home/user/fortress-landing-42d/explorations/coordinator/tools/record.py apply /home/user/fortress-landing-42d/explorations/compile-ladder/climb-batch-42d/record-landing/record.apply --by climb batch 42d landing workflow (Opus)`, exit 0.

```
F-27: rewritten
F-449: rewritten
F-519: rewritten
F-521: rewritten
F-575: rewritten
F-592: rewritten
F-613: rewritten
F-47: rewritten
F-59: rewritten
F-342: rewritten
F-370: rewritten
F-429: rewritten
F-444: rewritten
F-479: rewritten
F-490: rewritten
F-573: rewritten
F-598: rewritten
F-599: rewritten
F-606: rewritten
F-607: rewritten
F-611: rewritten
F-612: rewritten
F-97: rewritten
F-100: rewritten
F-354: rewritten
F-589: rewritten
F-117: rewritten
F-119: rewritten
F-123: rewritten
F-131: rewritten
F-135: rewritten
F-138: rewritten
F-257: rewritten
F-341: rewritten
F-347: rewritten
F-366: rewritten
F-435: rewritten
F-486: rewritten
F-549: rewritten
F-550: rewritten
F-564: rewritten
F-567: rewritten
F-600: rewritten
F-601: rewritten
F-151: rewritten
F-229: rewritten
F-421: rewritten
F-608: rewritten
F-172: rewritten
F-173: rewritten
F-594: rewritten
F-113: rewritten
F-269: rewritten
F-595: merged into F-586
F-586: F-595 merged in, rewritten
F-604: rewritten
F-605: rewritten
F-609: merged into F-571
F-571: F-609 merged in, rewritten
F-610: rewritten
P-204: rewritten
P-62: rewritten
P-188: rewritten
P-189: rewritten
P-74: rewritten
P-78: rewritten
P-165: rewritten
F-547: rewritten
F-603: rewritten
F-155: rewritten
F-614: added
F-615: added
F-616: added
F-617: added
F-618: added

```

## ledger-clarity/apply.py rows.rewrite

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../ledger-clarity/apply.py /home/user/fortress-landing-42d/tmp/rows.G9v80Q --root /home/user/fortress-landing-42d`, exit 0.

```
row 1629: rewritten (1178 characters); its earlier line is in fortress-gap-ledger-history.md
row 1649: rewritten (1090 characters); its earlier line is in fortress-gap-ledger-history.md
apply.py: 2 changes

```

## record.py check --base 8d28c2eb3

`python3 /home/user/fortress-landing-42d/explorations/coordinator/tools/record.py check --base 8d28c2eb3`, exit 0.

```
reported, not failing:
  FACTS.md: size: 466 entries over 600 characters: F-7 1123, F-9 654, F-11 2241, F-12 1745, F-18 2042, F-19 923, F-20 1630, F-21 980, F-22 1372, F-23 879, F-24 1262, F-25 966, F-26 1634, F-27 3888, F-28 619, F-29 1899, F-269 1453, F-291 1430, F-301 1192, F-302 2029, F-348 1849, F-350 4777, F-351 2483, F-355 2233, F-356 1679, F-357 1476, F-358 2213, F-395 1265, F-418 804, F-449 3373, F-460 2711, F-466 2903, F-467 2259, F-480 1042, F-488 2096, F-489 3965, F-497 3838, F-498 1665, F-499 1900, F-500 5237, F-501 2809, F-502 2649, F-505 4274, F-506 2858, F-507 1854, F-508 1349, F-512 1393, F-513 2738, F-514 2118, F-515 1176, F-516 2337, F-517 2711, F-518 1276, F-519 3585, F-520 1865, F-521 3813, F-525 1350, F-526 2816, F-527 1803, F-528 1589, F-529 1273, F-530 2124, F-531 1369, F-532 2150, F-533 1175, F-534 2196, F-535 1234, F-536 2247, F-537 1615, F-538 2104, F-541 752, F-542 650, F-543 800, F-544 882, F-545 1073, F-546 751, F-548 1188, F-556 2595, F-557 1172, F-558 1384, F-574 1568, F-575 2073, F-584 1131, F-585 1312, F-592 1484, F-593 1281, F-605 1004, F-613 1759, F-618 979, F-32 2381, F-34 1948, F-35 1360, F-36 971, F-37 936, F-39 1324, F-41 1285, F-42 945, F-43 1188, F-44 1762, F-45 1588, F-46 1870, F-47 2068, F-48 620, F-49 990, F-50 1012, F-52 844, F-53 1906, F-57 1608, F-58 2181, F-59 1578, F-60 927, F-61 863, F-62 1855, F-63 1615, F-64 777, F-65 1428, F-67 1681, F-69 1750, F-70 1619, F-71 2605, F-72 821, F-73 2685, F-75 3133, F-76 1456, F-77 730, F-78 1778, F-79 1223, F-80 1173, F-81 867, F-82 631, F-83 1374, F-84 1199, F-85 1668, F-86 772, F-87 1789, F-88 1665, F-89 1805, F-90 1038, F-91 1245, F-92 1979, F-93 1021, F-221 1001, F-225 2728, F-226 1241, F-227 1738, F-231 873, F-232 1788, F-235 1132, F-236 775, F-237 1915, F-240 979, F-242 1741, F-250 2923, F-251 1871, F-255 3894, F-256 2236, F-265 954, F-266 884, F-267 846, F-268 3091, F-276 931, F-277 3150, F-278 1506, F-281 810, F-282 4519, F-285 1193, F-286 2406, F-287 813, F-290 3135, F-293 1456, F-294 3051, F-296 1620, F-297 1310, F-298 2660, F-299 1849, F-303 1027, F-306 1020, F-307 1497, F-308 1478, F-309 981, F-310 756, F-311 866, F-312 2009, F-313 1296, F-314 1780, F-320 1551, F-321 1627, F-322 911, F-323 1298, F-325 3353, F-327 1433, F-328 903, F-332 2724, F-333 2808, F-334 993, F-335 1514, F-336 1638, F-337 1143, F-338 711, F-342 3575, F-344 1305, F-364 2080, F-365 3437, F-370 2352, F-376 2672, F-381 1273, F-390 2065, F-391 1377, F-392 707, F-393 718, F-394 1683, F-396 2198, F-408 6972, F-409 1210, F-410 1315, F-426 970, F-427 814, F-428 1258, F-429 4369, F-431 828, F-436 1451, F-438 1020, F-442 1444, F-443 3358, F-444 4619, F-445 1340, F-448 3136, F-450 2985, F-452 1720, F-455 3499, F-458 2377, F-469 2216, F-473 2544, F-474 2178, F-475 1062, F-476 1167, F-477 1282, F-478 1966, F-479 1945, F-481 883, F-482 885, F-483 4048, F-484 1310, F-487 1852, F-490 2656, F-491 1995, F-492 1777, F-493 1940, F-495 1070, F-496 1354, F-503 2045, F-504 1592, F-509 993, F-522 2857, F-553 3419, F-562 2694, F-572 1972, F-573 2753, F-577 1480, F-580 1588, F-582 1080, F-586 2287, F-587 908, F-588 1596, F-596 1405, F-597 1802, F-598 1323, F-599 2293, F-603 1757, F-604 1128, F-606 1861, F-607 2119, F-611 2042, F-612 863, F-614 1421, F-97 1481, F-98 672, F-99 916, F-100 2094, F-102 851, F-103 749, F-104 844, F-106 1559, F-107 821, F-108 686, F-109 748, F-111 1903, F-113 951, F-114 630, F-203 1374, F-234 1247, F-283 963, F-295 1052, F-354 10710, F-383 1530, F-404 1232, F-565 3254, F-566 1070, F-570 3431, F-589 1893, F-590 1095, F-591 1219, F-117 1324, F-118 1137, F-119 2935, F-122 1139, F-123 2019, F-124 1119, F-125 663, F-128 1889, F-129 2395, F-130 1355, F-131 1584, F-132 1378, F-133 2212, F-134 887, F-135 1800, F-136 1882, F-137 3473, F-138 1150, F-140 3925, F-141 2716, F-142 1154, F-143 1433, F-144 1226, F-145 1174, F-146 1287, F-147 1970, F-228 2533, F-230 1004, F-239 1164, F-249 1070, F-252 5700, F-253 1632, F-257 3566, F-258 3482, F-259 1218, F-262 1320, F-263 1717, F-270 1644, F-274 1319, F-275 1810, F-280 994, F-305 1392, F-316 1061, F-318 1776, F-324 1884, F-326 2072, F-329 948, F-331 1613, F-339 3948, F-340 2068, F-341 5207, F-343 1521, F-347 3746, F-349 1940, F-362 1125, F-363 3110, F-366 4199, F-367 2136, F-369 3273, F-372 2497, F-373 2602, F-374 1696, F-375 2241, F-377 3525, F-378 1902, F-380 4540, F-382 1789, F-384 767, F-385 1349, F-386 1611, F-388 2096, F-389 1300, F-397 1210, F-399 1315, F-400 1053, F-401 1697, F-402 784, F-403 1568, F-405 2847, F-406 1238, F-407 1463, F-411 1471, F-416 1234, F-417 3291, F-419 684, F-420 895, F-432 1043, F-433 3865, F-435 6895, F-437 1670, F-440 681, F-446 1933, F-447 1601, F-451 1883, F-453 1964, F-456 3217, F-464 944, F-468 1352, F-470 1344, F-472 1347, F-486 1652, F-511 4988, F-547 6487, F-549 2677, F-550 2284, F-551 604, F-559 1211, F-561 3636, F-563 3670, F-564 3920, F-567 2230, F-569 2476, F-571 3216, F-583 1129, F-600 1688, F-601 1341, F-602 2277, F-610 933, F-615 1297, F-616 819, F-617 832, F-151 1773, F-152 943, F-154 954, F-155 1041, F-157 1148, F-158 622, F-229 2613, F-264 2433, F-279 871, F-317 753, F-368 4687, F-379 1312, F-421 1273, F-510 1939, F-608 1212, F-163 770, F-165 892, F-166 636, F-167 1122, F-168 1264, F-169 1178, F-170 686, F-171 2311, F-172 1737, F-173 2276, F-174 2835, F-176 1248, F-223 1624, F-271 871, F-272 1162, F-273 1808, F-319 1243, F-345 2246, F-371 1471, F-523 1882, F-524 1036, F-594 1550, F-180 1936, F-181 1500, F-182 931, F-183 1043, F-184 902, F-185 879
  FACTS-history.md:9618: from: F-366: :1117 is no file from the repository root or from explorations/
  FACTS-history.md:14737: from: F-408: explorations/compile-ladder/rung-checker-ties-imports/record.md is no file from the repository root or from explorations/
  FACTS-history.md:14743: from: F-429: explorations/compile-ladder/rung-checker-ties-imports/record.md is no file from the repository root or from explorations/
  FACTS-history.md:15391: from: F-342: no heading of explorations/coordinator/review-queue.md holds "Answered by a decision of his (116)"
  FACTS-history.md:15391: from: F-342: no heading of explorations/coordinator/review-queue.md holds "Settled at the triage of 2026-12-08 (76)"
  FACTS-history.md:15421: from: F-408: no heading of explorations/coordinator/review-queue.md holds "Settled at the triage of 2026-12-08 (76)"
  FACTS-history.md:15433: from: F-443: no heading of explorations/coordinator/review-queue.md holds "Answered by a decision of his (116)"
  FACTS-history.md:15487: from: F-448: no heading of explorations/coordinator/review-queue.md holds "Answered by a decision of his (116)"
  FACTS-history.md:17987: from: F-380: CoercionOracle.rejects is no file from the repository root or from explorations/
  FACTS-history.md:18743: from: F-511: no heading of explorations/cc64-stress/REPORT.md holds "5. Timings: the boxed baseline"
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
  FACTS-history.md:20333: from: F-556: explorations/compile-ladder/rung-compiled-overload-tag-once/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20339: from: F-557: explorations/compile-ladder/rung-compiled-overload-tag-once/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20345: from: F-558: explorations/compile-ladder/rung-compiled-overload-tag-once/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20351: from: F-561: explorations/compile-ladder/rung-compiled-overload-tag-once/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20357: from: F-574: explorations/compile-ladder/rung-compiled-overload-tag-once/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20361: from: F-354: explorations/compile-ladder/rung-compiled-cell-access-emitter/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20367: from: F-570: explorations/compile-ladder/rung-compiled-cell-access-emitter/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20373: from: F-575: explorations/compile-ladder/rung-compiled-cell-access-emitter/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20377: from: F-435: explorations/compile-ladder/rung-walk-load-check-second/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20383: from: F-576: explorations/compile-ladder/rung-walk-load-check-second/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20387: from: F-562: explorations/compile-ladder/rung-checker-dotted-tie-refused/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20393: from: F-577: explorations/compile-ladder/rung-checker-dotted-tie-refused/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20397: from: F-578: explorations/compile-ladder/rung-checker-dotted-tie-refused/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20401: from: F-140: explorations/compile-ladder/rung-sizes-decided-once-more/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20407: from: F-547: explorations/compile-ladder/rung-sizes-decided-once-more/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20413: from: F-579: explorations/compile-ladder/rung-sizes-decided-once-more/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20417: from: F-563: explorations/compile-ladder/rung-checker-names-dotted-functional/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20423: from: F-580: explorations/compile-ladder/rung-checke
... (cut at 12000 characters)
```

## ledger.py check

`python3 /home/user/fortress-landing-42d/explorations/coordinator/tools/ledger.py check --summary`, exit 0.

```
ledger.py check: fortress-gap-ledger.md, 1659 rows, 0 fail the template

```

## ledger.py landing-check e95e207f4

`python3 /home/user/fortress-landing-42d/explorations/coordinator/tools/ledger.py landing-check e95e207f4`, exit 0.

```
ledger.py landing-check: e95e207f4..HEAD: no finding

```

## check-index.sh

`bash explorations/coordinator/check-index.sh`, exit 0.

```
INDEX.md check — 8d28c2eb3a
notes in scope: 801   index entries: 913

== notes missing from INDEX.md (0) ==

== index lines naming a file that does not exist (0) ==

== index lines outside the note set, informational (105) ==
explorations/compile-ladder/climb-batch-15b/RECORD.md
explorations/compile-ladder/climb-batch-3/JUDGE-review.md
explorations/compile-ladder/climb-batch-3/RECORD.md
explorations/compile-ladder/climb-batch-3/REPAIR-review.md
explorations/compile-ladder/climb-batch-4/RECORD.md
explorations/compile-ladder/climb-batch-5/followup-calculi/NOTE.md
explorations/compile-ladder/plan-25/probes/NOTES.md
explorations/compile-ladder/plan-29/PROBES.md
explorations/compile-ladder/plan-29/probes/literal-default.md
explorations/compile-ladder/plan-29b/PROBES.md
explorations/compile-ladder/plan-30/PROBES.md
explorations/compile-ladder/plan-30/probes/draft-numerals.md
explorations/compile-ladder/plan-31/PROBES.md
explorations/compile-ladder/plan-31/probes/number-object-merge.md
explorations/compile-ladder/plan-31/probes/probe-y.md
explorations/compile-ladder/plan-31/probes/switch-rehearsal.md
explorations/compile-ladder/plan-32/PROBES.md
explorations/compile-ladder/plan-32/probes/model-diffs.md
explorations/compile-ladder/plan-33/PROBES.md
explorations/compile-ladder/plan-34/probes/rehearsal.md
explorations/compile-ladder/plan-35/probes/fixes-35.md
explorations/compile-ladder/plan-36/probes/fixes-36.md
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
explorations/coordinator/tools/spec-html/README.md
explorations/coordinator/tools/spec-html/curator-notes.md
explorations/coordinator/tools/transcript-study/README.md
explorations/perf-probes/abstract-sibling-body/REPORT.md
explorations/perf-probes/anyintegral-comprises-where/REPORT.md
explorations/perf-probes/array-sites/REPORT.md
explorations/perf-probes/bound-any-compiled/REPORT.md
explorations/perf-probes/checker-bound-defects/REPORT.md
explorations/perf-probes/checker-library-growth/REPORT.md
explorations/perf-probes/checker-speed-2/REPORT.md
explorations/perf-probes/checker-speed/REPORT.md
explorations/perf-probes/codegen-distance/REPORT.md
explorations/perf-probes/condition-zeroindexed/REPORT.md
explorations/perf-probes/existential-reduction/REPORT.md
explorations/perf-probes/export-abstract-codegen/REPORT.md
explorations/perf-probes/export-check-full/REPORT.md
explorations/perf-probes/frames-probe/REPORT.md
explorations/perf-probes/generic-distribute/REPORT.md
explorations/perf-probes/helper-calls/REPORT.md
explorations/perf-probes/immutable-arrays/REPORT.md
explorations/perf-probes/integer-power/REPORT.md
explorations/perf-probes/loader-declaring-type/REPORT.md
explorations/perf-probes/microgpt-compiled/REPORT.md
explorations/perf-probes/nan-check-cost/REPORT.md
explorations/perf-probes/nat/REPORT.md
explorations/perf-probes/nat/followup.md
explorations/perf-probes/nat/java.md
explorations/perf-probes/nat/opr-kind-history.md
explorations/perf-probes/nat/runtime.md
explorations/perf-probes/nat/size-cost.md
explorations/perf-probes/nat/size-probes.md
explorations/perf-probes/nat/size-rung-probes.md
explorations/perf-probes/nat/triage.md
explorations/perf-probes/nat/zero.md
explorations/perf-probes/prelude/distance-triage.md
explorations/perf-probes/prelude/exclusion-trace.md
explorations/perf-probes/prelude/natives-binding-probe.md
explorations/perf-probes/prelude/natives-shape.md
explorations/perf-probes/prelude/switch-over-distance-flat.md
explorations/perf-probes/prelude/switch-over-distance.md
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
explorations/reviews/mie-probes/dispatch-and-route-c.md
explorations/reviews/mie-probes/flat-world-for-users.md
explorations/reviews/mie-probes/literature.md
explorations/reviews/mie-probes/patents-forest-rule.md
explorations/reviews/mie-probes/price-keep-the-rule.md
explorations/reviews/mie-probes/route-c-experiment.md
explorations/reviews/mie-probes/scope-call-site-dispatch.md
explorations/reviews/mie-probes/spec-sentences-dated.md
explorations/run-c4/probes/vocabulary/diag-override.md

== paths named in a line's prose that resolve nowhere (2) ==
library-scalar-extension-review-probes/run-all.sh
tests/ComprisesOwnTypeParameter.fss

```

## plan-moves.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/plan-moves.py --root /home/user/fortress-landing-42d --base 8d28c2eb3 --since e95e207f4`, exit 0.

```
plan-moves: 43 lines taken out of PLAN.md; PLAN-history.md gained 69 lines, under 15 headings
  gained heading: ### Where we stand
  gained heading: ### The phases
  gained heading: ### Work that can start now, with no decision
  gained heading: ### Off the path, parked
  gained heading: ### Phase 5. microGPT compiles
  gained heading: ### Phase 4. The switch-over
  gained heading: ### Phase 6. microGPT fast
  gained heading: ### The dispatch suite's later rungs, and the collision review's leftovers
  gained heading: ### The machinery, between runs (not rungs)
  gained heading: ### The consolidation rungs, before the representation program (`representation-design/00-rungs.md`; `reviews/compiler-architecture-review-2026-12-14.md`, section 4)
  gained heading: ### From PLAN's lists of rows, each row its own home
  gained heading: ### Left out of batch 42, each with its reason
  gained heading: ## Climb batch 42d's landing, 2026-12-22
  gained heading: ### Climb batch 42's content, and the list for the next planning
  gained heading: ### Climb batch 42d, listed for his review
LOOK PLAN.md:80, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 34, 461. The line: - Q-walk, walk's work in the batch whose step gives walk the checker's static types, after the switch-over (P-12: walk runs the checker and uses the static coer
LOOK PLAN.md:86, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 34, 461, 698. The line: - Walk: R-1268, R-1269, R-1270, R-1271 and R-1272 with R-762, and R-1289 and R-1291, walk's generic methods and overrides, as one walk rung (R-1271 with review-
LOOK PLAN.md:242, under "Work that can start now, with no decision": list: it names items in (a) among open ones: 21, 281, 680, 689. The line: - Sources checks, each by a research worker that reads the specification, the restart, the papers, the library and his decisions, at his point of 00:48 UTC on 2
plan-moves: pass; 0 finished lines left in PLAN; 3 PLAN lines to look at

```

## queue-check.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/queue-check.py --root /home/user/fortress-landing-42d --base 8d28c2eb3`, exit 0.

```
queue-check: 689 items, 0 new (none); open 57, consequential 57, routine 0; pass

```

## lengths.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/lengths.py --root /home/user/fortress-landing-42d --base 8d28c2eb3`, exit 0.

```
lengths: 75 entries changed
- F-27: 3644 to 3888 characters (+244), grew past 600
- F-47: 1710 to 2068 characters (+358), grew past 600
- F-59: 1473 to 1578 characters (+105), grew past 600
- F-97: 1655 to 1481 characters (-174), over 600
- F-100: 2114 to 2094 characters (-20), over 600
- F-113: 945 to 951 characters (+6), grew past 600
- F-117: 1574 to 1324 characters (-250), over 600
- F-119: 2661 to 2935 characters (+274), grew past 600
- F-123: 1385 to 2019 characters (+634), grew past 600
- F-131: 1592 to 1584 characters (-8), over 600
- F-135: 1732 to 1800 characters (+68), grew past 600
- F-138: 1047 to 1150 characters (+103), grew past 600
- F-151: 1705 to 1773 characters (+68), grew past 600
- F-155: 1049 to 1041 characters (-8), over 600
- F-172: 1705 to 1737 characters (+32), grew past 600
- F-173: 1961 to 2276 characters (+315), grew past 600
- F-229: 2900 to 2613 characters (-287), over 600
- F-257: 3107 to 3566 characters (+459), grew past 600
- F-269: 1997 to 1453 characters (-544), over 600
- F-341: 5021 to 5207 characters (+186), grew past 600
- F-342: 3467 to 3575 characters (+108), grew past 600
- F-347: 3896 to 3746 characters (-150), over 600
- F-354: 11608 to 10710 characters (-898), over 600
- F-366: 3974 to 4199 characters (+225), grew past 600
- F-370: 2242 to 2352 characters (+110), grew past 600
- F-421: 1173 to 1273 characters (+100), grew past 600
- F-429: 3983 to 4369 characters (+386), grew past 600
- F-435: 6777 to 6895 characters (+118), grew past 600
- F-444: 4476 to 4619 characters (+143), grew past 600
- F-449: 3447 to 3373 characters (-74), over 600
- F-479: 1838 to 1945 characters (+107), grew past 600
- F-486: 1620 to 1652 characters (+32), grew past 600
- F-490: 2662 to 2656 characters (-6), over 600
- F-519: 3492 to 3585 characters (+93), grew past 600
- F-521: 3842 to 3813 characters (-29), over 600
- F-547: 6564 to 6487 characters (-77), over 600
- F-549: 3491 to 2677 characters (-814), over 600
- F-550: 2224 to 2284 characters (+60), grew past 600
- F-564: 3888 to 3920 characters (+32), grew past 600
- F-567: 2729 to 2230 characters (-499), over 600
- F-571: 2536 to 3216 characters (+680), grew past 600
- F-573: 2879 to 2753 characters (-126), over 600
- F-575: 2232 to 2073 characters (-159), over 600
- F-586: 1445 to 2287 characters (+842), grew past 600
- F-589: 1838 to 1893 characters (+55), grew past 600
- F-592: 1504 to 1484 characters (-20), over 600
- F-594: 1397 to 1550 characters (+153), grew past 600
- F-595: 1619 to gone characters (-1619)
- F-598: 1612 to 1323 characters (-289), over 600
- F-599: 2179 to 2293 characters (+114), grew past 600
- F-600: 1558 to 1688 characters (+130), grew past 600
- F-601: 1446 to 1341 characters (-105), over 600
- F-603: 1838 to 1757 characters (-81), over 600
- F-604: 1143 to 1128 characters (-15), over 600
- F-605: 1856 to 1004 characters (-852), over 600
- F-606: 1985 to 1861 characters (-124), over 600
- F-607: 2902 to 2119 characters (-783), over 600
- F-608: 1228 to 1212 characters (-16), over 600
- F-609: 1499 to gone characters (-1499)
- F-610: 1771 to 933 characters (-838), over 600
- F-611: 1967 to 2042 characters (+75), grew past 600
- F-612: 980 to 863 characters (-117), over 600
- F-613: 1833 to 1759 characters (-74), over 600
- F-614: none to 1421 characters (+1421), over 600
- F-615: none to 1297 characters (+1297), over 600
- F-616: none to 819 characters (+819), over 600
- F-617: none to 832 characters (+832), over 600
- F-618: none to 979 characters (+979), over 600
- P-62: 710 to 790 characters (+80), grew past 600
- P-74: 1268 to 1233 characters (-35), over 600
- P-78: 1270 to 1292 characters (+22), grew past 600
- P-165: 2258 to 2289 characters (+31), grew past 600
- P-188: 1056 to 1041 characters (-15), over 600
- P-189: 1318 to 1303 characters (-15), over 600
- P-204: 1011 to 1011 characters (+0), over 600
lengths: 35 already over 600 grew: F-27 (+244), F-47 (+358), F-59 (+105), F-113 (+6), F-119 (+274), F-123 (+634), F-135 (+68), F-138 (+103), F-151 (+68), F-172 (+32), F-173 (+315), F-257 (+459), F-341 (+186), F-342 (+108), F-366 (+225), F-370 (+110), F-421 (+100), F-429 (+386), F-435 (+118), F-444 (+143), F-479 (+107), F-486 (+32), F-519 (+93), F-550 (+60), F-564 (+32), F-571 (+680), F-586 (+842), F-589 (+55), F-594 (+153), F-599 (+114), F-600 (+130), F-611 (+75), P-62 (+80), P-78 (+22), P-165 (+31)
lengths: FACTS.md, at 8d28c2eb3 and now: 856395 to 857606 characters (+1211); 488 to 491 entries (+3); openings 74735 to 74374 characters (-361); 463 to 466 entries over 600 (+3)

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
sys.exit(1 if hit else 0) /home/user/fortress-landing-42d/explorations/compile-ladder/climb-batch-42d/record-landing/record.apply`, exit 0.

```
openings with a number: none

```

## git diff --stat 8d28c2eb3

`git diff --stat 8d28c2eb3 -- explorations/`, exit 0.

```
 explorations/coordinator/CLIMB-BATCH-42.md         |   2 +-
 explorations/coordinator/FACTS-history.md          | 398 +++++++++++++++++++++
 explorations/coordinator/FACTS.md                  | 129 +++----
 explorations/coordinator/INDEX.md                  |   2 +-
 explorations/coordinator/PLAN-history.md           |  90 +++++
 explorations/coordinator/PLAN.md                   |  77 ++--
 explorations/coordinator/POSITIONS-history.md      |  42 +++
 explorations/coordinator/POSITIONS.md              |  14 +-
 .../process-engineering/record-growth/rungs.csv    |  11 +
 explorations/coordinator/review-queue.md           |  60 ++--
 explorations/fortress-gap-ledger-history.md        |  12 +
 explorations/fortress-gap-ledger.md                |   4 +-
 .../reviews/disk-caches-2026-12-22/REPORT.md       |   4 +-
 13 files changed, 690 insertions(+), 155 deletions(-)

```

