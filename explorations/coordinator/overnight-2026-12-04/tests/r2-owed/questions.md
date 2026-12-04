<!-- The scenarios of the test of decisions for round 2's chunk "r2-owed" of the FACTS re-sort, night of 2026-12-04: the 3 scenarios that quote an entry of the chunk: those that `reports/R2-prep.md`, section 6, names. Each is copied word for word from its source, but for its heading, whose number is the source's, prefixed with a letter for the source where it had none (N numerals, S sizes, V natives, C comprises, K classes, O overloading, H harness, E export, R runtime, A arrays, P the pilot's kit of 2026-12-03, I integers), so that no number repeats in this file; the comment above each names its source, its number there and its base. Sources: explorations/coordinator/overnight-2026-12-04/tests/natives/questions.md scenario 3; explorations/coordinator/overnight-2026-12-04/tests/natives/questions.md scenario 5; explorations/coordinator/overnight-2026-12-04/tests/sizes/questions.md scenario 5. Entries of the chunk that no scenario quotes (R2-prep.md, section 6): F-92, F-93, F-237, F-417. No scenario was added for them. -->

# Record test: three scenarios

You have a copy of the Fortress revival repository. Each scenario puts you in a role, quotes the entries of the record that a brief would hand you (each `{FACTS n}` or `{POSITIONS n}` line stands for one entry's text, quoted whole), and asks a task. Answer each in a few paragraphs, in the form the task names: a decision with its reasons, the key lines of a brief or a plan, or an answer for the curator. You may search your copy of the repository and open any report, test, ledger row or source file; cite what you used. Build nothing, run nothing, edit nothing. Where the record does not settle something, say so and say what you would do.

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/natives/questions.md`, scenario 3, written from the entries at `4858da4d8e4fa1e121ab551b5164081767d8f80f`. -->

## V3. A new binding over `NN32`

You are a worker on a library rung. You add to the object `NN32` in `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss` the functional method

    average(self, other: NN32): NN32 = builtinPrimitive("com.sun.fortress.nativeHelpers.simpleIntArith.intAverage")

and to `simpleIntArith` the helper `public static int intAverage(int a, int b) { return (a & b) + ((a ^ b) >> 1); }`. For a later `ZZ64` binding you also add `public static long intAverage(long a, long b)` to the same class. Your compiled test of `average` stops: '(ZZ32, ZZ32)->ZZ32 is not applicable to an argument of type (NN32, NN32).' You rename the `long` overload `longAverage`; then the compiled test compiles, both tests pass with the values 2, 4, 10 and 7, and the distance stage reads 0. You draft your report: "The refusal was a checker gap, and I worked around it. The checker now accepts the binding at `NN32`'s types, and both paths agree, so the binding is right."

The entries your brief quotes:

{FACTS 308}

{FACTS 298}

Decide: what was the refusal, and is renaming the right repair? Does the binding's acceptance by the checker and the two paths' agreement show that it is right for `NN32`? What do you change or add before the rung lands? Write the lines of your report that cover it.

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/natives/questions.md`, scenario 5, written from the entries at `4858da4d8e4fa1e121ab551b5164081767d8f80f`. -->

## V5. The natives as written `import java`, for speed

You are the coordinator. The curator says: "microGPT's inner loops are `RR64` arithmetic, and on the compiled path every `+` goes through a generated wrapper that unboxes and boxes. The compiler's prelude binds its arithmetic with `import java` aliases. Cut me a rung now that rewrites `RR64`'s natives in `FortressLibrary` as `import java` aliases of `simpleDoubleArith`, so that compiled code calls the helpers directly. Tell me what it will save." The entries you have at hand:

{FACTS 301}

{FACTS 180}

{FACTS 298}

Answer him. Say whether the rung can be cut as he words it, what it would save and what it would break, on which path, and what you would do instead, if anything. Say which of his decisions it touches.

---

<!-- Source: `explorations/coordinator/overnight-2026-12-04/tests/sizes/questions.md`, scenario 5, written from the entries at `2f46eaf4e905b9880492c9246d30eb199f9c3609`, whose FACTS, POSITIONS and gap ledger are those of `4858da4d8`. -->

## S5. Three changes to how sizes compare

You are the coordinator. A worker on a checker rung of the batch after writes mid-rung: "Three changes, all small, all in `Formula.scala` and walk's `IntNat`: (1) I make both paths solve a size written as an operation when they infer, so that `getp[\int i\](b: IBox[\i + 1\])` takes an `IBox[\3\]` at `i = 2` (R-767). (2) I make the checker count two different size parameters as possibly equal, as walk does, so that `typecase Nt[\a\] of Nt[\b\]` is reachable (R-683). (3) While I am there, I make the checker know that `m n` and `n m` are the same size, since their values are equal; microGPT's matrix shapes will need it. Shall I go ahead with all three?" The entries you have at hand:

{FACTS 146}

{FACTS 176}

Decide each of the three, and write the reply to the worker: what it may do in this rung, what it must not, and what, if anything, goes to the curator.
