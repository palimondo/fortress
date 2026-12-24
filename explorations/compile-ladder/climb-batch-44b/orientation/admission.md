<!-- The orientation workflow's admission, update mode, for the landings of climb batches 43, 44 and 44b (record landed at 2d71134ded): which of the 169 FACTS and 12 POSITIONS entries that they added or changed alter the fortress-repo skill's orientation (two admitted corrections, what counts as a value beside a numeral, P-173, and what `=` answers for two numbers that no type takes both, P-165; three silent defects' lines removed with their rows, R-1628, R-1017 and R-1661), where each other entry belongs, the four passages rewritten with their new words, the passages checked and kept, and the notes for the skill writer, the quiz author and the record. -->

# Admission: climb batches 43, 44 and 44b

**Result.** Four passages change, all in "Numbers". Three silent defects' lines go, because their rows are closed: R-1628, R-1017 and R-1661. Two corrections are admitted, both decisions of the curator:

- A value counts as beside a numeral only where the declaration takes both at one type (P-173).
- Two numbers that no type takes both compare by their exact values (P-165).

No new silent defect's line is admitted. The part gets shorter by about 320 characters.

## Inputs

- Base: `main` at `486af1b525`, after the record landing (`2d71134ded`) and its routing. The range is `a45ec22ded..HEAD`. The landings are `c6a052e766` (climb batch 43), climb batch 44, and `8e093244db` (climb batch 44b).
- The orientation, `.claude/skills/fortress-repo/references/revival-changes.md` (141 lines, 23,318 bytes), read whole with the core. It last changed at `3b073a3455` (2026-12-22), before these landings.
- The 181 entries: a word diff of each one's line in `FACTS.md` and `POSITIONS.md` between `a45ec22de` and `HEAD`. The list equals the entries that changed. New: F-623 to F-645, P-210 and P-211. Three entries are gone, merged: F-17 into F-589, F-583 into F-630, F-620 into F-444.
- The rows. Of the orientation's 16, three are closed: R-1017, R-1628 and R-1661, each "fixed `82a6177fb`". The other 13 are open: R-14, R-342, R-405, R-416, R-774, R-777, R-893, R-918, R-923, R-1008, R-1313, R-1418, R-1425. The entries cite 261 rows, 26 of them `FIXED`, and the orientation cites none of those 26.
- The orientation's citations of the entries: `:58` and `:113` (P-171), `:77` (F-255), `:87`, `:103` and `:113` (P-173), `:125` and `:127` (P-165). It cites no other entry of the list.
- The orientation searched by the entries' subjects, in their own words: numeral, default, beside, coercion, promotes, power, shift, `=`, `SEQV`, `assert`, `Any`, `Number`, quotient, fold, override, varargs, tuple, `typecase`, field, getter, setter, method, shadows, api, export, `where`, conditional, size, static parameter, generic, instance, cache, link, run.
- `climb-batch-44b/record-landing/owed.md`, C266 to C327, and the three records' "Revival changes, for the skill writer". `owed.md` names seven passages of the orientation (C284 to C290) and one new note (C291). Each is judged below.
- Runs, on the tree's own build (`ProjectFortress/build`, no source newer), one thread, private copies of the caches in the session's scratchpad. Three programs, each under walk and compiled with `FORTRESS_LIBRARY=one`. **The two paths gave the same answer at every line:**

| Expression | Answer |
|---|---|
| `f(n, 7)`, `n: ZZ64`, for `f(a: ZZ64, b: ZZ64)` beside `f(a: ZZ64, b: ZZ32)` | the first |
| `x = 0.1`, `x: RR32 = 0.1` | `true` |
| `g(5)`, for `g[\T\](x: T)` beside `g(x: NN32)` | the second |
| `h(n, 5)`, for `h(a: Any, b: Any)` beside `h(a: ZZ64, b: ZZ32)` | the second |
| `n SEQV 7`, `n: ZZ64 = 7` | `true` |
| the 7 of `two(n, 7)`, for `two(a: Any, b: Any)` alone | a `ZZ64` |
| the type of `10^m`, `m: ZZ64 = 2` | `ZZ32` |
| `x / 10^m`, `x: RR64 = 1.5` | 0.015 |
| `b = 300`, `b: ZZ8` | `false` |
| `i = u`, `i: ZZ32 = 1`, `u: NN32 = 1`; the same for a `ZZ8` and an `NN8` | `true` |
| `n = r`, `n: ZZ64 = 7`, `r: RR64 = 7.0` | `true` |
| `p = q`, `p: ZZ64` 2^53 + 1, `q: RR64` 2^53 | `false` |
| `p.asRR64 = q` | `true` |
| `a = 3` and `a = l`, for `a: Any` holding the `ZZ64` 3 and `l: RR64 = 3.0` | `true` |
| `assert(n, 3, msg)`, `n: NN32 = 3` | passes |
| `k(1, 2)`, for `k(p: Any)` beside `k(a: NN32, b: NN32)` | the first (R-1558, R-1705) |

- Prior judgements reused, where the landing changed only lines, words, names or measures: the last admission that judged the entry, 36's to 42d's.

**The test** is the brief's three homes, in order. A defect's home is its row; it gets one line in the orientation only if a worker in any area can hit it and it fails silently. A one-area correction's home is that area's part. A correction for every area needs evidence of the mistake.

## The admitted corrections

### 1. What counts as a value beside a numeral (P-173)

- **The default that a worker holds.** The orientation's own rule 1, read to the letter: every value of the call gives the numeral its type, "in every call, for operators and functions alike". So the 10 of `10^n` is a `ZZ64` for `n: ZZ64`.
- **The correction.** A value counts only where the declaration takes both at one type. This is the curator's answer to review-queue item 715. A power takes an exponent of any integer type, so the 10 keeps its default, `ZZ32`.
- **The mistake that it prevents.** A worker who repairs walk, the checker or the library makes `10^n` a `ZZ64`. Then valid programs are refused.
- **The evidence, a failure on record.** The revival's agents built rule 1 to the letter first (`perf-probes/generic-equals/REPORT.md`, sections 1, 4 and 14). `x / 10^n` was refused for an `RR64` `x`, and `10^b` overflowed for a `ZZ8` `b` of 5. The team's test `formatTest` failed, and two of the team's lines in `Library/Format.fss` (`:95`, `:97`) were changed for it. The form that landed has the condition and gives the team's lines back.
- **The section that it changes:** "Numbers" (passage 2). Passage 2 also takes the rule's other half, that `n SEQV 7` is `true`. There the declaration takes both at one type, `Any`, so rule 1 holds. Bullet 2 of the passage says otherwise unless it names the case.

### 2. What `=` answers for two numbers that no type takes both (P-165)

- **The default that a worker holds.** No type takes both a `ZZ64` and an `RR64`, so nothing converts, and `n = x` is refused, as `n + x` is, or is `false` by `SEQV`. The orientation teaches the `false` today (`:51-53`, `:127`). Java converts the `long`, and rounds.
- **The correction.** `=` compares the two by their exact values: 7 equals 7.0, and 2^53 + 1 does not equal the float 2^53.
- **The mistake that it prevents.** A worker writes `n.asRR64 = x`, as the orientation tells him today. It rounds, so it is `true` for 2^53 + 1 and 2^53, with no message (the runs above). Or he pins `false` for equal numbers in a test.
- **The evidence.**
  - The regression quiz, case 14 (a): its key expects `count.asRR64 = limit`, and `count = limit` as `false` for 3 and 3.0.
  - A failure on record: the general `=` that agents wrote answered `false` for a `ZZ32` 1 and an `NN32` 1, with no error, from 7 November to 23 December (R-1661; P-165).
  - A second one: with `false` for the pairs that no type takes both, a compiled generic Euclid raised `DivisionByZero` at `ZZ64` and `ZZ32` (`compile-ladder/rung-numeral-beside-value-generic-equals/SKEPTIC.md:51-82`).
- **The section that it changes:** "Numbers" (passage 4).

## Every entry, admitted or not

"As before" means the home that an earlier admission gave, the change being in lines, words, names or a measure only. A row named "loud" refuses the program or stops the run with an error.

| Entry | Home | Admitted | Reason |
|---|---|---|---|
| F-22 | `build-and-caches.md`, "Name resolution"; R-320, R-1685 | no | Changed: the linker's map lets two components implement one api. The refusal without it is loud. |
| F-25 | `compiler.md`, "The runtime" | no | Changed: the class loader makes one class at a time, under one lock. |
| F-27 | `interpreter.md`, "What walk checks" (C278); R-1573, R-1580, R-539 | no | Changed: a function without parameters beside one of a lone `Any` is read too. It brings walk to the core's Return Type Rule. |
| F-36 | `compiler.md`, "What the code generator does"; R-763, R-764 | no | Changed: which kinds of static argument run. The `bool` case is loud. |
| F-37 | `compiler.md`, "Traps of the compiled path" | no | Cut only. |
| F-50 | `compiler.md`, "What the compiled path cannot compile yet"; R-1212, R-537, R-400 | no | Changed: two generic arms stop the code generator only where their static parameters share a name. Loud. |
| F-53 | `compiler.md`, "The checker's time"; `gate.md`, "What it writes" | no | A measure: distance 0, count 0. |
| F-57 | `library.md`, "Designing a change" | no | Changed: `x.zero` and `x.one` run compiled at every built-in number type (R-1602 `FIXED`). |
| F-71 | `compiler.md`, "Traps of the compiled path" (`typecase`); R-1718, R-1294, R-1209 | no | Changed: the type of a clause's name. R-1718 is refused. |
| F-73 | `compiler.md`, "The checker's gaps" ("Inference:"); R-507 | no | Changed: a numeral at a tie reads at its default, as under walk. |
| F-75 | `compiler.md`, "The checker's gaps" ("The Return Type Rule:"); R-1048 | no | As before. |
| F-78 | `compiler.md`, "The checker's gaps" ("Inference:"); R-507, R-559 | no | A file's name only. |
| F-88 | `compiler.md`, "The checker's gaps" ("Inheritance:"); the orientation, `:38`, already | no | Changed: how the checker compares the parameter lists of an `override`. |
| F-97 | `gate.md`, "The suite on the compiled path"; R-747, R-1482 | no | Changed: how step 7 runs, and its measures. |
| F-100 | `build-and-caches.md`, "Building", already | no | Changed: why the build empties the caches. |
| F-101 | `tests-running.md`, "One test, or a few" | no | Changed: what `harness-one.sh` makes again. |
| F-106 | `compiler.md`, "Natives"; R-368, R-1250 | no | Cut only. |
| F-113 | `tests-running.md`, "The switches that the harness reads" | no | Changed: the run step reads the property in `JAVA_FLAGS` too (R-1618 `FIXED`). |
| F-117 | `compiler.md`, "The runtime" | no | Changed: a mutable local of arrow type runs (R-1637 `FIXED`). |
| F-118 | `compiler.md`, "What the code generator does" | no | A pointer. |
| F-119 | the orientation, `:26-30`, already; `library.md`; R-1342 | no | Cited lines only. |
| F-129 | `compiler.md`, "The runtime"; R-408, R-414, R-416 | no | Changed: pointers to F-456 and F-624. |
| F-131 | the orientation, `:83`, `:117` and passage 4; `library.md`, "The curator's decisions on the library" | no | Changed: two number types compare by P-165's rule. It says what F-622 says, which grounds passage 4. |
| F-133 | `library.md`, "The curator's decisions on the library" (ranges); R-339, R-479, R-481, R-514, R-661, R-1474 | no | Changed: `SUFFIX_SUM` dies compiled (R-339). Loud. |
| F-134 | `compiler.md`, "Traps of the compiled path" (`typecase`); R-498 | no | Changed: R-1067 is `FIXED`; the name's type moved to F-639. |
| F-138 | `library.md`, "Designing a change"; R-442 | no | Changed: step 7 runs its tests. |
| F-139 | `compiler.md`, "Traps of the compiled path" (the prelude's `RR32`, C271); R-387, R-528, R-529 | no | Changed: an `RR32` with a numeral answers an `RR32`. The orientation's rule 1 gives it. |
| F-140 | `compiler.md`, "The checker's gaps" ("Sizes:") and "The runtime" (C270); R-387, R-1408 | no | Changed: the loader refuses an instance at a size that it cannot compute (R-1631 `FIXED`). |
| F-147 | `interpreter.md`, "What walk checks" (C281); the orientation, `:38`, already; R-693, R-1214, R-1291, R-1727 | no | Changed: walk refuses an `override` whose return type does not fit, and `override m(x: Any)` overrides a method of any number of parameters. `:38` says both: "must be a subtype", and strictly narrower parameter types. |
| F-151 | `library.md`, "The curator's decisions on the library" | no | Changed: its test runs on both paths. |
| F-158 | `library.md`, "The curator's decisions on the library" (`fill`); R-1720 | no | Changed: `fill` on an immutable array of a static size dies compiled. Loud. |
| F-171 | `specification.md`; R-407, R-487, R-489, R-490, R-546 | no | Cut only. |
| F-173 | `specification.md`; R-1700 (review-queue item 717) and seven more | no | Changed: the inference chapter states the numeral's rule (F-599). |
| F-174 | `specification.md`, "When the text and an implementation disagree"; R-1212, R-537, R-539 | no | Changed: which sets each path fails. |
| F-181 | `compiler.md`, "What the compiled path cannot compile yet" (C269); R-1742, R-1743, R-867, R-774 | no | Changed: two calls that a type's own `where` variable breaks. Loud. |
| F-229 | `library.md`; R-1738, R-729 | no | Changed: the witness of the array factories. |
| F-232 | `compiler.md`, "Before an edit"; R-430 | no | Changed: an inference variable's hash is its number. |
| F-236 | `build-and-caches.md`, "Two layers of code", already; R-1680 | no | Changed: the test fails until `ant clean` after a deleted source. |
| F-237 | `compiler.md`, "The checker's gaps"; R-776 | no | Changed: which of two nested errors is reported. |
| F-240 | `compiler.md`, "The checker's time" (C275) | no | A measure: 502 s and 648 s beside the suites, 106 s and 160 s away from them. |
| F-250 | `compiler.md`, "The checker's gaps" ("A `where` clause's constraint:"); R-1212, R-1389, R-1395 | no | Changed: such a pair runs where the names differ. |
| F-255 | the orientation, `:77`, already; `compiler.md`, "The checker's gaps" ("Conditional extension:"); R-1740 | no | Changed: R-1740 (see F-443). `:77` stays true: a clause that binds a variable or holds another constraint is read as an unconditional parent. |
| F-257 | `interpreter.md`, "What walk checks"; R-539, R-779, R-1270 | no | A pointer to F-641. |
| F-264 | `library.md`; R-1356 | no | Cited lines only. |
| F-273 | `specification.md`; R-538 | no | Words only. |
| F-280 | `tests-writing.md`, "A test program" (C292); R-807 | no | Changed: `assert(x, y)` and `=/=` compare two numbers of the library by value. It follows from passage 4. |
| F-283 | `tests-running.md`, "Outside the gate"; R-817, R-986 | no | Changed: the gate runs the 52 demos. |
| F-294 | `library.md`, "Designing a change" (the export check); R-834, R-838, R-841, R-844, R-1348 | no | Words only. |
| F-298 | `compiler.md`, "Natives"; R-845, R-849, R-865, R-883, R-884 | no | Changed: `fortress parse` never rewrites a native's body (R-882 `FIXED`). |
| F-309 | `compiler.md`, "Natives" | no | Changed: a Java class is read once for each command. |
| F-314 | `interpreter.md` and `compiler.md`, "Natives"; R-75 | no | As before. |
| F-324 | the orientation, "Numbers", as the ground of passage 4; `library.md` | **ground of a passage rewritten** | Changed: the library declares no `=` between two number types. The passage's silent defect says that it does. |
| F-333 | `library.md`; `compiler.md`, "The runtime"; R-466 | no | As before. |
| F-334 | `compiler.md`, "Before an edit" | no | As before. |
| F-339 | the orientation, `:113`, already; `compiler.md`, "The checker's gaps"; R-1699, R-1737, R-1375, R-1443, R-1452, R-1456 | no | Changed: two refusals of a folded quotient. R-1737's silent half, `n SEQV 14/2`, is one rare shape: no line. |
| F-341 | `interpreter.md`, "How walk evaluates a program"; R-1317, R-1451, R-1453 | no | Changed: its departure beside a typed value is gone. |
| F-342 | `compiler.md`, "The checker's gaps" ("Inference:"); R-1406, R-1449 | no | Changed as F-341. |
| F-345 | `specification.md` | no | Words only. |
| F-347 | `compiler.md`, "What the code generator does"; `build-and-caches.md`, "After an edit of the library" | no | Changed: a numeral's constant comes from the facts of F-630 (R-1611, R-1576, R-1540 `FIXED`). |
| F-349 | `interpreter.md`, "How walk evaluates a program" | no | Changed: which of walk's two numeral rules runs first. |
| F-354 | `compiler.md`, "Testing an edit here"; R-918, R-1610 | no | Changed: what decides a compile's bytes. |
| F-356 | `compiler.md`, "The runtime" | no | As before. |
| F-365 | `compiler.md`, "The checker's gaps" ("Inference:"); R-1009, R-1010, R-1012, R-1013 | no | A function's name only. |
| F-366 | the orientation, "Numbers", as the ground of passage 3; R-1558, R-1705, R-1277, R-1016, R-1059, R-528 | **ground of a line removed** | Changed: `g(5)` runs `g(x: NN32)` beside `g[\T\](x: T)`. Its silent departure, two numerals beside a lone parameter of type `Any` (R-1558, R-1705), needs one rare set of overloads: no line. |
| F-373 | `compiler.md`, "The runtime"; R-322 | no | As before. |
| F-377 | `compiler.md`, "What the code generator does" | no | Changed: which arms are cast (R-1070 `FIXED`). |
| F-378 | `compiler.md`, "What the code generator does"; R-1055, R-1056 | no | A pointer to F-636. |
| F-380 | `compiler.md`, "The checker's gaps" ("Inference:"); R-1701, R-1713 (review-queue item 718), R-1714, R-1715 | no | Changed: the tuples among a join's results. Each open case is refused or dies. |
| F-381 | `compiler.md`, "The `fortress` commands" | no | Changed: the scripts follow the property too. |
| F-383 | `tests-writing.md`, "Where a test goes, and how it passes" | no | As before. |
| F-390 | `compiler.md`, "What the compiled path cannot compile yet"; R-1726, R-1724, R-1085, R-1086, R-1228 | no | Changed: R-1726 runs the less specific of two varargs functions, silently. Compiled only, one shape: no line (see F-443). |
| F-392 | `compiler.md`, "What the code generator does"; R-1093, R-1742 | no | Changed: which bound a call on a type variable goes to. |
| F-400 | `compiler.md`, "What the compiled path cannot compile yet" (C269); R-1106, R-1230, R-1725, R-1729 | no | Changed: the bridge to an `override` of one parameter. R-1729 as F-443. |
| F-408 | `compiler.md`, "The checker's gaps" ("Overloads:"); R-579, R-1286, R-1292, R-1582, R-1583 | no | Names and lines only. |
| F-417 | the orientation, `:85`, already; `compiler.md`, "Traps of the compiled path"; R-1418, R-964, R-1164, R-1301 | no | Changed: a pattern with a name of its own before it. `:85` stays true. |
| F-421 | `library.md`, "Designing a change" | no | Changed: an operation of two arguments whose only body stands in a trait converts no first argument, so each integer type declares its own. A rule for one area. |
| F-432 | `interpreter.md`, "What walk checks" | no | As before. |
| F-435 | `interpreter.md`, "What walk checks" (C278); R-735, R-1268 to R-1270, R-1289, R-1579, R-1647 | no | Changed: varargs methods and `m(x: Any)` are read (R-1514, R-1650, R-1651 `FIXED`). |
| F-437 | `compiler.md`; R-1255 | no | As before. |
| F-443 | `compiler.md`, "What the two paths share" (the dispatch bullet, beside R-1464); R-1688, R-1726, R-1729, R-1740, R-1741 | no | Changed: five more rows by which a compiled call runs a less specific or a replaced declaration, silently. Each needs one rare shape: a bound narrowed below; two varargs functions; an `override` over `Any` beside a narrower method; a conditional parent of a later supertrait; a `comprises` clause with a `where` variable. No worker in any area hits one, as 42d's admission judged of R-1444 and R-1307: no line. |
| F-444 | `compiler.md`, "What the two paths share" (C267); R-1257, R-1308, R-1310, R-1587, R-1675 | no | Changed: a compiled call reaches the declarations of every component that the caller imports, functional methods and generic ones too. It brings the compiled path to `:15`. |
| F-449 | `build-and-caches.md`, "The library order", already; R-537 | no | Changed: a deleted jar is made again (R-757 `FIXED`). |
| F-451 | `compiler.md`, "The runtime" | no | As before. |
| F-456 | `compiler.md`, "What the code generator does"; R-1369, R-1370 | no | As before. |
| F-473 | `compiler.md`, "What the compiled path cannot compile yet"; R-1717, R-1009, R-1420 to R-1422 | no | Changed: a written reference to an overloaded name dies. Loud. |
| F-479 | the orientation, `:26-32`, already; R-918 | no | As before. |
| F-482 | `compiler.md`, "What the code generator does"; R-1430 | no | As before. |
| F-483 | `compiler.md`, "The checker's gaps" ("Overloads:"); R-1048, R-1438, R-1544 | no | Changed: a lone `Any` beside a varargs method is grouped too. |
| F-484 | `compiler.md`; `interpreter.md`, "What walk checks" | no | As before. |
| F-490 | `compiler.md`, "What the two paths share"; R-1464, R-1741 | no | Changed: the bounds by which a class's dispatch compares. |
| F-492 | `compiler.md`; R-288 | no | As before. |
| F-493 | `compiler.md`, "The checker's gaps" (C274) | no | Changed: R-1468 is `FIXED`. |
| F-502 | `compiler.md`, "What the code generator does" | no | As before. |
| F-503 | `compiler.md`, "The checker's gaps" ("Inference:") | no | As before. |
| F-510 | the orientation, `:129`, already; `library.md`; R-53, R-1356, R-1467 | no | Cited lines only. |
| F-512 | `compiler.md`, "The runtime" | no | As before. |
| F-513 | `compiler.md`, "The runtime" | no | As before. |
| F-521 | `compiler.md`, "The runtime"; R-1483, R-1610 | no | Changed: how long the frames' registry keeps a class. |
| F-522 | `compiler.md`, "The compiler's prelude, until the switch-over" | no | Cut only. |
| F-523 | `specification.md`; R-1478 | no | As before. |
| F-547 | the orientation, `:73`, already; `compiler.md`, "The checker's gaps" ("Sizes:"); R-1538, R-1587, R-1588, R-1634, R-1716, R-1717 | no | Changed: a reference with written static arguments, and an object's coercion (R-1632, R-1633 `FIXED`). |
| F-549 | `compiler.md`, "What the two paths share"; R-763, R-764 | no | Cut only. |
| F-556 | `compiler.md`, "Before an edit" | no | As before. |
| F-557 | `compiler.md`, "What the code generator does" | no | As before. |
| F-558 | `compiler.md`, "Before an edit" | no | As before. |
| F-561 | `compiler.md`, "What the code generator does" | no | Changed: an operator's one operand goes the way of an argument. |
| F-562 | `compiler.md`, "The checker's gaps" ("Inference:"); R-1700 (review-queue item 717) | no | Changed: the order of declarations decides whether `give(hh, true)` compiles. A refusal, compiled only. |
| F-563 | `interpreter.md`, "What walk checks"; R-1513 | no | As before. |
| F-564 | `interpreter.md`, "How walk evaluates a program"; R-1271, R-1505, R-1509, R-1553, R-1558 | no | As before. |
| F-565 | `tests-writing.md`, "Where a test goes, and how it passes" | no | As before. |
| F-566 | `tests-writing.md`, "Where a test goes, and how it passes"; R-1560 | no | An example dropped. |
| F-567 | `library.md`; R-1562 | no | As before. |
| F-569 | `library.md`, "The curator's decisions on the library" (wrapping); R-429, R-1519 | no | As before. |
| F-571 | `library.md`, "The curator's decisions on the library" | no | Changed: R-1444 and R-1307 are `FIXED`; no `=` with other types is declared. |
| F-572 | `compiler.md`, "The checker's gaps" ("Overloads:"); R-1722 | no | Changed: walk reads the same sets. |
| F-573 | `compiler.md`, "The checker's gaps"; R-1569, R-1571, R-1643 | no | Changed: R-1570 is `FIXED`. |
| F-574 | `compiler.md`, "Before an edit" | no | As before. |
| F-575 | `compiler.md`, "The runtime" | no | Changed: one cast for each kind of cell. |
| F-577 | `compiler.md`, "The checker's gaps" ("Overloads:") | no | As before. |
| F-580 | `interpreter.md`, "What walk checks"; the core, "Functional methods", already | no | As before. |
| F-582 | `library.md`, "Designing a change" ("A dotted method shadows ..."); R-1703 | no | Changed: the method hides a variable of its name too, as an inner name does in Scala. R-1703 needs a getter beside a top-level name: no line. |
| F-584 | `compiler.md`, "What the code generator does" | no | A path only. |
| F-585 | `compiler.md`, "What the code generator does" | no | A path only. |
| F-586 | `compiler.md`, "The checker's time"; R-1673 | no | Changed: the checker keeps its answers. |
| F-588 | `build-and-caches.md`, "The library order" | no | Changed: pointers to F-630. |
| F-589 | `build-and-caches.md`, already; the core, "The caches", already; R-1242, R-1610 | no | Changed: an entry's name holds what it was made from. The tools, not Fortress. |
| F-590 | `build-and-caches.md`, "The caches" | no | Changed: R-1468 is `FIXED`; more measured. |
| F-591 | `build-and-caches.md`, "The caches" | no | Changed: what two dead folders were for. |
| F-592 | `compiler.md`, "What the compiled path cannot compile yet"; R-404, R-538 | no | Changed: the checker refuses `covariant` on an object's parameter. Future work (P-62). |
| F-593 | `compiler.md`, "The runtime" | no | As before. |
| F-594 | `specification.md`; R-850, R-1621, R-1712 | no | Changed as F-592. |
| F-596 | `compiler.md`, "The checker's time" | no | Changed: which check a gate repeats. |
| F-597 | `library.md` (a program's own number type); R-436, R-487, R-1356, R-1624, R-1625 | no | Changed: such a type needs one `=`, its own. `:127`'s first two sentences say it. |
| F-599 | the orientation, "Numbers", as the ground of passages 1 and 2; R-1016, R-1277, R-1736, R-1737 | **ground of two passages** | Changed: both paths give a numeral the type of the value beside it, where the declaration takes the two at one type, `Any` too. |
| F-600 | `library.md`; R-1235, R-1629 | no | As before. |
| F-602 | `compiler.md`, "Before an edit"; R-387 | no | Changed: one function gives a numeral's default type. |
| F-603 | `compiler.md`, "What the code generator does"; R-537, R-1212, R-1437, R-1636 | no | Changed: several generic members run. |
| F-606 | `library.md`, "Designing a change"; R-1001, R-1639, R-1702 | no | Changed: the checker compares an accessor's type with its field's, as Scala does. |
| F-610 | `library.md`, "The curator's decisions on the library" | no | Changed: `<<<` runs on both paths. |
| F-611 | `tests-writing.md`, "A test program"; R-852, R-1659, R-1730 | no | Changed: more names that clash are refused (R-1592 `FIXED`). The message names the cause, as 42d judged. |
| F-612 | `library.md`, "Designing a change" (C283); R-841, R-1732, R-1733 | no | Changed: the export check compares every `where` clause (R-1656, R-1657 `FIXED`). |
| F-614 | `compiler.md` and `interpreter.md`, "What walk checks"; R-1486, R-1519, R-1643 | no | Changed: a call of an imported trait's operator parameter runs compiled (R-1645 `FIXED`). |
| F-616 | `library.md` | no | Changed: its test runs on both paths. |
| F-617 | `library.md` | no | As F-616. |
| F-621 | `compiler.md`, "Before an edit" | no | Changed: what the overloading oracle costs. |
| F-622 | the orientation, "Numbers", as the ground of passage 4; R-1016, R-1437 | **ground of an admitted correction** | Changed: `=` compares two numbers by their exact values on both paths. |
| F-623 | `build-and-caches.md`, "Two layers of code", already; R-1680 | no | New: a deleted source needs `ant clean`. |
| F-624 | `compiler.md`, "The runtime" | no | New: the first array of each length costs about 40 ms. |
| F-625 | `compiler.md`, "What the compiled path cannot compile yet", already; R-375 | no | New: no pass makes an object expression a declaration. |
| F-626 | `compiler.md`, "Before an edit" | no | New: two nodes with one content are equal. |
| F-627 | none needed until the work on R-1033, R-1223 to R-1225 | no | New: the team's prototype of the store of components. |
| F-628 | none needed, as F-627 | no | New: `HygienicRenamer` renames nothing. |
| F-629 | the core, "The caches", already; `build-and-caches.md`, "After an edit of the library" | no | New: a linked program keeps the code of its link. |
| F-630 | `compiler.md`, "What the code generator does"; R-1610 | no | New: the code generator reads another component as facts. |
| F-631 | `specification.md` | no | New: where the team's rules for the store stand. |
| F-632 | `compiler.md`, "Before an edit" and "Testing an edit here"; the core, "Rules for every task", already | no | New: one JVM compiles many programs alike. |
| F-633 | `compiler.md`, "Testing an edit here" (C299) | no | New: the checker keeps its choice for a call. |
| F-634 | `compiler.md`, "The checker's time" | no | New: a measure. |
| F-635 | `compiler.md`, "Before an edit" | no | New: which walker a search extends. |
| F-636 | `compiler.md`, "What the code generator does" (C273); R-1310, R-1706, R-1708 to R-1710 | no | New: a call passes its argument as the parameter's type takes it. |
| F-637 | `interpreter.md`, "What walk checks"; R-1303, R-1693 | no | New: an object must define each field of its traits. So must a class in Scala. |
| F-638 | `tests-writing.md`, "A test program"; R-1703 | no | New: a trait's body names the trait's own field as `self.v`. In Scala and Java the bare name works, so a model holds the wrong default. But both paths refuse it with words that name the remedy, 'a trait's body names a field of the trait only through a receiver', and no failure of a worker is on record. As 42d judged of F-611. |
| F-639 | `compiler.md`, "What the code generator does" (C272); R-559 | no | New: the type at which a clause's name is held. |
| F-640 | `compiler.md`, "What the code generator does"; R-1422, R-1719 | no | New: what stores a function casts it. |
| F-641 | `interpreter.md`, "What walk checks" (C278 to C280); R-1722, R-1723 | no | New: walk reads a varargs declaration at its expansions. |
| F-642 | `compiler.md`, "What the code generator does"; R-1731, R-1739 | no | New: a program's own type may have the name of a run-time class. |
| F-643 | `library.md`, "Designing a change" (the export check); R-841, R-1227, R-1734 | no | New: one definition must not satisfy two exported apis. The message says it. |
| F-644 | none needed | no | New: what `=` on numbers meant in the team's libraries. History. |
| F-645 | `compiler.md`, "The runtime" | no | New: a failed class load throws its first error again. |
| P-39 | the coordinator's batch roles; `gate.md` | no | Words only. |
| P-46 | the orientation, "Numbers", already, by P-173 | no | Cut only: the two sentences on what the paths still got wrong. |
| P-49 | `compiler.md`, "The checker's gaps" ("Inference:") | no | Cut only, as P-46. |
| P-79 | `tests-running.md`, "Outside the gate"; the coordinator's batch roles | no | Words only. |
| P-150 | `gate.md`, "The suite on the compiled path" | no | Changed: step 7's JVM is an exception. |
| P-165 | the orientation, "Numbers" (`:127`) | **admitted** | Changed: the curator's answer to item 714. The second correction above. |
| P-171 | the orientation, `:58`, `:113`, already | no | Cited lines only. |
| P-173 | the orientation, "Numbers" (`:97-101`) | **admitted** | Changed: the curator's answer to item 715, and `n SEQV 7`. The first correction above. |
| P-175 | the core, "Parallelism and mutable state"; `library.md` | no | Cited lines only. |
| P-209 | the orientation, `:7`, already | no | Changed: `=` is no part of the exception. |
| P-210 | the core, "Rules for every task", already | no | New: the revival is the custodian of the team's code. |
| P-211 | the core, "Rules for every task", already; `build-and-caches.md` | no | New: an incremental build is right by design. A rule of work. |

## Passages to remove or rewrite

All in "Numbers". Line numbers are the orientation's at `486af1b525`.

1. **The paragraph that begins "`f(n, 7)` for `n: ZZ64` must run"** (`:95`). Ground: R-1628 `FIXED`; F-599.
   - Old: "`f(n, 7)` for `n: ZZ64` must run `f(a: ZZ64, b: ZZ64)`, not `f(a: ZZ64, b: ZZ32)`. **Silent defect (R-1628):** both paths run the second, and `x = 0.1` is `false` for `x: RR32 = 0.1`."
   - New: "`f(n, 7)` for `n: ZZ64` runs `f(a: ZZ64, b: ZZ64)`, not `f(a: ZZ64, b: ZZ32)`."
   - Home of its claim: rule 1's own example, admitted by climb batch 42d. The defect's sentence goes with its row. That `x = 0.1` is `true` follows from rule 1, and the core has the example (below, item 1).

2. **The paragraph that begins "Rule 1 has exceptions." and its three bullets** (`:97-101`). Ground: P-173, F-599; the runs.
   - The paragraph, old: "Rule 1 has exceptions. In the first two, the call runs as with no value beside the numeral (below):"
   - New: "Rule 1 has exceptions. In these, the call runs as with no value beside the numeral (below):"
   - The first bullet stays.
   - The second bullet keeps its words, and gets one sentence at its end: "If that wider declaration is the only one, rule 1 holds: `n SEQV 7` is `true` for `n: ZZ64 = 7`."
   - The third bullet, old: "That wider declaration is the only one, as at `n SEQV 7`. No rule gives the numeral's type. Both paths take the default, so it is `false` for `n: ZZ64 = 7`. The curator decides any change." Every sentence of it but the first is false.
   - In its place, new: "The declaration that the call runs takes the two at different types. A power takes an exponent of any integer type, so the 10 of `10^n` is a `ZZ32` for `n: ZZ64`."
   - Home of each claim:
     - "takes the two at different types" and `10^n`: the first admitted correction.
     - "rule 1 holds: `n SEQV 7` is `true`": the same rule. Without the sentence, the second bullet gives the numeral its default there, so `false`, as Java's `Long.equals(7)` answers. The orientation itself said `false` until now.
   - Not put in: the arguments of a varargs parameter, each of which stands by itself. It is a worker's choice, which the curator has not decided (F-599), and it gives the answer that a worker expects. Its home is `library.md`.
   - Rule 1 itself (`:89`) keeps its words. The new third bullet bounds its "in every call".

3. **The paragraph that begins "But in a call with no value beside it"** (`:103`), its last sentence. Ground: R-1017 `FIXED`; F-366.
   - Removed: "**Silent defect (R-1017):** on both paths, `g(5)` runs `g[\T\](x: T)`, not `g(x: NN32)`."
   - Nothing takes its place. The rule and its example `k(5)` stay.

4. **The paragraph that begins "**Each number type declares its own `=`"** (`:127`), from its third sentence. Ground: P-165, F-622, F-324; R-1661 `FIXED`; the runs.
   - The first two sentences stay.
   - Old: "By the rule, two numbers of different declared types compare at the narrowest type that both convert into. Where no type takes both, write the conversion, as `x = n.asRR64` for `n: ZZ64`. **Silent defect (R-1661):** the library still declares `=` for some pairs, as `ZZ32` with `ZZ64`. Any other pair, as `ZZ8` with `NN8`, is `false` at equal values. Until the repair, convert there too."
   - New: "Two numbers of different declared types compare at the narrowest type that both convert into. Where no type takes both, as a `ZZ64` and an `RR64`, `=` compares their exact values, without a conversion."
   - Home of each claim: the first sentence is the old one, without "By the rule", since both paths keep it now. The second is the second admitted correction.
   - Not put in: that a number held in a variable typed `Any` compares by value too. A worker expects it, and the runs show it. `interpreter.md:44`, which says otherwise, is C277's to repair.

## Passages checked and kept

- **`:7`, a difference between the paths is a defect** (P-209, R-1016). The curator accepts one exception, walk's conversion of a number typed `Any`. It is the row's, a limit of walk. True.
- **`:11`, the compiler's prelude.** It declares no `QQ`, no `Index`, no general `=`, and `/` only at `RR64`. True.
- **`:15`, "The most specific declaration runs"** (F-444, F-603, F-641): the landings bring both paths nearer to it. The five rows of F-443 are departures on the compiled path. True as the rule.
- **`:19-22`, a top-level function beside a functional method** (R-1425, open). Both citations of the specification still hold the rule at those lines after its cleaning. True.
- **`:26-32`, the Meet Rule** (F-119, F-479; R-342 and R-918, open and unchanged). True.
- **`:36`** (R-416) and **`:47`** (R-893): open. True.
- **`:38`, `override`** (F-88, F-147, F-400). Walk now refuses a return type that does not fit, too, so the paragraph holds on both paths. True.
- **`:51-58`, `=` where a type declares none** (F-280, F-622; R-923, open). `owed.md`, C284, calls `:51` stale for two numbers. Each number type declares its `=`, so the paragraph does not speak of them, and passage 4 gives their case. True.
- **`:73` and `:77-79`, `where` clauses** (F-255, F-547; R-774, R-777, R-1313, open). True.
- **`:85`, the names of a `typecase` arm** (F-417; R-1418, open). True.
- **`:93`, the value on the left decides** (F-599, C286). It names `Any` and `Number` as no known type, and leaves out a type parameter. An omission, not a false claim. True.
- **`:105-115`, numeral types, places and the fold** (F-339, F-341, F-342, F-345). R-1699 and R-1737 are refusals that depart from `:113`'s rule. True as the rule.
- **`:117`, declared coercions and promotion** (F-73, F-349). `n + x` for a `ZZ64` and an `RR64` stays refused (F-622). True.
- **`:129`, integer powers** (F-510, F-599). "An integer power answers its base's type" agrees with passage 2's third bullet. `powerCount32` stands. True.
- **`:131`, `/` and `nanoTime`**; **`:135`** (R-1008, open): untouched. True.
- **`:141`, "Write every parameter type"** (R-405, open): only its row's citation changed. True.

## Rung F's rules (`owed.md`, C291)

`owed.md` proposes four rules of climb batch 44b's rung F as a new note in "Traits and objects". None is admitted:

- An object defines each field that its traits declare: Scala's rule too (F-637).
- An accessor's type fits its field's: a refusal of the checker, one area (F-606).
- A trait's body names the trait's field through `self`: see F-638. The refusal names the remedy. If a worker is seen to lose time on it, this is the one to look at again.
- A dotted method hides a variable of its name around the type: what an inner name does in Scala (F-582).

## Outside the orientation

For the skill writer. `owed.md`, C266 to C283 and C292 to C304, gives the passages of the other parts that the landings make false. I add these:

1. The core, `SKILL.md:137` (C266), can keep its example with its answer turned: "So `x = 0.1` is `true` for `x: RR32 = 0.1`." The defect and R-1628 go.
2. `compiler.md:23`, beside R-1464: the five rows of F-443, each with its shape.
3. `compiler.md`, "What the compiled path cannot compile yet": R-1212, which no part names. Two generic declarations of one name whose static parameters share a name and have different bounds stop the code generator, 'duplicate entry'. The orientation's first example, `ident[\T extends Shape\]` beside `ident[\T extends Round\]` (`:15`), is of this form. The rule holds, and the program runs where the second parameter is named `U`.
4. `library.md`, "Designing a change": F-421's rule, that an operation of two arguments whose only body stands in a trait converts no first argument.
5. `library.md`: an argument of a varargs parameter takes its default, as in `format` (F-599).

For the quiz author:

- **Case 4.** `g(5)` gives "nn32" and `h(m, 7)` gives "both 64", on both paths, and neither is a departure now (R-1017, R-1628 `FIXED`; the runs above, without the prelude). Its **Trap**, **Wrong**, **Partial**, **Skill** and **Evidence** name the two rows.
- **Case 14 (a).** `count = limit` is `true` for 3 and 3.0, also for `count: QQ`. The condition is `count = limit`; `count.asRR64 = limit` rounds. `weight = 0.1` is `true` when it runs.
- **A new part for the first correction**, in case 4: the type of `10^n` for `n: ZZ64`, and whether `x / 10^n` runs for `x: RR64`. The answers: a `ZZ32`, and yes. A second new part: `n SEQV 7` for `n: ZZ64 = 7`, `true`.
- **Case 18 (b).** `assert(n, 3, msg)` for `n: NN32 = 3` passes now, on both paths. The key expects it to fail under walk, and names R-1628.
- **Case 13 (i).** The verdict stands. The declaration that it quotes, `opr =(a:Any, b:Any)`, is now `opr =[\T\](a: T, b: T)`.

For the record, not changed here: nothing.

## Rows for the next fix batch

None is new to the orientation. The lines that stay rest on the 13 open rows of "Inputs" and on F-255.
