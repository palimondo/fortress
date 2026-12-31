<!-- Cold read 2 of clean.txt: what each of the ten entries means to a reader who has CLAUDE.md, the fortress-repo skill's core, and a look-up in its references (without revival-changes.md and sources.md). -->

# Cold read of `tmp/side-loaded-facts/runtime/clean.txt`

All ten entries are facts. "Skill" below means the core and the references that I may read.

## F-523: reading an array element before it is initialized

- **Established:** The specification puts it on the programmer, not on the implementation, that an array element is initialized before its first read. That sentence stands in the arrays chapter. Three other texts speak of an error at such a read. The chapter's footnote gives it as what the implementation of that time did. The comment on `init` in `Library/FortressLibrary.fsi` says that an error is signalled. The memory model's principles say that a program that reads a value never written must fail by throwing an exception. No text gives a type a default value that the read could return.
- **Conditions:** What the arrays chapter asks for ("no check") is the report's reading. The principle is of 2006, the chapter's sentences are of 2008, and both are in the Working Draft of 2011, so neither was withdrawn. The git date of the LaTeX (2009) says nothing about a sentence's age. The observed behaviour is for arrays that a library factory makes.
- **Consequence:** Today both walk and the compiled path stop the program with an error at such a read, and a `catch` does not take it (R-1478). A worker must not decide alone to drop the check, to return zero or another default, or to call an exception required. Whether the read raises at all is the curator's question and is open.
- **Evidence:** The texts, read in the published editions and in the LaTeX. The behaviour of both paths, observed. Detail in the report's sections 2, 3 and 7.
- **Could not resolve:**
  - "a default value that such a read could answer": read as "could return". Unclear only for a moment (wording).
  - "the published editions": which ones is not said (wording; it does not block).
  - "such a read of an array that a factory makes": what happens for an array made in another way is not said, and neither is whether there is one (limit left open).

## F-524: `hashCode` and `hash(maxval)`

- **Established:** The specification's trait `Any` has a getter `hashCode` of type `NN64` and a method `hash(maxval)` in two versions, for `NN64` and `NN32`. The working library has neither on `Any`. Only the unfinished draft api `Library/incomplete/basic/Fortress.Core.fsi` declares both there. The library also has no hash table: `Map` and `Set` are balanced trees over ordered keys, and `IntMap` is a trie over integer keys.
- **Conditions:** Holds for `Library/` and `ProjectFortress/LibraryBuiltin/`. It is an absence found by reading and by a search for "hash". No program that calls the two was run.
- **Consequence:** A worker cannot call `x.hashCode` or `x.hash(n)` in a Fortress program, and cannot look for an existing hash table in the library to build on. Who wants hashing has to implement the specified declarations, with the draft as the team's starting point. The entry does not say this last part; it is my conclusion.
- **Evidence:** Read in the specification and the code, plus the search. Detail in the report's section 5.
- **Could not resolve:**
  - "`hash(maxval)` at `NN64` and at `NN32`": whether the type is that of `maxval`, of the result, or of both. I took both (wording).
  - "on one other type": not named (does not block).

## F-584: forwarding methods in the compiled library

- **Established:** In the compiled `FortressLibrary` component of the one library, about half of the methods (4,331 of 8,379) do nothing but load their parameters, call one other method and return, perhaps with casts. No single place writes them: `InstantiatingClassloader.forwardingMethod` does, and so do six named methods of `CodeGen`.
- **Conditions:** Counted in one jar, of commit `e95e207f4e`. Left out are static and instance initializers, the classes that the class loader makes from templates at run time, and the library's other components.
- **Consequence:** Whoever adds a second version of each method, such as one that takes unboxed parameters, must also add it for the forwarding methods, and at every one of the listed writers. An edit of `forwardingMethod` alone leaves the forwarding methods of the other writers without it.
- **Evidence:** The count over the jar, and the writers read in the code. The report holds the counting program.
- **Could not resolve:**
  - "stamps" ("the classes that the class loader stamps"): the skill uses "stamp" only for the build's hash, and says that the class loader "makes" a class from a template. I took it as that (wording, or a term of the project that the skill lacks). Also in F-585.
  - "and one that only `forwardingMethod` writes misses those of the other writers": "one" is the second form, and "those" the forwarding methods. It took a second reading (wording).
  - A space is missing after "at several places:".

## F-585: large dispatch methods

- **Established:** In the same compiled classes, a dispatch method that has to test for a generic declaration is often too large for HotSpot to inline, even where the call is hot. More than a quarter of those counted are over the limit of 325 bytes of bytecode. Fewer than a tenth of the comparable methods without a generic declaration are. The reason is that the dispatch method contains, as its own bytecode, the inference of the generic declaration's static arguments (`OverloadSet.generateCall`).
- **Conditions:** One jar, of `e95e207f4e`. The count is approximate in both groups. A generic arm is recognised by a call of `loadClosureClass`, which another kind of method makes too, and nobody knows how many of these are in the count. Some of the methods in the other group hold a `typecase` and are no dispatch methods. Loader-made classes and other components are not counted. The cost of passing the limit is known only for microGPT's step.
- **Consequence:** Adding a run-time test to a dispatch method with a generic arm can push it over the limit and so stop its inlining. A worker should look at the size before and after, and not take one more test as free.
- **Evidence:** Sizes measured; the cause read in the code. That HotSpot does not inline these methods is inferred from the size and was not observed.
- **Could not resolve:**
  - "a generic arm": the skill uses "arm" only for a clause of a `typecase`. I took it as the part of a dispatch method that tests for and calls one generic declaration (unclear wording, deducible from the sentence on the cause).
  - "a method that opens a value to its size": the gloss after F-456 ("a call whose size is read off the value when it runs") carries the sense, that a static size is known only from the value at run time. The verb "opens" is not in the skill (a concept that I lack, and it does not block).
  - "microGPT's step (F-501, the boxes that stay in it)": I took "step" as one training step, and "boxes" as boxed numbers. What the limit costs there is not said (wording).

## F-593: subtype tests by variance at run time

- **Established:** The compiled path has a run-time descriptor for each trait or object type. The descriptor can already say which static arguments the type has at each generic trait above it. The present subtype test, `RTTI.runtimeSupertypeOf`, does not use that and only asks whether one Java class is assignable to the other. So with a covariant `C`, it says no to "is a `CImpl[\Dog\]` a `C[\Animal\]`", though variance would say yes. A test that compares the generic's name and then the arguments gives yes from the same descriptors. What the run time does not have is which parameters are covariant or contravariant. The team planned a place for it in the `.xlation` file beside each template. The field is there, and every writer puts 0 into it.
- **Conditions:** Compiled path only. Observed at `e95e207f4e`, against the compiler's prelude and not the one library, for one generic with one parameter directly above the type. The rest is read in the code. Operator parameters have no getter; their names are in the descriptor class's name. Tuple and arrow descriptors compare their parts already. Variance at run time is future work by P-62.
- **Consequence:** Who builds variance later needs no new way to find the static arguments. They write the variance into the existing field of `.xlation`, carry it to the run time, and change the test to compare arguments by it. They also have to settle which instance is taken when a type is below two instances of one generic. The checker refuses this today (R-850), and the getter answers from one direct supertrait without choosing the lowest.
- **Evidence:** A probe program, `perf-probes/variance/RttiProbe.java`, for the two tests' answers and the 0. The general rule for getters and interfaces, and which instance a getter answers for, are read in the code.
- **Could not resolve:**
  - "So a test by variance lacks one thing at run time": the two sentences before it describe a second lack, the choice of the lowest instance. I cannot tell whether "one thing" leaves that out because two instances are refused today, or whether it is overlooked (unclear wording).
  - "written in the probe": the probe is named only at the end, in the evidence (order of the text, minor).
  - "the lowest instance": taken as the most specific one in the subtype order (minor wording).
  - "The descriptors of tuples and arrows do compare their parts": whether by variance, an arrow's parameter the other way round, is not said (wording, minor).

## F-597: a program's own integer type

- **Established:** A program can declare its own integer type as a value object that extends `Integral[\ItsOwnName\]`. It compiles against the one library, and runs on walk and on the compiled path with operators, ordering, coercions and numerals. Of 76 things that `ZZ64` can do, more than half worked on both paths with the trial type `ZZ128`.
- **Conditions:** Counted at `e95e207f4e`, and not again after `=` changed. Not working: `SUM`, `PROD` and the dot product (R-436); a vector's `+`, `-` and scaling (R-1356); compiled, a computed constant such as `3 + 4` (R-1624); the type as a shift count or an exponent (R-1625); its least value as a numeral (P-174); and the norm of a vector of it (F-324). The declaration passes the checker only because of a hole in the check of closed traits (R-487), since `AnyIntegral` is closed (P-44).
- **Consequence:** Library code must not go through the library's integer types one by one without an `else`: that compiles, and then fails at run time at a program's own type. A program's type needs just an `=` for two of its own values. Who repairs R-487 must know that the repair would refuse such types, so that is a question to raise first. A generic zero, one and array factory in the library waits for two missing features of the checker: a type test that narrows a type parameter, and a bound that says that a type accepts numerals.
- **Evidence:** Observed with `explorations/perf-probes/user-zz128/run.sh`. No test in the gate guards it. The `=` part has the test `NumberEqualityOwnTypeWalk`, which was not run for `ZZ128`.
- **Could not resolve:**
  - "a vector's dot product", "a vector's `+`" and "a vector of it": by the skill (`library.md`), `array1` at a program's own number type gives a plain array and not a `Vector`. So how a program comes to a vector of its type is unclear to me (a point that the entry leaves out).
  - "a list of the library's integer types with no `else`": I took it as a `typecase`, or a set of overloads, over the types. The entry does not say `typecase` (wording).
  - "for want of two rules: a type test does not narrow a type parameter, and no bound says ...": what follows the colon is what is lacking, and not the two rules. Clear at the second reading (wording).
  - "from a list of the library's own types in the library or the checker" does not say which of the failures come from which list (does not block).

## F-622: `=` between two number types

- **Established:** In the one library, `=` between two of the library's numbers compares their exact mathematical values, whatever the types, also where the static type is `Any`, `Number` or a type parameter. Where one type takes both, the `=` of the narrowest such type runs, after exact conversions. Otherwise the library's general generic `=` compares them as rationals, or as floats if both are floats. So `ZZ64` 3 equals `RR64` 3.0, and 2^53 + 1 as `ZZ64` does not equal 2^53 as `RR64`, though it does after the explicit, rounding `asRR64`. Equal infinities are equal, and NaN equals nothing. Generic code over `Integral[\I\]` can compare with the numeral 0.
- **Conditions:** Not with the compiler's prelude, where `RR64 = ZZ64` is refused. Values that are not both library numbers are compared by `SEQV`. That includes a program's own number type beside a library number, unless that type's own `=` takes the pair, directly or by a conversion. Only `=` is so: `+` and `<` between types with no common type stay refused. Walk converts a value typed `Any` or by a type parameter first. This shows for a program's own number type and for a numeral that rounds (R-1016, accepted for now). Compiled, pairs or triples typed `Any` with different number types at one place are unequal, where walk compares them element by element (R-1437).
- **Consequence:** A worker can rely on `=` as exact between library numbers on both paths, and should not put an `asRR64` before the comparison. The general `=` should not stand in a hot loop: compiled, it is some twenty times slower than a one-type `=` for two different integer types typed `Any`, and over a hundred times for an integer and a float. This is how P-165 is built.
- **Evidence:** `tests/NumberMixedEqualityWalk` asserts the values on both paths. The prelude's refusal was observed. The times were measured once, on a loaded machine.
- **Could not resolve:**
  - `SEQV`: the parts that I may read name it but do not define it; `tests-writing.md` sends the reader to `revival-changes.md`, "Traits and objects". I took it as strict equivalence, the same object or equal value objects (a language concept that I lack here, which a worker would find in that part).
  - "a value typed `Any` or by a type parameter converts first": to what is not said. From `interpreter.md` I took "by its run-time type, before the `=` is chosen" (wording; the skill settles it).
  - "stay refused where no type takes both": on which path, and whether walk stops at run time, is not said (wording, minor).
  - "the rung that made the comparison exact": "rung" is in the skill (one change of a climb batch). Clear.

## F-625: object expressions

- **Established:** Walk has a pass (`DesugarerVisitor.forObjectExpr`) that turns each object expression into a named declaration at the component's top level and puts a reference to it at the old place. The compiled path has no such pass. The checker checks the expression where it stands, and the code generator refuses it (R-375).
- **Conditions:** Read in the code and in the git history; the entry cites no run. The team once had a converter for the compiled path, which R-375 locates in git. The switch `Shell.getObjExprDesugaring()` is read by nothing.
- **Consequence:** A program with an object expression runs under walk and does not compile. Who builds it for the compiled path should start from the team's old converter, and should not expect the switch to turn anything on. The entry does not say this; it is my conclusion.
- **Evidence:** Code and git history, read. Detail in the report's section 3, item 1.
- **Could not resolve:** nothing that blocks. "Leaves a reference in its place" does not say how the variables of the surrounding code reach the new declaration.

## F-627: the prototype of the component store

- **Established:** The scripts in `bin/comp/` are the team's prototype, of January 2012, of the store of components that the specification describes. They compile into the store, link components into a compound component (one that contains others), run, upgrade, extract a part, and constrain exports. The team's later `linker/` replaced only two pieces, the renaming of class files and the table of which component implements which api. It did not replace the compound component, the copies of the parts or the upgrade. `bin/fortress` has none of the store's commands (R-1033, R-1223, R-1224, R-1225).
- **Conditions:** The scripts do not work as they stand. They need three small changes, kept as a patch beside the report, and one of them restores commented-out code in `CodeGenerationPhase.java`. They were tried only with small components that hold functions. Two versions of one component in one program clash, because one folder holds one class file of a name. `install` does not exist, and `fhide` is empty.
- **Consequence:** `bin/comp/` is not dead code to delete because `linker/` came later. It is the only place that shows how the team meant the compound component and the upgrade to work. Who builds the missing commands starts there, applies the patch to try the scripts, and has to solve the name clash (F-628).
- **Evidence:** Observed at `54323c51ee` by the evidence script. What `linker/` took over is read in the code and the history. No test in the gate.
- **Could not resolve:**
  - "The team's later `linker/`": which folder. F-628 names `scala_src/linker/`, while the skill's rule for paths would make this `ProjectFortress/src/com/sun/fortress/linker/` (unclear wording).
  - "it took over the renaming of class files" beside F-628, by which `HygienicRenamer` in `linker/` renames nothing: I take these as two different renamings, but the entry does not say so (wording).
  - "They run only with three small changes": that the tree does not hold these changes is only implied by the `.patch` (wording, minor).
  - "the copies of the parts": I took it that a compound component holds its own copy of each component in it. The skill has nothing on the component store (a concept of the specification that I lack; minor).

## F-628: `HygienicRenamer.scala`

- **Established:** The class is meant to rename the names in the parts of a compound component, but it does nothing. Its `walk` returns its input, the two methods that hold the rule are not called by `walk`, and nothing uses the class. The rule at a use: an exported name stays, a name that comes through an api becomes `Compound?Api?name`, and a part's private name becomes `Compound?Part?name`.
- **Conditions:** The rule itself is unfinished. At a declaration, an unqualified name is not changed, and a name qualified by its api becomes `Compound?Part?name` where the use gets `Compound?Api?name`. So uses and declarations would not match. Operators are not renamed.
- **Consequence:** Adding a call of the class is not enough. Who wants the renaming has to make `walk` rename, and has to make the declaration's rule give the same names as the use's.
- **Evidence:** The two methods' answers and the unchanged tree, observed at `54323c51ee` with two small components (`renamer.txt`). The exported name, the operators, and that `walk` calls neither method, read in the code.
- **Could not resolve:**
  - "There a name without its api's name ...": "There" points to the end of the sentence before, where the name is declared. I read it so because the examples then fit; it could be missed (wording, minor).

## Summary

| Entry | Clear? |
|---|---|
| F-523 | clear |
| F-524 | clear, except which type "`hash(maxval)` at `NN64`" speaks of |
| F-584 | clear; "stamps" is not in the skill |
| F-585 | clear after deducing "generic arm"; "opens a value to its size" rests on the gloss |
| F-593 | clear, except whether "lacks one thing" leaves out the choice of the lowest instance |
| F-597 | clear, except how a program gets a vector of its own type |
| F-622 | clear; `SEQV` is not defined in the parts that I may read |
| F-625 | clear |
| F-627 | clear, except which folder `linker/` is, and how its renaming goes with F-628 |
| F-628 | clear |
