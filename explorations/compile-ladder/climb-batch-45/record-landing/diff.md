<!-- The judge's account of the record landing of climb batch 45, run 1 (AT f66edcb33, landing 7d41dbca5): each change that landed, the four held, and what is owed. -->

"check": failed in `check.md`, fixed since. "pass": wording or homes, meaning unchanged.

## FACTS

- C136, F-348, made false: only the program's own component is initialized before `run`, an imported one at its first use. Ground: `reviews/batch-45-review.md`, 1.2; R-1797.
- C137, F-347; C139, F-558; F-340 (not in `owed.md`), made false: the same. Ground: the same.
- C140, F-282, made false: a component's field meets no explicit setter of an api. Not in `owed.md`: the wider function that covers another stands in the api. Ground: `ExportChecker.scala:1266`, `:240`, read.
- C142, F-366: a branch of pairs with a typed value beside a numeral runs the wrong declaration. Ground: the review, 1.1; R-1796.
- C133, F-354 split (check): the one order of declarations by place is F-661, new; F-232, F-408, F-455 point there. Ground: `rung-one-order-of-declarations/REPORT.md`, 1.
- C135, F-611 split (check): two value parameters of one name are F-662, new. Ground: `rung-refused-names-and-kinds/REPORT.md`, 2.
- C152, F-592, made false: name binding refuses `covariant` on an object's parameter. Ground: `e8f82b5ac`; F-594.
- C153, F-536, made false: 894 is F-538's count.
- C148, F-137, made false: pairs of numerals of which none holds the widest at each place keep their own types. Ground: R-1771.
- C154, C52, F-97 (check): step 7 at this gate, 13 minutes, 601 compiles. Ground: `gate/summary.txt:182-189`.
- Limits by their rows: C138, F-347 (R-1754); C143, F-408 (R-1760; check); C144, F-390 (R-1764, R-1792); C145, F-473 (R-1782); C146, F-173 (R-1746); C147, F-128 (R-1770); C149, F-27 (R-1780; check); C150, F-275, not F-252 (R-1767; check); C151, F-256 (R-1756).
- F-547 (not in `owed.md`), stale: P-151 puts off the overloading check's reading of conditions; "the curator's to decide" goes. Ground: queue item 685.
- C113, F-126: the skill is no ground. C114, F-417: whose choice `(s: String)` is.
- Pass: C49, C50, C51, C58, C59, C60, C64, C67 (check), C68, C70, C71, C73 (check), C80, C84, C85, C118, C125, C132 (F-36, F-71, F-73, F-282, F-316, F-341, F-378, F-473, F-505, F-538, F-547, F-564, F-612, F-640, F-642, F-646, F-653, F-660).

## POSITIONS

- C117, P-194, stale, cut only: "; it is rung NC of the rung table" goes; decision unchanged. Ground: a handle of a plan.

## The ledger

Three new rows, their programs in `programs/`, run by the checker; no row rewritten. Ground: the review, 1.1 and 1.2.

- C160, R-1796: compiled, a branch of pairs runs a declaration that only a value's coercion reaches, without an error.
- C161, R-1797: compiled, a program can stop for good at two or more threads.
- C162, R-1798 (check): under walk, what a numeral's conversion writes is lost in an `atomic` block that throws.

## PLAN

- The landed batch's line, moved, 1: C169; the landed form in PLAN-history, C168.
- Rewritten, 21: C164 to C167, C170 (check), C171, C172, C173 to C175 (check), C176, C180 to C184, C186 to C188, C191; `:114` (not in `owed.md`). C173 and C175 hold two clauses not in it: "piece 2", and `PLACE_ORDER`, built (`bb4897f48`).
- New, 3: C179 (`:64`), C193 (`:212`), C194 (`:288`, see below).
- Built, moved, 5: C177, C178, C185, C189; climb batch 41's gather.1 (not in `owed.md`). Answered, stale, cut to a pointer: 0.
- 297,421 characters at AT, 292,600 now. No `DONE` line; LOOK `:81`, `:86`, `:87`, `:262` stay: they name settled items as grounds.

## The review queue

62 open. C197: the head counts 720, 721 and the two new ones.

- C195, item 722, new, consequential: is a number turned into a program's own type before the start, or at the first evaluation? Default, the review's: before the start, on both paths; needed by Q-walk, set by the landing workflow.
- C196, item 723, new, consequential: do the compact names repeat a part by a reference? Default, the probe's: the table alone; needed by NC's second half, set by the landing workflow.
- C198, item 720: names piece 4 of climb batch 45b. Moved to (a): none.

## INDEX and the other notes

- C201, `:733`: R-1665 closed. C204, `:560`: two runs, run 1 landed. C203 (check): five lines for `workbench/reading-blocks/`.

## Held

- C65, C141, F-380. "where none of the declarations lies below the others, a call with a join of numerals is refused (R-1769)" is false. I ran `one(x: ZZ32)` beside `one(x: String)`: `one(if k = 1 then 1 else 3 end)` gives `ZZ32`, on both libraries and under walk; so do `ZZ64` beside `Boolean`, and pairs. R-1769 holds two declarations that the numerals both reach. The old line, false too ("an overloaded function refuses a join of numerals"), stays, against F-366, until a true one is written.
- C131, F-659. "a type ... under a library's name runs ... by name or on demand, and a type also by an alias": each test of a type leaves the library's out by `except`. Without it, I saw all three refused under walk, 'Type name may refer to' (`Maybe`). The text also drops R-1777, which the old line names.
- C134, F-429 and its new entry on an import's alias: ruled with F-659, whose limits on an alias move there. I found no fault in these two texts. Until then F-429 says that an alias of any object binds, though a parameterized one dies compiled (R-1775).

## For the curator

- Items 722, 723: kind and "Needed by" are the workflow's; 723's default changes a half of P-194.
- C223: five of the ten pieces, his word of 23:42 UTC on 2026-12-24, or all ten, with item 720.
- C224: he has the two faults to hear of, R-1796 and R-1797.
- No default is missing on record; no item moved to (a).

## For the coordinator

- PLAN `:288` (C194) is true at AT, but `90d118d8c4` on `main` has built all six of its points, by its message and diff. At the merge it goes to PLAN-history, with "Items 1 to 5 ..." in `:212` and the second timing in `:287`.
- `534b982d6b` on `main` says that the ten pieces are the next run and the process work holds nothing back. PLAN `:13`, `:136`, the queue's head and C223 were written before it.
- P-194 still resets the byte oracle's baselines once; PLAN `:175` says that none is needed (`perf-probes/names/REPORT.md`, 5.3).
- `owed.md`: C206 to C222, passages of `fortress-repo`; C225 to C231, defects read; C232 to C240, script, roles, `rungs.csv`, web pages, caches; C241, `BOOT.md:15`, `:55`; C242, C243. For the skill also `compiler.md:185`, `:195`, `SKILL.md:222` (`entries-report.md`).
- Does item 721 go to him with 720? The review would let its default stand.
- Left, not done: PLAN `:287`; the class check in `gate.md`; two walk tests refused compiled; `CrossComponentDispatchWalk.fss`; `ComponentStoreJUTest`'s caches; `batch-measures.py:52`; a judge's ruling on step 7's list; the emptied caches.
- Terms: schema, template, stamp; join, meet; place of a numeral, of a draw; expression and type pass; payload object; open a value; bridge, finder; cell; reach; per-site list.

## Measures

- FACTS: 945,644 to 955,061 characters (+9,417); 530 to 532 entries; openings 79,529 to 79,968; over 600, 507 to 509.
- Added, Q2: the limits by rows above; F-366, the two branches; F-348, F-340, the imported component; F-348, R-1751; F-282, the field, the cover; F-316, the point a test leaves out; F-408, the exceptions to 'Ambiguous coercion'; F-646, `parameterCount`; F-653, R-1784's two forms; F-660, a field is no method; F-97, the split by library; F-662, the 'Field x' message, function expressions.
- Added, Q3: F-126, why the name is taken; F-347, a numeral as written; F-592, `covariant`; F-646, the template; F-660, "tight"; F-27, two generics; F-97, the sum. Q4: F-348, F-653 the run; F-27 "read in the code"; F-661, F-662 the evidence. Q1: F-354, F-611 pointers.
- Removed: F-348, 40 ms of an earlier start, and an import that no class names, both false now; F-126, the skill; F-473, the rows' workaround, Q1; F-564, a test's old name, F-137, F-417, F-538, P-194, handles of a plan, Q6.
- Rows rewritten: none.

## Checks

- `words-subset.py`, cut-only and all POSITIONS: pass. `record.py apply`, `check`: pass.
- `ledger.py add`, three rows; `check`; `landing-check`: pass.
- `check-index.sh`, `plan-moves.py`, `queue-check.py`, `lengths.py`, `git diff --stat`: pass. Openings with a number: none.

## Next

- The two commits: the workflow result's `land.commits` gives them as landed on `main`.
- `Workflow({ scriptPath: '/home/user/fortress/explorations/coordinator/tools/orientation/orientation.js', args: { mode: 'update', out: '/home/user/fortress/explorations/compile-ladder/climb-batch-45/orientation/', stream: 'orientation-b45', facts: ['F-27', 'F-36', 'F-53', 'F-71', 'F-73', 'F-97', 'F-106', 'F-126', 'F-128', 'F-137', 'F-140', 'F-158', 'F-173', 'F-229', 'F-232', 'F-235', 'F-236', 'F-240', 'F-252', 'F-256', 'F-275', 'F-282', 'F-316', 'F-340', 'F-341', 'F-347', 'F-348', 'F-354', 'F-366', 'F-370', 'F-376', 'F-378', 'F-380', 'F-383', 'F-385', 'F-390', 'F-408', 'F-417', 'F-429', 'F-444', 'F-455', 'F-456', 'F-469', 'F-473', 'F-483', 'F-484', 'F-490', 'F-492', 'F-502', 'F-503', 'F-505', 'F-519', 'F-521', 'F-536', 'F-538', 'F-547', 'F-549', 'F-556', 'F-557', 'F-558', 'F-561', 'F-562', 'F-563', 'F-564', 'F-565', 'F-572', 'F-574', 'F-580', 'F-582', 'F-586', 'F-589', 'F-592', 'F-593', 'F-594', 'F-602', 'F-603', 'F-606', 'F-611', 'F-612', 'F-623', 'F-636', 'F-638', 'F-640', 'F-642', 'F-643', 'F-645', 'F-646', 'F-647', 'F-648', 'F-649', 'F-650', 'F-651', 'F-652', 'F-653', 'F-654', 'F-655', 'F-656', 'F-657', 'F-658', 'F-659', 'F-660', 'F-661', 'F-662', 'P-32', 'P-58', 'P-194'] } })`
