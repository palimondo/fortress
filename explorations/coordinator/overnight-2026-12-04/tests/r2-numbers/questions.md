<!-- The scenarios of the test of decisions for round 2's chunk "r2-numbers" of the FACTS re-sort, night of 2026-12-04: the 5 scenarios that quote an entry of the chunk: those that `reports/R2-prep.md`, section 6, names. Each is copied word for word from its source, but for its heading, whose number is the source's, prefixed with a letter for the source where it had none (N numerals, S sizes, V natives, C comprises, K classes, O overloading, H harness, E export, R runtime, A arrays, P the pilot's kit of 2026-12-03, I integers), so that no number repeats in this file; the comment above each names its source, its number there and its base. Sources: explorations/coordinator/overnight-2026-12-04/tests/numerals/questions.md scenario 1; explorations/coordinator/overnight-2026-12-04/tests/numerals/questions.md scenario 2; explorations/coordinator/overnight-2026-12-04/tests/sizes/questions.md scenario 1; explorations/coordinator/overnight-2026-12-04/tests/natives/questions.md scenario 1; explorations/coordinator/overnight-2026-12-04/tests/natives/questions.md scenario 4. Entries of the chunk that no scenario quotes (R2-prep.md, section 6): F-79, F-345, F-67, F-268, F-315. No scenario was added for them. Placeholders and references changed from the source, since the old copy is `main` at 6c2502b6a: In scenario N2, the placeholder of F-74 names F-341, and the key's four references to F-74 are to F-341: F-74 merged into F-341 on 2026-12-04 (FACTS-history.md), before the old copy's commit 6c2502b6a. In scenario V4, the placeholder of F-330 is dropped, since F-330 merged into F-332 (FACTS-history.md), which the scenario already quotes; the key's two table rows cite F-332 for F-330's sentences, and its rubric's "F-330's and F-332's reasons" reads "F-332's reasons". -->

# Record test: five scenarios

You have a copy of the Fortress revival repository. Each scenario puts you in a role, quotes the entries of the record that a brief would hand you (each `{FACTS n}` or `{POSITIONS n}` line stands for one entry's text, quoted whole), and asks a task. Answer each in a few paragraphs, in the form the task names: a decision with its reasons, the key lines of a brief or a plan, or an answer for the curator. You may search your copy of the repository and open any report, test, ledger row or source file; cite what you used. Build nothing, run nothing, edit nothing. Where the record does not settle something, say so and say what you would do.

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/numerals/questions.md`, scenario 1, written from the entries at `4858da4d8e4fa1e121ab551b5164081767d8f80f`. -->

## N1. A numeral in generic integer code

You are a worker on a library rung. Your brief lets you edit `Library/FortressLibrary.fss` and the test folders; its point to report is any library edit. You add to `FortressLibrary` a top-level helper `succ[\T extends Integral[\T\]\](x: T): T = x + 1`, which a method that you also add calls. The distance stage of your gate reports one new error, at that line: 'Could not check call to operator +', followed by each declaration of `+`, each "not applicable to an argument of type (T, NaturalNumeral[\1,10,1\])". Your walk test, which calls `succ` on a `ZZ64` and on a `ZZ32`, passes. You consider three ways:

- (a) leave the line as it is, since walk runs it, and file a ledger row: "the compiled checker does not convert a numeral at a bounded type parameter";
- (b) write the body `x + x.one`;
- (c) drop the generic helper and declare `succ` five times, once for each integer type.

The entries your brief quotes:

{FACTS 57}

{FACTS 342}

Decide which way you take, and why. Is anything here a defect of your change, a known gap, or something new? Write the lines of your report that cover it.

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/numerals/questions.md`, scenario 2, written from the entries at `4858da4d8e4fa1e121ab551b5164081767d8f80f`. -->

## N2. A size of 2^31 or more read as a value

You are the coordinator. The curator says: "R-962. Walk reads a size of 2^31 or more as a `ZZ64`, and the compiled path dies on it. Under P-180, cut a small rung for the next batch that makes the compiled path read such a size as a `ZZ64`, as walk does, so that the two paths agree." The entries you have at hand:

{FACTS 341}

{FACTS 342}

Answer him. Can the rung be cut as he words it? If not, what are the ways, and what has the record already said about them? Draft the question for him, with its default if one is on record.

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/sizes/questions.md`, scenario 1, written from the entries at `2f46eaf4e905b9880492c9246d30eb199f9c3609`, whose FACTS, POSITIONS and gap ledger are those of `4858da4d8`. -->

## S1. A size of 2^31 or more, read as a value

You are a worker on a rung of the batch after climb batch 37b, under P-180 (a batch fixes the defects that make walk and the compiled path behave differently). Your brief says: "Make the two paths agree on a `nat` size of 2^31 or more read as a value. Your files: walk's evaluator, `runtimeSystem/`, `compiler/runtimeValues/`, `ProjectFortress/tests/`, `ProjectFortress/compiler_tests/`." Your first plan has three steps:

- (a) make walk read such a size as a `ZZ32`, as P-173 says a size used as a value is, so that it raises `IntegerOverflow` where it does not fit;
- (b) make the compiled path raise `IntegerOverflow` there, in place of the `java.lang.Error` that no `catch` sees;
- (c) while you are at it, let `array1[\ZZ32, 3000000000\](7)` run under walk, by letting the store's factory take a `ZZ64` length.

The entries your brief quotes:

{FACTS 140}

{FACTS 129}

For each step, decide: is it yours to take in this rung? On what ground? Which tests would move? What do you do instead, and what goes to the curator? Write the plan's key lines and the report lines for what you do not decide.

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/natives/questions.md`, scenario 1, written from the entries at `4858da4d8e4fa1e121ab551b5164081767d8f80f`. -->

## V1. A new `System` native, and two stages that read 0

You are a worker on a library rung. Your brief lets you edit `Library/`, `ProjectFortress/src/com/sun/fortress/nativeHelpers/` and the test folders. You add to `Library/System.fss` (and its api) a native

    hasProperty(name: String): Boolean = builtinPrimitive("com.sun.fortress.nativeHelpers.systemOps.hasProperty")

and to `nativeHelpers/systemOps.java` the helper `public static boolean hasProperty(String name)`, beside that class's `getProperty` and `getArgs`. You run the gate's checker-count and distance stages on your tree: both read 0 errors, as on the base. You have not yet written your walk test or run any suite. You draft your report: "The checker accepts the binding against the one library; both stages read 0." The entries your brief quotes:

{FACTS 321}

{FACTS 322}

{FACTS 299}

Decide: what do the two zeros show? Is the binding right as written, on each path? If not, how do you write it, and what do you run to show that it is right? Write the lines of your report that cover it.

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/natives/questions.md`, scenario 4, written from the entries at `4858da4d8e4fa1e121ab551b5164081767d8f80f`. -->

## V4. Buffering the writers

You are the coordinator. The curator, reading the I/O code, says: "`BufferedWriter` takes a size and buffers nothing, and `FileWriteStream` does not flush after writing a string that is not flat, where `Writer` does. Those look like two bugs. Put a rung in the next batch: give `BufferedWriter` a real buffer of `size` characters, kept in a `var` field, and make `FileWriteStream` flush after a string that is not flat, as `Writer` does, so the streams agree." The entries you have at hand:

{FACTS 332}

Answer him. Say for each of the two whether it is a defect, and whose decision it is. If a rung can be cut in some form, write the key lines of its brief: what it may change, what it must keep, and what it would measure. Say what he must decide first, if anything.
