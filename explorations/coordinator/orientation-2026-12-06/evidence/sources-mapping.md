<!-- The consolidation of 2026-12-06: for each heading of the new orientation, the old entries it replaces (by `disposition.md`'s numbers) and their lines in `.claude/skills/fortress-repo/references/sources.md` at `561998490`. A review artifact for the install's provenance line. -->

# Sources mapping, consolidation of 2026-12-06

"Old" gives the entries of `disposition.md` that each new rule replaces. "Lines" gives the lines of `sources.md` that hold their sources. The base of every old entry is the consolidation of 2026-10-22, `sources.md` lines 787 to 804, which name the earlier lines in their turn.

How the lines were found: a search of `sources.md` for the lines that name `revival-changes.md` with the entry's heading, section or subject. A line of a batch's update section that does not name the file is not listed one by one. Those sections are at lines 817, 841, 984, 1039, 1083, 1134, 1187, 1231, 1266, 1302, 1352, 1384, 1418, 1451, 1488, 1510, 1563, 1596, 1648, 1697 and 1722, with their cold reads after them.

## Opening (no heading)

| Rule | Old | Lines |
|---|---|---|
| 0.1 What the rules are | E0a, E0b (a) | 789, 792, 811 (R1), 1300, 1412, 1729 |
| 0.2 Which source wins | E0b (c, d), E0c (e), E6 (d) | 608, 846 |
| 0.3 A path is not the language | E4, E0c (a), E21 (l) | 1170 (P-180's ground), 1300, 1567, 1590, 1653 |
| 0.4 The two libraries | E0c (c); the prelude sentences of E11, E13, E19, E25 to E28 | 791, 822, 846, 867, 1559, 1601, 1705, 1719 |

## Dispatch and overloading

| Rule | Old | Lines |
|---|---|---|
| 1.1 Overloads may differ only in their static parameters | E1, E3 (a) | 683, 700, 711, 712, 722, 793, 811 (R3), 1607, 1617, 1652 |
| 1.2 Functional methods: duplicates wherever `self` stands | E5 (a, b, c) | 656, 682, 723, 811 (R5), 823 |
| 1.3 The Meet Rule reaches the library's operators | E5 (d, e) | 847, 1116, 1128, 1132, 1413 |

## Traits and objects

| Rule | Old | Lines |
|---|---|---|
| 2.1 Silent defect: walk runs a type that breaks the exclusion rule | E6 (a, b) | 794, 848, 1064 |
| 2.2 `override` widens | E8 (a) | 811 (R8), 1382, 1568, 1591 |
| 2.3 In a self-typed trait, `self` is the trait met with its parameter | E10 (a, b) | 641, 644, 821, 823, 838, 1448, 1492, 1508, 1726 |
| 2.4 An indexed type's index parameter is bounded by `Index` | E11 (a, c) | 822, 838, 848, 1226, 1602 |
| 2.5 `=` is `SEQV` where a type declares none; R-923 | E13 (a, b, d, e) | 1115, 1126, 1127, 1131, 1172, 1183, 1600, 1601 |

## Static parameters, `where` clauses and sizes

| Rule | Old | Lines |
|---|---|---|
| 3.1 Three `where` forms are built; the silent defects | E16 (a, c, d, e) | 702, 703, 714, 715, 716, 725, 726, 727, 795, 997 |

## Numbers

| Rule | Old | Lines |
|---|---|---|
| 4.1 The number types are flat siblings | E19 (a) | 796, 1414, 1569 |
| 4.2 The team's `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` | E20 | 1414 |
| 4.3 A numeral converts where it stands | E21 (a, c, f), E11 (e) | 1173, 1182, 1227, 1264, 1545, 1556, 1669, 1701, 1704 |
| 4.4 A program's own number type and the numeral coercion | E21 (i, j) | 1264, 1570, 1592, 1654, 1718 |
| 4.5 The fold of numerals alone | E22 | 1172, 1173, 1183 |
| 4.6 Coercions and promotion | E23 (a, d, f) | 572, 1468 |
| 4.7 A numeral's more specific declaration; R-1017 | E24 (a, c) | 811 (R14), 1336 |
| 4.8 Checked getters and low-bits functions | E25 (a) | 1166, 1546, 1557 |
| 4.9 `Number` declares nothing | E26 (a) | 1117, 1174, 1547, 1558, 1571, 1702, 1705 |
| 4.10 An integer power answers its base's type | E27 (a) | 760, 768, 791 |
| 4.11 `/` on two integers answers a `QQ` | E28 (a) | 845, 1559, 1703, 1720 |

## Reductions and comprehensions

| Rule | Old | Lines |
|---|---|---|
| 5.1 Silent defect: the two paths sum in different types (R-1008) | E29 (c), E-cf | 728, 797, 1730 |
| 5.2 A reduction without an identity | E30 | 557, 652, 797, 1603 |

## Implementation limits

| Rule | Old | Lines |
|---|---|---|
| 6.1 Write every parameter type | E32 (a) | 704, 731, 798, 1348 |
| 6.2 Silent defect: the implicit strided subscript (R-609) | E33 | 1731, 1752 |

## Fix round of 2026-12-07

From `preserve.md`, `cold-read.md` and `quiz-grade-1.md` in this folder.

- Restored from the old part: E4 (walk's load check refuses valid programs), E0c (a, b) (a row may hold an undecided case; an F-N cited for a row), E10 (a) (`U[\X\]`), E13 (a) (`≢`), E19 (a) (both messages), E20 (a) (the mapping, the refused arm), E21 (a, f, j) (`3.125`; the narrowest default; the `ZZ` static argument), E22 (a) (the covered operators; a folded constant through its default type's coercion), E28 (a), E29 (a) scope, E30.
- E5 (f), R-918: kept as a silent line, from quiz case 12; ledger row 918, checked on 2026-12-07.
- A numeral has no exponent: new, from quiz case 14 and the regression key's case 14.
- R-893 cited for walk's self-typed departure: `interpreter.md`, "What walk checks".
- R-1064 labelled "Not settled", since the row is `CONTESTED`.

## Old parts not in the orientation

The other parts of the old entries go where `disposition.md` sends them: the moves M1 to M13 and M15 to M17, the core edits C1 to C4, the ledger rows, and history. Their lines stay in `sources.md` as history.
