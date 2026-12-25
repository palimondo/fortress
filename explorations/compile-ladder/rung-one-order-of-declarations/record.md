# Rung O (`rung-one-order-of-declarations`): lines for the record

Revival change: none. The order of a class file's parts, and the run time's tables, are no rule of the language. A component that has the name of a component of the library that the compile does not read was valid before, and now runs.

## FACTS

**F-354,** five passages change:

- "(…`declaredBefore`; R-1487) lists the arrows … in the order of their declarations: the file's name without its folder, line, column, then the printed arrow" stays, with the comparison's name after "column": "(`Span.comparePlaces`)".
- "it writes a dispatch method's tests, a trait's forwarders and a component class's closure-table fields in one order (…: by name, then line and column)": the end becomes "by name, then place".
- The passage from "The place order compares absolute file names (`PLACE_ORDER`, …)" to "… gave the same jars." becomes: "One comparison orders two declarations by their places, `Span.comparePlaces` (`nodes_util/Span.java`): the file's name without its folder, then line, then column. Every sort of declarations by place in the checker and the code generator asks it, and adds what it compares after the place, so the folders of a program and its apis have no part in its class files (`ApiFolderOrderJUTest`: an object's bridges, the head of a tied call, the name of the call's dispatch method). Two files of one name, those of the apis `a.Shapes` and `b.Shapes`, are told apart by the printed declaration or by the api, never by the path. The choice a later worker would get wrong: a sort by `getFileName()`, or by the text of an unambiguous name, which holds the path. What prints errors still orders by the whole path that it prints: a compile's errors (`StaticError.compareTo`), the places of one error (`MultiSpan`) and the declarations and aliases of an api that a component leaves out (`ExportChecker`). Walk's overload sets go by their names' text, since a member there has the place of the reference (`OverloadRewriteVisitor.walksComparator`; `ApiFolderOrderJUTest.testWalksSetOfTwoReferences`)."
- The sentence "Two closure-table declarations of one name, line and column keep the order of the sets that hold them; …: read in the code, and no run shows it." goes: the file's name tells such a pair apart.
- "by `OverloadSet.split`'s comparator (`ARM_ORDER`: the name, the static parameters with their bounds, the return type, the line and column, the file's name)": the end becomes "the return type, the place".

Evidence to add: no class file of the prelude (495 classes) or of the one library (2,355) changed, nor of 178 programs of `compiler_tests/`; of 70 programs of `tests/` on the one library one changed, `CrossComponentDispatchWalk`, in the names of its generic overload sets. Detail: `compile-ladder/rung-one-order-of-declarations/REPORT.md`, "1. One order of declarations", "3. What else was run".

**F-642:** its last limit, "and on the prelude a component itself named `FlatString` dies with its object `FlatString` as a static argument (R-1739)", goes. After its second sentence, add: "The run time's two tables keyed by a library's names hold the rows of the library in use alone, `Naming`'s of the types that a run-time class carries and `stringOps`' of the objects that print as a trait of the language, so a program's component may have the name of a component of the other library: `FlatString` on the prelude, `CompilerBuiltin` on the one library. The code generator writes a library's own type as its run-time class before the loader sees it, so no library type was seen to read `Naming`'s rows (observed in two programs)." To the tests, add: `compiler_tests/ComponentOfUnreadLibraryName`, `one_library_tests/OneLibraryRunComponentOfPreludeName`. Detail: `compile-ladder/rung-one-order-of-declarations/REPORT.md`, "2. The run time's tables by the library in use".

**F-519:** where it names "the run time's own maps, keyed by strings (`runtimeSystem/Naming.java:321-376`)", add "each JVM holding the rows of its own library". The line numbers of `CodeGen.java` moved by a few lines.

No new entry: both facts stand in entries that exist.

## The ledger

**R-1739 closes,** by `aca0c4c102`, test `ComponentOfUnreadLibraryName`.

**New rows.** NEW-O-1 and NEW-O-2 are for the section "12. The compiled path: constructs, crashes and the switch-over". Both close in this batch: NEW-O-1 by `2268de07e7` and `fc41d47805`, test `ApiFolderOrderJUTest`; NEW-O-2 by `35a4bee7e9`, test `ComponentOfUnreadLibraryName`.

| NEW-O-1 | a compiled program's class files change with the folders of its sources: of two apis in two folders, the one whose folder's path sorts first comes first among an object's bridges, at the head of a tied call and in the name of the call's dispatch method | NEGATIVE-VERIFIED | implementation gap (codegen) | silent | `ProjectFortress/src/com/sun/fortress/compiler/codegen/ApiFolderOrderJUTest.java` | climb batch 45 rung O | siblings: R-1487, R-1668. The sorts that compared the whole path (at 4b11603bae): `CodeGen.PLACE_ORDER`, `DeclarationChoice`'s `place`, and `OverloadRewriteVisitor.overloadComparator`, which read the path in the text of an unambiguous name. The tied call ran the same declaration both ways, once through a dispatch method of its component and once by a direct call. |
| NEW-O-2 | compiled against the prelude, `println(FlatString)` for an `object FlatString` of a component named `FlatString` prints `String`, and a `Box[\FlatString\]` prints `Box[\String\]`; under a free name each prints its own | NEGATIVE-VERIFIED | implementation gap (runtime) | `basic/components/source-code.tex`, "Components" | `ProjectFortress/compiler_tests/ComponentOfUnreadLibraryName.test` | climb batch 45 rung O | siblings: R-1739. The table that names the one library's objects by the trait whose values they hold, `LANGUAGE_TRAITS` in `nativeHelpers/stringOps.java`, held its rows under the prelude too (at 4b11603bae). So did a component `String` with an object `SubString`, `CatString` or `EmptyString`. |

NEW-O-3 stays open. It is for the section "5. Overloading on the compiled path: checker and dispatch":

| NEW-O-3 | the compiled checker refuses as ambiguous a dotted call that an object's `override` and the method of an imported trait that it overrides both take: `Quill.draw(x)`, for `override draw(x: Shape)` over the api's `draw(x: Square)`; with the trait in the component itself it takes the override | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/traits.tex`, "Method Declarations" | `ProjectFortress/compiler_tests/XXXOverrideOfImportedTrait.test` | climb batch 45 rung O's skeptic | siblings: R-694, R-1583. 'Ambiguous method invocation Quill.draw: … none is more specific than every other', on either library, and at 4b11603bae too. Walk runs the override. Read in the code: `DeclarationChoice.inherits` compares by text the name in the `extends` clause, which holds the api, with the declaring trait's, which does not. Workaround: call through the trait, `p: Pen = Quill`, `p.draw(x)`, which runs the override. A functional method's call checks. |

`ledger.py check --rows` on the three lines names the placeholder numbers alone.
