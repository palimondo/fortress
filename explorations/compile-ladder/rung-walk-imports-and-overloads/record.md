# Rung L of climb batch 45: the lines for the project's record

## FACTS

A new entry, for the section "Landed semantics":

- **Walk reads a name that name binding qualified by its api as that api's, and functions of one name from several imports as one overloaded name.** `DesugarerVisitor.declaredBinding` looks an extends clause's qualified name up in its own api, or in the component where the component exports that api; `newName` reads a qualified variable or function reference as top-level; `injectAtTopLevel` keeps a name that a second import offers too, and drops it only where the two are different traits. So a program's own type or operator of a library's name runs, imported by name, on demand or by an alias, and an object calls by its name alone a method inherited from a trait of an api that its component does not import. The choice a later worker would get wrong: a table of imported names keyed by the bare name. Limits: name binding, which both paths share, still binds no alias of a variable or an operator (R-1181), refuses an aliased type beside another import of its own name (NEW-L-3), and refuses a type imported by name beside one imported on demand (NEW-L-4). Kind: tests that fail if it stops holding. Tests: `tests/ImportedOperatorNamedAsLibrarysWalk`, `ImportedTypeNamedAsLibrarysWalk`, `ImportExceptLibrarysWalk`, `ImportAliasTypeWalk`, `ImportAliasFunctionWalk`, `OnDemandOperatorMethodBesideFunctionWalk`, `InheritedMethodUnimportedApiWalk`. Detail: `compile-ladder/rung-walk-imports-and-overloads/REPORT.md`, "Imports (R-1692, R-1731, R-1665)".

A new entry, for the same section:

- **Under walk a tight juxtaposition that begins with a field reads the field's value: a function is applied, any other value is juxtaposed.** It holds for a field of an object's body and for a value parameter, whatever type is written, in the object's methods and in an object expression inside them. The desugarer's set `arrows` holds every field, so none is read as a method. A dotted call `h.f(3)` of a field stays a method call and is refused (R-91). Test: `tests/BodyFieldOfArrowTypeAppliedWalk`, `tests/ObjectExpressionFieldAppliedWalk`. Detail: the same report, "A function that a field holds (R-1721)".

Changes to entries:

- F-564, "Walk's choice at a call reads a varargs declaration at its expansion, one tuple parameter as its elements": the last holds for a function and for a dotted method. A functional method's parameters beside `self` are read as declared, and the arguments beside `self` stand as the call passes them (`MethodClosure.getNormalizedDomain`, `fixupArgCount`), so `m(self, p: (ZZ32, ZZ32))` and `m(self, a: ZZ32, b: ZZ32)` are two declarations; walk refuses an object that defines the one, inherited and abstract, by the other. Tests: `tests/FunctionalPairBesideTwoParamsWalk`, `tests/AbstractFunctionalTwoByPairWalk`. Limit: the compiled checker accepts such an object (NEW-L-2).
- F-642, "On the compiled path, the api of a type decides whether a run-time class carries it": its limit "walk reads a type that a program imports from its own api as the library's of its name, though the import leaves that out (R-1731)" goes. It is mended, `tests/ImportedTypeNamedAsLibrarysWalk`.
- F-429, "An import adds an api's declarations of a name": "An import alias binds nothing on either path (R-1181)" is true of a variable and an operator only. An alias of a type or an object binds on both paths, and one of a function under walk (compiled it dies, NEW-L-1).

## Ledger rows

To close, each with its test, once the commits are in `HEAD`:

- R-1692, by 5d40cb627f, test `ImportedOperatorNamedAsLibrarysWalk`.
- R-1731, by 5d40cb627f, test `ImportedTypeNamedAsLibrarysWalk`.
- R-1665, by 5d40cb627f, test `OnDemandOperatorMethodBesideFunctionWalk`.
- R-1721, by 86aabd20c1, test `BodyFieldOfArrowTypeAppliedWalk`.
- R-1728, by 7aab556948, test `FunctionalPairBesideTwoParamsWalk`.
- R-1738, by 1531191115, test `GenericNullaryBesideOneAtVoid`.

Row 1181 as its whole new line (its claim said that an alias binds nothing):

| 1181 | an import alias of a variable or an operator binds nothing on both paths: after `import SkVarApi.{counter => ctr}` a use of `ctr` is refused, 'Variable ctr is not defined.', and `import A.{ opr + => BOXPLUS }` leaves `BOXPLUS` the library's alone; an alias of a type or an object binds | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/components/source-code.tex`, "Import Statements" | `ProjectFortress/tests/XXXImportAliasOperatorWalk.fss` | ours; climb batch 45 rung L | siblings: R-13, NEW-L-1, NEW-L-3. The variable: `explorations/compile-ladder/rung-export-var/probes/skeptic/SkAlias.fss`, in the parent of `ab067d9b6`. The operator: walk 'Failed to find any matching overload', compiled 'Could not check call to operator'. Name binding keeps the aliases of the functions and the types that an import names (`ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TopLevelEnv.java`, `addAliasesFrom`), and none of a variable (`aliasIds`); why an operator's is not found there was not looked at. An aliased function: walk runs it (`tests/ImportAliasFunctionWalk.fss`). |

New rows, for the section "3. Traits, objects and components"; `ledger.py check --rows` finds nothing in them but the missing numbers:

| NEW-L-1 | compiled, a call of a function, or of an object with parameters, by the alias that an import statement gives it dies at run time: after `import A.{ P1, pick => choose }`, `choose(P1)` compiles and stops, `NoSuchMethodError: A.choose`; walk runs it | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/components/source-code.tex`, "Import Statements" | `ProjectFortress/compiler_tests/XXXImportAliasFunction.test` | climb batch 45 rung L | siblings: R-13, R-1181. On both libraries; an object with parameters, `Bar => Car`, dies so at its construction, `Car(4)`. The code calls the api's class by the alias, which that class does not declare. An alias of a type and of an object without parameters runs compiled (`tests/ImportAliasTypeWalk.fss`). Workaround: import the function by its own name. |
| NEW-L-2 | the compiled checker accepts an object that leaves undefined an inherited abstract functional method of two parameters beside `self`, where the object declares one that takes a pair: `m(self, p: (ZZ32, ZZ32))` below `m(self, a: ZZ32, b: ZZ32)`; the call `m(O, 3, 3)` dies, `AbstractMethodError` | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/overloading.tex`, "Applicability to Named Functional Calls" | `ProjectFortress/compiler_tests/XXXAbstractFunctionalTwoByPair.test` | climb batch 45 rung L | siblings: R-1641, R-1693. On both libraries. The parameter type of a functional method holds `self` in its place, so the two have two and three elements. `AbstractMethodChecker` compares the domains without `self` (`domainApart`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/AbstractMethodChecker.scala`), where both are the pair; for a dotted method that is right. So too the other way round, a trait's `m(self, x: E)` at a pair type defined by `m(self, a: ZZ32, b: ZZ32)`. Walk refuses the object at load (`tests/AbstractFunctionalTwoByPairWalk.fss`). |
| NEW-L-3 | both paths refuse a type by the alias that an import gives it where another import offers the type's own name, the library's among them: `import OwnBooleanApi.{ Boolean => Truth }`, then `extends Truth`: 'Type name may refer to: OwnBooleanApi.Boolean, FortressBuiltin.Boolean' | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/components/source-code.tex`, "Import Statements" | `ProjectFortress/tests/XXXImportAliasBesideLibrarysTypeWalk.fss` | climb batch 45 rung L | siblings: R-1181, R-1659. The text: the alias must be used instead of the name declared, so `Truth` names the one type. Name binding puts the declared name in the alias's place and then looks it up in every import (`ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TopLevelEnv.java`, `explicitTypeConsNames`), read, not tried. The library's own `Boolean` is refused in such a component too. Workaround: leave the other out, `import FortressBuiltin.{...} except { Boolean }` (`tests/ImportAliasTypeWalk.fss`). |
| NEW-L-4 | both paths refuse a type that an import statement names where another api, imported on demand, declares a type of that name: `import A.{ Maybe }` beside `import B.{...}`: 'Type name may refer to: A.Maybe, B.Maybe' | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/components/source-code.tex`, "Import Statements" | `ProjectFortress/tests/XXXImportedTypeByNameHidesOnDemandWalk.fss` | climb batch 45 rung L | siblings: R-813, the same of a function on the compiled path alone; R-1659, of a component's own type. The text imports a name on demand only where the component does not import it explicitly, so the name is `A`'s alone. Name binding joins the types of all imports (`ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TopLevelEnv.java`, `initializeOnDemandTypeConsNames`). Workaround: `import B.{...} except { Maybe }`. |

## The interpreter's part of the `fortress-repo` skill

`references/interpreter.md`, "How walk evaluates a program", says of walk's choice among overloads: "It reads a declaration whose only parameter is a tuple as if the tuple's elements were its parameters." That is no longer true of a functional method's one parameter beside `self`.

## Revival change

Revival change: none. Walk now does what the specification says at each of the five places, and the compiled path did so before.

Provenance: climb batch 45, rung L.
