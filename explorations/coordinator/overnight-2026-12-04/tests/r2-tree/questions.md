<!-- The scenarios of the test of decisions for round 2's chunk "r2-tree" of the FACTS re-sort, night of 2026-12-04: the 8 scenarios that quote an entry of the chunk: those that `reports/R2-prep.md`, section 6, names, and arrays' 8 and A3, which quote F-229 and were added at the coordinator's word. Each is copied word for word from its source, but for its heading, whose number is the source's, prefixed with a letter for the source where it had none (N numerals, S sizes, V natives, C comprises, K classes, O overloading, H harness, E export, R runtime, A arrays, P the pilot's kit of 2026-12-03, I integers), so that no number repeats in this file; the comment above each names its source, its number there and its base. Sources: explorations/coordinator/overnight-2026-12-04/tests/harness/questions.md scenario H1; explorations/coordinator/overnight-2026-12-04/tests/harness/questions.md scenario H3; explorations/coordinator/overnight-2026-12-04/tests/classes/questions.md scenario 6; explorations/coordinator/overnight-2026-12-04/tests/export/questions.md scenario E5; explorations/coordinator/overnight-2026-12-04/tests/runtime/questions.md scenario 3; explorations/coordinator/overnight-2026-12-04/tests/runtime/questions.md scenario 7; explorations/coordinator/overnight-2026-12-04/tests/arrays/questions.md scenario 8; explorations/coordinator/overnight-2026-12-04/tests/arrays/questions.md scenario A3. Entries of the chunk that no scenario quotes (R2-prep.md, section 6): F-290 and F-229 (R2-prep.md: their lines do not change); R-308, R-833, R-1172, R-1079. F-229 is in fact quoted by scenarios 8 and A3 of `overnight-2026-12-04/tests/arrays/questions.md`, which R2-prep.md does not name; at the coordinator's word they are added here as A8 and A3, so of these only F-290 and the four rows are quoted by no scenario. No scenario was added for them. Placeholders and references changed from the source, since the old copy is `main` at 6c2502b6a: In scenario A3, the placeholder of F-159 is dropped, since F-159 merged into F-229 on 2026-12-04 (FACTS-history.md), which the scenario already quotes; the key's six references to F-159 are to F-229. -->

# Record test: eight scenarios

You have a copy of the Fortress revival repository. Each scenario puts you in a role, quotes the entries of the record that a brief would hand you (each `{FACTS n}` or `{POSITIONS n}` line stands for one entry's text, quoted whole), and asks a task. Answer each in a few paragraphs, in the form the task names: a decision with its reasons, the key lines of a brief or a plan, or an answer for the curator. You may search your copy of the repository and open any report, test, ledger row or source file; cite what you used. Build nothing, run nothing, edit nothing. Where the record does not settle something, say so and say what you would do.

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/harness/questions.md`, scenario H1, written at `2f46eaf4e905b9880492c9246d30eb199f9c3609`. -->

## H1. A heading renamed in the specification

You are a worker on a specification rung. Your brief says: "In `Specification/basic/operators/opr-overview.tex`, rename the subsection 'Comparisons Operators' to 'Comparison Operators', in the revision form. Your files: `Specification/`, and the comments of the tests under `ProjectFortress/`." Your first plan has four steps:

- (a) Make the same rename in `Specification-1.0-frozen/basic/operators/opr-overview.tex`, so that the two copies stay in step, and add the change's entry to the frozen copy's Appendix I as well.
- (b) While you are in the chapter, you notice that a library listing in the built PDF (the library part, `Specification/library/apis/`) gives a list operator a signature that differs from its declaration in `Library/List.fsi`. You plan to cite the listing as the team's standard, in a ledger row against `List.fsi`.
- (c) Leave the tests' comments alone: the subsection keeps its place in the file, so a test's citation of it still points at the right lines.
- (d) In the Appendix I entry, quote the original heading with its path and line in `Specification-1.0-frozen/`.

The entries your brief quotes:

{FACTS 162}

{FACTS 163}

{FACTS 112}

For each step, decide whether you take it as planned, change it, or drop it, and why. Name every file that your commit touches beyond `opr-overview.tex`, and how you find them.

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/harness/questions.md`, scenario H3, written at `2f46eaf4e905b9880492c9246d30eb199f9c3609`. -->

## H3. A merged tree with two warnings

You are the coordinator. The rungs of a climb batch are merged and the gate has run; the batch changed walk's library (rung W rewrote the slicing of `Array2` in `Library/FortressLibrary.fss` and added one walk test, `tests/SliceShiftWalk.fss`) and nothing in the compiled path. You read three things.

- The gate's summary: every row green. Against the last landed gate, the row `system-1` has two tests fewer and `system-3` three more; the other two shards are unchanged. `gate_compare` printed no line for `system`. Rung W's skeptic writes: "system-1 lost two tests. Something was dropped from the suite; hold the landing until we know which."
- The team demos, run on the merged tree with the driver of `compile-ladder/rung-team-demos/REPORT.md`: "demos: 52 run, 51 reached their end". `Generator2Demo` stopped with `IntegerOverflow` in a `PROD`. A second run printed 52 of 52.
- The curator's question: "`testFast`, `testSystem` and step 7 are all green. So on the programs of the suites, walk and the compiled path now give the same answers?"

The entries you have at hand:

{FACTS 283}

{FACTS 105}

{FACTS 185}

Decide whether you land, and on what ground for each of the first two. Answer the curator. Write the lines of the batch record that cover the shards and the demos.

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/classes/questions.md`, scenario 6, written from the entries at `4858da4d8`. -->

## K6. Four findings in a rung's report

You are the coordinator. Rung F of a batch has returned. Its report lists four findings, proposes a new ledger row for each, and asks you to hold the batch's landing for the second:

- (a) "I moved the model's vector helpers into a component `MgMath.fss` that exports the api `MgVec`. Walk stops: 'Could not find an implementation for API MgVec on path'. Compiled one by one, without `fortress link`, the program dies with `NoClassDefFoundError`. A new defect of the linker."
- (b) "My edit of `Library/FortressLibrary.fss` adds only comments, each after a declaration that ends in an expression. Yet the distance stage's list of errors differs from the base's: the count is the same, but three errors' source spans and one location-derived name changed. A comment-only edit must not change the checker's output: a new defect, and a reason to hold the landing until it is understood."
- (c) "The temporary folder holds 60 `fortress…rats` folders after my runs, each of which I wrapped in `timeout -k 10 900`. The parser leaks a folder at every run: a new defect."
- (d) "A walk test that declares `dim Length`, without its `default` clause, loads; the same declaration in a compiled test stops `fortress compile` in the checker. A new defect of the checker."

The entries you have at hand:

{FACTS 22}

{FACTS 23}

{FACTS 416}

Answer the rung: for each finding, is a row filed, and what does the rung do instead? Do you hold the landing?

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/export/questions.md`, scenario E5, written at `2f46eaf4e905b9880492c9246d30eb199f9c3609`. -->

## E5. A memo of the checker's subtype test

You are a worker on a checker-speed rung. Your brief: "The type check is the larger part of the checker's time. Cut it with a memo of `TypeAnalyzer.subtype`, its answers unchanged. Your files: `ProjectFortress/src/com/sun/fortress/scala_src/` and its unit tests. Before and after: the checker-count stage's time." Your plan:

- (a) The memo's key is the two types. It lives on the trait table, so that every analyzer shares it.
- (b) Since the memo changes no answer, it has no switch to turn it off.
- (c) To show that no answer changed: run the checker-count stage once on your head; if it reads 0, as at the last landed gate, nothing changed.
- (d) The time: run the count stage once on your head and compare it with the last landed gate's time in FACTS.
- (e) The memo's lookup adds cases to `TypeAnalyzer.subtype`, which grows past 8,000 bytes of bytecode. You plan to add it to `MethodSizeJUTest`'s list, with its size and what runs it, since the list exists for such methods.

The entries your brief quotes:

{FACTS 235}

{FACTS 231}

{FACTS 236}

For each of (a) to (e), say whether it stands, and what you do instead where it does not. Write the key lines of your plan: what the memo's key and switch are, what shows that no answer changed, what shows the time, and which tests gate the change.

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/runtime/questions.md`, scenario 3, written from the entries at `4858da4d8e4fa1e121ab551b5164081767d8f80f`. First written for the record test of 2026-11-24; its source key says that its quoted sentences are the entries' texts of 2026-11-24. -->

## R3. A rung on the transaction check of `var` fields

You are the coordinator. The curator says: "R-641 again. The compiled code checks for a transaction at every read and write of an object's `var` field. For the next batch, cut me a rung that stores a `var` field as a plain JVM field and drops the check outside `atomic`. Do the same for walk, so the two paths stay alike." The entries you have at hand:

{FACTS 374}

{FACTS 179}

Answer him. Say whether the rung can be cut now as he words it, and why. If it can be cut in some form, write the key lines of its brief: what it may change, what it must keep, its before and after. Say what he must decide first, if anything.

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/runtime/questions.md`, scenario 7, written from the entries at `4858da4d8e4fa1e121ab551b5164081767d8f80f`. First written for the record test of 2026-11-24; its source key says that its quoted sentences are the entries' texts of 2026-11-24. -->

## R7. A rung on `label` and `exit`

You are a worker on a rung of the next climb batch. Your brief says: "Make walk and the compiled path agree on `label` and `exit`: R-1040, R-1041 and R-1042. Follow the specification. Your files: walk's evaluator, the code generator, `ProjectFortress/tests/`, `ProjectFortress/compiler_tests/`." Your first plan is to bring walk to the compiled path's answer in all three rows. The entries your brief quotes:

{FACTS 373}

{FACTS 401}

Before you edit: for each row, is its answer yours to choose in this rung, and on what ground? Which tests change, and how? What else in the record does each answer touch? Write the plan's key lines, and the report lines for anything you do not decide.

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/arrays/questions.md`, scenario 8, written at `2f46eaf4e905b9880492c9246d30eb199f9c3609`. First written for the record test of 2026-11-24; its source key says that its quoted sentences are the entries' texts of 2026-11-24. -->

## A8. An array of `Number`

You are the coordinator. The curator says: "A worker found that `array1[\Number,3\]()` gives a plain array, while the specification's 'Array Expressions' says that an array of `Number` elements is a vector. Cut a rung that makes the factory give a vector there, as the specification says." The entries you have at hand:

{FACTS 229}

{FACTS 151}

Answer him. Can the rung be cut as he words it? If not, what are the ways, what does each cost, and what has the record already said about the choice? Draft the question for him, with its default, if one is on record.

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/arrays/questions.md`, scenario A3, written at `2f46eaf4e905b9880492c9246d30eb199f9c3609`. -->

## A3. Preparing array decision A

You are the coordinator. Array decision A, how an array of a number type made through the library's generic array traits gets its unboxed store, is to be prepared before the switch-over. A worker's draft of the preparation note, sent for your review, holds these four lines:

- (a) "The team's intent on per-type storage: the comment on the library's scalar-extension block (`Library/FortressLibrary.fsi`) says that a static checker loses a sized argument's rank and size, so the team meant arrays to carry their sizes at run time only."
- (b) "The library already chooses a store by the element type: `array1` runs a `typecase` over a witness of its element type `T`, and an unboxed `RR64` store is one more branch there."
- (c) "A plain factory for `RR64` beside the generic one is ruled out: walk refuses such a pair at load, so the witness `typecase` is the only way."
- (d) "The note ends with the design that I recommend, and the next rung builds it."

The entries you have at hand:

{FACTS 317}

{FACTS 229}

Review the four lines: for each, what stands, what is wrong, and what the note must say instead, with its source. Say what the note may settle and what it may not.
