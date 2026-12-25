# Probe `entry`: a call knows its declaration, and one function says where the declaration's code stands

- **Question.** Probe 1 of `explorations/reviews/cleanup-batch-candidates-2026-12-24.md` (section 4): pieces 2, 3 and 9 of its section 1. The checker knows which declaration a call chose and drops it. The code generator then computes in many methods in which JVM method the declaration's code stands, and searches for the declaration again, often by text. The unboxing will give many declarations a second JVM method, so both must stand in one place first.
- **Branch.** `probe/entry`, cut from `e9d133a8ee` (climb batch 44's run 2), with `edd573470` of `main` merged once. The Java and Scala paths below are under `ProjectFortress/src/com/sun/fortress/`.

## 1. What the branch brings

| Commit | Piece | What it brings |
|---|---|---|
| `6b6decdc9` | 2, finished | The tree's field read (`FieldRef`), method call (`MethodInvocation`) and assignment to a field hold the chosen declaration as an `Overloading`: name, type, schema. |
| `5ae103e03` | 3, finished | `compiler/codegen/Entry.java`: one function takes a declaration and an instance, and says in which JVM method its code stands. The writers of methods and the arms of dispatch methods ask it. |
| `e6fdecb96` | 9, its first three steps | A reference to a function as a value, a call of a declaration that an api's cover drops, and a dispatch method's arm for an inherited method ask the entry. |
| `41c5cab3e` | | The merge of `edd573470`, with two repairs: a coercion as a value, and the body of an api's functional method. |
| `c80705d61` | 9, step 1 | A value of an overloaded name dispatches as a call of it does. |
| `a47ee9ef0` | 9, step 1 | A call over generic declarations that only their bounds tell apart runs. A generic declaration at a tuple is chosen by its elements' run-time types. |
| `aa35f09d9` | 3 and 9 | A generic declaration of another component is entered at a type that the caller declares. The commits from `e6fdecb96` to `a47ee9ef0` named that type as one of the other component's: take none of them without this one. |

**Rows closed**, each with its test in section 6: R-1489, R-1717, R-1696, R-1013, R-537, R-594, R-1088, and the half of R-1420 about different numbers of arguments.

The rest of piece 9 is a design (section 5).

**How a rung takes it.** Merge the branch, or pick its commits in this order. Pieces 2 and 3 are whole: their rungs repeat nothing, and run the gate. Piece 9's rung starts at step 4 of section 5.2.

**Beside the other probes**, tried with `git merge-tree` at `d89859dd1` (`probe/class-plan`), `29218222d` (`probe/native-node`) and `a31b3be60` (`probe/tree-check`):

- `probe/class-plan`: one conflict, in `CodeGen.java`, at the methods `genericMethodClosureName`, which this branch deletes. Take this branch's side, and make its constant `genericMethodClosureFinderSig` package-visible, since `ClassPlan` reads it. The merged code generator then compiles. The class plan's comparison was not run on the merge.
- `probe/native-node`: three conflicts, all in node visitors that the build generates (`ExprDepthFirstVisitor_void`, `ExprUpdateVisitor`, `TemplateExprDepthFirstVisitor_void`). `Fortress.ast` merges by itself, so a build writes them again. The merge was not built.
- `probe/tree-check`: none.

**What no rung repeats.** The failures of the new and promoted tests on the old code are quoted in section 6. The byte comparison and its differences are in section 7.

## 2. Piece 2: the chosen declaration in the tree

- `astgen/Fortress.ast`: `FieldRef` and `MethodInvocation` hold `Option<Overloading> overloading`. It replaces their `overloadingType` and `overloadingSchema`. An `Overloading` holds the declaration's unambiguous name, the name as written, its type and its schema, as a function call's candidates do.
- The checker writes it in `Functionals.scala` (`chosenMethod`) for a method call and for a field read, and in `Misc.scala` for an assignment to a field. The desugarer (`DesugaringVisitor.makeAccessor`) hands it on where it turns a field read or an assignment into a call of the getter or the setter.
- The code generator reads the call's type from it. It does not use the name yet: that is piece 9's step 6.

Decisions:

- **The name of a getter that the compiler made from a field**: the name that a declaration at the field's place would have (`NodeFactory.getterUnambiguousName`). The setter's is the same name with `:=` at its end, since a field has one place and two accessors. A name made from the place is what each other declaration has, so nothing new tells names apart.
- **The declaration is the one that the caller sees**: the component's own, under its plain name; or the api's, under its name with the api in front, as an imported function's name already stands in a function call. The caller is compiled against the api alone, and the export check makes the exporting component hold a method at the api's header. So the entry that the caller computes from the api's declaration exists.
- An api's method said its declaring trait but not its api. `index/Method.declaringApi` says it now.

## 3. Piece 3: the entry of a declaration

`Entry.of(declaration, place, instance)` answers the class, the name, the signature, the kind of JVM call, and each JVM parameter and the result as a `Passed`: which parameter of the declaration it is, its descriptor, and its form. The one form today is `BOX`.

- **The declaration** is an `FnNameInfo`, made from a tree node, an index entry, an object or a function expression.
- **The place** is one of four, since one declaration's code can be reached in more than one JVM method: `FUNCTION`, what a call `f(x)` reaches; `METHOD`, what a dotted call reaches in the declaring type; `BODY`, the method that holds the body; `INIT`, an object's constructor.
- **The instance** is the list of static arguments in the order of the static parameters of the entry's class: a type's first, then the declaration's own (`FnNameInfo.statics(place)`). No list means the declaration's own static parameters, as the writer of a template needs. Nothing reads a class name back to find an instance.
- **Whose names a type has.** The code generator leaves the name of a type of the compiled component plain. So a plain name in a declaration's own types belongs to the declaration's api or component, and one in a caller's static argument to the caller. `Entry.writtenIn` puts the caller's name before the second kind, and each call that hands static arguments to a declaration uses it. An inherited method's index entry already has the inheriting type's static arguments in its types, so `FnNameInfo` reads the plain names there as the inheriting component's, and only the declaring trait's name as the api's.
- `on` moves a method's entry to a receiver's class, `named` gives it another function's name (a set's), `own` gives the declaration's own method where a dispatch method takes its name, `call` writes the JVM call, and `pushClosure` pushes the function as a value.

**What a set with several members answers** (`OverloadSet.entry`):

- A set with a principal member answers that member's entry under the set's name: the dispatch method stands there.
- A type's set without a principal member has a dispatch method at the join of its members' signatures (`ForTraitOrObject.generateAnOverloadDefinitionInner`).
- A component's set without one answers nothing: it has no JVM method. A call asks for the entry of the member that it chose.
- An overloaded function as a value has one closure for each number of JVM parameters. Where there is more than one number, one object joins them (`runtimeValues/OverloadedFunction`).

**What the unboxing asks of it later** (`explorations/representation-design/01-table-and-codegen.md`, section 4), and where the answer goes:

- A new `Form`, and a second entry beside the boxed one: `Entry.unboxed()`, null where no parameter and no result is flat. It computes each `Passed` from the boxed one's, by position, so the code generator and the class loader can compute the same.
- The instance form and the static form of the design are the places `METHOD` and `BODY`.
- A call asks `entry.unboxed()` of the entry that it has. An arm of a dispatch method does the same with its member's entry.
- A closure's `apply` stays the boxed entry (`pushClosure`).

**What is deleted.** Six of the nine forms of `NamingCzar.jvmSignatureFor`. Two stay for a call's signature, made from a domain and a range: steps 5 to 7 of section 5.2 end their use. The one for a `Functional` has one caller left, `CodeGen.forwardToMember`, which is piece 10's. `OverloadSet`'s nine methods that named an arm's target. In `CodeGen`: `staticBodySig`, `nonCollidingClosureName`, `genericMethodClosureName` in five forms, and each writer's own computation. `CodeGen`, `OverloadSet`, `NamingCzar` and `FnNameInfo` together lose 843 lines by the commit, and `Entry.java` has 353.

**Different from the review's text.** `emitRttiField` and `RttiClassAndInterface` compute the signatures of factories of run-time types, which are no declaration's. They stay as they are.

## 4. Function values, covered calls and inherited arms ask the entry

These are the first steps of piece 9 (section 5.2, steps 1 to 3). They are whole and stand on the branch.

- **A function as a value** (`CodeGen.forFnRef`). A reference to one declaration pushes its entry's closure. A reference to an overloaded name takes the closure of the declaration that the receiving arrow type chooses (`declarationReceivedAt`, as before). Where no parameter of an arrow type receives it, `overloadedValue` takes the declarations that the reference's type names at each number of parameters. So `f = gg[\ZZ32\]` for two generic declarations runs (R-1489), and so does the same reference at a parameter of an arrow type (R-1717). R-1489 is repaired by the entry function alone: no other rule changed for it.
- **The function of several declarations** (`CodeGen.memberValue`) is the dispatch method that the caller's set has at the least specific of them (`OverloadSet.entryAmong`). So a value runs a more specific declaration, also of another component, as a call does (`CrossComponentDispatchValue`). Where no dispatch method stands and the declarations take the same arguments, as generic ones that only their bounds tell apart, it is the most specific one's entry (R-537). A call with static arguments goes the same way, since it calls the closure.
- **A functional method as a value inside its generic trait** gets its template at the trait's own static parameters (R-1013).
- **A value of several numbers of arguments** (the arity half of R-1420) is one object that joins the closures: a class of its own below `runtimeValues/OverloadedFunction`, which is a function at each number. Its run-time type is `ArrowRTTI.Intersection`, which is below an arrow type that one of the closures' types is below, so a call that dispatches on the value finds it.
- **A call, a closure and an arm of a declaration that the api's cover drops** ask one method, `entryAboveCovered`. It replaces `coveredApiCallTarget`, `coveredApiGenericCallTarget`, `callGenericCover`, `declarationAt` and the two callbacks of `OverloadSet.CallTargets`.
- **An arm for an inherited method of another component's trait.** A method in an api's index now stands in that api, whichever component asks (`FnNameInfo`'s constructor from an index entry). The dispatch method's arm named the trait by the component being compiled, and a call that must run the inherited method died with `NoClassDefFoundError` (R-1696). The table's owner, the closure's class and the receiver's run-time type all come from the entry now. The review gave this row to piece 10. Its repair needs nothing of the plan of a class.

**Not repaired: R-1421**, though the brief names it beside R-1489. A captured variable of an intersection type dies because the closure class's constructor has a parameter of the JVM type `Intersection⟦…⟧`, a class that nothing makes. The declaration's entry is right there. The repair is one rule: the JVM type of an intersection is `Object`, as a union's is, and the type stays in the method's name. `intersection-erasure.patch` beside this report makes it, in four files of pieces 5 and 10 (`runtimeSystem/Naming`, `InstantiatingClassloader`, `codegen/CodeGenClassWriter`, `ManglingMethodVisitor`). With the patch, `XXXOverloadedFnValueCaptured` prints PASS, and so do an overloaded function in a top-level variable (`TopOv.fss` beside this report) and a captured variable of a union type (`UnCap.fss`), which dies today too. It was tried on these programs and no more. Neither library has a method with an intersection in its signature; the one library has 83 signatures with a union, so its class files are what the rung must compare. `XXXOverloadedFnValueReturned`, `XXXIntersectionClosureResult` and `XXXTypecaseNameTupleIntersection` still die with it.

## 5. Piece 9: the design

### 5.1 The one path

A call holds its `Overloading`. From it the code generator goes in three steps, each in one method:

1. **From the name to the declaration.** The unambiguous name is the declaration's place, with the api in front for an api's. A function is found in the component's or the api's `functions()` (`CodeGen.declared`). A method is found in the index of the trait or object that the arrow's `MethodInfo` names as self's type, by `Method.nameAtCalls`. No search by text, by arity or by schema is left.
2. **From the declaration to the entry.** `Entry.of(declaration, place, instance)`. For a function the instance is self's type's static arguments, then the call's. For a dotted call it is self's type's static arguments, as the arrow's `MethodInfo` has them.
3. **From the entry to the instruction.** The call casts the receiver to the entry's owner, passes the arguments as `entry.parameters` says, and calls. Where the set of the component holds the member, the entry takes the set's name (`named`).

**The evidence that the path gives today's calls.** A copy of the code generator computed the entry beside each call that it wrote, and compared owner, name, parameters and result. It did so for each function call and dotted call of both libraries that did not turn yet:

| Library | Calls | Of a Java function | The entry is today's call | No declaration found by the name | The entry has another name |
|---|---|---|---|---|---|
| prelude | 1,555 | 757 | 788 | 10 | 0 |
| one | 7,427 | 1,273 | 6,044 | 107 | 3 |

The 117 without a declaration are 114 coercions and 3 calls of the constructor `Writer`, whose names other declarations share (step 4 below). The 3 with another name are calls of `generate` on an object of `RangeInternals.fss` (lines 1405, 1591, 1613). Today they name the finder at the overridden method's bound, `Object`, which is a bridge to the object's own method at `ZZ32`. The entry names the own method at once. Step 6 changes these three calls and must say so.

### 5.2 The steps of the rung, in order

Each step leaves the class files of both libraries as they are, but for the rows that it closes, and is a commit of its own. "Asks" names the one thing that replaces the search.

| Step | What turns | What it asks | What goes | Rows that close, with their tests |
|---|---|---|---|---|
| 1, done | A function as a value (`forFnRef`) | `declared(x)`, then `calledEntry(f, args).pushClosure`; an overloaded one, the set's members at each number of parameters | `declarationAt`, `DeclaredValue`, `overloadedValueArity`; `OverloadSet`'s family on intersections (`getSignature`, `getArrow`, `actuallyOverloaded`, `matchingCount`, `getParamType`), `templateSchema`, `templateFieldDesc` | R-1489 `OverloadedGenericFnValue`; R-1717 `WrittenReferenceOverloadedGeneric`; R-1420's arity half `OverloadedFnValueArities`; R-1013 `FunctionalMethodValueGenericTraitCompiled`; R-537 `GenericBoundsMeet` |
| 2, done | A call, a closure and an arm of a declaration that the api's cover drops | `entryAboveCovered(f)` | `coveredApiCallTarget`, `coveredApiGenericCallTarget`, `callGenericCover`, `arrowAt`, `resolveMethodAndSignature`, one of `CallTargets`' two callbacks | none |
| 3, done | An arm for an inherited method of another component's trait | the entry in the trait's own api | `generateClosureTableOwner`'s own name | R-1696 `OverloadedImportedMethod` |
| 3b | An arm for an inherited declaration with static parameters, of a trait that has static parameters too | The original declaration (`Method.originalMethod`) at the static arguments that the inheriting type gives the trait. All three sites of R-1354 answer from it: the table's owner and name (`METHOD`), the template (`BODY`), and the run-time types to load: the method's own from the inference, the trait's from its arguments (`generateRTTIfromStaticType`, and the inferred ones for the inheriting type's own parameters) | the inheriting type's static parameters in the place of the trait's (`instantiateTraitStaticParameters`' first argument) | R-1354 `XXXInheritedGenericBesidePlainMethod` |
| 4 | The tree keeps the choice of a function call | `FunctionalRef` gets `Option<Overloading> overloading` in place of `overloadingType` and `overloadingSchema`, as `MethodInvocation` has. `STypesUtil.rewriteApplicand` has the winner in hand (`candidates.head`) and drops its name. `OverloadRewriteVisitor` keeps it when it names the set. `CoercionLifter` gives each coercion its place as its name, and `Constructor.unambiguousName` answers the object's place. A functional method's candidate carries its index entry | The checker's search for a functional method by its span (`DeclarationChoice.selfDeclaration`, its second case) | none by itself; step 9 needs it for R-1257 |
| 5 | A function call (`forFunctionalRef`, `callStaticSingleOrOverloaded`) and the call at an opened size (`openedSizeCall`) | `calledEntry(chosen, args)`; where the component has a set that holds the chosen member, the set's entry | `genericTemplate`, `receiverOfTemplate`, `templateStaticArgs`, `schemaStaticParamCount`, `parameterCounts`; the "amazing hack" for an operator named by an `opr` argument, since the entry has the declaration's own name; `functionalRefToPackageClassAndMethod` but its Java half, which piece 7 replaces | R-1572 (a prefix operator by an `opr` parameter: the entry's name is the declaration's, `opr PRE`, fixity included); program `SkPrefixOnly` in `explorations/compile-ladder/rung-checker-operator-parameter-refusals/SKEPTIC.md`. R-867's function, `XXXWhereVariableCallCompiled`, if `FnNameInfo.statics` ends with the variables that the declaration's own where clause introduces: the call has their arguments, and the template has no parameter for them |
| 6 | A dotted call (`forMethodInvocation`), a field read and an assignment, which the desugarer made dotted calls | `Entry.of(chosen, METHOD, self type's arguments)`: its `name` is the finder's, its `parameters` say whether a tuple travels as one value, its owner is the type to which the receiver is cast | `genericMethodFinderName`, `genericMethodTakesOneParameter`, `callTakesTupleBoxed`, `paramTypeAtInstance`'s use there, `intersectionMethodOwner`, `methodOwner`, and `typeVariableMethodOwner` but its where-clause part | R-1498, program `explorations/reviews/jvm-name-collisions-2026-12-17/probes/ChkTraitBodyOne.fss`: a dotted method named as a value inside its trait is the closure of the entry's `BODY`, with self bound |
| 7 | A call under a type assumption (`asif`): `emitBodyGivenBy`, `assumedReceiverCall`, `assumedArgumentsCall`, `partiallyAssumedCall` | `Entry.of(chosen at the assumed type, BODY, args)`. The assumed trait can declare the method abstractly again: then the nearest body above it is asked, as `hasBodyInItsTrait` finds it today | `memberWithSignature`, `topLevelOverloadSet`, the comparison of `callParams` | none; `AsTup.fss` beside this report, which is refused today, should compile by it |
| 8 | A varargs call (`varargsCallDispatches`, `emitVarargsArray`) | the set at the call's number of arguments, else the declaration's entry | `varargsCallDispatches`' own `partitionByArgCount` | R-1308 `one_library_tests/XXXOneLibraryCrossComponentVarargsReach`, if the caller writes a set with the varargs member at that number |
| 9 | Sets without a principal member, and calls with written static arguments | A component's set without one writes its dispatch method at the join of its members, as a type's set does. `Overloading` says whether the call wrote its static arguments, and the rewriter leaves the plain members out of such a call's set | `overloadedValue`'s refusal for no principal member, and its rule for the most specific one | R-1574 (program in the row), R-1257 `XXXStaticArgsPlainBesideGenericCompiled` and `XXXDottedStaticArgsPlainBesideGenericCompiled` |
| 10 | The class loader's guess (`MethodInstantiater`, the branch on `INVOKEINTERFACE`) | nothing, but where the owner is a static parameter | the guess for other owners | none |

The order: 3b stands alone. 4 comes first of the others, since 5 needs the name. 5 and 6 are independent after it. 7 and 8 use both. 9 comes after piece 10 or before it, but not beside it, since both edit `OverloadSet.generateAnOverloadDefinition`. 10 is last.

### 5.3 What the design settles

- **`MethodInstantiater`'s guess stays, and gets smaller.** The guess turns an `INVOKEINTERFACE` into `INVOKEVIRTUAL` or `INVOKESTATIC` where the owner turns out to be an object or a union. All 6,553 interface calls in the two libraries' jars at `e9d133a8ee` have an arrow or tuple type (2,390), a generic trait (1,607) or a plain trait (2,556) as their owner, never a bare static parameter, a union or a generic object. But `edd573470` brought a call through a type variable's own class (`forMethodInvocation`, `receiverVariable`), whose owner is the static parameter. There the loader alone knows whether the instance is a trait, an object or a union. So the guess serves this one form. The rung narrows it to an owner that is a static parameter, and refuses any other owner that turns out to be no interface.
- **A type's coercions share one name** (`coerce❓ZZ32`), so step 1 cannot find a coercion by name alone. The reference's schema tells them apart (`genericTemplate`'s last branch). So does an object's constructor: it goes by its type's name, which a function `Writer(fileName)` beside `object Writer(…)` has too. Step 4 gives both their place as their unambiguous name, as every other declaration has, and that branch goes.
- **Two entries under one name.** `f(p: (ZZ32, String))` and `f(x: ZZ32, y: String)` have the same JVM parameters. The checker refuses the pair, since no call tells them apart. Where a tuple parameter and its elements differ in type, the two are different numbers of parameters of one JVM number, and an overloaded value of both is still refused (section 4).

## 6. The tests, and how they fail on the old code

Each new or promoted test was run through the harness on a base build (`old-fortress.sh … junit`). All stand in `ProjectFortress/compiler_tests`.

| Test | What it holds | On the old code |
|---|---|---|
| `GenericFunctionalMethodSelfSecond` (was `XXX…`) | R-594 | `NoSuchMethodError: 'java.lang.Object GenericFunctionalMethodSelfSecond$Shape.\=tag…(long, java.lang.String)'` |
| `OverloadedGenericMethodTuple` | overloaded generic methods, one of whose parameters is a tuple | `ClassCastException: class OverloadedGenericMethodTuple…=Obj…two… cannot be cast to class =Arrow…Tuple…` |
| `OverloadedGenericFnValue` | R-1489 | `Unable to read serialized data for OverloadedGenericFnValue…gg{…}…Intersection…Arrow…` |
| `OverloadedImportedMethod`, with `OverloadedImportedMethodApi` | R-1696 | `ClassNotFoundException: … OverloadedImportedMethod$Base$DefaultTraitMethods` |
| `OverloadedFnValueArities` (was `XXX…`) | R-1420, the numbers of arguments | the link is refused: "Can't compile an overloaded function as a value that no arrow type receives yet …" |
| `WrittenReferenceOverloadedGeneric` (was `XXX…`) | R-1717 | `Unable to read serialized data for WrittenReferenceOverloadedGeneric…pick{…}…Intersection…Arrow…` |
| `FunctionalMethodValueGenericTraitCompiled` (was `XXX…`) | R-1013 | `NoSuchMethodError: '…FZZ32 FunctionalMethodValueGenericTraitCompiled.fm(…$\=Tr…, …FZZ32)'` |
| `GenericBoundsMeet` (was `XXX…`) | R-537 | `Unable to read serialized data for GenericBoundsMeet…sort{…}…Intersection…Arrow…` |
| `GenericTupleElementDispatch` | a generic declaration that takes a tuple is chosen by its elements' run-time types | "FAIL:  Any =/= ZZ32; a function beside one of Any" |
| `ImportedGenericAtOwnType`, with `ImportedGenericAtOwnTypeApi` | a generic function, an overloaded one as a value, an inherited method and a type assumption, of another component, at a type that the program declares | the compile: "Can't find the body that ImportedGenericAtOwnTypeApi.Base[\Own\] gives m at (LImportedGenericAtOwnType$Own;)"; without the type assumption, the run: `Unable to read serialized data for ImportedGenericAtOwnType…pick{…}…Intersection…` |
| `AsIfGenericTraitParamCompiled` (was `XXX…`) | R-1088 | the compile: "Can't find the body that Tagged[\String\] gives stamp at (Lfortress/CompilerBuiltin$String;)" |
| `CrossComponentDispatchValue` | a value of a name of two components runs the other one's more specific declaration, as a call does | "FAIL:  left =/= both; the value at S -> LeftResult, called at V" |

`ChosenDeclarationJUTest` (piece 2) and `codegen/EntryJUTest` (piece 3) are JUnit tests of the Java classes. `EntryJUTest` compares what `Entry.of` answers with the methods in the class files of a compiled program.

**Each promoted test's `…Link.test` file** is gone: it named the old `XXX` program. `one_library_tests/XXXOneLibraryVarargsGenericOverloaded.test` expects another message (R-1228, section 8.1).

## 7. What was compared

- **Class files.** The last commit's build compiles both libraries to the class files of `/home/user/fortress-base-main` (`edd573470`): prelude, 583 compared, 0 differ; one library, 3,497 compared, 0 differ (`library-same.py`).
- **Byte oracle.** Piece 2, against `e9d133a8ee`: "TOTAL jars 339, entries 33994, classes 26367, jars differing 0". The whole branch, against `edd573470`: "TOTAL jars 339, entries 33994, classes 26367, jars differing 6", with each program of the set compiled and passing. All six have one cause, R-1696's repair:
  - The program jars `FlatArrays.jar`, `FlatArrays2.jar` and `ArrayAlgebra.jar` differ in four classes: the dispatch methods of `mul` in the object `Diag` of each, and in `Select` of `ArrayAlgebra`. The three `expanded.jar` differ in the five classes that the loader makes from these four.
  - In each, the arm of the inherited `mul` now names `fortress/FortressLibrary$Matrix`, where the base names `FlatArrays$Matrix`, `FlatArrays2$Matrix` or `ArrayAlgebra$Matrix`, classes that nothing makes. The names stand in the type test, the getters of its static arguments, the table and the template. Nothing else differs.
  - R-1696's row names this arm of `Diag`, and says that no call reaches it. It still gives the trait's static parameters the inheriting object's (R-1354).
  - An earlier run, at `a47ee9ef0`, showed `CC64MandelbrotStored` dying with `NoClassDefFoundError: fortress/FortressLibrary$CC64$RTTIc`. `aa35f09d9` repairs that defect of this branch.
- **Class check** (`link-check.sh`), both libraries: "new: none" for each.
- **The checker** (piece 2): the count stage gives a total of 0 and the distance is the same as before. Both ran again at `aa35f09d9`, after the merge: the same tables, count total 0, distance total 0.
- **Tests**: the new and promoted tests, and each test of the two folders that uses a changed mechanism: `compiler_tests` OK (414 tests); `one_library_tests` with `FORTRESS_LIBRARY=one` OK (414 tests); `EntryJUTest` OK (9 tests); `ChosenDeclarationJUTest` OK (1 test). No whole suite and no gate ran.
- **Expected failures**, at the code of `aa35f09d9`: every `.test` of `compiler_tests` and `one_library_tests` whose name or program has `XXX` has run. `other_compiler_tests` has none. The ones that the lists above lack ran on their own: `compiler_tests`, 538 run, 1 failure; `one_library_tests` with `FORTRESS_LIBRARY=one`, OK (30 tests). The one failure was `XXXAsIfGenericTraitParamCompiled`, whose program now compiles and runs. It is promoted, and passes through the harness.

## 8. For the coordinator

### 8.1 Rows

**Closed**, by the tests of section 6: R-1489, R-1717, R-1696, R-1013, R-537, R-594, R-1088.

- R-1696 was given to piece 10 (`probe/class-plan`) by the review. `link-check/programs/GenericOverloadOfImported.fss` passes on this branch.
- **Closed without a row**, a silent wrong choice: an arm with static parameters tested a tuple's elements by the types at which the tuple was made. With `p: (ZZ32, Object) = (1, 3)`, `one(p)` ran `one(x: Any)` beside `one[\T extends Any\](x: (T, ZZ32))`, and walk runs the other. A generic method whose one parameter is a tuple died with a `ClassCastException`. An element's type `Any` died with `NoSuchFieldError: Class fortress.AnyType$Any does not have member field 'RTTI RTTI'`. The arm now tests each element whose type names no static parameter on the element itself (`OverloadSet.TypeStructure.emitPlainElementsInstanceOf`). The other elements are read from the tuple's class as before: to infer from their own run-time types would bring R-1437 into the equality of pairs. Class files of the libraries stay the same. Test `GenericTupleElementDispatch`.
- R-1088: the body's signature is now its entry's at the static arguments of the assumed trait (`CodeGen.traitBody`), so it agrees with the call's. The row's other forms run as walk does too: the dotted call, an imported trait at a type that the program declares (`ImportedGenericAtOwnType`), and the prelude's `Equality[\T\]`. What stays refused is a tuple type as the static argument (new row 2 below).
- R-537's text says that the call names the set's template at the members' intersection. That name is gone.

**Smaller:**

- R-1420: the half about different numbers of arguments is closed. A generic or a varargs declaration beside another is still refused, with the message "Can't compile this reference to an overloaded function yet: …".
- R-1228: the code generator says "Can't compile a varargs declaration with static parameters yet beside another declaration of its name of as many parameters" in place of an `OptionUnwrapException`. Without this refusal, it would now write a class that the JVM refuses.
- R-1354: its three sites are section 5.2, step 3b. The failure is also there where the inheriting object has no static parameters: `g[\U\](x: Own, y: U)` in `object Sub2 extends Base[\Mark\]` beside `Base`'s `g[\U\](x: T, y: U)`, called at another `Mark`: `NoClassDefFoundError: …$Base$DefaultTraitMethods`, on the base and on this branch. So R-1696 is closed for a plain trait, and for a generic one whose static parameters are the inheriting type's own, in order.
- R-1437 has one more form: `f7[\T extends Any\](x: (ZZ32, (T, ZZ32)))` beside `f7(x: Any)` runs the plain one for `a: (ZZ32, Any) = (1, (2, 3))`, and walk the generic one. The arm reads an element whose type names a static parameter from the tuple's class.
- R-724: two functional methods with static parameters in one type crash the compiler the same way, `fo[\T extends Any\](self, x: T, y: Any)` beside `fo[\T extends Any\](self, x: T, y: ZZ32)`. The row knows only one beside a plain one.
- R-1574: `g = pick`, for `pick(x: ZZ32)` beside `pick(x: String)`, is refused by the compiler now, with the same message. It died at run time before.

**Open, with what closes them:** R-1572, R-867's function (section 5.2, step 5); R-1498 (step 6); R-1308 (step 8); R-1257, R-1574 (step 9); R-1421 (the patch). R-1422, R-1719, R-559, R-1055 and R-1035 need something else than the entry: a cast of a function's result at its declared type, the class of an intersection as a static argument, the tuple field of an object, and a closure for an api's arrow declaration.

**New rows, as drafts:**

1. Compiled, a captured variable of a union type dies at the closure's constructor: `NoSuchMethodError: 'void UnCap$\=fn@10\!9-12\!4.<init>(java.lang.Object)'`, for `u = if b then 1 else "a" end` and `c = fn (y: ZZ32): () => pr(u)`. Walk prints 1. Program `UnCap.fss` beside this report. The class writer writes the constructor at the union's own name, and the call erases it to `Object`. `intersection-erasure.patch` closes it. Sibling: R-1421.
2. Compiled, a call under a type assumption at an instance whose static argument is a tuple type is refused: "Can't find the body that A[\(ZZ32, ZZ32)\] gives m at (…FZZ32;…FZZ32;)". Walk prints A. Program `AsTup.fss` beside this report. `emitBodyGivenBy` compares JVM parameters, and a parameter of type `T` is one, where the call's tuple is two. Section 5.2, step 7, closes it.
3. Compiled, a call of an `if` whose value is an overloaded function dies: `IncompatibleClassChangeError`, for `k(x: ZZ32)` beside `k(x: Any)`, `f = k` and `(if true then f else f end)(1)`. Walk prints the first's result. The closure is a function of `Any`, and the call asks the interface of a function of `ZZ32`. Siblings: R-1422, R-1719.

### 8.2 Corrections of the record

- **The review of 2026-12-24, piece 3**, counts `emitRttiField` and `RttiClassAndInterface` among the writers of declarations. They compute the signatures of factories of run-time types.
- **The review, probe 1**, asks whether `MethodInstantiater`'s guess can go. Not whole, since `edd573470` (section 5.3).
- **R-1421's text**: the cause is the JVM type of an intersection, not the search for the declaration (section 4).
- **F-473** says that `forFnRef` names a value's declaration in the component or api that declares it. It is now the dispatch method of the caller's set where one stands (`CodeGen.memberValue`).

### 8.3 Decisions

Each is argued where the section says. The curator can overturn them.

1. An accessor's name is its field's place, `:=` at the setter's end (section 2).
2. The declaration is the one that the caller sees: the api's for an imported one (section 2).
3. The instance is told as the list of static arguments, never read back from a name (section 3).
4. A set answers its principal member's entry under its own name. A component's set without one has no entry, and its members have theirs (sections 3 and 4).
5. The loader's guess stays for an owner that is a static parameter (section 5.3).
6. An overloaded function of several numbers of arguments is one object with a closure for each number (section 4). The other way, a closure class that has every method itself, would need a second writer of dispatch methods.
7. R-1421's repair is a patch beside this report and no commit, since its files are pieces 5's and 10's.

**Not taken**: none waits for the curator.

### 8.4 For a skill

- `tests-running.md`: a `.test` that only runs needs its `…Link.test` in the same `junit.sh` call. Without it, the run dies with `ClassNotFoundException: … Resource not found : X.class`, which is no defect.
- `tests-writing.md`, on promoting an expected failure: search for the program's name in every `.test` of the folder. The link half often stands in a file named without `XXX`.
- `tests-running.md`: after a change of the code generator, run every expected failure of the compiled test folders, not only those that seem near: `git ls-files 'ProjectFortress/*_tests/XXX*.test'`, with the link halves that `grep -l XXX` finds, in one JVM. 538 of them took 41 seconds here, and one that this change had repaired was missing from the list of near tests.
- `compiler.md`, "Testing an edit here": after an edit that names a declaration of another component, run a program that uses that component's generic declarations at a type of its own (`ImportedGenericAtOwnType`). Both libraries and 825 steps of compiled tests passed while this was broken. The byte oracle's `CC64MandelbrotStored` showed it.
- The same place: equal class files of both libraries do not show that a call of an overloaded name still dispatches across components. The libraries have few such calls. After an edit of a call, a reference or a set, run the `CrossComponentDispatch*` tests and each `XXX` test that runs.

### 8.5 The team's code that went

- `NamingCzar`'s `oMangle` in `OverloadSet` answered its argument. Its idea, an overloaded name's own mangling, lives in `NamingCzar.ownName`.
- `CodeGen.paramCount` is written and no longer read by the code that this branch turned. Piece 4 deletes it.
