<!-- The orientation workflow's admission, update mode, for the landing of climb batch 46 (code landed at a390230655, record at 5ee16e1d0f and 9f2ed89161): of the 183 FACTS and 12 POSITIONS entries that it added or changed, none alters the fortress-repo skill's orientation; where each entry belongs, why the three candidates of owed.md's C350 and the silent defects get no line, the passages checked and kept with the programs that were run, and the notes for the skill writer, the quiz author and the next fix batch. -->

# Admission: climb batch 46

**Result.** No entry changes the orientation. No correction is admitted, no silent defect gets a line, and no passage is removed or rewritten.

- Each of the 13 ledger rows that the orientation cites is still open, and the text of none of them changed.
- The closest candidates are not admitted: the pair of indices that is no `Index` in a compiled program (F-278, R-1853), and the three notes of `record-landing/owed.md`, C350. Their reasons stand below the table.
- The landing makes many sentences false in the skill's core and in its other parts. `owed.md`, C301 to C349, names them. I add seven notes, one of them a false sentence that `owed.md` does not have ("Outside the orientation").

## Inputs

- Base: `main` at `9f2ed89161`. The range is `7feeadc54e..HEAD`; the last admission, climb batch 45's, was judged at `7feeadc54e`.
- The orientation, `.claude/skills/fortress-repo/references/revival-changes.md` (143 lines, 24,215 bytes), read whole, and the core. It last changed at `8fb3ca31a9`, before that range.
- The 195 entries of the launch message: the new text or a word diff of each one's line in `FACTS.md` and `POSITIONS.md` over the range. The 65 that the clarity workflow or the batch wrote anew were read whole. New: F-663 to F-679 and P-212.
- Four entries changed in the range and are not in the launch message: F-429, F-659, P-194, P-210. I read their diffs. None touches a passage of the orientation, and the core cites P-210 already.
- The rows. The orientation cites 13: R-14, R-342, R-405, R-416, R-774, R-777, R-893, R-918, R-923, R-1008, R-1313, R-1418, R-1425. All are `NEGATIVE-VERIFIED`, and none changed. The range closed 60 rows, and the orientation cites none of them. The entries cite 207 rows, 24 of them `FIXED`.
- The 55 new rows, R-1799 to R-1853: each one's claim. The whole row of R-466, R-773, R-774, R-1264, R-1725, R-1809, R-1811, R-1821, R-1831, R-1843 and R-1853.
- The orientation cites one entry of the list, F-255 (`:77`). The decisions that it shares with the changed entries: P-43, P-45, P-48, P-51, P-60, P-74, P-151, P-156, P-165, P-168, P-173, P-174, P-176, P-178; the rows: R-774, R-1313. I read each of those passages against the changed entry.
- The orientation searched by the entries' subjects, in their own words: import, alias, native, helper, union, intersection, `self`, override, varargs, branch, `typecase`, label, `atomic`, grammar, assumption, covariant, coercion, `where`, parameter, api, string, hash, `Index`, instance, link. It says nothing on aliases, native bindings, unions, labels, `atomic`, grammars, assumptions, variance, hashing or linking.
- `record-landing/owed.md`: C203 to C222, C301 to C352, C373. `climb-batch-46/RECORD.md`: "Points to report" and "Revival changes, for the skill writer". `explorations/reviews/batch-46-review.md`, sections 2 and 12. `explorations/reviews/fortress-pretraining-quiz.md`, for the defaults.
- Runs, on the tree's own build (of 2026-12-25, after the last change of the implementation, `d53c2829b9`), one thread, private copies of the caches in the session's scratchpad. Each program under walk and linked with `FORTRESS_LIBRARY=one`. "Base" is `fortress-base46`, `ad3f58c981`:

| Program | Walk | Compiled |
|---|---|---|
| `f(n, 7)`, `k(5)`, `h(n, 5)`, `g(1.5)`, the orientation's cases at `:93-105` | as it says | the same |
| `x = 0.1` for an `RR32`; the type of `10^n`; `7 / m`; `(0.1 + 0.2 = 0.3)`; `2147483647 + 1`; `4/2`; `2.0^(-1)` | `true`; `ZZ32`; `7/3`; `true`; 2147483648; 2; 0.5 | the same |
| four-element tuples and `V(s) = V(t)` with equal strings built apart; `(s, (1, 2, 3)) = (t, (1, 2, 3))` | `false`, `false`; `true` | the same |
| `a = 3` for `a: Any` that holds the `ZZ64` 3; a `ZZ64` 3 `=` an `RR64` 3.0; `n SEQV 2` | `true` each | the same |
| `ident` at a bound and at a narrower one; the pair `o` over `P`, `Q` and `Box` (`:15-17`) | the narrower; both run | the same (static parameters of two names, R-1212) |
| a top-level `+` beside a trait's of the component; beside `Vector`'s (`:19`) | refused; the library's runs | refused; the program's runs (R-1425) |
| `pick` abstract in one trait, with its body in another (`:24`); an `override` of nothing (`:38`) | refused, refused | refused, refused |
| `override m(x: Any)` over `m(x: ZZ32)`, called through the supertrait; `self` as `I`; a method under `where { b <= 4 }` | run | run |
| `p(n, 7)` for `p(xs: Any...)`, the types that arrive (`:103`) | `ZZ64`, `ZZ32` | the same |
| `takesBox64(mk())` (`:64`) | refused, `BoxT[\Any\]` | `BoxT[ZZ64]` |
| `typecase` with `(first, ZZ32)` and with `(x, k: ZZ32)` (`:85`) | 'first is undefined.'; 'typecase match failure!' | the same; the code generator stops (R-1418) |
| `area(k) = k + 1` below an abstract `area`; `u(x) = x` (`:143`) | 'does not define an abstract method' | accepted; 'Missing parameter type for x' |
| `M.meth()`, `SUM` at a declared `RR64` (`:137`) | `IntegerOverflow` | 4.294967296E9 |
| `x: Byte = 255`; `narrow(n)`; `n.asZZ32` out of range (`:113`, `:121`) | 255; the low bits; raises | the same |
| `m[1, 2]`; `idx((1, 2))` for `idx[\I extends Index\](i: I)` beside `idx(x: Any)` (`:49`) | the element; the `Index` one | the same |
| the pair held at `Any`: `idx(q)`; `typecase q of z: Index` | the `Index` one; matches | **the `Any` one; no match**, no error (R-1853); base alike |
| `a + 1`, `a MAX 9`, `gen(a, 2)`, `SUM` over `a`, for `a = array[\ZZ32\](2, 3).fill(7)` | 8, 9, 9, 42 | the same |
| `Holder[\ZZ32\](1).showIt()` under `where { T extends Shows }` (`:79`) | runs (R-777) | refused |
| `First[\String\]().kind("s")`, `kind(x: T) where { T extends Shape }` beside `kind(x: Object)` | the first, wrong | the first, **wrong**, no error (R-1821); base alike |
| `isShows(BoxC[\ZZ32\](1))`, a conditional extension (`:78`) | `Shows`, wrong | the same (R-774) |
| `CondArg`, a member checked under a condition that fails | stops at the call | five calls answer, no error (R-773) |
| `m(x: T)` beside `m(x: Object)` at `Q[\Object\]()` | refused (R-1811) | `m(x: T)` |
| `println` of `object Ga extends { Own, Generator[\ZZ32\] }`, `Own` the program's trait; of the same with the traits exchanged | `3`; `3` | **`Ga`**; `3`, no error (R-1264); base alike |

- Prior judgements reused where the landing changed only lines, words, names or measures: the last admission that judged the entry, 40's to 45's.

**The test** is the brief's three homes, in order. A defect's home is its row; it gets one line in the orientation only if a worker in any area can hit it and it fails silently. A one-area correction's home is that area's part. A correction for every area needs evidence of the mistake.

## Every entry, admitted or not

"Words only" means that cited lines, names, pointers or sentences changed, and not what the entry says. "A measure" is a time, a size or a count, which no worker needs before he plans work on speed: its home is the entry itself, unless a part is named. A row named "loud" refuses the program or stops the run with an error. All rows named are open, unless `FIXED` stands beside one.

| Entry | Home | Admitted | Reason |
|---|---|---|---|
| F-12 | `compiler.md`, "The runtime" | no | A measure; one more cost counted. |
| F-18 | `compiler.md`, "The runtime" | no | Words only, and a pointer to F-671. |
| F-32 | `interpreter.md`, "Natives"; `compiler.md`, "What each path has of its own" ("Outside the orientation", 1) | no | Changed: no line of the library binds over 200 of the glue classes, so a number operation is repaired in its helper. |
| F-34 | `compiler.md`, "The compiler's prelude, until the switch-over" | no | Words only. |
| F-36 | `compiler.md`, "What the code generator does"; R-1844, R-1845 | no | Changed: a value of a type with a `bool` argument runs (R-763, R-764 `FIXED`). The two rows are loud. |
| F-42 | `compiler.md`, "The count stage" and "Before an edit" (owed C337 to C340) | no | Rewritten: the check goes on after an error and leaves out what only follows from another. |
| F-50 | `compiler.md`, "What the compiled path cannot compile yet"; R-1212, R-400 | no | Changed: a set in which no declaration is the least specific runs (R-537 `FIXED`). `:15` stays true. |
| F-53 | `compiler.md`, "The count stage"; `gate.md`, "What it writes" | no | A measure: distance 0, count 0. |
| F-78 | `compiler.md`, "The checker's gaps" ("Inference:"); R-507, R-559 | no | Changed: when such a program dies. Loud. |
| F-83 | `library.md`, "Designing a change" | no | Cut: its half on `left` and `right` is F-679. |
| F-88 | the orientation, `:38`, already; `compiler.md`, "The checker's gaps" ("Inheritance:") | no | A pointer only. |
| F-89 | `library.md`, "The curator's decisions on the library" (ranges) | no | A pointer only. |
| F-97 | `gate.md`, "The suite on the compiled path"; R-747, R-1482 | no | Changed: no rung declares a loss. The rest is a measure. |
| F-99 | `gate.md`, "The steps"; `tests-running.md`; R-640 | no | Words only. |
| F-100 | `build-and-caches.md`, "Building" (owed C301, C304 to C308, C315) | no | Rewritten: the build empties no caches folder. The tools, not Fortress. |
| F-106 | `compiler.md`, "Natives" (owed C335); R-368 | no | Changed: which methods get no wrapper, and which stop the import. Loud. |
| F-107 | `tests-running.md`; R-67 | no | Words only. |
| F-111 | `compiler.md`, "The count stage" | no | Rewritten: what the stages run. A tool. |
| F-117 | `compiler.md`, "The runtime" | no | Changed: where the cell's value is cast. |
| F-136 | `compiler.md`, "What the code generator does"; R-499 | no | Cut: R-1354 is `FIXED`. |
| F-140 | `compiler.md`, "The checker's gaps" ("Sizes:") and "The runtime"; R-387, R-1408 | no | Words only. `:113`'s contrast with a plain `nat` stays true. |
| F-151 | `library.md`, "The curator's decisions on the library" | no | Words only. |
| F-174 | `specification.md`, "When the text and an implementation disagree"; R-1212, R-539 and six more | no | Cut: R-537 is `FIXED`. |
| F-180 | `interpreter.md`, "Natives" (`:231`), already; R-845 | no | Changed: three gaps stand, not four. |
| F-183 | `compiler.md`, "The compiler's prelude, until the switch-over"; R-408 | no | Changed: against the prelude an import takes `int[]` and `String[]`. |
| F-226 | `compiler.md`, "The checker's gaps"; no row: read in the code, no run | no | Changed: a lower bound is dropped at a renaming. |
| F-240 | `compiler.md`, "The checker's time" | no | A measure: 146 s and 724 s. |
| F-255 | the orientation, `:77`, already; `compiler.md`, "The checker's gaps" ("Conditional extension:"); R-773, R-774, R-1407 | no | Changed: R-1740 is `FIXED`. What `:77` takes from it stands. R-773 below, silent defects. |
| F-278 | the orientation, `:49`, already; `library.md`, "The curator's decisions on the library"; R-1853, R-805, R-806 | no | Changed: the compiled run time does not know that a tuple of indices is an `Index`. Below. |
| F-282 | `library.md`, "The api and its component"; R-838, R-844, R-1772 | no | Words only. |
| F-283 | `tests-running.md`, "Outside the gate"; R-986 | no | A pointer to F-678. |
| F-290 | `compiler.md`, "The count stage"; `library.md`, "Designing a change"; R-830, R-1096, R-1480, R-1832 | no | Changed: what its counts of `b8fccfd90d` mean today. |
| F-291 | `compiler.md`, "Traps of the compiled path" (owed C321); R-339 | no | Changed: a generic operator takes a pair and `()` (R-1056 `FIXED`). |
| F-296 | the core, "Static parameters", already | no | Words only. |
| F-298 | `compiler.md`, "Natives" (owed C326 to C332); R-368, R-375, R-1850 | no | Rewritten: a native operation is a node of the tree. R-1850 stops the run. |
| F-299 | `interpreter.md`, "Natives" (owed C341 to C346); R-864, R-928, R-1806, R-1807 | no | Rewritten: walk loads a helper by the compiled path's rule. Loud. |
| F-301 | `compiler.md`, "Natives" | no | A pointer only. |
| F-303 | `library.md`; `compiler.md`, "Natives" | no | A name only. |
| F-307 | `compiler.md`, "Natives" | no | Names only. |
| F-308 | `compiler.md`, "Natives" ("The checker accepts a signed helper for an unsigned type"), already (owed C333) | no | Rewritten; the trap is the same. |
| F-310 | `compiler.md`, "Natives" | no | A name only. |
| F-313 | `compiler.md`, "Natives" | no | Cut: R-886 is `FIXED`. |
| F-322 | `interpreter.md` and `compiler.md`, "Natives" (owed C342, C346) | no | Rewritten: both paths refuse a helper's parameter declared `String`. Loud; the message names the remedy. |
| F-325 | `compiler.md`, "What the compiled path cannot compile yet", the type assumption (owed C320); R-1801 and six more | no | Changed: R-1088 is `FIXED`. R-1801 is refused. |
| F-332 | `library.md` | no | Names only. |
| F-333 | `library.md`; `compiler.md`, "The runtime"; R-466 | no | Words only. R-466 was judged before, at 44b. |
| F-334 | `compiler.md`, "Before an edit" | no | Cut only. |
| F-340 | `compiler.md`, "What the code generator does" (owed C323) | no | Changed: an imported component's constants are made before `run()` too (R-1797 `FIXED`). |
| F-347 | `compiler.md`, "What the code generator does"; R-1754 | no | Changed: when a place with a size parameter dies. `:113`'s four numbers stand. |
| F-348 | `compiler.md`, "What the code generator does" (owed C323) and `library.md`, "The curator's decisions on the library"; R-1751 | no | Rewritten: every component is initialized before `run()`. The orientation does not say when a conversion runs. |
| F-350 | the core, "Parallelism and mutable state"; `compiler.md`, "Traps of the compiled path"; R-982 | no | Changed: an operator with a varargs parameter forks its operands too. |
| F-351 | the core, "Parallelism and mutable state"; R-984 | no | Cut: R-322 is `FIXED`. |
| F-354 | `compiler.md`, "Testing an edit here" | no | Changed: no jar in the folder changes a class file (R-1610 `FIXED`). |
| F-365 | `compiler.md`, "The checker's gaps" ("Inference:"); R-1009, R-1010, R-1012 | no | Cut: R-1013 is `FIXED`. `:64` stays true. |
| F-366 | the orientation, `:105`, already; `compiler.md`, "The checker's gaps" ("Inference:") and `interpreter.md`, "How walk evaluates a program" ("Outside the orientation", 3); R-1843, R-1840, R-1558, R-1705 and four more | no | Changed: the numeral inside a pair or a block beside generic declarations. Below, silent defects. |
| F-373 | `compiler.md`, "Traps of the compiled path" (owed C322) | no | Cut: R-322 is `FIXED`. |
| F-376 | `compiler.md`, "What the code generator does"; R-307, R-538, R-699, R-1367, R-1568 | no | Changed: which answers of a dispatch are cast. |
| F-377 | the orientation, `:47`, already; `compiler.md`, "What the code generator does"; R-1071, R-1689, R-1851, R-1852 | no | Rewritten: how `self` is cast. `:47` needs no cast in the source, as before. The rows are loud. |
| F-378 | `compiler.md`, "What the code generator does", already | no | Cut: R-1056 is `FIXED`. |
| F-380 | `compiler.md`, "The checker's gaps" ("Inference:"); R-353, R-559, R-1452, R-1713, R-1769 | no | Changed: names bound to a `typecase` of tuples (R-1765 `FIXED`). Each open case is refused. |
| F-383 | `tests-writing.md`, "A refusal at load" | no | Lines only. |
| F-385 | `compiler.md`, "The runtime", already | no | Rewritten; the same fact. |
| F-386 | `compiler.md`, "The checker's gaps"; R-559, R-1072 | no | Changed: when such a program dies. Loud. |
| F-390 | `compiler.md`, "What the compiled path cannot compile yet" (owed C318); R-1085, R-1086, R-1228, R-1724, R-1726, R-1764, R-1792, R-1810 | no | Changed: which varargs methods are refused with a message. R-1810 below, silent defects. |
| F-404 | `worktrees.md`, on `seed-worktree.sh` (owed C314) | no | Words. A tool. |
| F-408 | `compiler.md`, "The checker's gaps" ("Overloads:"); R-579, R-1582, R-1583, R-1760 | no | Changed: a tie's error stands beside the set's (R-1286, R-1292 `FIXED`). `:38` and `:119` stay true. |
| F-409 | `interpreter.md`, "Where walk departs from the rules about overloads" ("Outside the orientation", 2); R-1811, R-1814, R-1815 | no | Changed: of two methods that meet at an instance the more specific one as written runs. C350's second note, below. |
| F-431 | `compiler.md`, "What the compiled path cannot compile yet", already | no | A pointer only. |
| F-433 | `compiler.md`, "The checker's gaps" ("Inference:"; "Outside the orientation", 3); R-1257, R-1290, R-1313, R-1466, R-1467 | no | Changed: R-1257's second form. Below, silent defects. `:79` (R-1313) stays true. |
| F-442 | `compiler.md`, "The checker's gaps"; R-375, R-1303, R-1846 | no | Changed: R-1846. Loud. `:143` stays true. |
| F-443 | `compiler.md`, "What each path has of its own"; R-1726, R-1810, R-1310, R-1843, R-1853, R-1430 and eight more | no | Rewritten: a list of open rows. Each has its own home. |
| F-444 | `compiler.md`, "What each path has of its own", already; R-1257, R-1308, R-1310, R-1587 | no | Rewritten; what it says of a program is the same. |
| F-449 | `build-and-caches.md`, "The library order", already | no | Changed: the run is refused at its start, 'P needs A, which is not compiled.' Loud. |
| F-453 | `compiler.md`, "What the code generator does"; R-1437 | no | Changed: which elements are tested by the value. |
| F-455 | `compiler.md`, "What each path has of its own" (owed C317) and "What the code generator does"; R-1086, R-1264, R-1310, R-1389, R-1725, R-1762, R-1821, R-1824 | no | Rewritten: one plan of a class's methods, by which the compiled path does what the orientation says of overloads and `override` (R-1464, R-1106, R-1230 and their kin `FIXED`). R-1264 and R-1821 below, silent defects. |
| F-456 | `compiler.md`, "What the code generator does"; R-1369, R-1370 | no | Words only. |
| F-473 | `compiler.md`, "Traps of the compiled path"; R-559, R-1009, R-1257, R-1310, R-1420, R-1574 | no | Rewritten: more names as values run (R-1717, R-1782 `FIXED`). Loud but for R-1257. |
| F-474 | `compiler.md`, "What the code generator does"; R-1445 | no | Changed: `self` may stand anywhere (R-594, R-724 `FIXED`). |
| F-483 | `compiler.md`, "The checker's gaps" ("Overloads:", "Inheritance:"); R-1048, R-1438, R-1544 | no | Changed: a declaration below another of equal parameter types is no duplicate. `:24` says "where neither trait extends the other" already. |
| F-487 | `interpreter.md`, "The model program"; P-87 | no | Words only. |
| F-488 | `interpreter.md`, "The model program", already | no | A measure. |
| F-489 | `compiler.md`, "The runtime" | no | A measure. |
| F-491 | `interpreter.md`, "The model program" | no | Rewritten: the gate reports the three programs, and no suite holds them. |
| F-492 | `compiler.md`, "Before an edit"; R-288 | no | Names only. |
| F-493 | `compiler.md`, "The checker's gaps" | no | Words only. |
| F-495 | `compiler.md`, "The compiler's prelude, until the switch-over"; P-162 | no | Rewritten; the same fact. |
| F-497, F-498, F-499 | `compiler.md`, "The runtime"; P-84, P-85 | no | Measures. |
| F-502 | `compiler.md`, "What the code generator does" | no | Rewritten: the team's traces of an unboxing design. |
| F-503 | `compiler.md`, "The checker's gaps" ("Inference:") | no | Words only. |
| F-504 | no part holds a grammar's expansion; `build-and-caches.md`, "Setting up each call", is the nearest; R-202 | no | Words only. |
| F-506 | `library.md`, "How loops and reductions call the library"; `tests-writing.md`, "What runs in parallel"; P-186 | no | Words only. |
| F-507 | `compiler.md`, "The runtime"; R-1475 | no | Names only. |
| F-508 | `interpreter.md`, "The model program" | no | A measure: 10.12 and 8.96 ms a step. |
| F-511 | none needed | no | A measure of two stress programs. |
| F-513, F-514, F-516 | `compiler.md`, "The runtime" | no | Measures of the bounds check. |
| F-515 | none needed; the plan of the work on speed | no | A measure. `:54`, a boolean compared by value, does not depend on how many objects there are. |
| F-517 | `compiler.md`, "The runtime" | no | A measure. |
| F-519 | `compiler.md`, "Before an edit" | no | Changed: eleven places, not twelve. |
| F-520 | none needed; R-1478 | no | A measure of a Java model. |
| F-521 | `compiler.md`, "What the code generator does" (owed C324); R-1483 | no | Changed: a component's headers come from what it publishes. |
| F-523 | `specification.md`; R-1478 | no | Rewritten; the same fact. |
| F-524 | `specification.md`; no row | no | Rewritten: `hashCode` and `hash` are specified on `Any` and not built. A worker from Java could call them, and would be told that there is no such name (inferred). No failure is on record. |
| F-525 | `compiler.md`, "Natives" | no | Words only. |
| F-526, F-528 | none needed | no | Measures of the CC64 benchmark. |
| F-530, F-531, F-533 | none needed until the work on value classes | no | Observations on JDK 28 EA. |
| F-534 | none needed: `bin/fortress_jvm_flags` and `build.xml` hold the flag | no | Rewritten; the same fact. |
| F-536, F-537 | none needed | no | Results of a probe whose repair landed. |
| F-538 | none needed until the compact names are built (P-194) | no | A measure. |
| F-543, F-544 | none needed until the representation work | no | Facts on the JVM. |
| F-547 | the orientation, `:73`, already; `compiler.md`, "The checker's gaps" ("Sizes:"); R-1538, R-1587, R-1588, R-1634, R-1716, R-1752, R-1753, R-1757 | no | Words, and R-1717 `FIXED`. `:73` stays true. |
| F-549 | `compiler.md`, "What the code generator does"; R-1844 | no | Changed: an alias's `bool` parameter. Loud. |
| F-553 | `compiler.md`, "The checker's gaps" ("Overloads:"); R-735, R-1071 | no | Names only. |
| F-556 | `compiler.md`, "Before an edit" | no | Words only. |
| F-557 | `compiler.md`, "What the code generator does" | no | Words only. |
| F-558 | `compiler.md`, "Running" | no | Changed: what is initialized before `run`. |
| F-561 | `compiler.md`, "What the code generator does", already | no | Words only. |
| F-562 | `compiler.md`, "The checker's gaps" ("Inference:"), already; R-1700 | no | Words only. |
| F-563 | `interpreter.md`, "What walk checks"; R-1513 | no | Words only. |
| F-564 | `interpreter.md`, "How walk evaluates a program"; R-1271, R-1505, R-1509, R-1553, R-1558, R-1776 | no | Words only. |
| F-565 | `tests-writing.md`, "Where a test goes, and how it passes"; R-661, R-701, R-1000 | no | Words only. |
| F-567 | `library.md` | no | Cut: R-1562 is `FIXED`. |
| F-572 | `compiler.md`, "The checker's gaps" ("Overloads:"); R-1722 | no | Words only. |
| F-574, F-575, F-605 | `compiler.md`, "Before an edit"; F-575, "The runtime" | no | Names and words only. |
| F-584, F-585 | `compiler.md`, "What the code generator does" | no | Measures of the class files. |
| F-587 | `compiler.md`, "The checker's time" | no | A measure. |
| F-588 | `build-and-caches.md`, "The library order" | no | Rewritten; the same fact. |
| F-589 | `build-and-caches.md`, "The caches" (owed C303, C307); R-1242 | no | Rewritten. The tools, not Fortress. |
| F-590, F-591 | `build-and-caches.md`, "The caches" | no | Words only. |
| F-592 | the core, "Static parameters", already; `compiler.md`, "What the compiled path cannot compile yet"; R-404, R-538 | no | Rewritten; the same fact. The core says that `covariant` does not work yet. |
| F-593 | `compiler.md`, "The runtime"; R-850 | no | Rewritten; the same fact. |
| F-596 | `compiler.md`, "The checker's time" | no | Rewritten; the same fact. |
| F-597 | `library.md`, "The curator's decisions on the library" (a program's own number type); R-436, R-487, R-1356, R-1624, R-1625 | no | Rewritten; the same fact. `:83` stays true. |
| F-599 | the orientation, `:87-105`, already; `interpreter.md`, "How walk evaluates a program"; R-1016, R-1277, R-1736, R-1737 | no | Rewritten: what it says of the rule is what the orientation says. |
| F-602 | `compiler.md`, "Before an edit"; R-387 | no | Lines only. |
| F-603 | `compiler.md`, "What the code generator does"; R-1212, R-1437, R-1749 | no | Changed: a set without a principal member runs (R-537 `FIXED`). |
| F-613 | `compiler.md`, "The runtime" | no | A name only. |
| F-619 | `compiler.md`, "Before an edit" | no | Rewritten: which tree another component's facts are read from. |
| F-621 | `compiler.md`, "Before an edit" | no | Rewritten; the same fact. |
| F-622 | the orientation, `:51`, `:58`, `:129`, already; R-1016, R-1437 | no | Rewritten; the same rule. Its price in a loop belongs in `library.md`. |
| F-625 | `compiler.md`, "What the compiled path cannot compile yet", already; R-375 | no | Words only. |
| F-626 | `compiler.md`, "Before an edit" | no | Changed: one more field left out of the comparison. |
| F-627, F-628 | none needed until the work on R-1033 and R-1223 to R-1225 | no | Rewritten; the same facts. |
| F-629 | the core, "The caches" (owed C302); `build-and-caches.md`, "Symptoms of a skipped step" (owed C309) | no | Changed: `fortress run` refuses parts that do not fit. |
| F-630 | `compiler.md`, "What the code generator does" | no | Changed: a component publishes its class headers too. |
| F-634 | `compiler.md`, "The checker's time" | no | A measure. |
| F-635 | `compiler.md`, "Before an edit" | no | Words only. |
| F-636 | `compiler.md`, "What the code generator does"; R-1310, R-1708, R-1764 | no | Changed: several operands of an operator with one parameter are one tuple, and a varargs argument is read by its type. It is what walk does. |
| F-639, F-640 | `compiler.md`, "What the code generator does"; R-559, R-1827 | no | F-640 rewritten: one place converts a value. The rows are loud. |
| F-642 | `compiler.md`, "Natives" | no | Cut: R-886 is `FIXED`. |
| F-645 | `compiler.md`, "The runtime" | no | Words only. |
| F-646 | `compiler.md`, "Before an edit"; R-1750 | no | Rewritten; half of it is F-676. |
| F-663 | `compiler.md`, "The checker's gaps" ("Imports:"); R-1181, R-1775, R-1777, R-1779 | no | New, split off F-429, whose claims 45 judged. Loud. |
| F-664, F-665 | `compiler.md`, "Before an edit" (owed C351) | no | New: what the checked tree holds, and the check that asks for it. |
| F-666 | `interpreter.md` and `compiler.md`, "Natives" (owed C326 to C346); R-1807 | no | New: one table of native types. C350's first note, below. |
| F-667, F-669, F-672 | `compiler.md`, "What the code generator does"; R-559, R-1472, R-1764, R-1829, R-1830, R-1831 | no | New: inside the code generator. R-1831 below, silent defects. |
| F-668 | `compiler.md`, "What each path has of its own"; R-1264, R-1695, R-1809, R-1820 | no | New: a trait's method that no api declares. R-1264 and R-1809 below, silent defects. |
| F-670, F-671, F-674, F-675, F-676 | `compiler.md`, "Before an edit" and "The runtime" | no | New: inside the run time and the class loader. |
| F-673 | the core, "The caches"; `build-and-caches.md`, "Before you believe a result" (owed C302, C303, C309) | no | New: `fortress run` compares a program's parts. C350's third note, below. |
| F-677 | `compiler.md`, "What the code generator does"; P-182 | no | New, split off F-444. |
| F-678 | `tests-running.md`, "Outside the gate"; R-817 | no | New: six of the 52 demos run compiled against the one library. |
| F-679 | `library.md` | no | New, split off F-83. |
| P-39 | the coordinator's batch roles; `gate.md`; `compiler.md`, "The count stage" (owed C339) | no | Changed: what the count counts. |
| P-164, P-170 | `library.md`; `compiler.md`, "Natives" (owed C336); R-368 | no | Names, and what stops a compile. |
| P-175 | the core, "Parallelism and mutable state", already | no | A name only. |
| P-182 | `library.md`, "The api and its component" | no | A pointer only. |
| P-186 | `library.md`, "How loops and reductions call the library" | no | Lines only. |
| P-188, P-189 | `library.md` | no | Lines only. |
| P-200 | `compiler.md`, "What the code generator does" | no | Changed: what the registry answers for two classes that no writer has begun. |
| P-204 | `compiler.md`, "Before an edit" | no | A number only. |
| P-211 | the core, "When you run something", already; `build-and-caches.md`, "Building" (owed C307) | no | Changed: the build empties no folder. |
| P-212 | `compiler.md`, "The checker's time", beside P-148 ("Outside the orientation", 4) | no | New: the checker's own work on any program of the suites takes under a second. For who changes the checker. |

## The pair of indices (F-278, R-1853)

`:49` says: "a tuple of `Index` types is an `Index`, so `m[i, j]` passes one index." F-278 says since this landing that the compiled run time does not know it. I judged both halves of the brief.

- **The sentence is not false.** It is the rule of P-156, which its paragraph cites: "A tuple type whose elements are all `Index` types is itself an `Index`, on both paths and in the specification: a typing rule". By `:7`, a path that departs from a rule has a defect. What the sentence draws from the rule holds on both paths: `m[1, 2]` runs, and so does a call typed at the pair (run above).
- **The defect gets no line.** It shows only where a compiled program tests at run time whether a value held at a wider type is an `Index`: a `typecase` with a clause at `Index`, or an overload over `[\I extends Index\]` beside one over `Any`. Nobody who works on walk or on the specification meets it. No `typecase` in `Library/` or `LibraryBuiltin/` has a clause at `Index`. The library's own functions over `[\I extends Index\]`, as `+` and `MAX` between an array and a number, answer right for an array of rank 2, also from a generic (run above). Its one known case, `indexValuePairs.size` of an array of rank 2, dies with an error.
- It is the first of the silent rows to look at again if it stays open. `PLAN.md` has it second on the code generator's line, right after R-1831, so the next fix batch is to close it.

## C350's three notes

`owed.md` proposes three passages for the orientation. I judged each against home 3:

| The note | The default that a worker holds | Why it is not admitted, and its home |
|---|---|---|
| A native binding is matched by the types of one table, with no conversion, and one over `String` is refused (F-666, F-322) | that a helper over a Java `long` takes a `ZZ32` | It concerns only who writes a binding. Both paths refuse the wrong one in the same words, with the helper's own overloads. Home: "Natives" of `interpreter.md` and of `compiler.md`. |
| Two methods that become alike at an instance are valid, and the more specific one as written runs (F-409, R-1811) | Java's and Scala's: a clash after erasure. The team's walk refuses the program too | No worker's mistake is on record: neither quiz has the case, and R-1244 was a question between two sources, not a failure. Walk's refusal is loud and is a defect with a row, so the half that a worker meets has its home in `interpreter.md` ("Outside the orientation", 2). `:15` and `:21` judge declarations as written, so nothing in the orientation speaks against the rule. |
| `fortress run` refuses a program whose parts were not made for each other (F-673) | that a run joins what lies in the folder | A command and not the language. The message names the step, `fortress link`. Home: the core, "The caches", and `build-and-caches.md`. |

## The silent defects

The list's entries name these open rows, new or rewritten since the last admission, whose program gives no error. None gets a line: each needs one shape that a worker does not come upon in just any area.

| Row | Path | What it needs |
|---|---|---|
| R-1853 (F-278, F-443) | compiled | above |
| R-1843 (F-366, F-443) | compiled | a numeral in a written pair, or one that an `if` or a block gives, at a name whose declarations have static parameters, beside one over `Any` |
| R-1840 (F-366) | walk | a numeral in a written pair that is one of several arguments, beside a declaration over `Any` |
| R-1821 (F-455) | both | a method with a `where` condition on its type's static parameter, overloaded with a wider method, at an instance where the condition fails. `:79` names the condition without the overload. The library's methods of this form, `distribute` of `SumReduction`, take an argument whose type asks for the same condition, so they cannot meet it. |
| R-773 (F-255) | compiled | a member of a type with a conditional extension, called where the condition fails, whose body passes a value on that the callee does not look at. `compiler.md`, "Conditional extension:", has the row. |
| R-1264, its second form (F-455, F-668) | compiled | a trait whose component replaces a supertrait's method and whose api does not say so, listed after another trait. The one library has it at `asString` of `Generator` ("Rows for the next fix batch"). |
| R-1809 (F-668) | both | an object with a method of the same name as one that a trait of another component keeps to itself. By the names in `FortressLibrary`'s classes, such methods there replace exported ones, but for `naiveImpl` and `naiveImplFiltered` of `Generator2`. |
| R-1810 (F-390, F-443) | compiled | a plain method beside a varargs one of fewer parameters that is the more specific one only at the run-time types |
| R-1257, its second form (F-433, F-444, F-473) | compiled | a call with written static arguments, beside a generic declaration whose bound the argument breaks |
| R-1831 (F-672) | compiled | an object made at the union of a type parameter and another type |

R-1842, which no entry names, is the eleventh: a compiled type assumption at a type into which the value only converts.

## Passages to remove or rewrite

None.

## Passages checked and kept

Line numbers are those of `revival-changes.md` at `9f2ed89161`. The runs are in "Inputs".

- **`:7`, "Walk's load check also refuses some valid programs"** (F-409; R-1811). One more case. True.
- **`:11`, the compiler's prelude.** No file of it changed. True.
- **`:15-17`, overloads that differ in static parameters** (F-50, F-174, F-603). Run. The passage's own example has one name, `T`, in both declarations, at which the code generator stops (R-1212, loud, `NEGATIVE-VERIFIED`). True as the rule.
- **`:19`, a top-level function beside a functional method** (R-1425). Run. True.
- **`:21-24`, duplicates** (F-483, F-409). Run. The passage speaks of the declared types. True.
- **`:26-32`, the Meet Rule** (R-342, R-918, unchanged). True.
- **`:38`, `override`** (F-88, F-455, F-408; R-1725). Run. The refusals of `override` with static parameters are gone from the code generator (R-1106, R-1230 `FIXED`); the orientation never named them. The one that is left, between a varargs method and another, is loud and belongs to `compiler.md` (owed C319). True.
- **`:40`** (F-408). True.
- **`:47`, `self`** (F-377; R-893, unchanged). Run. True.
- **`:49`, `Index`** (F-278). Above. Kept.
- **`:51-58`, `SEQV` and `=`** (F-515, F-622; R-923, unchanged). Run. True.
- **`:64`, a type parameter that a call does not fix** (F-78, F-365). Run. True.
- **`:68-79`, `where` clauses** (F-255, F-433, F-455, F-547; R-774, R-777, R-1313, unchanged). Run. F-255 still says what `:77` cites it for. `:79` names walk; the compiled path refuses the same call, and runs the method only beside a wider overload (R-1821). True.
- **`:85`, a `typecase`'s arms** (F-639; R-1418, unchanged). Run. True.
- **`:87-105`, numerals beside a value and without one** (F-366, F-599). Run. R-1843 and R-1840 depart from `:105`. True as the rule.
- **`:109-117`, the places, the coercion's numbers and the fold** (F-340, F-347, F-348). Run. True.
- **`:119`, declared coercions and promotion** (F-380, F-408). True.
- **`:129`, `=` between number types** (F-622). Run. True.
- **`:137`, where walk sums in another type** (R-1008, unchanged). Run. True.
- **`:143`, "Write every parameter type"** (F-442; R-405, unchanged). Run. True. It keeps its place, as before: a candidate for the next consolidation.

## Outside the orientation

For the skill writer. `owed.md`, C301 to C349, gives the sentences of the core and of the other parts that the landing makes false, and C351 and C352 two new notes. C350 is declined here; its three homes stand above. I add these:

1. `compiler.md`, "What each path has of its own", the bullet "Number natives: walk's glue classes, in `interpreter/glue/prim/` (`ZZ32.java`, `ZZ64.java`)": false. The library's number operations name helpers of `nativeHelpers/`, which both paths run, and a change of the glue class `ZZ32` changes no program (F-32). So number natives are no difference between the paths. `owed.md` does not have it.
2. `interpreter.md`, "The messages about two declarations of one name": "fails because their parameter lists have the same types" is read there as the No Duplicates Rule. Where the message comes at an instance of a generic type, as `Q[\Object\]()` for `m(x: T)` beside `m(x: Object)`, the program is valid and the refusal is walk's defect (R-1811). "Where walk departs from the rules about overloads", its list of what walk refuses and the rules accept, takes the row.
3. The parts name none of the rows on a call that runs a less specific declaration in silence. `compiler.md`, "What each path has of its own", the bullet on inherited methods, loses R-1464 (owed C317) and could name in its place R-1843, R-1853, R-1821, R-1257, R-1310, R-1810 and R-1831, by F-443. `interpreter.md`, the list of walk's departures from "Numbers", lacks R-1840 and R-1558.
4. `compiler.md`, "The checker's time": P-212 beside P-148.
5. `compiler.md`, "Conditional extension:", the sentence on R-773: such a call can answer in silence, where it died before by the row's old text.
6. `library.md`, "The curator's decisions on the library", the bullet on `Index`: the compiled run time does not know that a tuple of indices is one (R-1853), and the checker refuses a tuple expression at a function over `Index` alone (R-805).
7. `sources.md`, the line on the orientation's "`override` widens" (`:1729`) cites F-400, which is merged into F-455. The passage rests on F-88 and F-455.

For the quiz author, `regression/key.md`:

- **Case 11.** Its Scope says that the code generator "still refuses an override of or by a method with static parameters of its own, or one in a generic type at a static parameter (R-1106, R-1230)": both rows are `FIXED`, and such an `override` compiles. What is left is R-1725. F-400, in its Trap and its Evidence, is F-455 now. The case's answers stand.
- **Case 16.** Climb batch 45's admission asked for the words "in the program's own component" in its Scope. They were not added, and are not needed any more: every component's numerals are converted before `run()` (F-348).
- No case asks what the landing changed otherwise, and nothing admitted here needs a new case.

For the record, not changed here: R-1264's second form has no program in the row that uses the library alone. The one above does.

## Rows for the next fix batch

No line of the orientation is added, so none is owed for one. Two of the silent rows are worth its first places:

- **R-1853,** second on the code generator's line of `PLAN.md` already.
- **R-1264, at the library's own `asString`.** A compiled program's `object Ga extends { Own, Generator[\ZZ32\] }` prints `Ga`, where walk prints its elements, and with the two traits exchanged both print the elements. `Generator`'s `asString` stands in `Library/FortressLibrary.fss` and not in its api, so the object's class takes the one of the first trait. The base `ad3f58c981` prints the same. Declaring the getter in the api is likely enough for this case (inferred, not tried). The row's other half, what the export check is to refuse, waits with review-queue item 721.
