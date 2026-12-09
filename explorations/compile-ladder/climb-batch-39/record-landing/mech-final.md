<!-- The record-landing workflow's mechanical checks, round final, in the worktree /home/user/fortress-landing-39 at 7e6b5c1ac: one line per check, then each command with its output, written by checks.sh. -->

# The mechanical checks, round final

- reset: the six record files at 7e6b5c1ac
- words-subset.py: no cut-only.txt, nothing to check
- words-subset.py, every POSITIONS line of final.apply: exit 1 (information)
- record.py apply final.apply: pass
- ledger-clarity/apply.py: no final.rewrite, no row changed
- ledger.py add: no rows.add, no row added
- record.py check --base 7e6b5c1ac: pass
- ledger.py check: pass
- ledger.py landing-check d503b733f: pass
- check-index.sh: pass
- plan-moves.py: pass
- queue-check.py: pass
- lengths.py: pass
  - lengths.py: already over 600, and grew: F-26 (+175), F-75 (+33), F-119 (+190), F-264 (+252), F-277 (+1005), F-282 (+114), F-317 (+115), F-349 (+990), F-365 (+54), F-370 (+9), F-376 (+750), F-433 (+186), F-449 (+93), F-450 (+95), F-451 (+136), F-452 (+27), P-45 (+194)
  - lengths.py: FACTS.md, at 7e6b5c1ac and now: 491055 to 493194 characters (+2139); 350 to 349 entries (-1); openings 49232 to 49192 characters (-40); 325 to 324 entries over 600 (-1)
- openings with a number, final.apply: pass
  - openings with a number: none
- git diff --stat 7e6b5c1ac: pass

Every check passes.

## words-subset.py, every POSITIONS line of final.apply

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../record-clarity/words-subset.py /home/user/fortress-landing-39/tmp/positions.aygVxI --root /home/user/fortress-landing-39`, exit 1.

```
P-45: adds declarations, their x2, the, that, types, not, only, walk, among, parameter, at, declared, compares, call, with, apply, coercion, instances, `compile-ladder, plan-39, probes, c5-max, report, md`, 8, defects
words-subset: 1 entries, 1 add words

```

## record.py apply final.apply

`python3 /home/user/fortress-landing-39/explorations/coordinator/tools/record.py apply /home/user/fortress-landing-39/explorations/compile-ladder/climb-batch-39/record-landing/final.apply --by climb batch 39 landing workflow (Opus)`, exit 0.

```
F-449: rewritten
F-75: rewritten
F-454: merged into F-277
F-277: F-454 merged in, rewritten
F-282: rewritten
F-365: rewritten
F-370: rewritten
F-376: rewritten
F-436: rewritten
F-443: rewritten
F-450: rewritten
F-452: rewritten
F-455: rewritten
F-119: rewritten
F-136: rewritten
F-349: rewritten
F-378: rewritten
F-433: rewritten
F-451: rewritten
F-453: rewritten
F-151: rewritten
F-264: rewritten
F-317: rewritten
F-273: rewritten
P-45: rewritten
F-26: rewritten

```

## record.py check --base 7e6b5c1ac

`python3 /home/user/fortress-landing-39/explorations/coordinator/tools/record.py check --base 7e6b5c1ac`, exit 0.

```
reported, not failing:
  FACTS.md: size: 324 entries over 600 characters: F-7 1123, F-9 654, F-11 1680, F-12 1200, F-18 1596, F-19 923, F-20 1630, F-21 980, F-22 1146, F-23 879, F-24 1026, F-25 966, F-26 1627, F-27 2420, F-28 619, F-29 1899, F-269 1158, F-291 1258, F-301 1192, F-302 1288, F-348 1698, F-350 3062, F-351 2450, F-355 1537, F-356 1412, F-357 878, F-358 1605, F-395 1301, F-418 804, F-449 1600, F-32 2233, F-34 1948, F-35 1360, F-36 971, F-37 911, F-39 1324, F-41 944, F-42 945, F-43 1188, F-44 1762, F-45 1588, F-46 1870, F-47 1710, F-48 620, F-49 990, F-50 1012, F-52 844, F-53 1904, F-57 809, F-58 2618, F-59 1519, F-60 927, F-61 863, F-62 1855, F-63 1615, F-64 777, F-65 1428, F-67 1612, F-69 908, F-70 630, F-71 2554, F-72 821, F-73 1563, F-75 3100, F-76 1456, F-77 730, F-78 1778, F-79 1223, F-80 1173, F-81 867, F-82 631, F-83 1568, F-84 1199, F-85 1668, F-86 772, F-87 1692, F-88 1665, F-89 695, F-90 1038, F-91 757, F-92 1612, F-93 1021, F-221 1001, F-225 2728, F-226 1208, F-227 1593, F-231 873, F-232 1358, F-235 1132, F-236 775, F-237 1915, F-240 708, F-242 1741, F-250 1257, F-251 1713, F-255 3491, F-256 2273, F-265 954, F-266 746, F-267 846, F-268 2410, F-276 859, F-277 2857, F-278 1506, F-281 810, F-282 4318, F-285 1193, F-286 2406, F-287 813, F-290 1395, F-293 959, F-294 1231, F-296 1620, F-297 1190, F-298 2630, F-299 1849, F-303 1027, F-306 1073, F-307 927, F-308 1337, F-309 981, F-310 756, F-311 866, F-312 1720, F-313 1354, F-314 1247, F-320 1434, F-321 1627, F-322 911, F-323 1298, F-325 2588, F-327 1289, F-328 858, F-332 2724, F-333 1707, F-334 993, F-335 1514, F-336 1638, F-337 1143, F-338 711, F-342 3014, F-344 910, F-364 2084, F-365 3437, F-370 2061, F-376 2408, F-381 1273, F-390 2065, F-391 1377, F-392 707, F-393 632, F-394 1683, F-396 2196, F-408 4942, F-409 1210, F-410 1315, F-427 814, F-428 1225, F-429 3743, F-431 828, F-436 1384, F-438 1020, F-442 1363, F-443 2130, F-444 3484, F-445 1340, F-448 1322, F-450 2981, F-452 1626, F-455 1776, F-97 917, F-98 672, F-99 771, F-100 2040, F-102 851, F-103 749, F-104 844, F-106 1559, F-107 821, F-108 686, F-109 748, F-111 1903, F-113 791, F-114 630, F-203 1374, F-234 1247, F-283 963, F-295 1052, F-354 960, F-383 1530, F-404 1232, F-117 1110, F-118 1137, F-119 1741, F-122 969, F-123 1151, F-124 1119, F-125 663, F-128 1889, F-129 2454, F-130 676, F-131 1220, F-132 1237, F-133 1934, F-134 869, F-135 693, F-136 1864, F-137 1755, F-138 615, F-140 1404, F-141 2716, F-142 1154, F-143 1196, F-144 1226, F-145 1174, F-146 1294, F-147 1970, F-228 2484, F-230 1004, F-239 1304, F-249 1070, F-252 4717, F-253 1632, F-257 2214, F-258 2471, F-259 1218, F-262 1320, F-263 1717, F-270 1607, F-274 1388, F-275 1810, F-280 994, F-305 1392, F-316 832, F-318 1842, F-324 1538, F-326 1229, F-329 948, F-331 1325, F-339 1468, F-340 1501, F-341 2986, F-343 1521, F-347 1572, F-349 2068, F-362 1125, F-363 3110, F-366 3075, F-367 2136, F-369 3273, F-372 2170, F-373 2310, F-374 1587, F-375 2241, F-377 3426, F-378 1402, F-380 2045, F-382 1163, F-384 767, F-385 1349, F-386 1498, F-388 1941, F-389 1300, F-397 1210, F-399 1315, F-400 1053, F-401 1583, F-402 784, F-403 1568, F-405 2829, F-406 1870, F-407 1463, F-411 1471, F-416 1234, F-417 3124, F-419 684, F-420 895, F-432 1043, F-433 2246, F-435 2043, F-437 1670, F-440 681, F-446 1950, F-447 1601, F-451 2096, F-453 1420, F-151 1612, F-152 943, F-154 954, F-155 1049, F-157 1148, F-158 622, F-229 2869, F-264 2165, F-279 871, F-317 753, F-368 2298, F-379 1267, F-421 1173, F-163 770, F-165 892, F-166 636, F-167 1122, F-168 990, F-169 1178, F-170 686, F-171 2311, F-172 1241, F-173 1961, F-174 2835, F-176 1248, F-223 1624, F-271 871, F-272 1162, F-273 1273, F-319 1243, F-345 2246, F-371 1353, F-180 1936, F-181 1414, F-182 1047, F-183 1043, F-184 902, F-185 879
  FACTS-history.md:9618: from: F-366: :1117 is no file from the repository root or from explorations/
  FACTS-history.md:14737: from: F-408: explorations/compile-ladder/rung-checker-ties-imports/record.md is no file from the repository root or from explorations/
  FACTS-history.md:14743: from: F-429: explorations/compile-ladder/rung-checker-ties-imports/record.md is no file from the repository root or from explorations/
  POSITIONS.md: size: 93 entries over 600 characters: P-7 844, P-9 1279, P-10 630, P-11 709, P-12 780, P-19 758, P-25 1303, P-26 1344, P-27 829, P-28 828, P-29 670, P-30 747, P-32 805, P-33 1860, P-175 1699, P-180 986, P-37 1383, P-38 696, P-39 1402, P-40 2026, P-41 823, P-43 662, P-44 1380, P-45 2443, P-46 2355, P-47 933, P-48 1449, P-49 982, P-50 772, P-51 1019, P-54 829, P-55 1001, P-56 1114, P-57 923, P-58 1674, P-59 774, P-60 1797, P-62 736, P-146 1116, P-147 1268, P-148 888, P-149 1049, P-151 1581, P-152 1408, P-154 1177, P-155 1145, P-156 1691, P-157 1185, P-158 750, P-160 1256, P-162 2024, P-163 1670, P-164 2183, P-167 1659, P-169 2559, P-170 1071, P-181 949, P-182 1785, P-69 1120, P-71 694, P-72 665, P-73 1053, P-74 883, P-75 658, P-76 872, P-78 1270, P-79 855, P-80 987, P-153 1067, P-159 1276, P-161 1771, P-165 2258, P-166 1049, P-168 1694, P-171 1839, P-172 2060, P-173 3937, P-174 2802, P-176 1095, P-178 1540, P-84 1201, P-85 884, P-87 968, P-88 1032, P-91 713, P-95 683, P-96 987, P-97 1144, P-179 777, P-102 704, P-103 947, P-125 602, P-177 689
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
  FACTS.md:258: section: F-262: "Numerals" names more than one heading of Specification/basic/lexical-structure.tex: Specification/basic/lexical-structure.tex:1062-1162, Specification/basic/lexical-structure.tex:1475-1501  (2 sections)
record.py check: FACTS.md 349 entries, POSITIONS.md 108 entries; 0 failures; reported: from 36, section 1, size 2

```

## ledger.py check

`python3 /home/user/fortress-landing-39/explorations/coordinator/tools/ledger.py check --summary`, exit 0.

```
ledger.py check: fortress-gap-ledger.md, 1357 rows, 0 fail the template

```

## ledger.py landing-check d503b733f

`python3 /home/user/fortress-landing-39/explorations/coordinator/tools/ledger.py landing-check d503b733f`, exit 0.

```
ledger.py landing-check: d503b733f..HEAD: no finding

```

## check-index.sh

`bash explorations/coordinator/check-index.sh`, exit 0.

```
INDEX.md check — 7e6b5c1ac5
notes in scope: 687   index entries: 782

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

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/plan-moves.py --root /home/user/fortress-landing-39 --base 7e6b5c1ac --since d503b733f`, exit 0.

```
plan-moves: 19 lines taken out of PLAN.md; PLAN-history.md gained 31 lines, under 6 headings
  gained heading: ### Where we stand
  gained heading: ### Work that can start now, with no decision
  gained heading: ### Phase 5. microGPT compiles
  gained heading: ### Phase 4. The switch-over
  gained heading: ## Climb batch 39's landing, 2026-12-09
  gained heading: ### Climb batch 39, listed for his review
plan-moves: pass; 0 finished lines left in PLAN; 0 PLAN lines to look at

```

## queue-check.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/queue-check.py --root /home/user/fortress-landing-39 --base 7e6b5c1ac`, exit 0.

```
queue-check: 624 items, 0 new (none); open 24, consequential 24, routine 0; pass

```

## lengths.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/lengths.py --root /home/user/fortress-landing-39 --base 7e6b5c1ac`, exit 0.

```
lengths: 26 entries changed
- F-26: 1452 to 1627 characters (+175), grew past 600
- F-75: 3067 to 3100 characters (+33), grew past 600
- F-119: 1551 to 1741 characters (+190), grew past 600
- F-136: 1912 to 1864 characters (-48), over 600
- F-151: 1664 to 1612 characters (-52), over 600
- F-264: 1913 to 2165 characters (+252), grew past 600
- F-273: 1284 to 1273 characters (-11), over 600
- F-277: 1852 to 2857 characters (+1005), grew past 600
- F-282: 4204 to 4318 characters (+114), grew past 600
- F-317: 638 to 753 characters (+115), grew past 600
- F-349: 1078 to 2068 characters (+990), grew past 600
- F-365: 3383 to 3437 characters (+54), grew past 600
- F-370: 2052 to 2061 characters (+9), grew past 600
- F-376: 1658 to 2408 characters (+750), grew past 600
- F-378: 1409 to 1402 characters (-7), over 600
- F-433: 2060 to 2246 characters (+186), grew past 600
- F-436: 1529 to 1384 characters (-145), over 600
- F-443: 2635 to 2130 characters (-505), over 600
- F-449: 1507 to 1600 characters (+93), grew past 600
- F-450: 2886 to 2981 characters (+95), grew past 600
- F-451: 1960 to 2096 characters (+136), grew past 600
- F-452: 1599 to 1626 characters (+27), grew past 600
- F-453: 1490 to 1420 characters (-70), over 600
- F-454: 1193 to gone characters (-1193)
- F-455: 1829 to 1776 characters (-53), over 600
- P-45: 2249 to 2443 characters (+194), grew past 600
lengths: 17 already over 600 grew: F-26 (+175), F-75 (+33), F-119 (+190), F-264 (+252), F-277 (+1005), F-282 (+114), F-317 (+115), F-349 (+990), F-365 (+54), F-370 (+9), F-376 (+750), F-433 (+186), F-449 (+93), F-450 (+95), F-451 (+136), F-452 (+27), P-45 (+194)
lengths: FACTS.md, at 7e6b5c1ac and now: 491055 to 493194 characters (+2139); 350 to 349 entries (-1); openings 49232 to 49192 characters (-40); 325 to 324 entries over 600 (-1)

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
sys.exit(1 if hit else 0) /home/user/fortress-landing-39/explorations/compile-ladder/climb-batch-39/record-landing/final.apply`, exit 0.

```
openings with a number: none

```

## git diff --stat 7e6b5c1ac

`git diff --stat 7e6b5c1ac -- explorations/`, exit 0.

```
 explorations/coordinator/CLIMB-BATCH-39.md    |   4 +-
 explorations/coordinator/FACTS-history.md     | 150 ++++++++++++++++++++++++++
 explorations/coordinator/FACTS.md             |  49 +++++----
 explorations/coordinator/INDEX.md             |   1 +
 explorations/coordinator/PLAN-history.md      |  45 ++++++++
 explorations/coordinator/PLAN.md              |  37 +++----
 explorations/coordinator/POSITIONS-history.md |   6 ++
 explorations/coordinator/POSITIONS.md         |   2 +-
 explorations/coordinator/review-queue.md      |  19 ++--
 9 files changed, 251 insertions(+), 62 deletions(-)

```

