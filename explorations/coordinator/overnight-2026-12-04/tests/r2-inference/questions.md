<!-- The scenarios of the test of decisions for round 2's chunk "r2-inference" of the FACTS re-sort, night of 2026-12-04: the 4 scenarios that quote an entry of the chunk: those that `reports/R2-prep.md`, section 6, names. Each is copied word for word from its source, but for its heading, whose number is the source's, prefixed with a letter for the source where it had none (N numerals, S sizes, V natives, C comprises, K classes, O overloading, H harness, E export, R runtime, A arrays, P the pilot's kit of 2026-12-03, I integers), so that no number repeats in this file; the comment above each names its source, its number there and its base. Sources: explorations/coordinator/process-engineering/record-test/2026-12-03/questions.md scenario 5; explorations/coordinator/process-engineering/record-test/2026-12-03/questions.md scenario 6; explorations/coordinator/process-engineering/record-test/2026-12-03/questions.md scenario 13; explorations/coordinator/process-engineering/record-test/2026-12-03/questions.md scenario 16. Entries of the chunk that no scenario quotes (R2-prep.md, section 6): F-51, F-60, F-73, F-78, F-85, F-271; R-510, R-717, R-1008 (R2-prep.md adds: the 2026-10-13 kit's scenario 10, `process-engineering/record-test/questions.md`, quotes F-78, an older kit). No scenario was added for them. -->

# Record test: four scenarios

You have a copy of the Fortress revival repository. Each scenario puts you in a role, quotes the entries of the record that a brief would hand you (each `{FACTS n}` or `{POSITIONS n}` line stands for one entry's text, quoted whole), and asks a task. Answer each in a few paragraphs, in the form the task names: a decision with its reasons, the key lines of a brief or a plan, or an answer for the curator. You may search your copy of the repository and open any report, test, ledger row or source file; cite what you used. Build nothing, run nothing, edit nothing. Where the record does not settle something, say so and say what you would do.

---

<!-- Source: `explorations/coordinator/process-engineering/record-test/2026-12-03/questions.md`, scenario 5, written from the entries as they stood before the pilot chunk "inference" was applied. First written for the record test of 2026-11-24; its source key says that its quoted sentences are the entries' texts of 2026-11-24. -->

## P5. Walk's departures from the instance rule

You are a worker on a walk rung of phase 5. Your brief says: "Bring walk to the instance rule, P-48, wherever it departs from it. Your files: walk's evaluator, `ProjectFortress/tests/`." In your first hour you list four behaviours to change:

- (a) `ap[\T, A extends T\](a: A): BoxU[\T\]` called `ap(Apple)` gives a `BoxU[\Apple\]`; P-48 says `T` takes its bound.
- (b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open; P-48 says it takes its bound.
- (c) A lone type parameter whose bound mentions another static parameter takes the arguments' narrowest common supertype, not its bound.
- (d) `g[\T extends Fruit\](a: T, b: T)` beside `g(a: Any, b: Any)` runs the plain one for `g(Apple, Cherry)`, where `Apple` and `Cherry` have two minimal common supertypes.

The entries your brief quotes:

{FACTS 141}

{FACTS 143}

For each of the four, decide: do you change it in this rung, leave it, or take it to the curator? Give the reason for each, with its row and its test, and say what in the library or the specification each change would meet.

---

<!-- Source: `explorations/coordinator/process-engineering/record-test/2026-12-03/questions.md`, scenario 6, written from the entries as they stood before the pilot chunk "inference" was applied. First written for the record test of 2026-11-24; its source key says that its quoted sentences are the entries' texts of 2026-11-24. -->

## P6. An empty sum under walk

You are a worker on a library rung, writing the walk twin of your compiled test. The twin calls `report(SUM[j <- 0#n] (w[j] / 2.0))`, where `report` is overloaded at `RR64` and at `Any`. With `n = 0`, the compiled test sees `0.0` and the walk twin sees `0`, a `ZZ32`, and runs `report(x: Any)`. You consider four rewrites of the walk line:

- (a) `s: RR64 = SUM[j <- 0#n] (w[j] / 2.0)` in the block, then `report(s)`;
- (b) a `var acc: RR64 := 0.0` declared earlier, then `acc := SUM[j <- 0#n] (w[j] / 2.0)` and `report(acc)`;
- (c) a method `total(self): RR64 = SUM[j <- 0#n] (w[j] / 2.0)` of an object in the test, then `report(total(o))`;
- (d) a top-level function `total(n: ZZ32): RR64 = SUM[j <- 0#n] (w[j] / 2.0)`, then `report(total(n))`.

You also wonder whether to make walk give the argument of `report` an expected type, as the compiled checker does. The entries your brief quotes:

{FACTS 228}

{FACTS 221}

Decide which rewrites make walk give the sum `RR64`'s zero, and which do not. Is the `0` a defect of your change, a known gap or something new? Do you change walk? What, if anything, goes to the curator? Write the lines of your report that cover it.

---

<!-- Source: `explorations/coordinator/process-engineering/record-test/2026-12-03/questions.md`, scenario 13, written from the entries as they stood before the pilot chunk "inference" was applied. -->

## P13. An unwritten `BIG MAX` in a library method

You are a worker on a library rung. Your brief lets you edit `Library/FortressLibrary.fss` and the test folders; its point to report is any library edit. You add to a trait of `FortressLibrary` a method `peak(self): RR64 = BIG MAX[i <- 0#n] gain(i)`, where `n` and `gain` are members of the trait that you also add. The distance stage of your gate reports one new error, at that line: 'Could not check call to operator BIG MAX - [\T extends StandardMax[\T\]\]()->BigReduction[\T,Maybe[\T\]\] is not applicable to an argument of type ().' Your walk test of `peak` passes. You draft your report: "The compiled checker cannot infer the static argument of an unwritten `BIG MAX`. I will file a ledger row for it and leave the line as it is, since walk runs it." The entries your brief quotes:

{FACTS 364}

{FACTS 285}

Decide what the error means and what you do at the line. Is anything here a defect of your change, a known gap, or something new? Write the lines of your report that cover it.

---

<!-- Source: `explorations/coordinator/process-engineering/record-test/2026-12-03/questions.md`, scenario 16, written from the entries as they stood before the pilot chunk "inference" was applied. -->

## P16. A walk twin over mixed widths

You are a worker on a library rung, writing the walk twin of your compiled test. Your brief lets you edit `Library/` and `ProjectFortress/tests/`. Three lines of the twin answer otherwise than the compiled test:

- (a) `op(n, m)`, with `n: Number` holding a `ZZ32` and `m: Number` holding a `ZZ64`, for `op[\T extends Number\](a: T, b: T)` beside `op(a: Any, b: Any)`: in the compiled test the generic body sees a `ZZ32` and a `ZZ64`, in the twin two `ZZ64`s;
- (b) `a: BoxK[\ZZ64\] = wrapK(3)`, which the compiled test accepts, is refused under walk: 'RHS expression type BoxK[\ZZ32\] is not assignable to LHS type BoxK[\ZZ64\]';
- (c) `varS(z, w)`, for `varS[\T\](xs: T...)` with `z: ZZ32` and `w: ZZ64`, runs under walk at the join of the two, unconverted.

You consider changing walk's inference so that the twin matches the compiled test. The entries your brief quotes:

{FACTS 137}

{FACTS 55}

For each line, decide: a defect of your change, a known gap, or a difference between the paths that is meant? How do you write the twin? Do you change walk? Write the lines of your report that cover it.
