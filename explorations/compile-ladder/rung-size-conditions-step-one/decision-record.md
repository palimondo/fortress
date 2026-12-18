<!-- Decision record of climb batch 42's rung Z, the size conditions' Step 1: each passage of the specification that the rung changes, its original and new text, the reason and the way back (the revision form's fourth part). -->

# Decision record: size conditions, Step 1

The decision: the curator's word of 04:59 UTC on 2026-12-18 to build Step 1 of `explorations/reviews/size-conditions-design-2026-12-18.md` ("I guess we should build this"), with review-queue items 682 (an open condition at a call is met only where a clause around it states it alike) and 683 (any bracketed size as an exponent) at their defaults; P-55 (sizes compared by their written form, applied to conditions), P-173 and P-174 (static expressions computed exactly), P-180 (a difference between the paths is a defect). The design's part (g), less its last point (the binary chapter's `maxBinaryWordBitLog`, the word rung's).

## 1. Where Clauses: the paragraph on size conditions

Original: none. The Working Draft of February 2011 lists "an arithmetic constraint" and "a boolean constraint" among the forms of a static parameter constraint and says nothing more of them (`Specification-1.0-frozen/basic/trait-parameters.tex:319-337`; the same lines at `Specification/basic/trait-parameters.tex:366-384`, unchanged).

New text: `Specification/basic/trait-parameters.tex:386-429`, after the sentence that points to the where calculus and before the paragraph on conditional extension, with the box `revival-size-conditions`. It says:

- the arithmetic constraints, comparisons and equations of `nat` and `int` static expressions, are the clause's size conditions; each is a boolean static expression, decided at each instance at its static arguments and computed exactly, not in `ZZ32` (`2^(2^6) > 0` holds);
- the exponent of a power in a size is a numeral, a name or any size in parentheses (`2^(b-1)`);
- a call (a functional's or a method's, the receiver's static arguments read for a method), a use of a type (a declared type, a constructor call, an `extends` entry) is a static error where a size condition is false at its static arguments; a coercion whose condition is false does not apply, so a numeral outside a numeral coercion's bound is a static error;
- a condition not computed where its sizes are numerals (a power not computed) is an error as a false one is;
- at a call or a coercion, a condition that names a static parameter of the code around holds only where a where clause around states it alike once numerals are computed (item 682's default; P-55);
- at a use of a type, such a condition is decided where the instance is made; an instance whose condition is false is not made, and the program fails there with an error that names the condition (the kind of error left open: review-queue item 701, X23's default being the class loader's `java.lang.Error`);
- a member whose own size condition is false at an instance does not exist there; its declared types are not formed, and a call of it is a static error; so `W[\0\]` is made for `low(): W[\b-1\] where { b > 0 }`.

Reason: the design's sections 3.1 (b) to (e); the probe's patch builds each sentence and its gated tests show it on both paths (`explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md`, "The gated tests"). A condition is a static expression, built from literals, operators and static parameters (`Specification/basic/expressions/constant.tex`, "Static Expressions and Values"), so it is computed exactly; the `ZZ32` reading of a size is for a size used as a value in a body (`trait-parameters.tex`, "Nat and Int Parameters", its box).

Boolean constraints, whose names are `bool` static parameters (the parser's `BoolPrimaryFront` holds only `true`, `false`, a name and a parenthesised boolean expression, `parser/MayNewlineHeader.rats:347-363`), are left out of the paragraph: neither path decides one (row NEW-Z-1), and Step 1 leaves them to the repair of `bool` static arguments.

The way back: the alternative not taken, every open condition left to the instance (the design's section 8, decision 2), changes the sentence on calls and coercions to "decided where the instance is made"; it would accept calls that the static check now refuses, and leave a function's or a method's condition unchecked on the compiled path, whose class loader sees only a type's. Removing the paragraph returns the text to its silence.

## 2. The grammar's exponent of a size

Original: `Specification-1.0-frozen/appendices/grammars/concrete-syntax.tex:546`, `IntExpr ::= ... | IntExpr ^ IntVal | ...`, where `IntVal` is a numeral or a qualified name.

New text: `Specification/appendices/grammars/concrete-syntax.tex:547`, a production beside it, `IntExpr ^ ( IntExpr )`, without a box: the simplified grammar's tables hold none, as for the entry `revival-typecase-names`. The parser's rule is `MulExpr ::= IntBase (^ IntBase)?`, `IntBase ::= IntVal | ( IntExpr )` (`parser/MayNewlineHeader.rats:236-239`, `:284-290`).

Reason: item 683's default; the binary chapter writes `2^{b-1}` and `-2^(b-1) <= r < 2^b` (`Specification/advanced-lib/binary.tex`, its coercions from `IntegerStatic`), a power whose exponent is a size. The way back: remove the production; `2^(b-1)` then does not parse, and the exponent must be a numeral or a name.

The ASCII `<=` and `>=` of a where clause, which the patch makes parse (R-1521), need no text: the grammar writes `≤` and `≥`, whose ASCII spellings the operators chapter gives.

## 3. Appendix I

New text: `Specification/appendices/changes.tex:7354-7452`, the entry `revival-size-conditions`, before "Passages not yet revised": affected sections, the change, the rationale with the way not taken, the effect with each departure (walk refuses when the program runs; a call of an unformed inherited functional method fails under walk as no overload matching; the compiled checker does not decide at a call whose static arguments are written, row NEW-Z-2), the original text, route C.

## 4. Sentences made false and not edited here

The patch makes false two sentences outside the passages above, which the rung reports for the gather (its brief): the effect of `revival-sizes`, `Specification/appendices/changes.tex:4466-4470` ("it does not check a size computed at that time against its parameter's kind, and makes a size beyond N32 that the interpreter refuses (row 675 ...)"), and the front matter's list of features not yet supported, `Specification/fortress/preamble.tex:107-109` ("the check of a condition when a program runs"). The rung's REPORT.md gives the words that make each true.
