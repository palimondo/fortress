# Judge's ruling on rung N of climb batch 40b: the contested fix of R-1375

Head judged: `3760152857`, the skeptic's verdict. One launch of this role worked the rung; no earlier JUDGE.md was on the branch. Nothing was built or run for this ruling; the evidence below is the code read at file:line, the specification, POSITIONS, the ledger, and the skeptic's and the worker's quoted runs.

## Decision

**stands.** The one contested fix, `75bc7026d3`, is upheld. The rung lands as the branch holds it.

## The contested fix: `75bc7026d3`, upheld

The question is how the fold writes a negative radix-point constant. Take `0.25 - 0.75`. The worker's `028df7f6fd` wrote it as one numeral under its minus, the text `-0.5`, the form of a written `-0.5`. The skeptic's `75bc7026d3` puts back the base's form: prefix minus on the folded numeral `(0.5)`. It then fixes R-1375 in the checker, `STypeChecker.foldedNegativeAt` (`scala_src/typechecker/STypeChecker.scala:601-615`, called at `:551` and in `placedAt` at `:627`).

### What decides it

The specification separates the two forms. `Specification/basic/expressions/literals.tex:265-270`: "A numeral as written under the prefix operator `-`, as `-3`, is that operator of the type applied to the coercion's result for the numeral, so a type without that operator refuses it; any other static expression of numerals alone is folded first and reaches the type only through the type's coercion from the folded constant's default type, as `1/2` through a coercion from `QQ`, and a type without that coercion refuses it." P-174 (`POSITIONS.md:109`) says the same as a decision on record: "at a program's type `-3` is the type's own prefix `-` applied to the coercion's result for `3`, and a type without `-` refuses it; any other expression of numerals alone folds first (P-173) and reaches such a type only through its coercion from the folded value's type, such as `QQ` for `1/2`, since coercions do not chain."

`0.25 - 0.75` is "any other static expression of numerals alone", not a numeral as written under `-`. So at a program's own type `CC` that declares numeral coercions and a prefix `-` but no coercion from `RR64`, `c: CC = 0.25 - 0.75` is a static error on both paths.

### The skeptic's claims

- **Right: the worker's form erases the mark that this rule reads, on both paths.** The node's kind is read from its text (`nodes_util/NumeralNumbers.java:41-45`): `(` marks `STATIC`, a fold's result, and `-` marks `NEGATED`, a written negated numeral. The worker's text `-0.5` is `NEGATED`. Two checker sites read the kind. At a type that is not the library's, `CoercionOracle.buildNonTuple` refuses a `STATIC` numeral (`scala_src/typechecker/CoercionOracle.scala:220`), and gives a `NEGATED` one the type's prefix minus on the coercion's result (`:224-228`). `numeralRefusal` skips `STATIC` (`:239`). Walk reads the same kind: `Numerals.isStaticExpression` (`interpreter/evaluator/values/Numerals.java:575-576`), read at `:570` and at `Coercions.java:70` and `:302`. So under the worker's form the folded constant reaches `CC` through `CC`'s numeral coercion and its minus, as a written `-0.5` does. The skeptic's runs show it, SKEPTIC.md, finding 1:

      old-fortress.sh ... SkFoldOwnType.fss            Type mismatch binding -0.5:RR64 (type RR64) to c (type CC)
      bin/fortress SkFoldOwnType.fss (rung's head)      FAIL: the folded constant 0.25 - 0.75 at a type with numeral coercions only was accepted, -1.0
      old-fortress.sh ... compile SkFoldOwnType.fss     Right-hand side has type RR64, but declared type is CC.
      bin/fortress compile SkFoldOwnType.fss (head)     (no error)

  That is a step against a decision on record. Under "Points to report" it would hold the push.
- **Right: putting the fold back puts no path behind the base.** The command below prints nothing for the fold, its unit test and R-956's walk test:

      git diff --stat 0f595ad34f HEAD -- .../desugarer/IntegerLiteralFoldingVisitor.java .../desugarer/NumeralFoldJUTest.java ProjectFortress/tests/XXXNumeralFoldNoPrefixMinusWalk.fss

  R-1375's row claims only the compiled checker (`explorations/fortress-gap-ledger.md:917`). The checker fix closes its binding, its assignment, an argument and a declared return type (`one_library_tests/FoldedNegativeConstantAtRR32.fss`, SKEPTIC.md: 'OK (22 tests)').
- **Right, by reading only: no fold form within N's files keeps both rules.** A numeral node carries no sign of its own. Its numbers are the magnitude (`NumeralNumbers.java:76`, `.abs()`), and walk negates only a `NEGATED` node (`Numerals.java:268`, `:273`). So a form that is `STATIC` and negative needs its readers changed: walk's (rung W2's files) and the code generator's (rung D's). No run shows this.

### The worker's claims

- **Right: a written `-0.5` is one numeral, and at a library number type the folded constant converts as that numeral does** (P-173, `POSITIONS.md:108`: the fold gives "a signed constant, which defaults ... as an `RR64` with a radix point", and a place that fixes a type converts it). The skeptic's `foldedNegativeAt` gives the checker exactly that, and only where `NumeralConversion.libraryTarget(expected)` holds (`STypeChecker.scala:602-603`).
- **Wrong: the fold may not write the folded constant in the written numeral's form.** `literals.tex:265-270` makes the two forms differ at a program's own type. The form is not free to choose.
- **What the worker's form gained, and what upholding gives back:**
  - Walk at `RR32`: not R-1375's row, which names the compiled checker only. It is filed as NEW-N-3 (`record.md:57`).
  - The tuple assignment: R-1375's whole new line (`record.md:45`).
  - R-956's radix-point case: back to the base. The sentence of `Specification/appendices/changes.tex:5791-5794` on row 956 therefore stays true.

  Each is the base's behaviour, not a regression. Upholding does make the paths differ on `r: RR32 = 0.25 - 0.75`: compiled converts it and walk refuses it. On the base both refused it. By P-180 that difference is a defect. It is NEW-N-3's, the walk side, and its repair is a walk file, outside N's list.

### Test lines that the ruling keeps

The ruling keeps the base's text of `NumeralFoldJUTest.java:150-152`. No line of that test changes, so the third item of REPORT.md:105 no longer holds. REPORT.md:110, :119 and :133 also describe the worker's form. SKEPTIC.md, section 6, and record.md (`:9`, `:33`, `:41`, `:45`, `:57`) state the tree as it now stands, and the gather reads record.md. The ruling keeps no other respelled line, removed call or pinned message.

## For the gather

- **R-1375 is rewritten, not closed.** The brief's list of rows to close names 1375. Use `ledger.py rewrite 1375` with `record.md:45`, as `record.md:33` says ("Not closed: ... 1375 (its tuple assignment, below)").
- **Two walk tests may change state.** `tests/XXXFoldedNegativeConstantAtRR32Walk.fss` and `tests/NumeralFoldedNegativeOwnTypeRefusedWalk.fss` hold walk's present behaviour. Rung W2 edits walk's numerals, so on the merged tree:
  - If W2's walk converts the folded constant at `RR32`, the first test reports 'Missing expected failure'. That is NEW-N-3 fixed, to be promoted.
  - If the second test goes red, W2's change acts against `literals.tex:265-270`.
