<!-- The writer's proposals for the re-sort's round-2 chunk "r2-integers": for each entry, its clean text (by its line in clean.txt), the meaning, where each claim stands, each sentence added or corrected with its source and the decision it changes, each departure from the map, and the questions for the curator. -->

# Proposals: chunk "r2-integers"

Each entry starts from round 1's text (`runs/chunks/integers/proposals.apply`), or for F-326 from its landed line. Each change from that text is a correction that `findings.md` names, or a point that the assessment settled by a read. Where round 1's placement of a claim stands, this file says so in short; round 1's `proposals.md` gives it in full. The clean entries are in `clean.txt`, one a line, in the order below.

Group G1 (F-124, F-125, F-132, F-261, F-263, F-331 and F-172) lands as one: F-125 merges into F-124, F-261 into F-263, F-124's compiled overflow goes to F-132 and its compiled `narrow` and `asZZ32` to F-331, F-132's power rows go to F-263, and F-172 points to F-124 for walk's limit.

## F-124 (clean.txt, line 1), with F-125 merged in

- **Meaning: unchanged; one sentence made explicit.** Round 1: "Its `<<`, `>>` and `<<<`, which the rung left as the team wrote them, keep their own rules". New: "The prelude's `<<`, `>>` and `<<<`, as the team wrote them, are declared on all four fixed widths: `<<` and `>>` take the count modulo the width, as Java's shifts do, and `<<<` shifts by a signed count and raises `IntegerOverflow` where a left shift loses a bit."
  - Source: `rung-int-semantics-compiled/REPORT.md`, section 5, "Shift counts: three shapes in the tree"; `CompilerBuiltin.fss` (the `...ByIntMod32` and `...ByLongMod64` natives on all four widths); `simpleIntArith.intShift` (read). "Detail:" now names section 5.
  - Decision it changes: a worker who needs a compiled shift on `NN32` or `NN64`, where no `LSHIFT` exists (R-442), learns which shifts exist and how they treat the count.
- **Claims:** round 1's placement stands. F-125's claims all stand here (walk's four types, `ZZ`'s `shift` and its overflow, R-383 for the compiled `shift`, its test and report sections). F-124's compiled overflow went to F-132, and its compiled `narrow` and `asZZ32` to F-331. R-386's number is cut, since it is fixed; its property stays.
- **For the coordinator:** R-442 holds several defects that can each be fixed and closed apart: `ZZ32` into `RR64`, `NN32` into `ZZ64`, `RR64`'s `check`, `/` on `ZZ32`, `^` on `ZZ64`, the shifts on `NN32` and `NN64`, and `GCD` and `LCM` on `NN32` and `NN64`. Split it.

## F-132 (clean.txt, line 2)

- **Meaning: changed in the compiled scope, from its source.** Round 1: "On the compiled path it holds on `ZZ32` and `ZZ64` for addition, subtraction, multiplication, negation, absolute value and division." New: "On the compiled path, under the compiler's prelude, it holds on the four fixed widths for `+`, `-`, `DOT`, `DIV`, negation and absolute value; under the one library it holds for `^`, `CHOOSE` and `LCM` too."
  - Source: `compile-ladder/gate/suite-compiled.tsv` lists `tests/FixedWidthOverflowRungB.fss` under `prelude` and `tests/PowChooseLcmRungE.fss` under `one`; each passes by its own verdict. `FixedWidthOverflowRungB` asserts overflow on all four widths; the prelude's `NN32` `+`, `-` and `DOT` call the `jUnsignedIntOverflowing...` helpers (assessment, F-132).
  - Decision it changes: a worker would take a compiled `NN32` `+` as unchecked, and might add a check or file a row.
  - "Tests:" names the two programs for the compiled path, by the suite list. `Integer3.fss`'s scope is now `ZZ32` (its `shouldOverflow` lines), where round 1 said "for addition and subtraction".
- "Its powers break the rule" became "The prelude's powers break the rule", since the sentence before speaks of the prelude's ranges and the one library's powers keep the rule.
- **Claims:** round 1's placement stands: F-124's compiled overflow taken in; R-524 and R-525, with R-523, go to F-263 as a pointer; P-72 and P-161 go to F-331; R-453 and R-1208 each with its few words.

## F-263 (clean.txt, line 3), with F-261 merged in

- **Meaning: changed in four places, each from its source.**
  - The compiled power rows (the fault that held G1). Round 1: "its `ZZ32`, `NN32` and `NN64` powers overflow without a catchable `IntegerOverflow` (R-523, R-524, R-525)". New: "its `ZZ32` power ... overflows without a catchable `IntegerOverflow` (R-523); its `NN32` power saturates at 2147483647 for results that fit `NN32` (R-524); and its `NN64` power adds its operands, so `3^2` is 5 (R-525)". Source: the rows' claims; `simpleUnsignedLongArith.unsignedLongExp`, `return a + b;`; `FJ-integers.md`, "G1". Decision: a worker who meets a wrong compiled power learns which row holds it.
  - The fractions. New: "Those two values are the numeral fold's (`IntegerLiteralFoldingVisitor`); for a variable base, `RR64`'s and `QQ`'s powers at a negative exponent are read in the code, not tested." Source: `tests/integers/grade/grades.md` section 5; `IntegerLiteralFoldingVisitor`, its `POWER` case; `RR64`'s and `QQ`'s `opr ^` in `Library/FortressLibrary.fss`. Decision: a worker who relies on a variable fraction's power at a negative exponent learns that no test holds it.
  - The unsigned power's evidence (from F-261). Round 1: "a probe observed this once, and no test checks it". New: the route (`powerCount32` reads such an exponent as a high exponent), then "That is read in the code; a probe observed it once, before the power was rewritten, and no test checks it." Source: `Library/FortressLibrary.fss`, `powerCount32` and `highExponent32`; the probe ran on `3f463d3b5`, before `5ad4a9957` and `0122a399a`, and also printed "2^(-1) today = 0.5". Decision: a worker would otherwise trust a probe of older code.
  - The numeral sentence. "A numeral where nothing fixes a type is a `ZZ32` value" became "A numeral such as `2`, where nothing fixes a type, is a `ZZ32` value", since F-341 types an integer numeral by its value.
- **The microGPT sentence** is marked "By reading". Source: `perf-probes/integer-power/REPORT.md` section 1.6; checked today against `MicroGptFlat.fss`, `MicroGptApl.fss` and their data readers (assessment).
- **Claims:** round 1's placement stands. Claim 6 (the checker accepts the library's power sites) stays removed: a worker who changes a power's declaration runs the gate, whose distance stage holds it. F-261's claim 2 is the unsigned sentence; its claim 3 ("no test checks it") is a limit in that sentence, not a new row, against the map, since the code handles the case; its claim 1's example is removed (F-331's "keep the bits" decides the same).

## F-305 (clean.txt, line 4)

- **Meaning: changed in two places, from their sources.**
  - The overflow region. Round 1: "Every coefficient whose `k` lies past the end of a helper's safe-bound table overflows". New: "Each helper first folds `k` to `n - k` where that is smaller. Every coefficient whose folded `k` lies past the end of the helper's safe-bound table overflows". Source: `simpleIntArith.intOverflowingChoose`; `rung-natives-choose/REPORT.md` section 1; `40 CHOOSE 30` folds to 10 and answers 847,660,528. Decision: a worker who sizes a `CHOOSE` call would expect an overflow that does not come.
  - `NN32`'s binding. Round 1 read as if the prelude bound `NN32` to the `ZZ64` helper and the one library to another. New: "Both libraries bind `NN32`'s `CHOOSE` to `simpleUnsignedIntArith.unsignedIntOverflowingChoose`, which calls the `ZZ64` helper; the one library passes its arguments through the `NN32` argument transfer." Source: `CompilerBuiltin.fss` and `FortressBuiltin.fss`, `NN32`'s `opr CHOOSE`; `simpleUnsignedIntArith.java`; report section 1. This is the claim that F-313 gave up; F-305 is its one home.
- **Claims:** otherwise round 1's placement stands (the opening's further claims in the body; the line numbers cut; "calls in parallel share no state" as the property; the pointer to F-313 cut, since F-313 holds the `NN64` transfer, not this).

## F-326 (clean.txt, line 5)

- **Meaning: unchanged; the few words of whose decision it is put back.** "(R-908)" became "(R-908; P-38, the curator's rule that the prelude's text is not repaired)". Source: the line before `218489d2a` held "(P-38, R-908)"; P-38: "The compiler prelude's own text is not repaired: its defects go with it at the switch-over"; R-908's notes do not say whose that is. Decision: a worker who meets the prelude's `===` on floats would otherwise repair it.
- **Claims:** as landed. The limit for a compiled value object with a `var` field (R-112) is a note for a later pass, not this round's.

## F-331 (clean.txt, line 6)

- **Meaning: changed in the evidence of one claim, from its source.** Round 1: "Its `narrow` ... keeps the low 32 bits, and its `asZZ32` raises out of range (`compiler_tests/IntSemanticsRungB.fss`; ... section 1)". New: two sentences. `narrow` keeps its test, with report section 7, "Loud to quiet: `narrow`". "Its `asZZ32` of a `ZZ64` raises `IntegerOverflow` out of range, observed once by the rung's skeptic and gated by no test (`.../SKEPTIC.md`)." Source: `SKEPTIC.md`, `SkAsZZ32`; `IntSemanticsRungB.fss` holds no `asZZ32`, and no `compiler_tests` or `library_tests` program asserts it out of range (assessment, F-124).
  - Why it stays and is not removed: on the compiled path `asZZ32` is the only checked way to narrow a `ZZ64`, since `narrow` wraps there. A worker who needs a loud narrowing decides by it, and learns that no test holds it.
- "F-32 counts the bindings" became "F-32 counts the one library's live native bindings and those that name a helper": a pointer needs its few words.
- **Claims:** otherwise round 1's placement stands (F-124's compiled `narrow` and `asZZ32` taken in; P-72 and P-161 from F-132; "Meaning:" cut).

## F-403 (clean.txt, line 7)

- **Meaning: changed back in one clause, from its source.** Round 1: "a worker's choice, since P-37 adds nothing to the compiler's prelude". New: "within P-37. That form is the rung's default (fork E1), which the curator has not decided (`compile-ladder/rung-boolean-equivalence/REPORT.md`, "Decisions", decision 1)." Source: the old line ("which the curator has not decided"); `CLIMB-BATCH-35.md`, section 3, fork E1, "Default: so."; `PLAN-history.md`, B.worker.2 of climb batch 36b; `gate.md`, gate 1. Decision: a worker or the curator who weighs moving the operators into `Boolean` learns that the form is still open.
- **Not taken back:** the three `AplCore` sentences, cut by overloading's step 7, which F-429 holds. The `APPROX` sentence stays cut: F-430's opening leads a reader to it, and no live file cites F-403 for it. `findings.md` says "round 2's line keeps both so" of the cut and of the pointer "(F-430)"; I read that as keeping the cut, since the same finding lists the `APPROX` cut among the parts of round 1's text that stand, and the assessment settles it so. If the coordinator reads it the other way, the sentence to restore is the old line's "An equivalence operator that nothing declares, as `APPROX`, is refused at load under walk (F-430)."
- **Claims:** otherwise round 1's placement stands (the compiled run under the one library given its gate; the one-library test marked as compiling only).

## F-411 (clean.txt, line 8), with its new row

- **Meaning: changed back in one clause, from its source.** Round 1: "the same worker's choice, made again by its rung". New: "the rung's default (fork B1, which extends fork E1's), which the curator has not decided (`.../REPORT.md`, "Decisions", decision 1)". Source: the old line ("a default that the curator has not decided"); `PLAN-history.md`, B.worker.2. Decision as for F-403.
- **The row R-?1** (`proposals.add`): round 1's row, true, with its notes now naming the curator's question in words: "E.skeptic.3 of climb batch 35b's rung E in PLAN, with no default on record". It names no entry. Row about 860 characters, notes about 480.
- **Claims:** otherwise round 1's placement stands.

## F-172 (clean.txt, line 9)

- **Meaning:** unchanged from round 1. It is in G1 because its pointer "(walk's limit: F-124)" holds only once F-125 merges into F-124.

## Places where this round departs from the map

- F-261 merges into F-263, which takes its main claim, not into F-331 (G1's departure at round 1, found right by `FJ-integers.md`).
- F-261's claim 3 is a limit, not a new row.
- F-263's claim 6 is removed.
- F-305, F-411 and F-172 are "stays as it is" in the map; each is rewritten for the reasons above.

## Rows

- Added: R-?1, the specification's `NOR` entry (`proposals.add`).
- Rewritten: none. No row names an entry of this chunk.
- For the coordinator to split: R-442 (F-124, above).

## The fix round: the points of `check.md`

Each sentence below was checked at its source before it was written.

- **F-124 (fidelity).** Splitting the sentence at round 2 lost the path of `ZZ`'s `<<<`. It now reads "The prelude's `ZZ` `<<<` raises ...": the only `<<<` in the tree's libraries is the prelude's (`CompilerBuiltin.fss`, `trait ZZ`, over `jAPShiftLeft`). Added: "the one library declares none of the three", by the same search. Decision: a walk worker would write `z <<< k` and meet no declaration.
- **F-132 (fidelity).** The mechanism sentences now say "There, on `ZZ32` and `ZZ64`, ..." and "Their negation, ...": on `NN32` and `NN64` the helpers work otherwise (`unsignedIntOverflowingAdd` sums in 64 bits; the unsigned negations raise at every nonzero value). The scope now reads "under the compiler's prelude ... and under the one library for `^`, `CHOOSE` and `LCM`", without "too". The six operations are not gated under the one library: the suite list lists `FixedWidthOverflowRungB.fss` under `prelude`.
- **F-263 (fidelity).**
  - R-524's few words give its range: "for every result from 2^31 to 2^32 − 1, values that fit `NN32`" (the row's claim).
  - The variable-base sentence now reads "for a variable base at a negative integer exponent, `RR64`'s and `QQ`'s powers give the fraction by reading the code, and no test asserts it through their declarations". `NativeHelperFamilyFloatWalk.fss` tests an `RR64` exponent, and `NativeHelperFamilyFloatMixedCompiled.fss` binds the helper directly. Neither tests the library's declaration at an integer exponent (`check.md`, F-263).
- **F-305 (fidelity).** The old opening's "raises `IntegerOverflow` where the binomial coefficient does not fit" is back: "Each helper gives the exact coefficient, or raises `IntegerOverflow` where it does not fit." For example, `34 CHOOSE 16` does not fit `ZZ32` and raises inside the table (`intSlowCautiousChoose`). The smallest coefficients past the table are now "the smallest of these".
- **F-305 (wording).** "on the compiled path both libraries pass its arguments through the `NN32` argument transfer": the prelude calls the transfer helper itself (`jMakeZZ32FromNN32`), and the one library gets it from the checker's rewrite. "the guards" is cut from the test list, since no skill defines the word; the tests stay.
- **F-331 (wording).** The test list now reads "the expected failure `compiler_tests/XXXZZNarrowRungP` (R-349)", the row's reproducer. The F-32 sentence now reads "The getters' 5 bare helper bindings are among the one library's live native bindings that F-32 counts", which says why F-32 is named.
- **F-403 (rule).** "within P-37" now has its few words: "which adds no declaration to the compiler's prelude" (P-37).
- **F-411 (rule).** "(R-?1)" now has whose the repair is: "its correction the curator's open question (R-?1)", from the row's notes (E.skeptic.3 in `PLAN.md`).
- **Concepts.** `concepts.md` adds the rung, the skeptic and the climb batch. It adds what a default that the curator has not decided asks of a worker. It notes the four terms that the skill already defines.

### Not taken

- **F-172:** a sentence that the passages are the revival's revisions, with their Appendix I entries. `check.md` marks it "for the judge; not owed", and it left unsettled whether the getters' and the power's passages are revisions too. Without that, the sentence could say more than its source.
- **For the judge:** P-38's few words beside R-441, R-523, R-524, R-525 (F-263), R-453, R-1208 (F-132), R-442, R-383 (F-124) and R-349 (F-331). `check.md` does not count it, since `compiler.md:34` already tells every compiled-path worker to leave the prelude's text, and no old line held those words.

## Questions for the curator

None. Every point was settled by a read.
