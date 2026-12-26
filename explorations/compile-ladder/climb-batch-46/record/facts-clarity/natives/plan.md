<!-- The plan of the chunk "natives" (9 entries of FACTS) of the clarity workflow's re-sort mode (tools/record-clarity/resort.md): the entries that climb batch 46 wrote new or rewrote whole, and with them those from beside the batches that no pass had taken. By the coordinator's clone, 2026-12-26, at `a390230655`; review-queue item 724. -->

# The plan of the chunk "natives": native operations, and what the run time makes and names

**Why this run.** The batch's record writer brought these entries in line with what the batch built. The curator wants every new or reworded entry put through this one process, "so that they don't contain what they do not need to contain. They point to reports where they need to". They "mustn't contain things that go easily out of date. They must be evergreen." So the processor, the boot time, the load, the JDK's build, flags, counts to the unit and line numbers stand in the report that the entry names. The entry keeps the claim, its limits, and one size of an effect where a decision turns on it. A measurement stays as the measurement of the commit that it was taken at.

**What the run is for, beside the entries.** Each sentence is read at its source: the code of `main` as it stands, the rung's `REPORT.md` and `SKEPTIC.md`, and the entry or the row that it names, in its text of today. The assessment says for each entry whether a sentence would have a reader act or decide wrongly, and gives it with the words of its source.

**What a decision takes from an entry stays in it,** with its conditions. POSITIONS itself does not change here.

**The map does not know these entries.** The sorting map of 2026-12-02 and the checks of 2026-11-24 were made before them. This plan stands in their place. It gives no fate for a single claim: nobody has read these entries at their sources yet. The test of `resort.md` decides each. A fact whose gap is closed, and which says only that something works now, stays only if a worker or the planner would do something wrong without it. If all of an entry fails that test, it is removed, and its history keeps it.

## Receivers and givers outside the chunk

None. The chunks `dispatch`, `natives` and `check` run side by side, and no claim crosses from one into another by this plan. If an entry of one belongs with an entry of another, say it in `proposals.md` and leave both. On the same morning 16 other entries get a new text (F-443, F-444, F-489, F-491, F-497, F-498, F-502, F-519, F-536, F-537, F-538, F-589, F-592, F-599, F-634, F-646): look at an entry that one of these points to in `FACTS.md`, not in a copy.

## The entries

- F-666: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-298: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-299: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-308: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-322: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-670: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-671: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-674: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-675: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.

### F-666
- The plan's line: F-666 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. One table, `compiler/NativeTypes.java`, sets each Java type that crosses against its Fortress types, and one rule in it, `NativeTypes.choose`, says which helper fits a declaration, on both paths.
C2. The table has one list of rows for each of the two libraries.
C3. A row is a Java type and a Fortress type with its api, where it holds, and how the compiled run time takes the Java value out of the Fortress value and makes the Fortress value of it.
C4. A helper fits where a row sets each argument's declared type against the helper's Java parameter type, and the declared result against its Java result type; the compiled path also takes a declared result above the row's type, as `Number` over an `int`, which walk refuses (R-1807).
C5. Of the overloads that fit, the one that takes the least is the declaration's.
C6. No coercion takes part: `f(x: ZZ32): ZZ64` over a helper's `long` is refused.
C7. Two Fortress types of one Java type stay two: a helper over `int` fits a declaration over `ZZ32` and one over `NN32`, and which of the two it computes is the binding's own claim (F-308).
C8. A Java `Object`, or the interface of `Any`, takes an argument of every type, and as a result fits `Any`, or a type parameter, with the cast that the declaration vouches for.
C9. A row is matched by the type's name and api at any static arguments, on both paths.
C10. Who reads the table: the checker, walk (F-299), `import java`, which reads each Java type at one row, the writer of the wrappers, the code generator and the publisher of facts.
C11. So a type that a helper is to take gets a row there, and nothing anywhere else on the compiled path; walk also needs the Java type in `StaticNativeApp`'s `carried`, `unbox` and `box`.
C12. Tests: `compiler/NativeTypesJUTest`, `compiler_tests/XXXNativeHelperCoercedArgumentCompiled`, `XXXNativeHelperMisfitCompiled`, `XXXNativeHelperMisfitAtAnyCompiled`, `NativeHelperOverloadedNN32Compiled`, `JavaImportBoxedCompiled`, `JavaImportArrayCompiled`, `one_library_tests/XXXJavaImportArrayOneLibrary`, `one_library_tests/NativeHelperElementTypeCompiled`, `NativeHelperFlatStringResultCompiled`.
C13. Detail: `perf-probes/native-node/REPORT.md`, "4. Decisions of piece 7".
~~~

### F-298
- The plan's line: F-298 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. A body `builtinPrimitive("…")` whose string names a helper of `nativeHelpers/` is a node of the syntax tree, `NativeOperation`, from the first desugaring to the end, on both paths.
C2. It builds P-58, every native binding a `builtinPrimitive` call naming a static helper.
C3. The first desugaring runs before names are bound and makes the node (`compiler/desugarer/PreDisambiguationDesugaringVisitor.java`, `withNativeOperation`) at every declaration with such a body: a function, a method, a getter, an operator, a coercion, a function local to a block, a method or a field's initial value, and a method of an object expression, also in a component that imports a grammar.
C4. The node holds the string and, as arguments, the declaration's parameters, `self` first in a method; a coercion and a local function have none.
C5. The type checker (`scala_src/typechecker/impls/Natives.scala`) finds the helper at the declared types by the one rule of `NativeTypes` (F-666) and writes it into the node as a `NativeHelper`: class, method, descriptor and the Fortress types of its parameters and its result.
C6. The code generator writes the call from that (`CodeGen.forNativeOperation`; F-301).
C7. Static errors at the body: a string under the package that names no public static method, 'builtinPrimitive names no static helper: …'; a declared type that no Java type carries, a varargs parameter's among them; a helper with no overload that fits, whose overloads the message gives.
C8. A string outside the package, as a glue class of walk's, stays a call of `builtinPrimitive`: a compile refuses it, and in walk's world, as in the count and distance stages, the checker types it at the declared result type against no Java signature.
C9. `fortress parse` and `fortress api` leave the body as it is written, so they pass a misspelt helper.
C10. Limits: no object expression compiles (R-375); a helper beside a public method of a type that no row holds stops the compile after the checker (R-368).
C11. Tests: `compiler_tests/NativeHelperBindingCompiled`, `NativeHelperLocalFunctionCompiled`, `one_library_tests/GrammarNativeHelperUse`, `compiler_tests/XXXNativeHelperMisfitCompiled`, `XXXNativeHelperMisspeltCompiled`, `XXXNativeHelperOutsidePackageCompiled`, `XXXNativeHelperVarargsCompiled`, `XXXNativeHelperCoercionCompiled`; `NeighbourCompilesJUTest.testTheParseAfterACompile` for `parse`.
C12. Detail: `perf-probes/native-node/REPORT.md`, "4. Decisions of piece 7"; `compile-ladder/rung-native-operation-node/REPORT.md`, "5. What my own programs found".
~~~

### F-299
- The plan's line: F-299 · as the test finds.
- Decisions that cite it: P-169.
- Its claims, word for word (C1 is the opening):

~~~
C1. Walk loads the helper that a `NativeOperation` names beside its glue classes, by the compiled path's own rule at the types that the declaration names.
C2. It builds P-58; F-298 gives the node.
C3. Walk has no static types, so its loader (`interpreter/glue/StaticNativeApp.java`, `choose`) asks `NativeTypes.choose` when it makes the declaration's closure, and only for the Java types whose values walk makes itself (`carried`).
C4. It reads each declared type by its name and its api, which walk's tree holds in the name of an imported type; a name without an api is a type of the component in which the declaration stands (`LanguageTypes.component`), and `self` is a type of the component that declares it.
C5. It reads the parameters from the declaration's header, since walk's own desugaring renames `self` in a body.
C6. It refuses at load, in the compiled path's words, a string that names no helper, a declared type that no Java type carries, a parameter declared `String` and `self`'s type among them, and a helper with no overload that fits.
C7. So a program's own type of a row's name is none of the library's: `FlatString`, or `ZZ8` in a program that leaves the library's out, `import FortressBuiltin.{...} except { ZZ8 }`.
C8. A helper's raise of `fortress.<Api>$<Name>` is the library's `<Name>`.
C9. For 15 names walk runs its own operations and loads no helper: eight by the table `OWN_OPERATIONS` of `interpreter/glue/NativeApp.java` (F-328, F-335), and `arrayOps`' seven by one rule (F-333).
C10. The rule is asked for these too, at every row of the table, so that a binding that does not fit is refused; and each can be the body of a function, a dotted method, a getter or a functional method (`StaticNativeApp`, `own`).
C11. Departures of the loader: R-864, R-928, R-846, R-1806, R-1807.
C12. Tests: `tests/NativeHelperBindingWalk`, `NativeHelperLocalFunctionWalk`, `NativeHelperRaiseWalk`, `ZZ32DivisionByZeroWalk`, `NativeHelperFamilyZZ32Walk`, `NativeHelperCarriedSelfFlatStringWalk`, and the refusals `NativeHelperMisspeltWalk`, `NativeHelperMisfitWalk`, `NativeHelperUncarriedWalk`, `NativeHelperUncarriedSelf*Walk`, `NativeHelperNonFlatStringWalk`, `NativeHelperCoercionWalk`, `NativeHelperOwnJavaStringWalk`, `NativeHelperOwnFlatStringWalk`, `NativeHelperOwnFlatStringResultWalk`, `NativeHelperOwnZZ8ResultWalk`, `NativeHelperOwnZZ8SelfWalk`, `NativeHelperOwnOperationMisfitWalk`, `ArrayOpsMisspeltWalk`; `NativeHelperOwnOperationFormsWalk`; the entries of the other families name their own tests.
C13. Detail: `compile-ladder/rung-native-operation-node/REPORT.md`, "5. What my own programs found", and `compile-ladder/rung-native-operation-node/SKEPTIC.md`; `compile-ladder/rung-natives-walk/REPORT.md`, "What changed and why"; `compile-ladder/rung-natives-self/REPORT.md`, "What changed and why".
~~~

### F-308
- The plan's line: F-308 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. On the compiled path a value of `NN32`, `NN64`, `Char`, `ZZ8`, `ZZ16`, `NN8` or `NN16` reaches a helper's Java `int` or `long`, and leaves it, through one of fourteen transfer helpers.
C2. The wrapper class has one method for each Java method, at the types at which an `import java` reads it, `ZZ32` and `ZZ64`.
C3. So where a declaration gives one of the seven types, `CodeGen.forNativeOperation` calls the type's transfer around the wrapper.
C4. The row of `NativeTypes` names the two transfers of its type, and it is found by the declared type with its api.
C5. An overloaded helper gets them as any other, and a program's own type of a library type's name gets none, since no Java type carries it.
C6. Walk needs no transfer.
C7. The transfers are identities, and the checker sets types and not values against each other, so it passes whatever the helper computes: a binding over `NN32` to the signed `simpleIntArith.intLT` compiles and answers `true` for 2^31 < 1, as walk does.
C8. Tests: `compiler_tests/NativeHelperTransferCompiled`, `NativeHelperOverloadedNN32Compiled`, `XXXNativeHelperOwnCharCompiled`, `NativeTypesJUTest.testTheTransfersAreThere`, and the family guards `NativeHelperFamilyNN32Compiled`, `one_library_tests/NativeHelperFamilyNN64Compiled`, `compiler_tests/NativeHelperFamilyCharCompiled` and `NativeHelperFamilyUnsignedCompiled`.
C9. Detail: `perf-probes/native-node/REPORT.md`, sections 4 and 5; `compile-ladder/rung-natives-hard/SKEPTIC.md`, "The failure mode".
~~~

### F-322
- The plan's line: F-322 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. Both paths refuse a helper parameter declared `String` against the one library, and take one declared `FlatString`.
C2. A `String` that is not flat holds no Java `String`.
C3. So the row that sets a Java `String` against the one library's `String` holds at a result alone, and the row of `FlatString` at a parameter and a result (`compiler/NativeTypes.java`).
C4. A binding that takes any string has an overload over `FlatString` that names the helper, and one over `String` that flattens its argument.
C5. Tests: `one_library_tests/XXXNativeHelperStringParameterCompiled`, `tests/NativeHelperNonFlatStringWalk`, `NativeTypesJUTest.testAParameterOfTypeStringIsNotCarried`.
C6. Detail: `compile-ladder/rung-native-operation-node/REPORT.md`, "5. What my own programs found".
~~~

### F-670
- The plan's line: F-670 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. The run time of a compiled program names no class of the compiler, the checker or the syntax tree.
C2. What both sides use stands in `runtimeSystem/`: the writers `ManglingClassWriter` and `ManglingMethodVisitor`, the reader `SignatureParser`, the springboard's name `Naming.SPRINGBOARD_NAME`; the choice of the library is read from `repository/ProjectProperties`.
C3. A program compiled against the one library loads 1,659 classes before its first line where it loaded 2,723, and none of the tree where it loaded 1,024; against the prelude it never loaded one.
C4. The choice a later worker or planner would get wrong: to have the class loader or a run-time class read a table of the compiler's.
C5. What a running program needs goes to `runtimeSystem/`, `compiler/runtimeValues/`, `nativeHelpers/`, `useful/` or `numerics/`, and names nothing else of this tree but `ProjectProperties`.
C6. Limits: the test reads names in class files, those in strings among them, and cannot see one that is put together at run time from parts; none of the run time's calls of `Class.forName` and `loadClass` puts a name of the compiler together, by reading.
C7. Test: `runtimeSystem/RunTimeAloneJUTest`, which refuses a use as "X uses Y".
C8. Detail: `compile-ladder/rung-run-time-alone/REPORT.md`, "2. What changed"; `perf-probes/runtime-alone/REPORT.md`, "2. How many classes a program loads".
~~~

### F-671
- The plan's line: F-671 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. The class of an instance is made by one function, `Stamping.stamp`, from the template's class file, its static parameters, the static arguments and the files of the classes that it names; it loads no class and needs no class loader.
C2. The loader, `InstantiatingClassloader`, answers its questions about other classes' files (`Stamping.ClassFiles`), and is itself made when it is first asked for (`InstantiatingClassloader.only()`), so the compiler, which calls its static members, makes none.
C3. The choice a later worker would get wrong: a pass over the classes of instances goes into `Stamping.stamp`, between the reader and the writer, and is tested there without a run.
C4. Limit: the stack-map frames can depend on which classes the same JVM has written before (F-521, the register of class headers).
C5. Test: `runtimeSystem/StampingJUTest`.
C6. Detail: `perf-probes/runtime-alone/REPORT.md`, "1. What the branch brings".
~~~

### F-674
- The plan's line: F-674 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. Compiled, a `try`, a `label` and an `atomic` block begin with an empty operand stack, wherever they stand.
C2. The JVM clears the stack at a handler, so a value that waits there, as an earlier argument does, would be gone on the handler's way.
C3. `CodeGenMethodVisitor.waiting` lists the values that wait while another expression is compiled, and `CodeGen.onEmptyStack` moves them into locals before such a block and back under its value after it.
C4. Where nothing waits it writes nothing.
C5. So the three stand as an argument, an operand, a tuple's element, a receiver, a subscript, a generator's bound, and in the later arm of a parallel group that runs in line (F-507).
C6. The choice that a later worker would get wrong: code that leaves a value on the stack while it compiles another expression registers the value, by `CodeGen.above`, or by handing the expressions to the evaluator `evalBeside` with `STAYS`; else a `try` in that expression loses it, and the class fails the verification or the compile stops, "Error trying to close method scope".
C7. Tests: `compiler_tests/AtomicBlockLaterArgument`, `TryOperandRungE`, `compiler/codegen/ArmInLineJUTest`.
C8. Detail: `compile-ladder/rung-place-and-form/REPORT.md`, "What was wrong, and what changed".
~~~

### F-675
- The plan's line: F-675 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. `runtimeSystem/Slots.java` says in which JVM local a parameter lies, a `long` and a `double` in two.
C2. It is made from a signature, mangled or not, `Slots.ofStatic` or `Slots.ofInstance`, or from an entry, `Entry.slots()`, and writes the loads.
C3. The code generator's bridges, wrappers, factories, closures and tasks, and the class loader's `forwardingMethod`, ask it.
C4. `CodeGenMethodVisitor.createCompilerLocal` counts a `long` or a `double` local of the generator's own as two in the same way.
C5. The choice that a later worker would get wrong: a parameter's place in the list is not its local once an unboxed `double` stands before it.
C6. Limit: the dispatch methods of `OverloadSet` still count their locals by hand (`generateCall`, `generateLeafCall`, `armCallsVarargsDeclaration`).
C7. Test: `runtimeSystem/SlotsJUTest`.
C8. Detail: `perf-probes/place-and-form/REPORT.md`, "7. Piece 15: in which local a parameter lies".
~~~

