# Cold read of the 47 entries of `clean.txt`

Read with `CLAUDE.md`, the `fortress-repo` skill's core and its `references/` (without `revival-changes.md` and `sources.md`) only. Under **Could not resolve**, "wording" marks unclear text, "term" marks a project word that neither the entry nor the skill explains, "concept" marks a language concept that I lack.

## F-27, walk's load check on three kinds of overload pair

- **Established:** When walk loads a program it compares overloads position by position, and beyond that it judges three kinds of pair more finely. (1) A generic declaration beside a plain one: compared by their declared domains, so the inner domain wins if its return type fits, equal domains are refused, and domains where neither is inside the other need a cover or whole-domain exclusion. (2) Two plain top-level functions that overlap: accepted when other declarations of the name, below both, together cover the overlap, after cutting it up by `comprises` clauses. A bounded generic without a `where` clause may be such a cover. (3) Two plain top-level functions, one of one parameter and one of several or none: the single parameter is taken to hold the argument tuple, and only the Return Type Rule is tested. A generic's own `where` clause narrows its domain.
- **Conditions:** Kinds 2 and 3 are for top-level functions, not methods. The cover search gives up, and refuses, at a cycle, 10,000 steps, 4,096 combinations, a symbolic type or an exception. Known wrong answers: a valid three-generic set of the POPL 2019 paper is refused (R-539), a generic with a `where` clause never covers (R-1580), a tuple type beside another parameter is not cut (R-1780), and beside an `opr`-generic declaration the Return Type Rule is missed (R-1573).
- **Consequence:** Expect 'fails the Meet Rule' or 'fails the Return Type Rule' for `f(x: Any): String` beside `f(a: ZZ32, b: ZZ32): ZZ32`. Close an uncovered overlap by a more specific declaration, or by a bounded generic without a `where` clause. The four listed departures are known defects, not finds.
- **Evidence:** eight named tests in `tests/`, four reports. The `where` clause part was seen in runs only and has no test.
- **Could not resolve:**
  - "three kinds of overload pair" (wording): the body then says that two generic declarations "are read on their declared domains too", so there is a fourth kind. I take the headline's three as this entry's, and the fourth as F-252's.
  - "at an exception from the type objects" (term): I take it as an exception thrown by walk's run-time objects for types. Neither the entry nor the skill says so.
  - "declared domains that exclude each other read whole" (wording): read as "that exclude each other when the parameter lists are read as whole tuples", with the help of `interpreter.md`.

## F-348, when a compiled component's class is initialized

- **Established:** The class of the program's own component is initialized before `run`, in one task on a one-thread pool that is made for it. So coercions of its numerals to a program's own type happen before the first output, outside any transaction, and tasks forked there run in place. An imported component's class is initialized only at its first use inside `run`, in whatever task and transaction uses it.
- **Conditions:** It holds for numerals whose place has a type without a type parameter. Other numerals are converted at their first evaluation, in both kinds of component. Top-level variables are not part of it: they are initialized at their first read, inside the reader's transaction (R-1751).
- **Consequence:** Do not rely on an imported component's coercion running before `run`. Its output comes late, its writes can be lost when an enclosing `atomic` throws, and a coercion that forks can stop the program at two or more threads. This is a defect (R-1797), since the root task was meant for imported components too. `NumeralCoercionSpawnImported` being green does not show it fixed.
- **Evidence:** the imported component's behaviour from runs, the cause from the code. The own component has a test, the imported one has none.
- **Could not resolve:**
  - "a numeral's place ... is so filled" (term): I read "place" as the position of one numeral in the source and "filled" as "its converted value is computed and stored". The entry never says it. F-347 and `compiler.md` do.
  - "can stop the program for good" (wording): a hang (deadlock) or an abort? I guess a hang.
  - A clash with the skill: `compiler.md`, "What the code generator does", says that the runtime initializes the class of each component that the program's classes name before `run()`. The entry says that this fails for imported components. The entry looks newer, but a worker with both texts has to guess.

## F-505, pedigrees and `drandom`

- **Established:** Every task, under walk and compiled, knows its place in the tree of tasks. The library's deterministic random functions `drandom` and `drandomZZ32` derive their numbers from that place, so a program draws the same numbers whatever the thread schedule, on one path. Walk and the compiled path count children differently, so their numbers differ from each other. The generator is a DotMix variant with constant cost for each draw.
- **Conditions:** The draws depend on the grain at which ranges split, a depth over 1,023 reuses coefficients (read in the code only), and nobody has tested the generator's statistics. A draw in an aborted `atomic` or `tryatomic` attempt is drawn again at the same place, so a block whose own draw makes it abort never ends. A top-level initializer draws in the task that first reads it.
- **Consequence:** Whoever makes walk run a group in sequence has to enter each element's child place (`BaseTask.enterChildPlace`), or draws become dependent on the schedule. Do not expect equal draws on the two paths: that question is open with the curator (R-1469), and `XXXDrandomTabulatePathsAgree` records it.
- **Evidence:** many tests on both paths, with pinned sums for the default grain. The generator was read in the code. Five reports.
- **Could not resolve:**
  - "LSS" (term): not introduced. I infer Leiserson, Schardl and Sukha.
  - "the draws depend on it by reading" (wording): I read it as "this is known from reading the code, not from a run".
  - "with several of the SplitMix paper's section-2.1 changes" (wording): the clause after the colon seems to list them, but which parts are SplitMix's and which the project's own is not clear.
  - "the grain knob" (term): the entry names F-506 for it but not the knob's name. I understand it as a setting for how many elements run in sequence.
  - The entry is very long, and "The choice a later worker would get wrong:" is followed by the right choice, not the wrong one. It takes a second reading.

## F-536, recording the class under construction (frames probe)

- **Established:** In an experiment, a small scratch patch told ASM's common-superclass computation about the class that is being written. The verifier then no longer fell back to its older mode for seven classes, and the one library loaded at class-file version 51, with 243 of 243 one-library tests passing, against 83 failures without the patch. Only eight compiled classes changed.
- **Conditions:** It was measured on one old commit, with a resolver that still loaded classes for other joins. Several suites, the atomic runs and microGPT were not run at 51, and nothing above 51.
- **Consequence:** It is history and evidence for the design of the frame computation. The tree now has another solution, a registry that loads no class (F-521), so nobody should land the patch. A class count of 887 instead of 894 for `CC64MandelbrotStored` is explained by the seven fall-backs that are gone.
- **Evidence:** observed in the probe's runs at `7462ce4ef5`, two scratch patches and a report section.
- **Could not resolve:**
  - "verifier fall-backs" (concept, half known): I know the JVM's split verifier and its fail-over for version 50. The entry does not say that this is meant. `compiler.md` says it in passing.
  - "The landed registry loads no class" (wording): the entry does not say plainly that the patch is superseded, nor that the class files are at 69 today, as `compiler.md` says. Without the skill I would think that the tree is still at 50 or 51.
  - "stamps 887 classes", "stamped names" (term): I infer "makes an instance's class from a template". No text that I may read defines the word.

## F-538, the compiled path's class names are uncompressed

- **Established:** A compiled class name spells its whole generic signature out, repeating each type as often as it occurs. In the one library, names of classes, members and descriptors make up 70 % of all class-file bytes. Some names are over 255 bytes long, so `unzip` cannot extract those jars.
- **Conditions:** Counted at one commit, over 14 jars. The cost is at load only: hot code touches no names, and a program with shorter names ran as long.
- **Consequence:** Read jars with `unzip -Z1` and `javap`. Do not expect shorter names to speed up a running program. A compact scheme is decided (P-194), and it would take names to about 61 % of their bytes, the class files to about 72 %.
- **Evidence:** a counting tool and its output, one observed unzip run, a report. No test.
- **Could not resolve:** "each constant once" (wording): I read it as "each entry of a class's constant pool counted once". Otherwise clear.

## F-558, where a compiled program starts

- **Established:** A compiled program starts at a static Java method `main` with descriptor `()V` in its component's class. The code generator writes this small method (the springboard), and it calls `run`. A Fortress function `main()` of the program's own is compiled to a different descriptor, returning `FVoid`, and is an ordinary function.
- **Conditions:** The springboard exists only in a component that exports `Executable`. Any other component stops under `fortress run` with `NoSuchMethodException: X.main()V`, even if it has its own `main()`.
- **Consequence:** A component to be run must export `Executable` and define `run`. Java code that looks the entry up has to match the descriptor and `static`, not only the name and the parameters, and use the two constants of `NamingCzar`.
- **Evidence:** code places, the test `OwnMainBesideRun`, two reports.
- **Could not resolve:** nothing. Clear.

## F-592, a value of a covariant trait at a wider instance

- **Established:** On the compiled path, a `CImpl[\Dog\]` can be bound, passed, returned or stored as a `C[\Animal\]` when `S` is declared `covariant`. Nothing converts it, and the JVM does not object, because `C` is an interface. But run-time tests ask for the exact instance's class. So a dotted call dies with `IncompatibleClassChangeError`, while a `typecase` or a dispatch silently takes the next case.
- **Conditions:** Seen against the prelude, at one thread. It is only for traits: an object's parameter cannot take the modifier. No library trait uses it.
- **Consequence:** Do not expect an error where the wider instance is formed. Look for wrong branches and late deaths. The program is well-typed and the fault is the compiled path's (R-404, R-538).
- **Evidence:** a probe script with eight programs, run at one commit. No gated test.
- **Could not resolve:**
  - `covariant` (concept, against the skill): the skill's core says "Generics are invariant: there is no `+T` or `-T`". The entry uses a `covariant` modifier with no word on what it is or where it is specified. I infer an unfinished modifier of the team's.
  - "exact stamped class" (term): as in F-536, "stamped" is not explained. I read "the class made for this instance".

## F-646, one reader and one writer for compiled names

- **Established:** All code that takes a compiled class or method name apart, or builds one, goes through `CompiledName`, and descriptors go through two methods of `Naming`. Names exist in a readable spelling (`C$Box⟦T⟧`), used inside the compiler and the loader, and in an escaped spelling, which only class files hold. The entry also says which parts of a name the class loader replaces when it makes an instance: types, sizes and operators in classes and descriptors, only `opr` parameters in method names, and nothing in a schema.
- **Conditions:** String constants keep the readable spelling. Four places still read names or descriptors by themselves. An operator with two adjacent slashes as a static argument does not load (R-1750).
- **Consequence:** Never write a loop of your own over brackets and commas in a name, and never escape twice. Use `CompiledName.read`, `ofClass`, `text`, `spell`. Whoever edits one of the three `CodeGen` methods can switch it to `Flatten.parameterCount`.
- **Evidence:** a unit test and four compiled tests, two reports.
- **Could not resolve:**
  - "a schema, the arrow after ✖ or ✚ in a name that tells declarations of one name apart" (wording): it helps to have the definition here, but it can be read as "a name that tells ... apart" or "the arrow that tells ... apart". I take the second.
  - "The class of a static member whose name is one word is a component's, and stays" (wording): whose name, the class's or the member's? I guess the class's, so the loader leaves it alone even if a static parameter has that name.
  - "its stem ... and its rest" (term): which part is the "rest" is not said.

## F-36, what stands for a static parameter in a generic method's schema

- **Established:** The name of a compiled generic dotted method contains a schema, in which each type parameter is replaced by its bound, while sizes, booleans, operators and the like stand as themselves. Several bounds are put in the order of their text, not as written, so that a client compiled against the api finds the same name.
- **Conditions:** Names of generic functions and of functional methods hold no bound. `bool` arguments of a value's type fail at run time (R-763, R-764), an `opr` argument exists only at compile time, and `dim` and `unit` are known only by reading the code.
- **Consequence:** Code that needs a method's schema asks `FnNameInfo.boundsFor` and `normalizedSchema`, and never uses the written order of bounds. A mismatch shows as `NoSuchMethodError` at the call after a clean link.
- **Evidence:** three compiled tests, two report places.
- **Could not resolve:**
  - "The choice a later worker would get wrong: several bounds stand in the order of their text" (wording): what follows the colon is the right choice. In F-592 and F-646 the same words introduce the wrong one. I had to use the next sentence to tell.
  - "holds the intersection of its own bounds and its trait's" (wording): which bounds of the trait: those of the trait's static parameters that the method's name mentions, or those that the trait's `where` clause puts on the method's parameter? I cannot tell.
  - "schema" (term): not defined in this entry, only in F-646.

## F-71, which `typecase` form types the variable at a clause

- **Established:** To use a value at the type of a `typecase` clause on both paths, name it in the clause: `typecase e of y: T => ...`. The shorthand `typecase x of T` works under walk. Compiled, it narrows an immutable variable only at clauses strictly below its type. The form `typecase x = e of` is in the specification's grammar, but neither parser path accepts it: it is read as an equality (R-1209). Compiled, the clause's name has the lower of the selector's and the clause's type, or their intersection where they are unrelated.
- **Conditions:** Compiled shorthand: not for `self`, not for a mutable variable, not at a pattern, not for a tuple of variables. At an unrelated trait, a use of the variable as a `T` is refused (R-1294).
- **Consequence:** Write the clause-binding form, above all at a trait that the variable's type does not extend. `Variable rp is not defined` at a `typecase rp = p of` is the known parser defect.
- **Evidence:** seven compiled tests, two expected failures among them. Walk's shorthand and the refused binding form come from probes without a test.
- **Could not resolve:**
  - "the name has the clause's type if each trait that the union's types all extend lies above it" (wording): is "it" the clause's type or the union? I take the clause's type.
  - "and two names cannot be bound to it (R-1768)" (wording): what "it" is and what binding two names means here. I guess that a pattern `(a, b)` cannot take a value typed by such an intersection apart.
  - "has the lower of the clause's and the selector's type": the headline says that the name's type "fits the clause", and a lower type does. That works, but the reader has to think it through.

## F-73, the checker infers static arguments with coercion

- **Established:** For a generic call without written static arguments, the checker gives a type parameter the narrowest type into which all of its arguments convert and that its bound allows. Candidates are the arguments' static types, the types that they convert to, and the bound if it is a real trait. If another argument fixes the parameter, as `Box[\RR64\]` does, a narrower argument is converted to it. Numerals, tuples of numerals and typed values of mixed number types meet at the narrowest type that holds them all, by the same rule as a join.
- **Conditions:** Subtyping is tried first, coercion only afterwards. An expected type takes part. A function argument whose parameter has no written type makes the coercion attempt fail (R-507). Over 64 combinations of candidates, each parameter takes its narrowest candidate by itself. The tuple results are against the one library.
- **Consequence:** Expect `pickb(z, 1)` with `z: ZZ64` to be a `ZZ64`, and a `ZZ32` with a `ZZ64` to instantiate at `ZZ64`. Whoever edits this code must not read a shorter list from `zipWithDomain` as "the declaration does not fit": one parameter `x: T` can take all arguments as a tuple.
- **Evidence:** about ten tests named, five reports, and P-74 and P-49 as the decisions that it implements.
- **Could not resolve:**
  - "coerces its arguments only when that attempt is not kept" (wording): does "not kept" mean "fails", or can a successful attempt be dropped, for example because an expected type does not match?
  - `firstR`, `tupS`, `firstA` (wording): used without a declaration, unlike `pick`, `pickb` and `scale`. I guess generics that return their first argument, or their pair.
  - "where the candidates tie" (wording): what a tie among candidate types is, when the rule is "the narrowest", is not said. The example `firstA(k, 2.5)` suggests: two types both fit and neither is narrower.
  - "meets them", "meets at" (term): "meet" here is a common type of numerals, while elsewhere in the record a meet is an overlap of domains. The pointer to F-380 resolves it.

## F-232, the hashes of syntax tree nodes

- **Established:** A syntax tree node's hash starts from the name of its class, not from the JVM's identity hash. So a hash map or set of nodes is walked in the same order in every run, and so is the order in which the checker checks apis. Inference variables hash by a number that each phase counts from 1.
- **Conditions:** Walk's wrapped values, and nodes that hold them, still hash by identity (R-430). So do `DeclaredFunction` entries, but no choice of the compiler depends on their order.
- **Consequence:** An order in the compiler's output that changes from run to run comes from somewhere else than nodes: look at sets of non-node objects. A new node field of an `Option` type must be hashed by `NodeHash.of`, and a new generator must write the class-name start.
- **Evidence:** `NodeHashJUTest`, `OmittedReturnTypeFromApi`, a test on inference order, and compiles under two hash modes that gave equal bytes.
- **Could not resolve:**
  - "a bridge's candidates", "narrowing bridges", "a call's finder" (term): used without explanation. F-354 and F-455, later in this file, explain them. The entry alone does not.
  - "nodes that do not hold the kind of value named next" (wording): a forward reference that needs a second reading. It means "except nodes that hold a `_WrappedFValue`".
  - "One kind of value ... still hashes through identity hashes ... can be an identity hash": "still" and "can" together leave open whether it always does.

## F-256, where the checker checks `where`-clause trait constraints

- **Established:** The checker enforces `T extends SomeTrait` constraints of `where` clauses at dotted calls (a method whose type's argument breaks the constraint is not applicable), at calls of functions and methods, wherever a constrained type is used, constructor calls included, and for the variables of a `comprises` clause. If a function's clause has a trait constraint, its `nat` and `int` variables are inferred at the call.
- **Conditions:** Without a trait constraint in the clause, `nat` and `int` variables are not inferred, and each call through a parameter type that names one is refused (R-1756). A type variable in a function's own `where` clause is refused earlier, by both paths (R-1238). Two cases are not checked: at a dotted call, a bound that names the method's own static parameters or variables, and at a type's use, a bound that names a `where` variable.
- **Consequence:** Expect 'is not applicable: its where clause requires ...'. Do not write `f(x: Tag[\n\]) where [\nat n\] { n >= 1 }` in a compiled program. Walk differs: it runs dotted calls that break a method's condition (R-777).
- **Evidence:** eight tests, a report and a review.
- **Could not resolve:**
  - "where it is opened", "the opened type" (term): I gather from `compiler.md` that the checker gives the variable of a `comprises` clause a fresh type when a value of the trait is used, and that this is "opening". The entry does not say it.
  - "the check of an extender" (term): a type that extends the trait with the `comprises` clause. Guessed from `interpreter.md`.
  - "a trait constraint whose bound names such a variable is met where some value of it meets every constraint" (wording): I read "is satisfied if there is a size that satisfies all constraints together".

## F-282, the compiled export check

- **Established:** For each member of an exported api, the compiled path demands a component member of the same name and header. Fields are compared by the getter and the setter that they give, value parameters by name, order, modifiers and type, top-level variables by type, mutability and modifiers, and each `abstract` api member needs a declaration in the component. For a function, a wider declaration can stand in for a narrower one if the two return types are equal.
- **Conditions:** Private fields, and fields with an accessor that the api lacks, never match. `dim` and `unit` arguments never match. A component's field does not satisfy an explicit setter, or an explicit non-abstract getter, of the api (R-1772). The generic cover is weaker where no instance is found (read in the code only).
- **Consequence:** When the check refuses, compare the accessors, not the spelling of the field. `var` on a component's object parameter is fine although the api cannot write it (R-838). An api's `f[\T\](x: T): Object` does not excuse a missing `f(x: ZZ32): ZZ32`, but `f[\T\](x: T): T` does.
- **Evidence:** about thirty tests, the distance stage, ten report places.
- **Could not resolve:**
  - Whose declaration covers (wording): the headline matches an api's member "with ... a wider declaration that covers it", which sounds like the component's. The generic example speaks of "an api's generic" covering "its" other declaration, so both stand in the api. F-473 also speaks of a wider declaration of the api. I cannot tell whether the wider one has to be in the api, in the component or in both.
  - "the export rule's 'same header' is owed that exception (R-844)" (wording): I read it as "the specification's text has still to be changed", not certain.
  - "the cover reads only the Return Type Rule's clause" (wording): I read "it then tests one half of the condition, not the equal return types".
  - "the distance stage's per-site list" (term): the distance stage is defined, the list not.

## F-390, varargs parameters on the compiled path

- **Established:** Against the one library, a compiled varargs parameter is one JVM parameter that holds an `ImmutableArray` of the arguments, made and filled at the call or in the dispatch method. Against the prelude it is refused, since the prelude has no such type.
- **Conditions:** Many combinations with another declaration of the same name fail: wrong choice or death between two varargs functions (R-1726), a class that does not verify (R-1724), a generic varargs method that dies at its call (R-1764), a death beside a generic method (R-1792), and a stop of the code generator where the numbers of parameters are equal (R-1086, R-1228). A spread argument is silently dropped on both paths (R-1085).
- **Consequence:** Give a varargs declaration its own name in a compiled program, never use a spread, and compile with `FORTRESS_LIBRARY=one`. The failures listed are known.
- **Evidence:** seven one-library tests and two prelude tests that pin the refusal, three reports.
- **Could not resolve:** "the library in use" at first reads as either library, until the second sentence. Otherwise clear.

## F-408, how the checker decides a call

- **Established:** The checker chooses a call's declaration by the declared signatures. If one stands above all others, it is taken. If several tie, a functions' or functional methods' tie is allowed when `comprises` clauses cover it, when the entries are duplicates, or when they are arrows without a declaration. Then the first by place is called, or dispatched over. After that an `override` can decide. Otherwise the call is refused as 'Ambiguous call'. Dotted methods get only the `override` step, else 'Ambiguous method invocation' (or setter, or getter).
- **Conditions:** Declarations that need a coercion rank below those that do not, and ties among coerced ones are mostly refused as 'Ambiguous coercion'. Numerals have their own rule first. Known departures: R-1760 (`override` over an imported trait), R-579, R-1286 and R-1292 (the wrong one of two errors reported), R-1582, R-1583.
- **Consequence:** Do not expect a silent pick between two unordered declarations. If the overloading check is ever made to accept a covered set of dotted methods, `tieType` has to be changed with it. An 'Ambiguous call' among a unit's own declarations can hide, or be replaced by, the overloading check's refusal of the set.
- **Evidence:** about twenty tests, code places, seven report places, P-45, P-60 and P-181.
- **Could not resolve:**
  - The sentence "The order of decision: ..." (wording): it runs over many lines, with nested "or" and "else" at three levels. I could not tell at the first two readings whether "each of these three" counts P-60's tie, the duplicates and the arrows (I think so).
  - "several most specific declarations under a closed trait" (term): I take "closed" to mean "with a `comprises` clause". No text that I may read says so.
  - "a tie among arrows without a declaration" (term): perhaps a call of a function value whose type is an intersection of arrows. Guessed.
  - "puts above every other on its declared arrow" (wording): "above" means "more specific than". Elsewhere in the entry "below" has that meaning ("a declaring type below", "the visible declarations below it").
  - "outside three narrow cases" (wording): not named, only a report is cited, so the entry's limit cannot be applied from the entry.
  - "the set's refusal is due in place of the call's error" (wording): "is due" means "should be reported". Understood at the second reading.

## F-429, imports and overload sets

- **Established:** On both paths, the overload set of a name in a unit is its own declarations, those of every imported api and the library's. Compiled, sets that come only from on-demand imports are checked whole for duplicates and for the Meet Rule. A unit's own declarations are checked against the automatically imported library only for exact duplicates. Walk checks less: it compares neither two single imported declarations nor, in most cases, one own operator with the library's.
- **Conditions:** Departures: the checker still reads an on-demand declaration of a name that is imported by name from elsewhere (R-813), `except` does nothing for infix operators (R-814), walk loads duplicate or uncovered imports (R-1147, R-1267), and refuses a pair that only an import covers if the unit never uses the name (R-1146).
- **Consequence:** Name an own operator or function differently from a library declaration of the same parameter types. Under walk, do not take a program that loads as proof that its imports fit together. Making walk stricter first needs `QuickCheck.fss` and two team tests repaired.
- **Evidence:** five compiled tests, one walk test and three walk expected failures. The `AplCore` part was one observed run.
- **Could not resolve:**
  - "are refused as duplicates, as by name" (wording): I read "as they are where both are imported by name".
  - "the implicit library" (term): the library that every component imports without naming it. Guessed.
  - "gets its infix `≡` and prefix `≢` ... in one overload set with the library's two: its own calls give the values that they gave without the library's two, and `t ≡ f` ... print `false` and `true`" (wording): I can follow it, but not why a worker needs it, since the entry says that nothing imports `AplCore`.

## F-455, bridges to inherited methods in a compiled class

- **Established:** A compiled class can extend only one class, that of its first supertrait. For each further supertrait, the code generator writes the forwarding methods into the class itself, so a call through any supertrait reaches the declaration that the type provides. This covers inherited generic methods (through a "finder"), overrides with a narrower return type and methods with tuple parameters.
- **Conditions:** It holds at a declaration's own parameter types. Overloads at other types are F-490's. A declaration whose return type is not below the inherited one's gets no bridge. Number, string and similar objects inherit no bridges and write all of them. Ties go to the first declaration by place, but no valid program has one.
- **Consequence:** Whoever adds a kind of method to compiled classes has to write its bridge for the later supertraits and for the payload objects too. A missing bridge would show as a wrong or missing method at a call through a later supertrait.
- **Evidence:** five compiled tests, five one-library tests. The absence of ties was read in the code.
- **Could not resolve:**
  - "bridge", "finder", "narrowing", "tuple-joining" (term): not defined here. F-354 explains "narrowing bridges" and "finder" in brackets, and F-378 the tuple bridges. The reader of this entry alone has to guess.
  - "to the lowest declaration below with the same parameter types" (wording): it hangs on "writes ... finders, bridges ..., to the lowest declaration" across a long insertion. "Lowest below" is "most specific in the subtypes", I think.
  - "so the one library's ranges of rank 2 and 3 keep none (F-89, their own `every` and `atMost`)" (wording): "none" is ties. "Keep" suggests that something was removed, which the entry does not tell.

## F-473, an overloaded function's name used as a value

- **Established:** When a compiled program passes the name of an overloaded function to a parameter of arrow type, it passes the most specific plain declaration whose parameter type covers the arrow's. Calls through the value still dispatch to more specific declarations. Without a receiving parameter, as in `f = hh`, the value is the whole overloaded function.
- **Conditions:** The latter works only where all declarations take one number of arguments and none is generic or varargs (R-1420). In a top-level variable, or captured by a function expression, it dies at run time (R-1421). References with written static arguments can die (R-1717, R-1782), and generic declarations are never chosen (R-1009).
- **Consequence:** In a compiled program, pass `fn x => hh(x)` where a bare name is refused or dies.
- **Evidence:** four tests, a report and a review.
- **Could not resolve:**
  - "In both cases a function expression that calls the name runs in its place" (wording): I read it as advice (a workaround that works), but it can be read as "the compiler runs a function expression instead".
  - "`println{FortressLibrary...}`" and "the overload rewriter's declaration" (term): internal forms, not explained. Not needed for the rule.

## F-611, a static parameter or alias with a name already in reach

- **Established:** Both paths refuse a static parameter, a `where` variable or a type alias whose name is already that of a type or static parameter in scope, or that occurs twice in one list. The message is 'Type A is already declared.' A name that only an on-demand import brings does not count, so a static parameter may be called `Maybe`.
- **Conditions:** Two explicit imports of one name, and an alias beside an explicit import of its name, are refused too. Two traits or objects of one name are refused elsewhere, in the expression pass. A component's own trait beside an on-demand import of that name is wrongly refused (R-1659).
- **Consequence:** Rename the parameter. In the compiler, do not use `explicitTypeConsNames` for this question, do not put size variables into the type environment, and leave the refusal of two traits where it is.
- **Evidence:** two tests on both paths, two reports with reviews.
- **Could not resolve:**
  - "reach" (concept): the specification's word, as the entry's citation shows. I take it as scope before shadowing.
  - "a static variable" (term): in the headline. A static parameter or a `where` variable, or also a dimension? Not said.

## F-612, `where` clauses and the order of types in the export check

- **Established:** The export check demands that the component repeat an api's `where` clause: on a trait or object, on each `extends` entry, on a method and on a function. The types in `extends`, `excludes` and `comprises` and the bounds of parameters may stand in another order.
- **Conditions:** A clause's bindings are compared by name, bound and kind. The constraints must have the same order, except for functions and for methods that the api does not declare `abstract`. A type alias in a clause counts only in a trait's or object's own clause (R-1732). Walk compares no header (R-841).
- **Consequence:** Copy the `where` clause from the api into the component, or the reverse. The messages 'due to different where clauses', 'due to different extends clauses' and 'due to different method ...' point here.
- **Evidence:** four compiled tests, three reports, a rule of the specification.
- **Could not resolve:**
  - "in any order for a function and for a method ..., which the text satisfies by their parameter types and not by their header" (wording): "the text" must be the specification's, and "satisfies" its rule of what satisfies an api's declaration. It took three readings.
  - "each is used once" (wording): I read "each type of the component matches at most one of the api".

## F-642, a program's own type with the name of a run-time type

- **Established:** On the compiled path, whether a type is represented by a special Java class is decided by the api that declares it, not by its bare name. So a program may declare its own `Character`, `FlatString`, and, if the library's is excluded from the import, `Boolean` or `ZZ64`, and it behaves as an ordinary type. A component may also have the name of a component of the library that is not in use.
- **Conditions:** For an own type's coercions the library's type must be left out by `except` too. A native binding still reads `Char` and `NN32` by the bare name.
- **Consequence:** Key every table of library types in the compiler or the run time by api and name, and never mix the two libraries' rows.
- **Evidence:** seven tests, one of them an expected failure for the native binding, two reports.
- **Could not resolve:**
  - "`stringOps`' of the objects that print as a trait of the language" (term): I guess objects whose printed name is that of a language type, as a `FlatString` printed as `String`. Not needed for the rule.
  - "a run-time class carries it" (term): clear after `interpreter.md`, "Natives", which uses "carry" for walk. The entry does not explain it.
  - The skill's core and `interpreter.md` say that walk refuses a program's own top-level type with the name of a type of `FortressLibrary`. "Runs as under walk" fits only names left out of the import. The entry says that for `Boolean` and `ZZ64` alone.

## F-653, what `fortress api` writes

- **Established:** The command that writes a component's api leaves out whatever another exported api already declares, such as `run` of `Executable`, and imports from there the names that it needs. The compiler then accepts the written api together with the others.
- **Conditions:** It only parses. It dies at dimensions, units, properties and tests (R-1783), at an alias in a `where` clause or a boolean literal in a contract (R-1784), and writes some apis that the parser or the export check refuses (R-1785 to R-1790). In one run it wrote 2,439 apis for 2,951 components, of which the parser refused 78.
- **Consequence:** Use it with `-out` for a first draft, then compile and correct by hand the operators, `var`, `:=`, variance and tuple parentheses.
- **Evidence:** `ApiMakerJUTest`, one large run, a report and a review.
- **Could not resolve:** "two names of unlike apis that hold one declaration (F-649) are two" (wording): "unlike" is unclear. I read "of two different apis". Otherwise clear.

## F-97, the gate's step 7

- **Established:** Step 7 of the gate runs the listed programs of `tests/` on the compiled path and judges each by its own assertions, not by comparison with an earlier run. It also tries every added or changed program of `tests/` under both libraries. A listed program that fails is red, and a tried one that passes is added to the list.
- **Conditions:** All programs of one library are compiled in one JVM into one caches folder, 120 s each, so two programs cannot share a name. All but two listed programs run under the one library.
- **Consequence:** A program that passes alone and fails here shows a defect of the compiler, not of the step. Only a rung that declares it in `expectedMoves` may take a listed program off the list.
- **Evidence:** read in the tool and in the list, one measurement in batch 45's gate.
- **Could not resolve:**
  - The counts (wording): 551 listed programs and 23 tried ones, tried under two libraries, make 597 compiles, and the entry says 601. With two programs under the prelude, that library has 25 compiles, and the entry says 29. Either the list was another one before the step, or something else is counted. The entry does not say.
  - "a gap held in place" (term): I read "a known defect that an expected failure watches".

## F-354, two cold compiles give the same class files

- **Established:** The compiler is deterministic. The same source compiled twice from empty caches by the same build gives the same bytes in every class file, whatever else the JVM compiled, wherever the source lies and whatever hash mode the JVM uses. The entry lists how each generated name and each order is fixed: numbers count per component or per compilation unit, no name holds a folder, and declarations are sorted by place.
- **Conditions:** It holds for a program anywhere, but for a library component only from `FORTRESS_HOME`'s own tree. "Cold" matters, since a frame can name another component's class only if that component's jar is there (R-1610). Jar files as a whole differ, because they hold the time. Several comparisons were made once only, and no run at more than one thread for the loader's classes.
- **Consequence:** A byte that differs between two compiles is a defect. In the compiler: counters per component or per unit, never static, no folder in a name (`Naming.withoutFolders`), and a sort before writing whatever comes from a set of `Functional`s or `TypeStructure`s. Compare by entry with `jarcmp.py`.
- **Evidence:** nine unit tests, comparisons over some thousand classes, more than ten report places.
- **Could not resolve:**
  - "when it opens a value, as `E#22`" (term): the same "open" as in F-256. The first half of the sentence explains it well enough here.
  - "of its overloading type and schema, which the code generator names a reference with written static arguments by" (wording): hard to parse, and "schema" may be another thing than in F-646.
  - "but for one test's, `XXXOverloadedFnValueCaptured`'s, which the order of the arrows above settles" (wording): I read that this one test differed at that time and that the present order of arrows has since mended it. The entry does not say if it was compared again.
  - The entry is about 1,200 words long. It holds the rule, the mechanisms of nine places, the measurements and the advice. The advice ("The choices a later worker would get wrong") is clear, but stands far down.

## F-126, the name `shift` is reserved under walk

- **Established:** `ZZ` has a functional method `shift`, and such names are taken in every program that imports the declaring library. Every walk program does, so no variable or parameter may be called `shift`.
- **Conditions:** Under walk and with the one library. A compile against the prelude leaves the name free until the switch-over.
- **Consequence:** Use another name, such as `amount`, which the library itself uses.
- **Evidence:** two report sections. No test is named.
- **Could not resolve:** nothing. Clear.

## F-128, where walk converts a value by coercion

- **Established:** Walk converts values at parameters, varargs included, at typed bindings and assignments, and at an overloaded call that nothing fits otherwise. After converting, it dispatches again on the converted values. Tuples are converted element by element. The coercion is chosen by the run-time value.
- **Conditions:** Not converted: a non-numeral at a declared return type (R-387), a coercion with its own static parameters other than a numeral's (R-513), an element of a pair in a pair at a generic parameter (R-1770), a function from its arrow type to another (R-1083). An overloaded dotted method with a generic choice is not dispatched again.
- **Consequence:** Write the value at the declared return type, and declare a function at the parameter's arrow type. A walk failure at one of the four places is known.
- **Evidence:** named tests, a measured list, and for varargs and keyword elements the code only.
- **Could not resolve:**
  - "which the compiled path converts, also at a function type of no parameters" (a clash with the skill): `compiler.md`, "Traps of the compiled path", says that a `() -> ZZ32` passed at `() -> ZZ64` dies with `NoClassDefFoundError` when it is called (R-1084). One of the two is out of date.
  - "varargs": the title sentence says "A varargs parameter converts too", and the end says "Not converted ...: a varargs or keyword element of the specification's tuple coercion". I take the second as a varargs element inside a tuple type, but at first it reads as a contradiction.

## F-137, walk infers static arguments with coercion

- **Established:** Under walk a generic call's type parameter takes the narrowest type that holds all its arguments, coercions allowed, as in the compiled checker. But walk uses the arguments' run-time types. For an overloaded name the declaration is chosen first. A typed binding, field, assignment, top-level variable or return type passes its type to a call that is its whole value.
- **Conditions:** That type does not pass into an `if`, `case`, tuple, array literal, through a supertype, to a setter from outside, or to an overloaded generic call (R-706). Where a value is narrower than its static type, the two paths instantiate differently, on purpose (R-509). Pairs of numerals without a widest pair keep their own types (R-1771).
- **Consequence:** `ZZ32` with `ZZ64` gives `ZZ64`, `ZZ64` with `RR64` gives the bound. Write static arguments where the expected type would have to pass through one of the listed forms. `q: QQ = idg(0.5)` is refused by design of the rule: the numeral takes `RR64`.
- **Evidence:** nine tests and five expected failures. One case was seen in one run, one was read in the code.
- **Could not resolve:**
  - "that type fixes a type parameter that the call's declared return type mentions other than as its whole type, and bounds one that only the return type mentions" (wording): I need an example. I think `List[\T\]` as a return type fixes `T`, and a bare `T` that no argument mentions gets the expected type as an upper bound.
  - "the numerals audit's cell gen.16", "rung W's code" (term): pointers without a path. They do not help me.
  - "former((3000000000, 1), (2, 3000000000))" (wording): `former` is not declared here.
  - "the arguments' join" (term): the least common supertype, as `library.md` has it. In F-341 and F-380 "join" is an `if` or `case` whose results come together. One word for two things.

## F-252, walk's load check on pairs of generic declarations

- **Established:** Where walk's first, position-by-position check refuses two generic declarations, walk looks at them again over all their instances and loads them if they satisfy the No Duplicates, Return Type and Meet Rules. It also takes back an exclusion that the first check found only because it used the same `T` for both, so `o[\T\](x: P[\T\])` beside `o[\T\](x: Q[\T\])` is refused. The same reading serves functional methods of generic traits beside other declarations.
- **Conditions:** Departures: covers are found only at equal or matching positions (R-539), distinct instances such as `Tg[\3\]` and `Tg[\4\]` are not seen as excluding between plain declarations (R-416), function-type results can be refused wrongly (R-1767), a top-level function overlapping a self-typed trait's method is loaded wrongly (R-1446). Varargs pairs are not read again.
- **Consequence:** Two generics that a type could satisfy both at different arguments need an exclusion that holds between all instances, or a third declaration at their overlap.
- **Evidence:** about fifteen tests, one expected failure, one run that no test keeps, four report places.
- **Could not resolve:**
  - "own generic" (term): used from the second sentence on ("inside an own generic's declared domain") and never defined. I worked out: a declaration with static parameters of its own.
  - "Walk's load check first compares two overloads parameter by parameter ... As its first step, it reads two generic functions ... at one shared symbolic instantiation, and in the same step it reads two instances of one generic object as two object types that cannot be extended, so they exclude" (wording): what is the order of "first" and "as its first step"? And the example after "so it finds" belongs to the first half, not to the second.
  - "It reads a refused pair of two such declarations again" (wording): "such" reaches back over several sentences. I take it as two generics.
  - "ground static arguments" (concept): I know "ground" from logic as "without variables", and take it so.
  - The skill's `interpreter.md` was needed to follow the entry at all. The entry has about 850 words on one line.

## F-316, `GCD`, `LCM` and `CHOOSE`

- **Established:** On every integer type `GCD` and `LCM` are never negative, `0 LCM 0` is 0, and `n CHOOSE k` is 0 for `k < 0`, for `k > n`, and so for every negative `n`.
- **Conditions:** A result that the type cannot hold raises `IntegerOverflow`. The specification's identity for `CHOOSE` fails at `m = n = -1`, and its text stays so.
- **Consequence:** Compute a sign yourself if you need it, and leave that point out of a test of the identity.
- **Evidence:** a unit test of the helpers, three walk tests, one compiled test.
- **Could not resolve:** nothing. Clear.

## F-340, a folded constant at a typed place, compiled

- **Established:** On the compiled path, a constant expression at a place declared at one of eleven built-in number types becomes a constant of that type, and a radix-point numeral is rounded once, from its exact value. A numeral as written goes through the type's coercion, whose body is folded.
- **Conditions:** `QQ` is not in the list. A place whose value is no JVM constant is filled before `run()` in the program's own component, at first use in an imported one, and at its first evaluation where the type names a type parameter.
- **Consequence:** `x: RR64 = 0.9999999999999999` is below 1.0. A coercion that raises stops the program at one of these three moments, depending on where the place stands. A test of it has to allow for that.
- **Evidence:** five tests. The raise at a type-parameter place was read in the code and has no test.
- **Could not resolve:**
  - "The code generator emits the type's `make` for the first ... and folds the coercion's body for the second" (wording): "the first" and "the second" are the folded constant and the numeral as written, one sentence back. It took a second look.
  - The same clash with `compiler.md` on imported components as at F-348.

## F-341, walk's numeral

- **Established:** Under walk a numeral is a value of its default type (`ZZ32`, `ZZ64` or `ZZ` by size, `RR64` with a radix point) that also remembers its exact description. At a typed place it is converted from that exact description by the type's own numeral coercion. Without a typed place it keeps its default. In an `if` or `case` whose results are all numerals, the taken one has the narrowest default that holds them all.
- **Conditions:** Stored in a variable, it loses its description, so a later typed place sees the default value only. Out of range, rounding to an infinity, or failing the coercion's `where` clause, it is refused when the place runs. Numeral types may not be written in most type positions, and walk refuses such a program at load. Departures: R-1317, R-1771, R-1453, R-1451.
- **Consequence:** `q: QQ = 0.1` is exactly 1/10, but `y = 0.1; q: QQ = y` is not a numeral's conversion. Expect the refusal at run time, not at load.
- **Evidence:** more than twenty tests, eight reports.
- **Could not resolve:**
  - "the numeral's four numbers", "`n`, `m`, `r` and `v`" (concept): what each means is not said. F-79 is cited. `library.md` shows them in a coercion and shows that `v` is the value of an integer numeral. The others I guess: numerator or digits, places, radix.
  - "run with the four numbers bound as numbers that convert where they stand, a `ZZ` where nothing fixes a type" (wording): I think that inside the coercion's body `v` acts like a numeral itself.
  - "where no declaration fits, it goes by the coercions from the numeral's own type only, and a tie among those reads the numeral at its default" (wording): "it" is dispatch, "those" the coercions. Understood after F-366.
  - "At load walk refuses a numeral type written as a type that ... , as a type that ..., as a static argument, or in a return type, a variable's, a field's or an object's value parameter's type, or as ..." (wording): a list with three kinds of connection. The sense comes through: nearly everywhere but in a coercion's parameter.
  - "join" (term): used for the results of branches without a definition. See F-137.

## F-347, a numeral's one value at its place, compiled

- **Established:** On the compiled path each numeral in the source gives one value, made once: a JVM constant where the coercion's body folds to one, else a static field of the component's class that is filled once. At a type that names a type parameter, each instance's class has its own field, filled at the first evaluation.
- **Conditions:** Not yet so in a JVM interface, as a trait's class, where the coercion runs at each evaluation (read in the code). A place whose type names a size parameter kills the component at load (R-1754). When it is filled in an own and an imported component is F-348's.
- **Consequence:** A coercion with side effects runs once for each place and not once for each evaluation. Do not write `w: Word[\b\] = 5` with `b` a size parameter in a compiled program.
- **Evidence:** two unit tests and six tests of programs, three report places. The interface case was read only.
- **Could not resolve:**
  - The second sentence, "else it is a `static final` field ... finds it ..., since at class-file version 69 ..." (wording): about eighty words with four relative clauses. I could not tell on the first reading which of two fields is written when, and what the "since" explains. I take it so: the method fills the private field `early` once, and the initializer copies it into the final field.
  - "reads the coercion's body in the facts of the component that declares it, which is checked for them where the store has none (F-630)" (term): "facts" and "store" are not explained. I guess the checker's kept results for each component.
  - "A place of a numeral as written" (wording): "as written" is meant against "folded". Known only from F-340.

## F-366, a numeral at an overloaded call

- **Established:** With a bare numeral as argument, the declaration that accepts its default type runs, unless the numeral's own coercion reaches another declaration whose parameter types are strictly below that one's. Then the narrower one runs. So `k(5)` runs `k(x: NN32)` beside `k(x: Any)`, but `f(1.5)` runs the `RR64` declaration beside `RR32`, since neither type is below the other. A numeral beside a typed value takes the value's type.
- **Conditions:** Departures: beside an `Any` value under walk (R-1016), `AnyIntegral` parameters compiled (R-1277), two numerals at a pair or two parameters beside one `Any` parameter (R-1558, R-1705), a branch of pairs with a typed value, where the compiled path runs the wrong declaration (R-1796), and two gaps of the prelude (R-1059, R-528).
- **Consequence:** `u = 0`, `h = 0.5` and a float numeral beside an integer value can be written as they are. Do not rank a value's coercions by this rule. The order by subtyping is a worker's choice, which the curator let stand.
- **Evidence:** seven tests on both paths. The branch of pairs was seen in runs.
- **Could not resolve:**
  - The bold title (wording): "a numeral at a call with no value beside it that gives it a type runs, in place of the declaration that fits it at its default, only one that its own coercion reaches and whose declared parameter types are strict subtypes of that one's". It needs three readings. The subject "a numeral ... runs only one" hides that the default's declaration is the normal case.
  - "not the coercion chapter's relation" (concept): a chapter of the specification on which coercion is more specific. I know no more of it.
  - "Three departures: ..." (wording): two more follow it, those of the branch of pairs, one of them right by the rule.

## F-378, a tuple parameter is passed as its elements

- **Established:** A compiled declaration with one parameter of a declared tuple type takes each element as a JVM parameter, and one with a `()` parameter takes none. A parameter whose type names a type parameter is one boxed value, also when the instance is a tuple. Bridge methods, written by the code generator and by the class loader, connect the two forms.
- **Conditions:** For methods, functions and objects. A generic operator applied to a pair fails (R-1056).
- **Consequence:** In a `VerifyError`, count a tuple's elements as separate parameters. Code that calls such a declaration must use the one function that computes the spread form (F-561).
- **Evidence:** seven tests, one report.
- **Could not resolve:**
  - "Both layers compute the spread form" (wording): the code generator and the class loader, I think. "Layers" was not used before.
  - A clash with the skill: `compiler.md`, "Traps of the compiled path", says that an object whose one value parameter is a pair dies in its constructor (R-1055). The entry says that this parameter "is bound in the same way" and names a test, `ObjectTupleValueParameterCompiled`. Probably R-1055 is mended and the skill is behind.

## F-380, where a numeral converts on the compiled path

- **Established:** The checker gives a numeral the type that its place expects, by that type's own numeral coercion, and refuses it statically if it is out of range. This reaches into every place that gives a block's result: ends of blocks, `case`, `typecase`, `label`, `try`, `atomic`, and the elements of tuples and array literals. Without an expected type, the results that come together, as the branches of an `if`, take the narrowest type that holds all typed values and all numerals. Numerals alone take their narrowest default. Tuples are treated position by position.
- **Conditions:** At a join the rule holds with both libraries, at tuple arguments and array literals with the one library. Limits: an ambiguous overloaded call (R-1769), tuples of which none holds the others (R-1713), a clause's name of an intersection type (R-559), `typecase` clauses of typed tuples (R-1765), a folded quotient in a join (R-1452), and `tryatomic`, which is only checked (R-353).
- **Consequence:** `if c then k else 2.5 end` with `k: ZZ32` is an `RR64`. To get another type, declare one. Do not bind `(a, b)` to branches whose tuples differ in the listed ways.
- **Evidence:** about twenty-five tests, code places, and eight report places.
- **Could not resolve:**
  - "the results of its join" (term): "join" is in the title and is not defined. The list that follows shows it: any expression whose value comes from one of several branches.
  - "a numeral coercion's domain excludes every type but a numeral type (`CoercionOracle.rejects`), so `QQ`, which numeral coercions reach, is not read as narrower than `ZZ64`" (wording): I follow each half, but not the "so". What relation between `QQ` and `ZZ64` would the checker have read otherwise?
  - "so as a `typecase` selector a `String` beside `1` reaches the `ZZ32` clause" (wording): I think of `typecase (if c then "s" else 1 end) of`, whose `1` is a `ZZ32`. The entry should show the program.
  - "each typed value is substitutable for" (term): "is a subtype of, or converts into". Guessed.

## F-417, names in a `typecase` clause's tuple pattern

- **Established:** On both paths, in a clause such as `(s: String, n: ZZ32) => ...` each typed name is bound to its element of the tuple, also inside a nested pattern. A bare type in the pattern only tests. `(s: String)` with one element is the same as `s: String`.
- **Conditions:** Not where the clause has its own name before the pattern (R-1747), where one name is typed and another is bare (R-964), or for two `_` names under walk (R-1164). Compiled, a nested one-name pattern is refused (R-1301). A nested tuple pattern is reachable at an `Any` element and unreachable at a `ZZ32` element.
- **Consequence:** Write `name: Type` at each element whose value you need, and a plain type at the others. Never put a name before a tuple pattern.
- **Evidence:** two walk tests, four compiled tests, five report places. Some cases come from runs or from the code. A method call on a name typed by an intersection is untested.
- **Could not resolve:**
  - "the form of the one library's `app`'s arms 2 and 3 (F-386, the cast that compiles such a call)" (term): I do not know this `app`. Not needed for the rule.
  - "a pattern ... as `(x, y: ZZ32)` or `(x: ZZ32, y)`: 'typecase match failure!'" beside "`(x, ZZ32)` ... refused": the difference between "mixes a bare name with a typed name" (accepted by the checker, stops later) and "a bare name beside a bare type" (refused, 'undefined') has to be worked out. `compiler.md` helped.

## F-547, size conditions in `where` clauses

- **Established:** Conditions such as `n > 1` on `nat` and `int` parameters are computed exactly, by the same evaluator on both paths. The checker tests them at calls, at references to functions, at uses of a type and at coercions. When sizes are not numerals yet (an open condition), a call or a coercion is accepted only if an enclosing `where` clause states the same condition, and a use of a type is left to the moment when the instance is made. Then the class loader, or walk, refuses the instance.
- **Conditions:** Two paths differ on open conditions at written calls: walk runs `g[\m\]()`, the checker refuses it. Not decided or not read: `bool` constraints (R-1538), the overloading check, a coercion's own trait constraints and variables (R-1752, R-1753), conditions naming a `where` variable under walk (R-1757). The compiled dispatch can run a declaration whose condition is false (R-1587).
- **Consequence:** Repeat a condition word for word in the enclosing declaration. Expect 'which nothing here states' otherwise. In the compiler, read a size's postfix spelling only through `Naming`, and tell a constructor by its overloading's unambiguous name. Several defaults are workers' choices that the curator still has to decide.
- **Evidence:** many tests on both paths, about ten report places.
- **Could not resolve:**
  - "The checker decides at a call whose static arguments it infers or that writes them (an open condition at a constructor's call, inferred or written, as at its type's use), at a reference, ..." (wording): the bracket has no verb. I read "is treated as at its type's use".
  - "a reference" (term): naming a function without calling it, I think. Never said.
  - "The applicand of a call" (term): the function part of a call, by context.
  - "the overloading check reads no condition (whether it waits, the curator's to decide)" (wording): waits for what? Perhaps whether this is put off or built now.
  - "which decides where the coercion applies, so that an open size condition of the object's would refuse a valid one" (wording): "one" is a coercion, I think.
  - The entry has about 1,100 words and mixes the rule for a programmer with the names of about twenty methods. I had to read it three times to get the rule. `compiler.md`'s table says the same thing in four lines.

## F-564, walk's choice among overloads at a call

- **Established:** When several declarations fit a call, walk compares them as the call sees them: a varargs parameter as so many parameters as there are arguments, a single tuple parameter as its elements, and dotted methods with their receiver's type as part of the comparison. The same reading serves calls that need coercion. A numeral's own coercion reaches a pair parameter element by element.
- **Conditions:** For functions and dotted methods. A functional method's tuple parameter beside `self` stays one parameter. Limits: generic dotted methods (R-1271), numerals at a varargs expansion of two or more (R-1509), a one-parameter generic beside varargs (R-1505), two numerals beside `Any` (R-1558), and the checker, which refuses `x.m(n, n)` as ambiguous (R-1553).
- **Consequence:** A subtype's varargs method beats the inherited plain one under walk, but the program does not compile. Code that compares dotted methods reads the receiver beside the parameter types as one tuple, never as a further parameter in the list.
- **Evidence:** seven tests besides a refusal at load, code places, three report places.
- **Could not resolve:**
  - `f(n)`, `x.m(n, n)` (wording): `n`'s type is not given. I assume `ZZ32`.
  - "where each element that the pair type does not take as it is is a numeral or such a tuple" (wording): "is is" and "such a tuple" need a second reading.
  - "an object that defines the one, inherited and abstract, by the other" (wording): understood as "the inherited abstract method by a body of the other form".

## F-640, casts at places that hold functions and tuples

- **Established:** In compiled code a function value or a boxed tuple belongs only to the interface of its own exact type. So wherever one is stored in a variable, passed, bound out of a tuple, or returned at another arrow or tuple type, the code generator converts it to the type of the place first. Reading a variable then only checks the class.
- **Conditions:** A `typecase`'s clauses are not cast one by one (R-1765). No cast is made where both types have one JVM name.
- **Consequence:** New code that writes a variable's cell must cast a function first, or the later read dies with `ClassCastException`. A change that gives a `typecase` one joined type must add the cast in `forTypecase`.
- **Evidence:** five compiled tests, three report places.
- **Could not resolve:**
  - The item "a tuple's value among the results that the checker's `Functionals.joinInto` converts, ... in a `typecase` too, since `joinInto` gives the block around it the join's type and `castResult` reads that type and finds nothing to cast" (wording): I do not see what the "since" explains: why the cast is made in the checker, I suppose.
  - "The choices a later worker would get wrong: code ... must cast a function first" (wording): the right way again, after a phrase that announces the wrong one.
  - "a cell" (term): `compiler.md` defines it, the entry does not.

## F-659, walk and names from several apis

- **Established:** Under walk, a name that the name-binding phase has tied to an api is looked up in that api, not by its bare name. Functions of one name from several imports form one overloaded name. So a type or an operator that the program has in an api of its own may have the name of a library one, and objects can call inherited methods from apis that their component does not import.
- **Conditions:** Walk does not compare two imported declarations of one signature and runs one of them (R-1147). Name binding refuses, on both paths, a type imported by name beside one of the same name imported on demand (R-1778).
- **Consequence:** Never key a table of imported names by the bare name.
- **Evidence:** seven walk tests, one report section.
- **Could not resolve:**
  - The bold title (wording): "reads a name that name binding qualified by its api as that api's". "Name that name binding qualified" is a garden path. I had to find the verb twice.
  - "a program's own type or operator of a library's name runs, imported by name, on demand or by an alias" (a clash): F-429 and F-?2 say that an alias of an operator binds nothing on either path. So "by an alias" must hold for the type only.
  - The same sentence and `interpreter.md`, "What walk checks" (a clash at first sight): there walk refuses a program's own top-level type with the name of a type of `FortressLibrary`. I reconcile them so: the skill speaks of a type declared in the component that uses it, the entry of one imported from another api of the program. The entry should say so.
  - "`injectAtTopLevel` keeps a name that a second import offers too, and drops it only where the two are different traits" (wording): what happens to a use of a dropped name is not said.

## F-660, the first item of a tight juxtaposition under walk

- **Established:** In `n(3)`, written without a space, walk evaluates `n` once. If it is a function it is applied to 3, otherwise the two are juxtaposed, which for numbers means multiplied. A field or a value parameter in first position counts by its value, never as a method.
- **Conditions:** Under walk, in an object's methods and in object expressions inside them. `h.f(3)` is still a method call and is refused for a field `f` (R-91).
- **Consequence:** To call a function that a field holds from outside the object, write `(h.f)(3)`. Inside, `f(3)` works.
- **Evidence:** three tests, one report section.
- **Could not resolve:** "tight juxtaposition" (concept): the skill explains juxtaposition but not "tight". The example `n(3)` shows it: no space between. Also `(h.f)(3)` in my Consequence is my inference from `(make().n)(3)`, not a sentence of the entry.

## F-173, the specification's rule for inferring static arguments

- **Established:** The specification's chapter now says what the checker does: choose the declaration first, then infer its static arguments. A type parameter inside another type is fixed by the argument there. One that is a whole parameter type takes the narrowest type that all its arguments have or convert into. If there is none, a numeral's default decides, and else the bound, narrowed by the expected type. The empty type is never inferred.
- **Conditions:** Departures, compiled: the prelude's missing `NN32` coercion (R-442), an overloaded function as an argument, where the order of declarations decides (R-1700, with the curator), a union type given where none is allowed (R-1746). Departures of walk: R-589, R-591, R-616, R-592, R-705, R-587, and it infers from run-time types.
- **Consequence:** Judge both paths by the chapter. The listed differences are known defects or open questions.
- **Evidence:** the chapter itself, one expected failure, two groups of tests, two report places.
- **Could not resolve:**
  - "several minimal common supertypes" (concept, understood): I know it from type lattices.
  - "with a numeral beside a value of a known type taken at the value's type" (wording): understood with F-366.
  - "an instance is never the union of the arguments' types (P-48)": understood. Otherwise clear.

## P-194, a compact encoding of compiled class names

- **Decided:** The class names that the compiled path writes get a compact spelling: short codes from a fixed table for the common types, and references back to a type already spelled in the same name. It is done in one rung. The curator judged the present waste a cost that the project cannot afford.
- **Applies:** To the names of classes on the compiled path. Each class keeps one name string that can be decoded without ambiguity, so the class loader still finds classes by name.
- **Requires:** The one encoder and one decoder come first (they stand, F-646), and only then the scheme is changed. The rung that does it has caches recompiled and the byte oracle's baselines reset once. A worker elsewhere must not build another scheme or read names by hand.
- **Unfinished:** The change of the scheme itself: today's names are still the long spelling.
- **Could not resolve:**
  - "Why: the waste is measured, buys nothing, and the curator ruled it out as a cost the project cannot afford" (wording): "it" is the waste. On a quick reading "ruled it out" could be the scheme.
  - It rests partly on back-references, and F-538 measures that they save less than one point more. No contradiction, but a worker will ask if they are still wanted.

## F-?1, one order of declarations by place

- **Established:** Wherever the checker or the code generator sorts declarations by where they stand, it uses `Span.comparePlaces`: file name without folder, then line, then column. So the folder of a program does not influence its class files. Arms of a dispatch method that no rule orders are tested in a fixed order of name, static parameters, return type and place.
- **Conditions:** Two other orders exist on purpose: error messages sort by the whole path, and walk's overload sets by the text of names. Files of one name in two apis are told apart by further criteria.
- **Consequence:** Do not sort by `getFileName()` or by the text of an unambiguous name. If a pair that breaks the overloading rules gets through, the method that runs is at least the same in each build.
- **Evidence:** `ApiFolderOrderJUTest` for the folders, the code for the arms, a report and a review.
- **Could not resolve:** "asks it ... and adds what it compares after the place" (wording): I read "and compares further criteria of its own if the places are equal". Otherwise clear.

## F-?2, what an import's alias can be used for

- **Established:** After `import A.{ Bar => Car }`, `Car` works for a type or a parameterless object on both paths, for a function or an object with parameters under walk only, and for a variable or an operator not at all. Compiled, a call through the alias dies with `NoSuchMethodError` after a clean compile (R-1775).
- **Conditions:** A type's alias is refused where another import offers the type's own name (R-1777). The function's own name stays bound beside the alias (R-1779). All of this departs from the specification, where the alias replaces the name.
- **Consequence:** In a compiled program use aliases for types and parameterless objects only. Do not use an alias to separate two operators.
- **Evidence:** two walk tests, one of them on both paths, the expected failures of the rows, and two runs without a test.
- **Could not resolve:** nothing. Clear.

## F-?3, two value parameters of one name

- **Established:** Both paths refuse two value parameters of one name in one list, and a value parameter with the name of the function's size, `bool` or unit parameter: 'Variable x is already declared at ...'. The same holds for two names in one generator clause.
- **Conditions:** For functions, methods, function expressions, objects and traits. `_` may repeat in a function's list but not in an object's (R-1774). A type parameter and a value parameter may share a name.
- **Consequence:** Rename one of them. The place in the message is that of the first.
- **Evidence:** two tests, a rule of the specification, one report section.
- **Could not resolve:** nothing. Clear.

## Across the entries

- "The choice(s) a later worker would get wrong:" introduces the wrong choice in F-592, F-646, F-611, F-547, F-642, F-659 and F-?1, and the right one, or a plain fact, in F-36, F-73, F-354, F-505, F-564 and F-640. A cold reader cannot rely on the phrase.
- "It builds P-..." means "it implements". That is clear after the first time.
- "place" (of a numeral), "bridge", "finder", "stamped" and "opened" carry a project meaning in several entries, and a search of the skill's parts finds no definition. "Join" and "meet" are defined there in one sense (least common supertype, overlap of two domains), and the entries use them in a second one too (branches that come together, a common type of numerals).
- "by reading", "read in the code" and "observed in runs" are used with care and tell well how each claim is known.
- Clashes with the skill's parts: F-348 and F-340 (when an imported component is initialized), F-128 (R-1084), F-378 (R-1055).
