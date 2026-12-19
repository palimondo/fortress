<!-- The record-landing workflow's mechanical checks, round 1, in the worktree /home/user/fortress-landing-42b at 2e2334a29: one line per check, then each command with its output, written by checks.sh. -->

# The mechanical checks, round 1

- reset: the six record files at 2e2334a29
- cut-only.txt: 1 of the 1 entries that cut-only.txt names have a line in the apply file
- words-subset.py, the cut-only lines (P-197): pass
- words-subset.py, every POSITIONS line of record.apply: exit 1 (information)
- record.py apply record.apply: pass
- ledger-clarity/apply.py rows.rewrite: pass
- ledger.py add: no rows.add, no row added
- record.py check --base 2e2334a29: pass
- ledger.py check: pass
- ledger.py landing-check 2350a5d51: pass
- check-index.sh: pass
- plan-moves.py: pass
  - plan-moves.py lists 2 PLAN lines to look at (its LOOK lines below)
- queue-check.py: pass
- lengths.py: pass
  - lengths.py: already over 600, and grew: F-32 (+1), F-48 (+149), F-87 (+97), F-132 (+141), F-140 (+2044), F-250 (+18), F-308 (+33), F-320 (+45), F-354 (+21), F-366 (+215), F-380 (+99), F-408 (+18), F-547 (+613), F-564 (+15), F-565 (+1039), F-569 (+134), P-188 (+110), P-189 (+235)
  - lengths.py: FACTS.md, at 2e2334a29 and now: 759560 to 758061 characters (-1499); 449 to 448 entries (-1); openings 66958 to 66860 characters (-98); 423 to 422 entries over 600 (-1)
- openings with a number, record.apply: exit 1 (information)
  - openings with a number: F-522
- git diff --stat 2e2334a29: pass

Every check passes.

## words-subset.py, the cut-only lines (P-197)

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../record-clarity/words-subset.py /home/user/fortress-landing-42b/tmp/cut-only.bNscj4 --root /home/user/fortress-landing-42b`, exit 0.

```
words-subset: 1 entries, 0 add words

```

## words-subset.py, every POSITIONS line of record.apply

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../record-clarity/words-subset.py /home/user/fortress-landing-42b/tmp/positions.QmFzaY --root /home/user/fortress-landing-42b`, exit 1.

```
P-38: adds took, asserted, nine, were
P-163: adds 419`
P-188: adds and x2, its x3, `one_library_tests, compiles, links, run, stops, at x2, `asexprstring`, asserts x2, r-1559, `asdebugstring`, r-363
P-189: adds the x3, by, one, and x3, its x4, name, `comparison`, spelled, 1109-1202`, `one_library_tests, asserts x2, compiles, links, run, stops, at x2, `asexprstring`, which x2, prelude's x2, answers, library's, does, not, r-1559, `asdebugstring`, expect, form, r-363
P-73: adds came
P-184: adds 3460-3485`
words-subset: 7 entries, 6 add words

```

## record.py apply record.apply

`python3 /home/user/fortress-landing-42b/explorations/coordinator/tools/record.py apply /home/user/fortress-landing-42b/explorations/compile-ladder/climb-batch-42b/record-landing/record.apply --by climb batch 42b landing workflow (Opus)`, exit 0.

```
F-557: rewritten
F-32: rewritten
F-48: rewritten
F-67: rewritten
F-87: rewritten
F-250: rewritten
F-308: rewritten
F-320: rewritten
F-408: rewritten
F-496: rewritten
F-522: rewritten
F-562: rewritten
F-97: rewritten
F-354: rewritten
F-565: rewritten
F-566: rewritten
F-122: rewritten
F-132: rewritten
F-568: merged into F-140
F-140: F-568 merged in, rewritten
F-366: rewritten
F-378: rewritten
F-380: rewritten
F-435: rewritten
F-547: rewritten
F-561: rewritten
F-563: rewritten
F-564: rewritten
F-567: rewritten
F-569: rewritten
P-38: rewritten
P-163: rewritten
P-188: rewritten
P-189: rewritten
P-73: rewritten
P-184: rewritten
P-197: rewritten

```

## ledger-clarity/apply.py rows.rewrite

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../ledger-clarity/apply.py /home/user/fortress-landing-42b/tmp/rows.aS3bqk --root /home/user/fortress-landing-42b`, exit 0.

```
row 363: rewritten (929 characters); its earlier line is in fortress-gap-ledger-history.md
apply.py: 1 changes

```

## record.py check --base 2e2334a29

`python3 /home/user/fortress-landing-42b/explorations/coordinator/tools/record.py check --base 2e2334a29`, exit 0.

```
reported, not failing:
  FACTS.md: size: 422 entries over 600 characters: F-7 1123, F-9 654, F-11 2241, F-12 1745, F-18 2042, F-19 923, F-20 1630, F-21 980, F-22 1372, F-23 879, F-24 1026, F-25 966, F-26 1634, F-27 2420, F-28 619, F-29 1899, F-269 1158, F-291 1430, F-301 1192, F-302 2029, F-348 1849, F-350 4777, F-351 2483, F-355 2233, F-356 1679, F-357 878, F-358 2213, F-395 1265, F-418 804, F-449 1600, F-460 2711, F-466 2903, F-467 2259, F-480 1042, F-488 2096, F-489 3965, F-497 3838, F-498 1665, F-499 1900, F-500 5237, F-501 2809, F-502 2649, F-505 3588, F-506 2858, F-507 1854, F-508 1349, F-512 1393, F-513 2738, F-514 2118, F-515 1176, F-516 2337, F-517 2711, F-518 1276, F-519 3807, F-520 1865, F-521 3588, F-525 1350, F-526 2816, F-527 1803, F-528 1589, F-529 1273, F-530 2124, F-531 1369, F-532 2150, F-533 1175, F-534 2196, F-535 1234, F-536 2247, F-537 1615, F-538 2104, F-541 752, F-542 650, F-543 800, F-544 882, F-545 1073, F-546 751, F-548 1188, F-556 2241, F-557 1286, F-558 1080, F-32 2346, F-34 1948, F-35 1360, F-36 971, F-37 936, F-39 1324, F-41 1285, F-42 945, F-43 1188, F-44 1762, F-45 1588, F-46 1870, F-47 1710, F-48 769, F-49 990, F-50 1012, F-52 844, F-53 1906, F-57 809, F-58 2181, F-59 1473, F-60 927, F-61 863, F-62 1855, F-63 1615, F-64 777, F-65 1428, F-67 1636, F-69 1750, F-70 1619, F-71 2605, F-72 821, F-73 2685, F-75 3133, F-76 1456, F-77 730, F-78 1778, F-79 1223, F-80 1173, F-81 867, F-82 631, F-83 1374, F-84 1199, F-85 1668, F-86 772, F-87 1789, F-88 1665, F-89 1805, F-90 1038, F-91 1245, F-92 1979, F-93 1021, F-221 1001, F-225 2728, F-226 1241, F-227 1738, F-231 873, F-232 1788, F-235 1132, F-236 775, F-237 1915, F-240 979, F-242 1741, F-250 2923, F-251 1871, F-255 3894, F-256 2236, F-265 954, F-266 884, F-267 846, F-268 3091, F-276 859, F-277 3150, F-278 1506, F-281 810, F-282 4519, F-285 1193, F-286 2406, F-287 813, F-290 3135, F-293 1456, F-294 3051, F-296 1620, F-297 1310, F-298 2630, F-299 1849, F-303 1027, F-306 1020, F-307 1497, F-308 1370, F-309 981, F-310 756, F-311 866, F-312 1720, F-313 1296, F-314 1247, F-320 1551, F-321 1627, F-322 911, F-323 1298, F-325 3353, F-327 1289, F-328 903, F-332 2724, F-333 2808, F-334 993, F-335 1514, F-336 1638, F-337 1143, F-338 711, F-342 3467, F-344 1305, F-364 2080, F-365 3437, F-370 2242, F-376 2436, F-381 1273, F-390 2065, F-391 1377, F-392 707, F-393 718, F-394 1683, F-396 2196, F-408 4960, F-409 1210, F-410 1315, F-426 970, F-427 814, F-428 1258, F-429 3983, F-431 828, F-436 1451, F-438 1020, F-442 1363, F-443 3358, F-444 3720, F-445 1340, F-448 3136, F-450 2985, F-452 1720, F-455 3499, F-458 2377, F-469 2216, F-473 2544, F-474 2178, F-475 1062, F-476 1167, F-477 1282, F-478 1966, F-479 1838, F-481 883, F-482 891, F-483 2894, F-484 1310, F-487 1852, F-490 2662, F-491 1995, F-492 1783, F-493 1940, F-495 1070, F-496 1354, F-503 2045, F-504 1592, F-509 993, F-522 2787, F-553 3507, F-562 2619, F-97 1360, F-98 672, F-99 916, F-100 2040, F-102 851, F-103 749, F-104 844, F-106 1559, F-107 821, F-108 686, F-109 748, F-111 1903, F-113 791, F-114 630, F-203 1374, F-234 1247, F-283 963, F-295 1052, F-354 12224, F-383 1530, F-404 1232, F-565 3030, F-566 1483, F-117 1110, F-118 1137, F-119 2661, F-122 1118, F-123 1385, F-124 1119, F-125 663, F-128 1889, F-129 2395, F-130 653, F-131 1220, F-132 1378, F-133 2212, F-134 887, F-135 1732, F-136 1882, F-137 3473, F-138 615, F-140 3832, F-141 2716, F-142 1154, F-143 1433, F-144 1226, F-145 1174, F-146 1287, F-147 1970, F-228 2533, F-230 1004, F-239 1164, F-249 1070, F-252 5700, F-253 1632, F-257 3107, F-258 3482, F-259 1218, F-262 1320, F-263 1717, F-270 1644, F-274 1319, F-275 1810, F-280 994, F-305 1392, F-316 832, F-318 1776, F-324 1538, F-326 2240, F-329 948, F-331 1325, F-339 3948, F-340 1743, F-341 5021, F-343 1521, F-347 2533, F-349 1940, F-362 1125, F-363 3110, F-366 3465, F-367 2136, F-369 3273, F-372 2497, F-373 2602, F-374 1696, F-375 2241, F-377 3525, F-378 1840, F-380 4540, F-382 1789, F-384 767, F-385 1349, F-386 1611, F-388 1928, F-389 1300, F-397 1210, F-399 1315, F-400 1053, F-401 1697, F-402 784, F-403 1568, F-405 2847, F-406 1238, F-407 1463, F-411 1471, F-416 1234, F-417 3291, F-419 684, F-420 895, F-432 1043, F-433 3865, F-435 2623, F-437 1670, F-440 681, F-446 1933, F-447 1601, F-451 1883, F-453 1964, F-456 3217, F-464 944, F-468 1352, F-470 1344, F-472 1275, F-486 1620, F-511 4988, F-547 3164, F-549 2402, F-550 1168, F-559 1211, F-561 2971, F-563 2797, F-564 3046, F-567 2333, F-569 2410, F-151 1612, F-152 943, F-154 954, F-155 1049, F-157 1148, F-158 622, F-229 2869, F-264 2351, F-279 871, F-317 753, F-368 4687, F-379 1267, F-421 1173, F-510 1945, F-163 770, F-165 892, F-166 636, F-167 1122, F-168 990, F-169 1178, F-170 686, F-171 2311, F-172 1241, F-173 1961, F-174 2835, F-176 1248, F-223 1624, F-271 871, F-272 1162, F-273 1808, F-319 1243, F-345 2246, F-371 1471, F-523 1882, F-524 1036, F-180 1936, F-181 1500, F-182 931, F-183 1043, F-184 902, F-185 879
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
  POSITIONS.md: size: 110 entries over 600 characters: P-7 844, P-8 602, P-9 1214, P-11 709, P-12 780, P-198 736, P-19 758, P-25 1277, P-26 1344, P-27 828, P-28 780, P-30 959, P-32 805, P-33 2797, P-175 1699, P-180 955, P-183 757, P-186 1483, P-190 753, P-37 1977, P-38 1369, P-39 1402, P-40 2026, P-41 823, P-43 685, P-44 1326, P-45 2242, P-46 2355, P-47 933, P-48 1449, P-49 982, P-50 772, P-51 1019, P-54 829, P-55 1001, P-56 1114, P-57 923, P-58 1674, P-59 774, P-60 1797, P-62 710, P-146 1116, P-147 1268, P-148 888, P-149 1049, P-151 1657, P-152 1408, P-154 1102, P-155 1145, P-156 1691, P-157 1185, P-158 750, P-160 1256, P-162 2024, P-163 1670, P-164 2183, P-167 1659, P-169 2569, P-170 1070, P-181 949, P-182 1785, P-187 1035, P-188 1056, P-189 1437, P-194 880, P-199 1677, P-200 1612, P-69 1120, P-71 694, P-72 665, P-73 2202, P-74 883, P-75 658, P-76 788, P-78 1270, P-79 855, P-80 987, P-153 1067, P-159 1276, P-161 1771, P-165 2258, P-166 1049, P-168 1694, P-171 1839, P-172 2060, P-173 3902, P-174 2802, P-176 1160, P-178 1540, P-195 2176, P-84 1439, P-85 1000, P-87 1706, P-88 1074, P-91 713, P-184 1181, P-185 1149, P-191 931, P-192 2358, P-193 3079, P-196 1836, P-197 1634, P-95 683, P-96 987, P-97 1144, P-179 777, P-102 1028, P-103 947, P-125 602, P-177 689
  POSITIONS-history.md:708: from: P-29: no heading of .claude/skills/fortress-repo/references/gate.md holds "The ladder regression"
  POSITIONS-history.md:3098: from: P-27: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3104: from: P-37: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3110: from: P-33: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3116: from: P-84: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3122: from: P-59: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3128: from: P-153: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3134: from: P-154: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3146: from: P-12: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3152: from: P-58: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3158: from: P-7: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3164: from: P-25: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3170: from: P-44: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3176: from: P-48: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3182: from: P-152: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3188: from: P-158: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3194: from: P-17: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3202: from: P-43: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3206: from: P-58: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3210: from: P-153: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3222: from: P-37: no heading of explorations/coordinator/HELD.md holds "Held from his page comments (2026-10-29)"
  POSITIONS-history.md:3666: from: P-169: no heading of explorations/coordinator/HELD.md holds "Held in chat (2026-11-07)"
  POSITIONS-history.md:3694: from: P-169: no heading of explorations/coordinator/HELD.md holds "Held in chat (2026-11-08)"
  POSITIONS-history.md:3700: from: P-170: no heading of explorations/coordinator/HELD.md holds "Held in chat (2026-11-08)"
  POSITIONS-history.md:3740: from: P-171: no heading of explorations/coordinator/HELD.md holds "Held in chat (2026-11-08)"
  POSITIONS-history.md:3750: from: P-172: no heading of explorations/coordinator/HELD.md holds "Held in chat (2026-11-08)"
  POSITIONS-history.md:3760: from: P-76: no heading of explorations/coordinator/HELD.md holds "Held in chat (2026-11-08)"
  POSITIONS-history.md:3766: from: P-172: no heading of explorations/coordinator/HELD.md holds "Held in chat (2026-11-08)"
  POSITIONS-history.md:3778: from: P-169: no heading of explorations/coordinator/HELD.md holds "Held in chat (2026-11-08)"
  POSITIONS-history.md:3796: from: P-173: no heading of explorations/coordinator/HELD.md holds "Held in chat (2026-11-08)"
  POSITIONS-history.md:3800: from: P-174: no heading of explorations/coordinator/HELD.md holds "Held in chat (2026-11-08)"
  POSITIONS-history.md:3804: from: P-175: no heading of explorations/coordinator/HELD.md holds "Held in chat (2026-11-08)"
  POSITIONS-history.md:4224: from: P-102: no heading of explorations/coordinator/HELD.md holds "Held in chat (2026-11-18)"
  FACTS.md:337: section: F
... (cut at 12000 characters)
```

## ledger.py check

`python3 /home/user/fortress-landing-42b/explorations/coordinator/tools/ledger.py check --summary`, exit 0.

```
ledger.py check: fortress-gap-ledger.md, 1563 rows, 0 fail the template

```

## ledger.py landing-check 2350a5d51

`python3 /home/user/fortress-landing-42b/explorations/coordinator/tools/ledger.py landing-check 2350a5d51`, exit 0.

```
ledger.py landing-check: 2350a5d51..HEAD: no finding

```

## check-index.sh

`bash explorations/coordinator/check-index.sh`, exit 0.

```
INDEX.md check — 2e2334a29d
notes in scope: 774   index entries: 883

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

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/plan-moves.py --root /home/user/fortress-landing-42b --base 2e2334a29 --since 2350a5d51`, exit 0.

```
plan-moves: 32 lines taken out of PLAN.md; PLAN-history.md gained 49 lines, under 10 headings
  gained heading: ### Where we stand
  gained heading: ### Work that can start now, with no decision
  gained heading: ### Phase 4. The switch-over
  gained heading: ### Phase 6. microGPT fast
  gained heading: ### Climb batch 30, listed for his review
  gained heading: ### The seventeen rungs of the record (`coordinator/CLIMB-BATCH-42.md`, section 4)
  gained heading: ### The dispatch suite's later rungs, and the collision review's leftovers
  gained heading: ## Climb batch 42b's landing, 2026-12-19
  gained heading: ### The consolidation rungs, before the representation program (`representation-design/00-rungs.md`; `reviews/compiler-architecture-review-2026-12-14.md`, section 4)
  gained heading: ### Climb batch 42b, listed for his review
LOOK PLAN.md:80, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 34, 461. The line: - Q-walk, walk's work in the batch whose step gives walk the checker's static types, after the switch-over (P-12: walk runs the checker and uses the static coer
LOOK PLAN.md:86, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 34, 461. The line: - Walk: R-1268, R-1269, R-1270, R-1271 and R-1272 with R-762, and R-1289 and R-1291, walk's generic methods and overrides, as one walk rung (R-1271 with review-
plan-moves: pass; 0 finished lines left in PLAN; 2 PLAN lines to look at

```

## queue-check.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/queue-check.py --root /home/user/fortress-landing-42b --base 2e2334a29`, exit 0.

```
queue-check: 684 items, 2 new (707, 708); open 70, consequential 70, routine 0; pass

```

## lengths.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/lengths.py --root /home/user/fortress-landing-42b --base 2e2334a29`, exit 0.

```
lengths: 37 entries changed
- F-32: 2345 to 2346 characters (+1), grew past 600
- F-48: 620 to 769 characters (+149), grew past 600
- F-67: 1681 to 1636 characters (-45), over 600
- F-87: 1692 to 1789 characters (+97), grew past 600
- F-97: 1392 to 1360 characters (-32), over 600
- F-122: 1132 to 1118 characters (-14), over 600
- F-132: 1237 to 1378 characters (+141), grew past 600
- F-140: 1788 to 3832 characters (+2044), grew past 600
- F-250: 2905 to 2923 characters (+18), grew past 600
- F-308: 1337 to 1370 characters (+33), grew past 600
- F-320: 1506 to 1551 characters (+45), grew past 600
- F-354: 12203 to 12224 characters (+21), grew past 600
- F-366: 3250 to 3465 characters (+215), grew past 600
- F-378: 1970 to 1840 characters (-130), over 600
- F-380: 4441 to 4540 characters (+99), grew past 600
- F-408: 4942 to 4960 characters (+18), grew past 600
- F-435: 2702 to 2623 characters (-79), over 600
- F-496: 1781 to 1354 characters (-427), over 600
- F-522: 3169 to 2787 characters (-382), over 600
- F-547: 2551 to 3164 characters (+613), grew past 600
- F-557: 1288 to 1286 characters (-2), over 600
- F-561: 3133 to 2971 characters (-162), over 600
- F-562: 2758 to 2619 characters (-139), over 600
- F-563: 3044 to 2797 characters (-247), over 600
- F-564: 3031 to 3046 characters (+15), grew past 600
- F-565: 1991 to 3030 characters (+1039), grew past 600
- F-566: 2875 to 1483 characters (-1392), over 600
- F-567: 2333 to 2333 characters (+0), over 600
- F-568: 3129 to gone characters (-3129)
- F-569: 2276 to 2410 characters (+134), grew past 600
- P-38: 1376 to 1369 characters (-7), over 600
- P-73: 2483 to 2202 characters (-281), over 600
- P-163: 1670 to 1670 characters (+0), over 600
- P-184: 1181 to 1181 characters (+0), over 600
- P-188: 946 to 1056 characters (+110), grew past 600
- P-189: 1202 to 1437 characters (+235), grew past 600
- P-197: 1682 to 1634 characters (-48), over 600
lengths: 18 already over 600 grew: F-32 (+1), F-48 (+149), F-87 (+97), F-132 (+141), F-140 (+2044), F-250 (+18), F-308 (+33), F-320 (+45), F-354 (+21), F-366 (+215), F-380 (+99), F-408 (+18), F-547 (+613), F-564 (+15), F-565 (+1039), F-569 (+134), P-188 (+110), P-189 (+235)
lengths: FACTS.md, at 2e2334a29 and now: 759560 to 758061 characters (-1499); 449 to 448 entries (-1); openings 66958 to 66860 characters (-98); 423 to 422 entries over 600 (-1)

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
sys.exit(1 if hit else 0) /home/user/fortress-landing-42b/explorations/compile-ladder/climb-batch-42b/record-landing/record.apply`, exit 1.

```
F-522: Under the one library, 1,485 of the compiler prelude's 2,463 compiled JUnit tests passed as run, and 2,225 (90.3 %) without R-1299's cascade.
openings with a number: F-522

```

## git diff --stat 2e2334a29

`git diff --stat 2e2334a29 -- explorations/`, exit 0.

```
 explorations/coordinator/FACTS-history.md          | 180 +++++++++++++++++++++
 explorations/coordinator/FACTS.md                  |  59 ++++---
 explorations/coordinator/PLAN-history.md           |  71 ++++++++
 explorations/coordinator/PLAN.md                   |  58 +++----
 explorations/coordinator/POSITIONS-history.md      |  42 +++++
 explorations/coordinator/POSITIONS.md              |  14 +-
 .../process-engineering/record-growth/rungs.csv    |   9 ++
 explorations/coordinator/review-queue.md           |  41 +++--
 explorations/fortress-gap-ledger-history.md        |   6 +
 explorations/fortress-gap-ledger.md                |   2 +-
 10 files changed, 400 insertions(+), 82 deletions(-)

```

