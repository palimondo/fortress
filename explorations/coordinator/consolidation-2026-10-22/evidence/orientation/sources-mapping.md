<!-- The orientation workflow's sources mapping for the consolidation of 2026-10-22: for each heading and rule of orientation.md, the old entries of revival-changes.md that it replaces and their lines in references/sources.md. -->

# Sources mapping of the orientation

Old part: `.claude/skills/fortress-repo/references/revival-changes.md` at `cc1da1cda`. Entry numbers are those of `disposition.md` in this folder; "line" is the entry's line in the old part. `sources.md` lines are those that `disposition.md` names, at the same base. Each rule is a bold lead sentence under its section heading; the outline's label is given in brackets.

## Reading contract (the opening paragraphs)

- Old opening, lines 3-9 (the three forms): `sources.md` 412-413.
- Old line 11 (each resolution is the rule of this tree; Appendix I; the type group): `sources.md` 606.
- Old line 13 (search for the construct's name): replaced by the whole read; no source line.
- Old line 15 (old notes right about the team's walk): `sources.md` 412-413.

## Dispatch and overloading

- "Overloads may differ in their static parameters" [D1]: entries 1 (line 19), 2 (line 25), 5 (line 43, the declared domain): `sources.md` 415, 606, 416, 681, 698. P-45, F-174, F-50, F-75; R-536.
- "Where a declaration has static parameters, exclusion is read over the whole tuple" [D2]: entry 6 (line 68): `sources.md` 737, 747, 752. P-152, F-258.
- "Walk chooses by declared parameter types" [D3]: entries 4 (line 37), 22 (line 183): `sources.md` 417, 699, 711, 722. F-26, F-253.
- "Walk's load check is not the verdict of these rules" [D4]: entry 5 (line 43, the refusals and the departures), entry 6 (its limits): `sources.md` 681, 698, 709, 710, 720, 738, 746, 737, 747, 752. F-27, F-252, F-257, F-274, F-275, F-238; R-539, R-416, R-786, R-412, R-759, R-779, R-780, R-788, R-787.
- "Two functional methods with equivalent parameter types are duplicates" [D5]: entries 3 (line 31), 13 (line 117): `sources.md` 654, 680, 702, 721. F-223, F-80, F-142, P-149.

## Traits and objects

- "The compiled checker applies the exclusion rule" [T1]: entry 8 (line 87): `sources.md` 236, 419, 424. F-44, P-43, P-97; R-416.
- "A `comprises` clause speaks of values" [T2]: entry 9 (line 93): `sources.md` 420. P-60, P-44, F-175, F-76.
- "`override` widens" [T3]: entries 12 (line 111), 10 (line 99, a trait's `override`), 11 (line 105, the `override` half): `sources.md` 431, 430, 436, 440. F-147, F-88, F-145; R-653, R-650.
- "An object defines an inherited abstract method by bodies that together cover" [T4]: entry 11 (line 105, the abstract half): `sources.md` 436, 440. F-145, P-147; R-665, R-725.
- "In a self-typed trait the checker types `self`" [T5]: entry 17 (line 144): `sources.md` 639, 642. P-146, F-225; R-695.
- "Pairs and triples are ordered only where each element type extends `StandardPartialOrder`" [T6]: entry 33 (line 282), entry 28 (line 239, the list's order): `sources.md` 437, 571, 590, 713, 724. F-92, P-154, F-255; R-511.

## Static parameters, `where` clauses and sizes

- "A type parameter that a call does not fix takes its bound" [S1]: entries 21 (line 174), 24 (line 195, the open parameter): `sources.md` 422, 504, 540, 650, 430, 434, 649. P-48, F-78, F-141, F-143; R-591, R-612, R-587.
- "Only the checker gives a call written as an argument the enclosing call's context" [S2]: entry 23 (line 189): `sources.md` 636. P-51, F-221; R-705.
- "Three `where` forms are built" [S3]: entries 28 (line 239), 27 (line 224), 32 (line 271): `sources.md` 713, 724, 700, 712, 723, 701, 714, 725. P-151, F-250, F-255, F-256, F-251; R-774, R-777, R-701.
- "Sizes are compared by their written form" [S4]: entries 30 (line 259), 29 (line 253): `sources.md` 439, 572, 637, 702, 423. P-40, P-41, P-55, F-176, F-222, F-129; R-675.
- "A size known only at run time comes from `reflect`" [S4, split off]: entry 31 (line 265): `sources.md` 569. F-270.

## Numbers

- "The number types are flat siblings" [N1]: entry 34 (line 290): `sources.md` 424. P-43, F-131, F-45, F-46.
- "Under walk a numeral has a run-time class" [N2]: entry 45 (line 358), entry 38 (line 314, `IntLiteral`'s power): `sources.md` 652, 758, 766. F-74, F-79, F-229, F-262, P-76, P-12; R-364, R-578, R-721.
- "Arguments convert by declared coercions, and a generic call promotes" [N3]: entries 35 (line 296), 36 (line 302): `sources.md` 425, 426, 570. F-128, F-55, F-73, P-46, P-74, P-59; R-395, R-511.
- "An integer power answers its base's type" [N4]: entries 38 (line 314), 39 (line 322): `sources.md` 758, 766, 759, 767. P-153, F-263, F-262; R-441, R-523.

## Reductions and comprehensions

- The definition of a clause form: entry 25 (line 211): `sources.md` 649, 671, 683.
- "A reduction's static argument depends on the path" [R1]: entries 25 (line 201), 44 (line 352), 24 (line 195, the reduction's part): `sources.md` 649, 671, 683, 230, 429, 651, 658, 700, 726. F-59, F-228, F-221, P-78; R-731, R-716, R-20, R-717, R-436.
- "A reduction without an identity lifts to `Maybe[\R\]`" [R2]: entry 48 (line 385): `sources.md` 434, 436, 555, 650. F-144.

## Implementation limits

- "Walk has no static types until it runs the checker after the switch-over" [L1]: entry 50 (line 397), entry 20 (line 168, its compiled half as a pointer to `compiler.md`): `sources.md` 682, 421. P-12, P-59, F-239.
- "Write every parameter type" [L2]: entries 54 (line 423), 53 (line 417): `sources.md` 431, 702, 729. F-266, F-254; R-405.

## Entries that no heading replaces

Entries 7, 20 (the bound `Any`), 37 and 40 stay in the core or an area part; entries 14, 15, 16, 19, 26, 41, 42, 43, 46, 47, 49, 51 and 52 are history; entry 18 goes to the FACTS pass. `disposition.md` gives each one's place and `sources.md` lines.
