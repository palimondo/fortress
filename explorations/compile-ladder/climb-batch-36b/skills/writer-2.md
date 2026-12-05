I fixed four of the cold reader's eight flags in one commit and left four. Lint found nothing, and nothing is pushed.

**Commit:** `8a4a42aa1` — "fortress-repo: the cold read of climb batch 36b's landing" (`compiler.md`, `revival-changes.md`, `sources.md`).

### What changed, and why
- **`compiler.md`, what fails against the one library.** After my first task, this was a list of one item that still said "these constructs" and "none of these". "A test of one" could also be read as a test of the number one. It is now one sentence: "Against the one library, a compiled `println` of a number or a boolean fails with 'NoSuchMethodError', where walk runs it (ledger R-1098). Write no such `println` in a one-library run test. A test of it is an `XXX` test that names the row (`tests-writing.md`)."
- **`revival-changes.md`, the paragraph on a number type's own coercion of a numeral.** "A static argument is a `ZZ` only where nothing fixes a type" could be read as a rule for every static argument. The paragraph just before makes most of them a `ZZ32`. It now opens "Such a static argument", so it covers only a coercion's static arguments.
- **`revival-changes.md`, "`Number` declares nothing".** The sentence used an `i` that this paragraph never names. It also repeated the instruction that `compiler.md` gives. It now reads: "Until the switch-over, the compiler's prelude has no such getter. It declares the method `asRR64()`, called with parentheses, on `ZZ32` and `NN32` only." The instruction to write `i.asRR64()` now stays only in `compiler.md`, "Traps of the compiled path".
- **`revival-changes.md`, `/` on two integers.** "The one library's getter" could make a worker on walk ask whether walk has the getter. Walk does have it, because the one library is the interpreter's library. I cut "the one library's", because the paragraph on `Number` already says which libraries have the getter.

### Flags left, with reasons
- **`compiler.md`, "the prelude has no `isInfinite`".** The flag asks what to write instead. Any answer would be a workaround for the prelude's missing method, and the skill does not teach workarounds. No ledger row records the gap.
- **`library.md`, the term "getter".** The cold reader wants the difference between a getter and a method defined. The new sentence in "`Number` declares nothing" now names the call form: a method is "called with parentheses". I added no separate definition. The flag was low.
- **`revival-changes.md`, which spelling runs on both paths.** The flag asks for one spelling of the conversion into `RR64` that works under walk and against the prelude. The prelude's missing conversion of a `ZZ32` into `RR64` is ledger R-442. A sentence on how a program for both paths gets round it would teach a workaround. No run on record shows whether walk accepts `x.asRR64()` either. If this belongs anywhere, it belongs in R-442's row.
- **`revival-changes.md`, a `ZZ64` has no route into `RR64` against the prelude.** This is again the prelude's missing conversions, R-442. The word "only" in both places already says it. The added clause would also put a prelude limit into the orientation, which is the wrong part for it. The flag was low.

### Decisions not taken
None. No fix changes what a rule means.

### For the coordinator
- **R-442:** under walk a number converts by the getter `x.asRR64`, and against the prelude by the method `x.asRR64()`. No single spelling is known to run on both paths, and a `ZZ64` has no conversion into `RR64` against the prelude. The fix is the prelude's, or the switch-over.
- **No ledger row** records the prelude's missing `isInfinite`.
- **No ledger row** records that the prelude declares `asRR64()` as a method where P-165 asks for a getter. R-442 covers only the missing conversion.
---
session ade87b94-f291-4de9-830b-83e8cbb495ac turns 11 cache writes 15109 reads 773546 output 7075 labels {'ephemeral_1h_input_tokens': 15093, 'ephemeral_5m_input_tokens': 0}
