<!-- The record-landing workflow's mechanical checks, round 2, in the worktree /home/user/fortress-landing-42c at 369be63bc: one line per check, then each command with its output, written by checks.sh. -->

# The mechanical checks, round 2

- reset: the six record files at 369be63bc
- cut-only.txt: 4 of the 4 entries that cut-only.txt names have a line in the apply file
- words-subset.py, the cut-only lines (P-173 P-202 P-203 P-205): pass
- words-subset.py, every POSITIONS line of record.apply: exit 1 (information)
- record.py apply record.apply: pass
- ledger-clarity/apply.py rows.rewrite: pass
- ledger.py add: no rows.add, no row added
- record.py check --base 369be63bc: pass
- ledger.py check: pass
- ledger.py landing-check 47ec9dd49: pass
- check-index.sh: pass
- plan-moves.py: pass
  - plan-moves.py lists 2 PLAN lines to look at (its LOOK lines below)
- queue-check.py: pass
- lengths.py: pass
  - lengths.py: already over 600, and grew: F-24 (+236), F-27 (+1224), F-97 (+135), F-130 (+702), F-131 (+122), F-151 (+129), F-168 (+349), F-172 (+390), F-229 (+49), F-264 (+65), F-298 (+30), F-312 (+102), F-314 (+323), F-316 (+85), F-324 (+348), F-354 (+95), F-357 (+598), F-366 (+498), F-376 (+236), F-379 (+45), F-388 (+168), F-408 (+2012), F-435 (+2661), F-483 (+49), F-505 (+686), F-510 (+3), F-547 (+1130), F-564 (+850), F-569 (+110), F-577 (+228), P-44 (+30), P-47 (+30), P-76 (+1)
  - lengths.py: FACTS.md, at 369be63bc and now: 790326 to 794091 characters (+3765); 460 to 458 entries (-2); openings 69568 to 69066 characters (-502); 434 to 433 entries over 600 (-1)
- openings with a number, record.apply: pass
  - openings with a number: none
- git diff --stat 369be63bc: pass

Every check passes.

## words-subset.py, the cut-only lines (P-173 P-202 P-203 P-205)

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../record-clarity/words-subset.py /home/user/fortress-landing-42c/tmp/cut-only.QbepCp --root /home/user/fortress-landing-42c`, exit 0.

```
words-subset: 4 entries, 0 add words

```

## words-subset.py, every POSITIONS line of record.apply

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../record-clarity/words-subset.py /home/user/fortress-landing-42c/tmp/positions.vnAgpR --root /home/user/fortress-landing-42c`, exit 1.

```
P-206: adds curator's
P-44: adds nine, `zz8`, `zz16`, `nn8`, `nn16`
P-47: adds nine, `zz8`, `zz16`, `nn8`, `nn16`
P-76: adds twelve, nine
words-subset: 8 entries, 4 add words

```

## record.py apply record.apply

`python3 /home/user/fortress-landing-42c/explorations/coordinator/tools/record.py apply /home/user/fortress-landing-42c/explorations/compile-ladder/climb-batch-42c/record-landing/record.apply --by climb batch 42c landing workflow (Opus)`, exit 0.

```
F-24: rewritten
F-27: rewritten
F-357: rewritten
F-505: rewritten
F-574: rewritten
F-298: rewritten
F-312: rewritten
F-314: rewritten
F-376: rewritten
F-578: merged into F-408
F-408: F-578 merged in, rewritten
F-483: rewritten
F-553: rewritten
F-572: rewritten
F-573: rewritten
F-577: rewritten
F-580: rewritten
F-97: rewritten
F-354: rewritten
F-130: rewritten
F-131: rewritten
F-316: rewritten
F-324: rewritten
F-366: rewritten
F-388: rewritten
F-576: merged into F-435
F-435: F-576 merged in, rewritten
F-579: merged into F-547
F-547: F-579 merged in, rewritten
F-549: rewritten
F-551: rewritten
F-564: rewritten
F-569: rewritten
F-571: rewritten
F-151: rewritten
F-229: rewritten
F-264: rewritten
F-379: rewritten
F-510: rewritten
F-168: rewritten
F-172: rewritten
P-205: rewritten
P-206: rewritten
P-44: rewritten
P-47: rewritten
P-76: rewritten
P-173: rewritten
P-202: rewritten
P-203: rewritten
F-326: rewritten
F-472: rewritten
F-482: rewritten
F-492: rewritten
F-556: rewritten
F-561: rewritten
F-567: rewritten
F-581: removed
F-582: added
F-583: added

```

## ledger-clarity/apply.py rows.rewrite

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../ledger-clarity/apply.py /home/user/fortress-landing-42c/tmp/rows.pqhogz --root /home/user/fortress-landing-42c`, exit 0.

```
row 1576: rewritten (970 characters); its earlier line is in fortress-gap-ledger-history.md
row 1069: rewritten (1128 characters); its earlier line is in fortress-gap-ledger-history.md
apply.py: 2 changes

```

## record.py check --base 369be63bc

`python3 /home/user/fortress-landing-42c/explorations/coordinator/tools/record.py check --base 369be63bc`, exit 0.

```
reported, not failing:
  FACTS.md: size: 433 entries over 600 characters: F-7 1123, F-9 654, F-11 2241, F-12 1745, F-18 2042, F-19 923, F-20 1630, F-21 980, F-22 1372, F-23 879, F-24 1262, F-25 966, F-26 1634, F-27 3644, F-28 619, F-29 1899, F-269 1158, F-291 1430, F-301 1192, F-302 2029, F-348 1849, F-350 4777, F-351 2483, F-355 2233, F-356 1679, F-357 1476, F-358 2213, F-395 1265, F-418 804, F-449 1600, F-460 2711, F-466 2903, F-467 2259, F-480 1042, F-488 2096, F-489 3965, F-497 3838, F-498 1665, F-499 1900, F-500 5237, F-501 2809, F-502 2649, F-505 4274, F-506 2858, F-507 1854, F-508 1349, F-512 1393, F-513 2738, F-514 2118, F-515 1176, F-516 2337, F-517 2711, F-518 1276, F-519 3807, F-520 1865, F-521 3588, F-525 1350, F-526 2816, F-527 1803, F-528 1589, F-529 1273, F-530 2124, F-531 1369, F-532 2150, F-533 1175, F-534 2196, F-535 1234, F-536 2247, F-537 1615, F-538 2104, F-541 752, F-542 650, F-543 800, F-544 882, F-545 1073, F-546 751, F-548 1188, F-556 2595, F-557 1172, F-558 1384, F-574 1568, F-575 1989, F-32 2381, F-34 1948, F-35 1360, F-36 971, F-37 936, F-39 1324, F-41 1285, F-42 945, F-43 1188, F-44 1762, F-45 1588, F-46 1870, F-47 1710, F-48 620, F-49 990, F-50 1012, F-52 844, F-53 1906, F-57 809, F-58 2181, F-59 1473, F-60 927, F-61 863, F-62 1855, F-63 1615, F-64 777, F-65 1428, F-67 1681, F-69 1750, F-70 1619, F-71 2605, F-72 821, F-73 2685, F-75 3133, F-76 1456, F-77 730, F-78 1778, F-79 1223, F-80 1173, F-81 867, F-82 631, F-83 1374, F-84 1199, F-85 1668, F-86 772, F-87 1789, F-88 1665, F-89 1805, F-90 1038, F-91 1245, F-92 1979, F-93 1021, F-221 1001, F-225 2728, F-226 1241, F-227 1738, F-231 873, F-232 1788, F-235 1132, F-236 775, F-237 1915, F-240 979, F-242 1741, F-250 2923, F-251 1871, F-255 3894, F-256 2236, F-265 954, F-266 884, F-267 846, F-268 3091, F-276 859, F-277 3150, F-278 1506, F-281 810, F-282 4519, F-285 1193, F-286 2406, F-287 813, F-290 3135, F-293 1456, F-294 3051, F-296 1620, F-297 1310, F-298 2660, F-299 1849, F-303 1027, F-306 1020, F-307 1497, F-308 1478, F-309 981, F-310 756, F-311 866, F-312 2009, F-313 1296, F-314 1778, F-320 1551, F-321 1627, F-322 911, F-323 1298, F-325 3353, F-327 1433, F-328 903, F-332 2724, F-333 2808, F-334 993, F-335 1514, F-336 1638, F-337 1143, F-338 711, F-342 3467, F-344 1305, F-364 2080, F-365 3437, F-370 2242, F-376 2672, F-381 1273, F-390 2065, F-391 1377, F-392 707, F-393 718, F-394 1683, F-396 2198, F-408 6972, F-409 1210, F-410 1315, F-426 970, F-427 814, F-428 1258, F-429 3983, F-431 828, F-436 1451, F-438 1020, F-442 1363, F-443 3358, F-444 3720, F-445 1340, F-448 3136, F-450 2985, F-452 1720, F-455 3499, F-458 2377, F-469 2216, F-473 2544, F-474 2178, F-475 1062, F-476 1167, F-477 1282, F-478 1966, F-479 1838, F-481 883, F-482 885, F-483 3473, F-484 1310, F-487 1852, F-490 2662, F-491 1995, F-492 1777, F-493 1940, F-495 1070, F-496 1354, F-503 2045, F-504 1592, F-509 993, F-522 2857, F-553 3419, F-562 2694, F-572 1972, F-573 2484, F-577 1480, F-580 1872, F-583 1080, F-97 1655, F-98 672, F-99 916, F-100 2040, F-102 851, F-103 749, F-104 844, F-106 1559, F-107 821, F-108 686, F-109 748, F-111 1903, F-113 791, F-114 630, F-203 1374, F-234 1247, F-283 963, F-295 1052, F-354 10997, F-383 1530, F-404 1232, F-565 3254, F-566 1070, F-570 2594, F-117 1110, F-118 1137, F-119 2661, F-122 1139, F-123 1385, F-124 1119, F-125 663, F-128 1889, F-129 2395, F-130 1355, F-131 1614, F-132 1378, F-133 2212, F-134 887, F-135 1732, F-136 1882, F-137 3473, F-138 615, F-140 3583, F-141 2716, F-142 1154, F-143 1433, F-144 1226, F-145 1174, F-146 1287, F-147 1970, F-228 2533, F-230 1004, F-239 1164, F-249 1070, F-252 5700, F-253 1632, F-257 3107, F-258 3482, F-259 1218, F-262 1320, F-263 1717, F-270 1644, F-274 1319, F-275 1810, F-280 994, F-305 1392, F-316 1061, F-318 1776, F-324 1886, F-326 2072, F-329 948, F-331 1613, F-339 3948, F-340 2068, F-341 5021, F-343 1521, F-347 2533, F-349 1940, F-362 1125, F-363 3110, F-366 3974, F-367 2136, F-369 3273, F-372 2497, F-373 2602, F-374 1696, F-375 2241, F-377 3525, F-378 1902, F-380 4540, F-382 1789, F-384 767, F-385 1349, F-386 1611, F-388 2096, F-389 1300, F-397 1210, F-399 1315, F-400 1053, F-401 1697, F-402 784, F-403 1568, F-405 2847, F-406 1238, F-407 1463, F-411 1471, F-416 1234, F-417 3291, F-419 684, F-420 895, F-432 1043, F-433 3865, F-435 5814, F-437 1670, F-440 681, F-446 1933, F-447 1601, F-451 1883, F-453 1964, F-456 3217, F-464 944, F-468 1352, F-470 1344, F-472 1347, F-486 1620, F-511 4988, F-547 4984, F-549 2762, F-550 1652, F-551 604, F-559 1211, F-561 3348, F-563 3259, F-564 3914, F-567 2176, F-569 2476, F-571 2338, F-582 1219, F-151 1741, F-152 943, F-154 954, F-155 1049, F-157 1148, F-158 622, F-229 2918, F-264 2416, F-279 871, F-317 753, F-368 4687, F-379 1312, F-421 1173, F-510 1948, F-163 770, F-165 892, F-166 636, F-167 1122, F-168 1339, F-169 1178, F-170 686, F-171 2311, F-172 1631, F-173 1961, F-174 2835, F-176 1248, F-223 1624, F-271 871, F-272 1162, F-273 1808, F-319 1243, F-345 2246, F-371 1471, F-523 1882, F-524 1036, F-180 1936, F-181 1500, F-182 931, F-183 1043, F-184 902, F-185 879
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
  FACTS-history.md:20423: from: F-580: explorations/compile-ladder/rung-checker-names-dotted-functional/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20427: from: F-549: explorations/compile-ladder/rung-front-alias-text-and-where/record.md is no file from the repository root or from explorations/
  FACTS-history.md:20433: from: F-550: explorations/compile-ladder/rung-front-alias-text-and-where/record.md is no file from the re
... (cut at 12000 characters)
```

## ledger.py check

`python3 /home/user/fortress-landing-42c/explorations/coordinator/tools/ledger.py check --summary`, exit 0.

```
ledger.py check: fortress-gap-ledger.md, 1594 rows, 0 fail the template

```

## ledger.py landing-check 47ec9dd49

`python3 /home/user/fortress-landing-42c/explorations/coordinator/tools/ledger.py landing-check 47ec9dd49`, exit 0.

```
ledger.py landing-check: 47ec9dd49..HEAD: no finding

```

## check-index.sh

`bash explorations/coordinator/check-index.sh`, exit 0.

```
INDEX.md check — 369be63bc0
notes in scope: 781   index entries: 890

== notes missing from INDEX.md (0) ==

== index lines naming a file that does not exist (0) ==

== index lines outside the note set, informational (104) ==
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

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/plan-moves.py --root /home/user/fortress-landing-42c --base 369be63bc --since 47ec9dd49`, exit 0.

```
plan-moves: 27 lines taken out of PLAN.md; PLAN-history.md gained 44 lines, under 11 headings
  gained heading: ### Where we stand
  gained heading: ### Work that can start now, with no decision
  gained heading: ### Phase 4. The switch-over
  gained heading: ### Phase 6. microGPT fast
  gained heading: ### Rungs to add, from the probes finished or finishing before the launch
  gained heading: ### The dispatch suite's later rungs, and the collision review's leftovers
  gained heading: ### The machinery, between runs (not rungs)
  gained heading: ### The consolidation rungs, before the representation program (`representation-design/00-rungs.md`; `reviews/compiler-architecture-review-2026-12-14.md`, section 4)
  gained heading: ## Climb batch 42c's landing, 2026-12-20
  gained heading: ### From PLAN's lists of rows, each row its own home
  gained heading: ### Climb batch 42c, listed for his review
LOOK PLAN.md:80, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 34, 461. The line: - Q-walk, walk's work in the batch whose step gives walk the checker's static types, after the switch-over (P-12: walk runs the checker and uses the static coer
LOOK PLAN.md:86, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 34, 461. The line: - Walk: R-1268, R-1269, R-1270, R-1271 and R-1272 with R-762, and R-1289 and R-1291, walk's generic methods and overrides, as one walk rung (R-1271 with review-
plan-moves: pass; 0 finished lines left in PLAN; 2 PLAN lines to look at

```

## queue-check.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/queue-check.py --root /home/user/fortress-landing-42c --base 369be63bc`, exit 0.

```
queue-check: 685 items, 1 new (709); open 70, consequential 70, routine 0; pass

```

## lengths.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/lengths.py --root /home/user/fortress-landing-42c --base 369be63bc`, exit 0.

```
lengths: 59 entries changed
- F-24: 1026 to 1262 characters (+236), grew past 600
- F-27: 2420 to 3644 characters (+1224), grew past 600
- F-97: 1520 to 1655 characters (+135), grew past 600
- F-130: 653 to 1355 characters (+702), grew past 600
- F-131: 1492 to 1614 characters (+122), grew past 600
- F-151: 1612 to 1741 characters (+129), grew past 600
- F-168: 990 to 1339 characters (+349), grew past 600
- F-172: 1241 to 1631 characters (+390), grew past 600
- F-229: 2869 to 2918 characters (+49), grew past 600
- F-264: 2351 to 2416 characters (+65), grew past 600
- F-298: 2630 to 2660 characters (+30), grew past 600
- F-312: 1907 to 2009 characters (+102), grew past 600
- F-314: 1455 to 1778 characters (+323), grew past 600
- F-316: 976 to 1061 characters (+85), grew past 600
- F-324: 1538 to 1886 characters (+348), grew past 600
- F-326: 2241 to 2072 characters (-169), over 600
- F-354: 10902 to 10997 characters (+95), grew past 600
- F-357: 878 to 1476 characters (+598), grew past 600
- F-366: 3476 to 3974 characters (+498), grew past 600
- F-376: 2436 to 2672 characters (+236), grew past 600
- F-379: 1267 to 1312 characters (+45), grew past 600
- F-388: 1928 to 2096 characters (+168), grew past 600
- F-408: 4960 to 6972 characters (+2012), grew past 600
- F-435: 3153 to 5814 characters (+2661), grew past 600
- F-472: 1353 to 1347 characters (-6), over 600
- F-482: 891 to 885 characters (-6), over 600
- F-483: 3424 to 3473 characters (+49), grew past 600
- F-492: 1783 to 1777 characters (-6), over 600
- F-505: 3588 to 4274 characters (+686), grew past 600
- F-510: 1945 to 1948 characters (+3), grew past 600
- F-547: 3854 to 4984 characters (+1130), grew past 600
- F-549: 3516 to 2762 characters (-754), over 600
- F-551: 456 to 604 characters (+148), over 600
- F-553: 3507 to 3419 characters (-88), over 600
- F-556: 2606 to 2595 characters (-11), over 600
- F-561: 3449 to 3348 characters (-101), over 600
- F-564: 3064 to 3914 characters (+850), grew past 600
- F-567: 2288 to 2176 characters (-112), over 600
- F-569: 2366 to 2476 characters (+110), grew past 600
- F-571: 2494 to 2338 characters (-156), over 600
- F-572: 2659 to 1972 characters (-687), over 600
- F-573: 2587 to 2484 characters (-103), over 600
- F-574: 1740 to 1568 characters (-172), over 600
- F-576: 3730 to gone characters (-3730)
- F-577: 1252 to 1480 characters (+228), grew past 600
- F-578: 2278 to gone characters (-2278)
- F-579: 1444 to gone characters (-1444)
- F-580: 2434 to 1872 characters (-562), over 600
- F-581: 1953 to gone characters (-1953)
- F-582: none to 1219 characters (+1219), over 600
- F-583: none to 1080 characters (+1080), over 600
- P-44: 1326 to 1356 characters (+30), grew past 600
- P-47: 933 to 963 characters (+30), grew past 600
- P-76: 788 to 789 characters (+1), grew past 600
- P-173: 3902 to 3896 characters (-6), over 600
- P-202: 1213 to 1197 characters (-16), over 600
- P-203: 760 to 595 characters (-165)
- P-205: 878 to 736 characters (-142), over 600
- P-206: 975 to 904 characters (-71), over 600
lengths: 33 already over 600 grew: F-24 (+236), F-27 (+1224), F-97 (+135), F-130 (+702), F-131 (+122), F-151 (+129), F-168 (+349), F-172 (+390), F-229 (+49), F-264 (+65), F-298 (+30), F-312 (+102), F-314 (+323), F-316 (+85), F-324 (+348), F-354 (+95), F-357 (+598), F-366 (+498), F-376 (+236), F-379 (+45), F-388 (+168), F-408 (+2012), F-435 (+2661), F-483 (+49), F-505 (+686), F-510 (+3), F-547 (+1130), F-564 (+850), F-569 (+110), F-577 (+228), P-44 (+30), P-47 (+30), P-76 (+1)
lengths: FACTS.md, at 369be63bc and now: 790326 to 794091 characters (+3765); 460 to 458 entries (-2); openings 69568 to 69066 characters (-502); 434 to 433 entries over 600 (-1)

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
sys.exit(1 if hit else 0) /home/user/fortress-landing-42c/explorations/compile-ladder/climb-batch-42c/record-landing/record.apply`, exit 0.

```
openings with a number: none

```

## git diff --stat 369be63bc

`git diff --stat 369be63bc -- explorations/`, exit 0.

```
 explorations/coordinator/FACTS-history.md          | 302 +++++++++++++++++++++
 explorations/coordinator/FACTS.md                  |  96 ++++---
 explorations/coordinator/PLAN-history.md           |  68 +++++
 explorations/coordinator/PLAN.md                   |  48 ++--
 explorations/coordinator/POSITIONS-history.md      |  48 ++++
 explorations/coordinator/POSITIONS.md              |  16 +-
 .../process-engineering/record-growth/rungs.csv    |  11 +
 explorations/coordinator/review-queue.md           |  52 ++--
 explorations/fortress-gap-ledger-history.md        |  12 +
 explorations/fortress-gap-ledger.md                |   4 +-
 10 files changed, 545 insertions(+), 112 deletions(-)

```

