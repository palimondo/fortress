# Decision record: the numerals of tuples among the results of an expression

Climb batch 45, rung T; written with the batch's record. One passage of `Specification/basic/inference.tex`, "A Numeral Whose Conversions Tie", under Appendix I's entry `revival-numeral-results`.

- **The Working Draft** of February 2011 does not say how such a numeral is read. The passage is the revival's own text.
- **The text until now** (`Specification/basic/inference.tex:312-318`): the branches of an `if`, `case` or `typecase` expression, and the results of a `try` or a `label`, "are read in the same way where the value of the expression is bound to a variable declared without a type: numerals there take the narrowest default that holds them all".
- **New,** after that sentence: "Where the results are tuples, the numerals at each position take together the narrowest default that holds them, each position by itself." The box says that the passage did not speak of tuples.
- **Reason.** Both implementations bind `(a, b) = if c then (1, 2) else (3000000000, 4) end` as a `ZZ64` and a `ZZ32` (`compiler_tests/NumeralTupleUnlikeDefaults`, `tests/NumeralJoinNarrowestWalk`). A variable has one type, so the numerals that it can hold take one default together, and two names bound to a pair are two variables. The section's own rule for a type parameter holds together only the numerals that one parameter takes.
- **Decided** by the coordinator in the batch's record, `explorations/coordinator/CLIMB-BATCH-45.md`, section 6, decision 9, which section 1 tells the curator as point 7; it stands unless they turn it round. By the letter of the old sentence, which speaks of the numerals of the branches as a whole, `b` would be a `ZZ64` too.
- **Appendix I.** The entry names the sentence under "Change", gives the reason and what a reversal needs, and has the example of a `typecase` under "Effect".
- **The way back.** Strike the sentence and the words in the entry, and say in its place that the numerals of all positions are held together; `Functionals.meetingByPosition` and walk's `Numerals.atJoin` then take one default for all.
