<!-- The time limits that a loaded machine reached, and how near step 7 stands to its own. -->
- Ledger R-532: `ReflectiveQuickCheckTest` takes 146 to 581 s with the load; it met its limit of 600 s in climb batch 6.5b. Guard: 565763179, 1,200 s.
- Climb batch 6.5b: rung E's count stage met its 900 s at its first try, at a load of 8 to 36.
- 2026-12-20 to 21, climb batch 42d, eight agents at once: no build of the one library that step 7's tool started finished; seven logs, "killed, met the tool's limit of 900 s, or were stopped by their agent as too slow" (`explorations/coordinator/process-engineering/parallel-lanes-2026-12-22.md`, "What was killed").
- No landed gate has a timeout in its verdicts or its atomic lines.
- Step 7's margins at the last two gates: `step7-margins.txt`. A listed program that times out is a red line with no second try (`tools/suite-compiled/judge.py:104-111`); an atomic run that times out is tried once more (script `:1283-1310`).
