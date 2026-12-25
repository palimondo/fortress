<!-- The skeptic's report on rung P of climb batch 46: approved with six commits. Four faults mended: walk compared the types of a native binding by their names, so a program's own ZZ8 passed as the library's; the 15 helpers that walk answers itself were never checked, and fitted one form of declaration; a refusal blamed a parameter that fits; and an import java over String[] was accepted and died when it ran. Three new rows. -->

# Rung P, `rung-native-operation-node`: the skeptic

**Verdict: approved**, with the repairs of section 2. None is contested. The worker's head was `81c9544bd7`. Paths without a folder are under `ProjectFortress/src/com/sun/fortress/`.

The design holds. The node, the table and the rule stood at every shape that I tried on the compiled path. The faults were at the rule's edges: in walk's reading of a type, in the operations that walk runs in a helper's place, in the words of a refusal, and in the table's rows for arrays.

## 1. What I attacked, with which programs

My own programs lay under `tmp/`. "Old" is the base build through `old-fortress.sh`, "new" the worker's code, "mended" the rung as it stands.

| Program | Old | New | Mended |
|---|---|---|---|
| `import FortressBuiltin.{...} except { ZZ8 }`, an own `object ZZ8(x: ZZ32)`, and `f(a: ZZ32): ZZ8` bound to `intNeg` | walk: a `ZZ8` of the library, in silence | the same; compiled refuses | both refuse: `no Java type carries the declared result type.` |
| the same with `ZZ8` as a parameter, or as the `self` of a method | walk: loads, then `getInt not implemented for FOrdinaryObject` | the same; compiled refuses | both refuse |
| `same(x: Shape, y: Shape): ZZ32` bound to `equality.sEquiv` | walk prints `true`; compiled `Function body has type Boolean, but declared return type is ZZ32.` | walk prints `true`; compiled `no Java type carries the declared type of parameter x.` | both: `has no overload that fits the declaration's types, (Shape, Shape)->ZZ32: it has sEquiv(Any, Any): boolean.` |
| `sEquiv` in a dotted and in a functional method, `typeName` at the top level, `arrayOps.get` and `put` in generic functions | walk refuses at load or dies at the call | the same; compiled runs them | both run, the same values |
| `one_library_tests/NativeHelperElementTypeCompiled` under walk | `Arity of type 3 does not match native arity 2` | the same | prints `PASS` |
| `import java` of a class with `count(String[])` and `one()` | the import is refused, `[Ljava.lang` | accepted; a call of `count` dies with `NoSuchMethodError` | runs |
| `import java` of `sum(int[])` | `NoSuchMethodError` at the call | the same | runs |
| the import of such a class under the one library | `FortressBuiltin.ZZ32Vector is undefined.` | `StringIndexOutOfBoundsException` | `No Fortress type (yet) for foreign Java type descriptor '[I' of the method …` |
| `neg(x: ZZ32): ZZ32 requires { x > 0 }` bound to `intNeg` | walk: `FAIL: Implementation should not invoke builtinPrimitive …` at the call; compiled refused | walk: `Cannot evaluate the node NativeOperation` | the same: row NEW-P-2 |
| `neg(x: ZZ32): Number` bound to `intNeg` | compiled runs, walk refuses | the same | the same: row NEW-P-3 |
| `g[\T extends ZZ32\](a: T): ZZ32` bound to `intNeg` | compiled gives -12345, walk refuses | both refuse | the same: a point to report |

**What ran right, the same on both paths or old and new:** one parameter that is a tuple, an arrow or `()`, at a helper's `Object`; a result declared `Any`, `Object`, `Number` or `AnyIntegral` compiled; `FlatString`, `String` and `Any` for a Java `String`; an alias of a type; the compiler prelude's own names through `except`; a component that imports Java methods of a class and binds others of the same package, an overloaded helper among them; `self` in second place; a getter; a trait's binding in an heir; a local function in a top-level variable's initial value, in a field's, in a method's, in a generic function, in a reduction's body and inside another local function; an object expression's methods under walk; `fortress desugar -out` and `unparse`; a component `typecheck`ed first and compiled from the cached tree; boxed classes under the one library.

**Walk's programs of the compiled folders.** The 39 programs `NativeHelper*`, `XXXNativeHelper*`, `GrammarNativeHelper*` and `JavaImport*` of `compiler_tests/` and `one_library_tests/` under walk, old code against mended: the same output, but for the messages that the report lists, line numbers of Java frames, and `NativeHelperElementTypeCompiled` above.

## 2. The findings, each with its repair

1. **A refusal blamed a parameter that fits**, brought in by the patch. `NativeTypes.choose` asked of each parameter whether a row has its type, also where the helper takes any value. Commit `233db886af`. Test: `compiler_tests/XXXNativeHelperMisfitAtAnyCompiled`, failing before: "Saw wrong failure".
2. **Walk compared types by their names alone**, all but `FlatString`'s, so R-877's fault stood for every other row, and a result was wrong in silence. The report and F-299 said that no program can give its own type such a name; an import with `except` lets it. The compiled path refuses, and P-209 asks for one answer. `StaticNativeApp` compares name and api now, as the checker does. Two copies of the function that finds a type's component became one (`LanguageTypes.component`). Commit `72a5a6379a`. Tests: `tests/NativeHelperOwnZZ8ResultWalk`, "Missing expected refusal at load" before, and `NativeHelperOwnZZ8SelfWalk`, "Failed after load".
3. **The 15 helpers that walk answers with operations of its own were outside the rule**, on the base too. A binding that does not fit ran in silence. And each operation fitted one form of declaration, so programs that run compiled were refused: the worker's draft row NEW-P-1, and the reverse of it, which nobody had seen. The rule is asked for them now, and one adapter gives an operation what the helper would get (`StaticNativeApp`, `own`). An operation in the form that the library uses is called as before, with nothing between. Commit `492bac5c14`. Tests: `tests/NativeHelperOwnOperationMisfitWalk`, "Missing expected refusal at load" before; `NativeHelperOwnOperationFormsWalk`, which was `XXXNativeHelperOwnOperationFunctionWalk`, "Arity of type 1 does not match native arity 0" before. `ArrayOpsMisspeltWalk.test` has the compiled path's words now.
4. **`import java` over `String[]`**, brought in by the patch, and not reported: the table gave `String[]` a row that `main` had only as the malformed descriptor `[String`. So a refusal at compile became a `NoSuchMethodError` at run, as `int[]` had it on the base, because the writer of the wrappers left every array out. It asks the table now, and both cross as the rows say. A type that is no class and has no row is refused at the import with its method. Commit `c356b4b36f`. Tests: `compiler_tests/JavaImportArrayCompiled`, `NoSuchMethodError … arrayHelperOps.squares` before; `one_library_tests/XXXJavaImportArrayOneLibrary`, `StringIndexOutOfBoundsException` before. The new helper class of the tests is `nativeHelpers/arrayHelperOps.java`.
5. **Two things that walk does not take**, recorded with expected failures, each seen red with the defect taken away. Commit `39709aff40`: `tests/XXXNativeHelperContractWalk` (NEW-P-2) and `XXXNativeHelperWiderResultWalk` (NEW-P-3). Not mended: the first is a feature that neither path has, the second needs a subtype test when walk may not have read the types' `extends` clauses yet.
6. **NEW-P-4**, a row without a test: `stringOps.typeName` gives `fn@6:20-42` for a function value and `Void` for `()`, where walk's operation gives `ZZ32->ZZ32` and `()`. Found with the repair of 3, which first let a function under walk be bound to it. The library binds it only in `Object`.
7. **The record and the report** are corrected in place: F-299, the entry on the table, R-877, R-368, NEW-P-1, the points to report, decisions 3 and 5, the lines for the skills.

## 3. The questions

- **Is it right?** With the repairs, yes: sections 1 and 2.
- **Did the test come first?** Yes. The worker's transcript has the lines `Expected failure:` at 16:20:58, before the code patch went on at 16:22:45, and the failing runs, 9 of 9 and 7 of 9. The tests of the worker's own repairs failed before each of them (4 of 5, 2 of 2, 2 of 2) and passed after.
- **Does each test say what the specification says?** The comment of `builtinPrimitive` is the only text, and each refusal follows from it: the declared types are carried, self first, no coercion.
- **Is it where it belongs, and complete?** One table and one rule, now also for the operations of walk's own and for arrays. The readers of the table are the ones that its comment names. No Java, Scala or script of a tool still names `BuiltinPrimitiveRewriter` or `fortressTypeForForeignJavaType`, but for old evidence.
- **Is it the smallest change, and does it slow anything?** The rule is asked once for each declaration, over the methods of one helper class, on both paths. It does no work that grows with the declarations of one name (P-212).
- **Has a loud failure become a quiet value?** One had become a later failure, `String[]` (finding 4), and is mended. None is quiet.
- **Is the record true?** With the corrections. I opened the cited lines of `changes.tex`: they say what the report quotes.
- **The numbers of the count and the distance** are those of the merge's tree, by the brief. My commits change no line of the checker. The rule that it asks, `NativeTypes.choose`, picks the same helper as before: only the words of one refusal changed.

## 4. What ran after the last edit of code

| | |
|---|---|
| walk: every test that names a helper, `ilkName` or a spawn, and my new ones, `harness-one.sh` | `OK (77 tests)` |
| `compiler_tests`, every test that names a helper or an `import java` | `OK (126 tests)` |
| `one_library_tests`, the same | `OK (25 tests)` |
| `other_compiler_tests` and `library_tests`, the same | `OK (21 tests)`, `OK (2 tests)` |
| `NativeTypesJUTest`, `NeighbourCompilesJUTest`, `ComponentStoreJUTest`, `TreeCheckJUTest` | `BUILD SUCCESSFUL` each |
| both libraries, compiled from empty caches, `library-build.sh` | `the tree's two libraries stand` |

A build of the committed tree printed `Caches … kept`: its stamp is that of the code that these runs had.

## 5. For the gather

The later pieces touch two files that I changed: `FortressMethodAdapter.java`, where R adds an import of `SignatureParser`, which nothing in the file uses any more, and `ForeignJava.java`, at another method. Leave R's import out, or let it stand: it does nothing.
