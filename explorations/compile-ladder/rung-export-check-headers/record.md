# Rung X: lines for the record

## FACTS

**New: A component's own type that several of its exported apis hold is named by the api of the component's own name, on both paths.** An api that comprises another holds its types under its own name (`scala_src/linker/ApiLinker.scala`), so one type has two names, `Whole.Held` and `Part.Held`. `TopLevelEnv.apiQualifyIfComponentExports` gives the name that a client reads, since the compiled path names a component's classes by the component (`NamingCzar`, R-320) and walk looks a type up in the api that the client imports. Where the component exports no api of its own name that holds the type, the last that the set of its exports gives names it, an order that hangs on the names' hashes. A type that the extractor takes from an api for one that the component leaves out is renamed so too (`ApiTypeExtractor.inOwnNames`). The export check takes the two names as one type where one of the apis comprises others and both hold one declaration, known by its place (`ExportChecker.oneDeclaration`); two apis that each declare a `Held` have two types. What a later worker would get wrong: to name a type by the api that declares it, the constituent, after which the check passes and the program dies at the run, `NoSuchMethodError`. Tests: `compiler_tests/ExportWholeOwnTypeUse.test`, `ExportWholeUntyped.test`, `XXXExportOwnTypeOfTwo.test`, `tests/CompoundApiOwnTypeWalk.fss`. Detail: `compile-ladder/rung-export-check-headers/REPORT.md`, "Step 3: a compound api whose declarations name its types".

**F-282, to be rewritten.** Its sentences on a field ("It matches a field by its name, its modifiers other than `var` and its type" and "An api field that is not `hidden` is also met by a component getter ... a `hidden` field is met by a field only") are false now. In their place: It matches an api's field by the accessors that it declares, a getter unless it is `hidden` and a setter where it is `settable` (`NodeUtil.declaresGetter`, `declaresSetter`): the component has each, explicit or by a field of the name and type that declares it, so `var x`, `x := e`, and `hidden var x` beside an explicit getter meet `settable x`, and `hidden var x` or a setter alone meets `hidden settable x` (`ExportChecker.satisfiedField`, `fieldFor`). A field that is private, that is `settable` where the api's is not, or that has a getter where the api's has none, meets none. An object's value parameters are compared by their modifiers other than `var`, as part of the header. Limit: a component's field does not meet an api's explicit getter or setter that is not abstract (NEW-X-1). Its tests gain `compiler_tests/ExportSettableFieldByMutableField`, `ExportSettableFieldByMutableFieldUse`, `XXXExportFieldAccessorsDiffer`; its detail `compile-ladder/rung-export-check-headers/REPORT.md`, "Step 1: a mutable field for the api's settable one".

**F-612, its limit taken out.** "a header's lists of types are compared place by place, where the text lets their order differ (R-1733)" is false now. In its place, before the limits: The types of an extends, an excludes and a comprises clause, and the bounds of a static parameter and of a where clause, match in any order, each used once, an extends entry with its own where clause (`ExportChecker.equalInAnyOrder`; `compiler_tests/ExportHeaderOrder`, `XXXExportHeaderOrderDiffers`).

**F-643, its limit taken out.** "a component that exports a compound api is refused where a header or a signature names a type of the api (R-1734)" is false now.

## Ledger rows

To close, after the merge:

- `close 1702 --commit cfc9e0560f --test compiler_tests/ExportSettableFieldByMutableField.test`
- `close 1733 --commit 8f7eaf8cf0 --test compiler_tests/ExportHeaderOrder.test`
- `close 1734 --commit 0cbf314d3f --test compiler_tests/ExportWholeOwnType.test`
- `close 1658 --commit f7b8f761f7 --test one_library_tests/ApiTypesUntypedBesideArray.test`

New, in section 3, "Traits, objects and components":

| NEW-X-1 | the compiled export check refuses a component's object whose field stands for its api's explicit getter or setter: `var x: ZZ32 = 1` for `getter x(): ZZ32` and `setter x(v: ZZ32): ()`, 'different method x', though the field declares both implicitly | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/components/source-code.tex`, "Export Statements"; `basic/traits.tex`, "Abstract Field Declarations" | `ProjectFortress/compiler_tests/XXXExportAccessorsByField.test` | climb batch 45 rung X | siblings: R-1702. A method declaration is satisfied by method declarations, and "By default, a field declaration implicitly declares a getter method for the field". `ExportChecker.equalMember` compares two methods alone; `equalAbstractMember` lets a field meet an abstract getter, not an abstract setter (`scala_src/typechecker/ExportChecker.scala:1271`, `:1375` at f7b8f761f7). The mirror, an api's field met by accessors, is `satisfiedField`. A repair also has `equalListMembers` count no members, since one field can meet two methods. Workaround: write the field in the api, `settable x: ZZ32`. |

## Revival change

Revival change: none. The four repairs bring the check to the team's own text, `Specification/basic/components/source-code.tex`, "Export Statements", and `Specification/basic/components/type-inference.tex`, "Type Inference for Components"; no program means anything else than a source of the team says.
