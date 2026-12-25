# Rung F: the api tool, a refusal that names its method, and owed tests

Four steps, each a commit of its own on `wip/rung-owed-tests-and-api-tool`, base `4b11603bae`. All four landed on the branch.

| step | commit | row |
|---|---|---|
| 1. `fortress api` leaves out what another exported api declares | `cfa802dd4a` | closes R-1227 |
| 2. The refusal of a Java method names the method and its class | `ada60c8638`, a comment in `f764e8edb9` | closes R-1250; R-368 gets a gated test |
| 3. A gated test of a varargs declaration beside a generic one | `83b01009b3` | closes R-1506 |
| 4. Six programs on the list of the gate's step 7 | `77d698c7a9` | none |

## 1. The api tool

**What was wrong.** `fortress api P.fss` wrote a declaration for every top-level definition of the component. Where the component also exports `Executable`, the written api held `run(): ()`, and the export check refused the component with it, since one definition then satisfied the declarations of two exported apis (F-643).

**What governs it.** `Specification-1.0-frozen/preliminaries/overview.tex:449-452`: "This API contains declarations for all definitions in $C$ that are not declared in other APIs exported by $C$, and that do not include the modifier `private`." What counts as declared there is the export rule's, `Specification/basic/components/source-code.tex:313-399`, "Export Statements": types and variables by name, a function by its parameter types, a function also by a variable of an arrow type.

**What changed.** `ProjectFortress/src/com/sun/fortress/nodes_util/ApiMaker.java`:

- The constructor reads the component's other exported apis, and those that they comprise, from the path that a compile of the file has (`readElsewhere`; `Shell.java`, one line, gives it the path). The tool only parses, as before.
- A trait, an object, a type alias or a variable that one of them declares by name is left out. A function is left out where one of them has its name, its static parameters and its parameter types (`isElsewhere`). The types are compared by `ExportChecker.equalTypes`, the public function that the export check itself uses, after each alias of the component has given way to its type and each name that an import gives to a type's own (`OneName`); the export check is not touched. A parameter without a type takes the exported declaration's, a function's or an arrow variable's. An overload that no other api declares stays.
- What is left out can still be named by a declaration that stays: a type anywhere, a variable, a function or an operator in a contract. The written api then imports it, `import AmPart.{ Held, Pin }`, or it would hold an undefined name (`importsFromElsewhere`). `FortressAstToConcrete.forImportNamesOnly` writes an import without a line break before its dot, and a lone operator in braces, since the parser refuses the other forms.
- An exported api that has no source is an error, and the message names it: the tool cannot tell what it declares.
- A type alias at top level, at which the tool died before, is written, or left out where another exported api declares it (`forTypeAlias`).

**What programs see beyond `run`.** A definition that is left out needs no written type any more, so `run() = do ... end` no longer stops the tool with 'The return type of run is required'.

**The specification.** `Specification/preliminaries/overview.tex`, "Automatic Generation of APIs", has the Working Draft's sentence again, word for word. Appendix I, `revival-environment` (`Specification/appendices/changes.tex`), loses the sentence among "The changed sentences", counts 67 sentences that stand and 24 that are changed, no longer says that the api "also declares the definitions that another exported API declares", and says that the api imports a type, a variable or a function that it names from there. `decision-record.md` beside this file has the two texts. `./ant genSource && ./ant tex` in `Specification/fortress`: both `BUILD SUCCESSFUL`, and the count of wrong references in the log is 0. `spec2html.py --try overview`: `unknown 0`. The published pages under `docs/` are not made again.

**The test:** `nodes_util/ApiMakerJUTest.java`, five methods, two of them and four functions of a third from the skeptic's repairs (`SKEPTIC.md`, whose runs are of the last code; those below are of `cfa802dd4a`). No Fortress program can observe the tool, so it is a JUnit class of the misc track. It writes a component, runs the tool, compares the whole written api, and has `fortress typecheck` take the component with it.

- Failing run, before the change, `FORTRESS_THREADS=4 ant testOnly -DtestPattern=ApiMakerJUTest`. The line echoed before it: "Expected failure: ApiMakerJUTest, 3 tests: testRunOfExecutable's written api also holds 'run(): ()'; testDeclarationsOfOtherApis dies in the tool, 'does not support visiting values', at the type alias; testAnExportedApiThatIsMissing gets exit code 0".

      Tests run: 3, Failures: 2, Errors: 1, Skipped: 0
      the tool cannot tell what the missing api declares: 0:api AmAlone
      Visitor com.sun.fortress.nodes_util.ApiMaker does not support visiting values of type com.sun.fortress.nodes.SpanInfo
      the written api expected:<......> but was:<...run(): () ...>

- The first run after the change failed at one method for the test's own fault: the printer writes `{ Held, Pin }`, and the test expected `{Held, Pin}`. The same run by hand showed that the prelude compiles no varargs parameter, so the test asks `typecheck`, which holds the export check, and not `compile`.
- Passing run, the same command: `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`. No Java or Scala changed after it.

**Every component of the tree.** One JVM ran the tool, old and new, over the 2,951 `.fss` files of `Library/`, `LibraryBuiltin/`, `test_library/`, `compiler_tests/`, `one_library_tests/`, `tests/` and `demos/`, copied into scratch. The new tool writes an api for 2,439 of them, the old one for 2,218.

- 2,018 written apis differ in `run(): ()` alone, and 188 do not differ.
- 11 differ in more. Each lost line is a declaration of another exported api, and two gain an import.
- 222 components that the old tool refused or died at now get an api: 213 for an untyped `run`, 9 for a type alias.
- One is refused now that was not, `Compiled0.b`, which exports an api that does not exist.
- `one_library_tests/api.test`, the harness's own test of the command: `OK (1 test)`.

## 2. The refusal of a Java method

**What was wrong.** The wrapper generator refused a method over a Java type that no Fortress type stands for with 'No Fortress type (yet) for foreign Java type descriptor 'L...;'', and named neither the method nor its class. The method need not be the one that the program imports, since the whole class is wrapped (R-368).

**What governs it.** The specification says nothing of Java imports: `grep -rln 'import java\|foreign' Specification/basic Specification/basic-lib` prints nothing.

**What changed.** `FortressMethodAdapter.toImplFFFF` adds "of the method same of the class com.sun.fortress.nativeHelpers.ownClassHelperOps" to the message, from `method_name` and `inputClassName`. Nothing else in the file changed.

**The tests,** in `compiler_tests/`, each with a helper class of its own under `nativeHelpers/`, as `NativeHelperPrivateUnmappedCompiled` has:

- `XXXJavaImportOwnClassType.test`: a program that imports `ownClassHelperOps.same`, a method over its own class, is refused, and the message names type, method and class. The refusal is right whatever becomes of R-368, since the program asks for that method.
- `XXXJavaImportBesideOtherPackage.test`: a program that imports a method over `int` is refused, 'Attempt to import an API not in the repository: java.lang', because its class also has a public method over `Class<?>`. It holds R-368's refusal as it stands. Whether such a method should be skipped, or refused only where a program binds it, is not settled (`explorations/coordinator/CLIMB-BATCH-38.md:621`), and the test's comment takes no side.

Runs. The first test's failing run, with the base's `FortressMethodAdapter` first on the class path of `Shell junit`. The line echoed before it: "Expected failure, with the old FortressMethodAdapter first on the class path: XXXJavaImportOwnClassType's compile is red, 'did not satisfy compile_err_contains', since the message ends after the type and names no method".

    java.lang.Error: No Fortress type (yet) for foreign Java type descriptor 'Lcom/sun/fortress/nativeHelpers/ownClassHelperOps;'
     Saw failure, but did not satisfy compile_err_contains; expected
    FAILURES!!!  Tests run: 1,  Failures: 1,  Errors: 0

A first form of the test had the key `compile_exception_contains`. It was red before the change and also after it: the compiler reports this error among its messages, and no exception reaches the harness. So the key is `compile_err_contains`, and the failing run above is of that key.

On the tree, `ONE_JVM=1 .../junit.sh imports ProjectFortress/compiler_tests XXXJavaImportOwnClassType.test XXXJavaImportBesideOtherPackage.test NativeHelperPrivateUnmappedCompiled.test`: 'Saw expected failure' twice, `OK (4 tests)`. After the last edit, a comment, the two again: `OK (2 tests)`. The second test, changed for one run to a helper class that maps whole, was red: 'Saw failure, but did not satisfy compile_err_contains'.

## 3. A varargs declaration beside a generic one

`one_library_tests/VarargsBesideGenericOneParameter.test` holds the probe's five calls as asserts, and one more: `f(x)` for `x: Any` that holds a `ZZ32` runs the varargs declaration, since the choice is by run-time type. It is in the folder of the one library, since the prelude has no varargs parameter, and not in `tests/`, since walk runs the generic declaration at three of the calls (R-1505). The rule: `Specification/basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters".

The defect was gone on the base, so there is no failing run. `FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh varargs ProjectFortress/one_library_tests VarargsBesideGenericOneParameter.test`: link `OK`, run `PASS`, `OK (2 tests)`.

## 4. Six programs on step 7's list

`explorations/coordinator/tools/suite-compiled/run.sh` on a list of the six, each under the one library:

    LISTED	6	PASS 6	FAIL 0	LEAVES 0	GONE 0

They stand in the list in its order.

## Decisions

- **What "declared in other APIs" compares.** Taken: what the export check compares, on parsed trees. Not taken: names alone, which would drop an overload that nobody else declares, as `half(x: String)` beside an exported `half(x: ZZ32)`; and the checker's own phases, which refuse a component whose own api does not exist yet, the very case of the tool. What decided it: the export rule, and the tool's use.
- **The import.** Taken: the written api imports what it names and another exported api declares. Not taken: to leave the name undefined. The Working Draft says nothing of it, and without it the change would have written apis that no longer stand alone. It imports only what is named, since an import of an api that a component of another name implements cannot be linked (R-320).
- **A missing api is an error.** Not taken: to go on without it, which writes an api that the compiler can then refuse, with no word why.
- **An untyped parameter** of the component matches any type of the exported declaration at its place, since the component takes its type from there (R-405).
- **The second test of step 2 states today's refusal** and no rule, since the record leaves the way open.

No decision of the curator covers the first four; none is against one.

## Sentences of the specification made false

The two of step 1, both corrected (above). I know of no other: `grep -rn 'apitool\|fortress api' Specification` lists no further statement of what the tool declares.

## Defects found

Of the 2,439 written apis, `fortress parse` refuses 79, and 78 since the skeptic's repair of the printer. The old tool wrote the same declarations, so none is new. Rows in `record.md`:

- NEW-F-1: the tool dies at a dimension, unit, property or test declaration.
- NEW-F-2: the printer has no case for a type alias in a where clause and for a boolean literal in a contract.
- NEW-F-3: the printer writes enclosing, subscripting and postfix operators, and an operator in an import's except list, in forms that the parser refuses.
- NEW-F-4: the tool copies `var` on an object's value parameter.
- NEW-F-5 to NEW-F-8, found by the skeptic: the written api loses a variable's mutability, a static parameter's variance, an import's `java` and a tuple's parentheses.
- NEW-F-9 and NEW-F-10, found by the skeptic, each with an expected failure: the checker stops at an api's contract that applies a function, and a generic method beside a varargs one of its name dies compiled.

The type alias at top level is repaired and asserted in `ApiMakerJUTest`.

## Points to report

None was expected, and none reached.
