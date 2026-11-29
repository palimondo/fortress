<!-- Brief C's report: the defects that FACTS carries as text, how small their fixes are, and why they were not fixed when found; row 808 as the worked case, the open rows of the pilot's entries, a sample of the whole record, the ledger's growth and what fixing the small ones would take. Written 2026-11-29 for the curator's analysis after his reading of the pilot. -->

# Defects carried as text: how many, how small, and why they stay

Brief: `brief-c-defects.md` beside this file, with `brief-common.md`. Tree: `main` at `9b7082ad2d`. Scratch scripts and their outputs are in the session's scratchpad (not committed); every number below gives the command or the file that it comes from. "Measured" means a command printed it; "read" means I read it in a file; "estimated" means my judgment from a row's text and, where named, a bounded look at the code.

## The answer in short

- **Row 808 is a one-line library fix that a rung measured passing on the day it was found (2026-10-23), and left by its brief's fence.** The question "which batch fixes it" then had no default, was dropped from PLAN as a duplicate of a parked line that says "nothing waits", and no planner reads that parked list. 32 later commits edited the same file and left it, the last three batches' among them. Since then F-279 was rewritten seven times only to re-anchor its line numbers, and the row's own line numbers went stale.
- **The curator's reading needs one correction.** No skill passage teaches a workaround for row 808, or for row 607 (grep below). Their workarounds live in the rows' notes, and FACTS repeats the defects.
- **The whole record.** 569 ledger rows are open. FACTS names 274 of them, in 189 of its 339 entries. The sentences of FACTS that name an open row hold 67,194 characters, 15.7 % of FACTS (measured). The sorting's 387 defect claims stand in 205 entries. The skill has 126 lines, 50.5K characters, that name an open row (138 rows).
- **How many are small.** In a seeded random sample of 30 open rows that FACTS names, I estimate 4 small with no decision needed (13 %), 16 medium (one rung each), 3 large, 3 waiting on the curator, and 4 that close at the switch-over anyway. Of the 50 open rows that the pilot's entries name, I estimate 7 small with no decision needed. Extrapolated: about 35 of the 274 FACTS-named open rows (interval about 15 to 80), and about 75 of all 569, have a small fix and need no decision.
- **Why the stock grows.** Since October the ledger opened 590 rows and closed 444. The open stock went from 403 (1 October) to 467 (1 November) to 559 (29 November, my parse; `ledger.py count` gives 569). Planning takes rows from the last batch's review list, mostly rows that batch just opened. Older rows are parked in PLAN, and nothing routes them back. P-180's rung clause ("each rung fixes the open ledger rows that cite the files that it edits") is in no manual, and no batch has run since it was written. Taken literally it is too wide: the hub files are cited by 30 to 74 open rows each.
- **Against the consolidation.** Fixing the small defects would remove about 9K characters of FACTS (about 2 %) and about 18K of the ledger. That is small against FACTS as a whole. Most of FACTS's defect text is about medium and large defects, which stay until a rung fixes them. Fixing defects does not shrink the record much. Its real gain is the upkeep it stops: re-anchoring line numbers, rewriting rows, briefing workarounds.

## 1. The worked case: row 808 and F-279

### The defect, in plain words

Under walk, a 2-D array moved to a new origin by `shift` is a view (`SubArray2`). Any slice of that view, whether a range, a column, a row or `[:]`, starts in the wrong place: a slice of a shifted array reads elements shifted once more. A `shift` of a slice, a column, a row or an already shifted array goes out of bounds and stops with Java's `ArrayIndexOutOfBoundsException` (row 808's claim; `explorations/compile-ladder/rung-slices-list-equality/SKEPTIC.md:57-66`).

```
s = a.shift((1,1))        (* a: a 0-based 2 by 3 array; s[1,2] is a[0,1] *)
t = s[(1,2)#(2,2)]        (* the 2 by 2 slice of s that starts at s[1,2] *)
println(t[0,0])           (* should print s[1,2]; walk prints s[2,3] *)
```

Reproduced today on `main` at `9b7082ad2d`, with the program `tmp/c808/Shift808.fss` (gitignored; it is the lines above, with `a[i,j] := 10 (i+1) + (j+1)`):

    $ bin/fortress walk Shift808.fss
    s[1,2] = 12, t[0,0] = 23 (the same element)

### The fix, and how small (read, not made)

`SubArray2.subarray` computes the new view's offset as `index(on0 - bo0, on1 - bo1)` (`Library/FortressLibrary.fss:3083`). That subtracts the output's base `bo0, bo1`; it should subtract its own base `b0, b1`. The 1-D sibling does exactly that: `__SimpleSubArray1.subarray` has `o_n : ZZ32 = o - b0` (`Library/FortressLibrary.fss:2763`), and `__ImmutableSubArray1` likewise (`:2777`). So the fix changes four characters on one line, to `index(on0 - b0, on1 - b1)`. The worker ran that change in a trial and saw `XXXArray2ShiftedSlice` pass (`rung-slices-list-equality/REPORT.md:217`, `:232`; the skeptic's transcript check, `SKEPTIC.md:12`, "The trial fix of `:2816` ... was restored in the same call"). Whether the same line also cures the four shift crashes was not measured. The skeptic expects it by reading (PLAN-history.md:1145, "by the code it also covers the shift crashes the skeptic measured, which is not measured"). A rung would promote the `XXX` test (rename it, keep its asserts), add an assertion for one shift crash, and run walk's suite. `Array3` has no such override (row 808's notes).

### When it was found, by whom, and what the reports said

- Found on 2026-10-23 by the worker of climb batch 21's rung N, `rung-slices-list-equality` (commit `ff19305cca`). That rung fixed the slices of `Array2` and `Array3` based above zero (rows 793 and 794). Its skeptic measured the shift crashes and wrote them into the row (`SKEPTIC.md:57-66`, `:83`).
- The worker's report: "**The shifted `Array2`'s slice is filed as row 808 with an `XXX` test ..., not fixed**, because the brief puts every other array body out of this rung. Not taken: the one-line fix at `:2816`, which the trial run shows passing the test" (`REPORT.md:217`). It adds: "It is a candidate for the next library rung, beside the other array bodies" (`REPORT.md:232`).
- The skeptic: "Decision 7 (row 808 filed, not fixed): right by the section's 'Not yours: ... every other array body'" (`SKEPTIC.md:28`).
- The post-batch review: "The sibling site, `SubArray2.subarray` (`fss:2825`), is row 808, outside the rung by its section" (`explorations/reviews/batch-21-review.md:244`). It also says "**Missing: a default, and the question is the coordinator's**, which batch fixes a one-line defect, so its home is a candidate line" (`:491`), and "808 (a shifted `Array2`): **no candidate line**" (`:500`). The new row "has a known one-line fix, which goes to a later batch's candidates" (`:568`).

### Why it was not fixed then, and not since

1. **The brief's fence.** Rung N's section in the batch record says "Not yours: walk's half of conditional extension (row 774), ... the immutable arrays of ranks 2 and 3; every other array body" (`explorations/coordinator/CLIMB-BATCH-21.md:330`). The worker and the skeptic both cite that fence as the reason. The rule that a settled fix outside the rung's named files lands anyway came later. It is in today's `coordinator` skill (`references/batch.md:55`, "Reaching ... a file outside what the rung's section of the batch record names, does not make a settled fix contested: it lands"), but it covers a fix that a rung makes, not a fix that its brief forbids.
2. **A question with no default.** The review's routing turned the repair into a PLAN line for the curator: "Should it go to the next library rung, beside the other array bodies this rung left out? No default on record" (`PLAN-history.md:1145`).
3. **Dropped as a duplicate.** The PLAN consolidation of 2026-11-03 removed that line: "565, H, dropped ... Line 244, under 'Phase 3's candidates at its end', says the same, and row 808 holds the defect and its one-line fix" (`explorations/coordinator/tools/plan-consolidate/brief-D.md:26`).
4. **Parked.** What stays is `PLAN.md:299`, under "Off the path, parked" → "Phase 3's candidates at its end": "Row 808 ... the row's one-line fix ... passed its `XXX` test in a trial run; nothing waits." No batch's list names it. `grep -n 808` over `CLIMB-BATCH-3*.md` and `review-queue.md` finds nothing about it.
5. **Planners do not read the parked list.** Batch 36's planner took its sources from the last review's list and PLAN's phase line: "`reviews/batch-35b-review.md`, Part 5, 'The batch after' ...; `PLAN.md`, phase 4's line for climb batch 35b" (`CLIMB-BATCH-36.md:5`). The parked section is not among them.
6. **Later rungs in the same file left it.** Batches 34 (`51d6c49eb8`), 35b (`e5cf04d474`) and 36 (`2a969fed6e`) each edited `Library/FortressLibrary.fss` while row 808 was open (section 4's table). None of their reports names row 808 (grep).
7. **The rule arrived after the last batch.** P-180's rung clause dates from 2026-11-24 14:00Z (`facts-extract.sh 'history:P-180'`, `POSITIONS-history.md:4306`). Batch 36 had launched at 01:57Z that day. No code has changed in `Library/` or `ProjectFortress/src/` since batch 36 landed (`git log --since=2026-11-24T07:00 -- Library ProjectFortress/src` prints nothing). The clause is in none of the manuals: `grep 'P-180\|cite the files\|that cite'` over the `coordinator` skill, `climb-batch-workflow.md` and the `fortress-repo` skill finds only `references/records.md:75`. That line asks a worker to *read* the rows that cite a file before editing it, not to fix them.

### Where its fix is planned

Nowhere but the parked line `PLAN.md:299`. It is in no batch's list and no review-queue item.

### The text the tree carries for it today (measured, characters)

| Text | Characters |
|---|---|
| FACTS F-279 (`FACTS.md:318`); its defect part, the sentence from "`SubArray2`'s own" | 766; about 330 |
| Ledger row 808 (`fortress-gap-ledger.md:871`) | 1,032 |
| Its earlier line in `fortress-gap-ledger-history.md` | 1,065 |
| F-279's history: 8 blocks in `FACTS-history.md` | 7,446 |
| PLAN line (`PLAN.md:299`) and four PLAN-history lines | 215 and 2,352 |
| `ProjectFortress/tests/XXXArray2ShiftedSlice.fss` | 1,171 |
| The `fortress-repo` and `coordinator` skills | 0 (`grep -rn -i "808\|shifted\|SubArray2\|\.shift(" .claude/skills/` prints nothing) |
| Also built on it: a question of the record test (`process-engineering/record-test/2026-11-24/questions.md:117-125`, with its key), the ledger pass's chunk c17 (`ledger-pass/evidence/c-run2/c17/`), and the pilot's case 3 (`pilot-2/round-1.md:93-117`, F-279 rewritten from 766 to 866 characters) | not counted |

**Its upkeep, measured from the histories.** After it was added, F-279 was rewritten seven times, every time to re-anchor its line numbers in `Library/FortressLibrary.fss` after other batches' edits: on 2026-10-24, 10-30, 11-08, 11-09, 11-10, 11-16 and 11-17 (the dated lines of `FACTS-history.md`, "### F-279"). The ledger pass of 2026-11-06 rewrote row 808 (`ledger-pass/evidence/c-run2/landing.md:36`), and still its line numbers are stale: `:2828` for today's `:3083`. So the query that the skill prescribes before an edit, `ledger.py find --cites Library/FortressLibrary.fss:3083 --open --all`, prints "no row holds every word and cites Library/FortressLibrary.fss:3083". Only the stale line finds it: `--cites Library/FortressLibrary.fss:2828` prints row 808. A worker who edits line 3083 and runs the line query would miss the row. One fix would have ended all of this.

### The same mechanism: row 607, named by F-286 and F-83

`FlatString.rangeContains` uses `self.javaIndexOf(c) ∈ self.bounds[r]` (`Library/FlatString.fss:115`), so it finds only a character's first occurrence. The row states a one-line repair, `BIG ∨ [i ← self.bounds[r]] (self.get(i) = c)`. The row was opened 2026-10-03 by climb batch 9's rung S (`git log -S'| 607 |'`: `1e176516cf`). The judge ruled: "pin today's `false` in `StringPieces` and open a ledger row ... The alternative, the repair (home 1), costs a reserved walk value change outside the named sites" (`compile-ladder/rung-string-slips/JUDGE.md:28`). It left the choice to the curator: "the repair is one line. Whether to make it, a walk value change, is yours" (`:46`). Review-queue item 118 was closed at the cleanup of 2026-11-05 as settled, because "Row 607 holds the defect, pinned by a test" (`review-queue.md:1033`; `PLAN.md:388`). So the gated test asserts the wrong answer: `ProjectFortress/tests/StringPieces.fss:74-75`, "pins today's answer, false". P-180 now settles the question that the judge left open, so the row needs no decision.

## 2. The open rows that the pilot's entries name

The pilot's 49 entries (the size tables of `pilot-2/round-1.md:13-35` and `round-2.md:530-580`) name 68 ledger rows: 50 open, 16 FIXED and 2 POSITIVE-VERIFIED (rows 298 and 299, which record that something works). The brief's 17 are among the 50.

Size key, from the row's text and, where it says "code read", a bounded look at the cited lines:
- **S**: a few lines and a test.
- **M**: one rung.
- **L**: large or unknown.
- **D**: needs the curator's decision.
- **SW**: closes at the switch-over (the compiled path's own prelude).

FACTS chars: characters of the FACTS sentences that name the row (a sentence that names several rows counts for each), and the entries that hold them (`rowchars.py`, scratch).

| Row | What it is | D? | Fix | FACTS chars, entries |
|---|---|---|---|---|
| 112 | walk and compiled accept a `var` field in a `value` object; the library's `Lazy` declares one | D (Lazy's design) | M | 224, F-374 |
| 322 | compiled: `atomic`/`try`/`label` as a later argument fails verification | no | M | 659, F-373 F-374 |
| 354 | checker refuses an api type extending a trait whose `comprises` has `...` | no | M | 349, F-64 F-72 |
| 407 | walk overflows the stack on `comprises T` of its own parameter; a patch exists, unapplied | no (spec silent on listing a bare variable, F-171; the overflow is wrong either way) | S | 218, F-62 F-171 |
| 430 | walk's ambiguity message names its two declarations in hash order | no | S (order the pair by a stable key) | 425, F-232 F-108 |
| 436 | walk: empty or filtered `SUM` over a user group casts `0`, `CastError` | no (P-78 names the repair) | M | 297, F-243 F-131 |
| 442 | the prelude lacks conversions the number chapters state | no | SW | 264, F-138 F-173 |
| 487 | checker reads `comprises` at immediate subtypes only, across units | no | M | 896, five entries |
| 489 | checker's `comprises` rule reads the subtrait's own variable names | no | M | 397, F-72 F-171 |
| 490 | checker matches extenders by a name's text (`TypeHierarchyChecker.scala:410`, code read) | no | S | 397, F-72 F-171 |
| 496 | compiled: generic beside plain, reached at `Any`, dies | no | L (phase 5's dispatcher) | 441, F-136 F-273 |
| 506 | checker caps coercion combinations at 64 | no | M | 211, F-73 |
| 507 | checker's coercion attempt refuses an untyped function argument | no | M | 375, F-73 F-78 |
| 509 | the paths run one generic body at different instances (deliberate, P-59) | D | L (P-12's step) | 97, F-137 |
| 510 | walk: a typed binding does not fix a call's result-only static argument | no | M | 828, three entries |
| 511 | walk: no promotion through varargs or a tuple parameter | no | M | 553, F-92 F-137 |
| 538 | compiled: a generic reached at run time instantiated at the value's type | no | L (phase 5) | 161, F-273 |
| 559 | compiled: no run-time class for an intersection type | no | L | 336, F-76 F-78 |
| 587 | walk: an untyped lambda's result is `BOTTOM` | no | M | 809, F-141 F-173 |
| 589 | walk: a generic not applicable with several minimal common supertypes | D ("F-141 holds the repair for the curator") | S-M | 725, F-77 F-141 |
| 591 | walk: two unrelated bounds meet to nothing | no | L (walk has no intersection) | 600, F-141 |
| 592 | walk: a parameter fixed through another's bound (deliberate) | D | M | 192, F-141 |
| 607 | `FlatString.rangeContains` finds the first occurrence only (code read) | no, by P-180 | S | 338, F-83 F-286 |
| 612 | walk: an upper-bounded parameter whose bound names another keeps `BottomType` | no | M | 600, F-141 |
| 616 | walk: two upper bounds it cannot meet | no | L (as 591) | 600, F-141 |
| 641 | compiled: `inATransaction()` check before every mutable access, a speed cost | no | L (a design of the code generator) | 359, F-358 F-374 |
| 663 | walk: tuple against a tuple type over an open self-bounded parameter | D (CONTESTED) | M | 253, F-143 |
| 665 | walk's load check skips generic objects | no | M | 128, F-144 F-145 |
| 705 | walk: a call as an argument gets no expected type | no | M | 448, F-221 F-228 |
| 716 | walk: an empty reduction with no directing type takes the operator's bound | no | M | 654, F-143 F-228 |
| 717 | walk: a nested comprehension built at run-time element types | no | M | 392, F-228 |
| 744 | walk: written static arguments on a plain beside a generic dotted method | no, if `overloading.tex:149-151` settles it (batch-35b-review.md:63, :318) | M | 303, F-248 F-405 |
| 808 | the worked case (code read) | no | S | 270, F-279 |
| 824 | walk: a pure list's strided subscript at run-time element types | no | M | 262, F-285 |
| 825 | walk: comprehension at an open self-bounded parameter, `CastError` | D (CONTESTED) | M | 348, F-143 |
| 841 | walk compares no component with its apis (check commented out) | no | L | 266, F-297 F-370 |
| 842 | export check refuses a getter for an api field (`ExportChecker.scala:878-890`, code read: one more case mirroring `:867-873`) | no | S | 772, F-294 F-297 |
| 984 | compiled: a nested `atomic` is not atomic against its outer block's writes | no | L | 95, F-351 |
| 1007 | checker: an unwritten reduction with two static parameters | no | M | 220, F-364 |
| 1008 | walk: a reduction not instantiated by a method's, field's or variable's declared type | no | M | 198, F-364 |
| 1009 | checker: reference to an overloaded generic as a value | no | M | 140, F-365 |
| 1010 | checker stops, 'F is not in the kind env' | no | M | 140, F-365 |
| 1012 | checker accepts a generic reference at a non-arrow type | no | M | 231, F-365 |
| 1013 | compiled: a functional method of a generic trait named as a value, `NoSuchMethodError` | no | M | 231, F-365 |
| 1015 | checker reports a reduction body's error as the operator's refusal | no | M | 220, F-364 |
| 1018 | walk: generic function at an arrow over the callee's parameter | no | M | 180, F-367 |
| 1019 | walk: an immutable top-level arrow binding keeps the generic | no | M | 180, F-367 |
| 1020 | walk: a local function with its own static parameters stops | no | M | 126, F-367 |
| 1021 | walk: a generic reference instantiated at each application (design limit, P-12) | D | L | 271, F-367 |
| 1043 | checker: no `AtomicExpr` case in the numeral join (`Functionals.scala:1397-1455`, code read: the four matchers have `SDo`, `SIf`, `SCaseExpr`, `STry` and no atomic) | no | S | 280, F-374 |

**Tally of the 50, by fix size:**
- S: 7 (407, 430, 490, 607, 808, 842, 1043), none needing a decision; their FACTS sentences hold 2,700 characters.
- S-M or M: 32.
- L: 10.
- SW: 1 (442).
- Across those sizes, 7 need a decision: 112, 592, 663 and 825 (M), 589 (S-M), 509 and 1021 (L).

Many rows share one mechanism. Rows 587, 589, 591, 612 and 616 all come from walk's inference in `EvaluatorBase.java`, as F-141 says. Rows 1007 to 1021 come from one rung's generic references. So a rung would take them in groups.

## 3. The whole record

**Open rows by status** (`ledger.py count`): NEGATIVE-VERIFIED 497, NEGATIVE-BOUNDED 31, CONTESTED 41, so 569 open. Beside them are 118 POSITIVE-VERIFIED (records that something works) and 460 closed (FIXED 426, DUPLICATE 29, RETIRED 5). By kind, over all 1,147 rows: implementation gap 724, library bug 106, library gap vs spec 65, design limit 113.

**What FACTS names** (`rows.py`, scratch: a parse of "row N", "rows N and M" and "rows N to M"; measured):
- FACTS names 372 distinct rows: 274 open (240 NEGATIVE-VERIFIED, 22 CONTESTED, 12 NEGATIVE-BOUNDED), 94 FIXED and 4 POSITIVE-VERIFIED.
- The 274 open rows stand in 189 entries.
- The sentences of FACTS that name an open row hold 67,194 characters, 15.7 % of FACTS's 427,454. Sentences that name a FIXED row hold another 19,752.

**The sorting's defect claims** (`map.json` with the twelve `claims-*.md`; `defects.py`, scratch):
- 387 claims of the kind "defect", in 205 entries. The whole lines of those 205 entries hold 282,831 characters.
- The claims files' sentences for those 387 claims hold 40,776 characters, 15.9 % of all claim sentences (256,353). The claims paraphrase FACTS at about 0.6 of its length, so this agrees with the direct measure of about 67K.
- 19 entries have the shape "mostly a defect" (17,980 characters).
- The 387 claims name 282 rows: 268 open, 12 FIXED and 2 POSITIVE-VERIFIED.

**The skill.** 126 lines of the `fortress-repo` skill (without `sources.md`) name an open row. They hold 50,506 of its 230,303 characters and name 138 distinct open rows: `compiler.md` 56 lines, `interpreter.md` 34, `revival-changes.md` 31. A line counts whole, so this is an upper bound on the skill's text about open defects.

**A random sample of 30 of the 274** (seed 20261129, `random.sample`): rows 23, 24, 121, 254, 339, 349, 405, 413, 480, 481, 513, 527, 528, 597, 663, 705, 787, 814, 825, 830, 831, 833, 982, 999, 1008, 1025, 1082, 1098, 1133, 1143.

| Row | What it is | D? | Fix | FACTS chars |
|---|---|---|---|---|
| 23 | walk: `T[n]` with a `nat` parameter does not unify with a built array | no | M | 168 |
| 24 | walk reads `T^n` as its own aggregate, not the library's arrays | no | M | 84 |
| 121 | the generator form of a `test` declaration is unimplemented | no | M | 455 |
| 254 | a mismatched `DOT` fails as a dispatch error no `catch` takes | no | M | 374 |
| 339 | compiled: a generic at the void type `()`, `AbstractMethodError` | no | M | 539 |
| 349 | the prelude lacks 17 of 25 checked getters | no | SW | 217 |
| 405 | an untyped value parameter refused compiled, fails under walk | no | L | 761 |
| 413 | compiled: dispatched arm with a concrete generic bound; "a six-line fix of those two methods, shown" | no | S | 393 |
| 480 | checker's `case` picks `=` for a guard typed by a type variable bounded by `Contains`; fix stated | no | S | 229 |
| 481 | compiled: a range's `=` is identity (prelude) | no | SW | 138 |
| 513 | walk: a generic trait's coercion with its own static parameter not applied | no | M | 482 |
| 527 | walk: an array of static size 2^31 to 2^32-1 stops at its factory; fix stated | no | S | 208 |
| 528 | compiled: the prelude's `RR32` `=` recurses | no | SW | 651 |
| 597 | walk: an object expression not read against `comprises` | no | M | 164 |
| 663 | (pilot) | D | M | 253 |
| 705 | (pilot) | no | M | 448 |
| 787 | walk: a `where` clause stops the exclusion test | no | M | 594 |
| 814 | an `except` clause listing an infix operator leaves it imported | no | M | 306 |
| 825 | (pilot) | D | M | 348 |
| 830 | `Library/Avl.fss` stops at name binding: 25 getters named without a receiver | no | S (mechanical) | 113 |
| 831 | lifted coercion's self type names a `where` variable outside the trait | no | M | 382 |
| 833 | walk cannot run the compiled checker (P-12's step) | no | L | 331 |
| 982 | compiled: the prelude's reductions never fork | no | SW (the prelude's files go at the switch-over) | 550 |
| 999 | walk's load check refuses two valid generic pairs (by reading) | no | M | 149 |
| 1008 | (pilot) | no | M | 198 |
| 1025 | walk: an array literal assigned to an array variable is not built | no | M | 178 |
| 1082 | compiled: a number type named as a value | no | M | 439 |
| 1098 | compiled: an api function met by a wider declaration, `NoSuchMethodError` | D (CONTESTED, review-queue item 616) | M | 974 |
| 1133 | walk: generic dotted methods differing only in bounds refused at load | no | M | 303 |
| 1143 | compiled: a covered tie runs the first declaration by place (P-181) | no | L | 169 |

**Tally of the sample:**
- S with no decision: 4 (413, 480, 527, 830), 13 %; Wilson 95 % interval 5 % to 30 %.
- M with no decision: 16.
- M needing a decision: 3 (663, 825, 1098).
- L: 3.
- SW: 4.

**Estimate.**
- About 35 of the 274 FACTS-named open rows have a small fix and need no decision; the interval is 15 to 80.
- The pilot's 50 give a similar share: 7, or 14 %.
- If the rows that FACTS does not name are alike, about 75 of all 569 open rows are small and need no decision.
- About 13 % of FACTS-named open rows wait on the switch-over, and about 10 % to 14 % need a decision.
- Most open rows, about 55 % to 65 %, are one rung each, and most of those are the walk interpreter's or the checker's inference and dispatch. Medium is where the defect text sits.

This is an estimate from the rows' text. For 6 rows (808, 607, 1043, 842, 490, 413's stated fix) I looked at the code; for the rest I did not.

## 4. Why the stock grows

**Rows opened and closed, by month** (measured: the ledger at the last commit before each date; opened = the rise of the highest row number, since numbers are never reused; closed = the rise of FIXED, DUPLICATE and RETIRED; `growth.sh`, scratch). The ledger file starts on 2026-09-08 (`b9c8ee33e5`, "Merge the three microGPT runs' gap findings into one verified ledger").

| Span | Opened | Closed (of them FIXED) | Open at its end |
|---|---|---|---|
| 8 Sep – 1 Oct | 558 (the file began with 83 rows merged from earlier runs) | 14 (11) | 403 |
| October | 314 | 262 (236) | 467 |
| 1 – 29 November | 276 | 182 (177) | 559 |
| of it, 1–8 Nov | 74 | 47 | 492 |
| 8–15 Nov | 54 | 44 | 502 |
| 15–22 Nov | 103 | 62 | 543 |
| 22–29 Nov | 45 | 29 | 559 |

My parse leaves 13 rows' status unread, so it gives 559 open where `ledger.py count` gives 569. Since 1 October the ledger closed 0.75 rows for every row it opened. The open stock grows by 65 to 90 a month.

**The last five batches.** "Cited at base" counts the rows open at the batch's base whose text cites, in backticks, a file that the batch's rung commits edited, by file name (`cited.py`, scratch; commits from each review's header line; tests and `explorations/` left out).

| Batch | Code files edited | Open rows citing them at base | Of those, closed by the batch | All rows closed | Rows opened |
|---|---|---|---|---|---|
| 34 (11-20) | 10 | 119 (`FortressLibrary.fss` 59, `CodeGen.java` 32) | 4 | 4 | 6 |
| 34b (11-21) | 30 | 19 | 0 | 2 | 6 |
| 35 (11-23) | 9 | 78 | 6 | 8 | 8 |
| 35b (11-23) | 7 | 152 (`FortressLibrary.fss` 57, `.fsi` 40) | 3 | 7 | 10 |
| 36 (11-24) | 20 | 184 (`FortressLibrary.fss` 57, `CompilerBuiltin.fss` 30, `Functionals.scala` 27) | 10 | 13 | 8 |

- **What they fixed.** Almost every close is a row that the batch's plan named. 23 of the 34 closes in all were rows citing an edited file, nearly all named in the plan. The batches did not sweep the other rows that cite those files.
- **What they reported as left, and why** (read).
  - 35 and 35b, "the housekeeping batches of P-180", report a balance: 8 closed against 8 opened, then 7 against 10. Of 35b's 10 new rows, "five older defects that the probes found beside the work" and four "remaining forms of the closed rows" (`reviews/batch-35b-review.md:116-120`). "Of the 18, 12 are older defects or remaining forms that the batch's probes found, so the balance measures finding as much as fixing" (`:124`).
  - 36 lists what it leaves: row 996, "it is not small, so it waits"; row 1098, waiting on review-queue item 616; and "the rest of the review's list ... as size allows; it does not allow" (`CLIMB-BATCH-36.md:363-369`). Its review hands rows 1131, 1132 and 1135 to "climb batch 37" (`reviews/batch-36-review.md:150-154`).
  - No rung report accounts for the open rows that cite the files it edited. The rule asking for it came after these batches.
- **Two rows that are "a line" by reading were opened, not fixed.** Batch 35 opened 1110 and 1111 ("by reading the fix is that rethrow alone", `batch-35-review.md:160`). Batch 35b opened 1121 and 1122 ("a line or two by reading", `batch-35b-review.md:121`).

**Does planning choose rows to fix, and where.** Yes, but from a narrow source:
- The planner reads the last post-batch review's Part 5, "The batch after", and PLAN's line for the phase (`CLIMB-BATCH-36.md:5`).
- The review fills that list with what its batch opened or left (`batch-36-review.md:150-154`).
- The batch manual's routing step lets a row be "filed with a batch or as a parked line of `PLAN.md`" (`explorations/coordinator/climb-batch-workflow.md:298`).
- The parked lines of `PLAN.md:245-825` ("Off the path, parked" and the per-batch lists "listed for his review") name 273 rows, 197 of them open (measured with the same parse). No step reads them back into a plan.
- The `coordinator` skill's `references/batch.md` has no rule on choosing rows to fix, and does not carry P-180's rung clause (grep above).
- Taken literally, the clause would hand a rung 30 to 74 rows: 74 open rows cite `Library/FortressLibrary.fss` (`ledger.py find --cites Library/FortressLibrary.fss --open --all | grep -c '^[0-9]'`). So it needs a narrower trigger, such as the rows that cite the lines or declarations that the rung edits, or the rows marked small.

## 5. What it would take

- **Rungs.**
  - Most small fixes group by area: the library (808, 607, 830, 527), the checker (490, 842, 1043, 480), walk (430, 407) and the code generator (413). At four to six small fixes per rung, test first, about 35 rows is 6 to 9 rungs, two batches of four rungs.
  - All about 75 small open rows would be 13 to 19 rungs, four to five batches.
  - For scale: batch 36's plan priced a run of four rungs at about 5.6 million tokens, and its landing's own work comes on top, 5.78 million at batch 35's landing (`CLIMB-BATCH-36.md`, "Cost and time"). Small-fix rungs should cost less than those rungs, but the fixed roles do not shrink.
- **What would leave the record with about 35 rows.**
  - FACTS: about 35 × 245 = 8.6K characters of sentences that name them (the mean of 67,194 over 274), about 2 % of FACTS.
  - Ledger: each closed row shrinks from a mean of 1,028 to 501 characters (open and FIXED rows, measured), about 18K in all.
  - Skill: little, since neither 808 nor 607 is in it. The skill's 126 lines name 138 open rows, and I did not check how many of them are small.
  - Tests: the `XXX` tests promoted, of 702 `XXX` names in the three test folders.
- **What would leave with about 75 rows.** About 18K of FACTS (4 %) and about 40K of the ledger.
- **The larger saving is upkeep, which I did not measure in tokens.** For row 808 alone: seven rewrites of F-279, a ledger-pass rewrite, a PLAN item and its removal, a record-test question, and a pilot case.

## Where the evidence goes against the consolidation, or against earlier analysis

- **The defect text is not mostly small fixes.** It is about 16 % of FACTS (67K), and small fixes with no decision account for about an eighth of it. A fix-first push would cut FACTS by 2 % to 4 %, not by the 10 % to 27 % that the pilot's rewriting reached. It is cheaper per character removed, though, and it removes the defect.
- **The curator's premise "teaching the workers to work around it in the skill" does not hold for the two cases he named.** Rows 808 and 607 are not in the skill. It does hold more widely: 126 skill lines name 138 open rows.
- **The pilot's rule "the defect's description goes to the defect's row" did not shrink F-279.** The hand writer kept the defect whole after the cold read and the entry grew by 100 characters (`pilot-2/round-1.md:103-116`). Moving text from FACTS to the row does not remove it from the record. Fixing the row does.
- **The earlier routing treated "which batch fixes a one-line defect" as a question for the curator** (`batch-21-review.md:491`). P-180 now answers it in general. Under P-180 the rows 808 and 607 need no decision.

## Defects

- **Row 808 reproduced on today's `main`** (section 1). Its ledger row is accurate in substance. Its line citations are stale: `:2828`, `:2515`, `:2727-2734` and `:2448-2453` are now `:3083`, `:2761-2765`, about `:2982-2990` and about `:2696-2701`, as the pilot's round 1 already proposed (`pilot-2/round-1.md:502`). Because of this, `ledger.py find --cites Library/FortressLibrary.fss:3083` misses the row. I wrote nothing to the ledger, as the brief asks.
- **Row 607's test pins the wrong answer** (`StringPieces.fss:74-75`). The test is the row's reproducer, so a fix has to flip those two assertions.

## Decisions

- **The sample** is drawn from the 274 FACTS-named open rows, not from all 569, as the brief asks. It is seeded, so it can be drawn again. Four sampled rows overlap the pilot's set (663, 705, 825, 1008), and each keeps the same estimate in both tables.
- **The size key** follows the brief: S = a few lines and a test, M = one rung, L = large or unknown. I added SW for rows that close at the switch-over, because fixing the prelude that the switch-over deletes would be wasted.
- **Row 407 is S.** The open question whether a bare type variable may be listed in `comprises` (F-171) does not make the stack overflow right, so it needs no decision.
- **Row 1012 is M, not S.** Refusing such references might refuse programs that compile today.
- **"Characters of FACTS that describe a row"** is the FACTS sentences that name it. A sentence that names several rows counts for each in the per-row tables, and once in the whole-record total of 67,194.

## For FACTS

None. This work established facts about the record and the process, not about the tree.

## Commands I worked out

All scripts are in the scratchpad, not committed:
- `rows.py`: parses "row(s) N…" out of FACTS, joins it with `ledger.py heads`, and counts the rows named by status, with the entries and characters.
- `defects.py`: joins `map.json`'s claims (kind and rows) with the claim sentences of the twelve claims files, matched by entry and number; all 387 defect claims matched.
- `rowchars.py`: the characters of the FACTS sentences that name a given row.
- `growth.sh`: the ledger's highest row and its statuses at each date, read with `git show <commit>:explorations/fortress-gap-ledger.md`.
- `cited.py`: for each batch, the code files its rung commits edited, against the rows open at its base that cite them.

## Questions for the curator (decisions not taken)

1. **Should P-180's rung clause be narrowed and written into the batch manual and the `coordinator` skill?** Today it is in neither, and taken literally it covers 30 to 74 rows per hub file.
   - (a) Each rung fixes the rows that cite the lines or declarations that it edits and need no decision.
   - (b) The planner adds one small-fix rung per batch from the parked rows.
   - (c) A dedicated batch, or two, fixes the about 35 small FACTS-named rows before the consolidation, so that their text leaves with them.
   - No default on record. The evidence above favours (b) or (c) for the stock, and (a) for the flow.
2. **Should the parked lists of `PLAN.md` be a planner's source?** They name 197 open rows, and nothing reads them back. Without that, a row like 808 waits for good.

## Not done or not established

- The 30-row sample's estimates are from the rows' text. I read the code only for 808, 607, 1043, 842 and 490. I did not run any fix, by the brief's word.
- I did not check whether the one-line fix cures row 808's shift crashes. The skeptic's reading says so; nobody has measured it.
- I did not count how many of the skill's 126 row-naming lines are small fixes, nor the token cost of the upkeep of row 808.
- The batch table matches rows to edited files by file name, not path or line. Two files of one name would both count. It matches the reviews' own close counts within one row (batch 36: 13 against the review's 14).
