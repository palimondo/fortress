# Cold read of `tmp/batch-46-facts/dispatch/clean.txt`

Read with `CLAUDE.md`, `fortress-repo/SKILL.md`, and the skill's `references/` without `revival-changes.md` and `sources.md`. Ten entries, all facts. No code, record, history or report was opened, so every reading below is of the text alone.

In "Could not resolve", **term** means a concept or a project word that neither the entry nor the skill explains, and **wording** means a phrase that is unclear or has two readings. Where I could guess the meaning, the guess is given.

Terms that come up in several entries, and that the skill does not hold:

- **finder** (F-667, F-455): never explained. Guess: the JVM method that a call of a generic method reaches, and that finds or makes the method's instance at run time.
- **opened** size, opened variable (F-667, F-377, F-640): never explained. The skill speaks of a "fresh size or type" that the checker gives to a `where`-clause variable of a `comprises` clause at a call. Guess: the same thing.
- **schema** of a declaration (F-664, F-669): never explained. Guess: the declaration's type with its static parameters still in it.
- **stamp, stamping** (F-672; `Stamping` in F-385): never explained. The skill's "stamp" is something else, the hash of the build. Guess: the class loader's making of an instance from a template.
- **bridge** (F-667, F-640; F-455 half explains it as "a bridge to another slot of the value"): known from Java, and the guess fits.

## F-664

- **Established:** After the check, a dotted method call, a field read and an assignment to a field each carry in the syntax tree the one declaration that the checker chose. What is carried is an `Overloading`: the declaration's unambiguous name, its arrow type at this call and, for a method, its schema. The name is as the caller sees it: plain for the component's own declaration, with the api's name in front for an imported one.
- **Conditions:** The checked tree, so the compiled path. It holds for dotted forms only. A call of a function or an operator holds the list of the declarations that it can reach, and of the chosen one only the arrow type. The code generator so far uses the type and the schema, and not the name.
- **Consequence:** Take a dotted call's declaration from the tree. Do not look it up again by type or by name. If I add a pass that rewrites a field read or an assignment into a call, I hand the `Overloading` on. For a function or operator call I cannot rely on it. The name leads to the api and not to the component that implements it; that is a worker's choice, open to the curator.
- **Evidence:** `compiler/ChosenDeclarationJUTest` for the dotted calls; the limits only by reading the code.
- **Could not resolve:**
  - "its schema at the bounds of its static parameters": term and wording. Either the bounds are put in for the static parameters, or it is the generic type together with its bounds.
  - "assignment to a field hold the declaration": wording. Only `MethodInvocation` and `FieldRef` are named. Guess: the `FieldRef` on the left side of the assignment holds the setter. The text does not say, nor what a compound assignment, which reads and writes, holds.
  - "for the dotted calls" in the evidence: wording. It is open whether the test also covers field reads and assignments.

## F-667

- **Established:** `Entry.of(declaration, place, instance)` is the one function that answers in which JVM method a declaration's compiled code is: class, name, signature, kind of JVM call, and for each JVM parameter and the result its source parameter, descriptor and form. The only form today is one boxed reference. The place tells which of the declaration's several JVM methods is meant (`FUNCTION`, `METHOD`, `BODY`, `INIT`). The instance is the list of static arguments, the type's first.
- **Conditions:** Three users ask it: the writers of a declaration's own code, the arms of dispatch methods, and function values that have a declaration. Not yet users, and so still making names by themselves: the class plan's slots (except inherited generic methods), the forwarding methods, calls of functions and operators, calls at an opened size, varargs calls, dotted calls, and some values (a Java function, a coercion, a function whose `where` clause introduces a variable).
- **Consequence:** To learn where a declaration's code is, ask `Entry`. Do not add an unboxed form in `Entry` alone, because the places in the list of limits would not follow. When a caller's static arguments go to another component's declaration, pass them through `Entry.writtenIn`, else the run dies with `NoClassDefFoundError`. Never read the instance back from a name (a worker's choice, open to the curator).
- **Evidence:** `compiler/codegen/EntryJUTest` against the class files of a compiled program; `compiler_tests/ImportedGenericAtOwnType`; the limits by reading the code.
- **Could not resolve:**
  - "finder", "opened size": terms (above).
  - "slots": term here, though F-455 explains it and is cited.
  - "for its slots, but for an inherited generic method": wording. Read as "except"; "for ... but for" made me read it twice.
  - `forwardToMember`, `forwardToPrincipal`: term. The entry says that these write methods, but not what is forwarded to what.
  - `Entry.writtenIn`: wording. What it does is only to be inferred from the failure. Guess: it writes the component's name into the static arguments' type names.

## F-668

- **Established:** On the compiled path, a trait `T`'s method that is not in its api still reaches objects of other components. The component of `T` writes one extra interface, `T$UnexportedMethods`, that holds all such methods as JVM default methods. Objects of `T`'s own component write these methods into their own class.
- **Conditions:** Compiled, both libraries. Four holes: an unexported method beside an exported one of its name gets no default method (R-1695); one that replaces an exported method of a supertrait loses or wins by the order of the `extends` clause, silently (R-1264); two traits that each narrow the method make the call die (R-1820); a method of that name in the object's own component replaces it (R-1809, also under walk).
- **Consequence:** Do not move these methods into the trait's own interface: that interface must have no method with code, else every program under the one library dies at start with `ExceptionInInitializerError`. Do not move them into the trait's class either: a superclass's method beats a more specific default method. A test against the prelude does not show the first fault, so use `one_library_tests/`.
- **Evidence:** Five named tests of `compiler_tests/`; the start failure was observed once in a probe's build; the details in the two reports.
- **Could not resolve:**
  - "The interface beside the trait's is a worker's choice ... with the two other ways": wording. The entry has just shown that two other places are wrong. If the "two other ways" are these two, nothing is left to choose; if they are others, the entry does not name them.
  - "one beside an exported method of its name gets no default method": wording. The effect on a program is not said (does the call die, or does the exported method run?).
  - "The trait's class": wording. That a trait compiles to an interface and also to a class is nowhere said here; F-455 implies it.

## F-455

- **Established:** `ClassPlan` alone decides, from the checker's index, which methods the JVM class and interface of a trait or an object contain, and what each does. Every method declaration that the type has, own or inherited, asks for a slot, which is a name with a JVM descriptor. The slot is answered by the most specific declaration that the type provides and that takes every call of the asking one, together with more specific ones that an argument can reach. So a call through any supertrait runs the right declaration, whatever the order of the `extends` clause.
- **Conditions:** Compiled path, both libraries. Not in the plan: top-level functions, and the functional forwarding methods, `forwardToMember` and `forwardToPrincipal`. The class loader still changes instances of generic types (F-409, F-378). A trait's class leaves out two kinds of slot, which the objects below hold. The order of `extends` still counts for methods that the api does not declare (R-1264). Open defects: R-1310, R-1821, R-1389, R-1086, R-1725.
- **Consequence:** Add a new kind of class method as a line in `ClassPlan.slots` and a case in `writePlanned`, not as a pass of its own, else the bridges miss it. Compare two declarations of a type with the `MemberOracle`, never with a plain `OverloadingOracle`, else a dispatch can recurse without end. `compare.sh` checks class files against the plan; its exit code 1 with the three named tests alone is the known state. Two choices are a worker's: slots by name and descriptor with bridges, and one analyzer for all conditions.
- **Evidence:** The named tests; `perf-probes/class-plan/compare.sh` at `8f49b59287`; the rest by reading the code.
- **Could not resolve:**
  - "at the type's instance": wording. Either the type at its own static parameters, as in the template, or at the actual static arguments of a loaded class.
  - "finders": term (above). `functionalForwardingMethod`, `forwardToMember`, `forwardToPrincipal`: terms.
  - "one analyzer holds all conditions for the order of the arms": term and wording. "Analyzer" appears only here. Is it the `MemberOracle`, a part of it, or a type analyzer of the checker? What the other way would be is not said.
  - "one whose name and descriptor the static method with the code of another declaration has": wording. Understood only from the example (`m()` in `Node` becomes a static method that takes a `Node`, like `m(x: Node)`).
  - "the team's dispatch paper": wording. Which paper is not said.
  - The three differences of `compare.sh`: wording. Whether they are harmless or faults is only in the cited note.
  - The entry is very long. "How it works", the oracle and `compare.sh` are three subjects, and I had to read it three times to find the limits.
- **Beside the skill:** `references/compiler.md` says that the code generator refuses an `override` of or by a method with static parameters of its own (R-1106), and that a call can run the less specific body where an inherited overload is generic (R-1464). The entry names tests of both as running (`OverrideGenericMethodCompiled`, `GenericMethodNarrowedBySubtrait`) and cites neither row. A worker who has both texts cannot tell which one is the present state.

## F-473

- **Established:** In compiled code, an overloaded function's name used as a value is a function that dispatches among the declarations at run time, as a call of the name would. If a declared arrow type receives it, the value is the dispatch among one chosen declaration and the more specific ones: the most specific non-generic one whose domain contains the receiving domain or, with written static arguments, the one that fits at them. If no arrow type receives it, the value covers all the declarations, with one closure for each number of arguments, joined in one `OverloadedFunction` object.
- **Conditions:** Compiled path, both libraries. With no receiving arrow type it is refused, with a message, where static parameters are not written or a declaration has varargs (R-1420), where no least specific declaration exists for a number of arguments (R-1574), or where a tuple parameter stands beside as many single parameters (R-1310). Inside a tuple it dies at run time (R-559). With written static arguments the value can run a declaration that they leave out (R-1257). The checker refuses an unwritten reference when one declaration is generic, unless a plain one fits the receiving type (R-1009).
- **Consequence:** I can pass an overloaded name as a value and count on dispatch, also to another component's more specific declaration. Giving the place an arrow type avoids most refusals. The joining object, in place of a class with every method, is a worker's choice, open to the curator.
- **Evidence:** The many named tests; the route by reading the code.
- **Could not resolve:**
  - "the dispatch below the most specific declaration": wording. Guess: among that declaration and all more specific ones.
  - "those whose arrow types the reference has": wording. Guess: the checker types the reference as an intersection of arrow types. The skill does not say so, and neither does the entry.
  - "In a tuple, such a name dies at the run": wording. "Such a name" is either any name that no arrow type receives, or one of the refused kinds just listed.
  - "That one object joins the closures, in place of a class that has every method itself, is a worker's choice": wording. It reads first as "that one object".

## F-377

- **Established:** In a trait whose `comprises` clause lists types, or that has a self-type parameter, the checker lets `self` stand for a listed type or for that parameter. The code generator holds `self` at the trait and casts it at the place that wants the other type, by the general `Conversion.convert`. So default bodies such as `den(self)`, `twin(self): S = self` and the `MIN` and `MAX` bodies verify and run.
- **Conditions:** Compiled path. Only `self` and a `typecase` clause's name get this reading; another variable declared at the trait is refused where a listed type is expected. A trait that lists a type at a `where`-clause variable: with a size variable there is no cast; with a type variable the call dies (R-1689).
- **Consequence:** Write such default bodies directly, without a workaround. Do not add a special rule for `self` to the code generator.
- **Evidence:** The eight tests listed and `compiler_tests/SelfTypeReturnSelfRun`; the route by reading the code.
- **Could not resolve:**
  - "the cast names the type at the opened variable, which no value has": term, "opened" (above).
  - "`self` gets no cast if the variable is a size": wording. It is not said whether the program then runs or fails.
  - "where the parameter is an object type": wording. A parameter is not a type; from the example, the static argument for it is an object type.
- **Beside the skill:** `references/compiler.md` says that the checker refuses a listed type's getter read on `self` (R-1071). The entry gives no hint of it, so I would expect `self.d` to work.

## F-385

- **Established:** When the class loader makes an instance from a template and a call's owner becomes a plain class name, it decides between an interface call and a virtual call by reading the "is an interface" flag in the owner's class file, without loading the owner. The owner is the type that the call names as the method's.
- **Conditions:** Calls in templates that are being instantiated. With no class file of that name, as for `()`, it stays an interface call. For a generic object the answer comes from the generic translation data; no test runs a generic object that lists a self-typed trait first. For a run-time descriptor's class with operator arguments, the template's file is read. There is no cache, and the cost is not measured.
- **Consequence:** Never use `Class.forName` for this question: the owner can be the class that is being defined, and the run dies with `ClassCircularityError`. The way of choosing is open to the curator.
- **Evidence:** `compiler_tests/SelfTypeParameterReceiverRun`; `runtimeSystem/StampingJUTest`, `testACallIsVirtualOnAClass`; the rest by reading the code.
- **Could not resolve:**
  - "an object that lists a self-typed trait first has that trait's default methods at the object as its JVM superclass": wording. Methods are not a superclass. Guess: the trait's class, instantiated at the object, is the superclass.
  - "it landed at a default of a batch's plan": term. Guess: the plan named a choice that held as long as the curator did not answer.

## F-640

- **Established:** All conversions of an expression's value in the code generator go through `Conversion.convert`. The one who compiles an expression gives the type that is wanted (`Wanted`), the method of the expression's kind says at what type it left the value (`Left`), and `CodeGen.compile` converts from the one to the other. The type wanted is that of the taker: variable, field, declared result, the chosen declaration's parameter.
- **Conditions:** Compiled path. No cast is made where `Conversion.holds` says so (same type, `Any`, unions, intersections, types with an opened size, interface traits, a known superclass). Arrow types, tuple types and type variables get a cast unless the type is the same. That cast dies at a type variable whose instance is an arrow or a tuple type (R-1827). Casts that no expression's value needs stay elsewhere: bridges, forwarding methods, dispatch arguments, receivers with a payload class, varargs elements, `callAbove`.
- **Consequence:** A new expression kind's method reports what it left, casts nothing itself, and compiles its parts by `compile`, never by `accept`. The checker adds no type assumption to force a cast. If a task's or function expression's class converts to a type with a static parameter that its text does not name, the class must be generic over it too, else `NoClassDefFoundError: T$RTTIc`, for a task seen only at two threads or more. Two choices here are a worker's.
- **Evidence:** The named tests; the rules of the cast by reading the code.
- **Could not resolve:**
  - "converts a value": wording. All that is described is a JVM cast. Whether `convert` also does a Fortress coercion or boxing is not said, and the skill uses "convert" for coercions ("A value is converted only where no declaration fits without it").
  - "or for the whole's own type where any is wanted": wording. Either `ANY` of `Wanted`, or "where any type at all is wanted". The first fits better.
  - "or a value held at a type, null where nothing is known of it": wording. Is the type null, or the `Left`?
  - "a type that names an opened size": term (above).
  - "a call whose range is the empty type": term. Guess: the type that the skill calls `Bottom`, and not `()`, which a reader can also take for "empty".
  - "covering function": term, explained by the pointer F-677 only.

## F-669

- **Established:** `CodeGen.evalArguments` puts the arguments of every compiled call on the JVM stack. The call describes by a `Taken` what the target's JVM parameters take, and the evaluator answers with a `Taken` of what it left, from which the call names the method. Expressions that stand side by side go through `evalBeside`, which compiles each for its place's type and forks them where F-350 says.
- **Conditions:** Compiled path. What was asked and what was left differ only for varargs. A dotted method with static parameters of its own ignores the answer, so its varargs call dies (R-1764). `Taken` comes from the call's domain and not from `Entry`.
- **Consequence:** A new kind of call uses `evalArguments`, with `Taken.at` or `Taken.whole`, and names its method from the answer. No own evaluation code, and no state kept in a field between two methods.
- **Evidence:** Two tests for one value at one parameter, two for varargs; that every call goes through it by reading the code.
- **Could not resolve:**
  - "follows the form that a parameter's type gives its argument": wording. The sentence says nothing without F-636. Guess: a tuple parameter is spread into its elements.
  - "of an operator with static arguments with a look at its schema": wording, and the term "schema". Guess: for an operator called with static arguments, the declaration's generic type is consulted too.
- **Beside the skill:** `references/compiler.md`, "Traps of the compiled path", says that a generic operator whose one parameter has its type parameter's type dies on a pair with `NoSuchMethodError` (R-1056), "Write no such call". The entry says that `Taken.whole` serves this very case, and names `GenericOperatorTupleOperandCompiled` as its test. One of the two is not the present state.

## F-672

- **Established:** On the JVM, a union or an intersection type is written as `Object` in a method's signature, both where the method is declared and where it is called. To keep methods apart, the type's text is added to the end of the method's name, except for a constructor. The name uses the declaration's result with the static arguments put in and not simplified, so `orNone[\String\]` is named with the union of `String` and `String`. The checked tree therefore holds two types for the call: its own, simplified to `String`, and the chosen declaration's, not simplified. The value is cast between them.
- **Conditions:** Compiled path. In a template the type stays until the instance is made. Intersections in certain positions (R-559) and unions of three (R-1472) have no run-time descriptor. Open defects: R-1829, R-1830, R-1831.
- **Consequence:** Never simplify the type of the chosen declaration, else the call names a method that does not exist. Use `ManglingClassWriter.erases` for the question whether to erase. That the name follows the unsimplified result is a worker's choice, open to the curator.
- **Evidence:** The six named tests; the rule and the two types by reading the code.
- **Could not resolve:**
  - "until it is stamped", "stamping": term (above).
  - "an intersection as a static argument, an element of a tuple or an arrow's range has no run-time descriptor": wording. Either an intersection in one of three positions, or three separate things that have none. The first makes sense.
  - "The type's text ends the method's name": wording. The entry goes on to speak of the result only. Whether a parameter's union also goes into the name is not said.
  - "to reduce the type of the chosen declaration, as in `STypesUtil.inferStaticParamsHelper`": wording. Either this method does the reduction today, for another purpose, or it is the place where one would be tempted to add it.
  - "keeps its result as it is declared": wording. The example `orNone` declares no result type, so its result is the one that the checker inferred.
