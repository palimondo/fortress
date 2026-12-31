<!-- The plan of the chunk "dispatch" (10 entries of FACTS) of the clarity workflow's re-sort mode (tools/record-clarity/resort.md): the entries that climb batch 46 wrote new or rewrote whole, and with them those from beside the batches that no pass had taken. By the coordinator's clone, 2026-12-26, at `a390230655`; review-queue item 724. -->

# The plan of the chunk "dispatch": which declaration compiled code runs, and how it converts what it passes

**Why this run.** The batch's record writer brought these entries in line with what the batch built. The curator wants every new or reworded entry put through this one process, "so that they don't contain what they do not need to contain. They point to reports where they need to". They "mustn't contain things that go easily out of date. They must be evergreen." So the processor, the boot time, the load, the JDK's build, flags, counts to the unit and line numbers stand in the report that the entry names. The entry keeps the claim, its limits, and one size of an effect where a decision turns on it. A measurement stays as the measurement of the commit that it was taken at.

**What the run is for, beside the entries.** Each sentence is read at its source: the code of `main` as it stands, the rung's `REPORT.md` and `SKEPTIC.md`, and the entry or the row that it names, in its text of today. The assessment says for each entry whether a sentence would have a reader act or decide wrongly, and gives it with the words of its source.

**What a decision takes from an entry stays in it,** with its conditions. POSITIONS itself does not change here.

**The map does not know these entries.** The sorting map of 2026-12-02 and the checks of 2026-11-24 were made before them. This plan stands in their place. It gives no fate for a single claim: nobody has read these entries at their sources yet. The test of `resort.md` decides each. A fact whose gap is closed, and which says only that something works now, stays only if a worker or the planner would do something wrong without it. If all of an entry fails that test, it is removed, and its history keeps it.

## Receivers and givers outside the chunk

None. The chunks `dispatch`, `natives` and `check` run side by side, and no claim crosses from one into another by this plan. If an entry of one belongs with an entry of another, say it in `proposals.md` and leave both. On the same morning 16 other entries get a new text (F-443, F-444, F-489, F-491, F-497, F-498, F-502, F-519, F-536, F-537, F-538, F-589, F-592, F-599, F-634, F-646): look at an entry that one of these points to in `FACTS.md`, not in a copy.

## The entries

- F-664: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-667: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-668: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-455: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-473: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-377: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-385: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-640: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-669: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.
- F-672: rewritten in place, split, merged or removed, as the test finds. Subject: that of its opening.

### F-664
- The plan's line: F-664 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. The checked tree's method call, field read and assignment to a field hold the declaration that the checker chose, as a function call holds its own.
C2. `MethodInvocation` and `FieldRef` have an `Overloading` (`ProjectFortress/astgen/Fortress.ast`): the declaration's unambiguous name, its arrow type at the call, and for a method its schema at the bounds of its static parameters.
C3. The name is the declaration that the caller sees: the component's own under its plain name, an api's with the api in front (`compiler/index/Method.java`, `nameAtCalls`).
C4. A getter that the compiler makes from a field has the name that a declaration at the field's place would have, and its setter the same with `:=` at the end (`nodes_util/NodeFactory.java`, `getterUnambiguousName`, `setterUnambiguousName`).
C5. The checker writes it in one method, `Functionals.chosenMethod`, and `DesugaringVisitor` hands it on where it makes a field read or an assignment into a call.
C6. The choice a later worker would get wrong: to search for a dotted call's declaration again, by its type or its text.
C7. Limit: the code generator reads the type and the schema from it, and not the name yet.
C8. Test: `compiler/ChosenDeclarationJUTest`.
C9. Detail: `perf-probes/entry/REPORT.md`, "2. Piece 2: the chosen declaration in the tree".
~~~

### F-667
- The plan's line: F-667 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. One function, `Entry.of(declaration, place, instance)`, says in which JVM method a compiled declaration's code stands, and each writer of a method, each arm of a dispatch method and each function value asks it.
C2. `compiler/codegen/Entry.java`.
C3. It answers the class, the name, the signature, the kind of JVM call, and for each JVM parameter and the result which parameter of the declaration it is, its descriptor and its form, which is one boxed reference everywhere today.
C4. The place is one of four, since one declaration can be reached in several methods: `FUNCTION`, what a call `f(x)` reaches; `METHOD`, what a dotted call reaches in the declaring type, a finder where the method has static parameters; `BODY`, the method that holds the body; `INIT`, an object's constructor.
C5. The instance is the list of static arguments, a type's first and then the declaration's own; none means the static parameters themselves, as the writer of a template needs.
C6. `Entry.own` gives a declaration's own method where a dispatch method takes its name (F-574), `named` a set's dispatch method, `pushClosure` the function as a value.
C7. The choices a later worker would get wrong: to hand a caller's static arguments to another component's declaration without `Entry.writtenIn`, since a plain type name in a declaration's types is its own component's, so the program's type is looked for in the library and the run dies with `NoClassDefFoundError`; and to give the unboxed form of a parameter to anything but the entry.
C8. Limits: a call of a function and a dotted call still make their JVM names and signatures themselves (`CodeGen.callStaticSingleOrOverloaded`, `forMethodInvocation`), and so do an operator at an opened size and a varargs call; the steps that turn them stand in `perf-probes/entry/REPORT.md`, "5.2 The steps of the rung, in order".
C9. Tests: `compiler/codegen/EntryJUTest`, which compares the answers with the methods in the class files of a compiled program; `compiler_tests/ImportedGenericAtOwnType`, the type of the caller's.
C10. Detail: `perf-probes/entry/REPORT.md`, "3. Piece 3: the entry of a declaration".
~~~

### F-668
- The plan's line: F-668 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. On the compiled path a trait's method that its api does not declare is known to the trait's component alone, which writes it as a JVM default method, in an interface of its own beside the trait's, for the objects of other components.
C2. The interface is `T$UnexportedMethods` (`NamingCzar.unexportedMethods`, `ClassPlan.interfaceEntries`).
C3. It is not the trait's own, which must declare no method with code: the JVM initializes an interface that has one with each class that has the trait, and the interface's initializer, which fills the static field of its run-time type, can ask for an object that is being initialized.
C4. Under the one library every program then dies at its start, `ExceptionInInitializerError` from `RTHelpers.getRTTIclass`, and no program on the prelude shows it (observed once, in a build of the probe; any run test of `one_library_tests/` would show it).
C5. The trait's class does not hold such a method, since the JVM takes the method of an object's superclass before the more specific default method of another of its traits; an object of the trait's own component writes it (`ClassPlan.classEntries`).
C6. The choices that a later worker would get wrong: a default method in a trait's own interface, and a method of the trait's class for each slot of the trait.
C7. Defects: one beside an exported method of its name gets no default method (R-1695); an object of another component that has two traits which each narrow the method finds two, and the call dies (R-1820); and a method of the object's own component with the same name replaces it, under walk too (R-1809).
C8. Tests: `compiler_tests/UnexportedTraitMethods`, `UnexportedMethodAtTuple`, `UnexportedMethodsOfSubtrait`, `UnexportedMethodBesideSupertrait`, `UnexportedGenericInDispatch`.
C9. Detail: `perf-probes/class-plan/REPORT.md`, "The design of the switch", decision 8; the trait's class, `compile-ladder/rung-one-plan-of-a-class/SKEPTIC.md`, "F4. An object of another component runs the wider of two unexported methods (`873790aa55`)".
~~~

### F-455
- The plan's line: F-455 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. One plan, made from the checker's index, says which methods the compiled class and interface of a trait or an object hold, and what stands in each.
C2. Compiled path, both libraries.
C3. `ClassPlan` (`compiler/codegen/ClassPlan.java`): each method declaration that the type has, its own or a supertype's, provided or not, asks for a slot, a name and a JVM descriptor at the type's instance; getters, functional methods and the finders of generic methods too.
C4. What answers there is the most specific declaration that the type provides and that takes every call of it, with the more specific ones that an argument can reach.
C5. So a call through any supertrait runs the declaration that the type provides, also one that narrows the result, one with `override` (`STypesUtil.overriddenNotProvided`) and one whose one parameter takes the elements of a tuple, and the order of an `extends` clause decides nothing (`Specification/basic/traits.tex:584-592`).
C6. An entry is the declaration's own code, a call of the static code in its trait's class, a bridge to another slot of the value, a dispatch among several, or an abstract method; one that the class of the first supertrait answers in the same way is written by nobody.
C7. An object whose class extends a class written by hand, as the number objects do, has no first supertrait.
C8. A trait's class leaves out two kinds of slot, and the objects below hold them: one whose name and descriptor the static method with the code of another declaration has, as `m()` beside `m(x: Node)` in a trait `Node` (`ClassPlan.takenByCode`; `compiler_tests/MethodBesideOneTakingItsTrait`), and one that no api declares (F-668).
C9. `CodeGen.writePlanned` writes the entries, and nothing else decides which methods a class holds.
C10. Two declarations are compared at the type's instance, its static parameters at the bounds that they have there, those of its clauses and of its conditional supertypes among them (`MemberOracle`, `ClassPlan.underItsConditions`): a plain `OverloadingOracle` reads them at the header's bounds, and by it a type's overload of its conditional parent's method did not count as the more specific one, so that the dispatch called itself without end.
C11. The arms of a dispatch are ordered in `OverloadSet`.
C12. A call of an inherited generic method names its finder as the declaration does (`CodeGen.genericMethodFinderName`).
C13. The choice that a later worker would get wrong: a new kind of method of a class, as a twin with unboxed parameters, written by a pass of its own and forgotten at the bridges.
C14. It is a line in `ClassPlan.slots` and a case in `writePlanned`.
C15. Limits: not the component's top-level functions, nor the methods that `functionalForwardingMethod`, `forwardToMember` and `forwardToPrincipal` write into its class; arms with another number of parameters are planned and not written (R-1310); no dispatch tests a condition of a method's `where` clause on the type's own static parameter (R-1821); two declarations with one finder's name clash (R-1389, R-1212); refused are a varargs method beside another that some arguments can fit too (R-1086) and an override between a varargs method and one without the same varargs parameter (R-1725).
C16. `perf-probes/class-plan/compare.sh` compares the class files with their plans, and prints the plan of one program: over both libraries and the compiled suites it finds no difference without a known reason (observed).
C17. Tests: `compiler_tests/OverloadThroughLaterSupertrait`, `OverloadThroughLaterSupertraitGeneric`, `ComprisesWhereDottedOverload`, `ConditionalParentOverloadInherited`, `CondParentOverload`, `MethodsOfTwoSupertraits`, `MethodNarrowedAtTraitParameter`, `OperatorParameterMethods`, `GenericMethodNarrowedBySubtrait`, `GenericMethodInsideAnother`, `ResultNarrowedToStaticParameter`, `FunctionalNarrowedOfImported`, `NarrowingBridgeInheritedNotFirst`, `OverrideModifierCodeGeneration`, `OverrideAnyBesideOwnNarrower`, `OverrideGenericMethodCompiled`, `TupleBridgeThroughLaterSupertrait`, `TraitTableApiTraitCompiled`, `one_library_tests/OneLibraryRunMatrixBoundsEquality`, `OneLibraryRunStringIndicesThroughIndexed`, `OneLibraryRunWholeVectorAssign`.
C18. Detail: `perf-probes/class-plan/REPORT.md`, "The plan" and "The design of the switch"; the order of the arms, `compile-ladder/rung-one-plan-of-a-class/REPORT.md`, "4. A mend: a conditional parent's method and its overload, both inherited"; the skeptic's slots, its `SKEPTIC.md`, "What I found and mended"; the oracle of a type's members, `compile-ladder/climb-batch-44b/REPAIR-review.md`, "Why the analyzer alone was not enough".
~~~

### F-473
- The plan's line: F-473 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. A compiled reference to an overloaded function as a value is the dispatch among its declarations, as a call of the name is: where a declared arrow type receives it, below the most specific declaration whose domain holds the receiving domain; elsewhere, one closure for each number of arguments.
C2. Compiled path, both libraries.
C3. `CodeGen.overloadedValue`.
C4. The arrow type is that of a parameter, a variable, a field, a tuple's element, a result or a branch's end (F-640; `one_library_tests/OneLibraryOverloadedFnValueDeclared`, `compiler_tests/OverloadedFnValueInBranch`).
C5. It takes the declaration without static parameters whose domain holds its own (`declarationReceivedAt`), or, of a reference that writes its static arguments, the declaration whose arrow type at them it takes.
C6. The value is the dispatch method that the caller's set has at that declaration (`memberValue`, `OverloadSet.entryAmong`), so it runs a more specific declaration too, also another component's (`compiler_tests/CrossComponentDispatchValue`).
C7. A declaration that its api's compiled code leaves out, since a wider one of the api covers it, is named by the wider one (`entryAboveCovered`).
C8. Where no arrow type receives the name (`f = hh`, a parameter of type `Any`), the declarations are those whose arrow types the reference has, and the value is the dispatch at the least specific of them for each number of arguments.
C9. For more numbers than one it is one object that joins the closures, `compiler/runtimeValues/OverloadedFunction`, whose run-time type `ArrowRTTI.Intersection` lies below an arrow type that one of the closures' types is below.
C10. So a value of several generic declarations with written static arguments runs (`compiler_tests/OverloadedGenericFnValue`, `WrittenReferenceOverloadedGeneric`, `GenericOverloadedValueAtWritten`), and one whose declarations take different numbers of arguments (`OverloadedFnValueArities`).
C11. Refused with a message, where no arrow type receives the name: one of the declarations has static parameters that are not written, or varargs (R-1420); no declaration of a number of arguments is less specific than each other one (R-1574); or one declaration takes a tuple and another as many parameters as the tuple has elements (R-1310, `compiler_tests/XXXOverloadedFnValueTupleBesideElements`).
C12. There such a name in a tuple dies at the run (R-559).
C13. At a declared arrow type the name is taken whatever its declarations of another number of arguments are.
C14. A value of written static arguments dispatches as a call that writes them does, so it too can run a declaration that they leave out (R-1257).
C15. The checker refuses a reference without static arguments to a name of which one declaration is generic, unless a plain one fits the receiving type (R-1009).
C16. Tests besides: `compiler_tests/OverloadedFnValue`, `OverloadedFnValueReturned`, `OverloadedFnValueVariable`, `OverloadedFnValueTuple`, `OverloadedFnValueCaptured`, `one_library_tests/OneLibraryRunOverloadedFunctionArgument`, `OneLibraryRunLibraryFunctionValue`.
C17. Detail: `perf-probes/entry/REPORT.md`, "4. Function values, covered calls and inherited arms ask the entry"; the declared types, `perf-probes/one-evaluator/REPORT.md`, "2. The evaluator"; a name in a tuple or a branch, `compile-ladder/rung-place-and-form/SKEPTIC.md`, "Findings and repairs".
~~~

### F-377
- The plan's line: F-377 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. The compiled code casts `self` where the checker reads it as a listed type or as the self-type parameter.
C2. A value that has self's type (the checker's `TraitSelfType` with a non-empty list: a trait whose `comprises` clause lists types, or a trait with a self-type parameter) is left at self's trait, and `Conversion.convert` casts it where an object's type or a type variable is wanted (F-640).
C3. So it does at each argument of a call, also where the chosen declaration takes `self` at a listed type, as `QQ`'s calls on `self` that take `Ratio`'s declarations (F-408), at a typed binding and an assignment, at a method's returned value, at each arm of a conditional, a `case` expression or a `try`, at the conditional's type, and at a function expression's and a local function's result, also where the value is a typecase one of whose arms has self's type.
C4. So `den(self)` for `den(r: R)` in `trait Q comprises { R }`, `twin(self): S = self` and `mx(self, other: T): T = if lt(other, self) then self else other end` in a self-typed trait verify and run, as the one library's `QQ comprises { Ratio }` and `StandardTotalOrder`'s `MIN` and `MAX` need.
C5. A default body that returns `self` at the self-type parameter runs also where the parameter is an object type, as in `object Pt(…) extends Shape[\Pt\]`.
C6. A conditional or typecase whose arms are pairs that hold `self`, `MINMAX`'s shape, verifies and runs: the tuple is made at the type wanted, and each element is converted into its own there.
C7. Only `self` and a `typecase` clause's name (F-639) get the reading: the checker refuses a variable declared at the trait where a listed type is expected.
C8. A trait that lists a type at a `where`-clause variable gets none where the variable is a size; at a type variable the cast names the type at the opened variable, which no value has, and the call dies (R-1689).
C9. An assignment from outside an object to its `var` field passes the value at the field's type, `self` at a listed type cast to it (F-553, the setter's call).
C10. No cast is added where a trait is wanted that the JVM knows as an interface, which its verifier does not check, nor where the value's type is a subtype of the declared type by `extends`.
C11. Tests: `compiler_tests/ComprisesValueAtListedTypeCompiled`, `ComprisesValueAtConditionalArmRun`, `ComprisesValueAtTypecaseArmRun`, `ComprisesValueFromClosureRun`, `SelfTypeReturnSelfRun`, `one_library_tests/SelfTypeReturnSelfAtTraitRun`, `compiler_tests/SelfTypeArmRun`, `one_library_tests/SelfTypeFromClosureRun`, `compiler_tests/VarFieldAssignedSubtypeRun`, `ComprisesSelfListedTypeCompiled`, `ComprisesSelfAbstractFunctionalMethodCall`.
C12. Detail: `compile-ladder/rung-comprises-cast/REPORT.md`, "What changed and why"; `compile-ladder/rung-self-arm-closure/REPORT.md`, "1. What changed and why"; the pairs: `reviews/model-comparison/probe-2026-11-18.md`, "Point 1"; an arm of a typecase and of a `try`: `compile-ladder/rung-compiled-dying-programs/SKEPTIC.md`, "Findings and repairs"; the call at a listed type's declaration: `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why".
~~~

### F-385
- The plan's line: F-385 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. The class loader chooses a compiled call's opcode from the owner's class file, without loading the owner.
C2. Where an instantiated template calls a method by `invokeinterface` on a type that becomes a plain class name, `MethodInstantiater.visitMethodInsn` reads `ACC_INTERFACE` from that class's file, and uses `invokevirtual` for a class (`runtimeSystem/MethodInstantiater.java`, `interfaceByClassFile`).
C3. So an object that lists a self-typed trait first, whose JVM superclass is that trait's default methods at the object, runs a default body that calls a method on a value of the self-type parameter.
C4. A descriptor's class is made for the operators among its type's static arguments, which its name holds between heavy angles: its template's file answers, as `Marked❮❯$RTTIi`'s for `Marked❮+❯$RTTIi`.
C5. Where there is no file of the name, as for `()`, the call stays as it is, and nothing is loaded.
C6. By reading, not measured: the read keeps no cache, unlike the loader's lookup of generic expansions beside it, so each such call site of each expansion reads a class file.
C7. A generic object's call takes its opcode from the generic translation data (`Stamping.ClassFiles.xlationFor`), without a load; no test runs a generic object that lists a self-typed trait first.
C8. Tests: `compiler_tests/SelfTypeParameterReceiverRun`; `runtimeSystem/StampingJUTest`, `testACallIsVirtualOnAClass`.
C9. Detail: `compile-ladder/rung-self-arm-closure/REPORT.md`, "1. What changed and why", item 3; `perf-probes/runtime-alone/REPORT.md`, "1. What the branch brings"; `reviews/batch-33-review.md`, "2. The decisions that landed at a default".
~~~

### F-640
- The plan's line: F-640 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. The compiled path's code generator converts a value in one place, `Conversion.convert`: whoever compiles an expression says at which type its value is wanted, and is told at which type it was left.
C2. `CodeGen.compile(e, wanted)` asks the method of `e`'s kind, by the one `switch` of `CodeGen.leave`, which answers what it left on the JVM's stack, and converts that.
C3. `Wanted` is `NOTHING`, `ANY` or a type; `Left` is `NEVER`, for code that does not come to its end, `NOTHING`, or a value held at a type, null where nothing is known of it.
C4. The type wanted is the taker's: the variable's, the field's, the declared result's, the parameter's of the chosen declaration.
C5. An arm of an `if`, a `typecase`, a `try` or a `label` is asked for what is wanted of the whole, or for the whole's own type where any is wanted, so that the arms join at one class; an `exit`'s value is wanted as its label block's (`CodeGen.labels`), also from a function expression or a task; a tuple is made at the tuple type wanted.
C6. `Conversion.holds` says where no cast is needed: at the same type; at `Any`, a union, an intersection, a type that names an opened size, and a trait that the JVM knows as an interface, which its verifier does not check; and at a class of which the value held is known to be a subclass.
C7. So each arrow type, tuple type and type variable that is not the type held gets a cast, since a function and a tuple implement the interface of their own type alone.
C8. `InstantiatingClassloader.generalizedCastTo` writes none to a numeral's own type, which no value has.
C9. A dispatch method converts its arm's answer by the same function (F-376), and a cell's read is left at `Any` (F-117).
C10. After a call whose range is the empty type the code holds a loop, since the verifier does not know that the call never returns (`CodeGen.answered`).
C11. What a change must keep: a method of a kind says what it left, writes no cast of its own value, and calls `compile`, never `accept`; the checker writes no type assumption to get a cast; and code that stands in a class of its own, a task's or a function expression's, and converts a value to a type that its own text does not name gives the class that type's static parameters too (`CodeGen.forkBeside`, `getFreeVars`), else the class names a `T` that no instance fills, 'NoClassDefFoundError: T$RTTIc', and of a task only where it is forked, at two threads and more.
C12. Casts that no expression's value needs stay at their places: in the bridges and forwarding methods, at a dispatch method's arguments, and at a receiver whose type has a payload class.
C13. Tests: `compiler_tests/ArrowVariableAssignedSubtype`, `ResultAtSubtypeArrowReturned`, `OverloadedResultAtSubtype`, `TupleBranchesWiderElement`, `TupleBranchesWiderBesideNumeral`, `BranchesCoercedAtArgument`, `ClosureNeverReturnsCompiled`, `OverloadedFnValueInBranch`, `TypedTupleBindingUnlikeBranches`, `TaskValueAtTypeVariable`.
C14. Detail: `compile-ladder/rung-place-and-form/REPORT.md`, "What was wrong, and what changed"; the kinds one by one, and when a cast comes, `perf-probes/place-and-form/REPORT.md`, "2. The form of the visitor" and "4. The function that converts".
~~~

### F-669
- The plan's line: F-669 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. One evaluator, `CodeGen.evalArguments(x, args, at)`, leaves the arguments of every compiled call, asked with what the called method's JVM parameters take.
C2. `at` is a `Taken` (`compiler/codegen/Taken.java`): one type for each JVM parameter, and the domain from which `NamingCzar.jvmSignatureFor` makes the descriptor.
C3. `Taken.at(domain)` is nothing at `()`, a tuple's elements at a tuple type and one value at any other type; `Taken.whole(type)` is one value also at a tuple type or `()`, as a generic operator or method takes it whose one declared parameter has a type parameter's type.
C4. The evaluator answers with a `Taken`, what it left, and the call names the method from that: the two differ for a varargs declaration alone, where the number of arguments decides which method the call reaches (`evalVarargs`).
C5. It serves the argument of a function, a closure, a dotted method, a call at an opened size and one under a type assumption, and an operator's operands.
C6. Expressions that stand beside each other, as arguments, operands, a tuple's elements, the first values that one declaration binds and the arms of a parallel `do`, go through `evalBeside`, which compiles each for the type at its place (F-640) and forks them (`forkBeside`) where `ParallelismAnalyzer` says so.
C7. An operator with a varargs parameter forks too, as the list display's, so the effects of its operands come in any order, as under walk.
C8. The choices a later worker would get wrong: to evaluate the arguments of a new kind of call by code of its own, and to keep in a field what one method left for the next.
C9. Limit: `Taken` is made from the call's domain, of an operator with static arguments with a look at its schema (`takenBy`), and not from `Entry` (F-667).
C10. Tests: `compiler_tests/EnclosingOperatorTupleParameter`, `GenericOperatorTupleOperandCompiled`, `MethodNeverReturnsCompiled`, `one_library_tests/OneLibraryVarargsOverloadedFunction`, `OneLibraryVarargsOperandsFork`, `OneLibraryVarargsOneArgument`.
C11. Detail: `perf-probes/one-evaluator/REPORT.md`, "2. The evaluator"; what landed, `compile-ladder/rung-one-evaluator-of-arguments/REPORT.md`, "1. What was wrong, and what changed".
~~~

### F-672
- The plan's line: F-672 · as the test finds.
- Decisions that cite it: none.
- Its claims, word for word (C1 is the opening):

~~~
C1. The JVM type of a union or an intersection is `Object`, in a method's declaration as in each call of it, and the type's text ends the method's name; a template keeps the type until it is stamped.
C2. One rule decides it, `ManglingClassWriter.erases`: the code generator leaves the type as it is in the class of a template, whose name holds static brackets, since the type can name a static parameter, and stamping erases it with the static arguments in it.
C3. A constructor keeps its name.
C4. The name is that of the declaration's result with the static arguments put in, also where they make the type a smaller one: at `String`, `orNone[\T\](x: T, b: Boolean) = if b then x else "none" end` has a method whose name holds the union of `String` and `String`.
C5. So the checked tree holds two types for such a call: the call's own is reduced (`STypesUtil.reduced`), a `String`, and the chosen declaration's keeps its result as it is declared, by which the code generator names the method; the value is cast from the one to the other.
C6. The choice a later worker would get wrong: to reduce the type of a chosen declaration, which `TreeCheck` and the pass over the checked tree (`TypeNormalizer`) leave as it is, so that the call finds no method.
C7. Limits: an intersection as a static argument, an element of a tuple or an arrow's range has no descriptor (R-559), a union of three has none either (R-1472; a descriptor for one has to answer all its members in `RTTI.unionMembers`, by which a call tests a union, or the call runs the less specific declaration in silence), and a reference to such a function as a value has two gaps of its own (R-1829, R-1830).
C8. An object of a generic type at a union that names a static parameter is of another JVM class than one at the type that the union is equal to (R-1831).
C9. Tests: `compiler_tests/UnionTypeValue`, `UnionReturn`, `OverloadedFnValueCaptured`, `UnionAtInstance`, `IntersectionResultAtAny`, `one_library_tests/OneLibraryUnionResult`.
C10. Detail: `compile-ladder/rung-run-time-alone/REPORT.md`, "2. What changed" and "4. The mend".
~~~

