# Rung N, rung-library-numbers-comparisons: the judge's ruling

One contested fix, aa58ca3ef1, "strToFloat reads a leading plus as the sign, as strToInt does". Ruling: **uphold**. Decision: **stands**; the rung lands as the branch holds it.

## The fix

strToFloat (Library/FortressLibrary.fss:4873-4883) strips a leading `+` as it strips a leading `-`, remembering no negation for it; tests/StrToFloatWalk.fss gains one assertion, strToFloat("+1.5") = 1.5. The skeptic saw it fail on 933c2d5238 ('FAIL: a RR64: -48.5 =/= a RR64: 1.5', SKEPTIC.md, finding 2) and pass after.

## Why it is upheld

- Row 140's claim is that strToFloat "mis-parses a sign" (fortress-gap-ledger.md, row 140), not a minus alone: its cause is that the sum runs "over every character, sign included". A leading `+` is summed the same way, as the digit '+'.codePoint - '0'.codePoint = -5, so "+1.5" reads as -48.5, a silent wrong value of the very defect the row names. Leaving it would close the row with half its claim still true.
- The library's own way, which the skill asks a library change to follow (library.md): strToInt, beside strToFloat, documents "String may contain leading - or +" (Library/FortressLibrary.fss:4843-4844) and strips both (:4856-4859, `elif s[0] = '+' then (1, false)`). The worker's own row 140 commit message (d3b2e9f5a1) names strToInt as its model.
- Fork N1 (CLIMB-BATCH-37.md, "Forks the batch takes", item 12) says "`strToFloat` reads a leading minus and sums at `ZZ`". It states what the fix must do; it does not forbid reading a plus, and nothing on record says a plus must stay misread. Fork X3's limit, a fix that "reaches past the function its section names", is not crossed: the change is one arm of the same conditional in the same function.

## Which claims were right

- Worker: right that fork N1 names only the minus and that the decisions list took "strip and remember a leading minus"; wrong only in reading that as the whole of the row's sign defect.
- Skeptic: right on every point cited, the row's words, strToInt's documentation and code, and the failing and passing runs.

## For the curator

Taken where the record names only the minus: a leading `+` in strToFloat is read as the sign, after strToInt (Library/FortressLibrary.fss:4843-4859). The other way, reverting aa58ca3ef1, leaves "+1.5" at -48.5. Reversible by one revert.
