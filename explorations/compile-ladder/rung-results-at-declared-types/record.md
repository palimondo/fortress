# For the record: rung U, results at their declared types

## FACTS

F-640, its whole new line, in place of the old one:

- F-640 **What stores a compiled function or tuple, or hands one on as a result, casts it to the arrow or tuple type of its place, and a cell's read relies on it.** A closure and a boxed tuple implement the interface of their own type alone. Cast are: an argument and a declaration's first value (`CodeGen.conditionallyCastParameter`); an assignment to a variable of an arrow type (`forAssignment`); an element that a tuple binding hands to a local or a field, or that a call whose one argument is a tuple's value hands to a parameter (`castTupleElement`); the value of a body, of an arm of an `if` or a `try`, and of a `label` (`castResult`); and the result of an overloaded declaration, at the type of the declaration that the checker chose (`OverloadSet.castArmResultToRange`). A read of a cell then checks the class (`VarCodeGen.castCellValue`, the one cast of every kind of cell). `CodeGen.needsCastTo` decides the last three kinds by the JVM's names of the two types, since a cast of a tuple makes a new tuple, and a type that names `self` and one that names its trait have one class. The choices a later worker would get wrong: code that writes a cell in a new way must cast a function first, or the read raises `ClassCastException`; and a `typecase`'s clauses are not cast one by one, only the whole where its type, the raw union of its clauses', differs from the place's (NEW-U-1), so whoever gives a `typecase` the join of its clauses' types adds `castResult` in `CodeGen.forTypecase`. Tests: `compiler_tests/ArrowVariableAssignedSubtype`, `ResultAtSubtypeArrowReturned`, `OverloadedResultAtSubtype`, `TupleBranchesWiderElement`. Detail: `compile-ladder/rung-compiled-dying-programs/REPORT.md`, "4. Step 5: a function assigned to a variable", and `compile-ladder/rung-results-at-declared-types/REPORT.md`, "What was wrong, and what changed".

A new entry, in "Landed semantics":

- F-NEW **The coercion of a value of a union type is a `typecase` with a plain name in each clause and the last constituent as its `else`.** The checker converts the union of a `typecase`'s, a `label`'s or a `try`'s results as one (`CoercionOracle.checkCoercionUnion`), only where its types exclude each other, and `CoercionDesugarer.desugarUnionCoercion` writes it: `u = e; typecase u of x: A => ...; else => x: C = (u asif C); ... end`. The `asif` is what casts the value to `C`: a declaration of a local does not cast a value whose static type is a union. The choice a later worker would get wrong: a clause written as a pattern of one name, `(x: T)`, which the code generator reads as a tuple of one element, and a `typecase` without an `else` made after the check, where nothing adds one and the code leaves two values on the stack. Limit: a numeral that the checker leaves at its own type is a constituent that has no class at run time (R-1714). Test: `compiler_tests/TypecaseClauseCoercedCompiled`. Detail: `compile-ladder/rung-results-at-declared-types/REPORT.md`, "What was wrong, and what changed".

Three entries name a gap that is closed; the sentence to change in each:

- F-37: "A clause whose value is the size itself runs at a declared `ZZ32` and stops the code generator at a declared `ZZ64` (R-1711), both observed in a run." becomes "A clause whose value is the size itself runs at a declared `ZZ32` and at a declared `ZZ64`, both observed in a run."
- F-473: "returned at a declared arrow type, it dies where its result is called (R-1422)." becomes "returned at a declared arrow type, it runs (`compiler_tests/OverloadedFnValueReturned`)."
- F-380: "`(Disc, 1)` beside `(s, 2)` for an `s` of a trait that `Disc` extends (R-1715)" names NEW-U-2 in place of R-1715.

## Ledger rows

To close, each by the commit of its step:

- R-1719: `e17ff3ab68`, `ProjectFortress/compiler_tests/ResultAtSubtypeArrowReturned.test`.
- R-1422: `e17ff3ab68`, `ProjectFortress/compiler_tests/OverloadedFnValueReturned.test`.
- R-1715: `e17ff3ab68`, `ProjectFortress/compiler_tests/TupleBranchesWiderElement.test`.
- R-1711: `d92d2d4f6f`, `ProjectFortress/compiler_tests/TypecaseClauseCoercedCompiled.test`.
- R-1542: `919bf70621`, `ProjectFortress/compiler_tests/ThrowTraitValue.test`.

Two new rows, for section 12, "The compiled path: constructs, crashes and the switch-over". The second is the part of R-1715's row that stays open, its notes' "With numerals":

| NEW-U-1 | compiled, the pairs of a `typecase`'s clauses, one element type below the other's, cannot be taken apart: `(a, n) = typecase x of t: String => (Disc, k); else => (s, k) end` is refused; walk runs it, and an `if`, a `label` and a `try` of the two pairs run compiled | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/expressions/typecase.tex`, "Typecase Expressions" | `ProjectFortress/compiler_tests/XXXTypecaseTupleClauseTakenApart.test` | climb batch 45 rung U | siblings: R-1715, R-1713, R-1479. For `s: Shape`, `object Disc extends Shape`: 'Right-hand side has type OR(...), but left-hand side is a tuple of 2 variables'. The checker gives a `typecase` the raw union of its clauses' types (`scala_src/typechecker/impls/Misc.scala:752`), where an `if` gets their join, `(Shape, ZZ32)`. With declared types, `(a: Shape, n: ZZ32) = typecase ...`, the code generator stops, 'UnionType cannot be cast to class ... TupleType'. Once the type is the join, `CodeGen.forTypecase` has to cast each clause to it (`castResult`), as `forIf` does. Workaround: `p: (Shape, ZZ32) = typecase ...` first, then `(a, n) = p`. |
| NEW-U-2 | the compiled checker refuses to bind names to an `if` of a pair of an object and a numeral beside a pair of its trait and a numeral: `(a, n) = if k = 1 then (Disc, 1) else (s, 2) end` for `s: Shape`, `object Disc extends Shape`; walk runs it, and with `k` in the numerals' place it runs compiled | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/expressions/if.tex`, "If Expressions" | `ProjectFortress/compiler_tests/XXXTupleBranchesWiderBesideNumeral.test` | climb batch 44b rung A | siblings: R-1715, R-1701, R-1713. 'Right-hand side has type OR((Shape, NaturalNumeral[\1,10,2\]),(Disc, NaturalNumeral[\1,10,1\])), but left-hand side is a tuple of 2 variables.' With the numerals at their default, the union of the two blocks' types is `(Shape, ZZ32)`. `Functionals.tupleJoin` gives the numerals of such tuples their defaults only where the tuples then have one type (`scala_src/typechecker/impls/Functionals.scala`), and here one lies below the other. Workaround: declared types, `(a: Shape, n: ZZ32) = if …`, or `s1: Shape = Disc` first. |

R-1713, its whole new line, since its workaround named R-1711:

| 1713 | the compiled checker refuses to bind names without types to an expression whose results are tuples of unlike types that are no numerals alone: `(a, b) = if c then (n, k) else (k, n) end` for `n: ZZ64`, `k: ZZ32`, and `(n, 7)` beside `(7, n)`; walk runs both | CONTESTED | implementation gap (checker) | silent | `explorations/compile-ladder/rung-checker-accepts-what-dies/programs/TypedTuplesUnlike.fss` | climb batch 44b rung A | siblings: R-1701, R-1317. 'Right-hand side has type OR((ZZ32, ZZ64),(ZZ64, ZZ32)), but left-hand side is a tuple of 2 variables.' Unsettled: the type of an `if` is the union of its blocks' types (`basic/expressions/if.tex`), a union of two tuple types is no tuple type, and no sentence says how names bind to it: each at the union of its position's types, or at the narrowest type that they convert into, as the branches of `if c then n else 7 end` meet at `ZZ64`. `(n, 7)` is `programs/NineBesideN.fss` beside it. Workaround: declared types, `(a, b): (ZZ64, ZZ64) = if …` (`compiler_tests/TypecaseClauseCoercedCompiled.test`). |

## Revival change

Revival change: none. Each program ran under walk as the team's texts say, and now runs so compiled. No rule of the
language and no library text changed.
