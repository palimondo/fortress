<!-- Rung P of climb batch 46: the body of a native binding is a node of the syntax tree, NativeOperation, on both paths, and one table with one rule, compiler/NativeTypes.java, says which Java helper fits a declaration. Seven rows close. Five shapes that the finished patch did not have were found and mended by the worker, and four faults more by the skeptic (SKEPTIC.md), whose corrections stand in this text. -->

# Rung P, `rung-native-operation-node`: a native operation is a node of its own, and one table says which types cross

*Corrected by the skeptic, whose commits `233db886af` to `39709aff40` came after this report: SKEPTIC.md gives them.*

The change is the finished patch of the probe `perf-probes/native-node/REPORT.md` (below: the probe's report), as the commit `58f899385c` has it, and five repairs of mine. For the design read the probe's report, sections 2 and 4. Paths without a folder are under `ProjectFortress/src/com/sun/fortress/`. Lines are those of this rung's tree.

A *binding* is a declaration whose body is `builtinPrimitive("…")`. A *helper* is the static Java method of `nativeHelpers/` that its string names.

## 1. What was wrong, and what changed

The parser turned the body of a binding into an `import java` and a call under a made-up name, and four later parts took that name apart again. The rewrite missed a local function and a component that imports a grammar, and it was in four tables that a Java type stood against a Fortress type.

- **The node.** `NativeOperation(text, args, helper)` and in it `NativeHelper(javaClass, method, descriptor, domain, range)` (`ProjectFortress/astgen/Fortress.ast`). The first desugaring makes it of the body, on both paths (`compiler/desugarer/PreDisambiguationDesugaringVisitor.java`, `withNativeOperation`).
- **The table and the rule.** `compiler/NativeTypes.java`: one list of rows for each library, and `NativeTypes.choose`. The checker writes the helper that the rule finds into the node (`scala_src/typechecker/impls/Natives.scala`). Walk asks the same rule at the types that the declaration names, each with its api (`interpreter/glue/StaticNativeApp.java`, `choose`). `import java`, the writer of the wrappers, the code generator and the publisher of facts read the table.
- **Gone:** `compiler/BuiltinPrimitiveRewriter.java`, its switch in `Shell`, and the whole parse of a component for its imports.

**The way of the team that it follows.** The binding stays as they write it. Their table from a Java type to a Fortress type and their table of conversions (`NamingCzar`, `FortressMethodAdapter`) are one table now, read by all.

## 2. The specification

`Specification/library/default-libraries.tex`, "FortressBuiltin", typesets the comment of `builtinPrimitive`, `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:14-20`, which governs a binding. The patch brings it in line:

> Both read one table of the Java types that carry Fortress values: among the methods of that name they take the one whose Java parameter and result types carry the declared types, %self% first, and they carry each value at its declared type; no coercion takes part. A string under `com.sun.fortress.nativeHelpers` that names no such method, or none that fits the declared types, is an error on both, in the compiler at the declaration.

No chapter says more of it: `grep -rn builtinPrimitive Specification --include=*.tex` finds only Appendix I.

**Sentences made false**, both in Appendix I, `Specification/appendices/changes.tex`, "A native binding that names a static helper":

| Lines | The sentence | What is true |
|---|---|---|
| 4252-4258 | "that the interpreter loads a helper beside its glue classes, taking among the methods of that name the one whose Java parameter and result types carry the declared types, self first, and carrying each value at its declared type; that the compiler, before type checking, rewrites such a body into a call of the helper, which the type checker checks against the helper's Java signature; and that a string under that package that names no such method is an error on both" | It tells what the comment says, and the comment says now: both read one table, take the method whose Java types carry the declared types, and convert no argument; a string that names no such method, or none that fits, is an error on both, in the compiler at the declaration |
| 4333-4337 | "Where a binding declares NN32, NN64 or Char at a position at which its helper takes or answers a Java int or long, the compiler composes the call with one of six transfer helpers at that position, …, and the type checker checks the composition" | The code generator passes the value through the type's transfer helper, one of fourteen (`ZZ8`, `ZZ16`, `NN8` and `NN16` have theirs too). The checker sets the declared type against the helper's Java type itself |

The next paragraph, `:4343`, "The interpreter refuses at load a helper bound with a parameter declared String", stays true, and the compiler now refuses it too (section 6).

## 3. The patch as applied

| Commit | What |
|---|---|
| `5f1131b976` | `1-tests.patch`, 29 files |
| `c6acc48cd4` | `2-code.patch`, 85 files, the generated nodes among them |
| `89632a72b7` | mine: a local function in a field's initial value, a coercion, two parameters `_` (section 5, 1 to 3) |
| `b87484b973` | mine: a program's own `FlatString` under walk (section 5, 4) |
| `f13e3c70a6` | mine: two tests (section 5, 6 and 7) |
| `2fa40bb98a` | mine: an imported Java method over a boxed number (section 5, 5) |
| `233db886af`, `72a5a6379a`, `492bac5c14`, `c356b4b36f`, `39709aff40` | the skeptic's (SKEPTIC.md, section 2) |

Both patches went on whole: after the second, `git diff 58f899385c987047358a30ccd2a8d559a21d5bda -- ProjectFortress Library default_repository/configuration` printed nothing. No class `BuiltinPrimitiveRewriter` is left under `ProjectFortress/build`, and `git status` shows no generated file changed after a build.

**Lines of the patch that I changed**, and why:

- `PreDisambiguationDesugaringVisitor`: `forLetFn` clears the mark that a function is a member of a type, where `forFnDecl` did; a coercion is no method; `withDistinctNames` is new (section 5).
- `StaticNativeApp.choose`: the environment of the declaration is one more parameter, and the skeptic's repair compares each type with its api (section 5, 4). `LanguageTypes` has the one function that finds the component of an environment or a type.
- `FortressMethodAdapter.unsayable`: a method over an array that has a row gets its wrapper (the skeptic's).
- `NativeTypes.Row`, `toJava` and `toFortress`: one more step at a row of a boxed class (section 5, 5).
- `compiler_tests/NativeHelperLocalFunctionCompiled.fss`: a case more. Its first comment named "a function that a loop's body declares", which the program did not have, and names the new case in its place.

## 4. The tests of the patch

**The failing run**, on the base build `ad3f58c981`, through `old-fortress.sh /home/user/fortress-base46 <caches>`. Every test failed, each as I had written down before:

| Test | On the old code |
|---|---|
| `NativeHelperLocalFunctionCompiled` | `7:24-38: Variable builtinPrimitive is not defined.`, the same at `13:22-36` |
| `NativeHelperOverloadedNN32Compiled` | `ZZ32->JavaString is not applicable to an argument of type NN32.` |
| `XXXNativeHelperCoercedArgumentCompiled` | it compiles: "Saw wrong failure" |
| `XXXNativeHelperMisfitCompiled` | `Function body has type ZZ32, but declared return type is Boolean.` |
| `XXXNativeHelperOwnCharCompiled` | `Character->ZZ32 is not applicable to an argument of type Char.` |
| `XXXNativeHelperOwnUnsignedLongCompiled` | `ZZ64->ZZ64 is not applicable to an argument of type UnsignedLong.` |
| `XXXNativeHelperVarargsCompiled` | `Variable builtinPrimitive is not defined.` |
| `GrammarNativeHelperUse` | it compiles, and its run ends `FAIL: Implementation should not invoke builtinPrimitive com.sun.fortress.nativeHelpers.simpleIntArith.intNeg` |
| `NativeHelperElementTypeCompiled` | `Function body has type Any, but declared return type is E.` |
| `NativeHelperFlatStringResultCompiled` | `Function body has type String, but declared return type is FlatString.FlatString.` |
| `tests/NativeHelperOwnJavaStringWalk` | prints 10, exit 0 |
| `tests/NativeHelperMisspeltWalk` | `… names no static method of com.sun.fortress.nativeHelpers.simpleIntArith.` |

The verdicts: `Tests run: 9,  Failures: 9` for `compiler_tests`, `Tests run: 9,  Failures: 7` for `one_library_tests`, where the compile and the link of `GrammarNativeHelperUse` pass.

**The passing run.** On `c6acc48cd4`, the same tests: `OK (9 tests)`, `OK (9 tests)`, walk `OK (2 tests)`. After my last edit of code, on `2fa40bb98a`, every test whose program names a helper or an `import java` of one, `XXX` tests with their link halves, by `junit.sh` and `harness-one.sh`, each folder in one JVM:

| | |
|---|---|
| `compiler_tests` | 123 tests, all pass but the run of my `JavaImportBoxedCompiled`: its first form compared two `RR32` with `=`, on which the prelude overflows the stack (R-528). It compares their text now, and passes: `OK (6 tests)`, with the three tests of `import java` beside it |
| `one_library_tests` | `OK (23 tests)` |
| `tests`, under walk | `OK (36 tests)` |
| `other_compiler_tests`, the tests of `import java` | `OK (21 tests)` |

`ant testOnly` of `NativeTypesJUTest`, `TreeCheckJUTest`, `NumeralCoercionFoldJUTest`, `NamingCzarJUTest`, `NeighbourCompilesJUTest` and `ComponentStoreJUTest`: `BUILD SUCCESSFUL` each, on `89632a72b7`. What came after it changes three files of walk, tests, and the two steps of `NativeTypes.Row` at a boxed class; `NativeTypesJUTest` ran again on the last commit. The wrapper classes of both libraries, 19 and 21, are the same byte for byte before and after that last change (`md5sum`).

**Not run again,** by the brief: the class files, the byte oracle, the class check, the count and the distance (the probe's report, section 6; `perf-probes/together/REPORT.md`, section 8.4). My edits of the desugaring change no binding of a library: no library declaration that binds a helper is local, is a coercion or has two parameters `_` (`grep` over `Library/` and `ProjectFortress/LibraryBuiltin/`).

## 5. What my own programs found

I took a binding at the shapes that a declaration can have: local, in a field, a getter, an operator, a coercion, an object expression, generic, generic in a generic object, with tuples, functions and a trait's values at a helper's `Object`, with the ignored name, exported by an api, and in two components that bind helpers of one name. Four were wrong, and so was a fifth that the probe had found and left as a draft row. Each is mended here, test first:

| | Shape | Before | Test |
|---|---|---|---|
| 1 | a local function in the initial value of an object's field | **brought in by the patch.** The desugaring took it for a method and gave it `self` first. The compile stopped, "A defect of the compiler, found in the tree that the type check left: … NativeOperation has no type". Walk, which ran the program on the base, refused it: `no overload that fits the declaration's types, (self, ZZ32)->ZZ32` | `compiler_tests/NativeHelperLocalFunctionCompiled`, `tests/NativeHelperLocalFunctionWalk` |
| 2 | a coercion | it got `self` too, so that both paths said `Variable self is not defined.` of a program that names no `self`. The compiled path said so on the base; walk said there what both say now, `no Java type carries the declared result type.` | `compiler_tests/XXXNativeHelperCoercionCompiled`, `tests/NativeHelperCoercionWalk` |
| 3 | two parameters of the ignored name `_` | compiled, the helper got the last one's value twice, in silence: `minus(5, 3)` for `minus(_: ZZ32, _: ZZ32)` gave 0, on the base too. Walk gives 2 | `compiler_tests/NativeHelperBindingCompiled` |
| 4 | under walk, a program's own `FlatString` as a parameter or a result (the half of R-877 that the patch left) | it loads and prints 10, the length of the type's name; as a result, a string of the library stands where the program's type is declared. The compiled path refuses both | `tests/NativeHelperOwnFlatStringWalk`, `tests/NativeHelperOwnFlatStringResultWalk` |
| 5 | `import java` of a Java method that takes or gives a `java.lang.Integer`, `Long`, `Float`, `Double` or `Boolean` (the probe's report, section 7, point 3) | it compiles and dies when it runs, `VerifyError`, on the base too: the wrapper hands the method the primitive value where it takes the box | `compiler_tests/JavaImportBoxedCompiled`, over the new helper class `nativeHelpers/boxedHelperOps.java` |

Two more, recorded:

6. **A `String` parameter, under the one library.** The compile now refuses `slen(a: String): ZZ32` bound to `simpleConcatenate.nativeStrlen`, as walk does; on the base it compiled, and a string that is not flat would have died in the wrapper's cast. The probe's report does not list it. Test: `one_library_tests/XXXNativeHelperStringParameterCompiled`, over walk's `NativeHelperNonFlatStringWalk`.
7. **A function bound to an operation of walk's own.** `typeNameOf(x: Any): String` at the top level, bound to `stringOps.typeName`, runs compiled and is refused by walk: "Arity of type 1 does not match native arity 0". The base does the same. The skeptic mended it, with the methods bound to `equality.sEquiv` and the generic functions bound to the array store, which had the same fault: `tests/NativeHelperOwnOperationFormsWalk`.

What ran right, on the paths where it can run: `store`, `put` and `get` at a tuple, a function, a trait, `Maybe[\ZZ32\]` and at an object's own type parameter, also in a local function; `sEquiv` at a type parameter, plain and bounded by `Number`, at tuples and at a trait; two components with `simpleIntArith` and `simpleOverload`; an exported binding with parameters `_`; the methods of an object expression, under walk. A generic function at `()` dies as R-339 has it, on the base too.

Rows of this area that stay open: R-864 (a generic type's binding is refused only where an instance is made), R-846 and R-928 are about walk's values and not about which helper fits; R-845 and R-368 are about `import java`.

## 6. Points to report

**A binding accepted now and refused before, or the other way round, beside the probe's section 3:**

- Refused now, compiled: against the one library, a parameter declared `String` (section 5, 6). A parameter of a type parameter's type, `g[\T extends ZZ32\](a: T)` over an `int`, which the base passed as a `ZZ32`; walk refused it.
- Refused now, under walk: a parameter, a result or a `self` of a program's own type of a library type's name (section 5, 4). A binding to one of the 15 helpers that walk answers itself, where the declared types do not fit the helper.
- Accepted now, under walk: such a helper as the body of a function or a method, whichever form walk's operation has (section 5, 7).
- Accepted now, compiled: `import java` of a class with a public method over `String[]`, which the base refused, 'Attempt to import an API not in the repository: [Ljava.lang'. An imported Java method over a boxed class (section 5, 5) or over `int[]` was accepted, and runs now.
- `fortress disambiguate` and `fortress grammar` pass a misspelt helper, which they refused; `desugar`, `typecheck` and `compile`, which run the checker, refuse it.
- Of another value now: two parameters `_`, compiled (section 5, 3).

**Messages whose words change.** Section 4 has each old form.

| Where | Now |
|---|---|
| compiled, a helper that does not fit: `Function body has type …` and `Could not check call to function builtinPrimitive_…` | `Native helper … has no overload that fits the declaration's types, (ZZ32, ZZ32)->Boolean: it has intOverflowingAdd(int, int): int.` |
| compiled, a declared type that no Java type carries, a varargs parameter among them | `Native helper …: no Java type carries the declared type of parameter a.` or `… the declared result type.` |
| compiled, a coercion: `Variable self is not defined.` | `… no Java type carries the declared result type.` |
| walk, a misspelt helper: `… names no static method of …`, `Native helper class … not found.` | `builtinPrimitive names no static helper: …`, as compiled |
| walk, a misspelt helper of `arrayOps`: `Native class …ArrayOps$makeStore not found.` | `builtinPrimitive names no static helper: …`, as compiled |
| the import of a Java method over a type that is no class and has no row, as a `byte`, or an `int[]` under the one library: a `StringIndexOutOfBoundsException`, or `FortressBuiltin.ZZ32Vector is undefined.` | `No Fortress type (yet) for foreign Java type descriptor '[I' of the method …` |
| walk, the first call of a binding with a contract: the library's `FAIL: Implementation should not invoke builtinPrimitive …` | `Cannot evaluate the node NativeOperation …` (NEW-P-2) |
| walk, `has no overload that fits the declaration's types.` | the same, with the declaration's types and the helper's overloads after it |
| compiled, the place of a misspelt helper | the whole body, where it was the string |
| compiled against the one library, a helper beside a method of a type that no row holds: `FortressBuiltin.StringVector is undefined.` | a Java stack trace, `No Fortress type (yet) for foreign Java type descriptor …` (the probe's section 7, point 1; R-368's note) |

**The team's methods that go, and where the idea lives on:**

| Gone | Its idea | Lives on in |
|---|---|---|
| `NamingCzar.fortressTypeForForeignJavaType` (three forms), `specialForeignJavaTranslations` with `s` and `ss` | the Fortress type at which an imported Java type is read | `NativeTypes`, the rows, and `importRow` |
| `NamingCzar.jvmTypeExtendsAny` | a Java type that is itself a value of the run time crosses as it is | the rows without a box: `FZZ32Vector`, `FStringVector`, `FZZ` and the interface of `Any`, the four that the team's method let pass |
| in `NamingCzar.idToPackageClassAndName`, the reading of the Java class and method out of a made-up name | which Java method a foreign name stands for | `ForeignJava.method`, `NamingCzar.nativeWrapperClass` |
| `FortressMethodAdapter`: `fortressConverter`, `emptyConverter`, `conversionTable` with `initializeTables` and `initializeEntry`, `strip`, `descToType`, `SignatureAndConverter`, `toImplFFFF` | how a value goes into Java and comes back, by its class | `NativeTypes.Row`: `toJava`, `toFortress`, `inWrapper`; `FortressMethodAdapter.Position` |
| in `NativeApp.checkAndLoadNative`, the match of the body's form | a body `builtinPrimitive("…")` in either of its two forms | `NodeUtil.builtinPrimitiveString`; the method itself stays |
| `NamingCzarJUTest.testForeign` | an `int` reads as `FZZ32`, a `String` as `FJavaString` | `NativeTypesJUTest.testAnImportReadsOneRowOfAJavaType` |

The rest that goes is the revival's own: `BuiltinPrimitiveRewriter`, the one library's half of the foreign table, `stringTraitConverter`, `anyConverter`, and `StaticNativeApp`'s `javaFor`, `javaForParameter`, `javaForSelf` and `find`.

## 7. Decisions

1. **A function is a member of a type where the type's header holds it, and a local one where a `LetFn` does.** The patch asked it of the function around it, which a field's initial value does not have. Not taken: a third mark at the declaration of a field, since the tree says the same by the node that holds the function.
2. **Two parameters `_` get names of their own, `_$1` and `_$2`, where a binding is made into a node, and one alone keeps its name.** Not taken: a refusal, since walk runs such a binding, and P-209 asks for one answer; names for every `_`, which would change the names in class files that are right.
3. **The other half of R-877 is mended, though the section leaves it.** P-180 asks a change to mend the open rows that it meets and that need no decision, and P-209 settles what is right: the compiled path refuses. The first repair told only `FlatString` by its api, since no other name of the table seemed free for a program. It is: `import FortressBuiltin.{...} except { ZZ8 }` leaves `ZZ8` to the program. So the skeptic's repair compares every row by its api under walk, as the checker does.
4. **The boxed classes are mended, where the section asks for a row.** The step in and the step out stand in one place now, `NativeTypes.Row`, the team's table names the five classes, and P-180 has a rung mend what needs no decision. Not taken: to drop the five rows, so that the import is refused, which would take away what the team meant to allow. A binding meets no such row still: no Fortress declaration needs a boxed parameter where a primitive one serves.
5. **A function bound to one of walk's own operations was left as a row at first**, since it seemed to need a second form of each operation. One adapter serves them all (`StaticNativeApp`, the field `own`), and the skeptic made it.

## 8. Commands

A program that imports a Java class of its own, as `perf-probes/native-node/programs/BoxedImport.fss`, compiled and run from the tree's root, with the class in the folder `C`:

    CP=$(bin/fortress_classpath | tail -1)
    java $JAVA_FLAGS -Dfile.encoding=UTF-8 -cp "$CP:C" com.sun.fortress.Shell compile P.fss
    MORE_PATH=C bin/fortress run P

## 9. For the skills

What the `fortress-repo` skill says that is false now. I edited nothing there.

- `compiler.md`, "Natives": the rewrite at the parse with its cases, the two cases of a varargs parameter and a local function, 'Variable builtinPrimitive is not defined.' for them, the difference of the count and distance stages at a varargs parameter and at a component with a grammar, the transfers "through the rewrite" with the lines of `NamingCzar`, and the overloaded helper that gets none; and that the wrapper generator skips a method with an array type: it writes one over `int[]` or `String[]` against the prelude, and a `byte`, a `short` or an array without a row stops the import. F-298, the entry on the table, F-308 and F-321 in `record.md` have what holds.
- `interpreter.md`, "Natives": the table of the declared types is the one library's rows of `compiler/NativeTypes.java`. A type is the library's only by its api, so a program's own `FlatString` or `ZZ8` is carried nowhere (R-877). `JavaString` is no type of these rows, and a `String` is carried as a result alone, no longer as `self`: a method of the library's trait `String` binds none. The messages: 'builtinPrimitive names no static helper: …' for a class or a method that does not exist, and 'has no overload that fits the declaration's types, …: it has …'.
- `sources.md` names `BuiltinPrimitiveRewriter`.
- A rule: whoever makes a node out of a declaration tries it at a function local to a field's initial value, at a coercion and at two parameters `_`. The libraries, their class files and the natives' tests of both paths have none of the three.
- A rule: walk desugars a body once more after the shared phases (`interpreter/rewrite/DesugarerVisitor`) and renames `self` in it, so read a declaration's parameters from its header (the probe's report, section 8).
