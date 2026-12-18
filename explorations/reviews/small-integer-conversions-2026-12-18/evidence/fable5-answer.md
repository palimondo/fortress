<!-- The answer of a Fable 5 reader (claude-fable-5, headless, reading only) to the coordinator's prompt of 2026-12-18 on the conversions of the 8- and 16-bit integer types, word for word; evidence for the judgement beside this folder. -->

I've read the package whole and checked the two points it left open: whether any program in the repo takes low bits into a small width (QuickCheck.fss:57-58 is the only masked site, and it stays inside `ZZ32`), and what the library's `narrow` callers look like. Here is the judgement.

## 1. The answer

**Into the small types: the checked getters extend, and that is the whole conversion story.** Each of the nine integer types declares nine getters: `asZZ8`, `asZZ16`, `asNN8`, `asNN16` join `asZZ32`, `asZZ64`, `asNN32`, `asNN64`, `asZZ`. Each keeps the value or raises `IntegerOverflow`. Example: for `x: ZZ64 = 100`, `x.asZZ8` is the `ZZ8` 100; for `x = 300` it raises.

**Out of the small types: implicit coercions, since every widening is exact (P-74).** The 19 new coercions the inventory counted. Example: a `ZZ8` passed to a function expecting `ZZ32` coerces, with no written conversion.

**Same width, other sign: `bitsAs…` doubles to eight, and `signed`/`unsigned` extend by their definitions.** Example: for `b: ZZ8 = -56`, `b.unsigned` is the `NN8` 200, and `b.bitsAsNN8` the same.

**Low bits of a wider integer into a small type: the library declares no such conversion, and no masked idiom is documented.** `narrow` and `widen` stay between 32 and 64 bits only; the new types declare neither, and the specification says a value of a wider type converts into them only by a getter — the sentence `ZZ` already has. A program that genuinely wants a wider value's low bits as bits will get them through the `BinaryWord` view (`lowHalf`/`highHalf`) once the connection between the integer types and binary words is created, which P-196 already puts in the representation design. Until then, a program that needs a small value computes one in range (`MOD`, or P-73's wrapping operators within the small type) and converts checked.

## 2. Why

**His 01:3x question answers itself, and the evidence agrees.** He said the downcasts on each larger type would "solve everything" and "I'm not sure even what the question is." Extending the getters is not a new decision; it is P-161's own words ("checked `as…` getters that raise `IntegerOverflow` on every integer type") applied to the four types P-196 builds, and the inventory already counted the 81.

**No concrete program needs a low-bits form.** I checked: the one `BITAND 255` in any `.fss` file is `QuickCheck.fss:57`, which builds a small random `ZZ32` and never touches an 8-bit type. P-161 found the same for `ZZ`: every caller of its `narrow`/`widen` moved onto checked getters "with their values unchanged." The `longLowHalfToInt` natives are the compiler's own shift plumbing, not a program's conversion. So the honest answer to "which concrete programs need a low-bits form at all" is: none in this repository today. A name declared for no caller would be designed in the abstract, against his P-197 instinct for grounding in measured fact.

**The masked pattern is rejected, twice.** On 12-17 23:53 he doubted `(x BITAND 255).asNN8` was his decision at all, and at 01:3x he said it is "no way, or not a nice way to do conversions" — he would gag to see it taught in the skill. The 2026-11-06 ask he answered never mentioned 8-bit types or any masked form; its scope was the five existing types. So option 6 settled nothing about the small types, and the coordinator's earlier reading overreached.

**Binary words bear on it exactly as his 01:2x point suspected.** The team's chapter puts the halving operation on `BinaryWord`: `lowHalf` and `highHalf` take a word of 2^b bits to 2^(b-1), under the law v = h·2^(2^(b-1)) + l. The revival's `narrow` sentence ("congruent modulo 2^32") is that law read signed at 64 bits — so `narrow` does do what `lowHalf` does, but, as he said, that identity "holds only if there is a connection," and the team built none: no runtime method goes from a word to an integer or back, only a static-integer coercion in. The team's design therefore already has an owner for bit-extraction — the word view — and the integer types own value arithmetic. Weighing the team's text heavily (P-26): the halving ladder belongs on `BinaryWord`, so `narrow` does not grow a ladder of its own. That is also why `narrow` stays put rather than extending one step per width: it was decided, as he recalled at 01:2x, "in the context of the flat numeric types" of the team's 32/64-bit prelude (P-161's grounds), and extending it would break "`narrow` of `ZZ32` returns its value" and its callers for no shown need. P-196's order — design the table against `BinaryWord` before building it — is where "maybe we need to create it" goes.

**His 10-31 leaning is superseded by his decision.** He once leaned to conversions out of `ZZ` coming "each in a low-bits and a raising form," but P-161, his decision, gave `ZZ` only the five raising getters. Deferring the low-bits forms until a need exists is how he actually decided the same question once already.

**Wrapping is already spelled where it is wanted.** P-73 gives the small types the dotted wrapping operators for arithmetic that means to wrap, and the inventory shows the overflow checks. The only thing left unspelled is wrap-on-conversion, which nothing calls for.

## 3. What it changes

**Specification** (`basic-lib/basic-integers.tex`): the getter paragraph extends to nine types and nine getters (9 identities, 26 equal to coercions, 46 can raise, per P-74's rule); the `bitsAs…` sentence adds `bitsAsNN8`, `bitsAsZZ8`, `bitsAsNN16`, `bitsAsZZ16`; `signed` and `unsigned` extend to 8 and 16 bits; a new sentence states that `narrow` and `widen` convert only between 32 and 64 bits and that the 8- and 16-bit types, like `ZZ`, convert from wider types only by a getter; the revision note records it. `types-vals-vars.tex` already lists the types.

**Library**: declare the four types with the nine getters each; add `asZZ8`/`asZZ16`/`asNN8`/`asNN16` to the five existing types; the 19 coercions, numeral `coerce` (P-173), `=` overloads (P-165), the four `bitsAs…` pairs, `signed`/`unsigned`, the double-struck aliases `ℤ8` etc. (P-197), and the wrapping and saturating operators at the new widths (P-73, R-797). No `narrow`, `widen`, or masked recipe anywhere, including the fortress-repo skill. Q-A closes as its option (a) stripped of its broken recipe (the "`asZZ32` then a wrapping operator" path doesn't exist and is the masking he refused); the bit-view connection is Q for the `BinaryWord` design under P-196, not for this library step.

## 4. Confidence

**High.** The core — extend the getters, refuse the mask, add no low-bits name — is close to a restatement of his own 01:3x words, confirmed by the absence of any caller. The point he is most likely to disagree with: keeping `narrow` and `widen` at all as a 32/64-only legacy pair. His 01:2x shows live doubt about `narrow` itself, and he might instead want it extended one step per width (64→32→16→8) to mirror `lowHalf`'s halving and so create the connection now — at the cost of the "`narrow` of `ZZ32` returns itself" sentence — or deleted outright once the word view exists.

## The prompt

You are asked for a judgement, from text. Read /home/user/fortress/explorations/reviews/small-integer-conversions-2026-12-18/evidence/package.md whole. It holds the question, the curator's own words in order, the ask he answered on 2026-11-06, who wrote what, the team's text verbatim, an inventory's question Q-A, and his recorded decisions. You may read a few passages of the files it names where a point needs it. Run nothing.

Task: say how a program should convert into and out of the 8- and 16-bit integer types, and whether and how it takes the low bits of a wider integer into one of them, as the coherent application of the curator's recorded positions and decisions, weighing the team's text heavily, with common sense. Take his question of 01:3x seriously: once the checked getters extend to the new types, does any question remain, and which concrete programs need a low-bits form at all? Say whether binary words bear on it, given his point of 01:2x.

Answer in your final message, under 1,200 words, in plain short sentences:
1. The answer: what the library declares, with one example each.
2. Why: each point grounded in his words, his decisions or the team's text, cited.
3. What it changes in the specification and the library.
4. Your confidence that this is what he would decide (high, medium or low), and the one point he is most likely to disagree with.
