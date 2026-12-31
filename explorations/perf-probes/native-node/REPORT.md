# Probe native-node: a native operation is a node of its own

Pieces 7 and 16 of `explorations/reviews/cleanup-batch-candidates-2026-12-24.md` (section 1), probe 5 of its section 4. Piece 7 is finished on this branch. Piece 16 is a design with its decisions, whose core a scratch build proved (section 5).

Words used here. A *binding* is a declaration whose body is `builtinPrimitive("…")`. A *helper* is the static Java method that the string names, in the package `com.sun.fortress.nativeHelpers`. A *row* is a line of the table `NativeTypes`: a Java type and a Fortress type. A *wrapper* is the generated method in the class `native.<helper's class>`, which takes and gives boxed values and calls the helper. A *transfer* is one of the fourteen helpers `…WithSpecialCompilerHackFor…`, which carry a value between two Fortress types of one Java type.

## 1. What the branch brings

- **A node, `NativeOperation(text, args, helper)`**, and in it `NativeHelper(javaClass, method, descriptor, domain, range)`, the Java method and the Fortress types at which it is read (`astgen/Fortress.ast`). The body of a binding becomes this node before names are bound, on both paths, and stays it to the end.
- **One table, `compiler/NativeTypes.java`**, with one list of rows for each of the two libraries, and in the same class the one rule that sets a declaration against a helper, `NativeTypes.choose`. The checker, walk, `import java`, the writer of the wrappers, the code generator and the publisher of facts read it. The four tables and three chains of method names that held this before are gone.
- **A refusal at the declaration**, with the helper's own overloads: `Native helper …intOverflowingAdd has no overload that fits the declaration's types, (ZZ32, ZZ32)->Boolean: it has intOverflowingAdd(int, int): int.` No argument is converted for a helper any more.
- **Gone:** `BuiltinPrimitiveRewriter` (235 lines), its switch in `Shell`, the whole parse of a component for its imports, `NamingCzar`'s foreign tables and the place where it took a foreign name apart as text, `FortressMethodAdapter`'s conversion tables, walk's own tables `javaFor…` and its own search for the overload.
- **The class files are as before.** The prelude's five components, the one library's fourteen and all 40 wrapper classes are the same, byte for byte, as those of the base build.

## 2. How a rung takes it

Merge `probe/native-node`. It holds `main`'s `edd573470`. Everything below stands in the branch, so a rung writes none of it again.

**What it changes, by method** (paths under `ProjectFortress/src/com/sun/fortress/`):

| File | What changed |
|---|---|
| `astgen/Fortress.ast` (in `ProjectFortress/`), with the generated `nodes/`, `scala_src/nodes/FortressAst.scala` and `Library/FortressAst.fss`, `.fsi` | two nodes added |
| `compiler/desugarer/PreDisambiguationDesugaringVisitor` | `forFnDecl`, `forTraitTypeHeader`, `withNativeOperation`: makes the node |
| `scala_src/typechecker/impls/Natives.scala` (new), `Dispatch.scala`, `STypeChecker.scala` | `checkExprNatives`: finds the helper, writes it into the node |
| `compiler/NativeTypes.java` (new) | the table and the rule |
| `compiler/codegen/CodeGen.java` | `forNativeOperation` and `callNativeWrapper` are new, before `emitFnApp`; in `functionalRefToPackageClassAndMethod` one test changed |
| `compiler/phases/CodeGenerationPhase` | `execute`: asks for the wrappers of the helpers that the nodes name |
| `repository/ForeignJava` | `imported`, `method`, `importHelper`, `helpersNamedIn` are new; `recurOnClass` has two parts |
| `repository/GraphRepository` | `fingerprint`: the helper classes that a component's text names |
| `compiler/NamingCzar` | the foreign tables are gone; `idToPackageClassAndName` looks the Java method up; `nativeWrapperClass` is new |
| `compiler/nativeInterface/FortressMethodAdapter` | `generateNewBody` reads the table |
| `compiler/FactsPublisher` | `java` and `operation` take the place of `foreign` |
| `interpreter/glue/NativeApp`, `StaticNativeApp` | `checkAndLoadNative` reads the node; `choose` asks the rule |
| `compiler/Parser`, `Shell`, `compiler/BuiltinPrimitiveRewriter` | the rewrite and its switch are gone |

**Beside other pieces** (the review, section 3). `forNativeOperation` is a new method, so no piece conflicts with it. Piece 9 also changes `functionalRefToPackageClassAndMethod`; here only its first test changed. The branch `probe/entry` changes other nodes of `Fortress.ast`: where both land, take both sides of `Fortress.ast` and let the build write the generated files again (`ant compileAll`), and do not merge the generated files by hand. If `scalac` then reports a wrong number of arguments in a pattern, `touch ProjectFortress/astgen/Fortress.ast` and build once more.

**What it must not repeat.** No second place that reads a `builtinPrimitive` string: `NodeUtil.builtinPrimitiveString` is the one, and after the first desugaring no phase of the compiled path meets one. No second reading of a Java type: `NativeTypes.rows` is the one. Rung SA adds nothing to a table: the array store's two readings stand (section 4).

**What is left open:** piece 16 (section 5); a helper whose class has another public method with a type that no row holds (section 7, point 1).

## 3. The rows

| Row | State | Evidence |
|---|---|---|
| R-865, a local function or an object expression's method | closed | `compiler_tests/NativeHelperLocalFunctionCompiled`, promoted from `XXX…`. Before: `NativeHelperLocalFunctionCompiled.fss:7:24-38: Variable builtinPrimitive is not defined.`, the same at `13:22-36`. In an object expression's method the checker now binds the helper too, but no object expression compiles (R-375), so there only walk runs it |
| R-884, a component that imports a grammar | closed | new `one_library_tests/GrammarNativeHelperUse`. Before: it compiled, and stopped when it ran: `FAIL: Implementation should not invoke builtinPrimitive com.sun.fortress.nativeHelpers.simpleIntArith.intNeg` |
| R-885, a helper with two methods of one name and arity | closed | `compiler_tests/NativeHelperOverloadedNN32Compiled`, promoted from `XXX…`. Before: `ZZ32->JavaString is not applicable to an argument of type NN32.` |
| R-849, a varargs parameter | closed by a refusal with its reason | `compiler_tests/XXXNativeHelperVarargsCompiled`: `Native helper …intOverflowingAdd: no Java type carries the declared type of parameter a.` Before: `Variable builtinPrimitive is not defined.` The row asks for the rewrite, or for a refusal with a message where no Java signature takes it. None does: no row holds the array type of a varargs parameter |
| R-886, a program's own type of a library type's name | closed | `compiler_tests/XXXNativeHelperOwnCharCompiled`, `XXXNativeHelperOwnUnsignedLongCompiled`: `no Java type carries the declared type of parameter c.` Before: `Character->ZZ32 is not applicable to an argument of type Char.`, which named the library's transfer. The refusal was right before; the row is about its message |
| R-883, a component parsed whole three times | closed by deletion | No program observes it. `Parser.importCollector` has no branch left that parses the whole component, and `Parser.parseFileConvertExn` parses once. Read in the code; not counted again |
| R-877, under walk, a program's own type named `FlatString` or `JavaString` as a parameter | half closed: `JavaString` | see section 7, point 2 |

New behaviour, each with a test that failed first:

- **A helper's argument is not converted.** `compiler_tests/XXXNativeHelperCoercedArgumentCompiled`: `f(x: ZZ32): ZZ64` bound to `longNeg(long)` is refused. Before, it compiled: the call was checked as any other, so the library's coercion from `ZZ32` to `ZZ64` ran between the binding and its helper. Walk refused it already. No binding of the libraries did this.
- **A Java `Object` carries a type variable**, as rung SA needs: `one_library_tests/NativeHelperElementTypeCompiled`. Before: `Function body has type Any, but declared return type is E.`
- **A Java `String` result can be declared `FlatString`**: `one_library_tests/NativeHelperFlatStringResultCompiled`. Before: `Function body has type String, but declared return type is FlatString.FlatString.`
- **A misfit names what the helper has**: `XXXNativeHelperMisfitCompiled`. Before: `Function body has type ZZ32, but declared return type is Boolean.`

## 4. Decisions of piece 7

1. **The checker finds the helper's Java types.** It knows the declared types with their apis and their static arguments, after aliases are expanded, and it is the last phase that can refuse at the line. It reads the class by reflection and writes the chosen method and both readings into the node. The phases before see the text alone, the phases after ask nothing.
2. **The node is made before names are bound**, in the first desugaring, which both paths run and which visits every declaration. So local functions, object expressions and components with a grammar need no case of their own. The node holds its arguments, the declaration's parameters with `self` first, so that `self` in second place needs no case either.
3. **The rule** (`NativeTypes.choose`): a helper fits where a row sets each argument's type against its Java parameter type, and the declared result against its Java result type. `Object` and the Java interface of `Any` take an argument of every type. Of the overloads that fit, the one that takes the least is the declaration's. No coercion takes part. Two types of one Java type stay two types: a helper over `int` fits a declaration over `NN32` or over `ZZ32`, since a row stands for each, and which of the two the helper computes is the binding's own claim, as before (F-308).
4. **A row is matched by the type's name and api, at any static arguments.** This is the first of the two readings that the array store needs: `JavaArrayStore[\E\]` is read at the row of `FortressArrayStore`, whose Java class says nothing of `E`. The second is `Object` at a type variable: as an argument it takes any type, and as a result it fits `Any` or a type variable, with the cast that the declaration vouches for. `NativeTypesJUTest.testTheArrayStoresAreReadByNameAtAnyStaticArguments` holds both, the generic store included, which the library does not declare yet.
5. **Each Java type that crosses has one row that an `import java` reads**, since there the Java type comes first and no Fortress type is given. The other rows of the same Java type hold at bindings alone. So `import java` shares the table, the record `NativeHelper` and the writer of wrappers with the node, and nothing else: no string, no node, no rule. Its made-up names stay, since an overloaded import needs a name for each method, but they are looked up in `ForeignJava.method`, and no code takes one apart.
6. **Walk uses the node and the rule, by names.** It has no static types (P-12 brings the checker to it after the switch-over), so it asks the same rule at the declared types' names when it loads the declaration, and only at the Java types whose values it makes itself. Its own operations in place of some helpers (`OWN_OPERATIONS`) stay, keyed by the string that the node holds. After P-12 it reads the helper from the node, and its reading by names goes.
7. **The other strings.** The node is made only for a string under `com.sun.fortress.nativeHelpers.`. A string that names a glue class stays a call, which walk loads and which a compile refuses, as `Reflect`'s 28 bindings need (P-58).
8. **What a component rests on.** A compile keeps its results by a hash of what they were made from. The hash now takes the helper classes from a search of the component's text for names in the helpers' package, since the imports no longer name them. The search can find one name too many, in a comment, and then a component is compiled once more; it misses none. `ComponentStoreJUTest.testARenamedHelperIsRefusedAtTheCompile` (R-1617) holds.
9. **`fortress parse` and `api`** leave the body as it is written, as before. `fortress typecheck` and `compile` refuse a misspelt helper.

P-58 stays as it stands, in form and in what it asks: the binding is written `builtinPrimitive("…")`, a string that names no helper is refused, and the checker checks each binding against the helper's Java signature. Only its sentence on the inner step, "At the parse, before the checker, the compiled path is to rewrite each such body into a synthetic `import java` of the helper and a call", is no longer how it is done.

## 5. Piece 16, the design: the code generator writes the helper's call itself

Not built on the branch. A scratch build of the core of it ran (below, "What a scratch build showed").

**What is there after piece 7.** `CodeGen.forNativeOperation` loads each argument, calls the wrapper, and for seven types a transfer around it. The conversions themselves stand in the table already, as `Row.toJava` and `Row.toFortress`; the writer of the wrappers calls them.

**The decisions.**

1. **`forNativeOperation` writes: each argument, its row's `toJava`; `INVOKESTATIC` of the helper, by the class, method and descriptor that the node holds; the result row's `toFortress`; and the cast at a type variable, as now.** The rows are those of the node's `domain` and `range`. No other method of the code generator changes.
2. **A binding has no wrapper and no transfer.** `CodeGenerationPhase` asks for no wrapper of a helper, and `ForeignJava.importHelper` goes. In the one library all 21 wrapper classes go. The 19 of the prelude stay until the switch-over.
3. **Wrappers stay for `import java` alone.** An imported Java method can be overloaded, which needs the wrapper class's dispatch method, and can be passed as a function. An `import java` keeps the class-wide reading and its limits (R-368, R-1250). Its calls are not written in place: only the compiler's prelude and a few tests hold any, and the switch-over deletes the prelude.
4. **The prelude's six aliases of transfers become six bindings.** `CompilerBuiltin.fss` imports `jMakeNN32FromZZ32`, `jMakeZZ32FromNN32`, `jMakeNN64FromZZ64`, `jMakeZZ64FromNN64`, `jCodePoint` and `jMakeCharacter`. As six private functions of the same names with a `builtinPrimitive` body, they need no special reading, and no use of them changes. `CharCodePointOutOfRangeCompiled` binds two of them so today. One thing to look at there: the prelude's coercion `NN64` from `NN32` uses three of the six, so its published fact names calls of Fortress functions in place of Java calls, and the fold of numerals must still read it. Then no `import java` reads a Java type by the name of its method, and the table loses `transfers`, `toImported`, `fromImported`, `argumentTransfer`, `resultTransfer` and the first loop of `importRow`.
5. **The fourteen transfers go; three helpers take their place where a library converts on purpose.** Eight, those of `ZZ8`, `ZZ16`, `NN8` and `NN16`, have no reader left. The other six are also bindings of the one library: a `ZZ32` and an `NN32` of the same bits, a `ZZ64` and an `NN64` of the same bits, a character's code point, and `char`. They become `simpleIntArith.sameInt(int)`, `simpleLongArith.sameLong(long)`, both identities, and `simpleChar.charFromCodePoint(int)`. The names `…WithSpecialCompilerHackFor…` go, and with them the only place where the compiler reads a type out of a method's name.
6. **`charFromCodePoint` keeps the range check of `Char`**, with its `IntegerOverflow`. It is the only helper of a library that takes an int from anywhere and is bound at `Char`. The other five cannot leave the range: `charToLowerCase`, `charToTitleCase` and `charToUpperCase` map code points to code points, `stringOps.charAt` answers a Java `char`, and `fileOps.jbrRead` answers a read character, or 0 at the end. The rule then is the one that holds for `ZZ8`, `ZZ16`, `NN8` and `NN16` today, and for `Char` under walk: a helper answers for the range of the type that it is bound at. So a program's own binding at `Char` of a helper that answers any int is no longer checked on the compiled path. That is a change of behaviour outside the libraries, seen in the scratch build: `programs/CharOutOfRange.fss` prints `overflow` on the branch and `no error` there. The rung says so in its report.
7. **The published facts** hold the helper's call without transfers (`FactsPublisher.operation`). The fold of a numeral coercion runs the helpers of the facts and loses only identities.
8. **The template of the unboxing (C2a)** is this method, with a conversion left out wherever a flat slot already holds the row's Java type. It then serves `NN32`, `NN64`, `Char` and the 8- and 16-bit types from the start, by the same rows.

**What it does to other rungs.** K5 falls away: no other place holds the names or the readings of the transfers. C8 shrinks to tests. `InstantiatingClassloader` has no wrapper branch, though the review's list of files for piece 16 names one: a program finds the wrapper classes through the class path (`bin/run_classpath`), which stays for `import java`. Piece 16 does not need piece 9, since `forNativeOperation` is a method of its own.

**What it closes.** For bindings, a class with a public method whose type no row holds no longer matters (F-321's limit; R-368 and R-1250 stay for `import java`).

**How it is held.** The byte oracle must show: the one library's wrapper classes gone; in the jars, a difference in the classes that hold a binding's body and in no other; no difference in the prelude but `CompilerBuiltin`, for the six bindings. Then `CharCodePointOutOfRangeCompiled`, the `NativeHelper…` tests of both libraries, the class check, and the library's number tests. Four tests name a transfer in a string and change with decision 5: `compiler_tests/NativeHelperFamilySmallCompiled`, `NativeHelperFamilyIntegersCompiled`, `NativeHelperTransferCompiled`, `CharCodePointOutOfRangeCompiled`; so does `tests/NativeHelperBindingWalk`. No test comes first: it is a refactoring, and decision 6's test is there already.

**What a scratch build showed.** Decisions 1, 2 and 7 were written in four files (`CodeGen.forNativeOperation`, two readers of a row in `NativeTypes`, the visitor in `CodeGenerationPhase` taken out, the transfers in `FactsPublisher` taken out), 42 lines gone and 14 new, compiled into a folder of their own ahead of this branch's build, and both libraries compiled with them. Decisions 3 to 6 and 8 were not built. The results:

- The prelude's class files and wrappers are the same byte for byte.
- In the one library, 23 classes of 3,497 entries differ (`FortressBuiltin` 10, `FortressLibrary` 10, `FlatString` 2, `RangeInternals` 1), those that hold the bindings' bodies. No wrapper class is written.
- The class check finds nothing new: 2,334 classes read, 21 fewer.
- The tests of natives pass: 38 runs of the one library, 63 of the prelude, the same lists as in section 6.

## 6. What was run

On `6a0a14715`, which holds `edd573470`, against the base build `/home/user/fortress-base-main`. The commit after it changes one word of a comment (`ForeignJava.helpersNamedIn`) and brings this report. The suites of tests, except `ComponentStoreJUTest` and `NativeTypesJUTest`, ran one build earlier, before the pattern of `ForeignJava.HELPER_STRING` took other quotes; the class files, the oracle and the checks ran after it.

- **Both libraries compile**, so every binding passed the rule: the 596 helper strings of the one library's `FortressBuiltin` (314), `FortressLibrary` (267), `FlatString` (14) and `RangeInternals` (1), and the prelude's, which are written with `import java`. The first run of the rule refused six, those whose helper takes the Java interface of `Any` in place of `Object` (`stringOps.typeName`, `equality.sEquiv`, four of `runtime`): the table then got a second row for `Any`. No other binding needed a change, and none was edited.
- **Class files**: the 19 components (4,080 jar entries) and the 40 wrapper classes of the two libraries are the same byte for byte.
- **Byte oracle**: exit 0. 339 jars, 33,994 entries, 26,367 classes, none differs; its own check caught 52 of 52 planted differences.
- **Class check** (`link-check.sh`) over both libraries: `new: none`, and the same counts as over the base build.
- **Checker count**: total 0, locations 0, no crash.
- **`System`**, outside the fourteen components, compiles under the one library with its four bindings, and a program over `args` prints its arguments.
- **Tests**, all passing: the 30 `NativeHelper…` tests of `compiler_tests`, with `CharCodePointOutOfRangeCompiled`, `ChooseHelper…`, `RuntimeOwnOperationsCompiled` and its three `import java` tests (63 runs); the `import java` tests of `other_compiler_tests` (21); 15 tests of `one_library_tests` (38); walk's tests of natives (44 programs); `NativeTypesJUTest` (new), `NamingCzarJUTest`, `NumeralCoercionFoldJUTest`, `ComponentStoreJUTest`, `NeighbourCompilesJUTest`, `MethodSizeJUTest`.
- **Programs that try to break it**, by hand on both paths, against the base's answers: aliases, a parameter named `_`, an overloaded name with one helper each, `self` in second place, a binding without a result type, a helper as a function value, a tuple parameter, no parameter, too many parameters, a result `()`, no such class, no class at all, a type variable bounded by `Number`, a varargs parameter, curly quotes round the string, a getter, an operator method, a generic object, a contract. The ones worth keeping are in `programs/`. They found three defects, repaired on the branch:
  - Walk refused every method of the library, since walk's own desugaring renames `self` to `$self` in a body, and the rule read the arguments' names from the node. It reads the declaration's parameters now. The libraries' class files had shown nothing of it: a change of a native needs walk's tests too.
  - A result declared `FlatString` compiled and died: `VerifyError: Bad return type … 'fortress/FortressLibrary$String' … is not assignable to '…/FJavaString'`. The code generator casts wherever the wrapper's type is not the declared one.
  - The hash of a component missed a helper named in curly quotes.

## 7. Findings

1. **A helper beside a method of an unmapped type.** Under the one library, a program that binds `systemOps.getProperty` stops the compile with a Java stack trace, `No Fortress type (yet) for foreign Java type descriptor '…FStringVector;'`, since the wrapper class wraps every method of `systemOps`, `getArgs` too. Before, it stopped earlier, with `FortressBuiltin.StringVector is undefined.` at no line of the program. The checker accepts the binding now, as it should. It is F-321's limit, and R-368's and R-1250's subject. No library binding meets it (`System` names `stringOps`). The program is `programs/UnmappedNeighbour.fss`. Piece 16 removes it for bindings.
2. **R-877, half.** Under walk, a parameter of a program's own type `JavaString` is now refused, since the one library has no such row: new test `tests/NativeHelperOwnJavaStringWalk`; before, the program printed `10`. The same program with `FlatString` still prints `10`. The tree that walk loads names the api of an imported type, but an own type has none, and `StaticNativeApp.choose` does not know the component that declares the function. The repair needs that name at `NativeApp.checkAndLoadNative`; the compiled checker's `Row.names(type, unit)` shows the comparison.
3. **`import java` reads a boxed Java class at a number type, and the wrapper does not verify.** The rows of `java.lang.Integer`, `Long`, `Float`, `Double` and `Boolean` carry over what the old tables said: the wrapper calls `getValue()`, which gives an `int`, where the Java method takes a `java.lang.Integer`. `programs/BoxedImport.fss` over `programs/boxed/Boxed.java`, compiled with that class on the class path, compiles and dies when it runs: `VerifyError: Bad type on operand stack … Type integer … is not assignable to 'java/lang/Integer'`. It ran on this branch alone. The base's code has the same readings (`NamingCzar`, `s(Integer.class, …, "ZZ32")`) and the same conversions (`FortressMethodAdapter`, `"FZZ32", "getValue", "()I"`). The rows are marked `IMPORTED`, so that no binding meets them. No helper has such a type.

**The programs** (`programs/`), beside the tests of the branch:

| Program | Path | What it prints or says |
|---|---|---|
| `Accepted` | compiled, prelude | -3 -4 -6 -7 -8 -9 Sq false -1 -12 |
| `AcceptedWalk` | walk | -3 -4 -7 -8 "baz 2" -5 1, as on the base |
| `Refused` | compiled, prelude; also `fortress typecheck` | one message at each of seven declarations |
| `MethodsBound` | compiled, one library | P P Q[\ZZ32\] |
| `UnmappedNeighbour` | compiled, one library | point 1 |
| `OwnFlatString` | walk | 10 (point 2) |
| `CharOutOfRange` | compiled, one library | -5, then `overflow`; with piece 16's scratch build -5, 5, `no error` |
| `BoxedImport` | compiled, prelude | point 3 |

## 8. For the record

**Draft row** (without a number): `on the compiled path, import java of a static Java method that takes or gives a java.lang.Integer, Long, Float, Double or Boolean compiles, and its wrapper fails to verify when the program runs | programs/BoxedImport.fss, point 3 of section 7`. Point 1 belongs in R-368's notes.

**Corrections**

- **P-58**: the form and the meaning stay. The sentence "At the parse, before the checker, the compiled path is to rewrite each such body into a synthetic `import java` of the helper and a call, and to refuse a string that names no helper" describes the old inner step. The new one: before names are bound, the body becomes a node of the tree, and the checker finds the helper and refuses a string that names none.
- **F-298**: rewritten. Its limits R-865, R-884, R-849 and R-883 fall; no rewrite at the parse; `parse` and `api` still pass a misspelt helper.
- **F-299**: the messages are the table's, the same words as the compiled path's. `names no static method of` and `not found` are now `builtinPrimitive names no static helper: …`; a misfit adds the declaration's types and the helper's overloads.
- **F-301**: a binding and a written `import java` still compile to the same call of a wrapper.
- **F-308**: the transfers are composed by the code generator, from the table; an overloaded helper gets them too (R-885), and the declared type is read with its api (R-886). `SMALL_INTEGER_HELPERS` is gone.
- **F-321**: the checker reads one method, not the class; the limit is now the wrapper writer's (point 1).
- **F-519**: the last of the twelve places, the foreign tables with the readings of the transfers and the rewriter's, is one table, `compiler/NativeTypes.java`, and walk's copy `StaticNativeApp.javaFor` is gone.
- **F-180**, **R-845**, **R-368**, **R-1250**, **R-1617**: their notes cite `NamingCzar.fortressTypeForForeignJavaType`, `FortressMethodAdapter.toImplFFFF` or the rewriter; the places are now `NativeTypes.importRow` and `FortressMethodAdapter.Position`.
- `representation-design/00-rungs.md`: K5 goes with piece 16. SA's two readings are there. C2a's note on the seven types falls with piece 16.

**For FACTS**, in hand-over form:

- On the compiled path and under walk, a body `builtinPrimitive("…")` that names a helper is a node of the syntax tree, `NativeOperation`, from the first desugaring on, in every declaration. The type checker chooses the helper's overload and writes it into the node as a `NativeHelper`. Tests: `compiler_tests/NativeHelperBindingCompiled`, `NativeHelperLocalFunctionCompiled`, `one_library_tests/GrammarNativeHelperUse`. Detail: this report, section 4.
- One table, `compiler/NativeTypes.java`, sets each Java type that crosses against its Fortress types, in one list of rows for each library, and `NativeTypes.choose` is the one rule by which a helper fits a declaration, on both paths. A type that a helper is to take gets a row there and nothing anywhere else. No coercion takes part. Tests: `NativeTypesJUTest`, `XXXNativeHelperCoercedArgumentCompiled`, `XXXNativeHelperMisfitCompiled`.

**For the skills**

- `compiler.md`, "Natives": the paragraphs on the rewrite at the parse, its cases, the difference of the count and distance stages, and the transfers "through the rewrite" are to be written new from sections 4 and 5. A local function and a component with a grammar bind helpers as any declaration does; so does an object expression's method, as far as the checker (R-375). The two stages now check each binding, except those of glue classes.
- `interpreter.md`, "Natives": the refusal's words, as under F-299 above.
- A rule: walk desugars a body once more after the shared phases (`interpreter/rewrite/DesugarerVisitor`) and renames `self` in it, so a name read from a tree under walk is not the source's. Read a declaration's parameters from its header.
- A rule: a change of a native needs the libraries' class files and walk's tests of natives. Each shows defects that the other cannot.

**Questions for the curator**: none.
