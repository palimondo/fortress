<!-- Cold read of the 60 entries in clean.txt, by a reader with only CLAUDE.md, the fortress-repo skill's core and its references (not revival-changes.md, not sources.md). -->

# Cold read of `clean.txt`

I read CLAUDE.md, `SKILL.md`, and looked terms up in `compiler.md`, `interpreter.md`, `library.md`, `gate.md`, `tests-*.md` and `records.md`. "Skill" below means these. The entries stand in the order of the file. Where I write "not in the skill", I searched its references for the word and found nothing.

## 1. F-333, the one library's arrays

- **Established:** In the one library, arrays are ordinary Fortress objects (`PrimitiveArray`, `PrimImmutableArray`, `PrimImmutableRR64Array`), each with a field `mem` that holds a store written in Java. Compiled, the store is an `Object[]` (`FortressArrayStore`) or a `double[]` (`FortressRR64ArrayStore`). Walk has its own two classes behind the same `arrayOps` names. Every array that the library's factories make, at any element type, ends in one `PrimitiveArray`, so the `double[]` store exists but nothing picks it.
- **Conditions:** The one library, both paths. A second initialisation of an element is ignored by the general stores, and written by the two `RR64` stores.
- **Consequence:** To change how all arrays are stored, change the store that `PrimitiveArray`'s field gets; the factories, the code generator and the class loader need no change. Do not expect speed from a `double[]` alone, while reads give boxes and access is volatile. A binding to an `arrayOps` name that walk does not have is refused when walk loads the program. The old glue classes are unused and stay.
- **Evidence:** Five named tests; a probe's scratch patch that gave `RR64` arrays a `double[]` store with unchanged quick-check values; two reports.
- **Could not resolve:**
  - "`PrimImmutableRR64Array` is in the api, and no factory chooses it (P-84 ...; P-192 ...)": two readings. Either the two decisions are the reason why no factory chooses it, or they are the plan by which one will. Unclear wording.
  - "which walk answers with its own `AtomicArray`": "answers" took me a second reading (walk supplies its own class for it). Unclear wording, small.
  - "refuses a name with no operation at load": could be "a name that has no operation at load". I read "at load, refuses a name that has no operation". Unclear wording, small.
  - "or `array1`'s last arm bare": I guess the last arm of a `typecase` in `array1` returns the `PrimitiveArray` with no wrapper. The entry does not say what the arm belongs to.
  - "A second initialisation ... is ignored ... (R-466)": it does not say whether the row holds this as a defect or as the wanted behaviour, nor which of the two behaviours is right.

## 2. F-483, a dotted method's signature in the overloading check

- **Established:** When the compiled checker tests whether two dotted methods of one name may stand together, it compares receiver plus parameters. The receiver is read at the plain trait type. One parameter of a tuple type counts as its elements, and one of type `()` as none. Where one method's lone parameter has a type variable's type, or `Any`, the other method's parameters are read as one tuple, because a dotted call passes one argument that is a tuple.
- **Conditions:** The compiled checker only. The self type is kept for the exclusion test, and in a trait with a `comprises` clause. Varargs methods are read at each expansion (F-572). Known gap: beside a type parameter's type, the Return Type Rule reads the pair as written, so some bad pairs pass (R-1544).
- **Consequence:** A different number of parameters does not make two methods safe beside each other: `m(x: T)` beside `m()`, `m(a, b)` or `m(p: (ZZ32, ZZ32))` is refused if `T`'s bound admits the other's arguments. It is accepted if the bound excludes them, or if the type parameter belongs to the method.
- **Evidence:** Refusals observed in the named tests; members read in `OverloadingChecker.scala`.
- **Could not resolve:**
  - "no valid program reaches a bridge tie of the code generator's place order": I cannot say what ties here. "Bridge" is explained only in F-354, eight entries on, and neither is in the skill. Unclear wording for a reader of this entry alone.
  - "the Meet Rule's thirds": I take a third to be a third declaration that covers the overlap of two. `interpreter.md` uses the word once. The entry does not define it. A concept that I had to infer.
  - "so it loads such a pair that the rule refuses at a tuple instance or at the instance `()`": "it" is the compiled checker, which does not load anything; I read "accepts". Unclear wording.
  - "read at the grouped pair, it would refuse the dotted form of R-1048's valid pair": the pair is in the skill (`compiler.md`), not in the entry.
  - Title, "a one tuple-typed parameter read as": grammar; I read "a lone tuple-typed parameter".

## 3. F-492, grammar declarations and the checker's walks

- **Established:** With `FORTRESS_LIBRARY=one`, the three tree traversals of the compiled checker that used to enter an api's `grammar` declarations now skip them. A template is checked only where a program uses it and it is expanded. So programs that import grammars, the APL program among them, compile.
- **Conditions:** Compiled path, one library. Without the variable, another defect (R-288) stops a grammar earlier.
- **Consequence:** A new traversal of an api by the checker must not enter a `GrammarDecl`: the generated `Walker` crashes on a template gap that has null fields.
- **Evidence:** `one_library_tests/GrammarApiTemplatesUse.test`, and the message that it fails with where a traversal enters the grammar.
- **Could not resolve:**
  - "walks": in the skill, "walk" is the interpreter. Here it is a tree traversal of the compiled checker. "a walk that enters a grammar declaration crashes" reads at first as a run of the interpreter. Unclear wording: the word has two meanings in this record.
  - "gap" (`Id` gap, template gap): a hole of a template that the use fills. Not in the skill, and the skill uses "gap" for a known defect. A concept that I inferred.
  - "Without the selector": I read `FORTRESS_LIBRARY=one`; the entry never calls it a selector.

## 4. F-493, parentheses in a template

- **Established:** If a template writes a gap or a macro use in parentheses, the expansion keeps them, for walk and for the compiler. So a rule that asks for a parenthesized argument fires on the expanded code as on hand-written code.
- **Conditions:** Both paths; also where the api's entry comes from the caches.
- **Consequence:** A grammar author can rely on written parentheses. Whoever changes `ExprFactory.makeInParentheses` or the two places in `Transform` has to keep the mark.
- **Evidence:** Two `one_library_tests`; the APL program's quick check under walk.
- **Could not resolve:**
  - "A gap keeps them too where the api's entry is read back from the caches (F-590), and a use's are the using component's": the second half has no clear noun. I guess: the parentheses of a macro use are recorded in the entry of the component that uses it. Unclear wording.
  - "use" for a macro use inside a template: explained only by the class name `_SyntaxTransformationExpr` a sentence later.

## 5. F-140, sizes outside their kind

- **Established:** A `nat` has the values 0 to 4294967295 and an `int` those of `ZZ32`. A size outside is refused by the compiled checker (for literals and what folds from them), by walk (at run time, when it binds the size) and by the class loader (when it makes the class). All three ask one function, `Naming.sizeOutOfKind`, and share its messages.
- **Conditions:** A size that cannot be computed fits neither kind. A size that is read as a value becomes a `ZZ32`; where it does not fit, that is an `IntegerOverflow` at run time, or a refusal if the size was a written static argument of a generic function of the same file. Walk departs: a size of 2^31 or more is a `ZZ64` there.
- **Consequence:** Put a kind's bound and the refusal's words in `Naming` only.
- **Evidence:** Many named tests on both paths and four reports.
- **Could not resolve:**
  - "where both kinds or neither are known, either range": I do not know in which case both kinds of one size would be known. I read: if the function cannot tell which kind it is, a value in either range passes. Unclear wording.
  - "and passes over a size that still reads a name whose size it does not know": I read "a size expression that still holds an unbound name is let through". Unclear wording.
  - "The checker refuses it only as ...": "it" is the value that does not fit, three clauses back. Two readings until the end of the sentence.

## 6. F-183, the prelude's two vectors

- **Established:** Compiled against the compiler's prelude, the only types like an array are `ZZ32Vector` and `StringVector`, two Java classes written by hand. The specification does not know them. Each access of an element boxes it. Given to a generic object's constructor, either one fails when the class loads.
- **Conditions:** The prelude only. Under the one library, arrays go through `FortressArrayStore` (F-333).
- **Consequence:** Do not build on these two types. A native helper can take `int[]` or `String[]` against the prelude, and no Java array against the one library.
- **Evidence:** `DefaultRenderRungS`, `Compiled2`, `XXXVecCtorLoad`; a probe for `StringVector`. The entry says that no gated test makes or indexes a `ZZ32Vector` at run time.
- **Could not resolve:**
  - "its descriptor class is `RTTIv`, where stamped code asks for `RTTIc`": what the two suffixes stand for. The consequence is clear without it. A concept that I lack; not in the skill.

## 7. F-350, how each path forks parallel work

- **Established:** Walk forks tuples, operands and arguments if `TupleTask.worthSpawning` agrees, and every block of a parallel `do` without asking. The compiled path forks a tuple's elements, operands or arguments only where the analyzer marked them at compile time, which needs two or more elements that are calls of functions of the same component that loop, reduce or recurse. At run time it still decides for each arm after the first whether it becomes a task. A parallel range splits down to the grain knob, 16 where unset.
- **Conditions:** The prelude's own reductions run in sequence, and split to single elements whatever the knob. A function whose only work is a call into another component does not count as work. microGPT's vectors are no wider than 16, so their reductions fork nothing.
- **Consequence:** Do not expect parallelism from short ranges, nor from calls of another component's functions. A group always joins the arms that it forked before an exception leaves it, and the exception is that of the first arm in order. The random draws can differ between the two paths, since the task trees do.
- **Evidence:** Named tests on both paths; walk's rule and several parts are marked as read in the code only.
- **Could not resolve:**
  - "offers to `BaseTask.forkIfProfitable` the task of an arm that may fork, runs any other in line at its join": I had to work out that "may fork" is the answer of `armInLine()`. Clear on a second reading.
  - "So compiled against the one library, a reduction over more than the knob's elements splits into two halves, passed as a call's two arguments, which can fork": the entry says before that arguments fork only where the analyzer marks them. That it marks these two calls (they recurse) is left to the reader.
  - Whether a dotted method call as an element counts as a call that does work: `compiler.md` says that it does not; the entry names dotted calls only as calls whose arguments can fork.

## 8. F-354, two compiles give the same class files

- **Established:** The same compiler build and the same source give the same class files, whatever was compiled before in the JVM, whatever jars lie in the cache, wherever the program's source lies, and whatever identity hashes the JVM deals out. Each counter that makes names is per component or per unit, each order is fixed by name and place, and no name holds a folder.
- **Conditions:** One build. For a component of the library, the place of the source matters if it comes from another tree than `FORTRESS_HOME`. The class loader's output was compared for one program at one thread. Compare by jar entry; the jar files differ in their dates.
- **Consequence:** A new counter must not be a static; a name made from a place goes through `Naming.withoutFolders`; a loop over a set of `Functional`s (or triples of them, or `TypeStructure`s) is sorted before it writes bytes. If two compiles differ, that is a defect.
- **Evidence:** Many unit tests, and comparisons made once each at named commits.
- **Could not resolve:**
  - "when it opens a value": to give a name to a type or size that a `comprises` clause leaves unnamed. It is explained in no entry before F-456, and not in the skill. A concept that I inferred.
  - "where two declarations give one schema": "schema" is not in the skill. I read a generic method's type with its static parameters.
  - "the reference's overloading type and overloading schema", "the reference's own overloadings, which calls read": names of fields of the syntax tree, I think. I could not tell the three apart, but the rule (one order for all) is clear.

## 9. F-455, `ClassPlan`

- **Established:** One table, `ClassPlan`, made from the checker's index, lists for each trait and object which JVM methods its class and its interface hold (a slot is a name and a descriptor), and what stands in each: own code, a call of a trait's code, a bridge, a dispatch, or an abstract method. So a call through any supertrait runs the most specific declaration that the type provides. The order of an `extends` clause decides nothing, but for a method that the api does not declare.
- **Conditions:** Compiled path, both libraries. Not in the plan: a component's top-level functions and the forwarders written into the component's class. At instances of generic types the class loader also has a say.
- **Consequence:** A new kind of method is a line in `ClassPlan.slots` and a case in `writePlanned`, never a pass of its own. Compare two declarations of a type by the `MemberOracle`, not by a plain `OverloadingOracle`, or a dispatch can call itself for ever. Two design choices are a worker's and open to the curator.
- **Evidence:** Named tests; the self-calling dispatch seen in runs; the rest read; `compare.sh` finds no unexplained difference at `f65be402a1`, except four suite tests, which are known.
- **Could not resolve:**
  - "refused are a varargs method beside another ... and an override between ...": refused by which part, the checker or the code generator? Unclear wording.
  - "conditional parent", "conditional supertypes": I found "conditional extension" in `compiler.md` (an `extends` entry with a `where` clause) and take them as the same.
  - "What answers there is the most specific declaration that the type provides and that takes every call of it, with the more specific ones that an argument can reach": "of it" is the declaration that asked. Resolved on a second reading.

## 10. F-373, compiled `label` and `exit`

- **Established:** The compiled path runs `label` and `exit`. An exit is a Java throw that carries the one evaluation of the block that it leaves, so it works from a loop's body, a closure and another task. After the block has completed, an exit throws the library's `LabelException`.
- **Conditions:** With several threads, the forked iterations of a parallel `for` still run to their end, and the first arm's exit in order gives the value; at one thread later iterations do not run.
- **Consequence:** An exit out of an `atomic` block commits the transaction, but a late exit, being an exception, discards it. No `catch` takes a normal exit; a `catch` may take the late one. `finally` clauses on the way run.
- **Evidence:** `LabelExitCompiled`, `ExitAfterLabelCompletedCompiled`, `LabelNumeralValueCompiled`; the specification's `label.tex`.
- **Could not resolve:** nothing that blocks. "A label block whose value joins a numeral with a number" I read as: one way out gives a numeral, another a typed number.

## 11. F-383, refusals at load in walk's harness

- **Established:** For a walk `.test`, "refused at load" covers each static error raised before the run (of the parse, the syntax check, the name binding), and also a failure while a top-level variable is initialised. All of these are asserted with `load_` keys.
- **Conditions:** Walk's harness. A library `fail` prints `FAIL:`, and the harness fails a plain test whose output has `FAIL`.
- **Consequence:** To assert a library `fail` under walk, let a top-level initializer throw it directly, not inside a `do` block, and write `load_exception_contains=FailCalled`.
- **Evidence:** `tests/TypecaseUndefinedArmWalk.test`, `tests/SyntaxCheckRefusalAtLoad.test`.
- **Could not resolve:** nothing. Why a `do` block does not do is not said; the rule is clear without it.

## 12. F-404, seeding a worktree with both builds

- **Established:** A new worktree needs copies of `ProjectFortress/build` and `ProjectFortress/build-one` from its base build. With one missing, the first `ant` target rebuilds the Scala, gets another stamp, and every cache entry is made again.
- **Conditions:** The base build has a `build-one`.
- **Consequence:** Use `seed-worktree.sh`, which copies both, and `caches-one`. If the first target says 'as the last build left them? no', or a run under `FORTRESS_LIBRARY=one` stops with the `FZZ` error, the seeding was incomplete.
- **Evidence:** An observation in a seeded worktree at `88f286dc30`; no test.
- **Could not resolve:** "No test: in a worktree seeded ... prints 'yes' and keeps both caches (`88f286dc30`)": the colon joins "there is no test" with what was observed in its place. Small.

## 13. F-408, how the compiled checker chooses a call's declaration

- **Established:** The checker takes the declaration whose declared signature is more specific than every other's. If there is none, three kinds of tie are allowed among functions and functional methods, then an `override` can decide, and any other tie is 'Ambiguous call'. Dotted methods get none of the three; only an `override` decides there. A declaration that needs a coercion ranks below one that needs none.
- **Conditions:** Compiled path. Known limits: an `override` of an imported trait's method does not decide a dotted call (R-1760); some numeral operations of the one library are refused (R-579).
- **Consequence:** An ambiguous call is a static error to be repaired in the program or in the declarations. A change that lets the overloading check accept dotted sets by coverage must change `tieType` too.
- **Evidence:** About twenty named tests; the runs of an audit for the dotted tie.
- **Could not resolve:**
  - "P-60's tie, several most specific declarations that `comprises` clauses may justify": I read: declarations none of which is more specific, which together cover every value because a trait lists its subtypes. The entry leaves this to P-60. A concept that I inferred.
  - "or the ranking leaves no candidate on top (read in the code ...)": the third exception to 'Ambiguous coercion'. What happens then, is it accepted, or refused in other words? Unclear wording.
  - "a later call of a library declaration on it ... is told too, 'Ambiguous call', beside the set's refusal": I read "is reported too".
  - "the static choice at a functional method's override names the overridden declaration (R-1583)": I cannot say whether a wrong body runs or only a wrong name is recorded.
  - The word "ties" stands for a tie of specificity and for the accepted kinds; "these three ties" sent me back to step two. Small.

## 14. F-456, a call that opens a value to its size

- **Established:** Some calls get a value whose size only the run knows, as `array[\E\](n)` for a computed `n`. The compiled path then makes the instance of the called function at the moment of the call, and reads the size off the argument. Each call site keeps a table of its instances.
- **Conditions:** Compiled path, both libraries. These forms still die: a later dotted or functional call on a result whose type names the opened size (R-1369); a size inside a type argument, beside a `bool` or `opr` argument or a size expression, or at a varargs parameter. As a juxtaposition's operand the checker refuses such a call (R-1370).
- **Consequence:** Arrays sized at run time work. In the code generator, push a static argument of the enclosing generic with `CONST.RTTI⟦E⟧`; a class `E$RTTIc` does not exist.
- **Evidence:** Four named tests, one observation of ten ladder programs at `ac5c0f3140`; limits partly read only.
- **Could not resolve:**
  - "opens a value to its size": the entry explains it with F-270, by "a type at a `where`-clause size". I inferred the rest. Not in the skill.
  - "with the opened size's descriptor read off the argument that carries it": clear, but how it is chosen if two arguments carry it is not said.

## 15. F-521, class-file version 69 and the frames

- **Established:** Every class of the compiled path is written at version 69 (JDK 25). The stack-map frames need the common supertype of two classes; it comes from a registry of class headers, and no class is loaded for it. If no header is known, the answer is `Object`.
- **Conditions:** At 69 there is no older verifier to fall back to, so a wrong frame is a `VerifyError` at load. The answer is `Object` for arrow, tuple or union classes that no writer has begun.
- **Consequence:** A new writer that computes frames is a `ManglingClassWriter` or a `CodeGenClassWriter`. A `static final` field is written in `<clinit>` alone. Which jars lie in the cache changes no class file.
- **Evidence:** `StackMapJoinJUTest`; whole suites, cold compiles and verifier logs on named commits; the version boundary seen in a probe.
- **Could not resolve:**
  - The place of the class: the entry says `runtimeSystem/ManglingClassWriter.java`; `compiler.md`, "What the code generator does", says `compiler/codegen/`. One of the two is out of date.
  - "each numeral place's field": a numeral's place is explained in F-347, far below.

## 16. F-525, the version of a native wrapper

- **Established:** The generated wrapper of a Java helper class gets the class-file version that the helper class itself has, not the constant of the code generator.
- **Conditions:** On JDK 25 that is 69, the same as everywhere else. A helper compiled by another JDK gives a wrapper of that version.
- **Consequence:** If a wrapper has an odd version, look at how the helper was compiled.
- **Evidence:** One trial at `6c7b36080f`: all wrappers of three folders at 69, and one verifier log; the pass-through read in the code.
- **Could not resolve:** nothing.

## 17. F-547, size conditions of a `where` clause

- **Established:** A condition such as `where { n > 1 }` is computed exactly by one evaluator, which the compiled checker and walk share. The checker decides it at written and inferred calls, at references, at a type's use and at coercions. The class loader refuses an instance whose type's condition fails, and walk decides at each instance.
- **Conditions:** If the condition still holds an unknown size, a call or a coercion is accepted only where a clause around it states the same condition; `n > 2` does not count for `n > 1`. At a type's use and a constructor call, an open condition waits for the instance. Not decided at all: constraints on `bool` parameters. The compiled dispatch can still run a declaration whose condition is false (R-1587).
- **Consequence:** Restate a condition in the enclosing header if a compiled program calls such a function with its own size. In the code: read a size's spelling only in `Naming`, do not keep a constructor's clause on a written reference's arrow, do not put an object's clause into its coercion's header, and do not tell a constructor by the name in the call.
- **Evidence:** Named tests on both paths, and seven reports.
- **Could not resolve:**
  - "is open with nothing around it that states it": the text stands before the explanation of "open". I read: it depends on a size that is not known at that place.
  - "whose `where` clause keeps its comparisons of sizes only where the written call asks it": what the call asks, I read as the flag `keepConditions`. Unclear wording.
  - "An object's coercion is checked under the object's `where` clause, its body and the types that it writes, by one function": two readings. "Its body and the types" are either what is checked (the coercion's), or two more things under which it is checked. I take the first.
  - "the template's translation data": not in the skill; I read the data stored beside a template class for the loader.
  - "member unformed", "forms no member": walk leaves the member out of the instance. Inferred from the sentence.

## 18. F-549, type aliases

- **Established:** A top-level type alias is replaced by what it stands for in one desugaring before the type check, for both paths. After that no component holds an alias.
- **Conditions:** An api keeps its declaration, for its importers. The disambiguator runs before the expansion and has its own reading of an alias in an `extends` clause. Aliases in a `where` clause are another entry's (F-615).
- **Consequence:** Look for nothing about aliases in the checker or the code generator. A recursive alias, two overloads that differ by an alias alone, and an alias that stands for no trait where a trait is wanted are refused, with the messages given.
- **Evidence:** Seven tests; one run of an instrumented copy, with no test.
- **Could not resolve:** "its normalisation reading a trait type that named an alias as a trait": I read: if an alias did come through, the checker would take it for a trait. Small. "reach" I read as scope.

## 19. F-556, the name of a lifted coercion

- **Established:** The desugarer turns a type's `coerce` into a top-level function `coerce✎T`. No program can write `✎` in a name, so a program's own `coerce_X` is a plain function that converts nothing.
- **Conditions:** Both paths, both compiled libraries.
- **Consequence:** Ask `NamingCzar.isLiftedCoercionName` whether a name is a coercion's, and do not compare text. A type's coercions form an overloading, so two that take unrelated types are refused.
- **Evidence:** Four named tests; the lexical rules of the parser and the specification.
- **Could not resolve:**
  - Why `coerce_X` is named at all: I guess that the lifted name was once spelled so. The entry does not say it.
  - The sentence from "`NodeUtil.isLiftedCoercion`, which takes ..." to "in component ...'" has about 110 words and three statements (who asks the predicate; that walk also spells the prefix in three places; that coercions are checked as an overloading). I had to take it apart. Unclear wording.
  - "the fold's method": explained in F-347 (the method that converts a numeral), not here.

## 20. F-557, the name of a task class

- **Established:** A compiled task class is named `X$task@N`. No type can have such a name, since `@` stands in no identifier; so an object `task0` and the first task class do not clash.
- **Conditions:** Compiled path. Function expressions' classes use `$fn@` in the same way.
- **Consequence:** Any new generated class name must hold a character that no identifier holds. A reader of task names matches `$task@`.
- **Evidence:** `one_library_tests/ObjectNamedLikeTaskClass`.
- **Could not resolve:** nothing.

## 21. F-558, where a compiled program starts

- **Established:** A compiled program starts at a generated static method `main()` that returns `void`, the springboard. It calls the program's `run`. A Fortress function `main()` of the program is a different method, since it returns `FVoid`, and is an ordinary function.
- **Conditions:** Only a component that exports `Executable` gets the springboard. `fortress run` of another one stops with `NoSuchMethodException: X.main()V`.
- **Consequence:** Look the springboard up by name and full descriptor, through the constants in `Naming`, not by name and parameters. To make a component runnable, export `Executable`.
- **Evidence:** `one_library_tests/OwnMainBesideRun`.
- **Could not resolve:** nothing.

## 22. F-561, tuple spreading in one place

- **Established:** `runtimeSystem/Flatten` is the one place that decides how a tuple becomes JVM values. Each caller that builds a descriptor passes the role of its position (parameters, result, field, local and so on). Only PARAMETERS spreads a lone tuple; the others hold it boxed.
- **Conditions:** The compiled path. A dispatch method with several parameters keeps an old form, whose one odd case no call reaches. The dispatch's element arm keeps a test of its own.
- **Consequence:** A new position gets a role, never a boolean flag and never its own loop over a tuple's elements.
- **Evidence:** The byte oracle: 25,548 classes compared, none different; `tests/DispatchArgumentShape.fss` on both paths.
- **Could not resolve:**
  - "each a form (descriptor or class name, a tuple spread or boxed, a special type as its interface)": I do not know what a special type is. Not in the skill.
  - "the dispatch method's parameters keep PARAMETERS per joined type among several parameters": "joined type" is not defined; I guess the common supertype of one parameter over all overloads. So the limit's sense stays half open to me.
  - "a representation rung extends `Flatten`, and a new site ... outside the sites that `representation-design/` names is a defect": I read "a later change that stores values unboxed". The folder is given without its path.
  - "the byte oracle": defined by F-570 only; from the numbers I read "a comparison of all class files of two builds".
  - "(A13, A14, A15, the team's pair `h`)": labels inside the test, I suppose.

## 23. F-562, an overloaded function as an argument of a generic call

- **Established:** If an overloaded function is passed to a generic function, and it fits with more than one choice of the static arguments, the compiled checker refuses the call, unless the call writes them.
- **Conditions:** Compiled path, both libraries. An expected type that leaves one choice also helps. A parameter of type `T` itself is no problem. Known defect: with another argument of the result's type, the order of the declarations decides (R-1700, open with the curator). Not covered: a program's own coercion from an arrow type, and more than 64 choices.
- **Consequence:** Write the static arguments, as `app2[\String, ZZ32\](hh)`. In the checker, ask such a refusal in both attempts, by subtyping and with coercion.
- **Evidence:** `XXXOverloadedFnValueGenericArrow.test`, six refusals.
- **Could not resolve:**
  - "at a parameter whose type mentions a static parameter other than as its whole type, as `f: T -> U`, or as an element of a tuple argument at a tuple parameter of its size": the last "or" can continue "other than as its whole type" (then tuple elements are excluded) or "at a parameter" (then they are included). I take the second. Unclear wording.
  - "past 64 choices of arrows a search one value at a time": stands among what is "not reached", but I cannot say what happens there: no refusal, or a weaker one?

## 24. F-563, a getter, setter or field beside a dotted method of its name

- **Established:** A type must not provide both an accessor (or a field) and a dotted method of one name, own or inherited. Both paths refuse it while names are bound. It is no clash if the type's own declaration replaces the inherited one, as an own `x()` for an inherited getter `x`.
- **Conditions:** What replaces what is decided by the parameter types that are known when names are bound, else by their number. A redeclaration in one trait does not hide the member that comes along another line of the `extends` clause. A field counts by the getter and the setter that it declares.
- **Consequence:** Expect 'Getter/setter declarations should not be overloaded with method declarations.' at load under walk and at the compile. What a type provides is read in five places of the code; a change of one leaves the other four.
- **Evidence:** Named tests, each refused on both paths; a count of 215 such redeclarations in the library.
- **Could not resolve:**
  - The second sentence has about 110 words; I had to read it three times for what is reported where and what is compared. Nothing in it stayed unknown. Unclear wording.
  - "a settable field beside an inherited one-parameter method of another known type is refused": "type" is the parameter's, I think, and the clash is with the setter.

## 25. F-564, walk's choice at a call

- **Established:** When walk compares two declarations that fit a call, it reads a varargs declaration as expanded to the call's arguments, a lone tuple parameter as its elements, and two dotted methods without static parameters by their receiver type first, beside the parameters as one tuple. A numeral reaches the elements of a lone pair parameter as it reaches two parameters, if only numerals have to convert.
- **Conditions:** Walk. A functional method's parameters are read as declared, so `m(self, p: (ZZ32, ZZ32))` and `m(self, a: ZZ32, b: ZZ32)` differ. Generic dotted methods are compared without receivers (R-1271). Four more limits have rows.
- **Consequence:** In walk's code, do not read a dotted method as its receiver followed by each parameter; use `atCall`, `receiver` and `dotted`, the single readings. The compiled checker refuses one of the calls that walk runs (R-1553).
- **Evidence:** Seven named tests; two reports.
- **Could not resolve:** "It builds P-46's exception for a numeral's own conversion": the exception is not stated, but the behaviour is. Nothing else.

## 26. F-565, 198 tests moved to `one_library_tests/`

- **Established:** 198 test files moved, unchanged, from three compiled test folders into `one_library_tests/`, where they compile and run against the one library: 169, 26 and 3.
- **Conditions:** Many tests stayed: the expected failures, those that a text names by file, those that share a helper with one that stays, those being edited then, and the gate's concurrency programs.
- **Consequence:** If a test of the team's compiled series is not in `compiler_tests/`, look in `one_library_tests/`; it runs only under the one library. A moved helper is not found by a test in another folder.
- **Evidence:** Runs before the move, commit `4c6b28a338`, `ant testFast` on `335031191a`.
- **Could not resolve:**
  - "of the library track's 86 JUnit tests, 69 stay, two of them gone with the team's `ComparisonTest1`": are the two among the 69 (then 67 stay), or among the 17 that left? The evidence line 'Tests run: 69' supports the second. Two readings.
  - "'OK (522 tests)' for the 169" beside "the 169: 463 JUnit cases": the other 59 are, I guess, those of `OneLibraryComponents.test`, which ran first. Not said.
  - "whose clause 5 counts a test as named only where a citation names its own file, not a bare name in a list that a `compiler_tests/` path heads": understood after two readings. "for M1 and M2" names two pieces of work that the entry does not explain.
  - "Three of the tracks' real gaps": I read real defects of the language that the tests showed.

## 27. F-567, the comparisons' meet

- **Established:** In the one library, the operator that combines two comparisons is `SQCAP`: `LessThan SQCAP GreaterThan` is `Unordered`, `LessThan SQCAP EqualTo` is `LessThan`. The old name `SYMMETRIC_PARTIAL` is gone. There is also a lazy form with a function on the right.
- **Conditions:** Both paths. The suites run `ComparisonTest1` compiled only; under walk it ran once by hand.
- **Consequence:** Write `SQCAP`. A program with `SYMMETRIC_PARTIAL` is refused.
- **Evidence:** `tests/ComparisonSqcapWalk.fss` on both paths, `ComparisonTest1OneLibrary.test`.
- **Could not resolve:** "`library_tests/Comparison.test` runs `ComparisonTest2` alone; its 64 asserts pass on both paths, the four on `asDebugString` respelled": "its" can be `ComparisonTest2`'s or, as I believe from P-188, `ComparisonTest1`'s. Unclear wording.

## 28. F-572, varargs in the overloading check

- **Established:** The compiled overloading check compares a varargs declaration with another one at every number of arguments that both can take, no arguments included. Its expansion can also be the third declaration that covers the overlap of two others.
- **Conditions:** The compiled checker; walk reads the same sets (F-641). Where a varargs expansion alone covers an overlap beside a generic declaration, the set is accepted and the call refused as ambiguous (R-1722).
- **Consequence:** `f(x: ZZ32...)` beside `f(y: String...)` is refused, since both take `f()`. `f(a: ZZ32, b: Any)`, `f(a: Any, b: ZZ32)` and `f(x: ZZ32...)` together are valid.
- **Evidence:** Six named tests.
- **Could not resolve:**
  - "two varargs declarations from the larger's plain ones to one past the set's most elements, which stands for every greater number": I read: from the larger count of parameters before the varargs one, up to one more than the longest parameter list in the overload set. "plain ones", "the larger's" and "most elements" each took a guess. Unclear wording.
  - "where a varargs expansion alone holds a meet": I read "alone covers the overlap".
  - "declared lower" (`lowerByReceiver`): declared in a subtype. F-455 explains it.

## 29. F-574, the pawn

- **Established:** A tag at the end of a name marks a declaration's own compiled method or class where a dispatch method has taken the plain name. One set of taken names for each scope, and one function, `NamingCzar.ownName`, decide it.
- **Conditions:** Compiled path. Four places name the own method by their construction and do not ask the set.
- **Consequence:** New code that names a declaration's own method, or an arm of a dispatch, asks `Entry.own` with the scope's set, and makes no set of its own.
- **Evidence:** The byte oracle, 25,608 classes, none different.
- **Could not resolve:**
  - "The pawn": the title equates it with `Naming.NON_OVERLOADED_TAG`, but does not say why it is called so, nor what the tag means. I inferred the meaning from "at the instance that a dispatch takes". Not in the skill.
  - "and `CodeGen.generateTopLevelOverloads` returns it to `CodeGen`, which reads the same": "it" is the set. Small.

## 30. F-602, one table of the integer types' ranges

- **Established:** The least and greatest values of the nine integer types stand in one table, `Naming.integerRange`. Walk, the checker, the desugarer and the compiled run time read it. A function beside it, `integerDefault`, gives an integer numeral's default type: the first of `ZZ32`, `ZZ64`, `ZZ` that holds the value.
- **Conditions:** The native helpers' `MIN` and `MAX` stand apart, and so do the constants by which walk types a size read as a value.
- **Consequence:** A new integer type, or a new machine form of one, is a row in this table.
- **Evidence:** Tests of the bounds of most types; none for a numeral one beyond `ZZ64`'s, which programs checked once.
- **Could not resolve:** nothing. "a numeral's range at a place" I read as: where it stands in the source.

## 31. F-603, a caller's overload set with several generic members

- **Established:** Where a call dispatches over declarations of several components, the dispatch is written into the caller's own jar. Such a set, and a component's own set, may now hold several generic declarations, if the least specific one, the principal member, is generic. That one runs at the call's static arguments; the static arguments of each other generic member come from the run-time values.
- **Conditions:** Compiled path. Three limits: two generic declarations whose static parameters share a name (R-1212), a parameter bounded by a type at an operator argument (R-1749), one type parameter for two arguments of different run-time types (R-1437).
- **Consequence:** In the code generator, name a set's template only from its `OverloadSet`, and do not match a generic arm's parameters to the template's by position without testing its bounds: that runs a wrong body silently.
- **Evidence:** Six compiled tests, and a walk test that step 7 compiles under both libraries.
- **Could not resolve:**
  - "(the class loader reads the name in either form, since a comma outside the brackets belongs to it: F-646)": which two forms, and what "it" is (the name, I think). Unclear wording.
  - "A call over a set with no principal member runs the declaration that the checker chose, or its dispatch": whose dispatch, the declaration's own component's? Unclear wording.
  - "its template's identity, the schema and the closure field's type": "schema" is not in the skill (see F-354).

## 32. F-18, how a generic instance's class is made

- **Established:** On the compiled path a generic declaration is one template class. At the first use of an instance the class loader copies the template and renames the type names in it. Renaming alone keeps each number boxed.
- **Conditions:** Compiled path; walk makes no classes. A size is part of the class's name.
- **Consequence:** An unboxed `double[]` field cannot come from the present rewriting. The place that sees the static arguments is `readAndExpandGenericThing`. The design to build is a layout by the element type's representation for every class (P-192); the scratch patch that asks for `PrimitiveArray` by name is ruled out (P-190).
- **Evidence:** `javap` on a probe's class files; the method read in the code.
- **Could not resolve:** "way A4 of array decision A": the entry places it with a report and with P-192; what it is becomes clear from the sentence. "The empty stub in `getClass` does not" (see the static arguments): I do not know what the stub is for. Small. F-671 names `Stamping.stamp` as the one function that makes an instance's class; how it stands to `readAndExpandGenericThing` neither entry says.

## 33. F-282, the compiled export check

- **Established:** For each member that an api declares, the component must have one of the same name and header. An api's field counts as the accessors that it declares. An api's function needs no declaration of its own if another function of the same api covers it: a strictly wider parameter type and an equal return type.
- **Conditions:** The compiled path. Matched by position or name as listed: value parameters by name, function parameters not by name, `bool` and `opr` arguments by value or name, `dim` and `unit` never. A value parameter may be `var` in the component. Limits: where the instance is not found, only one direction of the return types is asked; a component's field does not meet an explicit setter of the api (R-1772).
- **Consequence:** To satisfy `settable x` write `var x`, `x := e`, or a hidden `var` with a getter. Declare each `abstract` api member in the component too. A generic function that returns `Object` does not cover one that returns `ZZ32`.
- **Evidence:** About 25 named tests, and the distance stage's list.
- **Could not resolve:** nothing that blocks. "the distance stage's per-site list": one line for each place of an error, I suppose.

## 34. F-487, sized arrays in the model programs

- **Established:** C4 and the APL program declare their arrays with sizes, which are `nat` parameters of one `object Gpt`. Both pass their checks under walk, and the compiled checker finds no error in them.
- **Conditions:** What is sized only at run time stays unsized: the loaders' rows and the corpus matrix.
- **Consequence:** Do not bring back the vocabularies' declarations at unsized types; they break the Meet Rule beside the ring operators. Bound an index parameter by `Index`.
- **Evidence:** `mg-run.sh` and `walk.sh` at `cbcf11f28c`; no test.
- **Could not resolve:**
  - "decision D": named in the title, and explained only by "which P-87 holds". What it decided I infer from the entry: that the model's arrays are declared at sized types. Not in the skill.
  - "under which a worker changes a loader's line with no diff first": the skill explains it (the curator sees a changed line of the model beforehand, not a loader's); the entry alone does not.

## 35. F-504, a name through a template's `Id` gap

- **Established:** If a grammar template takes a name from the program and reads it, the program's own variable is meant, not a binder of the template with the same text.
- **Conditions:** Both paths. Not possible as a template's whole body, nor in parentheses (R-202). A use that declares the same name twice in a scope is refused.
- **Consequence:** A small language needs no grammar alternative for each name. Open: a label given through a gap could be captured by the template's own label (read in the code, no run).
- **Evidence:** `one_library_tests/GrammarIdGapReadUse.test`; the same program under walk.
- **Could not resolve:** nothing that blocks. "Hygiene" (the renaming of a template's own binders) is not in the skill; I knew it from other languages.

## 36. P-186, one knob for the grain

- **Decided:** One setting, read at run time, says at which size a parallel split stops. The plain ranges, the strided ranges and the matrix product `mul` all take it. A choice of the grain at each point of use is to be thought about later.
- **Applies:** Both paths. The knob is `FORTRESS_LOOP_CHUNK`, by the name that the team's prelude has.
- **Requires:** A worker who writes a new kind of split reads this knob and adds no knob of its own; more knobs come only when measurements need them.
- **Unfinished:** The dynamic choice at each point of use, and whether each kind of split gets its own value.
- **Could not resolve:** Whether the knob is built. "covered only ... while ... split down to single elements" is in the past tense and describes the time of the decision; the entry gives no state. F-350 and `tests-writing.md` show that it is built. Unclear wording.

## 37. P-188, `CONVERSE`

- **Decided:** The operator that turns `a CMP b` into `b CMP a` is called `CONVERSE`, and its old name `INVERSE` goes everywhere.
- **Applies:** The one library and all that uses the operator. The compiler's prelude had the name already.
- **Requires:** Write `CONVERSE`; bring `INVERSE` back nowhere.
- **Unfinished:** Nothing that the entry names. That the team's test compiles, links and runs tells me that the rename is done; the entry does not say so directly.
- **Could not resolve:** nothing that blocks.

## 38. P-189, `SQCAP`

- **Decided:** The operator that combines two comparisons is called `SQCAP` (⊓), and its old name `SYMMETRIC_PARTIAL` goes everywhere.
- **Applies:** The one library, `RangeInternals` included. `Maybe` types' meet had the name already.
- **Requires:** Write `SQCAP`.
- **Unfinished:** Nothing that the entry names (as with P-188, it is told through the test that runs).
- **Could not resolve:** "axis by axis": I read one comparison for each dimension of a corner of a range; the later sentence on ranges' corners helps. Nothing that blocks.

## 39. F-278, subscripts over `Index`

- **Established:** The library's subscript with a generic index type and its subscripts with ranges can stand together, since the index parameter is bounded by `Index`, which `ZZ32` extends and the ranges exclude. For the checker and for walk, a tuple of `Index` types is an `Index` too, though no `Object`.
- **Conditions:** The compiled run time does not know that a tuple is an `Index`: a `typecase` or a dispatch over `Index` passes a pair by, silently (R-1853). `()` is no `Index`.
- **Consequence:** In a program for the compiled checker, bound a generic index parameter by `Index`. Under walk, name no type of your own `Index` or `Indexed`. Do not trust a compiled dispatch on `Index` for pairs.
- **Evidence:** Two walk tests, the distance stage for the checker, runs for the compiled run time.
- **Could not resolve:** "The compiled checker refuses a tuple expression at a function over `Index` (R-805)" stands beside "a tuple type whose element types are all `Index` types is an `Index`" for the checker: I take the first as a gap in how the rule is applied to written tuples. Clear enough.

## 40. F-366, which declaration a numeral at a call runs

- **Established:** A numeral alone at a call takes its default type and runs the declaration that fits it, unless another declaration, which the numeral can convert to, has strictly narrower declared parameter types. So `k(5)` runs `k(x: NN32)` beside `k(x: Any)`, but `f(1.5)` runs the `RR64` one beside `RR32`.
- **Conditions:** Both paths, with no typed value beside the numeral. The departures are many: two numerals do not reach a pair or two parameters beside a lone `Any` (R-1558, R-1705); with static parameters in the declarations, a numeral in a written pair or from an `if` or a block runs the `Any` one, silently (R-1843); the prelude has two defects at `RR32` and `RR64`.
- **Consequence:** A model line may write a float numeral beside an integer value and compare a number with a numeral. Do not rely on a more specific overload for numerals inside tuples or branches.
- **Evidence:** About ten tests on both paths; the order by subtyping is a worker's choice that the curator let stand.
- **Could not resolve:**
  - The title, "runs the declaration that fits its default type, unless its own coercion reaches one whose declared parameter types are strict subtypes of that one's, which then runs": "its", "one", "that one's" and "which" made me read it twice; the example settles it.
  - "The checker compares only where the numeral stands at a parameter of the declaration that fits whose type is not the numeral's default type": "whose" is the parameter's. Two readings until the example `i + 1`.
  - "Walk also does not let a numeral in a written pair that is one of several arguments choose": choose the declaration, I read.

## 41. F-443, what still differs compiled against the one library

- **Established:** A program that runs under walk can still go wrong when compiled against the one library, in four ways: another value without an error, a death at run time, a refusal by the checker, a refusal by the code generator. The entry lists the known cases with their rows.
- **Conditions:** Only some of the open rows; each case only under its row's conditions.
- **Consequence:** If a program behaves differently on the two paths, look here first, then in the ledger. The most dangerous cases print nothing: a less specific declaration runs. If one wall falls, expect the next.
- **Evidence:** Runs, each at its row; the walls in a scratch tree switched by hand.
- **Could not resolve:** nothing. (The skill defines "code-generator wall" more narrowly than "the walls" here; the entry defines its own.)

## 42. F-671, `Stamping.stamp`

- **Established:** One static function makes the class of a generic instance out of the template's class file, the static parameters and arguments, and the files of the classes that the template names. It loads nothing, so it can be tested without a run.
- **Conditions:** It also gets the run-time descriptors of plain types. It does not see classes without a template: arrows, tuples, unions, closures of plain functions; the loader writes those by other methods.
- **Consequence:** A new pass over stamped classes goes into this function, between the reader and the writer, with its test in `StampingJUTest`. To change all classes, the loader's other methods are to be changed too.
- **Evidence:** `StampingJUTest`; the limits read in the code.
- **Could not resolve:** nothing. "how a rung takes it" is in a heading of the report.

## 43. F-675, `Slots`

- **Established:** A `long` or a `double` takes two JVM locals. `Slots` computes from a signature in which local each parameter lies, and writes the loads.
- **Conditions:** Today no Fortress parameter is unboxed; only a finder's signature begins with a `long`. The places that the entry lists still count by hand, which is right only while each parameter is one reference.
- **Consequence:** Code that loads parameters asks `Slots`. Before a parameter becomes a `long` or a `double`, the listed places have to be moved onto it.
- **Evidence:** `SlotsJUTest`; limits read in the code.
- **Could not resolve:** nothing.

## 44. F-629, a linked program keeps its code

- **Established:** `fortress link P` fixes the code of all of P's components; later edits and compiles of the library do not reach it. A program that was only compiled takes what its components' names mean at the run. Both are checked before the first statement, and parts from another build, another text of an api or the other library are refused.
- **Conditions:** The parts lie in `bytecode_cache/P.parts`. `fortress compile P` takes them away. A refused link changes nothing.
- **Consequence:** After an edit of the library, link or compile the program again before you judge the edit.
- **Evidence:** Six tests of `ComponentStoreJUTest`; the rule in the Working Draft.
- **Could not resolve:**
  - "A link that gives an api another component by the linker's map (F-22) makes a new entry from the component's own code and lets the name mean it": I read that the api's name then leads to a jar made from the other component. Whose name, the api's or the component's? Unclear wording.
  - "and so does a link of another program of which P is a part": "so does" goes back to "left the program and its parts as they were". Two readings at first, the test's name settles it.

## 45. F-348, components are initialized before `run`

- **Established:** Before `run`, the classes of the program and of every component whose declarations its classes name are initialized, one after another, in a pool of one thread. A numeral whose value is no JVM constant is converted there, once.
- **Conditions:** Not there: numerals at a type with a type parameter, and top-level variables' initializers, which run at their first use.
- **Consequence:** A side effect of such a coercion comes before the program's first output, and a `try` in `run` cannot catch it. Do not move the initialization to the first use or to the program's pool: a program whose coercion forked then never ended.
- **Evidence:** Three tests; one case observed with no test; timings on two commits. That all classes load at the start is a worker's choice, open with the curator.
- **Could not resolve:** nothing in the wording. It contradicts the skill: `compiler.md`, "What the code generator does", says that an imported component is initialized only at its first use inside `run()` (as a defect, R-1797). If this entry is the newer, that bullet has to change.

## 46. F-283, the team's 52 demos

- **Established:** All 52 demo programs that `DemoTests` lists run to their end under walk, with exit code 0 and no "fail" printed. Compiled against the one library, six of them run; the compile stops the other 46, mostly for errors in library components.
- **Conditions:** Run one at a time from `ProjectFortress/demos`, with special input for `wordcount2` and `tennisRanking`. `Generator2Demo` takes minutes and may overflow on some random data.
- **Consequence:** No suite covers them; a batch's gate runs them where something that walk runs has changed. One `IntegerOverflow` of `Generator2Demo` is no regression.
- **Evidence:** The gate of climb batch 44b; one compiled run of each on `a390230655`.
- **Could not resolve:** "`Set` stops 24, `QuickSort` 23 at one place, `List` with `Map` 23 at one place, and `Map` 22": the numbers add up to 92, so a demo is counted at several components; the entry does not say so. "`List` with `Map`" I read as `List` where the program also imports `Map`, but it could be an error between the two. Unclear wording.

## 47. F-433, a call that writes static arguments

- **Established:** `f[\ZZ32\](n)` can reach only those declarations of `f` whose static parameters take the written arguments in number and kind. A plain `f(x: ZZ32)` is no candidate. The compiled checker types such a call so, and walk runs it so.
- **Conditions:** Walk also reads the bounds, but fully only at a dotted call; at a top-level call only to choose between two instances with the same domain, and it runs a lone declaration outside its bound (R-1467). The compiled run time departs: it runs the plain declaration all the same (R-1257). Tried with type arguments only, not with `nat` arguments, nor under the one library.
- **Consequence:** Do not put a plain and a generic declaration of one name side by side and select with written arguments in a compiled program: the type is the generic one's, the body that runs the plain one's.
- **Evidence:** Runs at `0920e46a3b`, named tests, the specification's text.
- **Could not resolve:**
  - The title from "and under walk also by their bounds" on: which part belongs to the dotted call and which to the top-level call became clear only in the departures. Unclear wording.
  - "the library relies on that at a tuple type (...), and the compiled checker refuses ... (R-1466): `tests/ReflectTest.fss:175` writes ...": the colon joins three things in one sentence of over 100 words. I followed it on the third reading.

## 48. F-78, a type parameter that nothing fixes

- **Established:** If a call's arguments do not fix a type parameter, the compiled checker gives it the intersection of its upper bounds (`Any` if it has none), never `BottomType`. With an expected type it tries four attempts in order: subtyping without it, subtyping with it, coercion with it, coercion without it.
- **Conditions:** The compiled checker. An argument whose type is an intersection fixes the parameter at the whole intersection.
- **Consequence:** Write the static argument if the bound is not what you mean. A compiled program dies where the run reads the descriptor of an instance at an intersection type (R-559), so avoid such instances.
- **Evidence:** Three groups of tests; the order read in the list `attempts`.
- **Could not resolve:** nothing that blocks. "kept when its result converts to it": the attempt is kept, its result converts to the expected type.

## 49. F-386, a dotted call on a value of an intersection type

- **Established:** If a value's static type is an intersection of unrelated types, the compiled path casts it to the one member of the intersection that has the declaration which the checker chose, and calls there. The value's own method runs.
- **Conditions:** Such types come from a call typed by several return types and from `typecase` names. Still refused: a method of a type parameter's bound where the parameter is a member of the intersection (R-1072).
- **Consequence:** Such calls can be written in compiled programs, getters, setters, overloaded and generic methods included; a generic declaration instantiated at the intersection still dies (R-559).
- **Evidence:** Two tests; the case of two instances of one generic trait by reading only.
- **Could not resolve:** nothing. "conjunct" is not in the skill, but its sense is clear.

## 50. F-639, the type at which a `typecase` name is held

- **Established:** In the compiled code, the local variable of a `typecase` clause's name has the selector's type if the clause's type is wider, else the clause's type. A use that needs another class casts.
- **Conditions:** Compiled path. A `catch` clause's name is always at the clause's type. A tuple that holds a name of an intersection type still dies (R-559).
- **Consequence:** Do not hold the name at the type variable (the verifier refuses it at `Boolean`), and do not widen the checker's type of the name without changing `CodeGen.clauseNameType`.
- **Evidence:** `TypecaseClauseNameAboveSelector`, `ComprisesValueAtTypecaseArmRun`.
- **Could not resolve:** "The JVM's verifier takes a value of any class at a trait's interface, but one of an object's type, a type variable or a trait whose values have a class written by hand ... only at its own class": two readings of "one of": a value of such a type, or a value at a place of such a type. The conclusion ("no one type fits every use") is clear either way.

## 51. F-347, one value for each numeral in the source

- **Established:** Compiled, a numeral that stands by itself in the source gets its value once. If the compiler can compute the conversion to a JVM number, the value is a constant. Else the component's class keeps it in a `static final` field, which its static initializer fills by the type's coercion.
- **Conditions:** If the type names a type parameter, each instance of the enclosing class has its own field, filled at the first evaluation. In a trait's interface such a place is evaluated each time (read only). If the type names a size parameter, as `w: Word[\b\] = 5`, the program dies (R-1754).
- **Consequence:** A coercion of a program's own number type runs once for each place, not at each evaluation. A changed coercion body gives other code.
- **Evidence:** Seven named tests and unit tests.
- **Could not resolve:**
  - "the numeral's four numbers (its type's static arguments, F-79)": which four is left to F-79. A concept that I lack; the effect is clear.
  - "a program type's minus on a negative constant runs once with it": I read that `-5` at a program's type calls the type's minus once, in the same initializer.
  - The title, "A place of a numeral as written ... is one value": a place has a value. Small.

## 52. F-442, object expressions under the overloading rules

- **Established:** The compiled checker checks an object expression like a named object: its overloads, `override`s, return types of redeclared members, and setters against getters.
- **Conditions:** Compiled path. No compiled program can run one yet (R-375). Not checked: that it defines all inherited abstract methods (R-1303). In its methods, another method that the expression alone declares is not found (R-1846).
- **Consequence:** An object expression is no way around the overloading rules. Test such a rule by a check alone, since the code generator stops.
- **Evidence:** Five expected-failure tests.
- **Could not resolve:** "as a provider": I read "as something that provides methods" (`checkProvider`). Not in the skill, small.

## 53. P-39, the gate measures the checker count

- **Decided:** Each batch's gate measures how many errors the compiled checker shows for `FortressLibrary`. A rise of this total is reported, and never makes the gate red.
- **Applies:** Every batch's gate. Until the switch-over lands, the distance is measured too, and also only reported.
- **Requires:** Run both and report the numbers. A checker crash that no change of the batch announced in the field `expectedCheckerCrash` can still make the gate red.
- **Unfinished:** Nothing named.
- **Could not resolve:** "the two faults that F-53 names. One is a checker crash ...": the second is not told here, so a reader who judges a red stage has to open F-53. "A stage that only reports" beside "the count's stage can still turn the gate red" is consistent, since the first is the distance's.

## 54. P-175, a call's arguments in parallel

- **Decided:** Compiled, the arguments of a call run in parallel where `ParallelismAnalyzer` finds them worth a task, as the elements of a tuple do. So the two halves of a reduction run in parallel. The one library's ranges stop their split at a grain and do not go down to single elements.
- **Applies:** The compiled path for the arguments; the library's ranges for the grain (P-186 sets how it is chosen).
- **Requires:** A group of forked arms joins each of them before it ends by an exception. Do not get the parallelism by writing the halves as a tuple in the library, and do not leave reductions in sequence: both ways were declined.
- **Unfinished:** Nothing named. The entry tells how things stood when it was decided; F-350 says what is built.
- **Could not resolve:** nothing. The two past tenses ("split down to single elements when the curator decided") are marked well.

## 55. F-503, equal names of static parameters and arguments

- **Established:** A compiled call of a generic functional method works also if a static argument of the caller has the same name as a static parameter of the method or of its type. The checker renames one side before it substitutes.
- **Conditions:** The compiled checker, inferred and written static arguments.
- **Consequence:** No need to choose names apart in a program. In the checker, the renaming follows the names in the solved receiver's arguments, after the solve, not those in the call's argument types.
- **Evidence:** Two tests, and C5's quick check compiled.
- **Could not resolve:** nothing that blocks. `Bx` and `glue` come from the test and are not introduced.

## 56. F-106, wrappers of an imported Java class

- **Established:** For each class in an `import java`, the compiled path writes a wrapper for every method, except private ones, constructors, static initializers, and non-public ones with a `byte`, a `short` or an array that has no counterpart. If any other method has a type without a counterpart, the whole import is refused.
- **Conditions:** Compiled path. `int[]` and `String[]` have a counterpart against the prelude, not against the one library.
- **Consequence:** In a helper class of the library, each method that is not private needs a signature that maps to Fortress. Else make it `private`.
- **Evidence:** Named tests on both sides; the skips read in the code.
- **Could not resolve:** nothing in the wording. It differs from the skill: `compiler.md`, "Natives", says that a method with a `byte`, `short` or array is skipped, public or not; here a public one makes the import fail. If the entry is the newer, the skill has to change.

## 57. F-180, walk and a written `import java`

- **Established:** Walk cannot run a component that writes `import java`: it stops with a `NullPointerException` at the first call of the imported name. The code for it is there, with four gaps. The project took another way, `builtinPrimitive("...")`, which is built on both paths.
- **Conditions:** Walk only; the compiled path runs `import java`.
- **Consequence:** Bind a native by `builtinPrimitive` with a static method in `nativeHelpers/`. Give the helper no parameters of the compiled path's own classes.
- **Evidence:** A probe in which patches for the gaps made such a component run; no test.
- **Could not resolve:** "Four gaps stand: a second import from one Java package, the reference to a foreign name, the closure that calls the helper, and a helper's raise": only the last says what goes wrong. The first three name a place, not a fault. Enough for the consequence, not enough to repair one.

## 58. F-290, the rest of the library under the checker

- **Established:** Outside the fourteen components that the distance checks, the compiled checker found 605 errors in 25 of 38 library components, 100 in 9 apis, and 19 crashes, at one commit.
- **Conditions:** Measured once, on `b8fccfd90d`. Each number is a floor: the checker stopped earlier then. Today's driver gives others.
- **Consequence:** A distance of 0 does not mean that the whole library passes. A compiled program that imports one of the 25 can fail in the library. Do not compare a new count with these.
- **Evidence:** The probe's sweep and its tables; no test.
- **Could not resolve:**
  - "without the compiler's four files": which four? `SKILL.md` says that the prelude is three files, and `build-and-caches.md` lists five jars.
  - "about 336 distinct root keys": I guess distinct causes, after errors with one cause are joined. Not explained.
  - "The mix, by the distance's classifier: 374 other body errors and 126 members": together 500 of 605; the rest is not named, and "other" has nothing before it.
  - "The crashes: ...": the list gives names, not how many of the 19 each has.

## 59. F-97, the interpreter's suite on the compiled path

- **Established:** Step 7 of the gate compiles and runs the listed programs of walk's suite, and judges each by its own checks. Programs that the batch added or changed are tried under both libraries, and join the list if they pass.
- **Conditions:** All programs of a library are compiled in one JVM into one caches folder, one after another; two programs of one name cannot stand on one library's list. 120 s for each program.
- **Consequence:** A listed program that fails is red, unless the change meant it; then it leaves the list. A program's result must not depend on those before it, and one that does shows a defect.
- **Evidence:** The tool, the list and the summary of batch 46's gate (608 compiles, all 576 listed passed, 13 of 16 tried joined).
- **Could not resolve:** nothing. The sums work out.

## 60. F-508, microGPT's step compiled

- **Established:** Compiled against the one library at one thread, a training step takes about 9 ms (C5) to 10 ms (C4) after the warm-up. The base before that measurement took about 1 ms more. Four threads are a little slower than one.
- **Conditions:** Measured on `a390230655` and earlier on `b8fccfd90d`, with the grain at 16. The APL program is not timed. The ratio to pure Java (about 96 and 89 times) is from the earlier commit and two boots.
- **Consequence:** To judge a change of the code, run the two builds in turns on the same machine. A difference of some 10 % from a figure of another boot shows nothing.
- **Evidence:** Medians of five runs, each with its fastest step; named scripts and reviews.
- **Could not resolve:** "in turns" I read as alternating runs of the two builds. "Adam" (the optimizer) is not explained, but known outside the project. Nothing that blocks.

## What came back across entries

- "gap" has two meanings (a defect in the ledger; a hole in a grammar template), and "walk" two (the interpreter; a tree traversal: F-492).
- Terms that several entries use, that I found neither explained at their first use nor in the skill: a value "opened" to a type or size (F-354 uses it before F-456 explains it), "schema", "bridge" (F-483 before F-354), the Meet Rule's "third", "byte oracle", "pawn", "decision D", "joined type".
- Three entries disagree with `compiler.md` as it stands now: F-348 (when an imported component is initialized), F-106 (a public method with an array), F-521 (the folder of `ManglingClassWriter`).
- After "The choice a later worker would get wrong:" stands the wrong choice in some entries (F-140, F-348, F-547, F-549, F-564, F-602, F-603, F-629, F-639) and the right rule in others (F-456, F-487, F-503, F-521, F-557, F-561, F-562, F-565, F-574). Read by the words, F-557 and F-562 warn against the right thing. I had to look each time which it is. Unclear wording.
