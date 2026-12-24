# Rung F: the lines for the record

Each row line was checked with `ledger.py check --rows`: the only finding is that a placeholder is no number.

## FACTS

A new entry, in "The checker and the one library", after F-643:

- **`fortress api` writes the declarations that no other exported api of the component makes, and imports the types that they name from there.** The tool only parses: it reads the component, each other api that it exports and the apis that those comprise (`nodes_util/ApiMaker.java`, `readElsewhere`). It leaves out a type or a variable by its name, and a function by its static parameters and its parameter types, compared as the export check compares them (`ExportChecker.equalTypes`), also where the other api declares it as a variable of an arrow type. So a component that also exports `Executable` gets an api without `run`, and the compiler takes the two together. An exported api without a source is an error. Limits: the tool dies at a dimension, unit, property or test declaration (NEW-F-1) and at two forms in a header (NEW-F-2), and the parser refuses 79 of the 2,439 apis that it writes for the tree's 2,951 components, most of them at an operator's name (NEW-F-3) or at `var` on an object's value parameter (NEW-F-4). Without `-out` it prints the api and writes no file (R-1034). Test: `ApiMakerJUTest`. Detail: `compile-ladder/rung-owed-tests-and-api-tool/REPORT.md`, "1. The api tool".

What a later worker would get wrong without it: that an api written by the tool must be edited before the component compiles.

F-643 has a sentence that is no longer true: "A consequence: `fortress api -out P.fsi P.fss` writes `run` into the api of a component that also exports `Executable`, and the component is refused until `run` is taken out of `P.fsi` (R-1227)." It goes, or becomes: "`fortress api` leaves out what another exported api declares, so the api that it writes passes the check."

F-106 says "each with its own message (R-368)". It can take: "the generator's names the method and its class (`compiler_tests/XXXJavaImportOwnClassType.test`), the import's the package (`compiler_tests/XXXJavaImportBesideOtherPackage.test`)".

## Rows that close

| row | commit | test |
|---|---|---|
| 1227 | `cfa802dd4a` | `ApiMakerJUTest` |
| 1250 | `ada60c8638` | `ProjectFortress/compiler_tests/XXXJavaImportOwnClassType.test` |
| 1506 | `83b01009b3` | `ProjectFortress/one_library_tests/VarargsBesideGenericOneParameter.test` |

R-1506's commit is that of the test. Which commit mended the dispatch is not known.

`PLAN.md` names two of them: the line "`fortress api` writes what another exported api declares (R-1227)" goes, and N5's line and the code generator's no longer wait for R-1250.

## Rows that change, whole

R-368: a gated test holds the refusal, and the generator's message names the method.

| # | claim | status | class | spec citation | reproducer | found by | notes / workaround |
|---|---|---|---|---|---|---|---|
| 368 | the compiled path refuses a whole imported Java class if a public method has a parameter or result type that no Fortress type maps: the import where the type is of another Java package, as `java.lang.Class` or `java.util.List`, the native-wrapper generator where it is a class of the helper's package | NEGATIVE-VERIFIED | implementation gap (codegen) | silent | `ProjectFortress/compiler_tests/XXXJavaImportBesideOtherPackage.test` | climb batch 3 rung S, repair round | siblings: R-895, R-874, R-1250. `FortressMethodAdapter.visitMethod` skips a private method, not a package-private one. A public method over the helper class itself fails the wrapper, 'No Fortress type (yet) for foreign Java type descriptor ...', which names the method and its class (`toImplFFFF`; `compiler_tests/XXXJavaImportOwnClassType.test`); one over `Class<?>`, `java.util.List<?>` or `java.io.File` fails the import first, 'Attempt to import an API not in the repository: java.lang' (`java.util`, `java.io`). Whether such a method is skipped, or refused only where a program binds it, is not settled. Workaround: give each public helper a mappable signature. |

R-1505: compiled, every call of the probe is right, and a test holds it.

| # | claim | status | class | spec citation | reproducer | found by | notes / workaround |
|---|---|---|---|---|---|---|---|
| 1505 | under walk a generic declaration of one parameter of an unbounded type runs in place of a varargs declaration whose expansion is more specific: beside `f(xs: ZZ32...)`, `f(a)`, `f(a, a)` and `f()` for `a: ZZ32` run `f[\T\](x: T)` | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters" | explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeVarargsBesideGenericOne.fss | the dispatch edge-suite design | siblings: 1309, 1506. The expansions at one, two and no arguments, `(ZZ32)`, `(ZZ32, ZZ32)` and `()`, lie strictly inside the generic's declared domain, so the varargs declaration is the more specific at each. At d90e35fd11 walk prints `f[T](x: T)` at all five calls of the probe; `f(s)` and `f(a, s)` rightly run the generic. Compiled against the one library, every call is right: `one_library_tests/VarargsBesideGenericOneParameter.test`. |

## New rows

For the section "14. Contracts, tests and tools".

| # | claim | status | class | spec citation | reproducer | found by | notes / workaround |
|---|---|---|---|---|---|---|---|
| NEW-F-1 | `fortress api` dies at a component that declares a dimension, a unit, a property or a test at top level: 'IllegalArgumentException: Visitor ...ApiMaker does not support visiting values of type ...SpanInfo' | NEGATIVE-VERIFIED | implementation gap (tools) | `preliminaries/overview.tex`, "Automatic Generation of APIs" | none | climb batch 45 rung F | siblings: R-1227. `fortress api` on `component AmDim export AmDim dim Length end`, and on one with `unit meter`, `property p = FORALL (x: ZZ32) x = x` or `test t[x <- 0#3] = f()`, each at f764e8edb9 and on the base 4b11603bae; also on `tests/dimensionUnitDecl.fss`. `nodes_util/ApiMaker.java` visits each declaration and has a case for a trait, an object, a variable, a function and a type alias alone. The text: the api holds 'declarations for all definitions' of the component. Whether a test or a property counts as one, the text does not say. Workaround: take the declaration out for the command. |
| NEW-F-2 | `fortress api` dies at a component whose header holds a type alias in a where clause or a boolean literal in a contract: 'Visitor ...FortressAstToConcrete does not support visiting values of type ...WhereTypeAlias' (`...BooleanLiteralExpr`) | NEGATIVE-VERIFIED | implementation gap (tools) | `preliminaries/overview.tex`, "Automatic Generation of APIs" | none | climb batch 45 rung F | siblings: R-1227. `fortress api` on `same[\T\](x: U): U where { type U = T } = x`, and on `f(x: ZZ32): ZZ32 requires { true } = x`, each in a component of its own, at f764e8edb9; also on `compiler_tests/ExportTraitWhereClause.fss` and `compiler_tests/XXXOutcomeOutsideEnsures.fss`. The printer of trees, `tools/FortressAstToConcrete.java`, has no case for the two nodes, so `fortress unparse` of such a tree has none either, by reading. Workaround: write the api by hand. |
| NEW-F-3 | `fortress api` writes an operator in forms that the parser refuses: an enclosing or subscripting one with a stray `_`, `opr <\| x: RR64 _\|>: String` and `opr  i: ZZ32 _[_]: ZZ32`; a postfix one against the colon, `opr (x: ZZ32)!: ZZ32`; one of an import's except list without `opr` | NEGATIVE-VERIFIED | implementation gap (tools) | `preliminaries/overview.tex`, "Automatic Generation of APIs" | none | climb batch 45 rung F | siblings: R-1227. At f764e8edb9, `fortress api -out P.fsi P.fss`, then `fortress parse P.fsi`, 'Syntax Error': `tests/Brackets.fss`, `Library/CaseInsensitiveString.fss` (its `opr [i:ZZ32]`), `tests/PostfixAfterExponentiation.fss`, `compiler_tests/XXXImportExceptOperator.fss` (`except -`). The printer, `tools/FortressAstToConcrete.java:640-659`, prints an enclosing operator's halves with the mark `_` of its name. Workaround: correct the written api by hand. |
| NEW-F-4 | `fortress api` writes the `var` of an object's value parameter into the api, `object Ctr(var n: ZZ32)`, which the parser refuses there: 'var cannot modify an object parameter, n' | NEGATIVE-VERIFIED | implementation gap (tools) | `preliminaries/overview.tex`, "Automatic Generation of APIs" | none | climb batch 45 rung F | siblings: R-1227. At f764e8edb9, `fortress api -out AtomicFieldCompiled.fsi compiler_tests/AtomicFieldCompiled.fss`, then `fortress parse AtomicFieldCompiled.fsi`; of 2,439 apis that the tool writes for the components of the library, the test folders and the demos, 25 are refused so. `ApiMaker.forVarDecl` drops `var` from a field, as its comment says, and `forObjectDecl` copies the parameters as they stand. Workaround: take `var` out of the written api. |

## Revival change

**The change.** The Working Draft says of a generated api: "This API contains declarations for all definitions in $C$ that are not declared in other APIs exported by $C$, and that do not include the modifier `private`" (`Specification-1.0-frozen/preliminaries/overview.tex:449-452`). The team's tool, `nodes_util/ApiMaker.java`, read no exported api and wrote every definition, so the api of a component that also exports `Executable` declared `run`. The tool now writes what the Working Draft says (`ApiMakerJUTest`). Where a declaration that it writes names a type that another exported api declares, it also writes the import of that type, of which the Working Draft does not speak. The reason: one definition must not satisfy declarations of two exported apis (`Specification/basic/components/source-code.tex`, "Export Statements"), so the compiler refuses a component with an api that the team's tool wrote; and an api that names a type has to declare or import it.

**Provenance.** Climb batch 45, rung F, R-1227; commit `cfa802dd4a`. The export check refuses such a component since `136a67f64` (R-1605).
