<!-- The orientation workflow's admission, update mode, for climb batch 42d's landing (run 4: rungs V, N, Z4, C6, K3, G3, D4, W4, I2, A3 and J, the reviews of 2026-12-22 and the record landing): which of the landing's 118 FACTS and 11 POSITIONS entries change the fortress-repo skill's orientation (one admitted correction, a numeral beside a typed value takes the value's type, P-46, with a silent defect's line, R-1628; one silent defect's line widened, R-342), where each entry belongs instead, the passages rewritten with their new words, the passages checked and kept, and the notes outside the orientation for the skill writer, the quiz author and the record. -->

# Admission: climb batch 42d (run 4)

**Result.** One correction is admitted: beside a value of a known type, a numeral at a call takes the value's type, not its default (P-46, the curator's own rule, which replaced the rule that agents had written there). It changes three passages of "Numbers" and brings one silent defect's line, R-1628. One silent defect's line in "Dispatch and overloading", R-342, gets its full effect (F-269). No passage rests on a closed row. The rest of the landing goes to rows and to the area parts.

## Inputs

- Base: `main` at `72a8ea3909` (2026-12-22 20:27 UTC), after the record landing (`428d85d145`) and its routing. The batch's base is `e95e207f4e`; the landing is `386ad87512`.
- The orientation, `.claude/skills/fortress-repo/references/revival-changes.md` (123 lines, 21,869 bytes), read whole with the core. It last changed at `0aa47bff16` (2026-12-20), before this landing.
- The 129 entries: a word diff of each one's line in `FACTS.md` and `POSITIONS.md` between `e95e207f4e` and `HEAD`. The list equals the entries that changed. New: F-583 to F-594, F-596 to F-608, F-610 to F-618 and P-207.
- The rows: the orientation's own 14 (R-14, R-342, R-405, R-416, R-774, R-777, R-893, R-918, R-923, R-1008, R-1017, R-1313, R-1418, R-1425) are all open. The entries cite 176 rows: 146 `NEGATIVE-VERIFIED`, 2 `NEGATIVE-BOUNDED`, 3 `CONTESTED` and 25 `FIXED`. The orientation cites none of the 25, and none of the 24 rows that the batch closed (`RECORD.md`, "Rows closed", with R-1646).
- The orientation's citations of the entries: `:87` and `:95` (P-173), `:99` (P-74), `:101` (P-46), `:109` (P-165). Of the rows that the entries cite: R-342 and R-918 (`:32`), R-405 (`:123`), R-416 (`:36`), R-1017 (`:101`), R-1313 (`:79`), R-1425 (`:22`).
- The orientation searched by the entries' subjects, in their own words: numeral, default type, expected type, own number type, coercion, promotes, `=`, `SEQV`, `Integral`, `SUM`, `RR32`, `RR64`, the 8- and 16-bit types, getter, setter, field, alias, export, `where`, size condition, `opr`, varargs, tuple, `Any`, cache, empty cache, run, member, map, variance, `covariant`, shadow, `String`, `asDebugString`, `typecase`, object expression, task, cell, transaction.
- `climb-batch-42d/RECORD.md`; `reviews/numerals-beside-typed-values-2026-12-22.md`; rung D4's `SKEPTIC.md`, section 4; the pretraining quiz; the regression quiz's key.
- Runs, on the tree's own build (the caches' stamp is of 2026-12-22 16:32 UTC, after `7263291eb8`, the last change of the code), one thread, private caches folders in the session's scratchpad:
  - **Numerals**, under walk and compiled with `FORTRESS_LIBRARY=one`, the same on both: for `n: ZZ64`, `f(n, 7)` runs `f(a: ZZ64, b: ZZ32)` beside `f(a: ZZ64, b: ZZ64)`; for `x: RR32 = 0.1`, `x = 0.1` is `false`. Under walk alone: `g(n, 5)` runs `g(a: ZZ64, b: ZZ32)` beside `g(a: Any, b: Any)`, and `1.0 s` for `s: ZZ32` is an `RR64`. So R-1628, measured at `e95e207f4e`, holds on the landed tree.
  - **Operators in one component**, under walk, each program run twice over one folder that already held the library's entries. A pair that breaks the Return Type Rule and a pair that breaks the Meet Rule are refused by the first run and loaded by the second, exit 0 with no message. Two duplicates, and a top-level operator more specific than a functional method, are refused by both runs. The Meet Rule's pair named `hh` is refused by both.
- Prior judgements reused: 42b's and 42c's on the entries that they judged and that this landing changed only in lines, words or measures; 38c's on F-444 and F-433 (cross-component dispatch, written static arguments: silent, but met only by one split overload set or call form, no line); 42c's on R-1566, R-1568 and R-1582 (silent, one rare shape: no line).

**The test** is the brief's three homes, in order: a defect's home is its row (one line in the orientation only if a worker in any area can hit it and it fails silently); a one-area correction's home is that area's part; a correction for every area needs evidence of the mistake.

## The admitted correction: P-46, with P-173

- **The default that a worker holds.** A numeral has its machine default as its own type, so beside a `ZZ64` the `7` is a `ZZ32`, a declaration at `ZZ32` fits it without a conversion, and that declaration runs. It is Java's `int` literal and Scala's `Long ==(x: Int)`. The orientation itself states it today (`:99`, `:101`).
- **The correction.** Beside a value of a known type, a numeral at a call takes the value's type, at every call and not only at `=`. Its default is for a place where nothing fixes a type (P-46, P-173, `93323e73e0`; the curator's words, "coercion comes into play only if there is a need for it").
- **The mistake that it prevents.** A worker pins the default's declaration, or a wrong `false`, as the right answer; repairs the checker or walk so that the default still counts as a fit; or adds a declaration between two number types to an operator, which moves the operator's numerals off the value's type (F-599).
- **The evidence, failures on record.**
  - `ProjectFortress/tests/RR32SiblingRungV.fss` asserts the detour as correct: "RR32 = a float numeral compares at RR64 by RR32's = at RR64".
  - Rung N of climb batch 32 saw `w = 0` for an `NN64` run the `=` with an `NN32`, and wrote "The answer is the same" (`compile-ladder/rung-numeral-most-specific/REPORT.md:102`).
  - F-366 said, until this landing, that a model line may compare a number of any type with a numeral.
  - Agents wrote the opposite rule into P-46, P-49 and P-173 and built it on both paths; the curator corrected it on 2026-12-22 (the review, sections 2.2 and 2.3).
- **The section it changes:** "Numbers" (passages 2, 3 and 4 below).

## Every entry, admitted or not

"As before" means the home that climb batch 42b's or 42c's admission gave, the change being in lines, words or a measure only.

| Entry | Home | Admitted | Reason |
|---|---|---|---|
| F-27 | `interpreter.md`, "What walk checks"; R-1648, R-1573, R-1580 | no | Changed: its limit, a nullary function beside a lone `Any`, R-1648, a missing refusal of a rare pair. |
| F-47 | `specification.md`; R-404, R-1237 | no | Changed: the `covariant` keyword's run-time effect. The keyword is future work (P-62), and the core says that generics are invariant. |
| F-53 | `compiler.md`, "The checker's time"; `gate.md`, "What it writes" | no | A measure: distance 0, count 0. The core's "a total of 0" stays true. |
| F-57 | `library.md`, "Designing a change"; R-1602 | no | Changed: `x.zero` and `x.one` die compiled at a built-in number type in generic code, `NoSuchMethodError`. Loud. |
| F-59 | `library.md`; R-436 | no | Changed: a `SUM` over a type that is no library number type ends in `CastError` on both paths. Loud. |
| F-97 | `gate.md`, "The suite on the compiled path" | no | A measure: 474 of 477 programs under the one library. |
| F-100 | `build-and-caches.md`, "The caches" and "Building" | no | Changed: `fortress link` also fills emptied caches. Building, one area. |
| F-113 | `tests-running.md`, "The switches that the harness reads"; R-1618 | no | Changed: the run step reads `FORTRESS_CACHES` alone. Loud, 'Resource not found'. |
| F-117 | `compiler.md`, "The runtime"; R-1637 | no | Changed: a mutable local of arrow type dies when read. Loud, `ClassCastException`. |
| F-119 | `library.md`; the orientation, `:26-30`, already | no | Changed: R-1342 named, and R-342's words. `:26-30` stays true. |
| F-123 | `tests-writing.md`, "A test program"; R-363, R-1206, R-321 | no | Changed: `asDebugString`'s article. A form of printing; a wrong expectation fails the assert. |
| F-131 | `library.md:25-26` (I2's words) | no | Changed: `ZZ8`, `ZZ16`, `NN8` and `NN16` coerce into `RR64` (R-1565 `FIXED`). `:99`'s "only where the conversion is exact" stays true. |
| F-135 | `compiler.md`, "What the code generator does" | no | A pointer only. |
| F-138 | `library.md`, "Designing a change"; R-1293 | no | Changed: each integer type declares the two averages too. The library's device (P-47). |
| F-140 | `compiler.md`, "The checker's gaps" ("Sizes:") and "The runtime" (Z4's words); R-1631, R-387, R-1408 | no | Changed: the loader refuses an uncomputed size read as a value. R-1631 needs a power at a negative exponent as a size. |
| F-151 | `library.md` | no | Changed: the vector norm and the bound at all twelve number types. |
| F-155 | `interpreter.md`, "What walk checks" | no | A pointer cut. |
| F-168 | `specification.md` | no | Changed: the number chapters name the twelve types. |
| F-172 | `specification.md` | no | Changed: the integer chapter covers the nine types and the checked shift. |
| F-173 | `specification.md`; R-1628 | no | Changed: the inference chapter still gives a tied numeral its default beside a typed value. A text that the rule's rung changes (`PLAN.md:194`). |
| F-229 | `library.md:26` (I2's words) | no | Changed: `array1` and `array2` give a vector and a matrix at all twelve number types. |
| F-240 | `compiler.md`, "The checker's time" | no | A measure: 180 s and 362 s. |
| F-257 | `interpreter.md`, "What walk checks" | no | Changed: walk reads two plain declarations of one and of more parameters by the three rules, which the core states. |
| F-264 | `library.md` | no | Changed: the casts hold at the twelve types. |
| F-269 | the orientation, `:32`, as the ground of passage 1; `interpreter.md:95`, `:122`; R-342 | **ground of a silent defect's line** | Changed: walk loads an invalid pair of operators on each run that reads their component back from the cache, a program's own pair too. `:32` gave the library's case alone. |
| F-276 | `library.md`; R-342 | no | Changed: R-342's words, for `String`'s operators. Concurs with passage 1. |
| F-314 | `interpreter.md` and `compiler.md`, "Natives" | no | As before. |
| F-324 | `library.md`; the orientation, `:109`, already | no | Changed: 27 coercions from the four small types, each with its two `=`; the norm at each type. `:109` stays true. |
| F-333 | `library.md`; `compiler.md`, "The runtime" | no | As before. |
| F-341 | `interpreter.md`, "How walk evaluates a program"; R-1628 | no | Changed: walk departs beside a typed value. Its substance is P-46's row and R-1628's line. |
| F-342 | `compiler.md`, "The checker's gaps"; R-1628 | no | Changed: the checker departs the same way. As F-341. |
| F-347 | `build-and-caches.md:129`, already; R-1611, R-1576, R-1540 | no | Changed: the numeral fold reads the library component's analyzed entry, and a program keeps an old constant. Met only after an edit of a coercion's body, and that part has it. |
| F-349 | `interpreter.md`, "How walk evaluates a program" | no | Cited lines only. |
| F-354 | `compiler.md`, "Testing an edit here"; R-1576, R-1540, R-1610 | no | Changed: which cache states change the class files. Where both forms were run, they ran alike. |
| F-356 | `compiler.md`, "The runtime" | no | As before. |
| F-366 | the orientation, `:101`, as the ground of R-1628's line; `compiler.md`, "The checker's gaps"; R-1628, R-1017, R-1566 | **ground of a silent defect's line** | Changed: both paths can take a numeral at another type than the value's beside it: `f = 0.1` is `false` for `f: RR32 = 0.1`. With F-599 it gives the line's effect (passage 4). |
| F-370 | `compiler.md`, "The checker's gaps"; `library.md`, "Designing a change"; R-1658 | no | Changed: an untyped parameter beside an array-typed one is refused though the api types it. Loud. `:123` stays the rule. |
| F-373 | `compiler.md`, "The runtime" | no | As before. |
| F-408 | `compiler.md`, "The checker's gaps" ("Overloads:") | no | As before. |
| F-421 | `library.md` | no | Changed: `DIVIDES`, `DIVREM` and `DIVMOD` have bodies in `Integral` alone, read in the code. Its probe is on `PLAN.md` (I2.judge.1). |
| F-433 | `compiler.md`, "The checker's gaps" ("Inference:"); R-1257, R-1290 | no | Cited lines only. As judged by 38b and 38c. |
| F-435 | `interpreter.md`, "What walk checks" (W4's words); R-1647, R-1650, R-1651, R-1514, R-1270, R-735 | no | Changed: walk reads two dotted methods of one and of more parameters by the three rules. It brings walk to rules that the core states. The open cases are rare pairs. |
| F-437 | `compiler.md`; R-1255 | no | Cited lines only. |
| F-442 | `compiler.md`, "The checker's gaps" | no | A test's name only. |
| F-444 | `compiler.md`, "What the code generator does"; R-1635, R-1307, R-1308, R-1310, R-1257 | no | Changed: a compiled call at a generic declaration reaches another component's more specific plain one (R-1306, R-1492 `FIXED`). It brings the compiled path to `:15`. R-1635, its mirror, is silent but needs one overload set split over two components: as 38c, no line. |
| F-449 | `build-and-caches.md`, "The library order", already; R-757, R-537 | no | Changed: what `fortress link` compiles, and that neither command looks at the jar. |
| F-451 | `compiler.md` | no | As before. |
| F-456 | `compiler.md`, "What the code generator does" | no | As before. |
| F-479 | the orientation, `:26-32`, already; R-918 | no | Cited lines, and two names spelled out. |
| F-482 | `compiler.md` | no | As before. |
| F-483 | `compiler.md`, "The checker's gaps" ("Overloads:"); R-1651, R-1544 | no | Changed: a lone `Any` is grouped too (R-1567 `FIXED`). The checker's machinery. |
| F-484 | `compiler.md`; `interpreter.md`, "What walk checks" | no | As before. |
| F-486 | the orientation, `:19-22`, already; R-1425, R-342 | no | Changed: R-342's words. `:22` stays true: the refusal inside one component came on the second run too (the runs above). |
| F-490 | `compiler.md`, "What the code generator does" | no | Cited lines only. |
| F-492 | `compiler.md` | no | As before. |
| F-502 | `compiler.md`, "What the code generator does" | no | As before. |
| F-503 | `compiler.md`, "The checker's gaps" ("Inference:") | no | As before. |
| F-510 | the orientation, `:111`, already; `library.md` | no | Cited lines only. |
| F-512 | `compiler.md`, "The runtime" | no | As before. |
| F-513 | `compiler.md`, "The runtime" | no | As before. |
| F-519 | `compiler.md`, "What the two paths share" and "Before an edit" | no | Changed: twelve places in place of eleven. A map for a representation's change. |
| F-521 | `compiler.md`, "The runtime"; R-1610 | no | Changed: a frame depends on another component's jar. No program observes it. |
| F-523 | `specification.md`; R-1478 | no | As before. |
| F-547 | `compiler.md:193` (Z4's words); the orientation, `:73`, already; R-1632 to R-1634, R-1587, R-1588, R-1538 | no | Changed: the checker decides a size condition at a reference too, and at an inferred constructor call. `:73`'s "checked wherever its sizes are numerals" covers it. |
| F-549 | `compiler.md`, "What the two paths share" | no | Changed: split; the clash of names moved to F-611, the `where` alias to F-615. |
| F-550 | `library.md:61` (A3's words); R-841 | no | Changed: exported aliases are compared by their scanned text. |
| F-556 | `compiler.md`, "Before an edit" | no | As before. |
| F-557 | `compiler.md`, "What the code generator does" | no | As before. |
| F-558 | `compiler.md`, "Before an edit" | no | As before. |
| F-561 | `compiler.md`, "What the code generator does" | no | Changed: where a top-level variable's field takes its role. |
| F-562 | `compiler.md`, "The checker's gaps" ("Inference:") | no | Cited lines only. |
| F-563 | `interpreter.md`, "What walk checks"; R-1513 | no | Changed: a hidden field without a setter no longer clashes (R-1589 `FIXED`). |
| F-564 | `interpreter.md`, "How walk evaluates a program"; R-1505, R-1509, R-1553, R-1558 | no | Changed in an example only. |
| F-567 | `library.md` | no | Changed: the team's `ComparisonTest1` runs on both paths. |
| F-569 | `library.md`, "The curator's decisions on the library" (the wrapping bullet) | no | Cited lines only. |
| F-570 | `compiler.md`, "Testing an edit here" | no | Changed: the oracle's script and its set. A rule of work. |
| F-571 | `library.md:25-26` (I2's words); the core's list, already; R-1444, R-1307 | no | Changed: the four coerce into `RR64` and give vectors. R-1444 and R-1307 are silent, compiled only, each met by one shape (a `ZZ32` or smaller beside a numeral of a wider default at one type parameter; `=/=` of a small integer and an equal `RR64`): no line. |
| F-572 | `compiler.md`, "The checker's gaps" ("Overloads:"); R-1514 | no | Cited lines only. |
| F-573 | `compiler.md`, "The checker's gaps"; `specification.md`; R-1643, R-1569 to R-1571 | no | Changed: the revised text now states the rule for an operator parameter's method. No library declaration has an `opr` static parameter. |
| F-574 | `compiler.md`, "Before an edit" | no | Cited lines only. |
| F-575 | `compiler.md`, "The runtime"; R-1637 | no | Changed: pointers and names. |
| F-577 | `compiler.md`, "The checker's gaps" ("Overloads:") | no | Cited lines only. |
| F-580 | `interpreter.md:73` (G3's words); the core, "Functional methods", already | no | Changed: the refusal holds for a pair in one body too (R-1516 `FIXED`). The core's sentence now has no exception. |
| F-582 | none needed | no | Cited lines only. |
| F-583 | `compiler.md`, "The checker's time" | no | New: a measure of a small compile. |
| F-584 | `compiler.md`, "What the code generator does" | no | New: a measure and a list of writers, for the unboxing work. |
| F-585 | `compiler.md`, "What the code generator does" | no | New: a measure of dispatch methods against C2's limit. |
| F-586 | `compiler.md`, "The checker's time" | no | New: what the checker's work on the library consists of. |
| F-587 | `compiler.md`, "The checker's time" | no | New: how often an operand is checked. |
| F-588 | `compiler.md`, "What the two paths share"; `build-and-caches.md`, "The library order" | no | New: a component's check reads the apis' entries alone. The caches, not Fortress. |
| F-589 | `build-and-caches.md`, "Two layers of code", "After an edit of the library" and "Symptoms of a skipped step", already for R-1611, R-1612, R-1615, R-1616 and an old date; R-757, R-1613, R-1614, R-1617, R-1619 | no | New: when an entry counts as valid. Some of its cases run an old program with no message, but they are the tools', and the part that every worker who builds loads holds them. |
| F-590 | `build-and-caches.md`, "The caches"; R-1468 | no | New: a tree read back is the tree written. |
| F-591 | `build-and-caches.md`, "The caches" (`:66`, below) | no | New: four folders of the caches serve nothing. |
| F-592 | `compiler.md`, "What the compiled path cannot compile yet"; R-404, R-1620, R-538 | no | New: a covariant value misses a `typecase` arm with no error. Met only by the `covariant` modifier, which is future work (P-62) and which no library trait uses. |
| F-593 | `compiler.md`, "The runtime" | no | New: what the run-time descriptors hold, for the variance design. |
| F-594 | `specification.md`; R-1620, R-1621, R-850 | no | New: only a trait's parameter carries a variance in the team's sources. For the design. |
| F-596 | `compiler.md`, "The checker's time" | no | New: what the checker keeps, and the share of a compile. |
| F-597 | `library.md` (a program's own number type, `:27`); R-436, R-1356, R-1624, R-1625 | no | New: what a program's own integer has and lacks. R-1624's silent half (`seven() = 3 + 4` is `false`, compiled) is met only at a program's own number type beside a folded constant: no line. `:97` states the rule that it departs from and stays true. |
| F-598 | `compiler.md`, "Before an edit" | no | New: the special cases for the library's types are the revival's. For the representations' design. |
| F-599 | the orientation, `:101`, as the ground of R-1628's line; `library.md`, "Designing a change"; R-1628 | **ground of a silent defect's line** | New: `=` is the library's one operator that takes a numeral off the value's type; a program's functions, operators and methods depart in the same way. A defect against P-46. Its rule for a library worker, no declaration between two number types on another operator, is `library.md`'s. |
| F-600 | `library.md`; `tests-writing.md:33`; R-1629, R-1235 | no | New: 57 names for a `Char`'s classes. A clash is refused, 'Variable characterControl is already declared.' |
| F-601 | `library.md`; R-912, R-914 | no | New: `String`'s last-occurrence methods. R-912, 16-bit units, is what Java and Scala do. |
| F-602 | `compiler.md`, "Before an edit" | no | New: the integer types' ranges are one table. A rule of work. |
| F-603 | `compiler.md`, "What the code generator does"; R-537, R-1636 | no | New: a caller's set with one generic member. |
| F-604 | `compiler.md`, "Before an edit" | no | New: a typed reference checked again. |
| F-605 | `compiler.md`, "Before an edit" | no | New: one function for a class's template parameters. |
| F-606 | `compiler.md`, "What the two paths share"; R-1638, R-1639 | no | New: one predicate for a field's accessors. That a `var` field has a setter is what a model expects. |
| F-607 | `interpreter.md`, "What walk checks" (D4's words); R-1642, R-1644, R-1520 | no | New: walk holds an operator parameter's method to the rules. Met only by an `opr` static parameter. |
| F-608 | `library.md`; R-1649 | no | New: `Map` has one `member`, and a default is `m.member(k).getDefault(v)`. The old form fails. |
| F-610 | `library.md`, "The curator's decisions on the library" | no | New: the checked shift `<<<` at the nine integer types. |
| F-611 | `tests-writing.md:33` (A3's words); R-1592, R-1659, R-852 | no | New: a static parameter named as a type of its reach is refused, 'Type A is already declared.' Java and Scala let it shadow, so a model holds the wrong default. But both paths refuse it with words that name the cause, and no failure of a worker is on record. |
| F-612 | `library.md`, "Designing a change"; R-1656, R-1657 | no | New: the export check compares a header's `where` clause. |
| F-613 | `compiler.md`, "The runtime" | no | New: a join on the compiled pool. For JUnit tests of the run time. |
| F-614 | `compiler.md` and `interpreter.md` (D4's words); R-1643, R-1645, R-1519 | no | New: a component that imports an `opr`-parameterised trait loads and checks. |
| F-615 | `compiler.md`, "What the two paths share"; R-1238 | no | Split from F-549: a `where` alias's reach. |
| F-616 | `library.md` | no | New: two float pairs at signed zeros. |
| F-617 | `library.md` | no | New: the bounds' constants. |
| F-618 | `compiler.md`, "The runtime" | no | Split from F-605: one answer to whether a transaction runs. |
| P-46 | the orientation, "Numbers" | **admitted** | Changed: beside a value of a known type a numeral takes the value's type, at every call. The correction above. `:101`'s "It does so where its coercion reaches ..." and `:99`'s last sentence are false beside such a value. |
| P-49 | `compiler.md`, "The checker's gaps" ("Inference:"); R-1628 | no | Changed: the numeral stands at the value's type in the checker's first attempt. The checker's order, one area; its substance is P-46's. |
| P-62 | `compiler.md`; R-404 | no | Changed: R-404's silent miss named. Future work. |
| P-74 | the orientation, `:99`, already; `library.md` | no | Cut only: the four missing edges. |
| P-78 | `library.md`; R-436 | no | Changed: the failure is on both paths. |
| P-165 | the orientation, `:109`, already | no | Changed: twelve number types. `:109` stays true. |
| P-173 | the orientation, "Numbers" (`:91`), as the ground of passage 2 | **ground of a passage rewritten** | Changed: "at a call, a value of a known type beside the numeral fixes its type too (P-46)". `:91`'s "Elsewhere a numeral takes its default" leaves that out. |
| P-188 | `library.md` | no | Changed: `ComparisonTest1` runs. |
| P-189 | `library.md` | no | As P-188. |
| P-204 | `compiler.md`, "Before an edit" | no | A count only, twelve places. |
| P-207 | the coordinator skill (planning a batch), not `fortress-repo` | no | New: a batch's rungs are fixed when it is planned. |

## Passages to remove or rewrite

No passage is removed. Four are rewritten; the part grows by about 700 characters.

1. **"Dispatch and overloading", the paragraph that begins "**Silent defects:** walk refuses a program's operator that overlaps the library's"** (`:32`), its first sentence. Ground: F-269 and R-342 as they read now; the runs above. The sentence gives a part of the defect: a program's own invalid pair loads too, from the program's second run on. A worker in any area hits it by running a program twice, with no message. Rung D4's worker did: his report said that walk refuses his program with a filled cache, and his skeptic's second run loaded it (`compile-ladder/rung-operator-parameters-second/SKEPTIC.md`, section 4).
   - Old: "walk refuses a program's operator that overlaps the library's only with an empty cache, and loads it with a filled one (R-342; `interpreter.md`, "What walk checks")."
   - New: "walk refuses two operators that break the Meet Rule or the Return Type Rule only on the run that analyses them. A second run of the same program loads them, and so does any run with a filled cache if one of the two is the library's (R-342; `interpreter.md`, "What walk checks")."
   - Home of each claim: home 1's exception, a silent defect with its row and its effect, no workaround. The two rules are named because walk refuses duplicates, and a top-level operator more specific than a functional method, on every run (the runs above).
   - The next sentence stays: "The checker refuses such a pair in one component, but accepts it against an operator of `FortressLibrary` (R-918)."
2. **"Numbers", the paragraph that begins "Elsewhere a numeral takes its default"** (`:91`), its first sentence. Ground: P-173.
   - Old: "Elsewhere a numeral takes its default: `ZZ32`, or `ZZ64` or `ZZ` where it does not fit, and `RR64` with a radix point."
   - New: "Elsewhere a numeral takes its default, unless a value beside it at a call gives it a type (P-46, below). The default is `ZZ32`, or `ZZ64` or `ZZ` where it does not fit, and `RR64` with a radix point."
   - Home: the admitted correction; the second sentence is the old one's.
   - Not put into `:89`'s list of places: that paragraph refuses a numeral outside the type's range, and a numeral that the value's type cannot hold is not refused at a call (review-queue item 713).
3. **"Numbers", the paragraph that begins "**Arguments convert by declared coercions"** (`:99`), its last sentence. Ground: P-46. As it stands, `f(n, 7)` beside `f(a: ZZ64, b: ZZ32)` and `f(a: ZZ64, b: ZZ64)` goes to the `ZZ32`.
   - Old: "If one of them takes the call's numerals at their default type, that one runs:"
   - New: "If one of them takes the call's numerals at their default type, and none takes a numeral at the type of a value beside it (P-46, below), that one runs:"
   - The example stays: `1.0` cannot be a `ZZ32`, so `1.0 s` for `s: ZZ32` is still `RR64`'s product (the runs above).
4. **"Numbers", the paragraph that begins "**A numeral can run a more specific declaration than the one that fits its default type (P-46).**"** (`:101`), whole. Ground: P-46; for the line, F-599, F-366 and R-1628.
   - New: "**Beside a value of a known type, a numeral at a call takes the value's type, not its default (P-46).** `Any` and `Number` do not count as known types. So for `n: ZZ64`, `f(n, 7)` runs `f(a: ZZ64, b: ZZ64)`, not `f(a: ZZ64, b: ZZ32)`. Where no such value stands beside it, or only a declaration over a wider type, such as `Any`, takes it at the value's type, a numeral can run a more specific declaration than the one that fits its default type. It does so where its coercion reaches a declaration whose parameter types are strict subtypes of those of the declaration that fits its default type. So `k(5)` runs `k(x: NN32)` beside `k(x: Any)`, but `f(1.5)` runs `f(x: RR64)` beside `f(x: RR32)`. **Silent defects, on both paths:** for `n: ZZ64`, `f(n, 7)` runs `f(a: ZZ64, b: ZZ32)`, and `x = 0.1` is `false` for `x: RR32 = 0.1` (R-1628); `g(5)` runs `g[\T\](x: T)` beside `g(x: NN32)` (R-1017)."
   - Home of each claim:
     - "Beside a value ..." and its example: the admitted correction.
     - "`Any` and `Number` do not count as known types": the same rule's scope, in P-46's words "A value typed `Any` or `Number` fixes no type for the numeral beside it". Walk's departure there, R-1016, stays in `interpreter.md:44`.
     - "Where no such value ..." to "`f(x: RR32)`": the old passage, with P-46's scope.
     - R-1628: home 1's exception. A worker in any area hits it when a test or a program compares an `RR32` with a decimal numeral, or declares a function at two number types. It gives a wrong answer with no message on both paths. No workaround is given.
     - R-1017: the old line, open.
   - The curator has since said which value decides where two stand beside a numeral, the one on its left (`coordinator/BOOT.md`, his sign-off of 2026-12-22). P-46 does not hold it yet, so the new words leave it out ("For the record", 1).

## Passages checked and kept

- **`:11`, the prelude until the switch-over.** It declares no `=` between two number types, so a program compiled against it compares `n = 7` at `ZZ64` (F-599). "On both paths" in passage 4 is under the one library, as `:11` says of every rule.
- **`:15`, "The most specific declaration runs"** (F-27, F-257, F-435, F-444, F-483, F-603): the landing brings both paths nearer to it. True.
- **`:19-22`, a top-level function beside a functional method** (F-486, R-1425 open). Its two citations, `basic/overloading.tex:80-84` and `basic/components/source-code.tex:264-265`, still hold the rule. True.
- **`:26-30`, the Meet Rule and the library's operators** (F-119, F-479, F-269). True.
- **`:36`, R-416, and `:42-47`, self-typed traits**: untouched. True.
- **`:49`, `Index`**; **`:51-58`, `SEQV` and R-923**: untouched. True.
- **`:73`, the size condition** (F-547). "At a type's use, at a coercion and at a call" is not the whole list since rung Z4, but the sentence before it covers a reference, and `:75` sends the reader to `compiler.md` for the detail. True.
- **`:79`, R-777 and R-1313**: open. True.
- **`:83-85`, the number types** (F-571, F-597). A program's own integer below `Integral` is below `Number` too. True.
- **`:87-89`, a numeral at a place whose declared type fixes it** (P-173). True.
- **`:93`, a program's own number type**, and **`:95-97`, the fold** (F-597, R-1624, P-173). The rule for a folded constant at a program's own type stands; review-queue item 711 asks the curator about it. True.
- **`:103-107`, integer conversions (P-161)** (F-172, F-571): the four small types have no low-bits functions, and a call of one is refused. True.
- **`:109`, "`Number` declares nothing (P-165)"** (F-324, F-597, F-599). A `ZZ16` and an `RR64` are now such a pair too. "A numeral reaches a type's own `=` by its coercion, so `u = 0` is `true`" gives P-46's answer. True. The curator has said yes to a generic general `=` in place of the 82 declarations between two number types (`BOOT.md`; review-queue item 712): when P-165 and the library change, this passage changes too.
- **`:111`, integer powers** (F-510); **`:113`, `/`, `DIV` and `nanoTime`**: `powerCount32` and `nanoTime(): ZZ64` stand. True.
- **`:117`, R-1008** (F-59, P-78): open. True.
- **`:123`, "Write every parameter type"** (F-370, F-435, R-405 open). R-1658 is an exception that refuses, and `compiler.md`'s to hold. True.

## Outside the orientation

For the skill writer. `climb-batch-42d/RECORD.md`, "The skill's sentences that the rungs' records name, for the skill writer", gives the rungs' words; these are in addition.

1. The core, `SKILL.md:134`, "A numeral is the one exception: it can run a more specific declaration that its coercion reaches." leaves out P-46's rule. It could read: "A numeral is the one exception: beside a value of a known type it takes that type, and elsewhere it can run a more specific declaration that its coercion reaches."
2. `library.md`, "Designing a change": F-599's rule for a library worker, that a declaration between two number types, added to an operator other than `=`, moves that operator's numerals off the value's type.
3. `interpreter.md:122`: with D4's words, say that a program's own pair of operators that breaks the Meet Rule or the Return Type Rule loads from the program's second run on, while duplicates and a top-level operator more specific than a functional method are refused on every run.
4. `build-and-caches.md:66`, "`environment_cache/`: another cache of walk's.": no phase fills it (F-591).
5. `compiler.md`, "The checker's gaps": R-1628 beside the other numeral departures, if the section takes one, and P-49's sentence on the first attempt.

For the quiz author:

- **A new part for the admitted correction**, in case 4 (numerals at an overloaded call) or case 14 (numbers compared): for `n: ZZ64`, `f(n, 7)` beside `f(a: ZZ64, b: ZZ64)` and `f(a: ZZ64, b: ZZ32)`; and `x = 0.1` for `x: RR32 = 0.1`. The rule gives `f(a: ZZ64, b: ZZ64)` and `true`; both paths give the other today, a defect (R-1628) and not a reason to change the test's expected answer.
- Case 4's and case 14's **Skill** quote the title "A numeral can run a more specific declaration than the one that fits its default type (P-46)", which passage 4 replaces. Case 4's answers are unchanged: no typed value stands beside its numerals.
- Case 12's **Skill** and **Partial** quote "with an empty cache (R-342)", which passage 1 rewords. Its answer is unchanged.
- Case 23's **Open** point, whether walk's refusal inside one component holds on a filled cache, is settled: it does for a top-level operator more specific than a functional method, and it does not for a pair that breaks the Meet Rule or the Return Type Rule (the runs above).

For the record, not changed here:

1. P-46, P-49 and P-173 hold the substance of the curator's rule, but not which value decides (`BOOT.md`: the one on the numeral's left, and the one on its right only where none stands there). When P-46 takes his words, passage 4 needs that clause.
2. F-269 says that walk refuses "an invalid pair of operators only on a run that analyses the component of each", and "two operators of one component are refused only on the run that analyses it". Two forms are refused on every run: duplicates, and a top-level operator more specific than a functional method (`OverloadedFunction.topLevelInsideFunctionalMethod` reads no fixity). R-342's claim is as wide. Observed above, one program each, under walk.

## Rows for the next fix batch

- **R-1628**, passage 4's new line: a numeral beside a typed value. `PLAN.md:194` holds its rung, the rule in the checker and in walk, decided and waiting for no answer. With the fix the line goes.
- **R-342**, passage 1's line: `PLAN.md:86`, the comparison of two fixities made `equals`, after R-1520's repair.
