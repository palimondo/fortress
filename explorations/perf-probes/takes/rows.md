<!-- The 32 rows of the probe takes, each by its program: under walk, compiled at the base d1bbbfa4ca, and compiled with trial.patch, all on the one library, 31 December 2026; then the rung that ends it, or what it still lacks. Four rows more, found on the way, stand below. DESIGN.md beside it says what is built. -->

# The rows, as measured

This is the state before the first rung. What became of each row is in `record.md`, and in `REPORT.md` for those that stay. R-1048 left the second rung again: its programs run right in a plain call, as this table says, but not within a generic function.

Rungs: 1 gather, 2 number of values, 3 condition, 4 `where` variables in class names. "Right" means that the program does what the row asks. A dash means that the trial does not touch the row, so its program was not looked at again. Programs without a folder are the ones that the row names; `programs/` holds those that had none.

## The number of values

| row | program | walk | compiled, base | compiled, trial | ends in, or lacks |
|---|---|---|---|---|---|
| R-691 | `TakesTooMany` | refuses | runs, drops the fourth value | refuses, right | 2 |
| R-805 | `programs/RIndexTuple` | 7 7 7 | refuses | 7 7 7, right | 2 |
| R-1048 | `XXXOverloadReturnTupleDomain` | PASS | refuses | PASS, right | the last commit, with R-1310 and R-1827 |
| R-1315 | `XXXGenericBoundObjectTupleCompiled` | refuses | runs | refuses, right | 2 |
| R-1331 | `NpSideListTC`; the pair: `programs/RCheckedMapPair` | runs both | refuses both | the first runs, right; the pair passes the checker | 2; the pair also needs `evalVarargs`, which always splits a tuple |
| R-1510 | `DeNumeralVarargs` | varargs body (the row says otherwise: R-1509's fix came after it) | the wrong body | the checker chooses right, then `NoSuchMethodError` | 2, with R-1507 |
| R-1544 | `GenericDottedTupleInstanceReturnRule` | runs | runs | refuses, right; and refuses five gated programs | DESIGN.md, "Settled since" |
| R-1553 | `DottedVarargsTwoArgumentCall` | `U.var` twice | ambiguous | `U.var` twice, right | 2 |
| R-1581 | `CoercedVarargsExpansionMoreSpecific`, `TakesPairOrMany` | varargs body | ambiguous | the checker chooses right, then `NoSuchMethodError` | 2, with R-1507 |
| R-1776 | `XXXAbstractFunctionalTwoByPair` | refuses | `AbstractMethodError` | refuses, right | 2 |
| R-1849 | `VarargsAtBranchesWithNumerals` | 2 2 | refuses | the checker accepts, then "Can't convert a value of one of several numerals' own types yet" | the value that a written number becomes, item 711 |

## The condition, and the variables of a `where` clause

| row | program | walk | compiled, base | compiled, trial | ends in, or lacks |
|---|---|---|---|---|---|
| R-1752 | `TakesFalseCondition`; the valid half: `XXXCoercionWhereBoundCondition` | refuses both, the valid one too | converts; ambiguous | refuses; PASS, both right | 3; walk's own half |
| R-1825 | `XXXConditionBetweenOneArgument` | PASS | `StackOverflowError` | PASS, right | 3 |
| R-1753 | `XXXCoercionWhereVariableCondition` | refuses | refuses | the checker accepts, then `NoClassDefFoundError` | 3 with 4; walk's own half |
| R-1756 | `TakesWhereVariable`, `XXXWhereVariableInParameterType` | "Missing type n" | refuses | the checker accepts, then dies: the class name holds the variable `n` | 3 with 4; walk's own half |
| R-1716 | `XXXCondExtendCoercionCompiled` | PASS | "No such method T.area" | - | 3: the conditions of `extends … where` go into the coercion's condition, so that it is also refused where they fail |
| R-1732 | `programs/RAliasMethod` | not a run | accepts, no error | - | 3: `TypeAliasExpander` keeps the alias |
| R-1755 | `TakesSizeOfBound`, `XXXSizeFixedThroughBound` | 1; PASS | refuses | refuses | 3, to be tried: inference has to look into the bound of a parameter that an argument fixes |
| R-1852 | `SelfAtSizeListedMethod` | 4 | refuses | refuses | 3, to be tried: `self` is not opened to its size there |
| R-831 | `programs/RCoerceComprisesVar` | "X is undefined." | the same | - | 3, to be tried: the lifted coercion's result is the plain trait type |
| R-1370 | `XXXOneLibraryOpenedSizeAsOperand` | PASS | refuses | refuses | 3, to be tried: the operand is checked again with the size already opened |
| R-682 | `XXXNatOpenOverloadChecker` | "sized" | duplicate declarations | the same | stays: contested, the curator's (queue item 30) |
| R-756 | `programs/RItemOutside` | "Missing type E" | "E is not in the kind env" | - | stays: contested, and the specification is silent |
| R-751 | `programs/RArrowOpened` | refuses | dies, `NumberFormatException` | - | stays: opening inside an arrow type is the subtype relation's question |
| R-1238 | `programs/RTypeWhereVar` | "E is undefined." | the same | - | stays: P-151 leaves the form unbuilt |

## A static argument missing in compiled code

| row | program | walk | compiled, base | compiled, trial | ends in, or lacks |
|---|---|---|---|---|---|
| R-867 | `XXXWhereVariableCallCompiled` | "Missing type n" | `NoClassDefFoundError` | the same | 4; walk's own half |
| R-1742 | `XXXWhereVariableBoundGenericMethod` | "O must subtype X[\n\]" | the code generator refuses | the same | stays: the run time holds no value for the type's own `where` variable |
| R-1743 | `XXXWhereVariableStaticArgument` | the same as R-1742 | as filed | `NumberFormatException` | stays, as R-1742 |
| R-1369 | `XXXOneLibraryRunOpenedSizeResult` | PASS | `ClassCastException` | - | stays: the size is opened at run time, and the code keeps the checker's name for it |
| R-1430 | `AnyListElementTypeWalk` | runs | `IncompatibleClassChangeError` | - | stays, as R-1369, with a type |
| R-1689 | `ReceiverOpened` | PASS | `ClassCastException` | the same | stays, as R-1369, with a type |
| R-1851 | `SelfAtSizeInferred` | 3 | `ExceptionInInitializerError` | the same | stays, as R-1369, at `self` |

R-1743's compiled run at the base was lost to a build of mine that ran beside it, so its cell gives the row's own claim. The reasons in this table are read from the rows and the messages, not traced.

## Rows outside the 32 that the same places answer

- **R-1723**, `XXXVarargsExpansionTakesPair`: `f("a", "b")` at `f(x: Any, ys: ZZ32...)`. Its expansion to one argument takes the pair. The checker accepts it in the trial. It needs `evalVarargs` as R-1331's pair does. Walk's half is its own.
- **R-1724**, `OwnMethodHidesVarargs`: the checker's half is place 10, rung 2. The code generator's refusal is `dispatch`'s.
- **R-1713** and **R-1841**, names bound to a union of pairs: place 2 gets the number of values from `valuesOf`, and which type each name takes stays open with R-1713, which is contested.
- **R-1507**, the code generator's: `programs/TPlainVarargs64` meets it with no conversion at all, `take(m, m)` for `m: ZZ64` (run with the trial, which leaves the code generator as it is).

`programs/RTupleAtAnys`: at `xs: Any...` and at `[\E\](xs: E...)` a pair counts as two values, on both paths. `programs/RPairToVarargs`: a plain function `cnt(xs: (String, ZZ32)...)` at one pair dies under walk ("Closure/Constructor for init param 2"), although walk runs `{k |-> v}`.
