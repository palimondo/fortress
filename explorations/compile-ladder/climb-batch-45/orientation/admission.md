<!-- The orientation workflow's admission, update mode, for the landing of climb batch 45 (code landed at 7d41dbca5d, record at 278c92e0f2): of the 103 FACTS and 3 POSITIONS entries that it added or changed, none alters the fortress-repo skill's orientation; where each entry belongs, why the five refusals of rung Q and the new silent defects get no line, the passages checked and kept with the programs that were run, and the notes for the skill writer, the quiz author and the next fix batch. -->

# Admission: climb batch 45

**Result.** No entry changes the orientation. No correction is admitted, no silent defect gets a line, and no passage is removed or rewritten.

- Each ledger row that the orientation cites is still open, and none of them changed in this landing.
- The two closest candidates are not admitted: rung Q's five refusals (F-650, F-651, F-652, F-662, F-594) and the compiled path's wrong choice at a branch of pairs (F-366, R-1796). Their reasons stand below the table.
- The landing does make sentences false in other parts of the skill. `record-landing/owed.md`, C206 to C219, names them. I add seven ("Outside the orientation").

## Inputs

- Base: `main` at `7feeadc54e`. The range is `486af1b525..HEAD`; the last update of the orientation was judged at `486af1b525`.
- The orientation, `.claude/skills/fortress-repo/references/revival-changes.md` (143 lines, 24,215 bytes), read whole, and the core. It last changed at `8fb3ca31a9`, before this landing.
- The 106 entries: a word diff of each one's line in `FACTS.md` and `POSITIONS.md` over the range. The entries that changed are exactly those of the launch message. New: F-646 to F-662.
- The rows. The orientation cites 13: R-14, R-342, R-405, R-416, R-774, R-777, R-893, R-918, R-923, R-1008, R-1313, R-1418, R-1425. All are `NEGATIVE-VERIFIED`, and the diff of the ledger over the range touches none of them. The landing closed 45 rows, and the orientation cites none of those. The entries cite 205 rows, 27 of them `FIXED`.
- The new rows, R-1749 to R-1798: each one's claim, and the whole row of each new defect that gives no error.
- The orientation cites none of the 106 entries. The rows and decisions that it shares with them: P-45, P-48, P-59, P-60, P-74, P-76, P-151, P-173; R-342, R-405, R-416, R-777, R-918, R-1418, R-1425. I read each of those passages against the changed entry.
- The orientation searched by the entries' subjects, in their own words: import, alias, getter, setter, receiver, covariant, variance, branch, throw, pair, `CHOOSE`, `GCD`, random, abort, atomic, `typecase`, coercion, override, `where`, varargs, api, parameter, field, shadow, undefined. It says nothing on imports, getters by name, variance, branches, random draws or `atomic`.
- `record-landing/owed.md`: C160 to C163, C206 to C222, C242, C243. `RECORD.md`: "Points to report" and "Revival changes, for the skill writer". `explorations/reviews/fortress-pretraining-quiz.md`, for the defaults.
- Runs, on the tree's own build (`Functionals.class` is of 03:44, as its source, the last file of the implementation that changed), one thread, private copies of the caches in the session's scratchpad. Six small programs, each under walk and compiled with `FORTRESS_LIBRARY=one`:

| Program | Walk | Compiled |
|---|---|---|
| `f(n, 7)`, `n: ZZ64`, for `f(a: ZZ64, b: ZZ64)` beside `f(a: ZZ64, b: ZZ32)` | the first | the first |
| `k(5)`, for `k(x: NN32)` beside `k(x: Any)` | the first | the first |
| `x = 0.1`, `x: RR32 = 0.1`; the type of `10^n`, `n: ZZ64`; `7 / i`, `i: ZZ32 = 3` | `true`; `ZZ32`; `7/3` | the same |
| `(s, 1, 2, 3) = (t, 1, 2, 3)`, equal strings built apart | `false` | `false` |
| `(a, b) = if c then (1, 2) else (3000000000, 4) end` | a `ZZ64` and a `ZZ32` | the same |
| `g((i, 2))`, `i: ZZ32`, for `g(x: Any)` beside `g(p: (ZZ64, ZZ64))` | the first | the first |
| `g(if c then (i, 2) else (3, i) end)` | the first | **the second**, no error (R-1796) |
| `M.meth()`, `meth(): RR64 = SUM[j <- 0#4] huge(j)` (the orientation's `:137`) | `IntegerOverflow` | 4.294967296E9 |
| `typecase p of (x, k: ZZ32) => ...` (`:85`) | 'typecase match failure!' when it runs | 'typcase match failure!' out of the code generator |
| `typecase p of (first, ZZ32) => ...` (`:85`) | 'first is undefined.' | the same |
| `area(k) = k + 1` in a trait below `area(k: ZZ32): ZZ32`, and an object below it (`:143`) | 'does not define an abstract method declared in type Shape' | accepted |
| `u(x) = x` at top level (`:143`) | not reached | 'Missing parameter type for x' |
| a getter `lucky` named without a receiver, beside a top-level `lucky` | 'a getter or a setter is named only through a receiver, as self.lucky.' | the same |

- Prior judgements reused where the landing changed only lines, words, names or measures: the last admission that judged the entry, 29's to 44b's. The parts got new section names on 25 December (`91fccf8516`); the table uses them.

**The test** is the brief's three homes, in order. A defect's home is its row; it gets one line in the orientation only if a worker in any area can hit it and it fails silently. A one-area correction's home is that area's part. A correction for every area needs evidence of the mistake.

## Every entry, admitted or not

"Lines only" means that only cited lines, a pointer or a commit moved. A row named "loud" refuses the program or stops the run with an error. All rows named are open.

| Entry | Home | Admitted | Reason |
|---|---|---|---|
| F-27 | `interpreter.md`, "Where walk departs from the rules about overloads"; R-1780, R-539, R-1573, R-1580 | no | Changed: walk refuses two methods whose overlap, covered by a third, lies in a tuple parameter beside another. Loud. |
| F-36 | `compiler.md`, "What the code generator does"; R-763, R-764 | no | Changed: a bound's types stand in the name in the order of their text. |
| F-53 | `compiler.md`, "The checker's time"; `gate.md`, "What it writes" | no | A measure: distance 0, count 0. |
| F-71 | `compiler.md`, "Traps of the compiled path" (`typecase`); R-1768, R-1294, R-1209 | no | Changed: the clause's name is typed element by element. R-1768 is refused. |
| F-73 | `compiler.md`, "The checker's gaps" ("Inference:"); R-507 | no | Changed: numerals in tuples meet position by position at a type parameter. `:111`'s rule, "the narrowest default that holds them all", applied to each position. |
| F-97 | `gate.md`, "The suite on the compiled path" (owed C219); R-747, R-1482 | no | Changed: one caches folder, and its measures. |
| F-106 | `compiler.md`, "Natives", already; R-368 | no | Changed: the generator's refusal names the method. |
| F-126 | `tests-writing.md`, "A test program", already; R-383 | no | Changed: the general rule, a functional method's name is taken. The core states it too. |
| F-128 | `interpreter.md`, "How walk evaluates a program"; R-387, R-513, R-1083, R-1770, R-652 | no | Changed: R-1770, a pair inside a pair. Loud. `:119` stays true. |
| F-137 | `interpreter.md`, "How walk evaluates a program"; R-509, R-706, R-1771 | no | Changed: R-1771 (below, silent defects). The rest is words. |
| F-140 | `compiler.md`, "The checker's gaps" ("Sizes:") and "The runtime"; R-387, R-1408 | no | Lines only. |
| F-158 | `library.md`, "The curator's decisions on the library" (`fill`), already | no | Changed: `fill` on an immutable array of a static size runs compiled (R-1720 `FIXED`). |
| F-173 | `specification.md`, "When the text and an implementation disagree"; R-1746, R-1700 and seven more | no | Changed: R-1746, the checker takes a call at the union of two types, against `:64`'s rule (P-48). The rule stands. |
| F-229 | `library.md`, "The curator's decisions on the library"; R-729 | no | Changed: `array1` and `array2` run at `()` (R-1738 `FIXED`). |
| F-232 | `compiler.md`, "Before an edit"; R-430 | no | A pointer to F-661. |
| F-235 | `compiler.md`, "Before an edit" (kept answers) | no | A pointer to F-648. |
| F-236 | `compiler.md`, "The checker's time" | no | Changed: a deleted source no longer turns the test red (R-1680 `FIXED`). |
| F-240 | `compiler.md`, "The checker's time" | no | A measure: 461 s and 624 s beside the suites. |
| F-252 | `interpreter.md`, "By which check walk judges a pair"; R-416, R-539, R-787, R-1446 | no | Words only. `:17` stays true. |
| F-256 | `compiler.md`, "The checker's gaps" ("A `where` clause's constraint."), a false sentence ("Outside the orientation", 1); R-1756, R-777, R-778, R-1238 | no | Changed: a function whose parameter type names a `where`-clause variable is refused where the clause has no trait constraint. Loud. `:79` (R-777) stays true. |
| F-275 | `interpreter.md`, "Where walk departs from the rules about overloads"; R-1767 | no | Changed: walk refuses a valid pair whose results are function types. Loud. |
| F-282 | `library.md`, "The api and its component" (owed C217); R-838, R-844, R-1772 | no | Changed: the export check matches a field by its accessors. |
| F-316 | none needed; `library.md`, "The curator's decisions on the library", if anywhere | no | Changed: `CHOOSE` on `ZZ` is 0 at a negative `n`, on both paths. The specification's rule, and no worker is on record with another. |
| F-340 | `compiler.md`, "What the code generator does" (owed C209) | no | Changed: an imported component's numeral is converted at its first use (R-1797). |
| F-341 | `interpreter.md`, "How walk evaluates a program"; R-1317, R-1451, R-1453, R-1771 | no | Changed: the numerals of a branch's tuples, and a `throw` beside them. The answer is what a worker expects, one type for each name. `:113`'s sentence on the four numbers stays true. |
| F-347 | `compiler.md`, "What the code generator does"; R-1754 | no | Changed: R-1754, a size parameter in the place's type. Loud. |
| F-348 | `compiler.md`, "What the code generator does" (owed C209) and `library.md` ("Outside the orientation", 2); R-1797, R-1751 | no | Changed: only the program's own component is initialized before `run`. One area. R-1797 stops a program for good (below). |
| F-354 | `compiler.md`, "Testing an edit here"; R-1610 | no | Changed: its order of declarations moved to F-661. |
| F-366 | the orientation, `:105`, already; `compiler.md`, "The checker's gaps" ("Inference:"); R-1796, R-1558, R-1705, R-528, R-1016, R-1059, R-1277 | no | Changed: its words, and R-1796 (below, silent defects). |
| F-370 | the orientation, `:143`, already; `compiler.md`, "The checker's gaps"; R-405, R-841, R-1032 | no | Changed: accessors take the api's types, also beside an array type (R-1658 `FIXED`). `:143` stays true. |
| F-376 | `compiler.md`, "What the code generator does"; R-307, R-538, R-699, R-1367, R-1568 | no | Changed: a result of an arrow or tuple type is cast. |
| F-378 | `compiler.md`, "Traps of the compiled path" (owed C210, C211); R-1056 | no | Changed: an object's one pair parameter and a parameter of type `()` run. |
| F-380 | `compiler.md`, "The checker's gaps" ("Inference:"); R-1713, R-1765, R-1769, R-559, R-353, R-1452 | no | Changed: the numerals of a join's tuples take one default for each position. Each open case is refused. |
| F-383 | `tests-writing.md`, "A refusal at load" | no | Lines only. |
| F-385 | `compiler.md`, "The runtime", already | no | A method's name only. |
| F-390 | `compiler.md`, "What the compiled path cannot compile yet"; R-1764, R-1792, R-1724, R-1726, R-1085, R-1086, R-1228 | no | Changed: two more varargs calls that die. Loud. |
| F-408 | `compiler.md`, "The checker's gaps" ("Overloads:"); R-1760, R-579, R-1286, R-1292, R-1582, R-1583 | no | Changed: its words, and R-1760, an `override` over an imported trait's method called as ambiguous. Loud. `:38` and `:119` stay true. |
| F-417 | the orientation, `:85`, already; `compiler.md`, "Traps of the compiled path"; R-1418, R-1747, R-964, R-1164, R-1301 | no | Changed: R-1747 under walk too. Loud. |
| F-429 | `compiler.md`, "The checker's gaps" ("Imports:"; "Outside the orientation", 3); R-1181, R-1775, R-1779, R-342, R-918, R-1425 and seven more | no | Changed: which import aliases bind. Loud. `:19` and `:32` stay true. |
| F-444 | `compiler.md`, "What each path has of its own", already; R-1257, R-1308, R-1310, R-1587, R-1675 | no | Lines only. |
| F-455 | `compiler.md`, "What the code generator does" | no | A pointer to F-661. |
| F-456 | `compiler.md`, "What the code generator does"; R-1369, R-1370 | no | Lines only. |
| F-469 | the orientation, `:143`, already; R-405 | no | A method's name only. |
| F-473 | `compiler.md`, "What the compiled path cannot compile yet"; R-1782, R-1717, R-1009, R-1420, R-1421 | no | Changed: such a reference can be returned (R-1422 `FIXED`); R-1782 dies. Loud. |
| F-483 | `compiler.md`, "The checker's gaps" ("Overloads:"); R-1048, R-1438, R-1544 | no | Lines only. |
| F-484 | `compiler.md`; `interpreter.md`, "What walk checks" | no | Lines only. |
| F-490 | `compiler.md`, "What each path has of its own"; R-1464, R-1741 | no | Lines only. |
| F-492 | `compiler.md`; R-288 | no | Lines only. |
| F-502 | `compiler.md`, "What the code generator does" | no | Lines only. |
| F-503 | `compiler.md`, "The checker's gaps" ("Inference:") | no | Lines only. |
| F-505 | `library.md`, "The curator's decisions on the library" (random draws; no part has a word on them); R-1469, R-1751 | no | Changed: an `atomic` block that runs again draws the same values (R-1471 `FIXED`). Only a program that draws and aborts meets it: three tests of the tree. |
| F-519 | `compiler.md`, "Before an edit" | no | Changed: each JVM holds its own library's rows. |
| F-521 | `compiler.md`, "What the code generator does", already; R-1483, R-1610 | no | Lines only. |
| F-536 | none needed | no | A measure of a probe. |
| F-538 | none needed | no | A measure: names are 70 % of the class bytes. |
| F-547 | the orientation, `:73`, already; `compiler.md`, "The checker's gaps" ("Sizes:"); R-1752, R-1753, R-1757, R-1538, R-1587, R-1588, R-1634, R-1716, R-1717 | no | Changed: three open rows on a coercion's clause and a `where`-clause variable (below, silent defects). `:73` stays true. |
| F-549 | `compiler.md`; R-763, R-764 | no | Lines only. |
| F-556 | `compiler.md`, "Before an edit" | no | Lines only. |
| F-557 | `compiler.md`, "What the code generator does" | no | Lines only. |
| F-558 | `compiler.md`, "Running" | no | Changed: the program's own component, by F-348. |
| F-561 | `compiler.md`, "What the code generator does", already | no | Changed: a member over `()` tests its value. |
| F-562 | `compiler.md`, "The checker's gaps" ("Inference:"); R-1700 | no | Lines only. |
| F-563 | `interpreter.md`, "What walk checks"; R-1513 | no | Lines only. |
| F-564 | `interpreter.md`, "How walk evaluates a program" (owed C216); R-1776, R-1271, R-1505, R-1509, R-1553, R-1558 | no | Changed: a functional method's one tuple parameter is not read as its elements. `:21` stays true: the two parameter lists are not equivalent. R-1776 dies at the call. |
| F-565 | `tests-writing.md`, "Where a test goes, and how it passes" | no | Lines only. |
| F-572 | `compiler.md`, "The checker's gaps" ("Overloads:"); R-1722 | no | Lines only. |
| F-574 | `compiler.md`, "Before an edit" | no | Lines only. |
| F-580 | `interpreter.md`, "What walk checks", already; the core, "Functional methods", already | no | Lines only. |
| F-582 | `library.md`, "Designing a change" ("A dotted method shadows ..."), already | no | Changed: a pointer to F-650 (R-1703 `FIXED`). |
| F-586 | `compiler.md`, "The checker's time" | no | Changed: two generic types alike but for names are one (R-1673 `FIXED`). |
| F-589 | `build-and-caches.md`, "The caches"; `compiler.md`, "Before an edit" and "Testing an edit here" (owed C215, C221); R-1242, R-1610, R-1748 | no | Changed: the compiler's switches are in an entry's name. The tools, not Fortress. |
| F-592 | `compiler.md`, "What the compiled path cannot compile yet" ("Outside the orientation", 4); R-404, R-538 | no | Words, and a pointer. `covariant` is future work (P-62). |
| F-593 | `compiler.md`, "The runtime" | no | Lines only. |
| F-594 | `specification.md`; `compiler.md`, as F-592; R-850, R-1621 | no | Changed: both paths refuse a variance on every static parameter but a trait's (R-1712 `FIXED`). Rung Q's, below. |
| F-602 | `compiler.md`, "Before an edit"; R-387 | no | Lines only. |
| F-603 | `compiler.md`, "What the code generator does"; R-1749, R-537, R-1212, R-1437 | no | Changed: an operator with a slash runs (R-1636 `FIXED`); R-1749 stops the code generator. |
| F-606 | `library.md`, "Designing a change"; `compiler.md`, "Before an edit"; R-1001, R-1639 | no | Changed: the export check and the variance check ask the predicate. |
| F-611 | `tests-writing.md`, "A test program"; R-1659 | no | Changed: its limits moved to F-662. The message names the cause, as 42d judged. |
| F-612 | `library.md`, "The api and its component" (owed C218); R-841, R-1732 | no | Changed: the types of a clause match in any order (R-1733 `FIXED`). |
| F-623 | `build-and-caches.md`, "After an edit" and the paragraph after its table; the core, "When you run something" (owed C206 to C208) | no | Changed: `ant compileAll` removes a deleted source's classes. The tools, not Fortress. |
| F-636 | `compiler.md`, "What the code generator does"; R-1310, R-1708, R-1764 | no | Changed: `()` parameters run (R-1706, R-1709, R-1710 `FIXED`). |
| F-638 | `tests-writing.md`, "A test program" ("Outside the orientation", 5) | no | A pointer to F-650. |
| F-640 | `compiler.md`, "What the code generator does"; R-1765 | no | Changed: which results are cast. |
| F-642 | `compiler.md`, "What the code generator does" | no | Changed: the run time's tables by the library in use (R-1739 `FIXED`). |
| F-643 | `library.md`, "The api and its component"; R-841 | no | Changed: a compound api is accepted, and `fortress api` writes no `run` (R-1734, R-1227 `FIXED`). |
| F-645 | `compiler.md`, "The runtime" | no | Lines only. |
| F-646 | `compiler.md`, "Before an edit"; R-1750 | no | New: a compiled name has one reader and one writer. |
| F-647 | `compiler.md`, "The runtime" | no | New: a compiled task begins and ends in one place. |
| F-648 | `compiler.md`, "Before an edit" (kept answers) | no | New: the kind environment counts its own reads. |
| F-649 | `library.md`, "The api and its component"; R-320 | no | New: which api names a type that two exported apis hold. |
| F-650 | `tests-writing.md`, "A test program" ("Outside the orientation", 5) | no | New. Rung Q's, below. |
| F-651 | none needed: the message names the cause | no | New. Rung Q's, below. |
| F-652 | none needed: the message names the cause | no | New. Rung Q's, below. |
| F-653 | `compiler.md`, "The `fortress` commands"; R-1034, R-1783 to R-1790, each its own row | no | New: what `fortress api` writes. A tool. |
| F-654 | `interpreter.md`, "Where a fix of walk belongs" | no | New: walk's made names hold no folder. |
| F-655 | `compiler.md`, "Running" | no | New: a run costs more with each jar in its caches folder. A measure. |
| F-656 | `compiler.md`, "Natives" | no | New: one test class holds the integer helpers. |
| F-657 | `compiler.md`, "Before an edit"; R-1763 | no | New: two expressions of one text are equal nodes. |
| F-658 | `compiler.md`, "What the code generator does" | no | New: how a union's coercion is written. |
| F-659 | `interpreter.md`, "How walk evaluates a program"; `compiler.md`, "Imports:"; R-1147, R-1181, R-1777 to R-1779 | no | New: walk reads an imported name as its api's. It brings walk to what a worker expects. |
| F-660 | the core, "Juxtaposition is an operator", already; R-91 | no | New: `n(3)` for a field `n: ZZ32 = 4` is 12 under walk, as compiled. |
| F-661 | `compiler.md`, "Before an edit"; R-918 | no | New: one order of declarations by place. `:32` stays true. |
| F-662 | none needed; R-1774 | no | New: two parameters of one name are refused, as in Java and Scala. |
| P-32 | `records.md`, "Reading the record", already; the coordinator's boot | no | Words: `INDEX.md` is searched, not read whole. |
| P-58 | `compiler.md`, "Natives", already | no | Cut: the parse's rewrite. |
| P-194 | none needed until the compact names are built | no | Changed: the measure, 70 % and 61 %. |

## Rung Q's refusals (`owed.md`, C220)

`owed.md` proposes one passage of the orientation on what both paths refuse since rung Q. I judged each against home 3:

| The refusal | The default that a worker holds | Why it is not admitted |
|---|---|---|
| A getter or a setter named without a receiver, `v` for `self.v` (F-650) | Scala's and Swift's: the bare name works in the type's body | The default is wrong, but the message names the remedy: 'is named only through a receiver, as self.v.' No failure of a worker is on record. |
| Two parameters of one name (F-662) | Java's and Scala's, which refuse it | The default is right. |
| A size or `bool` parameter where a type stands (F-651) | None that writes it | 'it is a nat parameter, and only a type or a type parameter can stand here.' |
| A variance on any static parameter but a trait's (F-594) | The pretraining quiz's `:57` and `:250`: no variance at the declaration | No worker writes one. |
| A member with the name of its type's own size parameter (F-652) | `object S[\nat n\](n: ZZ32)` is valid | 'Member n is already declared at ..., as a static parameter of its type.' No failure on record. |

- **The tree shows no such mistake.** Rung Q ran name binding over the library, the tests, the demos and the model programs. None that was accepted before is refused now, except the tests of the rules (`RECORD.md`, Q.point.1).
- **The same judgement stood twice:** 42d on F-611 and 44b on F-638, whose messages name the cause too.
- **What was silent is closed.** Before rung Q, a getter's bare name beside a top-level variable gave that variable's value with no error, compiled (R-1703, `FIXED` by `e8f82b5ace`).
- F-650 with F-638 is the one to look at again, if a worker is seen to lose time on it.

## The new silent defects

The landing's entries name seven open rows whose program gives no error, or no word of what went wrong. R-1798, a new row that no entry names, is the eighth. None gets a line: each needs one rare shape, which a worker does not come upon in just any area.

| Row | Path | What it needs |
|---|---|---|
| R-1796 (F-366) | compiled | an overload over a pair beside one over `Any`, called with a branch of pairs that holds a numeral beside a typed value. Run above. |
| R-1797 (F-348) | compiled | an imported component whose own numeral coercion forks a task, at two threads or more. The program never ends. |
| R-1798 | walk | a numeral's coercion that writes to other variables, first reached in an `atomic` block that throws |
| R-1751 (F-348, F-505) | compiled | a top-level initialiser with effects, first read in an `atomic` block that is abandoned |
| R-1752 (F-547) | compiled | a generic coercion with a trait constraint in its own `where` clause |
| R-1757 (F-547) | walk | a function whose size condition names a variable of its `where` clause |
| R-1771 (F-137, F-341) | walk | two pairs of numerals at one type parameter, neither with the widest at both places. The values are right, one type is not. |
| R-1746 (F-173) | compiled | a call that passes a function beside a value that its result type does not hold. The checker takes it at the union of the two types. What it should get waits for the curator's answer to R-1700. |

The rows of `fortress api` (R-1783 to R-1790, F-653) are loud: the tool dies, or the parser or the export check refuses the api that it wrote.

R-1752 and R-1757 stand near the orientation's list of silent defects at `:75-79`. That list names forms that library code uses, conditional extension and a method's constraint, and these two are not such.

## Passages to remove or rewrite

None.

## Passages checked and kept

Line numbers are those of `revival-changes.md` at `7feeadc54e`.

- **`:11`, the compiler's prelude.** It declares no `QQ`, no `Index`, no `=` over `Any`, and `/` only at `RR64`. True. The new gap, no `abort` (R-1795), belongs to `compiler.md`'s list, to which the passage points.
- **`:15`, "The most specific declaration runs"** (F-408, F-661). R-1796 departs from it. True as the rule.
- **`:17`, exclusion over the whole tuple** (F-27, F-252). True.
- **`:19`, a top-level function beside a functional method** (F-429; R-1425, open). True.
- **`:21-24`, duplicates** (F-564). `m(self, p: (ZZ32, ZZ32))` and `m(self, a: ZZ32, b: ZZ32)` are two declarations, so the passage does not speak of them. True.
- **`:26-32`, the Meet Rule** (F-429, F-661; R-342 and R-918, open and unchanged). A switch is now part of an entry's name (F-589), which changes nothing in R-342. True.
- **`:36`** (F-252; R-416, open). True.
- **`:38`, `override`** (F-408). R-1760 is a loud departure. True as the rule.
- **`:40`, bodies that cover an abstract method** (F-27, F-564). R-1776 and R-1781 depart from it. True as the rule.
- **`:64`, a type parameter that a call does not fix** (F-137, F-173). R-1746 departs from it. True as the rule.
- **`:68-79`, `where` clauses** (F-256, F-547; R-774, R-777, R-1313, open and unchanged). True.
- **`:85`, the names of a `typecase` arm** (F-417; R-1418, open). Both cases run above. True.
- **`:87-105`, numerals beside a value and without one** (F-73, F-341, F-366, F-380). Run above. True.
- **`:109-113`, the places, the default and the coercion's four numbers** (F-340, F-341, F-347). True. The passage does not say when a conversion runs, so F-348 makes nothing of it false.
- **`:115`, the fold with `CHOOSE`** (F-316). `CHOOSE` at a negative `n` gives 0 at run time now, as the fold does. True.
- **`:119`, declared coercions and promotion** (F-73, F-128, F-408). "none is more specific" covers F-408's cases, where P-60's tie or an `override` decides. True.
- **`:137`, where walk sums in another type** (F-137; R-1008, open). Run above. True.
- **`:143`, "Write every parameter type"** (F-370, F-469; R-405, open). Three of its cases run above. True. It is a passage of one area's detail, and it keeps its place, as 44b's judgement left it: a candidate for the next consolidation.

## Outside the orientation

For the skill writer. `owed.md`, C206 to C219, gives the passages of the other parts that the landing makes false, and C221 and C222 two new notes. C220 is declined here. I add these:

1. `compiler.md`, "The checker's gaps", "A `where` clause's constraint.": "A `where`-clause variable is a static parameter of the function's arrow type, inferred at the call" holds only where the clause has a trait constraint. Without one, each call of a function whose parameter type names the variable is refused (F-256, R-1756). The list of what the checker does not check lacks a coercion's own clause: its trait constraint is not read (R-1752), and its variable gets no value (R-1753).
2. `library.md`, "The curator's decisions on the library", the bullet on a program's own number type: "The compiled path computes it when the class loads" holds before `run()` for the program's own component alone. An imported component's is computed at its first use inside `run()` (F-348). It is C209's change, at a second place.
3. `compiler.md`, "The checker's gaps", "Imports:": no part speaks of an import's alias. One of a type binds on both paths. One of a variable or an operator binds nothing (R-1181). One of a function, or of an object with parameters, binds under walk, and the compiled call dies (R-1775). The function's own name stays bound beside it (R-1779) (F-429, F-659).
4. `compiler.md`, "What the compiled path cannot compile yet": no part names `covariant`. The modifier is future work (P-62), the compiled call dies (R-404, F-592), and both paths refuse it anywhere but on a trait's static parameter (F-594).
5. `tests-writing.md`, "A test program": one bullet, that a type's body names a getter, a setter, an inherited field and a trait's own field as `self.v`, and an object its own field by the bare name (F-638, F-650). The other four of rung Q's refusals need no words.
6. `interpreter.md`, "Where walk departs from the rules about overloads", the list of what walk refuses and the rules accept: R-1767 (F-275) and R-1780 (F-27).
7. `compiler.md`, "The compiler's prelude, until the switch-over", its list of limits: no `abort` (R-1795).

For the quiz author, `regression/key.md`:

- **Case 16 (`:270`), its Scope.** "On the compiled path the place's value is made once, when the class loads (P-176, F-347), so a body that raises stops the program before `run()`" holds for a place in the program's own component. The case's place is one, so its answers stand. The words "in the program's own component" belong there (F-348).
- No case asks what the landing changed, no row that the key names was closed by it, and nothing admitted here needs a new case.

For the record, not changed here: nothing.

## Rows for the next fix batch

No line of the orientation is added, so none is owed for one. Two of the silent rows are worth the next batch's first place, and `PLAN.md` has both on phase 4's lines: R-1797, a program that never ends, first on the code generator's line, and R-1796, a wrong declaration without an error, on the checker's.
