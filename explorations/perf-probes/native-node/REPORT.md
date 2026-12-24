# Probe native-node: a native operation is a node of its own

Pieces 7 and 16 of `explorations/reviews/cleanup-batch-candidates-2026-12-24.md` (section 1), probe 5 of its section 4. Piece 7 is finished on this branch. Piece 16 is a design with its decisions (section 5).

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
| R-865, a local function or an object expression's method | closed | `compiler_tests/NativeHelperLocalFunctionCompiled`, promoted from `XXX…`. Before: `NativeHelperLocalFunctionCompiled.fss:7:24-38: Variable builtinPrimitive is not defined.`, the same at `13:22-36` |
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

