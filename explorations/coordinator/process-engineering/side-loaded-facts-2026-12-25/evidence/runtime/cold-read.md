<!-- Cold read of runtime/clean.txt: what each of the ten facts says to a reader with only the worker's skill, and what stayed unclear. -->

# Cold read of `runtime/clean.txt`

Read with: `CLAUDE.md`, the `fortress-repo` skill's core, and its parts `compiler.md`, `interpreter.md`, `library.md`, `records.md`, `specification.md`, `tests-writing.md` (searched, not `revival-changes.md` or `sources.md`). Nothing else. All ten entries are facts.

Marks under "Could not resolve": **[blocks]** I cannot say what is meant; **[two readings]** I chose one, the other fits too; **[guess]** I inferred the meaning, and it is probably right; **[small]** a stumble only. **Language** = a concept that the skill does not give me. **Wording** = the sentence.

## F-523, uninitialised array elements

- **Established:** By the specification, the programmer must see to it that each array element is initialized before its first read. The arrays chapter puts this on the programmer and prescribes no check by the implementation. Its footnote only describes the error as what the team's implementation of the time did. Two other texts of the team say that the read raises: the comment on `init` in `FortressLibrary.fsi`, and the memory model's principle that a program must not read a value never written and must fail by throwing an exception. No type has a specified default value that the read could return.
- **Conditions:** The statement of what happens today covers arrays made by a factory, on both paths: the program stops with an error that no `catch` takes. The reading of the arrays chapter as asking for no check is the review's reading, not a sentence of the text. The dates (2006 for the principle, 2008 for the chapter) come from the published editions, since the git import of 2009 dates nothing.
- **Consequence:** A program must initialize before it reads. A worker does not cite the specification as demanding a check at each read, does not invent a default value, and does not drop, or make catchable, today's error on his own: whether the read raises at all is an open decision of the curator. R-1478 holds the gap that no `catch` takes the error.
- **Evidence:** The texts, read in the published editions and the LaTeX. The behaviour on both paths, observed. Review of 2026-12-14, sections 2, 3 and 7.
- **Could not resolve:**
  - **[two readings]** "with an error that no `catch` takes (R-1478)". Is R-1478 the defect that it cannot be caught, or the row of the whole question whether the read raises? Wording.
  - **[small]** "The memory model's principles say more, about a program that breaks the memory model". I take it that a read before initialization is such a breach. The entry does not say so. Wording.
  - **[small]** "As the review reads the texts": "the review" is named only in the last sentence. Wording.
  - **[small]** "of an array that a factory makes": is this only the limit of what was run, or do other arrays (an array literal, a store used directly) behave in another way? Wording.
  - **[small]** Which library the compiled observation used (one library or prelude) is not said.

## F-524, `hashCode` and `hash(maxval)`

- **Established:** The specification declares a getter `hashCode(): NN64` and a method `hash(maxval)`, at `NN64` and at `NN32`, on the trait `Any`. The library has neither. Only two drafts in `Library/incomplete/basic/` declare them. The library has no hash table: `Map` and `Set` are balanced trees over ordered keys, `IntMap` is a trie over integer keys.
- **Conditions:** Holds for `Library/` and `ProjectFortress/LibraryBuiltin/`. No program that calls the two was run, so the failure at a call is inferred.
- **Consequence:** Do not call `hashCode` or `hash` in a program. A keyed collection needs an ordered key or an integer key. Whoever adds hashing adds something specified and unbuilt. The drafts are not importable (the skill says that `Library/incomplete/` is not on the source path), so they show intent only.
- **Evidence:** Read in the specification and the code, and a search of both folders for "hash". Review of 2026-12-14, section 5.
- **Could not resolve:**
  - **[small]** The entry gives no ledger row and does not say that there is none, so I cannot tell whether the gap is recorded as a defect.
  - Otherwise clear.

## F-584, forwarding methods

- **Established:** In the compiled classes of the `FortressLibrary` component of the one library, 4,331 of 8,379 methods only load their parameters, make one call (casts allowed) and return. They are written in seven named places, one in the class loader's code and six in `CodeGen`.
- **Conditions:** Counted in the jar built from commit `e95e207f4e`. Left out: static and instance initializers, the classes that the class loader makes at run time, and the library's other components. So the share for a whole running program is not known.
- **Consequence:** A design that gives every method a second form (such as unboxed parameters) must change every one of the listed writers. Changing `forwardingMethod` alone leaves many methods without the second form.
- **Evidence:** A count by a program over the jar; the writers read in the code. The appendix of the report holds the counting program.
- **Could not resolve:**
  - **[two readings]** "to give each method a second form ... is mostly a matter of forwarding methods". Half is not "mostly". It can mean that most of the methods to be touched are forwarders, or that most second forms would themselves be forwarders to the first form. The consequence differs. Wording.
  - **[guess]** "the classes that the class loader stamps": I take "stamps" as "makes from a template for one instantiation". The skill says "makes its class", and uses "stamp" only for a build hash. Wording.
  - **[small]** "The class loader and the code generator write these methods": stamped classes are not counted, so it is unclear whether what `InstantiatingClassloader.forwardingMethod` writes is in the 4,331. Wording.
  - **[small]** "principal" in `forwardToPrincipal` is only a method name to me.

## F-585, dispatch methods over HotSpot's inlining limit

- **Established:** A dispatch method tests its arguments' run-time types and calls the matching declaration. Where one of these declarations is generic, the method also holds, inline as bytecode, the inference of that declaration's static arguments, which makes it large. More than a quarter of the dispatch methods counted as having such an arm exceed 325 bytes, above which HotSpot's C2 does not inline even a hot method. Of the methods without such an arm that make at least two type tests, 8 of 135 exceed it.
- **Conditions:** One library, `FortressLibrary` component, jar of `e95e207f4e`; classes made by the class loader and other components not counted. A generic arm is recognised by its call of `loadClosureClass`, which some other methods make too, so the first count can hold an unknown number of false members. A few of the 135 are `typecase` methods.
- **Consequence:** Adding a type test to a dispatch method with a generic arm can push it over the limit, so measure its size. A cost in run time is shown only for microGPT's step; for another program it has to be measured.
- **Evidence:** Sizes measured; the cause read in `OverloadSet.generateCall`; that HotSpot really does not inline these methods is inferred from their sizes, not observed.
- **Could not resolve:**
  - **[guess]** "generic arm": not in the entry nor in the skill. I take it as the branch of a dispatch method for a generic declaration. Wording: the title rests on it.
  - **[guess]** "a method that opens a value to its size makes that call too (F-456, the compiled call at an opened size)". "Opens" is not in the skill, and the gloss repeats the word. Perhaps it is the case of `reflect` in `NatReflect.fsi`, where a value whose size is known only at run time binds a `nat` parameter at the call. Language, and wording.
  - **[small]** "the methods counted as such": their number is not given, though 135 is given for the other group, so the two shares cannot be compared in weight.
  - **[two readings]** "a test added to a dispatch method": a type test, not a test program. The next words settle it, but at first it reads as a gated test. Wording.
  - **[small]** "microGPT's step (F-501, the boxes that stay in it)": a training step, I suppose, and boxed numbers. Not explained.

## F-593, run-time descriptors and variance

- **Established:** On the compiled path, each trait or object type has a run-time descriptor. It already can tell the static arguments of every generic trait above the type, by one getter for each static parameter. Today's subtype test, `RTTI.runtimeSupertypeOf`, does not use these getters: it only asks whether one Java class is assignable to the other. So a `CImpl[\Dog\]` is not found to be a `C[\Animal\]` for a covariant `C`. What is missing at run time is only the record of which parameters are covariant or contravariant. The team planned a place for it in the `.xlation` file beside the template; the field exists, and every writer puts 0 in it.
- **Conditions:** Compiled path. Tuple and arrow descriptors do compare their parts already. Operator parameters have no getter. Observed for one generic with one parameter, one step above the type, at `e95e207f4e`; the rest was read in the code.
- **Consequence:** Whoever builds variance need not add static arguments to the descriptors. He writes the variance into the `.xlation` number, and makes the test compare name and arguments by it. Until then a test of a covariant instance answers false (F-592).
- **Evidence:** `perf-probes/variance/RttiProbe.java` for both tests' answers and the 0; the general rule for getters and interfaces, and the writers of the number, read in the code. Design note `05-variance.md`, 2.3 and 5.3.
- **Could not resolve:**
  - **[two readings]** "whether the Java class of the one type is assignable to that of the other": the class of the descriptor, or the class of the type's values? Wording.
  - **[blocks]** "Where a type has several instances of one generic above it, the one getter answers for the lowest, as the design states it by the team's rule that a unique lowest one exists." The skill says that no type may extend two instantiations of one generic trait. So I do not know when this case arises (only with a covariant generic?), what "lowest" means for a contravariant parameter, which "design" is meant, and whether the code does this or only the design says it. Language and wording.
  - **[small]** "A test by the generic's name and its arguments ... answers true for both": it exists only in the probe, I think. The sentence can be read as a test in the tree. Wording.
  - **[small]** `Dog` and `Animal` are not introduced; that `Dog` extends `Animal` is assumed.
  - **[small]** The skill says that `covariant` does not work yet and that the revival finishes it later (P-62, R-404). The entry names neither, so its reader does not learn from it that the wrong answer is a known, planned gap.
  - **[small]** "contravariant": the skill knows only the modifier `covariant`; whether Fortress has the other one on a trait's parameter, I could not find. Language.

## F-597, a program's own integer type

- **Established:** A program can declare its own integer type as a value object that extends `Integral[\ZZ128\]`. It compiles against the one library and runs on both paths, with operators, order, coercions and numerals. Of 76 things that `ZZ64` can do, more than half work on both paths for it.
- **Conditions:** One library. Not working: `SUM`, `PROD`, dot product; a vector's `+`, `-` and scaling; compiled, a constant such as `3 + 4`; the type as shift count or exponent; its least value as a numeral; a norm. Most of these come from places in the library or checker that list the library's own types. The count dates from `e95e207f4e`, before a change of the library's general `=`. The checker accepts the header only through a hole in its check of closed traits.
- **Consequence:** Declare such a type below `Integral`, not `AnyIntegral`, which the curator keeps closed. Give it an `=` for two of its own values. In library code, do not branch over a list of the library's integer types without an `else`: it fails at run time at a program's own type, and no compile refuses it.
- **Evidence:** Observed by `explorations/perf-probes/user-zz128/run.sh`; no gated test guards it. The `=` across a conversion is tested by `tests/NumberEqualityOwnTypeWalk`, not for `ZZ128`.
- **Could not resolve:**
  - **[blocks]** "before the library's general `=` was generic". I do not know what became generic, whether this means that the count of 76 is out of date, or in which direction. "General `=`" is explained only in F-622. Wording.
  - **[blocks]** "A library that treats a program's type in its identities and array factories runs under walk, but the compiled checker refuses it for want of two rules". Which library: a trial version of the one library, or any library that a user writes? "Identities" could be the zero and one of a type (I guess so) or algebraic laws. Wording.
  - **[two readings]** "the checker accepts it only through a hole in its check of closed traits (R-487)": "it" is the type `ZZ128` or its header. And it is not said what follows: is the type legal by the curator's decision, and would the repair of R-487 refuse it? A worker who repairs R-487 needs that. Wording.
  - **[guess]** "generic code with promotion": the conversion of a narrower operand inside a generic function? The skill does not use "promotion". Language or wording.
  - **[small]** "beside any other number, F-622": the sentence has no predicate. I read: "what `=` does beside any other number, F-622 says". Wording.
  - **[small]** "a vector's dot product ... a vector of it has no norm": by the skill, the factories `array1` and `array2` give a plain array at a program's own number type, not a `Vector`. So I do not see how one gets the vector that these limits are about.
  - **[small]** "More than half" of 76: the reader cannot tell whether the listed limits are the whole rest.

## F-622, `=` between number types

- **Established:** In the one library, `=` between any two of the library's numbers compares their exact values, on both paths, also when a static type such as `Any`, `Number` or a type parameter hides a number's type. If both types convert into a common one, the `=` of the narrowest such type runs, and no implicit conversion loses anything. If not, the library's general `=` compares exactly, as rationals in `QQ`, or as floats if both are floats. So `ZZ64` 3 equals `RR64` 3.0, and 2^53 + 1 does not equal the `RR64` 2^53. NaN equals nothing; equal infinities of `QQ` and a float are equal.
- **Conditions:** The one library only: against the prelude, `=` between an `RR64` and a `ZZ64` is refused. A program's own number type beside a library number compares by `SEQV`, unless one of its own `=` takes the pair. `+` and `<` between types with no common type stay refused. Walk converts first where the static type is `Any` or a type parameter, which differs at a program's own type and at a numeral that rounds; the curator accepts that for now. Compiled, tuples typed `Any` whose elements have different number types are unequal, against walk (R-1437, a defect).
- **Consequence:** Mixed `=` can be relied on for exact answers, and is different from `n.asRR64 = x`, which rounds. Do not use the general `=` in a hot loop: convert to one type first. For a program's own number type, declare an `=` that takes the pair.
- **Evidence:** `tests/NumberMixedEqualityWalk` on both paths; the prelude's refusal observed; the times measured once on a loaded machine.
- **Could not resolve:**
  - **[two readings]** "Any other two values compare by `SEQV`." Read alone, it says that two strings or two lists compare by `SEQV`. I think that it speaks only of the general `=`, reached when no more specific `=` applies (the skill says that a list's `=` is element by element). The entry does not say so. Wording.
  - **[two readings]** "Compiled, for two integers of different types it took some twenty times as long". Two integer types convert into a common one, so by the entry's own rule the `=` of that type runs, not the general one. Does "it" mean the general `=` where a static type hides a type, or any mixed `=`? The answer decides whether `zz32 = zz64` in a loop is slow. Wording.
  - **[blocks]** "A generic Euclid's `if b = 0` ends, compiled, at `ZZ`, `ZZ64` and `ZZ32`." I guess: a generic function with Euclid's algorithm terminates, since `b = 0` becomes true though `b` has a type parameter's type and `0` another. Neither "ends" nor the reason for the example is explained, nor what walk does. Wording.
  - **[small]** `n` and `x`, in `n.asRR64 = x`, `n + x`, `(n, x)`, are never introduced. I take `n` as a `ZZ64` and `x` as an `RR64`. Wording.
  - **[small]** "and compiled also for numbers of two types where a static type hides one": the subject "That" is the general `=`. This took two readings. Wording.
  - **[small]** "It builds P-165": "It" is the library's `=`; the nearest subject is the timing. Wording.
  - **[small]** `SEQV` is not explained here; the skill only shows that it separates value objects from reference objects. Language.

## F-625, object expressions

- **Established:** Walk lifts each object expression to a generated top-level declaration and leaves a reference to it in its place (`DesugarerVisitor.forObjectExpr`). The compiled path has no such pass. Its checker checks the expression where it stands, and its code generator refuses it.
- **Conditions:** Holds for both libraries, as far as I see, since it is about the compiler. The team once had a converter for the compiled path; it is only in the git history. The switch `Shell.getObjExprDesugaring()` still exists, but nothing reads it.
- **Consequence:** An object expression runs under walk and does not compile. In a compiled program, write a top-level `object`. Whoever builds the feature adds a lifting pass before the code generator, begins from the team's converter (R-375 says where), and does not expect the switch to do anything.
- **Evidence:** Read in the code and the git history; no run is named. Harvest review, section 3, item 1.
- **Could not resolve:**
  - **[small]** "leaves a reference in its place": how the variables that the expression captures reach the lifted object is not said. A reader who wants to build the same on the compiled path will ask that first.
  - Otherwise clear.

## F-627, the scripts of `bin/comp/`

- **Established:** `bin/comp/` holds the team's prototype, of January 2012, of the store of components that the specification describes: compile into the store, link into a compound component, run, upgrade, extract, constrain. The team's later `linker/` did not replace it: it took over only the renaming of class files and the table from api to implementing component. `bin/fortress` offers none of the rest.
- **Conditions:** The scripts run only after three small changes, kept as a patch beside the study, so not as the tree stands. Tried only with small components that hold functions. Two versions of one component in one program clash.
- **Consequence:** By the rule to keep the team's work, the scripts are not dead code: they carry a design that lives nowhere else. Whoever builds upgrade, extract or constrain begins there, with the patch. The missing commands have rows: R-1033, R-1223, R-1224, R-1225.
- **Evidence:** Observed at `54323c51ee` by `component-system.sh`; what `linker/` took over, read in the code and the history; no gated test.
- **Could not resolve:**
  - **[guess]** "compound component", "extract a part", "constrain", "hide", "install", "upgrade": the skill has none of these (it has component, api and link). I read a compound component as one component that contains copies of others and that has their exports. "Constrain what a component exports" beside "hide": the difference is not clear to me. Language.
  - **[two readings]** "has no command to upgrade (R-1033), to extract or to install, which has no script either (R-1223), or to constrain or to hide, whose script is empty (R-1224)". I read: only install has no script, only hide has an empty one. Each clause can also take both verbs before it. The first sentences say that a script extracts and one constrains, which decides it only after a second look. Wording.
  - **[small]** "the folder of code to run has room for one class of a name": I read that two classes of one name cannot both lie there. Wording.
  - **[small]** "the study reads the names of `HygienicRenamer` as made for this gap": "the study" is the report at the end, and "this gap" the clash of two versions. Wording.
  - **[small]** `linker/` stands without its parent; F-628 shows `scala_src/linker/`.
  - **[small]** "turns a commented block ... on again": a block that is commented out. Wording.

## F-628, `HygienicRenamer`

- **Established:** The class in `scala_src/linker/` is unfinished. Its method `walk` gives back the tree unchanged, and nothing calls the class. It contains a rule for unique names inside a compound component: exported names stay, a name passed between parts through an api gets `Compound?Api?name`, a private name gets `Compound?Part?name`. Nothing applies the rule.
- **Conditions:** The rule itself has two holes. A declaration written without its api's name is left as it is, but its uses are renamed, so they would no longer match. Operators are never renamed.
- **Consequence:** Do not just add a caller. Whoever finishes it makes `walk` apply the rule, and repairs the rule for unqualified declarations and for operators first. The class stays, as the team's idea for keeping names apart.
- **Evidence:** The generated names and the unchanged tree, observed at `54323c51ee` with two small components (`renamer.txt`). The case of an exported name, the operators, and that `walk` calls neither method, read in the code.
- **Could not resolve:**
  - **[small]** `walk` is a method here, and in the record the word is the interpreter's name. The backticks and "Its" settle it, but "`walk` calls neither" made me stop. Wording.
  - **[small]** The names were "observed" though `walk` never applies the rule: I suppose that the probe called `replaceAtDecl` and `replaceAtUse` itself. Not said. Wording.
  - **[guess]** "compound component", "part": as in F-627. Language.

## Across the entries

- Paths of notes come in two forms: `reviews/...`, `perf-probes/...`, `representation-design/...` and `compile-ladder/...` without `explorations/`, and `explorations/perf-probes/...` with it (F-597). I took the first as relative to `explorations/`; no entry says so. In the same way `Library/` and `Specification/` are at the root, while `tests/`, `scala_src/`, `interpreter/` and `compiler/` are not.
- "The one library", "prelude", "both paths", "walk" and "rung" were clear with the skill. "Descriptor" has two other senses there (a size's descriptor, and a JVM method descriptor); in F-593 the entry's "run-time descriptor of a trait or object type" and the class name `RTTI` make it clear. "Stamps" (F-584, F-585), "arm" (F-585) and "opens to its size" (F-585) were not in it.
