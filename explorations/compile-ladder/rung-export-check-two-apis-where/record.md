# Rung E, `rung-export-check-two-apis-where`: lines for the record

## FACTS

A new entry, in "The checker and the one library":

- **A component's definition that satisfies declarations of two exported apis is refused, and the compiled export check counts the definition, not its name.** 'Multiple exported API declarations must not be satisfied by a single definition' covers a function, a variable, a function that satisfies an api's variable of an arrow type, a trait or object, and a type alias (`ExportChecker.checkExports`, `satisfies`). Two functions of one name serve two apis, and two traits whose `opr` parameters have one name do. A declaration is known by its place in its source, so one that two exported apis both contain, or that an api and the api containing it hold, is one; two apis that declare the same are refused also where only an api that contains them, directly or through another, is exported. Source: the team's draft note in `Specification/basic/components/intro.tex`, "Declaration exported by multiple APIs". Limits: an api that declares a dimension or a unit is refused before the check, so no run shows those two; walk makes no such check (R-841). Consequence: `fortress api -out P.fsi P.fss` writes `run` into the api of a component that also exports `Executable`, and the component is then refused until `run` is taken out of `P.fsi` (NEW-E-3). Tests: `compiler_tests/XXXExportOneDefinitionTwice.test`, `XXXExportWholeOfTwo.test`, `XXX1i.test`; accepted: `ExportTwoDefinitionsOneName.test`, `ExportTwoWholes.test`, `ExportWholeAndPart.test`. Detail: `compile-ladder/rung-export-check-two-apis-where/REPORT.md`, "Step 1".

F-612, its whole new line:

- F-612 **The compiled export check compares the `where` clauses of an exported declaration with the component's: a trait's or object's own, each entry's of its extends clause, a method's and a function's.** A component's `trait Lab[\T\]` does not satisfy an api's `trait Lab[\T\] where { type L = T }`, 'due to different where clauses', nor its `trait Cx[\E\] extends Base` an api's `trait Cx[\E\] extends Base where { E extends Base }`, 'due to different extends clauses', nor its `abstract pick[\U\](x: U): U` an api's with `where { U extends Mw }`, 'due to different method pick'; a function without its api's clause is listed as missing. A getter with a `where` clause stands for no field, nor a field for such a getter. `ExportChecker.equalOptWhereClauses` compares the bindings by name, bounds and kind, and the constraints in order; in any order for a function and for a method that the api does not declare abstract, which the text satisfies by their parameter types and not by their header. It builds the specification's export rule (`Specification/basic/components/source-code.tex`, "Export Statements"). Limits: a type alias counts, by its scanned text (F-550), only in a trait's or object's own clause, since `TypeAliasExpander` drops it from every other (NEW-E-1); walk compares no header (R-841). Tests: `compiler_tests/XXXExportTraitWhereClause.test`, `XXXExportMethodWhereClause.test`. Detail: `compile-ladder/rung-export-check-two-apis-where/REPORT.md`, "Steps 3 and 4", and `compile-ladder/rung-front-alias-export-third/REPORT.md`, "What changed and why".

## Ledger

Closed by this rung:

- R-1605: `e61312ba0d`, test `compiler_tests/XXXExportOneDefinitionTwice.test`.
- R-1606: `cb2a5ca938`, test `compiler_tests/XXXExportErrorsOfEachApi.test`.
- R-1656: `f260cc272e`, test `compiler_tests/XXXExportMethodWhereClause.test`. What the row says of a type alias in a method's `where` clause goes on as NEW-E-1.
- R-1657: `cb1150508b`, test `compiler_tests/XXXExportTraitWhereClause.test`.

`existsMatching`, which R-769 and R-834 name at commit c124c6b65, is now `matching`; both rows stand.

New rows, all three for section 3, "Traits, objects and components": NEW-E-1 (a type alias in the `where` clause of a method or an extends entry), NEW-E-2 (the order of the types in an extends, excludes or comprises clause), NEW-E-3 (`fortress api` writes `run`). The lines are in `new-rows.md` beside this file.

## Revival change

### The change

The team's note in the specification on components (`Specification/basic/components/intro.tex`, a draft note that a release build hides, "Declaration exported by multiple APIs", of November 2009) says: "A definition in a component must not match more than one declaration in exported APIs." The team's export check had a comment of its own, "Multiple APIs exported by a single component cannot include declarations with the same name and kind", and refused by the name; and a slip of the braces let the refusal take effect for traits, objects and type aliases alone.

The tree now does what the note says, by the definition. One function, or one variable, that satisfies a declaration of each of two exported APIs is refused, as one trait is (`compiler_tests/XXXExportOneDefinitionTwice.test`), also where the two APIs are exported only through an API that contains both (`XXXExportWholeOfTwo.test`). Two functions of one name that satisfy one declaration each are accepted (`ExportTwoDefinitionsOneName.test`), and so is one definition that satisfies one declaration which two exported APIs both contain (`ExportTwoWholes.test`): the team's check refused it for a trait. The reason is the note's word, the definition: with overloading, a name does not tell which definition satisfies which declaration, and an API that contains another adds no declaration.

The text outside the note states no such rule, so a reader of a release build does not learn why the component is refused.

### Provenance

Climb batch 44, rung E, step 1, on ledger row R-1605; the coordinator's reading of the note, "the unit is the definition, not the name", in the batch's record. The note came with commit 93f5018fd2.
