# The checker's choice of a call's declaration, a module whose answers are kept

Rung D of climb batch 44, brought onto `main` at `5f8704a944` from eight finished patches. The design, the measurements and the audit are the
probe's: `../../perf-probes/rational-compile/REPORT.md`, sections 5, 6 and 8. This report gives what was applied, two defects of the patches that
I repaired, the runs and the checks.

## 1. In short

- The eight patches are applied as they are. No hunk had to be moved.
- **Two inputs of the choice were missing in the kept question.** Each let an answer be given to a call whose answer is another. On `main` both
  programs are right. With the patches alone, one ran the wrong declaration with no message, and the other refused a valid call. Both are
  repaired in `81ed400f52`, each with a gated test that was red.
- **A third defect, found by the skeptic:** a kept answer gave one type node to all the calls that share it, and of alike calls that make an ill-formed
  type only the first was refused. Repaired in `6c9e9bc5d6`, with a gated test that was red: `SKEPTIC.md`, section 2.
- Every other check agrees with the probe: the patches' tests pass, and the two programs that are refused each time give the base's text.

## 2. What was wrong, what changed, and which way was followed

The checker asked the same question again at every call. Which declaration a call runs is now answered once in its scope.

| patch | commit | what |
|---|---|---|
| 0001 | `728200c838` | a numeral's default type is found by its name (`CoercionOracle.typeReachedFrom`) |
| 0002 | `df46b844f0` | the choice is a module: `DeclarationChoice` takes types, returns a `Choice` and signals nothing |
| 0003 | `382ffe97f1` | `TypeAnalyzer.kept`, one rule for every kept answer; `KeptChoice.scala`, the question and the answer of a call |
| 0004 | `5862209151` | the function that a coercion calls is found once for two types |
| 0005 | `838a935d98` | a receiver's static arguments, a type's coercions and their targets are found once |
| 0006 | `4f98dd0d1a` | `ExpressionWalker`: four walks pass over types and references |
| 0007 | `23656b5c55` | two lists of parameter types are compared type by type |
| 0008 | `e0d212268e` | a test: the declarations in another order give the same choice |
| mine | `81ed400f52` | the two repairs of section 3, with their tests |

The way is the checker's own, the rule of F-235 and F-586: a kept answer's key holds every input that the answer reads, an answer that read the
static parameters or conditions in scope stays in that scope, one that opened a size is not kept, and all end with the check of the component.

**The specification.** `Specification/basic/overloading.tex:24-25` governs the choice:

> For an overloaded functional call, the most specific applicable declaration is chosen, if any.

It says nothing of how often the checker works that out. The two repairs rest on two other passages, quoted in section 3.

## 3. The two defects of the patches

The skeptic's question for a kept answer is what the answer reads that its question does not hold. I went through what `DeclarationChoice` asks of the
checker (`CallRules`) and what the answers read of an argument's expression. Two reads were not in `QuestionShape`.

### 3.1 A folded quotient and a folded negative constant were one question

The numeral fold writes a constant as `n / d` or as `-(0.5)`. The question is first asked without the constant's numerals, since most answers take it as a
value of its type (patch 0003, `QuestionShape.withoutNumerals`). That form did not say which of the two it is. Both can be an `RR64`. At `QQ` the
negative constant converts where it stands, as the numeral `-0.5` does (`STypeChecker.foldedNegativeAt`), and the quotient does not. So an answer
that the quotient got went to the negative constant:

    q: QQ = -1/2
    pick(q, 1.0/3.0)       (* pick(a: QQ, b: RR64) *)
    pick(q, 0.25 - 0.75)   (* main: pick(a: QQ, b: QQ);  the patches: pick(a: QQ, b: RR64) *)

`Specification/basic/expressions/literals.tex:340-345` gives `main`'s answer for the negative constant: "at a number type of \library\ it is
converted from its exact value". **This was a silent wrong choice**: the program compiled and gave another value.

*The repair*: `ConstantShape` holds the constant's operator, `/` or `-`, in both forms of the question (`KeptChoice.scala`, `Functionals.shapeOf`).

`main`'s answer for the quotient is a defect of `main`, by the same sentence (section 10). So the test asserts the negative constant alone.

*The way not taken*: to count each placing of a quotient at `QQ` as a read of its numerals. It would ask every folded quotient at `QQ` again by its
value, which is the cost that the probe took away (its 8.2, 286 questions made to 222).

### 3.2 Whether an argument writes its static arguments

A call that no declaration takes as it is has its arguments checked again at the parameters' types, where an argument is a call with inferred
static arguments (`DeclarationChoice.retyped`). The first thing that this retry reads is whether the argument writes them. The question did not
hold it, and only an argument that was in fact checked again kept the answer from being kept:

    meet(same(s), pair(s), b)         (* refused, on main too *)
    meet(same[\3\](s), pair(s), b)    (* main: accepted;  the patches: refused with the first call's refusal *)

`Specification/basic/inference.tex`, section "The Static Arguments of a Call", "The expected type", gives `main`'s answer. The parameter type at which
an argument is checked again is instantiated "by the arguments that are not so typed and by the expected type of the enclosing call", and an
argument that writes its static arguments is one that is not so typed.

*The repair*: a choice that comes to the retry with an argument to check again is not kept (`CheckerRules.isRetypable` in `Functionals.scala`). It covers
the retry's other read of the expression too, whether the argument is a reference (`DeclarationChoice.retyped`, `counting`).

*The way not taken*: a field more in `ValueShape`. It would keep refusals alone, and each later read of the retry would need its own field again.

## 4. The runs

**The two refusals, before the patches.** Only the four files of the two programs, on the base's code:

    ONE_JVM=1 .../merged-tests/junit.sh base ProjectFortress/compiler_tests XXXRefusedEachTime.test XXXCoercionTieEachTime.test
    File RefusedEachTime.fss has 6 errors.
    File CoercionTieEachTime.fss has 4 errors.
    OK (2 tests)

They are no expected failures: both refusals are right and hold on `main`. After the patches the two programs' texts are the same, compared with `diff`.

**`KeptChoiceJUTest`, red.** It does not compile on the base, which has neither `TypeAnalyzer.kept` nor `typedApplication`'s question. So I ran it on the
patched code with nothing kept, `-Dfortress.analyzer.answers.cache=false`:

    Expected failure: with fortress.analyzer.answers.cache=false nothing is kept, so KeptChoiceJUTest fails where it counts the choices made
    1) testQuestionAskedAgainIsNotChosenAgain ... the second question is not chosen expected:<1> but was:<2>
    Tests run: 7,  Failures: 5,  Errors: 0

**`XXXRefusedThenWritten`** (`compiler_tests/`), on the eight patches alone, then repaired:

    Expected failure: XXXRefusedThenWritten.test is red: the message holds 'has 2 errors', since the call at line 21 is refused with line 20's kept refusal
    File RefusedThenWritten.fss has 2 errors.
     Saw failure, but did not satisfy compile_err_matches
    Tests run: 1,  Failures: 1,  Errors: 0

**`FoldedConstantsOfTwoForms`** (`one_library_tests/`, since the prelude has no `QQ`), on the eight patches alone, then repaired:

    Expected failure: with the seven patches alone (the build in place), the link passes and the run fails at 'the negative constant, written second': RR64 =/= QQ
    FAIL: J4/0:RR64 =/= J2/0:QQ; the negative constant, written second
    Tests run: 2,  Failures: 1,  Errors: 0

An earlier form of the program failed at its third assertion, not its second: the checker takes a block's statements before the last from the last to the
first, so which of two calls gets the other's answer follows that order. I saw it with a print in a copy of `keptChoice`, and the declared variables of
the present form fix the order. On `main` both tests pass, through `old-fortress.sh ... junit`: `OK (1 test)` and `OK (2 tests)`. After these runs I took
the two assertions on the quotient out of the test (section 10), and nothing else.

**Green, on `81ed400f52`**, built once more after the repair (`ant compileAll`, BUILD SUCCESSFUL; `library-build.sh`, both libraries stand):

    junit.sh repaired ProjectFortress/compiler_tests XXXRefusedEachTime.test XXXCoercionTieEachTime.test XXXRefusedThenWritten.test    OK (3 tests)
    FORTRESS_LIBRARY=one junit.sh repaired ProjectFortress/one_library_tests FoldedConstantsOfTwoForms.test XXXFoldedRadixQuotientAtQQ.test    OK (3 tests)
    harness-one.sh ... ProjectFortress/tests/XXXFoldedRadixQuotientAtQQWalk.fss                                                       OK (1 test)
    junit.textui.TestRunner ...typechecker.KeptChoiceJUTest                                                                          OK (7 tests)
    junit.textui.TestRunner ...typechecker.DeclarationChoiceJUTest                                                                   OK (4 tests)

## 5. The check that was left, by reading

**The words of a refusal that is given again** (`KeptRefusal.at`, `KeptChoice.scala:89-103`). Of a reason's parts only the static arguments that the call
writes are the call's own: `makeNotApplicableError` alone reads them from the application (`ApplicationError.scala:112`). They are replaced. The
arrow and the arguments' types are in the question, so the first's words are the second's, a numeral's reading at `ZZ32` among them.
`UnmetConditionError` holds the static arguments that the declaration was instantiated at, which the question decides. `FnInferenceError` names an
expression by its place, and such a refusal is not kept (`KeptChoice.of`). A range that a numeral misses and a tie are worded at each call, from the
call's own arguments (`Functionals.typedByChoice`). It holds.

**The last change of patch 0007** (`CoercionOracle.byElement`, `noLessSpecific`). For two tuples of one size of trait types, or of self at one, the old formula
is: subtype, or exclusion with coercion and rejection. Each part is defined by the elements: subtype where each is (`TypeAnalyzer.scala:332-333`;
its other branch needs an element equal to `Bottom`, which no trait type is); exclusion where two elements exclude each other (`:608-609`); coercion
where the tuple is no subtype and each element is substitutable (`CoercionOracle.checkCoercionTuple`); rejection always, since no coercion is declared
into a tuple (`getCoercionsTo`). Together: each element substitutable, and each a subtype or two that exclude each other. That is what the patch
writes, and `moreSpecific`'s inequality is that not all elements are equivalent. It holds.

## 6. A check of my own: kept against worked out again

Two holes in the question made me look for a third. The switch `fortress.analyzer.answers.cache` gives a check that needs no second build. A
generated component holds many calls that differ in how their arguments are written, and often not in their types: numerals, both kinds of folded
constant, calls with inferred and with written static arguments, references, joins, tuples and values, each with and without an expected type, against
16 functions with overloads, generics, sizes and coercions, and the operators `+`, `=`, `<` and `/`. Each component is checked twice against the one
library, with the answers kept and with none. The two texts of refusals are compared, and then, for the calls that are not refused, the two checked trees,
without places. The tool is `evidence/kept-against-fresh/check.sh`.

`check.sh <tree> <folder> NAME FAMILIES SEED`, on the build of `81ed400f52`, and first, as a control, with the two
source files as patch 0008 left them:

| calls of | seed | refused, the two texts | not refused, the two checked trees |
|---|---|---|---|
| **the patches alone**, `f1,h1,a2,m2,t3` | 1 | **they differ**: refusals given to other calls, those of 3.1 and of 3.2 both | 202 calls, 0 differ |
| `f1,h1,a2,m2,t3` | 1, 2 | the same, 586 errors each | 208 calls each, 0 differ |
| `b2,c2` | 1, 2 | the same, 182 errors each | 658 calls each, 0 differ |
| `d2,e2,k2,o2,w2` | 2 | the same, 1,930 errors | 170 calls, 0 differ |

An earlier form of the same tool gave the same for the rest, on `81ed400f52`: `f1,f2,g1,h1,u1,v1,t3` in two orders, 449 errors and 404 calls each; `a2,d2`, `e2,k2` and `o2,w2`, 2,353
errors and 167 calls; and `+`, `=`, `<`, `/`, 809 errors and 871 calls. No text and no tree differs. So the control finds both holes, and I found no third. None of these calls makes an ill-formed
type, so none shows the skeptic's (section 1).

One difference is no answer's: an `Overloading` node that comes from a kept answer has the first reference's mark of parentheses in its info, as it has its
place (the probe's 8.8). No code reads either: `NodeUtil.isParenthesized` takes an expression or a type, and an `Overloading` is neither.

## 7. The three rungs together

- **C keeps, J starts anew, D keeps for one check; I found no answer of D that outlives what it rests on.** D's answers live in the component's trait table and end with its
  check. J sets the count of the fresh static parameters' names back at each check, and C's 0009 gives it back after a check in the midst of another. No type that D keeps
  holds a name of that count: the judgements that make such names answer yes or no (`TypeSchemaAnalyzer`), a reference's types are the declarations' own
  (`duplicateFreeIntersection`), and a receiver's instance takes its names from its own arguments (`STypesUtil.renameStaticParamsApart`). The names of opened sizes and types, which
  C's 0006 numbers in a component, are in no answer that made one, since `kept` keeps none that opened one. All of this is read, not run; the rehearsal has the runs.
- C records what a component's code asks of other components in the code generator (`GraphRepository`'s `asked`), after the check. So an answer that D
  gives again hides no question from C's store. Read in C's 0005.
- My repair touches `KeptChoice.scala` and the class `CheckerRules` of `Functionals.scala`. Neither J nor C changes those lines, so the gather's one conflict stays
  the one of `functionals-c-j-d.txt`. The skeptic's repair adds two lines there: the text for the gather is `evidence/functionals-c-j-d-mended.txt`.

## 8. Decisions

1. **Repair the two holes here.** The section asks that each verdict and message stay as they were, and the patches did not do that. The other way, to land
   the patches and record two rows, would put a silent wrong choice on `main`.
2. The repairs' forms: sections 3.1 and 3.2, each with the way not taken.
3. **`XXXRefusedThenWritten` is an `XXX` test of a right refusal**, as the patches' two are: the program has one call that must be refused.
4. The defect of `main` that I met is recorded and not repaired (section 10).
5. I did not time the change again. The probe's numbers stand, and the repair keeps fewer answers only where a call reaches the retry.

## 9. Points to report

- **An answer of the checker that changed**, twice, in the patches as they came, and does not in what lands: sections 3.1 and 3.2. Evidence: the red runs of section 4.

## 10. Defects, false sentences, facts

- Defects of the patches: the two of section 3 and the skeptic's (section 1), all repaired. None was on `main`, so no ledger row.
- **A defect of `main`, on both paths, not repaired:** a folded quotient with a radix point is refused at `QQ`. `q: QQ = 1.0/3.0` gives 'Right-hand side has type RR64,
  but declared type is QQ.', and under walk 'RHS expression type RR64 is not assignable to LHS type QQ', while `1.0/4.0`, which the fold writes as one numeral, converts to `1/4`.
  `literals.tex:340-345` settles it. Recorded as the row `NEW-D-1` with two gated expected failures, `one_library_tests/XXXFoldedRadixQuotientAtQQ` and
  `tests/XXXFoldedRadixQuotientAtQQWalk`. With `1.0/4.0` in its place the first is red, as it has to be. I did not repair it: this rung keeps every verdict.
- Sentences of the specification that the change makes false: none. No accepted program changes, and of the messages only a second one for a fault that is
  still reported inside its place (`SKEPTIC.md`, section 3).
- Ledger rows closed: none.
- For FACTS: `record.md`.
- Rules for the skills: `fortress.analyzer.answers.cache=false` turns off every answer that `TypeAnalyzer.kept` keeps, so a program checked with and without it shows what a
  key leaves out, with no instrumented build. The probe's audit of 5,848 answers over the tests missed both holes, since no test writes two such calls.
