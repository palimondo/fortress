<!-- Report of the probe members, its methods rung, 31 December 2026: what the branch brings and how a rung takes it, how each test fails before it, what was run and compared, what the curator has to decide on R-773, and what is left open. Beside it: DESIGN.md, the design; record.md, what the record takes over; plan-versus-table.sh, the check of the class plan; way-a.patch, the trial for R-773. trial-members.patch is the design's trial, and the code replaces it. By an Opus worker. -->

# Members: which methods a type has

The branch is `probe/members`, from `d1bbbfa4ca`. This is its first rung, the methods. The second, the object expressions, is not on it yet.

## What the branch brings

**The compiled checker has one answer to which methods a type has.** `Members` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Members.scala`) gives each declaration with the type that declares it, its component or api, the static arguments, what replaced it, and the condition under which the type has it. It answers for a trait, an object, an object expression, an instance, a type variable, an intersection, a union and `self`.

**The checks, the calls and the code generator read it:**

| who | what it asks |
|---|---|
| `OverloadingChecker`: overloads, return types, `override`, the names of operator methods | `readings`, `named`, `all` |
| `AbstractMethodChecker` | the same, so an abstract method that is there only under a condition is checked too |
| a dotted call, a field access, an assignment (`Common`, `Misc`) | `Members.dotted` |
| a call of a functional method (`DeclarationChoice.isThere`) | `Members.has`, for the argument at `self` |
| the methods that a body can name (`Decls`, `Thunker`, `Misc`) | `inherited` |
| `ClassPlan`, for the class of a trait or an object | `all`, `inside`, `conditionsTo`, `parameters` |
| `CodeGen`, for the owner of a call and the finder of a generic method | `typesOf`, `running`, `providedOf` |

**Three places still list methods themselves:**

- Name binding (`scala_src/disambiguator/ExprDisambiguator.scala`: `exprInheritedMethods`, `exprProvidedMembers`, `keepsOut`). It runs before types are known, and so it cannot tell which declaration replaces which: for that, parameter types are compared. It lists too many. The checker now leaves out, of a name used in a body, the declarations that the type does not have (`impls/Functionals.scala`).
- `ClassPlan.providedFor` orders by receiver, among declarations that the type provides with equal parameters. That is an order, not membership. `dispatch` takes it over with `takesMore` and `moreSpecific`.
- `checkObjectExpression` in `AbstractMethodChecker` reads the table, but still reports nothing, as the team left it (R-1303). That is the second rung's.

**15 rows end,** and R-1513 on the compiled path: `record.md` has them with their tests. The choice of a call by the modifier `override`, `DeclarationChoice.decideByOverride`, is gone: a declaration that the receiver has replaced is no candidate. The code has COUNTPLUS lines more and COUNTMINUS fewer.

## How a rung takes it

Four commits, or the branch up to the last of them:

| commit | what |
|---|---|
| `42eda84a47`, `2a` | the tests |
| `acb173e41b` | the code, with the deletions |
| `3` | R-1825: its test, and one argument in `TypeAnalyzer.pExcInner` |

HOWTO-REST

## How each test fails before it

On `d1bbbfa4ca`, one library where the folder says so:

| test | what the base says |
|---|---|
| `UnionReceiverMember` | `java.lang.Error`, 'You should be able to call methods on this type, OR(Pt,Box) but this is not yet implemented.' |
| `TypecaseBinderParameterBound` | 3 errors, 'No such method AND(Marked,X).name.' |
| `MethodThroughTypeVariableBound` | 5 errors, 'No such method F.n.', 'F has no getter called g' |
| `ComprisesSelfGetterCompiled` | 5 errors, '(Q & {R}) has no getter called d' |
| `CondExtendDottedMemberCall` | 3 errors, 'Ambiguous method invocation Lst[\Num\].lt' |
| `OverrideBesideOwnNarrower` | 5 errors, 3 'Ambiguous method invocation', 2 'Ambiguous coercion in method invocation' |
| `OverrideOfImportedTrait` | 2 errors, 'Ambiguous method invocation Quill.draw' |
| `one_library_tests/OneLibraryFillNumeral` | 2 errors, 'Ambiguous coercion' |
| `OperatorParameterMethods` | 4 errors, 3 'Invalid overloading of ODOT', 1 'The inherited abstract method ODOT … has no concrete implementation in the object GivenOf' |
| `OprParamTwoObjectsOneInstance` | the code generator stops, 'Two arms of a dispatch method that their order cannot tell apart' |
| `OprParamThroughSubtrait` | the class does not load, `ClassFormatError: Duplicate method name "OCIRC?"` |
| `ConditionBetweenOneArgument` | `StackOverflowError` in the checker |
| `XXXMemberNotProvided` | no refusal of `O.x`; it stops at its union with R-367's `java.lang.Error` |
| `XXXOperatorParameterMethodMeet` | the checker accepts it, and the code generator stops |
| `XXXOverrideReturnTypeTieNoValueCall` | a second error, 'Ambiguous call to function println', beside the right one |
| `XXXReabstractedMethodNotImplemented` | prints 'This domain: ZZ32' and four more lines |

Two parts do not fail before: `OverrideGenericMethodCompiled`'s new generic object, and the call `named` in `OverrideBesideOwnNarrower`. The second guards the body's scope: a first form of the rung refused both libraries there.

Walk runs all of the first twelve but `OverrideGenericMethodCompiled` (its new row) and the operator tests (R-1519). Of the four refusals it gives two the same, and runs `XXXMemberNotProvided` (R-1513). WALKREFUSALS
