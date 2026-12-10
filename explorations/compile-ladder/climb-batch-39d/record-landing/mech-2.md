<!-- The record-landing workflow's mechanical checks, round 2, in the worktree /home/user/fortress-landing-39d at 2e30118be: one line per check, then each command with its output, written by checks.sh. -->

# The mechanical checks, round 2

- reset: the six record files at 2e30118be
- words-subset.py: no cut-only.txt, nothing to check
- record.py apply record.apply: pass
- ledger-clarity/apply.py rows.rewrite: pass
- ledger.py add: no rows.add, no row added
- record.py check --base 2e30118be: pass
- ledger.py check: pass
- ledger.py landing-check 4fda056c1: pass
- check-index.sh: pass
- plan-moves.py: pass
  - plan-moves.py lists 2 PLAN lines to look at (its LOOK lines below)
- queue-check.py: pass
- lengths.py: pass
  - lengths.py: already over 600, and grew: F-140 (+332), F-227 (+142), F-240 (+243), F-255 (+276), F-273 (+27), F-294 (+1321), F-325 (+614), F-342 (+262), F-350 (+21), F-368 (+220), F-372 (+17), F-373 (+315), F-382 (+454), F-417 (+80), F-469 (+155)
  - lengths.py: FACTS.md, at 2e30118be and now: 535885 to 538393 characters (+2508); 359 to 359 entries (+0); openings 51432 to 51018 characters (-414); 335 to 335 entries over 600 (+0)
- openings with a number, record.apply: pass
  - openings with a number: none
- git diff --stat 2e30118be: pass

Every check passes.

## record.py apply record.apply

`python3 /home/user/fortress-landing-39d/explorations/coordinator/tools/record.py apply /home/user/fortress-landing-39d/explorations/compile-ladder/climb-batch-39d/record-landing/record.apply --by climb batch 39d landing workflow (Opus)`, exit 0.

```
F-240: rewritten
F-227: rewritten
F-232: rewritten
F-239: rewritten
F-255: rewritten
F-266: rewritten
F-273: rewritten
F-471: merged into F-294
F-294: F-471 merged in, rewritten
F-315: rewritten
F-350: rewritten
F-354: rewritten
F-368: rewritten
F-372: rewritten
F-373: rewritten
F-382: rewritten
F-388: rewritten
F-395: rewritten
F-417: rewritten
F-468: rewritten
F-469: rewritten
F-470: rewritten
F-325: rewritten
F-140: rewritten
F-342: rewritten
F-472: added

```

## ledger-clarity/apply.py rows.rewrite

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/../ledger-clarity/apply.py /home/user/fortress-landing-39d/tmp/rows.2TC0Yp --root /home/user/fortress-landing-39d`, exit 0.

```
row 996: rewritten (1036 characters); its earlier line is in fortress-gap-ledger-history.md
row 1064: rewritten (956 characters); its earlier line is in fortress-gap-ledger-history.md
row 1067: rewritten (987 characters); its earlier line is in fortress-gap-ledger-history.md
apply.py: 3 changes

```

## record.py check --base 2e30118be

`python3 /home/user/fortress-landing-39d/explorations/coordinator/tools/record.py check --base 2e30118be`, exit 0.

```
reported, not failing:
  FACTS.md: size: 335 entries over 600 characters: F-7 1123, F-9 654, F-11 1680, F-12 1282, F-18 1596, F-19 923, F-20 1630, F-21 980, F-22 1146, F-23 879, F-24 1026, F-25 966, F-26 1634, F-27 2420, F-28 619, F-29 1899, F-269 1158, F-291 1258, F-301 1192, F-302 1288, F-348 1698, F-350 3724, F-351 2450, F-355 1537, F-356 1412, F-357 878, F-358 1675, F-395 1265, F-418 804, F-449 1600, F-460 2306, F-466 2701, F-467 2259, F-32 2233, F-34 1948, F-35 1360, F-36 971, F-37 918, F-39 1324, F-41 944, F-42 945, F-43 1188, F-44 1762, F-45 1588, F-46 1870, F-47 1710, F-48 620, F-49 990, F-50 1012, F-52 844, F-53 1906, F-57 809, F-58 2618, F-59 1519, F-60 927, F-61 863, F-62 1855, F-63 1615, F-64 777, F-65 1428, F-67 1612, F-69 1750, F-70 630, F-71 2554, F-72 821, F-73 2280, F-75 3100, F-76 1456, F-77 730, F-78 1778, F-79 1223, F-80 1173, F-81 867, F-82 631, F-83 1568, F-84 1199, F-85 1668, F-86 772, F-87 1692, F-88 1665, F-89 1805, F-90 1038, F-91 757, F-92 1878, F-93 1021, F-221 1001, F-225 2728, F-226 1208, F-227 1880, F-231 873, F-232 1639, F-235 1132, F-236 775, F-237 1915, F-240 977, F-242 1741, F-250 2654, F-251 1871, F-255 3861, F-256 2273, F-265 954, F-266 884, F-267 846, F-268 2410, F-276 859, F-277 3132, F-278 1506, F-281 810, F-282 4318, F-285 1193, F-286 2406, F-287 813, F-290 1395, F-293 959, F-294 2784, F-296 1620, F-297 1190, F-298 2630, F-299 1849, F-303 1027, F-306 1073, F-307 1497, F-308 1337, F-309 981, F-310 756, F-311 866, F-312 1720, F-313 1354, F-314 1247, F-320 1434, F-321 1627, F-322 911, F-323 1298, F-325 3202, F-327 1289, F-328 903, F-332 2724, F-333 1707, F-334 993, F-335 1514, F-336 1638, F-337 1143, F-338 711, F-342 3300, F-344 1307, F-364 2084, F-365 3437, F-370 2158, F-376 2362, F-381 1273, F-390 2065, F-391 1377, F-392 707, F-393 718, F-394 1683, F-396 2196, F-408 4942, F-409 1210, F-410 1315, F-426 970, F-427 814, F-428 1225, F-429 3743, F-431 828, F-436 1384, F-438 1020, F-442 1363, F-443 3029, F-444 3608, F-445 1340, F-448 1911, F-450 2997, F-452 1720, F-455 2881, F-458 2377, F-469 2216, F-97 917, F-98 672, F-99 771, F-100 2040, F-102 851, F-103 749, F-104 844, F-106 1559, F-107 821, F-108 686, F-109 748, F-111 1903, F-113 791, F-114 630, F-203 1374, F-234 1247, F-283 963, F-295 1052, F-354 1674, F-383 1530, F-404 1232, F-117 1110, F-118 1137, F-119 1741, F-122 969, F-123 1334, F-124 1119, F-125 663, F-128 1889, F-129 2395, F-130 676, F-131 1220, F-132 1237, F-133 1934, F-134 869, F-135 693, F-136 1864, F-137 3473, F-138 615, F-140 1736, F-141 2716, F-142 1154, F-143 1196, F-144 1226, F-145 1174, F-146 1294, F-147 1970, F-228 2533, F-230 1004, F-239 1164, F-249 1070, F-252 4717, F-253 1632, F-257 2214, F-258 2774, F-259 1218, F-262 1320, F-263 1717, F-270 1644, F-274 1319, F-275 1810, F-280 994, F-305 1392, F-316 832, F-318 2495, F-324 1538, F-326 1229, F-329 948, F-331 1325, F-339 2420, F-340 1501, F-341 4392, F-343 1521, F-347 2155, F-349 1940, F-362 1125, F-363 3110, F-366 3075, F-367 2136, F-369 3273, F-372 2483, F-373 2602, F-374 1663, F-375 2241, F-377 3440, F-378 1699, F-380 3387, F-382 1771, F-384 767, F-385 1349, F-386 1498, F-388 1928, F-389 1300, F-397 1210, F-399 1315, F-400 1053, F-401 1697, F-402 784, F-403 1568, F-405 2847, F-406 1870, F-407 1463, F-411 1471, F-416 1234, F-417 3291, F-419 684, F-420 895, F-432 1043, F-433 2930, F-435 2043, F-437 1670, F-440 681, F-446 1860, F-447 1601, F-451 1883, F-453 1496, F-456 2194, F-464 944, F-468 1352, F-470 1344, F-472 1275, F-151 1612, F-152 943, F-154 954, F-155 1049, F-157 1148, F-158 622, F-229 2869, F-264 2165, F-279 871, F-317 753, F-368 3968, F-379 1267, F-421 1173, F-163 770, F-165 892, F-166 636, F-167 1122, F-168 990, F-169 1178, F-170 686, F-171 2311, F-172 1241, F-173 1961, F-174 2835, F-176 1248, F-223 1624, F-271 871, F-272 1162, F-273 1808, F-319 1243, F-345 2246, F-371 1471, F-180 1936, F-181 1282, F-182 1047, F-183 1043, F-184 902, F-185 879
  FACTS-history.md:9618: from: F-366: :1117 is no file from the repository root or from explorations/
  FACTS-history.md:14737: from: F-408: explorations/compile-ladder/rung-checker-ties-imports/record.md is no file from the repository root or from explorations/
  FACTS-history.md:14743: from: F-429: explorations/compile-ladder/rung-checker-ties-imports/record.md is no file from the repository root or from explorations/
  FACTS-history.md:15391: from: F-342: no heading of explorations/coordinator/review-queue.md holds "Settled at the triage of 2026-12-08 (76)"
  FACTS-history.md:15421: from: F-408: no heading of explorations/coordinator/review-queue.md holds "Settled at the triage of 2026-12-08 (76)"
  POSITIONS.md: size: 93 entries over 600 characters: P-7 844, P-9 1279, P-11 709, P-12 780, P-19 758, P-25 1303, P-26 1344, P-27 828, P-28 828, P-29 694, P-30 781, P-32 805, P-33 1860, P-175 1699, P-180 986, P-183 757, P-37 1383, P-38 696, P-39 1402, P-40 2026, P-41 823, P-43 662, P-44 1380, P-45 2242, P-46 2355, P-47 933, P-48 1449, P-49 982, P-50 772, P-51 1019, P-54 829, P-55 1001, P-56 1114, P-57 923, P-58 1674, P-59 774, P-60 1797, P-62 736, P-146 1116, P-147 1268, P-148 888, P-149 1049, P-151 1598, P-152 1408, P-154 1177, P-155 1145, P-156 1691, P-157 1185, P-158 750, P-160 1256, P-162 2024, P-163 1670, P-164 2183, P-167 1659, P-169 2559, P-170 1070, P-181 949, P-182 1785, P-69 1120, P-71 694, P-72 665, P-73 1053, P-74 883, P-75 658, P-76 788, P-78 1270, P-79 855, P-80 987, P-153 1067, P-159 1276, P-161 1771, P-165 2258, P-166 1049, P-168 1694, P-171 1839, P-172 2060, P-173 3902, P-174 2802, P-176 1160, P-178 1540, P-84 1201, P-85 884, P-87 1014, P-88 1032, P-91 713, P-95 683, P-96 987, P-97 1144, P-179 777, P-102 704, P-103 947, P-125 602, P-177 689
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
  FACTS.md:263: section: F-262: "Numerals" names more than one heading of Specification/basic/lexical-structure.tex: Specification/basic/lexical-structure.tex:1062-1162, Specification/basic/lexical-structure.tex:1475-1501  (2 sections)
record.py check: FACTS.md 359 entries, POSITIONS.md 109 entries; 0 failures; reported: from 38, section 1, size 2

```

## ledger.py check

`python3 /home/user/fortress-landing-39d/explorations/coordinator/tools/ledger.py check --summary`, exit 0.

```
ledger.py check: fortress-gap-ledger.md, 1418 rows, 0 fail the template

```

## ledger.py landing-check 4fda056c1

`python3 /home/user/fortress-landing-39d/explorations/coordinator/tools/ledger.py landing-check 4fda056c1`, exit 0.

```
ledger.py landing-check: 4fda056c1..HEAD: no finding

```

## check-index.sh

`bash explorations/coordinator/check-index.sh`, exit 0.

```
INDEX.md check — 2e30118bed
notes in scope: 692   index entries: 787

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

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/plan-moves.py --root /home/user/fortress-landing-39d --base 2e30118be --since 4fda056c1`, exit 0.

```
plan-moves: 31 lines taken out of PLAN.md; PLAN-history.md gained 46 lines, under 9 headings
  gained heading: ### Where we stand
  gained heading: ### Work that can start now, with no decision
  gained heading: ### Climb batch 16, listed for his review
  gained heading: ### Phase 5. microGPT compiles
  gained heading: ### Phase 4. The switch-over
  gained heading: ### Phase 3's candidates at its end
  gained heading: ### Phase 6. microGPT fast
  gained heading: ## Climb batch 39d's landing, 2026-12-10
  gained heading: ### Climb batch 39d, listed for his review
LOOK PLAN.md:81, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 34, 461. The line: - Q-walk, walk's work in the batch whose step gives walk the checker's static types, after the switch-over (P-12: walk runs the checker and uses the static coer
LOOK PLAN.md:87, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 34, 461. The line: - Walk: R-1268, R-1269, R-1270, R-1271 and R-1272 with R-762, and R-1289 and R-1291, walk's generic methods and overrides, as one walk rung (R-1271 with review-
plan-moves: pass; 0 finished lines left in PLAN; 2 PLAN lines to look at

```

## queue-check.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/queue-check.py --root /home/user/fortress-landing-39d --base 2e30118be`, exit 0.

```
queue-check: 628 items, 2 new (651, 652); open 28, consequential 28, routine 0; pass

```

## lengths.py

`python3 /home/user/fortress/explorations/coordinator/tools/record-landing/lengths.py --root /home/user/fortress-landing-39d --base 2e30118be`, exit 0.

```
lengths: 26 entries changed
- F-140: 1404 to 1736 characters (+332), grew past 600
- F-227: 1738 to 1880 characters (+142), grew past 600
- F-232: 1715 to 1639 characters (-76), over 600
- F-239: 1182 to 1164 characters (-18), over 600
- F-240: 734 to 977 characters (+243), grew past 600
- F-255: 3585 to 3861 characters (+276), grew past 600
- F-266: 954 to 884 characters (-70), over 600
- F-273: 1781 to 1808 characters (+27), grew past 600
- F-294: 1463 to 2784 characters (+1321), grew past 600
- F-315: 555 to 541 characters (-14)
- F-325: 2588 to 3202 characters (+614), grew past 600
- F-342: 3038 to 3300 characters (+262), grew past 600
- F-350: 3703 to 3724 characters (+21), grew past 600
- F-354: 2458 to 1674 characters (-784), over 600
- F-368: 3748 to 3968 characters (+220), grew past 600
- F-372: 2466 to 2483 characters (+17), grew past 600
- F-373: 2287 to 2602 characters (+315), grew past 600
- F-382: 1317 to 1771 characters (+454), grew past 600
- F-388: 2090 to 1928 characters (-162), over 600
- F-395: 1666 to 1265 characters (-401), over 600
- F-417: 3211 to 3291 characters (+80), grew past 600
- F-468: 1536 to 1352 characters (-184), over 600
- F-469: 2061 to 2216 characters (+155), grew past 600
- F-470: 1484 to 1344 characters (-140), over 600
- F-471: 1397 to gone characters (-1397)
- F-472: none to 1275 characters (+1275), over 600
lengths: 15 already over 600 grew: F-140 (+332), F-227 (+142), F-240 (+243), F-255 (+276), F-273 (+27), F-294 (+1321), F-325 (+614), F-342 (+262), F-350 (+21), F-368 (+220), F-372 (+17), F-373 (+315), F-382 (+454), F-417 (+80), F-469 (+155)
lengths: FACTS.md, at 2e30118be and now: 535885 to 538393 characters (+2508); 359 to 359 entries (+0); openings 51432 to 51018 characters (-414); 335 to 335 entries over 600 (+0)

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
sys.exit(1 if hit else 0) /home/user/fortress-landing-39d/explorations/compile-ladder/climb-batch-39d/record-landing/record.apply`, exit 0.

```
openings with a number: none

```

## git diff --stat 2e30118be

`git diff --stat 2e30118be -- explorations/`, exit 0.

```
 explorations/coordinator/FACTS-history.md   | 154 ++++++++++++++++++++++++++++
 explorations/coordinator/FACTS.md           |  50 ++++-----
 explorations/coordinator/PLAN-history.md    |  72 +++++++++++++
 explorations/coordinator/PLAN.md            |  56 ++++------
 explorations/coordinator/review-queue.md    |  65 +++++++-----
 explorations/fortress-gap-ledger-history.md |  18 ++++
 explorations/fortress-gap-ledger.md         |   6 +-
 7 files changed, 336 insertions(+), 85 deletions(-)

```

