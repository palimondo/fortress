# Cold read 2: the ten facts of `tmp/batch-46-facts/dispatch/clean.txt`

Read with `CLAUDE.md`, `SKILL.md`, and `references/` without `revival-changes.md` and `sources.md`. All ten are facts. In "Could not resolve", "concept" is a language or implementation term that I lack and did not find in the skill; "wording" is a sentence that I could read two ways or had to read again. "Resolved on rereading" is a wording that cost time but has one reading.

A formula in eight of the ten entries (not in F-377 and F-669), "is a worker's choice, which the curator has not decided", I read so: the code does it this way now, no decision binds it, and it can be reopened with evidence.

## F-664 The declaration that the checker chose, in the checked tree

**Established:** After type checking, the syntax tree itself records which declaration a dotted method call, a field read or an assignment to a field was resolved to. The node (`MethodInvocation`, or `FieldRef`; in an assignment the `FieldRef` on the left) holds an `Overloading` with three things: the declaration's unambiguous name, its arrow type at this call, and for a method its generic arrow type with every static parameter, the trait's too, replaced by its bound. The name is as the caller sees it: plain for a declaration of the same component, prefixed with the api for an imported one.

**Conditions:** Dotted calls, field reads and field assignments only. A call of a function or operator holds the set of declarations that it can reach, and of the chosen one only its arrow type. The code generator so far uses the two types, not the name. For an imported declaration the name leads to the api, not to the component that implements it; that is a worker's choice.

**Consequence:** Do not search again for a dotted call's declaration by its type or its text: read the node. A change of the checker writes the choice in one place, `Functionals.chosenMethod`, and `DesugaringVisitor` must hand it on. Do not expect the same of a function or operator call.

**Evidence:** `compiler/ChosenDeclarationJUTest` for method calls, field reads and assignments; the limits are only read in the code.

**Could not resolve:** Nothing that blocks. Wording, resolved on rereading: "`MethodInvocation` and `FieldRef`, of an assignment the one at its left side, have an `Overloading` for it" (the inserted phrase breaks the sentence, and "it" is only clear from the title). "The steps of the rung": which rung is not said (a planned one, I take it).

## F-667 `Entry.of` says in which JVM method a declaration's code stands

**Established:** `Entry.of(declaration, place, instance)` is the one function that answers class, name, signature and kind of JVM call of a compiled declaration's code, and for each JVM parameter and the result which Fortress parameter it is, its descriptor and its form (today always one boxed reference). The place picks among a declaration's JVM methods: `FUNCTION`, `METHOD`, `BODY`, `INIT`. The instance is the list of static arguments, the type's before the declaration's own; an empty one means the static parameters themselves, for the writer of a template.

**Conditions:** It serves the writers of a declaration's own code, dispatch arms, function values with a declaration, the call inside a `forwardToMember` method, a call of an assumed trait's body, and a call to a covering function. Several places still make their names without it: `ClassPlan`'s slots, the forwarding methods themselves, ordinary function and operator calls, a generic function at an opened size, varargs calls, dotted calls, and as values Java functions, coercions and functions whose `where` clause introduces a variable. So `FUNCTION` describes what a call `f(x)` reaches, although that call does not ask.

**Consequence:** Ask `Entry` and do not build such a name by hand. Do not give a parameter another form (an unboxed one) in `Entry` alone, since the bridges, forwarding and abstract methods would miss it. When a caller's static arguments go to another component's declaration, pass them through `Entry.writtenIn`, else the program's type is looked for in the library and the run dies with `NoClassDefFoundError`. Changing a name rule means changing the listed places too.

**Evidence:** `compiler/codegen/EntryJUTest` compares the answers with the class files of a compiled program; `compiler_tests/ImportedGenericAtOwnType` for the static argument of another component; the limits are read in the code.

**Could not resolve:**
- "covering function": concept, not in the skill. I could read it as a declaration that covers the overlap of two others (the Meet Rule's sense, which `SKILL.md` has), or as some function that stands above the chosen one (F-640 names `callAbove`). The entry only points to F-677. It touches one item of a list, so the fact stands without it.
- "finder" ("a finder where the method has static parameters"): concept, not in the skill and glossed in none of the ten entries. I guess a JVM method that takes the static arguments at run time and finds or makes the instance that holds the body. It matters here, since it is what `METHOD` answers for a generic method.
- "at an opened size": concept, the word is not in the skill. I take it for the fresh size that the checker gives a `where`-clause variable of a `comprises` clause (`compiler.md`, "The checker's gaps").
- "the design that turns the calls": wording. Probably "moves the calls listed in the limits onto `Entry`".
- What `Entry.writtenIn` does is only implied (it marks the types with the component in which they were written).

## F-668 A trait's method that its api does not declare, as a JVM default method

**Established:** On the compiled path, a method of a trait `T` with code that `T`'s api leaves out reaches objects of other components through a separate interface, `T$UnexportedMethods`, as a JVM default method. An abstract one stands in the trait's own interface. Objects of the trait's own component write such methods into their class themselves.

**Conditions:** Defects remain: an unexported method beside an exported one of the same name gets no default method, and its call can die (R-1695); one that replaces an exported method of a supertrait loses or wins by the order of the object's `extends` clause, silently (R-1264); an object with two traits that each narrow the method dies at the call (R-1820); a method of the same name in the object's own component replaces it, under walk too (R-1809). The separate interface is a worker's choice.

**Consequence:** Do not move the method into the trait's own interface: the JVM then initializes that interface with each class, the initializer can ask for an object still being initialized, and under the one library every program dies at its start with `ExceptionInInitializerError`. The prelude does not show this, so a test under the prelude proves nothing here. Do not move it into the trait's class either, since the JVM prefers a superclass's method to a more specific default method.

**Evidence:** Five tests in `compiler_tests/` (`UnexportedTraitMethods` and the others named); the start-up death was seen once, in a build of the probe.

**Could not resolve:**
- "two traits which each narrow the method": wording. Narrow its result, or its parameters? F-455 says "narrows the result" where it means that. The defect is still clear: the JVM finds two default methods and neither wins.
- Resolved on rereading: "one beside an exported method of its name", "where one replaces", "the one or the other": "one" changes its referent within the sentence.

## F-455 One plan, `ClassPlan`, for the methods of a compiled class and interface

**Established:** `ClassPlan`, made from the checker's index, decides which methods the compiled class and interface of a trait or object hold, and what each contains. Each declaration that the type has, own or inherited, asks for a slot, a name plus a JVM descriptor at the static arguments in force. The slot is answered by the most specific declaration that the type provides and that takes every call of the slot, dispatching to more specific ones that the arguments can reach. So a call through any supertrait runs the declaration that the type provides, also for generic, result-narrowing, `override` and tuple-parameter methods.

**Conditions:** Compiled path, both libraries. The order of the `extends` clause matters only for methods that the api does not declare (R-1264). The plan leaves out the component's top-level functions and the forwarding methods of the component's class; at an instance of a generic type the class loader drops one of two methods that coincide and adds one for a parameter that becomes a tuple. A trait's class leaves out two kinds of slot, which the objects below then hold. Open defects: another number of parameters (R-1310), a condition of a method's `where` clause (R-1821), clashing finders (R-1389), refusals with varargs (R-1086, R-1725). Slots as name plus descriptor, and the order of the arms with all conditional supertypes taken as holding, are workers' choices.

**Consequence:** A new kind of method in a class is a line in `ClassPlan.slots` and a case in `CodeGen.writePlanned`, never a pass of its own. Compare two declarations of a type with a `MemberOracle` and not with a plain `OverloadingOracle`, else a dispatch can call itself without end. After a change, run `perf-probes/class-plan/compare.sh`: exit code 1 means a difference that `known.tsv` does not explain. Over the compiled suites the four tests named give such differences already, so there the exit code is 1 even on a sound tree, and one reads whether others are listed.

**Evidence:** The tests named for each case; the endless dispatch was seen in runs; `compare.sh` at `f65be402a1`; the rest is read in the code.

**Could not resolve:**
- "the finders of generic methods": concept, as under F-667.
- "one of two methods that meet": wording. "Meet" is the overlap of two domains elsewhere in the project; with the gloss "each method once in a class" I read "that get the same name and descriptor at the instance".
- "those of its clauses and of its conditional supertypes": wording. I take "its clauses" for its `where` clauses; `comprises` and `extends` are clauses too.
- The entry says that a call through any supertrait runs the right declaration "also a generic one", and that an `override` of a generic method compiles (`OverrideGenericMethodCompiled`). `references/compiler.md` says that an inherited overload with static parameters of its own can run the less specific body (R-1464), and that an `override` of or by such a method is refused (R-1106). Neither text mentions the other, so a worker with both does not know which holds now. I took the entry as the newer.
- Resolved on rereading: "one whose name and descriptor the static method with the code of another declaration has" (the example `m()` beside `m(x: Node)` gives it); "It lists a difference that a line of its `known.tsv` explains under that line's row"; the `f65be402a1` sentence, which says "none that is new" for the libraries and "those of four tests" for the suites.
- The entry is one paragraph of about twenty subjects. The rule for the work ("What it means for the work") stands past its middle, and I found it only on the second pass.

## F-473 An overloaded function as a value is a dispatch among its declarations

**Established:** When compiled code uses the name of an overloaded function as a value, the value dispatches at run time among declarations, as a call does. If a declared arrow type receives it, the value covers one declaration, the most specific without static parameters whose domain holds the receiving domain (or, with written static arguments, the one whose arrow type fits), plus all more specific ones. If no arrow type receives it, as in `f = hh` or at a parameter of type `Any`, the value covers the declarations that the checker's intersection type lists, with one closure for each number of arguments.

**Conditions:** Compiled path, both libraries. With no receiving arrow type, refused with a message: unwritten static parameters or varargs (R-1420), no least specific declaration at some number of arguments (R-1574), a tuple parameter beside as many single parameters (R-1310); the run dies where the name stands in a tuple and can die at a parameter whose type is a type parameter (R-559). Elsewhere: written static arguments can still run a declaration that they exclude (R-1257), and the checker refuses an unwritten reference if one declaration is generic, unless a plain one fits (R-1009).

**Consequence:** Such a value runs the most specific declaration for its actual arguments, also one of another component, so do not treat it as a reference to one fixed declaration. To be safe, give the reference an arrow type, or write its static arguments. A change of this goes into `CodeGen.overloadedValue`; the object that joins several closures is `OverloadedFunction`, typed by `ArrowRTTI.Intersection`, a worker's choice.

**Evidence:** The many tests named under `compiler_tests/` and `one_library_tests/`; the route is read in the code.

**Could not resolve:** Nothing that blocks. Wording: "the dispatch method that the caller's set has there": there is no call in a reference, so I take "the caller's set" for the overload set of the component in which the reference is written, and "there" for the chosen declaration. Resolved on rereading: "the declaration whose arrow type at them the receiving type takes".

## F-377 `self` is cast where the checker reads it as a listed type or the self-type parameter

**Established:** In a trait whose `comprises` clause lists types, and in a self-typed trait, the checker lets `self` be used as the listed type or as the self-type parameter. The compiled code then holds `self` at the trait and casts it by the general `Conversion.convert` where a value of an object's type or a type variable is wanted. So default bodies such as `den(self)`, `twin(self): S = self` and the `MIN`/`MAX` pattern verify and run without a workaround.

**Conditions:** Only `self` and a `typecase` clause's name get this reading; a variable declared at the trait is refused where a listed type is expected. If the trait lists a type at a `where`-clause variable, a function call on `self` works for a size variable but dies for a type variable (R-1689). A getter or method that only the listed type has is refused on `self` (R-1071).

**Consequence:** Write such bodies directly. Add no rule for `self` to the code generator: the cast belongs to `Conversion`. Do not carry the pattern over to an ordinary variable of the trait's type.

**Evidence:** Nine compiled tests named (`ComprisesValueAtListedTypeCompiled` to `SelfTypeFromClosureRun`, and `SelfTypeReturnSelfRun`); the route is read in the code.

**Could not resolve:** Nothing that blocks. "the opened variable": concept, the word is not in the skill, but `compiler.md`'s fresh type "equal only to itself" fits the sentence ("which no value has").

## F-385 The class loader takes a call's opcode from the owner's class file

**Established:** When the class loader instantiates a template and meets an `invokeinterface` on a type that turns into a plain class name, it decides between an interface and a virtual call by reading the access flag in the owner's class file, and does not load the owner. So a default body of a self-typed trait can call a method on a value of the self-type parameter, even while the JVM is still defining that object's class.

**Conditions:** Without a file of the owner's name, as for `()`, the call stays an interface call. For a generic object the opcode comes from the generic translation data; no program test runs a generic object that lists a self-typed trait first. For a run-time descriptor's class with operator arguments the template's file is read. The read is not cached; its cost is not measured.

**Consequence:** Do not use `Class.forName` to ask whether the owner is an interface: in such a body the load is circular and the run dies with `ClassCircularityError`. If load time matters, the uncached read is a known place to look.

**Evidence:** `compiler_tests/SelfTypeParameterReceiverRun`; `StampingJUTest.testACallIsVirtualOnAClass`; the circular load was seen in a run of the old code; the rest is read in the code.

**Could not resolve:** Nothing that blocks. "a default of a batch's plan": wording. I read it as what the plan prescribed for the case that the curator says nothing.

## F-640 The code generator converts a value in one place, `Conversion.convert`

**Established:** Every expression is compiled by `CodeGen.compile(e, wanted)`: the caller says at which type it wants the value, the method for that kind of expression says at which type it left the value, and `Conversion.convert` puts in the JVM cast between them (at an arrow or tuple type a wrapping cast), never a language coercion. The wanted type is that of the place that takes the value: a variable, field, declared result, or parameter of the chosen declaration. Branches of `if`, `typecase`, `try` and `label` get the whole's wanted type, or the whole's own type if any will do. No cast comes at the same type, at `Any`, a union, an intersection, an opened size, a trait that the JVM knows as an interface, or a known superclass. Arrow types, tuple types and type variables always get one unless equal.

**Conditions:** The compiled path. At a type variable that stands for an arrow or tuple type, the cast passes only that exact type, and a value of a subtype dies (R-1827). Casts that belong to no expression's value stay where they are (bridges, forwarding methods, dispatch arguments, some receivers, varargs elements, the result of a call to a covering function).

**Consequence:** In the code generator, a method for a kind of expression reports what it left, writes no cast of its own value, and compiles its parts with `compile`, never `accept`. The checker adds no type assumption to get a cast. The class of a task or function expression must be generic over the static parameters of a type that it converts to, even if its text does not name them, else `NoClassDefFoundError: T$RTTIc`. For a task this shows only at two or more threads, so test with threads.

**Evidence:** Ten tests named, and `compiler_tests/TaskValueAtTypeVariable`; the rules of the cast are read in the code.

**Could not resolve:**
- `Wanted`'s `NOTHING` and `ANY`: wording. The entry explains `NEVER` and the held type of `Left`, and not these (nor `Left`'s own `NOTHING`). I infer that `ANY` is "any type will do, leave it as it is" and `NOTHING` is "no value wanted, drop it". But `ANY` can also be read as the Fortress type `Any`, which the same entry uses twice.
- "the type wanted is the chosen declaration's and never the expression's own": wording. It reads against the earlier sentence, by which the branches are asked for "the whole's own type" where `ANY` is wanted. I take the later one to speak of arguments only.
- "a covering function" (`callAbove`): concept, as under F-667. "a type that names an opened size": concept, as there.

## F-669 One evaluator, `CodeGen.evalArguments`, for the arguments of every compiled call

**Established:** All compiled calls put their arguments on the JVM's stack through `CodeGen.evalArguments(x, args, at)`. `at`, a `Taken`, says what the called JVM method's parameters take. `Taken.at(domain)` spreads a tuple into its elements and `()` into nothing; `Taken.whole(type)` passes one value, also for a tuple or `()`, as for a generic operator or method whose one parameter has a type parameter's type. The evaluator answers with a `Taken` for what it really left, and the call names the method from that. Expressions beside each other go through `evalBeside`, which converts each to its place's type and forks them where F-350 says.

**Conditions:** What is asked and what is left differ only for varargs, where the number of arguments decides which method is reached. A dotted call of a method with static parameters of its own ignores the answer, and so dies with a varargs parameter (R-1764). `Taken` comes from the call's domain (and for an operator with static arguments also from its generic type), not from `Entry`.

**Consequence:** A new kind of call uses this evaluator and names its method from the answer. Write no evaluation of arguments of its own, and keep no state between methods in a field of the code generator.

**Evidence:** `EnclosingOperatorTupleParameter`, `GenericOperatorTupleOperandCompiled`, `OneLibraryVarargsOneArgument`, `OneLibraryVarargsOverloadedFunction`; that every call goes through it is read in the code.

**Could not resolve:** Nothing that blocks.
- "the first values that one declaration binds": wording. I take it for the initial values of the variables of one tuple binding, `(a, b) = (e1, e2)`; "first" could also mean the first few of them.
- By the entry a generic operator now takes a pair as one value and a test runs it. `references/compiler.md`, "Traps of the compiled path", still says that this dies with `NoSuchMethodError` (R-1056). I took the entry as the newer.

## F-672 A union or an intersection is `Object` for the JVM, and its text ends the method's name

**Established:** In compiled methods and in calls of them, a parameter or result of union or intersection type has the JVM type `Object`, and the type's text is put at the end of the method's name, except of a constructor's. The text is that of the declaration's own type with the static arguments put in, not simplified: `orNone[\String\]` has the union of `String` and `String` in its name. The checked tree therefore holds two types for such a call: the call's own, reduced to `String`, and the chosen declaration's, unreduced, from which the method is named. The value is cast to the call's own type.

**Conditions:** Templates keep the type until the class loader puts in the static arguments. Such types lack a run-time descriptor in some places (an intersection as a static argument, a tuple's element or an arrow's range, R-559; a union of three, R-1472). Defects: a generic function with such a result used as a value (R-1829, R-1830), and an object made at such a union, which does not count as one at the equal simple type (R-1831). Naming by the unreduced type is a worker's choice.

**Consequence:** Do not reduce the chosen declaration's type in the checker (`STypesUtil.inferStaticParamsHelper`) or in a pass after it, else the call names a method that does not exist. One rule decides the erasure, `ManglingClassWriter.erases`: change it there.

**Evidence:** `compiler_tests/UnionTypeValue`, `UnionReturn`, `OverloadedFnValueCaptured`, `UnionAtInstance`, `IntersectionResultAtAny`, `one_library_tests/OneLibraryUnionResult`; the rule and the two types are read in the code.

**Could not resolve:** Nothing that blocks.
- "stamped", "stamping": concept, not in the skill in this sense (there a stamp belongs to a build). From the context it is the class loader's instantiation of a template.
- "make the type a smaller one", "makes the union smaller": wording. I read "allow a simpler form of it", not "a subtype"; "reduced" two sentences later gives it.
- Resolved on rereading: "is not of the type at the one type that the union is equal to" (as I read it, a `Box` made at the union of `String` and `String` is no `Box[\String\]`).

## Over all ten

- Terms that recur without a gloss and are not in the skill: "finder" (F-667, F-455), "covering function" (F-667, F-640), "opened size" or "opened variable" (F-667, F-377, F-640), "stamped" (F-672). A few words at the first use in each entry would settle each one.
- Two places where the entries and `references/compiler.md` say different things about the same case: inherited generic overloads and generic overrides (F-455), and a generic operator at a pair (F-669).
