# The specification's change: the numerals among the results of an expression

One passage changes, `Specification/basic/inference.tex`, section "A Numeral Whose Conversions Tie". Its entry in Appendix I is "The numerals among the results of an expression" (`revival-numeral-results`, `Specification/appendices/changes.tex`).

**The text before** (the revival's own, `Specification/basic/inference.tex:389-391` at 04d3f8648b):

> The branches of an `if` or `case` expression whose value is bound to a variable declared without a type are read in the same way: numerals there take the narrowest default that holds them all.

**The text now:**

> The branches of an `if`, `case` or `typecase` expression, the block and the `catch` clauses of a `try` expression, and the body of a `label` expression with the `with` value of each `exit` from it, are read in the same way where the value of the expression is bound to a variable declared without a type: numerals there take the narrowest default that holds them all, also where the expression is the last of a block or the body of an `atomic` expression. A `throw` or an `exit` among them gives no value and does not count.

**The reason.** The rule's ground is that a variable has one type, so the numerals that it can hold take one default together (P-173). That ground does not depend on which expression chooses among them. Both implementations read every one of these forms so already, for a numeral that is itself the result: `programs/JoinForms.fss` binds `y` to an expression whose results are 1 and 3000000000 in each form and prints `ZZ64` for each under the interpreter, and `JoinFormsCompiled.fss` does so compiled. `throw` and `exit` have the type `BottomType` (`Specification/basic/expressions/throw.tex`, `label.tex`), which adds nothing to a union of types.

**What the text does not say.** It names no rule of its own for tuples among the results. Two tuples of numerals, `(1, 2)` and `(3000000000, 4)`, are numerals in the branches too, so the sentence covers them, whether it is read for each position or for all numerals together. The compiled checker refuses to bind two names to such an `if`, and the interpreter gives each tuple its own numerals' defaults. The entry's effect names both departures (row NEW-A-1). A tuple with a typed value at one position and a numeral at the same position in another branch, as `(n, 7)` beside `(7, n)`, is not numerals alone, and no sentence says how it is read.

**The way back.** Restore the old sentence and drop the box and the entry. The text would then have to say what type a numeral has that is the result of one of the other forms, since it has none of its own when the program runs.
