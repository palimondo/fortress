# Lines for the record, rung D of climb batch 44

## FACTS

New entries, for the section "The checker and the one library".

1. **The compiled checker answers a call's question once in its scope: which declaration the call runs.** `DeclarationChoice` (`scala_src/typechecker/DeclarationChoice.scala`) makes the
   choice: it takes a `CallQuestion`, asks the checker through `CallRules`, returns a `Choice` as a value and signals nothing. `Functionals.typedByChoice` turns the value into the checked call or the
   message. `KeptChoice.scala` holds the key, `QuestionShape`: each declaration's arrow, name and place in their order, each argument's type and kind, the expected type and the operator. The answer names the
   declarations by their positions. `TypeAnalyzer.kept` keeps it by F-235's rule, with F-586's judgements, a reference's types, a coercion's function, a type's coercions and their targets, and a receiver's
   static arguments: an answer that read the scope stays in it, one that opened a size is not kept, and all end with the check of the component. Not kept: a call with an unchecked function expression, a tuple, an
   `if` or an array literal, a tie among coercions, a choice that came to an argument to check again, and any answer that holds an ill-formed type (`TypeAnalyzer.wellFormed`), since `TypeWellFormedChecker` tells the
   calls that made one apart by the type's node (F-237), and a kept answer gives its nodes to every call. The choice that a later worker would get wrong: to let the choice read something more of an
   argument, or of the call, without a place for it in `QuestionShape`. Two such reads were missing in the first form, whether a folded constant is `n / d` or `-(0.5)` and whether an argument writes its static
   arguments; a comparison over 2,796 test programs did not show it, since none writes two such calls. A check without a second build: compile a program with `-Dfortress.analyzer.answers.cache=true` and
   with `false`, and compare. Gated by `KeptChoiceJUTest`, `DeclarationChoiceJUTest`, `one_library_tests/FoldedConstantsOfTwoForms`, and in `compiler_tests/` `XXXRefusedThenWritten`, `XXXRefusedEachTime`,
   `XXXCoercionTieEachTime` and `XXXIllFormedAtEachAlikeCall`, whose refusals are right. Detail: `compile-ladder/rung-checker-choice-of-declaration/REPORT.md`, sections 3 and 6, and its `SKEPTIC.md`, sections 2 and 3; `perf-probes/rational-compile/REPORT.md`, 8.3 and 8.4.
2. **`tests/RationalTest`'s check takes 0.9 s of CPU in a warm JVM and 3 to 4 s in a new one.** Before the kept choice it took 18 s and 25 to 31 s. About 2.5 s of a new JVM's time are its warm-up, 0.9 s the program's own, of which
   three quarters are the 222 questions that differ, most by a numeral. The whole compile takes 3.8 s among 1,540 others in one JVM, for 28.5. The library with 82 more `=`: 24.5 to 3.3 s. No test checks a time. The numbers are the
   probe's, on `ee490fb89e` with the seven patches, before the repair of the two missing reads. What is left: the inference of a numeral's four numbers, which are written in its type (at most 0.2 s here), and for a name with
   many declarations `STypesUtil.reachedOverloadings`. Detail: `perf-probes/rational-compile/REPORT.md`, 8.2, 8.5 and 8.6.
3. **A walk over the checked tree that looks for declarations or expressions extends `ExpressionWalker`** (`scala_src/useful/ExpressionWalker.scala`), which passes over types and references. A checked reference holds every
   declaration of its name with its type, so a `Walker` that descends into references walks each declaration of `=` at each `=`: 12.5 of the 14.0 million nodes that the check of `RationalTest` walked before. A type or a reference
   holds no declaration and no expression but a size's numeral (`ProjectFortress/astgen/Fortress.ast`). Detail: `perf-probes/rational-compile/REPORT.md`, 8.2, step 6.

For F-237: its gate for "a second call with the same printed static argument gets its own error" is now `compiler_tests/XXXIllFormedAtEachAlikeCall`, whose calls infer the size. The calls of `XXXStaticArgBoundAtEachCall`
write their static argument, and an earlier check refuses each ('Ill-formed call of vec'). A limit to add: of two nested expressions that share an ill-formed type, whether the outer is reported too depends on which types the
enclosing declaration's check normalised before (`TypeAnalyzer.pNorm` keeps an equal type's first place), so an earlier statement, or an answer that the checker keeps, can take the outer error away; the inner stays.

A sentence for F-586, which stays right: `answered` is now the case of `TypeAnalyzer.kept` for a judgement on two types, and the shared answers are in `TraitTable.sharedAnswer`, by any question.

## Ledger rows

New, for the section that holds R-1374 and R-1452:

| NEW-D-1 | on both paths a quotient with a radix point that the numeral fold writes is refused at `QQ`: `q: QQ = 1.0/3.0`, and `g(1.0/3.0)` for `g(x: QQ)`, where `1.0/4.0`, which the fold writes as one numeral, converts to `1/4` | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/expressions/literals.tex`, "Literals" | `ProjectFortress/one_library_tests/XXXFoldedRadixQuotientAtQQ.test` | climb batch 44 rung D | siblings: R-1374, R-1452, R-1456. Walk's half: `ProjectFortress/tests/XXXFoldedRadixQuotientAtQQWalk.fss`, 'RHS expression type RR64 is not assignable to LHS type QQ'. The fold writes `1.0 / 3` (`compiler/desugarer/IntegerLiteralFoldingVisitor.java`, `written`), of type `RR64`, and the checker places a folded quotient anew at a float type alone (`scala_src/typechecker/STypeChecker.scala`, `foldedQuotientAt`). So beside a `QQ`, `pick(q, 1.0/3.0)` runs `pick(a: QQ, b: RR64)`, not `pick(a: QQ, b: QQ)`. Compiled against the one library. Workaround: write `1/3`. |

`ledger.py check --rows` finds its number alone to be none yet.

Closed: none.

## Revival change

Revival change: none. Every program is accepted or refused as before, with the same messages, but for a second one for a fault that is still reported inside its place, and the same class files. The change is how often the checker asks a question.
