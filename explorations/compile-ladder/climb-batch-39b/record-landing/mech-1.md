<!-- The record-landing workflow's mechanical checks, round 1, in the worktree /home/user/fortress-landing-39b at b9bc77376: one line per check, then each command with its output, written by checks.sh. -->

# The mechanical checks, round 1

- reset: the six record files at b9bc77376
- cut-only.txt: 4 of the 4 entries that cut-only.txt names have a line in the apply file
- words-subset.py, the cut-only lines (P-30 P-87 P-76 P-173): pass
- words-subset.py, every POSITIONS line of record.apply: exit 1 (information)
- record.py apply record.apply: pass
- ledger-clarity/apply.py rows.rewrite: pass
- ledger.py add: no rows.add, no row added
- record.py check --base b9bc77376: pass
- ledger.py check: pass
- ledger.py landing-check c065187c3: pass
- check-index.sh: pass
- plan-moves.py: FAIL (exit 1)
- queue-check.py: pass
- lengths.py: pass
  - lengths.py: already over 600, and grew: F-73 (+341), F-92 (+102), F-137 (+1159), F-228 (+36), F-307 (+7), F-339 (+924), F-341 (+1075), F-368 (+683), F-380 (+1185), F-443 (+771), F-444 (+116), F-448 (+433), F-452 (+46), F-453 (+63), F-456 (+162), P-10 (+1), P-45 (+2), P-151 (+17)
  - lengths.py: FACTS.md, at b9bc77376 and now: 503248 to 505936 characters (+2688); 353 to 351 entries (-2); openings 50196 to 49742 characters (-454); 329 to 327 entries over 600 (-2)
- openings with a number, record.apply: exit 1 (information)
  - openings with a number: P-76
- git diff --stat b9bc77376: pass

A check fails: see its section below.

## words-subset.py, the cut-only lines (P-30 P-87 P-76 P-173)

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../record-clarity/words-subset.py /home/user/fortress-landing-39b/tmp/cut-only.2vXYHV --root /home/user/fortress-landing-39b`, exit 0.

```
words-subset: 4 entries, 0 add words

```

## words-subset.py, every POSITIONS line of record.apply

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../record-clarity/words-subset.py /home/user/fortress-landing-39b/tmp/positions.Fc9sCw --root /home/user/fortress-landing-39b`, exit 1.

```
P-10: adds two, minutes
P-27: adds the
P-45: adds three
P-151: adds holds, them, f-251, there
P-170: adds the
words-subset: 9 entries, 5 add words

```

## record.py apply record.apply

`python3 /home/user/fortress-landing-39b/explorations/coordinator/tools/record.py apply /home/user/fortress-landing-39b/explorations/compile-ladder/climb-batch-39b/record-landing/record.apply --by climb batch 39b landing workflow (Opus)`, exit 0.

```
F-457: merged into F-380
F-380: F-457 merged in, rewritten
F-368: rewritten
F-448: rewritten
F-458: rewritten
F-37: rewritten
F-73: rewritten
F-92: rewritten
F-251: rewritten
F-307: rewritten
F-342: rewritten
F-376: rewritten
F-393: rewritten
F-426: rewritten
F-443: rewritten
F-444: rewritten
F-450: rewritten
F-452: rewritten
F-129: rewritten
F-459: merged into F-137
F-137: F-459 merged in, rewritten
F-228: rewritten
F-270: rewritten
F-339: rewritten
F-341: rewritten
F-373: rewritten
F-451: rewritten
F-453: rewritten
F-456: rewritten
F-181: rewritten
P-10: rewritten
P-27: rewritten
P-30: rewritten
P-45: rewritten
P-151: rewritten
P-170: rewritten
P-76: rewritten
P-173: rewritten
P-87: rewritten

```

## ledger-clarity/apply.py rows.rewrite

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../ledger-clarity/apply.py /home/user/fortress-landing-39b/tmp/rows.8Tz2ix --root /home/user/fortress-landing-39b`, exit 0.

```
row 996: rewritten (1069 characters); its earlier line is in fortress-gap-ledger-history.md
row 1280: rewritten (1184 characters); its earlier line is in fortress-gap-ledger-history.md
row 25: rewritten (1041 characters); its earlier line is in fortress-gap-ledger-history.md
row 705: rewritten (1109 characters); its earlier line is in fortress-gap-ledger-history.md
row 1370: rewritten (1075 characters); its earlier line is in fortress-gap-ledger-history.md
row 1379: rewritten (1078 characters); its earlier line is in fortress-gap-ledger-history.md
row 1274: rewritten (1047 characters); its earlier line is in fortress-gap-ledger-history.md
row 1377: rewritten (1057 characters); its earlier line is in fortress-gap-ledger-history.md
row 1317: rewritten (994 characters); its earlier line is in fortress-gap-ledger-history.md
row 1374: rewritten (1033 characters); its earlier line is in fortress-gap-ledger-history.md
row 1376: rewritten (1015 characters); its earlier line is in fortress-gap-ledger-history.md
row 1378: rewritten (1018 characters); its earlier line is in fortress-gap-ledger-history.md
row 1380: rewritten (983 characters); its earlier line is in fortress-gap-ledger-history.md
row 1245: rewritten (978 characters); its earlier line is in fortress-gap-ledger-history.md
row 1329: rewritten (885 characters); its earlier line is in fortress-gap-ledger-history.md
apply.py: 15 changes

```

## record.py check --base b9bc77376

`python3 /home/user/fortress-landing-39b/explorations/coordinator/tools/record.py check --base b9bc77376`, exit 0.

```
reported, not failing:
  FACTS.md: size: 327 entries over 600 characters: F-7 1123, F-9 654, F-11 1680, F-12 1200, F-18 1596, F-19 923, F-20 1630, F-21 980, F-22 1146, F-23 879, F-24 1026, F-25 966, F-26 1627, F-27 2420, F-28 619, F-29 1899, F-269 1158, F-291 1258, F-301 1192, F-302 1288, F-348 1698, F-350 3062, F-351 2450, F-355 1537, F-356 1412, F-357 878, F-358 1605, F-395 1301, F-418 804, F-449 1600, F-32 2233, F-34 1948, F-35 1360, F-36 971, F-37 902, F-39 1324, F-41 944, F-42 945, F-43 1188, F-44 1762, F-45 1588, F-46 1870, F-47 1710, F-48 620, F-49 990, F-50 1012, F-52 844, F-53 1906, F-57 809, F-58 2618, F-59 1519, F-60 927, F-61 863, F-62 1855, F-63 1615, F-64 777, F-65 1428, F-67 1612, F-69 908, F-70 630, F-71 2554, F-72 821, F-73 1904, F-75 3100, F-76 1456, F-77 730, F-78 1778, F-79 1223, F-80 1173, F-81 867, F-82 631, F-83 1568, F-84 1199, F-85 1668, F-86 772, F-87 1692, F-88 1665, F-89 695, F-90 1038, F-91 757, F-92 1872, F-93 1021, F-221 1001, F-225 2728, F-226 1208, F-227 1593, F-231 873, F-232 1358, F-235 1132, F-236 775, F-237 1915, F-240 710, F-242 1741, F-250 1257, F-251 1871, F-255 3491, F-256 2273, F-265 954, F-266 746, F-267 846, F-268 2410, F-276 859, F-277 2857, F-278 1506, F-281 810, F-282 4318, F-285 1193, F-286 2406, F-287 813, F-290 1395, F-293 959, F-294 1231, F-296 1620, F-297 1190, F-298 2630, F-299 1849, F-303 1027, F-306 1073, F-307 1426, F-308 1337, F-309 981, F-310 756, F-311 866, F-312 1720, F-313 1354, F-314 1247, F-320 1434, F-321 1627, F-322 911, F-323 1298, F-325 2588, F-327 1289, F-328 858, F-332 2724, F-333 1707, F-334 993, F-335 1514, F-336 1638, F-337 1143, F-338 711, F-342 3060, F-344 910, F-364 2084, F-365 3437, F-370 2061, F-376 2290, F-381 1273, F-390 2065, F-391 1377, F-392 707, F-393 718, F-394 1683, F-396 2196, F-408 4942, F-409 1210, F-410 1315, F-426 970, F-427 814, F-428 1225, F-429 3743, F-431 828, F-436 1384, F-438 1020, F-442 1363, F-443 2694, F-444 3560, F-445 1340, F-448 1861, F-450 2938, F-452 1672, F-455 1922, F-458 2185, F-97 917, F-98 672, F-99 771, F-100 2040, F-102 851, F-103 749, F-104 844, F-106 1559, F-107 821, F-108 686, F-109 748, F-111 1903, F-113 791, F-114 630, F-203 1374, F-234 1247, F-283 963, F-295 1052, F-354 960, F-383 1530, F-404 1232, F-117 1110, F-118 1137, F-119 1741, F-122 969, F-123 1151, F-124 1119, F-125 663, F-128 1889, F-129 2516, F-130 676, F-131 1220, F-132 1237, F-133 1934, F-134 869, F-135 693, F-136 1864, F-137 2981, F-138 615, F-140 1404, F-141 2716, F-142 1154, F-143 1196, F-144 1226, F-145 1174, F-146 1294, F-147 1970, F-228 2513, F-230 1004, F-239 1304, F-249 1070, F-252 4717, F-253 1632, F-257 2214, F-258 2471, F-259 1218, F-262 1320, F-263 1717, F-270 1644, F-274 1388, F-275 1810, F-280 994, F-305 1392, F-316 832, F-318 1842, F-324 1538, F-326 1229, F-329 948, F-331 1325, F-339 2392, F-340 1501, F-341 4061, F-343 1521, F-347 1572, F-349 2068, F-362 1125, F-363 3110, F-366 3075, F-367 2136, F-369 3273, F-372 2170, F-373 2288, F-374 1587, F-375 2241, F-377 3440, F-378 1699, F-380 3230, F-382 1163, F-384 767, F-385 1349, F-386 1498, F-388 1941, F-389 1300, F-397 1210, F-399 1315, F-400 1053, F-401 1583, F-402 784, F-403 1568, F-405 2829, F-406 1870, F-407 1463, F-411 1471, F-416 1234, F-417 3124, F-419 684, F-420 895, F-432 1043, F-433 2246, F-435 2043, F-437 1670, F-440 681, F-446 1950, F-447 1601, F-451 1883, F-453 1483, F-456 2141, F-151 1612, F-152 943, F-154 954, F-155 1049, F-157 1148, F-158 622, F-229 2869, F-264 2165, F-279 871, F-317 753, F-368 3108, F-379 1267, F-421 1173, F-163 770, F-165 892, F-166 636, F-167 1122, F-168 990, F-169 1178, F-170 686, F-171 2311, F-172 1241, F-173 1961, F-174 2835, F-176 1248, F-223 1624, F-271 871, F-272 1162, F-273 1273, F-319 1243, F-345 2246, F-371 1353, F-180 1936, F-181 1282, F-182 1047, F-183 1043, F-184 902, F-185 879
  FACTS-history.md:9618: from: F-366: :1117 is no file from the repository root or from explorations/
  FACTS-history.md:14737: from: F-408: explorations/compile-ladder/rung-checker-ties-imports/record.md is no file from the repository root or from explorations/
  FACTS-history.md:14743: from: F-429: explorations/compile-ladder/rung-checker-ties-imports/record.md is no file from the repository root or from explorations/
  POSITIONS.md: size: 93 entries over 600 characters: P-7 844, P-9 1279, P-10 631, P-11 709, P-12 780, P-19 758, P-25 1303, P-26 1344, P-27 828, P-28 828, P-29 694, P-30 781, P-32 805, P-33 1860, P-175 1699, P-180 986, P-37 1383, P-38 696, P-39 1402, P-40 2026, P-41 823, P-43 662, P-44 1380, P-45 2445, P-46 2355, P-47 933, P-48 1449, P-49 982, P-50 772, P-51 1019, P-54 829, P-55 1001, P-56 1114, P-57 923, P-58 1674, P-59 774, P-60 1797, P-62 736, P-146 1116, P-147 1268, P-148 888, P-149 1049, P-151 1598, P-152 1408, P-154 1177, P-155 1145, P-156 1691, P-157 1185, P-158 750, P-160 1256, P-162 2024, P-163 1670, P-164 2183, P-167 1659, P-169 2559, P-170 1070, P-181 949, P-182 1785, P-69 1120, P-71 694, P-72 665, P-73 1053, P-74 883, P-75 658, P-76 788, P-78 1270, P-79 855, P-80 987, P-153 1067, P-159 1276, P-161 1771, P-165 2258, P-166 1049, P-168 1694, P-171 1839, P-172 2060, P-173 3902, P-174 2802, P-176 1095, P-178 1540, P-84 1201, P-85 884, P-87 1014, P-88 1032, P-91 713, P-95 683, P-96 987, P-97 1144, P-179 777, P-102 704, P-103 947, P-125 602, P-177 689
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
  FACTS.md:259: section: F-262: "Numerals" names more than one heading of Specification/basic/lexical-structure.tex: Specification/basic/lexical-structure.tex:1062-1162, Specification/basic/lexical-structure.tex:1475-1501  (2 sections)
record.py check: FACTS.md 351 entries, POSITIONS.md 108 entries; 0 failures; reported: from 36, section 1, size 2

```

## ledger.py check

`python3 /home/user/fortress-landing-39b/explorations/coordinator/tools/ledger.py check --summary`, exit 0.

```
ledger.py check: fortress-gap-ledger.md, 1379 rows, 0 fail the template

```

## ledger.py landing-check c065187c3

`python3 /home/user/fortress-landing-39b/explorations/coordinator/tools/ledger.py landing-check c065187c3`, exit 0.

```
ledger.py landing-check: c065187c3..HEAD: no finding

```

## check-index.sh

`bash explorations/coordinator/check-index.sh`, exit 0.

```
INDEX.md check — b9bc773766
notes in scope: 688   index entries: 783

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

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/plan-moves.py --root /home/user/fortress-landing-39b --base b9bc77376 --since c065187c3`, exit 1.

```
plan-moves: 22 lines taken out of PLAN.md; PLAN-history.md gained 33 lines, under 5 headings
  gained heading: ### Where we stand
  gained heading: ### Off the path, parked
  gained heading: ### Phase 5. microGPT compiles
  gained heading: ### Phase 4. The switch-over
  gained heading: ## Climb batch 39b's landing, 2026-12-09
FAIL not in PLAN-history.md word for word: PLAN.md:100 at b9bc77376: - The library: R-1273 with R-1159's open-range half and R-1283, a list's subscripts, as one library rung, with R-1283's `XXX` test owed (review-routed.2 of `rev
plan-moves: 1 failures; 0 finished lines left in PLAN; 0 PLAN lines to look at

```

## queue-check.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/queue-check.py --root /home/user/fortress-landing-39b --base b9bc77376`, exit 0.

```
queue-check: 626 items, 2 new (649, 650); open 25, consequential 25, routine 0; pass

```

## lengths.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/lengths.py --root /home/user/fortress-landing-39b --base b9bc77376`, exit 0.

```
lengths: 39 entries changed
- F-37: 971 to 902 characters (-69), over 600
- F-73: 1563 to 1904 characters (+341), grew past 600
- F-92: 1770 to 1872 characters (+102), grew past 600
- F-129: 2644 to 2516 characters (-128), over 600
- F-137: 1822 to 2981 characters (+1159), grew past 600
- F-181: 1442 to 1282 characters (-160), over 600
- F-228: 2477 to 2513 characters (+36), grew past 600
- F-251: 1877 to 1871 characters (-6), over 600
- F-270: 1857 to 1644 characters (-213), over 600
- F-307: 1419 to 1426 characters (+7), grew past 600
- F-339: 1468 to 2392 characters (+924), grew past 600
- F-341: 2986 to 4061 characters (+1075), grew past 600
- F-342: 3203 to 3060 characters (-143), over 600
- F-368: 2425 to 3108 characters (+683), grew past 600
- F-373: 2321 to 2288 characters (-33), over 600
- F-376: 2293 to 2290 characters (-3), over 600
- F-380: 2045 to 3230 characters (+1185), grew past 600
- F-393: 720 to 718 characters (-2), over 600
- F-426: 975 to 970 characters (-5), over 600
- F-443: 1923 to 2694 characters (+771), grew past 600
- F-444: 3444 to 3560 characters (+116), grew past 600
- F-448: 1428 to 1861 characters (+433), grew past 600
- F-450: 2996 to 2938 characters (-58), over 600
- F-451: 1933 to 1883 characters (-50), over 600
- F-452: 1626 to 1672 characters (+46), grew past 600
- F-453: 1420 to 1483 characters (+63), grew past 600
- F-456: 1979 to 2141 characters (+162), grew past 600
- F-457: 1247 to gone characters (-1247)
- F-458: 2446 to 2185 characters (-261), over 600
- F-459: 2035 to gone characters (-2035)
- P-10: 630 to 631 characters (+1), grew past 600
- P-27: 829 to 828 characters (-1), over 600
- P-30: 953 to 781 characters (-172), over 600
- P-45: 2443 to 2445 characters (+2), grew past 600
- P-76: 872 to 788 characters (-84), over 600
- P-87: 1029 to 1014 characters (-15), over 600
- P-151: 1581 to 1598 characters (+17), grew past 600
- P-170: 1071 to 1070 characters (-1), over 600
- P-173: 3937 to 3902 characters (-35), over 600
lengths: 18 already over 600 grew: F-73 (+341), F-92 (+102), F-137 (+1159), F-228 (+36), F-307 (+7), F-339 (+924), F-341 (+1075), F-368 (+683), F-380 (+1185), F-443 (+771), F-444 (+116), F-448 (+433), F-452 (+46), F-453 (+63), F-456 (+162), P-10 (+1), P-45 (+2), P-151 (+17)
lengths: FACTS.md, at b9bc77376 and now: 503248 to 505936 characters (+2688); 353 to 351 entries (-2); openings 50196 to 49742 characters (-454); 329 to 327 entries over 600 (-2)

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
sys.exit(1 if hit else 0) /home/user/fortress-landing-39b/explorations/compile-ladder/climb-batch-39b/record-landing/record.apply`, exit 1.

```
P-76: An integer numeral has the Working Draft's type `NaturalNumeral` (P-174), which each of the eight number types converts from: exactly into the five integer types and `QQ`, and with one rounding into `RR64` and `RR32`.
openings with a number: P-76

```

## git diff --stat b9bc77376

`git diff --stat b9bc77376 -- explorations/`, exit 0.

```
 explorations/coordinator/FACTS-history.md     | 180 ++++++++++++++++++++++++++
 explorations/coordinator/FACTS.md             |  58 ++++-----
 explorations/coordinator/PLAN-history.md      |  45 +++++++
 explorations/coordinator/PLAN.md              |  37 +++---
 explorations/coordinator/POSITIONS-history.md |  54 ++++++++
 explorations/coordinator/POSITIONS.md         |  18 +--
 explorations/coordinator/review-queue.md      |  22 +++-
 explorations/fortress-gap-ledger-history.md   |  90 +++++++++++++
 explorations/fortress-gap-ledger.md           |  30 ++---
 9 files changed, 453 insertions(+), 81 deletions(-)

```

