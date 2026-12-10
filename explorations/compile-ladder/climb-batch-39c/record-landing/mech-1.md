<!-- The record-landing workflow's mechanical checks, round 1, in the worktree /home/user/fortress-landing-39c at e62bfbded: one line per check, then each command with its output, written by checks.sh. -->

# The mechanical checks, round 1

- reset: the six record files at e62bfbded
- words-subset.py: no cut-only.txt, nothing to check
- words-subset.py, every POSITIONS line of record.apply: exit 1 (information)
- record.py apply record.apply: pass
- ledger-clarity/apply.py rows.rewrite: pass
- ledger.py add, row line 1 of rows.add, in "7. Numerals, floats and comparisons": pass
  - row 1399, in "7. Numerals, floats and comparisons"
- ledger.py add, row line 2 of rows.add, in "7. Numerals, floats and comparisons": pass
  - row 1400, in "7. Numerals, floats and comparisons"
- record.py check --base e62bfbded: pass
- ledger.py check: pass
- ledger.py landing-check 229ff3c18: pass
- check-index.sh: pass
- plan-moves.py: pass
  - plan-moves.py lists 3 PLAN lines to look at (its LOOK lines below)
- queue-check.py: pass
- lengths.py: pass
  - lengths.py: already over 600, and grew: F-26 (+7), F-69 (+545), F-73 (+821), F-89 (+955), F-123 (+14), F-137 (+1651), F-232 (+455), F-250 (+1364), F-318 (+406), F-339 (+952), F-341 (+1336), F-347 (+283), F-354 (+697), F-368 (+990), F-380 (+1301), F-405 (+18), F-433 (+665), F-443 (+404), F-448 (+483), F-455 (+96), F-460 (+549), F-466 (+204), F-467 (+555), P-176 (+69)
  - lengths.py: FACTS.md, at e62bfbded and now: 517807 to 525467 characters (+7660); 361 to 355 entries (-6); openings 51822 to 50577 characters (-1245); 334 to 331 entries over 600 (-3)
- openings with a number, record.apply: exit 1 (information)
  - openings with a number: P-176
- git diff --stat e62bfbded: pass

Every check passes.

## words-subset.py, every POSITIONS line of record.apply

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../record-clarity/words-subset.py /home/user/fortress-landing-39c/tmp/positions.0V5aak --root /home/user/fortress-landing-39c`, exit 1.

```
P-45: adds two
P-176: adds at x2, one, the, for, place's, first, evaluation, is, field, filled, its, each, instance, f-347
P-175: adds 1341-1357`
words-subset: 4 entries, 3 add words

```

## record.py apply record.apply

`python3 /home/user/fortress-landing-39c/explorations/coordinator/tools/record.py apply /home/user/fortress-landing-39c/explorations/compile-ladder/climb-batch-39c/record-landing/record.apply --by climb batch 39c landing workflow (Opus)`, exit 0.

```
F-12: rewritten
F-27: rewritten
F-250: rewritten
F-69: rewritten
F-123: rewritten
F-227: rewritten
F-232: rewritten
F-274: rewritten
F-461: merged into F-318
F-318: F-461 merged in, rewritten
F-347: rewritten
F-462: merged into F-349
F-349: F-462 merged in, rewritten
F-354: rewritten
F-358: rewritten
F-374: rewritten
F-401: rewritten
F-463: merged into F-433
F-433: F-463 merged in, rewritten
F-443: rewritten
F-446: rewritten
F-450: rewritten
F-452: rewritten
F-455: rewritten
F-89: rewritten
F-460: rewritten
F-464: rewritten
F-465: removed
F-466: rewritten
F-467: rewritten
F-26: rewritten
F-405: rewritten
F-457: merged into F-380
F-380: F-457 merged in, rewritten
F-37: rewritten
F-73: rewritten
F-342: rewritten
F-368: rewritten
F-448: rewritten
F-339: rewritten
F-459: merged into F-137
F-137: F-459 merged in, rewritten
F-341: rewritten
F-458: rewritten
P-76: rewritten
P-45: rewritten
P-176: rewritten
P-175: rewritten
P-183: added

```

## ledger-clarity/apply.py rows.rewrite

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../ledger-clarity/apply.py /home/user/fortress-landing-39c/tmp/rows.arb75X --root /home/user/fortress-landing-39c`, exit 0.

```
row 996: rewritten (1046 characters); its earlier line is in fortress-gap-ledger-history.md
apply.py: 1 changes

```

## ledger.py add, row line 1 of rows.add, in "7. Numerals, floats and comparisons"

`python3 /home/user/fortress-landing-39c/explorations/coordinator/tools/ledger.py add /home/user/fortress-landing-39c/tmp/adds.eg9yBd/row-1.txt --section 7. Numerals, floats and comparisons`, exit 0.

```
row 1399, in "7. Numerals, floats and comparisons"
rows that cite the same files: 51, 79, 94, 95, 317, 325, 328, 338, 360, 361, 364, 437, 454, 477, 691, 862, 943, 944, 945, 957 and 32 more

```

## ledger.py add, row line 2 of rows.add, in "7. Numerals, floats and comparisons"

`python3 /home/user/fortress-landing-39c/explorations/coordinator/tools/ledger.py add /home/user/fortress-landing-39c/tmp/adds.eg9yBd/row-2.txt --section 7. Numerals, floats and comparisons`, exit 0.

```
row 1400, in "7. Numerals, floats and comparisons"
rows that cite the same files: 21, 307, 364, 400, 447, 455, 505, 510, 515, 516, 518, 535, 541, 555, 559, 575, 587, 588, 589, 591 and 49 more

```

## record.py check --base e62bfbded

`python3 /home/user/fortress-landing-39c/explorations/coordinator/tools/record.py check --base e62bfbded`, exit 0.

```
reported, not failing:
  FACTS.md: size: 331 entries over 600 characters: F-7 1123, F-9 654, F-11 1680, F-12 1282, F-18 1596, F-19 923, F-20 1630, F-21 980, F-22 1146, F-23 879, F-24 1026, F-25 966, F-26 1634, F-27 2420, F-28 619, F-29 1899, F-269 1158, F-291 1258, F-301 1192, F-302 1288, F-348 1698, F-350 3062, F-351 2450, F-355 1537, F-356 1412, F-357 878, F-358 1675, F-395 1301, F-418 804, F-449 1600, F-460 2147, F-466 2525, F-467 2249, F-32 2233, F-34 1948, F-35 1360, F-36 971, F-37 918, F-39 1324, F-41 944, F-42 945, F-43 1188, F-44 1762, F-45 1588, F-46 1870, F-47 1710, F-48 620, F-49 990, F-50 1012, F-52 844, F-53 1906, F-57 809, F-58 2618, F-59 1519, F-60 927, F-61 863, F-62 1855, F-63 1615, F-64 777, F-65 1428, F-67 1612, F-69 1717, F-70 630, F-71 2554, F-72 821, F-73 2384, F-75 3100, F-76 1456, F-77 730, F-78 1778, F-79 1223, F-80 1173, F-81 867, F-82 631, F-83 1568, F-84 1199, F-85 1668, F-86 772, F-87 1692, F-88 1665, F-89 1650, F-90 1038, F-91 757, F-92 1878, F-93 1021, F-221 1001, F-225 2728, F-226 1208, F-227 1590, F-231 873, F-232 2095, F-235 1132, F-236 775, F-237 1915, F-240 732, F-242 1741, F-250 2621, F-251 1871, F-255 3491, F-256 2273, F-265 954, F-266 746, F-267 846, F-268 2410, F-276 859, F-277 3132, F-278 1506, F-281 810, F-282 4318, F-285 1193, F-286 2406, F-287 813, F-290 1395, F-293 959, F-294 1231, F-296 1620, F-297 1190, F-298 2630, F-299 1849, F-303 1027, F-306 1073, F-307 1497, F-308 1337, F-309 981, F-310 756, F-311 866, F-312 1720, F-313 1354, F-314 1247, F-320 1434, F-321 1627, F-322 911, F-323 1298, F-325 2588, F-327 1289, F-328 903, F-332 2724, F-333 1707, F-334 993, F-335 1514, F-336 1638, F-337 1143, F-338 711, F-342 3038, F-344 1307, F-364 2084, F-365 3437, F-370 2061, F-376 2362, F-381 1273, F-390 2065, F-391 1377, F-392 707, F-393 718, F-394 1683, F-396 2196, F-408 4942, F-409 1210, F-410 1315, F-426 970, F-427 814, F-428 1225, F-429 3743, F-431 828, F-436 1384, F-438 1020, F-442 1363, F-443 3029, F-444 3608, F-445 1340, F-448 1911, F-450 2967, F-452 1713, F-455 2881, F-458 2381, F-97 917, F-98 672, F-99 771, F-100 2040, F-102 851, F-103 749, F-104 844, F-106 1559, F-107 821, F-108 686, F-109 748, F-111 1903, F-113 791, F-114 630, F-203 1374, F-234 1247, F-283 963, F-295 1052, F-354 2018, F-383 1530, F-404 1232, F-117 1110, F-118 1137, F-119 1741, F-122 969, F-123 1334, F-124 1119, F-125 663, F-128 1889, F-129 2395, F-130 676, F-131 1220, F-132 1237, F-133 1934, F-134 869, F-135 693, F-136 1864, F-137 3473, F-138 615, F-140 1404, F-141 2716, F-142 1154, F-143 1196, F-144 1226, F-145 1174, F-146 1294, F-147 1970, F-228 2533, F-230 1004, F-239 1304, F-249 1070, F-252 4717, F-253 1632, F-257 2214, F-258 2774, F-259 1218, F-262 1320, F-263 1717, F-270 1644, F-274 1319, F-275 1810, F-280 994, F-305 1392, F-316 832, F-318 2450, F-324 1538, F-326 1229, F-329 948, F-331 1325, F-339 2420, F-340 1501, F-341 4322, F-343 1521, F-347 2149, F-349 1940, F-362 1125, F-363 3110, F-366 3075, F-367 2136, F-369 3273, F-372 2396, F-373 2295, F-374 1663, F-375 2241, F-377 3440, F-378 1699, F-380 3346, F-382 1163, F-384 767, F-385 1349, F-386 1498, F-388 1941, F-389 1300, F-397 1210, F-399 1315, F-400 1053, F-401 1600, F-402 784, F-403 1568, F-405 2847, F-406 1870, F-407 1463, F-411 1471, F-416 1234, F-417 3124, F-419 684, F-420 895, F-432 1043, F-433 2930, F-435 2043, F-437 1670, F-440 681, F-446 1860, F-447 1601, F-451 1883, F-453 1496, F-456 2194, F-464 926, F-151 1612, F-152 943, F-154 954, F-155 1049, F-157 1148, F-158 622, F-229 2869, F-264 2165, F-279 871, F-317 753, F-368 3415, F-379 1267, F-421 1173, F-163 770, F-165 892, F-166 636, F-167 1122, F-168 990, F-169 1178, F-170 686, F-171 2311, F-172 1241, F-173 1961, F-174 2835, F-176 1248, F-223 1624, F-271 871, F-272 1162, F-273 1273, F-319 1243, F-345 2246, F-371 1353, F-180 1936, F-181 1282, F-182 1047, F-183 1043, F-184 902, F-185 879
  FACTS-history.md:9618: from: F-366: :1117 is no file from the repository root or from explorations/
  FACTS-history.md:14737: from: F-408: explorations/compile-ladder/rung-checker-ties-imports/record.md is no file from the repository root or from explorations/
  FACTS-history.md:14743: from: F-429: explorations/compile-ladder/rung-checker-ties-imports/record.md is no file from the repository root or from explorations/
  FACTS-history.md:15391: from: F-342: no heading of explorations/coordinator/review-queue.md holds "Settled at the triage of 2026-12-08 (76)"
  FACTS-history.md:15421: from: F-408: no heading of explorations/coordinator/review-queue.md holds "Settled at the triage of 2026-12-08 (76)"
  POSITIONS.md: size: 93 entries over 600 characters: P-7 844, P-9 1279, P-11 709, P-12 780, P-19 758, P-25 1303, P-26 1344, P-27 828, P-28 828, P-29 694, P-30 781, P-32 805, P-33 1860, P-175 1699, P-180 986, P-183 745, P-37 1383, P-38 696, P-39 1402, P-40 2026, P-41 823, P-43 662, P-44 1380, P-45 2242, P-46 2355, P-47 933, P-48 1449, P-49 982, P-50 772, P-51 1019, P-54 829, P-55 1001, P-56 1114, P-57 923, P-58 1674, P-59 774, P-60 1797, P-62 736, P-146 1116, P-147 1268, P-148 888, P-149 1049, P-151 1598, P-152 1408, P-154 1177, P-155 1145, P-156 1691, P-157 1185, P-158 750, P-160 1256, P-162 2024, P-163 1670, P-164 2183, P-167 1659, P-169 2559, P-170 1070, P-181 949, P-182 1785, P-69 1120, P-71 694, P-72 665, P-73 1053, P-74 883, P-75 658, P-76 788, P-78 1270, P-79 855, P-80 987, P-153 1067, P-159 1276, P-161 1771, P-165 2258, P-166 1049, P-168 1694, P-171 1839, P-172 2060, P-173 3902, P-174 2802, P-176 1164, P-178 1540, P-84 1201, P-85 884, P-87 1014, P-88 1032, P-91 713, P-95 683, P-96 987, P-97 1144, P-179 777, P-102 704, P-103 947, P-125 602, P-177 689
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
  FACTS.md:262: section: F-262: "Numerals" names more than one heading of Specification/basic/lexical-structure.tex: Specification/basic/lexical-structure.tex:1062-1162, Specification/basic/lexical-structure.tex:1475-1501  (2 sections)
record.py check: FACTS.md 355 entries, POSITIONS.md 109 entries; 0 failures; reported: from 38, section 1, size 2

```

## ledger.py check

`python3 /home/user/fortress-landing-39c/explorations/coordinator/tools/ledger.py check --summary`, exit 0.

```
ledger.py check: fortress-gap-ledger.md, 1399 rows, 0 fail the template

```

## ledger.py landing-check 229ff3c18

`python3 /home/user/fortress-landing-39c/explorations/coordinator/tools/ledger.py landing-check 229ff3c18`, exit 0.

```
ledger.py landing-check: 229ff3c18..HEAD: no finding

```

## check-index.sh

`bash explorations/coordinator/check-index.sh`, exit 0.

```
INDEX.md check — e62bfbded2
notes in scope: 689   index entries: 784

== notes missing from INDEX.md (0) ==

== index lines naming a file that does not exist (0) ==

== index lines outside the note set, informational (90) ==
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
explorations/perf-probes/generic-distribute/REPORT.md
explorations/perf-probes/helper-calls/REPORT.md
explorations/perf-probes/immutable-arrays/REPORT.md
explorations/perf-probes/integer-power/REPORT.md
explorations/perf-probes/loader-declaring-type/REPORT.md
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
explorations/perf-probes/self-type-exclusion/REPORT.md
explorations/perf-probes/self-type-idiom/REPORT.md
explorations/perf-probes/symbolic-operators-2/REPORT.md
explorations/perf-probes/symbolic-operators/REPORT.md
explorations/perf-probes/symbolic-operators/SORT.md
explorations/perf-probes/team-demos/REPORT.md
explorations/perf-probes/trait-generic-method-inference/REPORT.md
explorations/perf-probes/transactions/REPORT.md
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

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/plan-moves.py --root /home/user/fortress-landing-39c --base e62bfbded --since 229ff3c18`, exit 0.

```
plan-moves: 29 lines taken out of PLAN.md; PLAN-history.md gained 43 lines, under 9 headings
  gained heading: ### Where we stand
  gained heading: ### Phase 4. The switch-over
  gained heading: ### Phase 3's candidates at its end
  gained heading: ### Phase 6. microGPT fast
  gained heading: ### Climb batch 24, listed for his review
  gained heading: ### Climb batch 15, listed for his review
  gained heading: ### Climb batch 19, listed for his review
  gained heading: ## Climb batch 39c's landing, 2026-12-09
  gained heading: ### Climb batch 39c, listed for his review
LOOK PLAN.md:77, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 34, 461. The line: - Q-walk, walk's work in the batch whose step gives walk the checker's static types, after the switch-over (P-12: walk runs the checker and uses the static coer
LOOK PLAN.md:86, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 34, 461. The line: - Walk: R-1268, R-1269, R-1270, R-1271 and R-1272 with R-762, and R-1289 and R-1291, walk's generic methods and overrides, as one walk rung (R-1271 with review-
LOOK PLAN.md:189, under "Work that can start now, with no decision": rows: every row it names is closed, R-641 since 229ff3c18: built, unless the line holds a step still owed. The line: - Climb batch 39c's gather.1, for `coordinator/tools/ledger.py`: `ledger.py close` refuses a unit-test class under `ProjectFortress/src` as its `--test`, "is no
plan-moves: pass; 0 finished lines left in PLAN; 3 PLAN lines to look at

```

## queue-check.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/queue-check.py --root /home/user/fortress-landing-39c --base e62bfbded`, exit 0.

```
queue-check: 626 items, 0 new (none); open 26, consequential 26, routine 0; pass

```

## lengths.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/lengths.py --root /home/user/fortress-landing-39c --base e62bfbded`, exit 0.

```
lengths: 49 entries changed
- F-12: 1313 to 1282 characters (-31), over 600
- F-26: 1627 to 1634 characters (+7), grew past 600
- F-27: 2547 to 2420 characters (-127), over 600
- F-37: 971 to 918 characters (-53), over 600
- F-69: 1172 to 1717 characters (+545), grew past 600
- F-73: 1563 to 2384 characters (+821), grew past 600
- F-89: 695 to 1650 characters (+955), grew past 600
- F-123: 1320 to 1334 characters (+14), grew past 600
- F-137: 1822 to 3473 characters (+1651), grew past 600
- F-227: 1626 to 1590 characters (-36), over 600
- F-232: 1640 to 2095 characters (+455), grew past 600
- F-250: 1257 to 2621 characters (+1364), grew past 600
- F-274: 1327 to 1319 characters (-8), over 600
- F-318: 2044 to 2450 characters (+406), grew past 600
- F-339: 1468 to 2420 characters (+952), grew past 600
- F-341: 2986 to 4322 characters (+1336), grew past 600
- F-342: 3203 to 3038 characters (-165), over 600
- F-347: 1866 to 2149 characters (+283), grew past 600
- F-349: 1941 to 1940 characters (-1), over 600
- F-354: 1321 to 2018 characters (+697), grew past 600
- F-358: 1718 to 1675 characters (-43), over 600
- F-368: 2425 to 3415 characters (+990), grew past 600
- F-374: 1700 to 1663 characters (-37), over 600
- F-380: 2045 to 3346 characters (+1301), grew past 600
- F-401: 1668 to 1600 characters (-68), over 600
- F-405: 2829 to 2847 characters (+18), grew past 600
- F-433: 2265 to 2930 characters (+665), grew past 600
- F-443: 2625 to 3029 characters (+404), grew past 600
- F-446: 2092 to 1860 characters (-232), over 600
- F-448: 1428 to 1911 characters (+483), grew past 600
- F-450: 2987 to 2967 characters (-20), over 600
- F-452: 1733 to 1713 characters (-20), over 600
- F-455: 2785 to 2881 characters (+96), grew past 600
- F-457: 1247 to gone characters (-1247)
- F-458: 2385 to 2381 characters (-4), over 600
- F-459: 2035 to gone characters (-2035)
- F-460: 1598 to 2147 characters (+549), grew past 600
- F-461: 676 to gone characters (-676)
- F-462: 373 to gone characters (-373)
- F-463: 598 to gone characters (-598)
- F-464: 323 to 926 characters (+603), over 600
- F-465: 1914 to gone characters (-1914)
- F-466: 2321 to 2525 characters (+204), grew past 600
- F-467: 1694 to 2249 characters (+555), grew past 600
- P-45: 2445 to 2242 characters (-203), over 600
- P-76: 872 to 788 characters (-84), over 600
- P-175: 1699 to 1699 characters (+0), over 600
- P-176: 1095 to 1164 characters (+69), grew past 600
- P-183: none to 745 characters (+745), over 600
lengths: 24 already over 600 grew: F-26 (+7), F-69 (+545), F-73 (+821), F-89 (+955), F-123 (+14), F-137 (+1651), F-232 (+455), F-250 (+1364), F-318 (+406), F-339 (+952), F-341 (+1336), F-347 (+283), F-354 (+697), F-368 (+990), F-380 (+1301), F-405 (+18), F-433 (+665), F-443 (+404), F-448 (+483), F-455 (+96), F-460 (+549), F-466 (+204), F-467 (+555), P-176 (+69)
lengths: FACTS.md, at e62bfbded and now: 517807 to 525467 characters (+7660); 361 to 355 entries (-6); openings 51822 to 50577 characters (-1245); 334 to 331 entries over 600 (-3)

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
sys.exit(1 if hit else 0) /home/user/fortress-landing-39c/explorations/compile-ladder/climb-batch-39c/record-landing/record.apply`, exit 1.

```
P-176: A numeral at a place denotes one value, the same on both paths and made once: the compiler folds the coercion instantiated for it (P-174), and walk runs that coercion at the place's first evaluation.
openings with a number: P-176

```

## git diff --stat e62bfbded

`git diff --stat e62bfbded -- explorations/`, exit 0.

```
 explorations/coordinator/FACTS-history.md     | 264 ++++++++++++++++++++++++++
 explorations/coordinator/FACTS.md             |  82 ++++----
 explorations/coordinator/PLAN-history.md      |  64 +++++++
 explorations/coordinator/PLAN.md              |  50 ++---
 explorations/coordinator/POSITIONS-history.md |  28 +++
 explorations/coordinator/POSITIONS.md         |   9 +-
 explorations/coordinator/review-queue.md      |  24 ++-
 explorations/fortress-gap-ledger-history.md   |   6 +
 explorations/fortress-gap-ledger.md           |   4 +-
 9 files changed, 440 insertions(+), 91 deletions(-)

```

