<!-- The 617 open rows of the gap ledger of 30 December 2026 in groups by the decision that each departs from, with the kind of cause, whose the fault is and which rows give a wrong answer without an error; then what becomes of the interpreter's rows once walk runs the compiled checker. Written by group.py beside this file from groups.txt, harm.txt, p12.txt and titles.tsv; the text on it is ../REPORT.md. -->

# The open rows by the decision that they depart from

## The kinds of cause

| | all | front end | interpreter | checker | code generator | run time | library | old library | specification | tests and tools | ours | the team's |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| several places | 154 | 14 | 16 | 55 | 48 | 7 | 14 | 0 | 0 | 0 | 72 | 78 |
| built twice | 157 | 2 | 109 | 2 | 2 | 7 | 1 | 33 | 0 | 1 | 60 | 80 |
| one place, a form missing | 51 | 6 | 1 | 36 | 4 | 1 | 1 | 0 | 0 | 2 | 24 | 26 |
| one place, wrong | 155 | 35 | 25 | 32 | 9 | 10 | 25 | 1 | 0 | 18 | 20 | 131 |
| never built | 73 | 8 | 8 | 15 | 18 | 2 | 16 | 0 | 0 | 6 | 1 | 5 |
| text, tool or open question | 27 | 2 | 2 | 3 | 0 | 0 | 4 | 0 | 7 | 9 | 2 | 5 |
| all | 617 | 67 | 161 | 143 | 81 | 27 | 61 | 34 | 7 | 36 | 179 | 325 |

**Wrong answers without an error**, by cause: compiled 43 (several places 26, one place, wrong 11, one place, a form missing 3, never built 1, text, tool or open question 1, built twice 1); on both paths 5 (several places 2, never built 1, one place, wrong 1, built twice 1); under walk 36 (built twice 23, one place, wrong 7, several places 4, one place, a form missing 1, text, tool or open question 1); on the old library 15 (built twice 15).

Compiled and silent: R-313, R-400, R-404, R-466, R-480, R-538, R-700, R-781, R-851, R-880, R-904, R-912, R-913, R-948, R-956, R-984, R-1011, R-1152, R-1257, R-1308, R-1310, R-1344, R-1345, R-1390, R-1437, R-1452, R-1510, R-1533, R-1541, R-1568, R-1587, R-1622, R-1705, R-1726, R-1737, R-1751, R-1808, R-1809, R-1810, R-1821, R-1831, R-1843, R-1853.

Silent on both paths: R-59, R-286, R-774, R-814, R-1085.

## The groups

### arity: how many values a call hands over: a pair as one value or two, (), a parameter of any number of values

39 rows: 23 ours, 15 team's, 1 missing. several places 30, built twice 8, never built 1. By part: code generator 12, interpreter 12, checker 11, run time 3, front end 1.
- Wrong without an error, compiled: R-1308, R-1310, R-1510, R-1726, R-1810, R-1853
- Wrong without an error, on both paths: R-1085
- Wrong without an error, under walk: R-663, R-1505, R-1704
- front end: R-1762
- interpreter: R-663, R-806, R-1085, R-1503, R-1505, R-1647, R-1672, R-1704, R-1722, R-1723, R-1780, R-1781
- checker: R-691, R-805, R-1048, R-1315, R-1331, R-1510, R-1544, R-1553, R-1581, R-1776, R-1849
- code generator: R-339, R-1086, R-1228, R-1308, R-1310, R-1507, R-1724, R-1725, R-1726, R-1764, R-1792, R-1810
- run time: R-1442, R-1708, R-1853

### where: whether a condition of a where clause holds, and what its variable stands for

42 rows: 31 ours, 9 team's, 2 missing. several places 20, built twice 18, one place, wrong 2, one place, a form missing 2. By part: interpreter 18, checker 13, code generator 9, front end 2.
- Wrong without an error, compiled: R-1587, R-1821
- Wrong without an error, on both paths: R-774
- Wrong without an error, under walk: R-1393
- front end: R-831, R-1732
- interpreter: R-754, R-755, R-774, R-777, R-778, R-787, R-868, R-869, R-870, R-1214, R-1220, R-1313, R-1393, R-1394, R-1395, R-1580, R-1588, R-1757
- checker: R-682, R-751, R-756, R-773, R-1238, R-1370, R-1716, R-1752, R-1753, R-1755, R-1756, R-1825, R-1852
- code generator: R-867, R-1369, R-1430, R-1587, R-1689, R-1742, R-1743, R-1821, R-1851

### numeral: what a numeral, or a constant computed from numerals, becomes where it stands

27 rows: 26 ours, 1 team's. several places 18, built twice 8, text, tool or open question 1. By part: checker 13, interpreter 9, front end 5.
- Wrong without an error, compiled: R-956, R-1452, R-1705, R-1737, R-1843
- Wrong without an error, under walk: R-1317, R-1453, R-1558, R-1736, R-1771, R-1798, R-1840
- front end: R-956, R-1443, R-1449, R-1456, R-1699
- interpreter: R-1317, R-1318, R-1451, R-1453, R-1558, R-1736, R-1771, R-1798, R-1840
- checker: R-579, R-1131, R-1277, R-1375, R-1452, R-1624, R-1627, R-1669, R-1670, R-1705, R-1737, R-1769, R-1843

### kind: what a static argument is that is no type: an operator or a boolean, at each place that reads static arguments

25 rows: 18 team's, 4 ours, 3 missing. several places 24, never built 1. By part: code generator 10, checker 7, interpreter 5, front end 3.
- Wrong without an error, compiled: R-1568
- Wrong without an error, under walk: R-1367
- front end: R-1520, R-1538, R-1644
- interpreter: R-1157, R-1367, R-1519, R-1573, R-1642
- checker: R-307, R-406, R-1243, R-1282, R-1569, R-1571, R-1643
- code generator: R-1486, R-1568, R-1572, R-1749, R-1754, R-1763, R-1822, R-1823, R-1844, R-1845

### arm: at which static arguments the run time's dispatch runs a generic declaration, if at all

8 rows: 8 team's. several places 8. By part: code generator 7, run time 1.
- Wrong without an error, compiled: R-538, R-851, R-1257, R-1437
- code generator: R-538, R-699, R-851, R-1257, R-1437, R-1815, R-1824
- run time: R-446

### members: what a type gives its values: which methods it has, and which are overridden

13 rows: 6 team's, 5 ours, 2 missing. several places 7, one place, a form missing 4, never built 2. By part: checker 12, front end 1.
- front end: R-1513
- checker: R-77, R-78, R-367, R-694, R-1071, R-1072, R-1093, R-1407, R-1583, R-1655, R-1760, R-1817

### scope: which declarations a name means after the imports, and which of them are compared with one another

21 rows: 20 team's, 1 ours. built twice 8, several places 6, one place, wrong 6, one place, a form missing 1. By part: interpreter 9, front end 7, code generator 3, checker 2.
- Wrong without an error, on both paths: R-814
- Wrong without an error, under walk: R-1425
- front end: R-814, R-1181, R-1629, R-1659, R-1777, R-1778, R-1779
- interpreter: R-237, R-343, R-465, R-1146, R-1147, R-1267, R-1311, R-1425, R-1427
- checker: R-813, R-918
- code generator: R-320, R-1035, R-1775

### branch: what type an expression has that chooses among values: if, typecase, label, a binding of several names

5 rows: 5 team's. several places 3, text, tool or open question 1, one place, wrong 1. By part: checker 5.
- Wrong without an error, compiled: R-1541
- checker: R-1541, R-1713, R-1768, R-1805, R-1841

### objexpr: an object expression, checked and compiled apart from a declared object

5 rows: 2 ours, 2 team's, 1 missing. several places 3, never built 1, built twice 1. By part: checker 3, code generator 1, interpreter 1.
- Wrong without an error, under walk: R-597
- interpreter: R-597
- checker: R-1303, R-1312, R-1846
- code generator: R-375

### hidden: a method that its trait's api does not declare

3 rows: 2 team's, 1 ours. several places 3. By part: code generator 3.
- Wrong without an error, compiled: R-1809
- code generator: R-1695, R-1809, R-1820

### runname: what a type or an instance is called at run time, and what stands under the name

11 rows: 11 team's. several places 6, one place, wrong 4, one place, a form missing 1. By part: code generator 6, run time 5.
- Wrong without an error, compiled: R-1622, R-1831
- code generator: R-995, R-1212, R-1389, R-1472, R-1814, R-1826
- run time: R-559, R-1622, R-1750, R-1827, R-1831

### native: which Java helper a binding may name, and how a value crosses to it

9 rows: 5 ours, 4 team's. several places 5, one place, wrong 4. By part: interpreter 6, code generator 1, run time 1, front end 1.
- Wrong without an error, compiled: R-1808
- Wrong without an error, under walk: R-1854
- front end: R-1850
- interpreter: R-845, R-846, R-864, R-1806, R-1807, R-1854
- code generator: R-368
- run time: R-1808

### numbertype: which types count as numbers in the library's own functions, by a list of names

5 rows: 4 ours, 1 missing. several places 5. By part: library 5.
- Wrong without an error, under walk: R-729
- library: R-53, R-436, R-729, R-1356, R-1625

### ordered: whether the elements of a collection have to be ordered

5 rows: 5 team's. several places 5. By part: library 5.
- library: R-1233, R-1466, R-1649, R-1660, R-1832

### text16: what one character of a string or a file is

5 rows: 5 team's. several places 4, one place, wrong 1. By part: library 3, run time 2.
- Wrong without an error, compiled: R-904, R-912, R-913
- run time: R-904, R-931
- library: R-912, R-913, R-914

### arraytype: what the written type T[n] or T^n is under walk

4 rows: 4 team's. several places 3, one place, a form missing 1. By part: interpreter 4.
- Wrong without an error, under walk: R-104
- interpreter: R-23, R-24, R-104, R-1077

### tree: what a rewriting of the program leaves out or decides again: case, ascription, contracts

8 rows: 7 team's, 1 ours. one place, wrong 5, several places 2, one place, a form missing 1. By part: front end 5, checker 3.
- Wrong without an error, compiled: R-480, R-781
- front end: R-781, R-1480, R-1690, R-1803, R-1804
- checker: R-480, R-1691, R-1791

### walkload: walk's own check of a program at load, beside the compiled checker's

42 rows: 23 team's, 18 ours, 1 missing. built twice 39, one place, wrong 2, text, tool or open question 1. By part: interpreter 40, front end 2.
- Wrong without an error, under walk: R-735
- front end: R-693, R-1360
- interpreter: R-91, R-342, R-371, R-407, R-416, R-539, R-551, R-598, R-611, R-615, R-665, R-697, R-728, R-735, R-779, R-785, R-788, R-841, R-893, R-936, R-999, R-1044, R-1049, R-1155, R-1221, R-1268, R-1269, R-1270, R-1289, R-1304, R-1305, R-1338, R-1406, R-1446, R-1467, R-1579, R-1639, R-1727, R-1767, R-1811

### walkinfer: walk's own reading of static arguments from the values, beside the checker's from the types

18 rows: 10 team's, 8 ours. built twice 18. By part: interpreter 18.
- Wrong without an error, under walk: R-164, R-587, R-589, R-612, R-613, R-716
- interpreter: R-164, R-513, R-555, R-587, R-589, R-591, R-612, R-613, R-616, R-705, R-716, R-717, R-843, R-1008, R-1018, R-1083, R-1626, R-1770

### walkchoice: walk's choice among generic methods

6 rows: 6 ours. built twice 6. By part: interpreter 6.
- Wrong without an error, under walk: R-1271, R-1290, R-1291, R-1666
- interpreter: R-1271, R-1290, R-1291, R-1445, R-1666, R-1682

### walkresult: a declared result type, which walk does not apply

3 rows: 2 team's, 1 ours. built twice 3. By part: interpreter 3.
- interpreter: R-258, R-387, R-1036

### oldlib: the compiler's old library

45 rows: 27 team's, 15 missing, 2 ours, 1 wrong text. built twice 45. By part: old library 33, run time 6, checker 2, code generator 2, tests and tools 1, library 1.
- Wrong without an error, on the old library: R-76, R-363, R-381, R-441, R-462, R-479, R-481, R-524, R-525, R-529, R-772, R-908, R-953, R-1089, R-1206
- checker: R-604, R-1087
- code generator: R-982, R-1698
- run time: R-321, R-408, R-441, R-523, R-524, R-525
- library: R-462
- old library: R-71, R-74, R-75, R-76, R-288, R-305, R-314, R-316, R-331, R-344, R-349, R-363, R-381, R-383, R-442, R-453, R-463, R-479, R-481, R-514, R-528, R-529, R-772, R-908, R-953, R-965, R-1059, R-1089, R-1119, R-1178, R-1206, R-1208, R-1795
- tests and tools: R-69

### toplevel: when a variable at the top level gets its value

8 rows: 7 team's, 1 ours. one place, wrong 8. By part: code generator 5, interpreter 3.
- Wrong without an error, compiled: R-313, R-1011, R-1344, R-1345, R-1751
- interpreter: R-323, R-1023, R-1027
- code generator: R-313, R-1011, R-1344, R-1345, R-1751

### store: what an atomic block and the array's store keep

7 rows: 5 team's, 2 ours. one place, wrong 4, built twice 2, several places 1. By part: run time 5, library 1, interpreter 1.
- Wrong without an error, compiled: R-466, R-948, R-984, R-1533
- interpreter: R-1532
- run time: R-948, R-984, R-1478, R-1530, R-1533
- library: R-466

### infer: what the checker's inference finds for a type parameter

14 rows: 10 ours, 4 team's. one place, a form missing 7, one place, wrong 7. By part: checker 14.
- Wrong without an error, compiled: R-400, R-1390
- checker: R-400, R-507, R-712, R-714, R-747, R-803, R-1007, R-1015, R-1239, R-1340, R-1390, R-1432, R-1700, R-1746

### overrule: the checker's rules of overloading, at single forms

8 rows: 5 ours, 3 team's. one place, a form missing 6, one place, wrong 2. By part: checker 8.
- checker: R-391, R-546, R-725, R-853, R-1438, R-1454, R-1582, R-1693

### hierarchy: the checker's rules of extends, comprises and excludes, at single forms

8 rows: 4 team's, 4 ours. one place, wrong 6, one place, a form missing 2. By part: checker 8.
- checker: R-354, R-393, R-414, R-487, R-489, R-490, R-683, R-1237

### reference: a generic or overloaded function given as a value

11 rows: 6 team's, 4 ours, 1 missing. one place, a form missing 6, one place, wrong 3, never built 1, several places 1. By part: checker 8, code generator 3.
- checker: R-1009, R-1010, R-1012, R-1362, R-1634, R-1674, R-1829, R-1830
- code generator: R-1420, R-1498, R-1574

### assume: an assumption or an ascription of a type, asif and typed

11 rows: 6 missing, 4 team's, 1 ours. never built 6, one place, wrong 4, one place, a form missing 1. By part: code generator 7, checker 2, interpreter 2.
- Wrong without an error, under walk: R-919
- interpreter: R-919, R-922
- checker: R-392, R-1842
- code generator: R-818, R-1216, R-1217, R-1218, R-1219, R-1251, R-1801

### export: whether a component gives what its api declares

4 rows: 4 team's. one place, a form missing 4. By part: checker 4.
- checker: R-769, R-835, R-1264, R-1772

### constructor: a function of an object's name beside its constructor

2 rows: 1 team's, 1 missing. one place, a form missing 1, never built 1. By part: checker 1, code generator 1.
- checker: R-1847
- code generator: R-1848

### untyped: a parameter whose type is not written

3 rows: 3 team's. one place, wrong 2, never built 1. By part: checker 3.
- checker: R-405, R-1032, R-1096

### variance: covariant and contravariant

3 rows: 3 team's. never built 1, text, tool or open question 1, one place, a form missing 1. By part: checker 3.
- Wrong without an error, compiled: R-404
- checker: R-404, R-850, R-1621

### rule: a rule of the language that nothing asks for

7 rows: 3 team's, 3 ours, 1 missing. never built 4, one place, wrong 2, one place, a form missing 1. By part: checker 5, interpreter 1, library 1.
- interpreter: R-112
- checker: R-854, R-892, R-1232, R-1465, R-1774
- library: R-1148

### pattern: a typecase clause's tuple of names

6 rows: 5 team's, 1 ours. one place, wrong 4, one place, a form missing 2. By part: front end 3, code generator 1, interpreter 1, checker 1.
- front end: R-498, R-1418, R-1747
- interpreter: R-1164
- checker: R-1301
- code generator: R-964

### walkscope: in which surroundings walk reads a generic method or a local function

4 rows: 4 team's. one place, wrong 4. By part: interpreter 4.
- interpreter: R-762, R-1020, R-1236, R-1272

### paste: an array literal put together from arrays, under walk

3 rows: 3 team's. one place, wrong 3. By part: interpreter 3.
- Wrong without an error, under walk: R-1450
- interpreter: R-106, R-107, R-1450

### message: the text of an error

4 rows: 2 team's, 2 ours. one place, wrong 4. By part: checker 3, interpreter 1.
- interpreter: R-430
- checker: R-776, R-1346, R-1799

### place: the place that an error names

4 rows: 4 team's. one place, wrong 4. By part: front end 4.
- front end: R-213, R-359, R-1833, R-1834

### parser: a form that the parser reads wrongly

10 rows: 9 team's, 1 ours. one place, wrong 9, one place, a form missing 1. By part: front end 10.
- front end: R-13, R-42, R-90, R-125, R-193, R-376, R-1114, R-1180, R-1262, R-1470

### dsl: grammars and their templates

12 rows: 12 team's. one place, wrong 9, one place, a form missing 3. By part: front end 12.
- Wrong without an error, on both paths: R-286
- front end: R-181, R-186, R-187, R-196, R-202, R-203, R-211, R-229, R-239, R-261, R-273, R-286

### library: single faults of the library

14 rows: 11 team's, 3 ours. one place, wrong 12, text, tool or open question 1, one place, a form missing 1. By part: library 14.
- Wrong without an error, compiled: R-700, R-1152
- Wrong without an error, under walk: R-330, R-369, R-440, R-807
- library: R-330, R-357, R-369, R-374, R-440, R-595, R-700, R-719, R-807, R-830, R-1000, R-1152, R-1207, R-1474

### libraryapi: what a library's api leaves out or its text gets wrong

7 rows: 7 team's. one place, wrong 7. By part: library 7.
- library: R-661, R-1095, R-1159, R-1229, R-1273, R-1283, R-1365

### clash: two files of the library declare one name

5 rows: 5 team's. one place, wrong 5. By part: library 5.
- library: R-101, R-1188, R-1287, R-1288, R-1448

### unbuilt: never built

54 rows: 52 missing, 2 team's. never built 53, built twice 1. By part: library 16, interpreter 8, front end 8, code generator 8, checker 7, tests and tools 6, run time 1.
- Wrong without an error, on both paths: R-59
- Wrong without an error, under walk: R-1182
- front end: R-39, R-177, R-200, R-267, R-274, R-275, R-1209, R-1745
- interpreter: R-29, R-50, R-59, R-121, R-254, R-833, R-1182, R-1744
- checker: R-122, R-352, R-482, R-652, R-767, R-1154, R-1213
- code generator: R-82, R-304, R-353, R-701, R-1203, R-1204, R-1245, R-1246
- run time: R-350
- library: R-35, R-37, R-56, R-94, R-95, R-123, R-169, R-292, R-429, R-798, R-1092, R-1183, R-1184, R-1527, R-1528, R-1529
- tests and tools: R-1033, R-1222, R-1223, R-1224, R-1225, R-1683

### apitool: the text that fortress api writes

10 rows: 10 team's. one place, wrong 8, one place, a form missing 2. By part: tests and tools 10.
- tests and tools: R-1034, R-1226, R-1783, R-1784, R-1785, R-1786, R-1787, R-1788, R-1789, R-1790

### fortify: the typesetter

4 rows: 3 wrong text, 1 team's. one place, wrong 4. By part: tests and tools 4.
- tests and tools: R-62, R-63, R-66, R-1002

### tool: the harness and the commands

6 rows: 5 team's, 1 wrong text. one place, wrong 6. By part: tests and tools 6.
- tests and tools: R-1153, R-1242, R-1560, R-1685, R-1773, R-1793

### text: a wrong text, test or setting, or sources that disagree

22 rows: 20 wrong text, 2 team's. text, tool or open question 22. By part: tests and tools 9, specification 7, library 3, front end 2, checker 1.
- Wrong without an error, compiled: R-880
- front end: R-242, R-838
- checker: R-1081
- library: R-100, R-880, R-1117
- specification: R-792, R-863, R-1115, R-1190, R-1231, R-1261, R-1347
- tests and tools: R-67, R-268, R-596, R-1200, R-1215, R-1274, R-1275, R-1276, R-1476

### single: no group

17 rows: 12 team's, 4 ours, 1 missing. one place, wrong 13, one place, a form missing 3, never built 1. By part: interpreter 6, checker 4, run time 3, code generator 2, old library 1, front end 1.
- Wrong without an error, under walk: R-1469
- front end: R-1802
- interpreter: R-384, R-745, R-878, R-1409, R-1462, R-1469
- checker: R-817, R-1294, R-1297, R-1408
- code generator: R-1001, R-1255
- run time: R-640, R-896, R-1483
- old library: R-527

## Once walk runs the checker

- **50**, the checker refuses the wrong program that walk lets through: R-23, R-91, R-164, R-237, R-258, R-371, R-465, R-551, R-597, R-598, R-611, R-665, R-693, R-697, R-735, R-754, R-777, R-788, R-806, R-841, R-864, R-893, R-1036, R-1044, R-1049, R-1147, R-1155, R-1214, R-1267, R-1268, R-1269, R-1304, R-1305, R-1311, R-1313, R-1338, R-1360, R-1394, R-1406, R-1409, R-1446, R-1453, R-1467, R-1503, R-1573, R-1579, R-1639, R-1642, R-1647, R-1757
- **25**, walk's own check goes, which refuses a valid program or stops at one: R-342, R-407, R-416, R-430, R-539, R-728, R-779, R-785, R-787, R-936, R-999, R-1146, R-1221, R-1270, R-1289, R-1395, R-1520, R-1580, R-1644, R-1672, R-1727, R-1767, R-1780, R-1781, R-1811
- **25**, only if walk also takes the static arguments, the conversions and the types that the checker wrote: R-387, R-513, R-587, R-589, R-591, R-612, R-616, R-705, R-716, R-717, R-833, R-843, R-919, R-1008, R-1018, R-1083, R-1182, R-1317, R-1318, R-1626, R-1682, R-1736, R-1770, R-1771, R-1840
- **4**, open which is right; the checker answers another way than walk: R-555, R-613, R-615, R-663
- **61**, stays: R-24, R-29, R-50, R-59, R-104, R-106, R-107, R-112, R-121, R-254, R-323, R-343, R-384, R-745, R-755, R-762, R-774, R-778, R-845, R-846, R-868, R-869, R-870, R-878, R-922, R-1020, R-1023, R-1027, R-1077, R-1085, R-1157, R-1164, R-1220, R-1236, R-1271, R-1272, R-1290, R-1291, R-1367, R-1393, R-1425, R-1427, R-1445, R-1450, R-1451, R-1462, R-1469, R-1505, R-1519, R-1532, R-1558, R-1588, R-1666, R-1704, R-1722, R-1723, R-1744, R-1798, R-1806, R-1807, R-1854

**The other direction.** In 70 rows the checker refuses or stops at a program that walk runs, and that is valid or that nobody has called wrong: checker 61, library 8, front end 1. By group: members 10, arity 6, where 6, numeral 5, reference 5, kind 4, libraryapi 4, branch 4, infer 4, single 3, export 2, untyped 2, overrule 2, tree 2, ordered 2, pattern 1, clash 1, hierarchy 1, scope 1, text 1, objexpr 1, constructor 1, unbuilt 1, library 1. The rows: R-77, R-78, R-307, R-405, R-482, R-546, R-661, R-682, R-683, R-694, R-712, R-714, R-769, R-805, R-813, R-817, R-835, R-1000, R-1007, R-1032, R-1048, R-1071, R-1072, R-1081, R-1093, R-1159, R-1233, R-1243, R-1273, R-1277, R-1282, R-1283, R-1294, R-1297, R-1301, R-1331, R-1362, R-1370, R-1407, R-1432, R-1448, R-1454, R-1480, R-1553, R-1569, R-1581, R-1624, R-1634, R-1655, R-1660, R-1670, R-1674, R-1713, R-1716, R-1737, R-1755, R-1760, R-1768, R-1769, R-1791, R-1805, R-1817, R-1825, R-1829, R-1830, R-1841, R-1846, R-1847, R-1849, R-1852.

A program of the row compiled on 31 December, and run where it compiles: 138 of the 165 (runs.tsv).
