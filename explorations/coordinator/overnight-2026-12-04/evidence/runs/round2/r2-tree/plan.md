<!-- The plan of the re-sort's round-2 chunk "r2-tree" (9 entries of FACTS, from the map's chunks "harness", "classes", "export", "arrays" and "runtime"): the entries that round 1 held on a fact of the tree, F-373 and F-374 for their few words of whose a decision is, and F-290 and F-229 for the four held rows that name them, with their parts that cross chunks as they stand after the night's landings, by hand, then the sorting map's lines by map-lines.py; the clarity workflow's re-sort mode reads it, with findings.md beside it. -->

# The plan of the chunk "r2-tree"

Round 2 of the re-sort of FACTS. Its entries come from five chunks of the sorting map (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), each run in `explorations/coordinator/overnight-2026-12-04/runs/chunks/<chunk>/` and landed: runtime at `eaa08de31`, with no hold (`overnight-2026-12-04/tests/runtime/gate.md`), and, with holds, harness at `e1f0ca96b` (`overnight-2026-12-04/tests/harness/gate.md`; `judge/FJ-harness.md`), classes at `78012a770` (`tests/classes/gate.md`; `judge/FJ-classes.md`), export at `ca0d11e17` (`tests/export/gate.md`; `judge/FJ-export.md`) and arrays at `63c3f1451` (`tests/arrays/gate.md`; `judge/FJ-arrays.md`). `findings.md` beside this file gives, for each entry and each held row, the fault, the right reading and its ground.

## The entries

- **Held at round 1; each keeps its line as on `main`:** F-112, F-162 and F-283 (harness), F-23 (classes), F-235 (export). Round 1's text of each is in `runs/chunks/<chunk>/proposals.apply`, its placement of each claim in `proposals.md`, and its checks in `check.md` and `judgement.md` there.
- **Landed at round 1:** F-373 and F-374 (runtime), each for the sentence that `findings.md` names. F-290 (export) and F-229 (arrays), for their rows: each line stays as round 1 wrote it, and the rows that name it and were held land rewritten here, without the entry's number, with their faults repaired: R-308, R-833 and R-1172 (F-290), R-1079 (F-229).

## Changed since the map's base, `274357bd3`, by more than row citations

- F-290, F-229, F-373 and F-374: rewritten by round 1 (export `ca0d11e17`, arrays `63c3f1451`, runtime `eaa08de31`); F-229 holds F-159, merged into it.
- R-308: export's applier repointed its "(R-412, F-289)" to "(R-412, F-111)" in the held line, since F-289 merged into F-111.
- F-112, F-162, F-283, F-23 and F-235: row citations only.

## Receivers: entries outside the chunk that take a claim from it

- None.

## Givers: entries outside the chunk that send a claim to it

- F-365 (chunk inference, landed at `efa97ac60`) keeps its claim 7 for F-235, export's home for it (export's judge: "F-365's claim 7 in F-235, not F-65"), in these words: "The memo of normalized arrow types keys an arrow type by its static parameters too, so that a generic function's type and an instance written alike are not taken for each other (`normalizeArrowTypeMemo`, `TypeAnalyzer.scala`; gated by `compiler_tests/GenericFunctionAsValueSameNameCompiled`; `compile-ladder/rung-static-argument-inferred/SKEPTIC.md`, its finding on the memo)." F-235 takes it with its test; F-365 keeps it until this chunk lands, and its applier then cuts it from F-365 by these words and repoints each line that cites F-365 for it to F-235 (the pilot's line "cut it from F-365 ... to F-65" did not apply at export's landing, F-235 being held: `reports/apply.md`, export, step 7).

## The judges' lines for these entries

- `judge/FJ-harness.md`, section 1: "The next run of both. F-112: keep claims 1, 2 and 4 as facts of the corpora, drop the skill pointer (claim 6) and the history (claim 5, which `sources.md:161` may cite directly beside the title), and put the question of claim 3's owner (the coordinator's manual or the curator) to him as the map asked. F-162: keep claims 1 to 4, drop the skill pointer (claim 5)." The question whether F-112 and F-162 leave FACTS is the curator's (`overnight-2026-12-04/QUEUE.md`, "Do F-112 and F-162 leave FACTS?"); its default is that both stay.
- `judge/FJ-harness.md`: F-283's "next run drops the skill clause and keeps 'The demos run in no suite; P-79 keeps them running.'"
- `judge/FJ-classes.md`, section 4: "Of F-23: 'and' for 'so'."
- `tests/export/gate.md`, "The holds", and `judge/FJ-export.md`: F-235's repair and R-308's; `runs/chunks/export/judgement.md`, "For the coordinator": R-1172's and R-833's.
- `judge/FJ-arrays.md`, section 5: "R-1079's release sentence from R-1091's notes".
- `tests/runtime/gate.md`, gate 1: F-373's and F-374's new lines dropped "the curator has not decided" them, applied since the test showed their readers unaffected (R07's item 5 excepts such an entry from a hold; its rule 5 is the form); F-373's new words rightly give R-1040 to walk's gap, not to the curator.

## The sorting map's lines for these entries

Data from the sorting map, ../../sorting-map-2026-12-02/map.json (MAP.md beside it, sections 3 to 5), and the claims files beside it. For each entry: the map's line, which gives its disposition; the subjects of its claims, each with the entry that owns it; where each part goes; its claims as the claims file numbers them. Each other entry is marked as in this chunk or not.

### F-373
- The map's line: F-373 · rewritten in place: "the code generator: label and exit" (owner) · defects: R-1042 (9); R-1040 (10); R-1041 (11); R-890 (12); R-322 (13); R-340 (14) · refreshed.
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: G-exit "the code generator: label and exit", owner F-373 (claims 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16); R-tx "the compiled runtime: transactions and atomic expressions", owner F-351 (claims 6).
- Defect: claim 9, ledger row 1042.
- Defect: claim 10, ledger row 1040.
- Defect: claim 11, ledger row 1041.
- Defect: claim 12, ledger row 890.
- Defect: claim 13, ledger row 322.
- Defect: claim 14, ledger row 340.
- Group of overlap O19, "Exits and transactions": an exit out of an atomic block (R-1041, R-322); with F-351 (not in this chunk, chunk runtime), F-374 (in this chunk), F-401 (not in this chunk, chunk runtime).
- Group of overlap O94, "R-340 and R-890": label and exit (R-340 with F-37, R-890 with F-315); with F-37 (not in this chunk, chunk sizes), F-315 (not in this chunk, chunk sizes).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role mechanism, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role requirement, fate stays
  - claim 8: fate stays
  - claim 9: fate stays
  - claim 10: fate stays
  - claim 11: fate stays
  - claim 12: fate stays
  - claim 13: fate stays
  - claim 14: fate stays
  - claim 15: role evidence, fate stays
  - claim 16: fate stays
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-373 "The compiled path runs `label` and `exit`"

Claims:
1. The compiled path runs `label` and `exit`: an exit is a thrown `LabelExit` that names one evaluation of its label block, and reaches it from a loop's body and from another task — the code generator: label and exit — property
2. `CodeGen.forLabel` makes a new target for each evaluation and takes the exits that name it in a handler; `CodeGen.forExit` throws `LabelExit.of(value, target)` — the code generator: label and exit — detail
3. A function expression or a task whose body exits captures the target as it captures any immutable variable — the code generator: label and exit — property
4. A group of forked arms joins the arms it forked before the exit passes it: at four threads each forked iteration of a parallel `for` runs to its end or its own exit, and the label's value is the first arm's exit in the arms' order; at one thread later iterations do not run — the compiled runtime: label and exit in tasks — property
5. No `catch` clause takes an exit — the code generator: label and exit — property
6. An exit out of an `atomic` block commits the block's transaction (F-401) — the compiled runtime: transactions — pointer
7. So the one library's `Indexed.indexOf` compiles in its own form, and R-81 is fixed — the code generator: label and exit — history
8. Three compiled answers were chosen as the path was built and the curator has not decided them; walk answers each otherwise — the code generator: label and exit — choice
9. Where the block is evaluated again inside itself, an exit leaves the evaluation in which its function was made (R-1042) — the code generator: label and exit — defect (R-1042, CONTESTED)
10. A `catch` of `Exception` does not take an exit compiled (R-1040) — the code generator: label and exit — defect (R-1040)
11. An exit after its label block has completed is an uncaught `LabelExit` that ends the program (R-1041) — the code generator: label and exit — defect (R-1041, CONTESTED)
12. A `finally` clause on the exit's way does not run (R-890) — the code generator: label and exit — defect (R-890)
13. A label block as a call's later argument fails verification (R-322) — the code generator: label and exit — defect (R-322)
14. A label block whose value joins a numeral with a number stops the code generator (R-340), though by P-50 the numeral takes the label's expected type; a program binds the numeral to a typed variable first — the code generator: label and exit — defect (R-340)
15. Test `compiler_tests/LabelExitCompiled`, which fails with 'Can't compile Label' without the two methods — the code generator: label and exit — tests
16. Detail in `rung-label-exit/REPORT.md` — the code generator: label and exit — pointer

Overlap:
- 1, 3, 5: F-351 ("commits the transaction on an exit, a `LabelExit`, and throws the exit on"); F-401 (the exit through an `atomic` block); F-87 (the checker's contexts include "a `label` body and each value that an `exit` gives"); F-393 (a local variable at a label, `rung-label-local-verify`). Searched [LabelExit], [label].
- 4: none found. Searched [forked arms], [first arm].
- 8: none found. Searched [curator has not decided them] with [label].
- 9, 11: F-401 ("Neither path tells an exit to an enclosing label from one to a label block that has completed … (R-1041)"). Searched [R-1040], [R-1041], [R-1042].
- 10: none found in FACTS. The scout quotes `compiler.md:151` "Under walk, a `catch` clause of the library's `LabelException` takes it", where the entry names `Exception`; reported, not judged.
- 12: F-315 ("the `finally` clause does not run (R-890)"). Searched [R-890].
- 13: F-374 ("with the block's limits (R-322)"). Searched [R-322].
- 14: F-37 ("fails in code generation, with a size or without (R-340)"). Searched [R-340].
- 7: F-352 (`label` (R-81) among the scratch tree's hacks). Searched [R-81].

Checks: sound as checked; R-81 FIXED; R-322, R-340, R-890, R-1040 NEGATIVE-VERIFIED; R-1041, R-1042 CONTESTED, which the entry calls "chosen … the curator has not decided", agree by the scout.

Shape: mostly a defect: one subject (the code generator: label and exit) with six rows and three undecided choices.
Title: compiled `label` and `exit` by a thrown `LabelExit`; the body serves it, but half of it lists rows.
~~~

### F-374
- The map's line: F-374 · split: keeps "the compiled runtime: the cells of mutable variables and var fields" (owner) · parts: "the compiled runtime: transactions and atomic expressions" (7 with 8) to F-351, copying 12, 13 · defects: R-641 (5); R-322 (7); R-112 (10) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: R-cells "the compiled runtime: the cells of mutable variables and var fields", owner F-374 (claims 1, 2, 3, 4, 5, 6, 9, 10, 11, 12, 13); R-tx "the compiled runtime: transactions and atomic expressions", owner F-351 (claims 7, 8).
- A part goes to another entry: claim 7, subject "the compiled runtime: transactions and atomic expressions", owner F-351, to F-351 (not in this chunk, chunk runtime).
- Defect: claim 5, ledger row 641.
- Defect: claim 7, ledger row 322.
- Defect: claim 10, ledger row 112.
- Group of overlap O2, "The transaction check on a mutable local": the check at each use of a mutable local in a loop (R-641); with F-12 (not in this chunk, chunk runtime), F-40 (not in this chunk, chunk sizes), F-358 (not in this chunk, chunk runtime).
- Group of overlap O19, "Exits and transactions": an exit out of an atomic block (R-1041, R-322); with F-351 (not in this chunk, chunk runtime), F-373 (in this chunk), F-401 (not in this chunk, chunk runtime).
- Group of overlap O79, "Equality": =/=, SEQV, Number's equality; with F-131 (not in this chunk, chunk integers), F-280 (not in this chunk, chunk integers), F-324 (not in this chunk, chunk integers), F-326 (not in this chunk, chunk integers), F-328 (not in this chunk, chunk natives), F-341 (not in this chunk, chunk numerals), F-343 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role requirement, serves 1, fate stays
  - claim 5: role requirement, serves 1, fate stays
  - claim 6: role condition, serves 1, fate stays
  - claim 7: role claim, fate move F-351
  - claim 8: role condition, serves 7, fate move F-351
  - claim 9: role requirement, serves 1, fate stays
  - claim 10: role condition, serves 1, fate stays
  - claim 11: role requirement, serves 10, fate stays
  - claim 12: role evidence, serves 1, 2, 7, fate stays, copies F-351
  - claim 13: role evidence, serves 1, 7, fate stays, copies F-351
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-374, "A compiled object's `var` field lives in a cell that the object holds, and an atomic ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-374 · split: keeps "the compiled runtime: the cells of mutable variables and var fields" (owner) · parts: "the compiled runtime: transactions and atomic expressions" (7, 8) to F-351 · out: history 4; detail 11 · defects: R-641 (5); R-1043 (8); R-112 (10).
- Now: F-374 · split: keeps "the compiled runtime: the cells of mutable variables and var fields" (owner) · parts: "the compiled runtime: transactions and atomic expressions" (7 with 8) to F-351, copying 12, 13 · defects: R-641 (5); R-322 (7); R-112 (10) · refreshed.
- Claims:
  - c1 · property · claim · the compiled runtime: the cells of mutable variables and var fields · On the compiled path a `var` value parameter or `var` field of an object is a `MutableFValue` cell in a `public final` JVM field, made by the constructor → stays
  - c2 · property · mechanism of c1 · the compiled runtime: the cells of mutable variables and var fields · Each read and write checks `BaseTask.inATransaction()` and goes through the transaction or the cell, by the code of a top-level `var`, and a loop body or function expression in the object's method captures the cell → stays
  - c3 · choice · claim · the compiled runtime: the cells of mutable variables and var fields · The batch's planner chose the cell as a default, and the curator has not decided it → stays
  - c4 · property (on 2026-11-24 history) · requirement of c1 · the compiled runtime: the cells of mutable variables and var fields · So an `atomic` block tracks a `var` field. → stays
  - c5 · defect · requirement of c1 · the compiled runtime: the cells of mutable variables and var fields · Every access of a `var` field pays the transaction check, outside `atomic` too (R-641) → stays; description to R-641
  - c6 · property · condition of c1 · the compiled runtime: the cells of mutable variables and var fields · A field without `var` holds its value and has no check → stays
  - c7 · property · claim · the compiled runtime: transactions and atomic expressions · `atomic e` is compiled by `CodeGen.forAtomicBlock` on the block that holds `e`, with the block's limits (R-322). → moves to F-351; description to R-322
  - c8 · pointer (on 2026-11-24 defect) · condition of c7 · the compiled runtime: transactions and atomic expressions · F-380 gives how a numeral in an atomic expression's value or body converts. → moves to F-351
  - c9 · property · requirement of c1 · the compiled runtime: the cells of mutable variables and var fields · So a change of the transaction's variable code reaches fields with no second edit, and a new kind of nested context must capture a var field's cell as it does a top-level `var`'s → stays
  - c10 · defect · condition of c1 · the compiled runtime: the cells of mutable variables and var fields · A `value` object with a `var` field, which the specification forbids and nothing refuses (R-112), is not strictly equivalent to another built alike: `V(1) === V(1)` is `false` → stays; description to R-112
  - c11 · detail · requirement of c10 · the compiled runtime: the cells of mutable variables and var fields · The one library declares one such object, `Lazy` (`Library/Lazy.fss:18`) → stays
  - c12 · tests · evidence of c1, c2, c7 · the compiled runtime: the cells of mutable variables and var fields · Tests: three compiled tests → stays; copied to F-351
  - c13 · pointer · evidence of c1, c7 · the compiled runtime: the cells of mutable variables and var fields · Detail in `rung-atomic-expr-field/REPORT.md` → stays; copied to F-351
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-374; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: a compiled object's `var` field lives in a cell (c1), and an atomic expression is its body in an atomic block (c7), F-351's subject.
- Note: c4 lost its fixed row at the base and states what the cell means for `atomic`, so it stays. c11 (the one library's `Lazy` is such an object) says where c10 bites; on 2026-11-24 it went "to the report", which the rules no longer allow, and it stays. c8 is a pointer at the base (R-1043 fixed).
~~~

### F-112
- The map's line: F-112 · not about the tree: the skill's `tests-writing.md` gives the rule · cut: history 5 · refreshed.
- Shape: not about the tree. Disposition: not about the tree.
- Subjects of its claims: H-corpora "the harness: the two test corpora", owner F-185 (claims 1, 2, 3, 4, 5, 6).
- Claims to move out of the entry, by kind: history 5.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
  - claim 5: role history, fate cut
  - claim 6: fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-112, "The test corpora cite the specification by file and section, never by line."

1. Claims
   - C1. The test corpora cite the specification by file and section, never by line. Subject: the repository: specification citations in tests. Kind: property.
   - C2. A test names the cited section's heading, and in the library chapters the trait or method entry. Subject: the repository: specification citations in tests. Kind: property.
   - C3. A rung that renames or removes a cited section updates the citation in the same commit. Subject: the repository: specification citations in tests. Kind: choice.
   - C4. The grep over five corpora prints nothing; one bare `:400-401` stays in `IntLiteralWrapRepairR2.fss`. Kind: detail.
   - C5. Source: the one-time strip, commit `dc0eee2fe`. Kind: history.
   - C6. The skill gives the rule (`tests-writing.md`). Kind: pointer.
2. Overlaps: none in FACTS (searched "dc0eee2fe", "by line"; ".tex:" lists the entries that themselves cite by line). Skill `tests-writing.md:139`, `specification.md:62` (pilot). C3 is a worker rule (pilot: ownership fails); whether the curator decided it, no source says.
3. Checks: sound (pilot: the grep still prints nothing, also over `one_library_tests`).
4. Shape: about how the project works and not about the tree, in part; one subject. Title matches; C3 and C5 do not serve it.
~~~

### F-283
- The map's line: F-283 · rewritten in place: "the harness: the team's demos outside the gate" (owner) · defects: R-986 (4); R-817 (5) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: H-demos "the harness: the team's demos outside the gate", owner F-283 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 4, ledger row 986.
- Defect: claim 5, ledger row 817.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role condition, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-283, "The 52 programs of the team's `DemoTests` reach their end under walk."

1. Claims
   - C1. The 52 programs of `DemoTests` each exit 0 under walk and print no "fail", within 600 s on an empty input. Subject: walk: team demos. Kind: property.
   - C2. `wordcount2` runs from the tree's root and `tennisRanking` gets three files. Kind: detail.
   - C3. The demos run in no suite, so a batch that changes walk or its library runs them again (P-79). Subject: the harness and the gate: outside the gate. Kind: pointer.
   - C4. `Generator2Demo`'s random arrays can overflow in `PROD`, and one such stop is not a regression (R-986). Subject: walk: team demos. Kind: defect (R-986).
   - C5. The compiled checker still refuses `trips.fss` (R-817). Subject: the checker: team demos. Kind: defect (R-817).
   - C6. No gated test; the driver's output on `4445d848b` is 'demos: 52 run, 52 reached their end'. Kind: detail.
2. Overlaps: none in FACTS (searched "DemoTests", "row 986", "row 817"); P-79; skill `tests-running.md:58-63` (pilot).
3. Checks: sound (pilot: R-986 and R-817 NEGATIVE-BOUNDED agree; batch 36's gather printed the same line).
4. Shape: one subject (team demos) with a compiled defect beside it. Title matches.
~~~

### F-162
- The map's line: F-162 · not about the tree: its rule is in the skill's `references/specification.md`..
- Shape: not about the tree. Disposition: not about the tree.
- Subjects of its claims: S-listings "the specification: the generated api listings", owner F-162 (claims 1, 2, 3, 4, 5).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-162 "Citing `Specification/library/apis/*.tex` as an independent standard is circular"

Claims:
1. Citing `Specification/library/apis/*.tex` as an independent standard is circular — the specification: generated api listings — property
2. The team says the library part "is largely automatically generated from the API code" (`structure.tex:25-31`) — the specification: generated api listings — property
3. The build renders these listings from the `.fsi` files of `Library/` and `LibraryBuiltin/`, and the listings are not in the tree — the specification: generated api listings — property
4. So a listing cannot justify an edit of an `.fsi` file; cite the `.fsi` line — the specification: generated api listings — property
5. The `fortress-repo` skill's `references/specification.md` holds the rule — the specification: generated api listings — pointer

Overlap:
- 1 to 4: none found in FACTS. Searched [library/apis], [circular], [generated from], [.fsi` line], [structure.tex] (one hit, F-262, on `lexical-structure.tex`, unrelated). Skill: `specification.md:13` states the same rule (scout item 5).

Checks: sound as checked (the quoted text is at `structure.tex:25-31`).

Shape: about how the project works and not about the tree: a rule of citation, one subject (the specification: generated api listings).
Title: citing the generated listings is circular; the body serves it.
~~~

### F-23
- The map's line: F-23 · rewritten in place: "both paths: source spans of comments" (owner) · defects: R-359 (1) · refreshed.
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: B-spans "both paths: source spans of comments", owner F-23 (claims 1, 2, 3).
- Defect: claim 1, ledger row 359.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role mechanism, fate stays
  - claim 3: fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-23, "A comment placed after a declaration that ends in an expression or a type becomes part of that declaration's source span ..."

1. Claims
   - C1. A comment after a declaration that ends in an expression or a type joins its source span and its unambiguous name. Subject: both paths: parser source spans. Kind: defect (R-359).
   - C2. `createSpan` trims back over spaces only; a declaration ending in `end` is unaffected. Subject: both paths: parser source spans. Kind: detail.
   - C3. So a comment-only library edit can change the syntax tree, and a before-and-after comparison maps positions first. Subject: both paths: parser source spans. Kind: property.
2. Overlaps: C1: F-389 [class named by "source span", other subject]; skill library.md:62 (scout). Searched "createSpan", "R-359": only F-23.
3. Checks: sound (scout: R-359 NEGATIVE-BOUNDED agrees).
4. Shape: one subject (both paths: parser source spans), mostly a defect. Title matches; the body serves it.
~~~

### F-235
- The map's line: F-235 · rewritten in place: "the checker: speed, memos and memory" (owner F-65) · check: beyond its support · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-speed "the checker: speed, memos and memory", owner F-65 (claims 1, 2, 3, 4, 5, 6, 7).
- Today's checks: beyond its support.
- Group of overlap O53, "Memos and speed": the memos, the 8,000-byte limit, the stage times; with F-43 (not in this chunk, chunk export), F-65 (not in this chunk, chunk export), F-94 (not in this chunk, chunk comprises), F-231 (not in this chunk, chunk export), F-236 (not in this chunk, chunk export), F-240 (not in this chunk, chunk export).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role mechanism, fate stays
  - claim 4: role evidence, fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
  - claim 7: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-235 "The compiled checker reduces a formula once in each analyzer"

1. The checker memoizes formula reduction per analyzer, exclusion questions with renamed inference variables per trait table, and type lookup by name per trait table. — *the checker: speed and memos*; kind: **property**; overlap: F-65 (another memo, `parents` and `excludesClause`), F-43 (the overloading checker's memo, which hides errors), F-94 (trait-table memo); checks: stale: these three are not all the checker's memos (beyond its support; followups-checker-3).
2. Each memo's key holds every input its answer reads; a context-reading answer is marked and one that opened a size is not kept. — *the checker: speed and memos*; kind: **property**; overlap: none found (searched "memo"); checks: cited line ranges not checked (scout).
3. Each memo has a switch, default on (`fortress.analyzer.reduce.cache`, `.exclusion.cache`, `.typecons.cache`). — *the checker: speed and memos*; kind: **detail**; checks: switches found (scout).
4. The count stage went from 437 s to 97 s with equal outputs, and audits found 0 differences. — *the harness and the gate: stage times*; kind: **detail**.
5. A new memo of the checker follows the same rule. — *the checker: speed and memos*; kind: **choice** (a rule for later work, no decision named); overlap: compiler.md:277 ("If the pass reuses an answer ... as a memo does, audit it"); checks: none.
6. Gated by `ReductionMemoJUTest`, `ExclusionMemoJUTest`, `TraitTableMemoJUTest`. — kind: **tests**; checks: found, as `.scala` (scout).
7. Detail in `rung-solver-speed` report. — kind: **pointer**.

- Shape: one subject (the checker: speed and memos).
- Title: claim 1; the body serves it.
~~~

### F-290
- The map's line: F-290 · rewritten in place: "the checker: errors outside the distance" (owner) · defects: R-830 (3) · refreshed.
- Shape: mostly history or plan. Disposition: rewritten.
- Subjects of its claims: C-rest "the checker: errors outside the distance", owner F-290 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 3, ledger row 830.
- Group of overlap O28, "The checker count and the distance": the values at the last gate, the fourteen against the twelve, how the stages run; with F-42 (not in this chunk, chunk export), F-43 (not in this chunk, chunk export), F-53 (not in this chunk, chunk export), F-54 (not in this chunk, chunk export), F-61 (not in this chunk, chunk runtime), F-66 (not in this chunk, chunk export), F-111 (not in this chunk, chunk export), F-245 (not in this chunk, chunk overloading), F-281 (not in this chunk, chunk overloading), F-285 (not in this chunk, chunk inference), F-287 (not in this chunk, chunk export), F-288 (not in this chunk, chunk export), F-289 (not in this chunk, chunk export), F-295 (not in this chunk, chunk export), F-296 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, fate stays
  - claim 3: fate stays
  - claim 4: role requirement, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role condition, fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-checker-4.md, word for word:

~~~
## F-290 "On climb batch 22's code, outside the twelve, the compiled checker finds 624 component errors"

1. On batch 22's code, outside the twelve, the checker found 624 component errors in 30 of 40 components, at least 92 api errors in 10 apis, and 25 crashes. — *the checker: the rest of the library*; kind: **detail** (one measurement); checks: not re-measured (scout).
2. The driver, the exclusions, and an api counted up to its first failing stage. — *the checker: the rest of the library*; kind: **detail**.
3. `Avl.fss`, a program kept in the library, stops at name binding on both paths (R-830). — *the library: Avl*; kind: **defect** (R-830); overlap: none found (searched `Avl`, "R-830"); checks: R-830 NEGATIVE-VERIFIED (scout).
4. MicroGPT's imports on that code: `System` 2, `File` 4, `FileSupport` 24, `FortressAst` 1. — *the checker: the rest of the library*; kind: **detail**.
5. On `832f7d0d91`, `System` reads no error (F-321), `File` 1 export error, `FileSupport` 24; none is among the fourteen. — *the checker: the rest of the library*; kind: **detail**; overlap: F-321 (`System` reads no error).
6. `CovariantCollection` (12 errors, 2 crashes) and `OneShotFlag` (1) are among the fourteen since batch 22c, at 0 there (F-288). — *the harness and the gate: distance and count*; kind: **history**.
7. No test checks it. — kind: **detail**.
8. Detail in four reports. — kind: **pointer**.

- Shape: mostly history or plan (one measurement and its update), one subject (the checker: the rest of the library).
- Title: claim 1, a measurement of one batch's code; the body serves it. F-352 holds "624" too (search); P-12 and P-33 cite it (scout).
~~~

### F-229
- The map's line: F-229 · rewritten in place: "the library: array factories and the witness typecase" (owner) · cut: property 9 · defects: R-729 (5) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-factories "the library: array factories and the witness typecase", owner F-229 (claims 1, 2, 3, 4, 5, 6, 7, 8, 10); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 9).
- Claims to move out of the entry, by kind: property 9.
- Defect: claim 5, ledger row 729.
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-59 (not in this chunk, chunk inference), F-60 (not in this chunk, chunk inference), F-81 (not in this chunk, chunk arrays), F-85 (not in this chunk, chunk inference), F-144 (not in this chunk, chunk inference), F-159 (not in this chunk, chunk arrays), F-220 (not in this chunk, chunk inference), F-221 (not in this chunk, chunk inference), F-228 (not in this chunk, chunk inference), F-264 (not in this chunk, chunk arrays), F-285 (not in this chunk, chunk inference), F-364 (not in this chunk, chunk inference).
- Group of overlap O47, "Closed traits and the element bound": the normal form's expansion and Number's case (R-686, R-687, R-688, R-689, R-690); with F-90 (not in this chunk, chunk arrays), F-94 (not in this chunk, chunk comprises), F-151 (not in this chunk, chunk arrays), F-227 (not in this chunk, chunk comprises).
- Group of overlap O95, "Witness typecase and the factories": a factory's typecase on a witness and the Number case; with F-57 (not in this chunk, chunk numerals), F-59 (not in this chunk, chunk inference), F-159 (not in this chunk, chunk arrays).
- Sent here by the map: the whole of F-159 (not in this chunk, chunk arrays), merged into it.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role condition, fate stays
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: role requirement, fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate cut
  - claim 10: fate stays
- Its claims, from claims-arrays.md, word for word:

~~~
## F-229, "`array1` and `array2` give a vector and a matrix only at the eight number types ..."

- Claims:
  1. [property] {the library: array factories} `array1` and `array2` give a vector or a matrix only at the eight number types, chosen by a `typecase` over a witness of their result type, and a plain array otherwise.
  2. [property] {the library: array factories} Each branch builds the array at its type and returns it through `cast`, in `additiveIdentity`'s shape.
  3. [property] {the library: array factories} `Array1` and `Array2` are invariant, so a branch matches only its own number type exactly.
  4. [property] {the library: array element bound} `Number` and `AnyIntegral` get a plain array, since `Vector[\Number,n\]` is not well-formed (F-151).
  5. [defect] {the specification: array expressions} The specification's "Array Expressions" makes an array of `Number` elements a vector (R-729, contested).
  6. [property] {walk: generic instantiation} Under walk a type parameter inferred from a `ZZ32`, `ZZ64` or `RR64` value is that type, so it gets a vector.
  7. [history] {the library: array factories} The witness is of the result type because a witness of the element type failed while walk's `ZZ32` values were of a native object `Int`, now gone (R-722).
  8. [tests] {the library: array factories} `ArrayInferredElementVectorWalk`, `ArrayFactoryNumberTypes`, `ArrayFactoryAbstractNumber`.
  9. [property] {the checker: distance stage} The distance stage measures the checker's acceptance; it reports and does not turn the gate red.
  10. [pointer] Detail in `rung-library-factories/REPORT.md`.
- Overlaps:
  - 1, 2: F-151 ("`array1` and `array2` have no branch for `Number`"), F-159 ("take a witness of their result type"), F-57, F-59 [array1, witness]; the skill's `revival-changes.md:99`.
  - 4: F-151 claim 7 [Vector[\Number].
  - 5: none found [R-729].
  - 6: F-74, F-344 (walk infers at the value object).
  - 7: F-361, F-379 (`Int` removed) [Int`]; none for R-722.
- Checks: tests found; R-729 CONTESTED, agrees with "contested"; R-722 FIXED, consistent (scout 4). No stale finding.
- Shape: one subject (the library: array factories), with the bound (4) and a walk claim (6).
- Title: states the factories' rule; the body serves it.
~~~

