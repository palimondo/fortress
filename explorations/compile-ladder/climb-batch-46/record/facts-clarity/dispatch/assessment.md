<!-- The assessment of the chunk "dispatch" (F-664, F-667, F-668, F-455, F-473, F-377, F-385, F-640, F-669, F-672) by resort.md: what each sentence says against the code, the reports, the rows and the entries that it names, each failing check with its passage, and what the writer does with each claim. -->

# Assessment, chunk "dispatch"

Read at `3d82b9173c`. `ProjectFortress/` and `Library/` are as at `a390230655`, and the ten entries as in `plan.md`. The other entries were read in `FACTS.md` as it stood on the morning of 2026-12-26, with the new texts of F-444 and F-677. Nothing was run. Java paths are under `ProjectFortress/src/com/sun/fortress/`. C-numbers are those of `plan.md`.

Every test that the ten entries name exists as a `.test` file or a JUnit class. Every cited report section exists, but for one wrong one (F-377, C12).

## Marks

P: passes. F: fails, with its passage below.

| Entry | Scope | Present meaning | Evidence | Comprehension | Ownership | Consistency | Disposition |
|---|---|---|---|---|---|---|---|
| F-664 | F | P | P | P | P | P | reword |
| F-667 | F | P | P | F | P | F | reword |
| F-668 | F | P | P | P | F | P | reword |
| F-455 | F | F | F | F | F | F | reorganize |
| F-473 | P | P | P | F | F | P | reorganize |
| F-377 | F | P | F | P | F | F | reorganize |
| F-385 | P | P | P | F | P | P | reword |
| F-640 | F | P | P | F | F | P | reword |
| F-669 | P | P | P | P | F | P | reorganize |
| F-672 | P | P | P | F | F | P | reword |

All ten go to rewrite: `plan.md` keeps none as it is, and each has at least one failing check. None is removed whole. Each holds a choice that a worker on the code generator would otherwise get wrong, and each but F-672 is cited by another entry.

**The sentences that would have a reader act or decide wrongly,** most harmful first:

1. F-667 C1 and C7, "each writer of a method … asks it". A class's plan makes its own names and descriptors. An unboxed form given to the entry alone would miss every bridge, forwarder and abstract slot.
2. F-455 C15, "arms with another number of parameters are planned and not written (R-1310)". They are not in the plan, so the repair is not only in the writer.
3. F-455 C16, the comparison "finds no difference without a known reason". Over the suites the tool prints known ones as new and exits with 1, so a worker would look for a fault of their own.
4. F-664 C1, "as a function call holds its own". A function call does not keep which declaration was chosen by name.
5. F-455 C5, "the order of an `extends` clause decides nothing". R-1264 holds a shape in which it decides, in silence.
6. F-377 C10, no cast where the value's type is a subtype. At an arrow type, a tuple type and a type variable there is one (F-640).
7. F-640 C7, a type variable "gets a cast". At an instance that is an arrow or a tuple type that cast dies (R-1827).

**A mark that no entry has.** Each design here is a worker's choice, and its report gives the alternatives. The `entry` and `one-evaluator` reports say that the curator can overturn them, and the `class-plan` report says that none of its decisions is his. `resort.md`, "Where a claim goes", asks for a few words and the pointer where the entry states such a choice as a property. The sections are named under each entry. One short clause for each entry is enough.

---

## F-664, the chosen declaration in the tree: reword

**Settled.**

- C2, C3, C5: true. `astgen/Fortress.ast` (`FieldRef`, `MethodInvocation`, `Overloading`); `compiler/index/Method.java`, `nameAtCalls`; `Functionals.chosenMethod`, called for a method, a field read (`Misc.scala`) and an assignment (`Operators.scala`); `DesugaringVisitor` hands `getOverloading()` on.
- C7: true, read in the code. `CodeGen.forMethodInvocation` reads `getType` and `getSchema` of the `Overloading`. Nothing in `compiler/codegen/` reads its name. "yet" is a plan word: "and not the name".

**Fails.**

- **Scope,** C1: "as a function call holds its own". False for the choice. A function call (`FunctionalRef`) holds the declarations that it can reach, each as an `Overloading`, and their types as one intersection (`SExprUtil.addOverloadings`). Of the chosen one it has the arrow type alone. `perf-probes/entry/REPORT.md`, "5.2 The steps of the rung, in order", step 4: "`STypesUtil.rewriteApplicand` has the winner in hand (`candidates.head`) and drops its name." The rung's report says only that a function call "has held its declarations so since the team", in the plural. Cut the words from the opening. In the body, write the limit, with step 4 as its source: a call of a function or an operator holds the declarations that it can reach, and of the chosen one only the type. Whoever turns function calls to the declaration by name (steps 4 and 5) decides by it.

**Claims.**

- C4, the names of a field's getter and setter: I found no decision that needs it. `Method.nameAtCalls` answers for them as for any method, through `FieldGetterMethod` and `FieldSetterMethod`, and `ChosenDeclarationJUTest` holds that the two differ. Candidate for removal.
- C6 stays. It is the choice that the entry is for.
- Choice to mark: that the name is the one that the caller sees, the api's for an imported declaration (`perf-probes/entry/REPORT.md`, "8.3 Decisions", 2).

## F-667, `Entry.of`: reword

**Settled.**

- C2, C3, C5, C6: true (`compiler/codegen/Entry.java`). `Form` has the one value `BOX`. "today" can go: "one boxed reference, the only form".
- C7, first choice: true. `Entry.writtenIn` puts the caller's component before each plain type name. The byte oracle's `CC64MandelbrotStored` died with `NoClassDefFoundError` before it (the probe's report, "7. What was compared").

**Fails.**

- **Scope and consistency,** C1: "each writer of a method, each arm of a dispatch method and each function value asks it", and C7: "to give the unboxed form of a parameter to anything but the entry". F-455 says that one plan gives each slot of a class "a name and a JVM descriptor", and the code agrees with F-455: `ClassPlan.Member.methodName`, `desc` and `staticDesc` compute them from `NamingCzar`, and `CodeGen.writePlanned` writes the bridges, forwarders and abstract methods at them. `perf-probes/class-plan/REPORT.md`, "Where the plan asks `probe/entry`": they "still compute their names from `NamingCzar`". Only `Member.entry` asks `Entry.of`, for an inherited generic method. These do not ask it either:
  - `CodeGen.forwardToMember` and `forwardToPrincipal`;
  - as a value, a Java function, a coercion, and a function whose `where` clause introduces a variable (`CodeGen.pushFnRef`, the last branch).

  So the opening says less, for example: "One function, `Entry.of(declaration, place, instance)`, says in which JVM method a compiled declaration's code stands." The body says who asks it: the writers of a declaration's own code, the arms of a dispatch method, and the values of functions that have a declaration. The limits name who does not, the plan first, with F-455.
- **Comprehension,** C8: "an operator at an opened size". The code and the probe's step 5 have a call of a generic function at an opened size (`CodeGen.openedSizeCall`, which takes an `FnRef` alone). An operator's call is one of `callStaticSingleOrOverloaded`, as a function's is.
- **Comprehension,** C9: "`compiler_tests/ImportedGenericAtOwnType`, the type of the caller's". Say what it holds: a generic declaration of another component at a type that the program declares.

**Claims.**

- C8, "the steps that turn them stand in …": keep it as the pointer to the design, without "still". Step 3b of that table is done (R-1354 is closed by rung M).
- C4, the four places: shorten it to what a reader chooses between. A dotted call of a method with static parameters reaches a finder (`METHOD`), and its body stands in a template (`BODY`).
- Coming in, if the writer takes it: F-455 C12, how a dotted call names a finder, as part of the limit on dotted calls.
- Choice to mark: the instance is handed over as the list of static arguments, never read back from a name (the probe's report, "8.3 Decisions", 3).

## F-668, a trait's method that no api declares: reword

**Settled.**

- C2, C3, C5: true. `NamingCzar.unexportedMethods`; `ClassPlan.interfaceEntries` and `takeUnexported`; `classEntries` leaves the slots of the unexported methods out of a trait's class and writes them for an object of the component.
- C4: supported as it is written, observed once in a build of the probe (`perf-probes/class-plan/REPORT.md`, decision 8). It stays. It says which library shows the fault.
- C7: R-1695, R-1820 and R-1809 hold their symptoms as the entry gives them.

**Fails.**

- **Scope,** C7: the list "Defects: …" leaves out a shape that runs a wrong body in silence. Where such a method replaces an exported one of a supertrait, an object of another component runs one or the other by the order of its `extends` clause (R-1264, its second shape; `perf-probes/class-plan/REPORT.md`, "Drafts of new rows"). Add the bare verdict with its row.
- **Ownership,** C6: "The choices that a later worker would get wrong: a default method in a trait's own interface, and a method of the trait's class for each slot of the trait." C3 and C5 say both, with the reasons. Cut it, or say once that both look right and are not. Do not say it twice.

**Claims.**

- C1: one sentence, but "in an interface of its own beside the trait's" leaves open whose it is. One interface holds all such methods of a trait. A shorter opening: "Compiled, a trait's method that its api does not declare reaches the objects of other components as a JVM default method, in an interface beside the trait's own." That the trait's component alone knows of the method then stands in the body.
- Choice to mark: the interface beside the trait's, in place of a run-time type in a class of its own or of default methods that the class loader adds (decision 8).

## F-455, one plan of a class's methods: reorganize

**Settled.**

- C3, C4, C6, C7, C8: true (`ClassPlan`, its class comment, `answer`, `slots`, `classEntries`, `takenByCode`; `CodeGen` passes no first supertrait where the object has a payload class).
- C10, C11: true of the order of a dispatch's arms. `OverloadSet.ForTraitOrObject` makes a `MemberOracle` over `CodeGen.amongMembers()`, which is `ClassPlan.underItsConditions()`. The plan itself compares by its own `View`s, one for the conditions under which a supertype is reached. The two are one claim: how the arms are ordered.
- C15: R-1821, R-1389, R-1086 and R-1725 hold what the entry says of them.

**Fails.**

- **Evidence,** C15: "arms with another number of parameters are planned and not written (R-1310)". False. `ClassPlan.answer` puts a more specific declaration into the answer only where it has as many parameters as the one that is asked, so the plan leaves the others out. The probe's report says "the plan holds them"; the landed code does not. Write: a more specific declaration with another number of parameters is no arm (R-1310).
- **Scope,** C9: "`CodeGen.writePlanned` writes the entries, and nothing else decides which methods a class holds." Two things are wrong.
  - `writePlanned` writes the slots that only call another method and the abstract ones. The dispatch methods are written by `CodeGen.generateTopLevelOverloads` from `CodeGen.dispatched(plan)`, and a declaration's own code while the declarations are visited (the comments at `writePlanned` and at `ClassPlan`).
  - At an instance of a generic type the class loader decides too. `runtimeSystem/Instantiater` leaves out one of two methods that meet (F-409), and writes beside a method whose parameter becomes a tuple one that takes its elements (F-378). A twin with unboxed parameters has to reckon with both.
- **Scope and consistency,** C5: "the order of an `extends` clause decides nothing". R-1264's second shape is an exception, for a method that the trait's api hides. Point to it. The rest of C5 holds, and its named cases stay: another worker searches for one of these words.
- **Evidence and present meaning,** C16: "over both libraries and the compiled suites it finds no difference without a known reason (observed)". What the sources hold:
  - over the libraries and the rows' programs, `NEW: 0`;
  - over the suites, 5 on the rung's tree, 6 on the skeptic's, and 17 on the whole stack before the launch, each explained in `compile-ladder/plan-46/before-the-launch.md`, "The stack as it was launched": twelve of `UnionTypeValue`, two of `XXXVoidVarFieldCompiled`, three of `GenericMethodBoundsBesideInherited`.

  `known.tsv` has none of these ("When the plan's tool is next used, its `known.tsv` can take these"), and `differences.py` exits with 1 on them. Write what the tool does, that the libraries give no difference, and that the suites' differences of those three tests are known and stand in that section.
- **Comprehension,** C14: "It is a line in `ClassPlan.slots` and a case in `writePlanned`." "It" reads as the wrong choice. Join it to C13: a new kind of method belongs in both, and not in a pass of its own.
- **Comprehension,** C6, C9: "An entry". The word means `ClassPlan.Entry` here and `codegen.Entry` in F-667, two classes of one package. Say "what stands in a slot".
- **Present meaning,** C10: "did not count as the more specific one, so that the dispatch called itself without end". Say it as what a plain `OverloadingOracle` does. The choice to compare by it is the wrong one that the sentence is there for.
- **Rule on line numbers,** C5: "`Specification/basic/traits.tex:584-592`". The section is "Method Declarations". It defines what a type provides. Which declaration then runs is `basic/overloading.tex`, "Overloading Resolution".
- **Ownership,** C15: "(R-1389, R-1212)". R-1212 is of generic functions of the component, which the same sentence excludes, and F-603 names it. Keep R-1389 alone.
- **Ownership,** C12: "A call of an inherited generic method names its finder as the declaration does (`CodeGen.genericMethodFinderName`)." A claim on the call, not on the class. It goes into F-667's limit on dotted calls, or it is cut; I found no decision that turns on it beside that limit.

**Claims.**

- C16 is also a rule of work (run the comparison before and after a change of what a class holds), and no skill states it. `climb-batch-46/RECORD.md`, "Rules from the rungs, for the skills", M, already hands it over. Keep the fact of the tool, and list the rule in `concepts.md`, "For the skill writer", for `compiler.md`, "Testing an edit here".
- C17: 21 tests without a word on what each holds. Put a test beside the claim of C5, C8, C10 or C12 that it holds, and cut those that hold no claim of the entry.
- C1: the word that a search uses is `ClassPlan`. It can stand in the opening.
- Choices to mark: a slot is a name and a descriptor, with bridges, and not the paper's number for each declaration (`perf-probes/class-plan/REPORT.md`, "Decisions", 1); all conditions of the supertypes in one analyzer for the order of the arms (`compile-ladder/rung-one-plan-of-a-class/REPORT.md`, "7. Decisions", 2).

**Outside the chunk, for `repoint.md`, "FACTS and POSITIONS, for the applier":** F-483 says "no valid program reaches a bridge tie of the code generator's place order (F-455)". F-455 has held no such claim since the plan came. The number is to be cut there. The other pointers to it (F-88, F-89, F-255, F-372, F-409, F-431, F-444, F-491, F-584, F-668) mean the plan, and hold.

**Open, and not to be guessed.** What `compare.sh suites` prints on `main` as it stands. No run on the landed tree is recorded. A run would settle it, about 20 minutes with `libraries` first. The writer needs no answer: the wording above names the state that the sources give.

## F-473, an overloaded function as a value: reorganize

**Settled.**

- C3, C5, C6, C8, C9, C10: true (`CodeGen.overloadedValue`, `declarationReceivedAt`, `memberValue`; `OverloadSet.entryAmong`; `runtimeValues/OverloadedFunction`, `ArrowRTTI.Intersection`).
- C11: true. The three messages stand in `overloadedValue`. R-1420, R-1574 and R-1310 hold them, each with an expected failure.
- C12, C14, C15: true by R-559 (route 3), R-1257 and R-1009.

**Fails.**

- **Comprehension,** C1: the opening has 294 characters and three claims. Its first part is the opening: "A compiled reference to an overloaded function as a value is the dispatch among its declarations, as a call of the name is." The two cases, with a declared arrow type and without one, begin the body.
- **Ownership,** C7: "A declaration that its api's compiled code leaves out, since a wider one of the api covers it, is named by the wider one (`entryAboveCovered`)." F-677 owns this and says "and for the function as a value (F-473)". Cut it, or leave a pointer of a few words.
- **Ownership,** C4: "The arrow type is that of a parameter, a variable, a field, a tuple's element, a result or a branch's end (F-640; …)". It is the type wanted, F-640's rule (`forFnRef` hands `wanted.type` on). One clause with the pointer is enough. Its two tests stay as evidence.

**Claims.**

- C13, "At a declared arrow type the name is taken whatever its declarations of another number of arguments are": C11 limits the refusals to names that no arrow type receives, and `OverloadedFnValueArities` holds the case (its name `kk`). It changes no decision beside C11.
- C10 stays: it says which references with written static arguments run.
- Choice to mark: one object with a closure for each number of arguments, in place of a class that has every method itself (`perf-probes/entry/REPORT.md`, "8.3 Decisions", 6).

## F-377, the casts of `self`: reorganize

**Settled.**

- C2: true. `self` is bound at the plain trait type (`CodeGen.addSelf`), and `Conversion.holds` sets `TraitSelfType` aside, so `self` is converted as any value that is held at a trait. Since rung C there is no rule of its own for `self` in the code generator.
- C7: true, and F-639 has the clause's name.
- C8: true. `Conversion.holds` takes a type that names an opened size as it is; R-1689 holds the type.
- The map's open point on F-225 ("F-377 and F-385, which claims 11 and 12 rest on, were not read"): both hold what F-225 says of them.

**Fails.**

- **Consistency and scope,** C10: "nor where the value's type is a subtype of the declared type by `extends`". F-640 C7 and `Conversion.holds`: each arrow type, tuple type and type variable that is not the type held gets a cast, a subtype's value too. C10's first half repeats F-640 C6. Cut C10.
- **Evidence,** C12: "the pairs: `reviews/model-comparison/probe-2026-11-18.md`, "Point 1"". Point 1 is of two `self` arms compared by `.equals`. The pairs are "Point 2: a conditional whose arms are tuples that hold `self`".
- **Evidence,** C6: "verifies and runs: the tuple is made at the type wanted, and each element is converted into its own there". The runs are the probe's of 2026-11-18, on the code before rung C, which gave another reason: no cast, a tuple at the arms' own types. The mechanism given now is read in the code (`CodeGen.pushTuple`). No gated test runs the shape. `one_library_tests/SelfTypeFromBound` holds it for the checker alone, and `compiler_tests/TraitOwnMethodBesideInheritedCompiled` has such methods, `mnmx`, and calls none.
- **Ownership,** C3, C6, C9: they list the places at which `Conversion.convert` converts a value (argument, binding, assignment, result, arm, function expression, tuple, field). F-640 C4 and C5 own the list for every value, and F-553 owns the setter's. A reader who has the opening, C2 and F-640 decides the same without them.

**What is left,** and changes a decision of somebody who writes a library body or a test:

- the opening;
- C2, with F-640;
- C4's examples in one sentence, since they show that such a body runs compiled with no workaround, `QQ comprises { Ratio }` and `StandardTotalOrder` among them, and C5 joined to them (its test is `SelfTypeReturnSelfRun`);
- C7, C8;
- the tests of these;
- the detail sections, with "Point 2" only if C6 stays, marked as the probe's run.

F-225, F-408, F-553 and F-639 cite the entry for the casts of `self`, or for bodies that return `self`. The opening and C4 still answer them. Do not merge it into F-640: a reader who searches for `self`, `comprises` or the self-type parameter does not find F-640's opening.

## F-385, the opcode from the class file: reword

**Settled.**

- C2, C4, C5: true (`MethodInstantiater.visitMethodInsn`, `interfaceByClassFile`). A missing file gives null, and the call stays an interface call. Nothing loads a class there.
- C6: true by reading. `interfaceByClassFile` opens and parses the file at each call site, and `xlationFor` keeps its answers in `stemToXlation`. `PLAN.md` cites the entry for this ("The class-file read of climb batch 33's rung Q …"), so the claim stays.
- C7: true by reading.
  - `StampingJUTest.testACallIsVirtualOnAClass` covers a generic object's call in a stamped template, `Shelf$Box`.
  - For the program shape I searched the three compiled test folders. The two nearest, `compiler_tests/InheritedAbstractMethodBoundSameName` and `one_library_tests/InheritedAbstractOperatorTraitParamSameName`, list a trait whose parameter is not bounded by the trait and which has no default body. `other_compiler_tests/MaybeTest16` has no `.test` file.
- The map's item on claim 4 (the skill's sentence that no test covers the generic object of R-1052): the sentence is gone from `revival-changes.md`. Nothing to do.

**Fails.**

- **Comprehension.** The opening ends "without loading the owner", and no sentence says why. A worker who edits the place would put the load back, as the team had it. The reason is in the detail section and in the code's comment: such an object's JVM superclass is the trait's default methods at the object, so the class that is named is being defined when the loader reads the call, and a load is circular, `ClassCircularityError` (`compile-ladder/rung-self-arm-closure/REPORT.md`, "1. What changed and why", item 3). C3 holds half of this. Say the choice that is wrong, to ask `Class.forName`, with its result.
- **Comprehension,** C4: "A descriptor's class is made for the operators among its type's static arguments, which its name holds between heavy angles: its template's file answers". Three referents in one sentence. Say: the class of a type's run-time descriptor holds the type's operator arguments in its name, as `Marked❮+❯$RTTIi`; it has no file of its own, so the file of its template, `Marked❮❯$RTTIi`, is read.

**Claims.** The opening can stay. C7's two halves (a generic object's call by the translation data; no test of the program shape) are limits and stand before the mechanism.

## F-640, one place converts a value: reword

**Settled.**

- C2 to C6, C9, C10: true (`CodeGen.compile`, `leave`, `ofArm`, `answered`, `forLabel`, `forExit`, `getFreeVars`; `Wanted`, `Left`, `Conversion.holds`; `OverloadSet.armAnswers`).
- C8: true (`InstantiatingClassloader.generalizedCastTo`). I found no decision that it changes beside the comment there. Candidate for removal.
- C11: true, and observed. `compiler_tests/TaskValueAtTypeVariable` and `OverloadedFnValueInBranch` (`exitedAt`) hold it (the rung's `SKEPTIC.md`, "Findings and repairs", 1 and 2).

**Fails.**

- **Scope,** C7: "each arrow type, tuple type and type variable that is not the type held gets a cast". A cast to a type variable is written as a `CHECKCAST` of its name. At an instance that is an arrow or a tuple type the class loader makes it a `CHECKCAST` of the interface, and not the conversion, and the call dies (R-1827, open). Add the bare verdict with the row. A worker who relies on the sentence would think that the variable is served.
- **Scope,** C12: "Casts that no expression's value needs stay at their places: in the bridges and forwarding methods, at a dispatch method's arguments, and at a receiver …". The probe's list, `perf-probes/place-and-form/REPORT.md`, "4. The function that converts", has two more: the elements of a varargs array (`emitVarargsArray`), and `callAbove`. The landed `callAbove` casts the result of a call that goes to a covering function (F-677), and not the callee's closure as the report says. Name the two, or say "among them" and point to the report.
- **Comprehension,** C1: the opening has two claims. "The compiled path's code generator converts a value in one place, `Conversion.convert`" is the opening. The rest is the first sentence of the body.
- **Comprehension,** C11, its last part: "and code that stands in a class of its own, a task's or a function expression's, and converts a value to a type that its own text does not name gives the class that type's static parameters too …, else the class names a `T` that no instance fills, 'NoClassDefFoundError: T$RTTIc', and of a task only where it is forked, at two threads and more." One sentence with four conditions. Split it: what the class must be generic over; what happens else; that a task shows it only at two threads and more.
- **Ownership,** the same part of C11: what a task's class is generic over is F-135's subject, whose text says "the enclosing declaration's static parameters that the task uses", without the type wanted. F-605 holds the function that makes the template. Both are outside the chunk. Keep the claim here as a sentence of its own, with its test, and name F-135 as its home in `proposals.md`.

**Claims.**

- C11, the first part: "calls `compile`, never `accept`" and "the checker writes no type assumption to get a cast" are the choices that a later worker would get wrong. No skill holds the first yet; `climb-batch-46/RECORD.md`, "Rules from the rungs", C, hands it over. Keep it and list it in `concepts.md`.
- Choices to mark: the type travels with the value, and the type wanted is the chosen declaration's, never the expression's own (`perf-probes/place-and-form/REPORT.md`, "3. The decisions", 5 and 6).

## F-669, one evaluator of arguments: reorganize

**Settled.**

- C1: true for each call in the source. `evalArguments` has six callers: an operator, a generic method, a dotted call, a call under a type assumption, a call at an opened size, and `emitFnApp`, for functions and closures. The body of a native binding (`forNativeOperation`) passes its parameters by itself. It is no call in the source.
- C2, C3, C4, C9: true (`Taken.java`, `takenBy`, `evalVarargs`). C4 holds for a named function or operator and a plain dotted method. The call of a dotted method with static parameters of its own ignores the answer, which is R-1764, and F-636 names it.
- C6: true. F-350 points here for `evalBeside`, so it stays here.

**Fails.**

- **Ownership,** C7: "An operator with a varargs parameter forks too, as the list display's, so the effects of its operands come in any order, as under walk." F-350 holds it with the same test ("an operator with a varargs parameter as any other: `one_library_tests/OneLibraryVarargsOperandsFork`"), and the specification lets the effects come in any order (F-19). Cut it, with that test.
- **Ownership,** C6, its end: "and forks them (`forkBeside`) where `ParallelismAnalyzer` says so" is F-350's subject. A pointer.
- **Ownership,** C3, its first half: "`Taken.at(domain)` is nothing at `()`, a tuple's elements at a tuple type and one value at any other type" is F-636's rule in other words. Keep the name with the pointer. `Taken.whole`, which a generic operator or method needs, is said here alone and stays.
- C5, the list of what it serves, says "every compiled call" again. I found no decision that needs it.

**Claims.**

- C8 and C9 stay. C9 is what rung C2a of the representation program has to know.
- F-636 and F-669 are the behaviour and the mechanism of one thing. F-636 is outside the chunk. Leave both, and say so in `proposals.md`.
- The tests that stay hold: `EnclosingOperatorTupleParameter` and `GenericOperatorTupleOperandCompiled`, one value for one parameter (the first is F-636's too); `OneLibraryVarargsOneArgument`, the varargs argument, F-636's; `MethodNeverReturnsCompiled`, a call that never returns, F-640's subject and no claim of this entry. Keep those that hold a claim that stays.

## F-672, a union or an intersection at the JVM: reword

**Settled.**

- C2, C3: true. `ManglingClassWriter.erases` answers true. `CodeGenClassWriter.erases` answers false for a class whose name holds static brackets. A constructor's name is left alone in both writers.
- C4, C5: true. `STypesUtil.resultAsWritten` keeps the declared result where it holds a union or an intersection, and `DeclarationChoice` gives the call `reduced(...)`. `CodeGen.answered` leaves the value at the declared result, and `Conversion` casts it.
- C6: true. `TypeNormalizer` does not simplify an intersection in an `Overloading`, an `FnRef` or an `OpRef`, and `TreeCheck`'s rule `NORMAL` lets the type of a chosen declaration pass. The place where a worker would make the mistake is `STypesUtil.inferStaticParamsHelper`, which `resultAsWritten` serves. Name it.
- C7, C8: R-559, R-1829, R-1830 and R-1831 hold what the entry says.

**Fails.**

- **Comprehension,** C1: the opening has three claims in 195 characters. "The JVM type of a union or an intersection is `Object`, in a method's declaration as in each call of it" is the opening. The text at the end of the name, and the template that keeps the type, begin the body.
- **Ownership,** C7: "(R-1472; a descriptor for one has to answer all its members in `RTTI.unionMembers`, by which a call tests a union, or the call runs the less specific declaration in silence)". This is how to repair the row's defect. R-1472 has the first half ("A factory for an array of them closes it, with all in `unionMembers`"). Move the consequence into the row's line in the same rewrite, and leave "a union of three has none either (R-1472)". If the row is left as it is, the half sentence stays here: `climb-batch-46/RECORD.md` names F-672 and R-1472 as its two homes. When the row is rewritten, read it whole. It names no entry and no decision.

**Claims.**

- C8 can be a bare verdict: an object made at such a union is not of the type at the one type that the union is equal to (R-1831).
- Choice to mark: the name follows the result as it is declared, not the reduced type (`compile-ladder/rung-run-time-alone/REPORT.md`, "5. Decisions", 2, with the way not taken: stamping would have to read a hierarchy of class files to name a method).

---

## For the skill writer

Each of these sentences of `.claude/skills/fortress-repo/references/compiler.md` is false by an entry of this chunk. `climb-batch-46/RECORD.md` hands the rungs' lists over, so this only gives the lines at `3d82b9173c`, for `concepts.md`:

- `:72` and its three points: "But a call can run the less specific body, with no error, where an inherited overload of the name is one of these (ledger R-1464)". False by F-455 (R-1464 is closed). It also cites F-490, which is merged into F-455.
- `:119`: "But there it stops with `OptionUnwrapException` on a varargs method, or a generic varargs function, where another declaration of its name has the same number of parameters". False by F-455: a varargs method is refused with a message only where some arguments fit both (R-1086), and a generic varargs function with a message (R-1228).
- `:122`: the whole point on `override` with static parameters (R-1106). False by F-455: what is refused is an override between a varargs method and one without the same varargs parameter (R-1725).
- `:159`: the whole point on a generic operator at a pair (R-1056). False by F-669: `GenericOperatorTupleOperandCompiled` runs it.
