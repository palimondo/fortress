# Cold read of `clean.txt` (nine facts)

Read with `CLAUDE.md`, the `fortress-repo` skill's core, and its parts `compiler.md`, `interpreter.md`, `library.md`, `records.md`, `tests-writing.md`, `tests-running.md`, `build-and-caches.md` (searched for terms; the natives and runtime sections read whole). Not read: `revival-changes.md`, `sources.md`, the record, the tree, any report, the first cold read.

All nine are facts; none is a position.

## F-666: one rule picks the Java helper of a binding

**Established:** Interpreter and compiled path choose the static Java method behind `builtinPrimitive("…")` with one function, `NativeTypes.choose`, from one table in `compiler/NativeTypes.java`. The table has a list for each library (prelude, one library). A row pairs a Java type with a Fortress type (name and api), says at which places the pairing holds (`import java`, parameter, result), and how compiled code converts in both directions. A helper fits if each declared parameter type, and the declared result type, is paired by a row with the helper's Java type there. Among several fitting overloads the most specific wins: same Java type at each parameter, or the other has the general one (`Object` is more general than the interface of `Any`). If none is most specific, the binding is refused.

**Conditions:**
- Matching is by name and api, whatever the static arguments. A program's own type with a library type's name matches no row.
- No coercion: a `ZZ32` parameter does not reach a helper that takes a `long`.
- The rule compares types, not meaning: a signed helper over `int` also fits `NN32`.
- `Object` or `Any`'s interface as a helper parameter takes every declared type, compiled only. As a helper result it fits a declared `Any` or a type parameter; the code casts, and the checker does not verify that the helper keeps to the type parameter. Walk binds such helpers only where it runs an operation of its own in their place.
- Compiled only: a declared result that is a supertype of the row's type (`Number` over `int`). Walk refuses it, which is walk's defect (R-1807).

**Consequence:** To let helpers take a new type, add a row in this table; six named readers follow it. More places are needed in three cases: a type that compiled code does not represent yet (the places of F-519), one more Fortress type over `int` or `long` (two transfers, F-308), and walk (`carried`, `unbox`, `box` in `StaticNativeApp`, in `box` also by the Fortress type's name). Four mistakes are refused with the same words on both paths: a misspelt helper, a type that no Java type carries (varargs included), no fitting overload, no best overload. Because the types alone decide, a worker must test the values of a helper over `int` or `long`.

**Evidence:** Read in the code; one JUnit test and a list of compiled, one-library, walk and `import java` tests. No test holds the refusal of several overloads, as the entry says.

**Could not resolve:**
- "over a helper's `long`" (`f(x: ZZ32): ZZ64`): unclear wording, slight. It does not say whether the `long` is the parameter or the result. Only the parameter makes sense, since a `long` result would fit `ZZ64`.
- "the checker does not set the helper against it": unclear wording, slight. "It" can be the type parameter or the cast. I read: nothing checks that the helper's value has the type that the type parameter stands for.
- "where it answers the helper with an operation of its own": unclear wording, resolved only by F-299 (walk runs its own operation and never calls the helper).
- "its places of F-519 (the copies of the types' machine representations)": I know that places must be edited, not which. A pointer that I may not follow, not a fault of wording.

## F-298: the binding is a node of the syntax tree

**Established:** A `builtinPrimitive` body whose string is under `com.sun.fortress.nativeHelpers` becomes a `NativeOperation` node in the first desugaring, before names are bound, on both paths and in every kind of declaration, also in components that import a grammar. The node holds the string and the declaration's parameters, with `self` first in a method. In a compile the type checker picks the helper by F-666 and records it in the node (`NativeHelper`: class, method, descriptor, Fortress types); the code generator writes the call from that. Walk picks when it loads the declaration.

**Conditions:**
- `typecheck`, `desugar` and `compile` refuse a wrong helper; `parse`, `api`, `disambiguate` and `grammar` do not.
- A string outside the package (walk's glue classes) makes no node and stays an ordinary call. Against the prelude the compile stops, since no such function is declared. Against the one library the compile and the count and distance stages accept it, and the program stops when it makes the call. That is a gap against P-58.
- Object expressions do not compile at all, so a helper there cannot run compiled.
- A public method in the helper's class with a Java type that no row holds stops the compile after the checker (R-368).

**Consequence:** Check a binding with `typecheck` or `compile`, not `parse`. Do not take a clean compile against the one library, or a clean count or distance, as proof that no glue class is bound; look at the strings. Keep each public method of a helper class at types that the table holds.

**Evidence:** Named compiled tests, a one-library test for the grammar case, a JUnit test for `parse` before and after a compile. The run-time stop against the one library was seen in a run before the node existed (`a67d6e4a2a`); that it still holds is only read in the code.

**Could not resolve:**
- "(R-?1)": not a row number. It looks like a placeholder for a ledger row not yet numbered; a worker cannot look it up. Unclear only until it is filled in.
- "It builds P-58": "It" follows a sentence about R-368. I take it as the whole mechanism, and "builds" as "carries out the decision". Slight.

## F-299: how walk loads the helper

**Established:** Walk can bind a helper as well as its own glue classes, and uses the rule of F-666 on the types written in the declaration. The loader (`StaticNativeApp.choose`) does this when it makes the declaration's closure. It offers the rule only the Java types whose values walk can make (`carried`): the primitives, `String`, `BigInteger`, the library's reader and writer classes; not `Object`, the interface of `Any`, or an array store. It identifies a type by name and api; a name without an api is a type of the declaring component. `self` has the type that declares the method. Parameters are read from the header, not from the node, because walk renames `self` in bodies. A library exception raised by a helper becomes the interpreter's library's exception of that name.

**Conditions:**
- A refused binding normally stops the program at load. In a dotted method of a generic trait or object it stops when an instance's method is made; in a local function, when its block runs.
- For the helpers in `OWN_OPERATIONS` (`ilkName`, `SEQV`, threads, `abort`, `printTaskTrace`) and all of `arrayOps`, walk runs its own code and never the helper. Their bindings are still checked, against all rows of the table, and work as function, getter, dotted method and functional method.
- Open defects: a contract on the binding stops the first call (R-1806); a declared result type above the helper's, or none, is refused (R-1807); an object of a program that extends `JavaBufferedReader` or `JavaBufferedWriter` loads, and its inherited native stops at the call (R-928).

**Consequence:** Under walk, a load without a refusal does not vouch for a binding in a generic type's dotted method or in a local function: make an instance, or run the block. An edit of a helper in the own-operation list changes only the compiled path; walk's operation has to be changed too. Write a result type on each binding, no contract, and no result type above the helper's.

**Evidence:** Eleven named tests in `tests/`; the local-function case is read in the code.

**Could not resolve:**
- "a declared result wider than the helper's": two readings. In F-666 the same defect (R-1807) is "above the row's type, as `Number` over an `int`", a supertype. The skill calls `ZZ64` a "wider type" than `ZZ32`, and by F-666 a declared `ZZ64` over an `int` is refused by rule on both paths, which is no defect. I read it as a supertype, from the row number. Unclear wording.
- "beside its glue classes": can mean "as well as" (my reading) or a place in the tree. Slight.
- "a declaration without a result type, is refused" is an open defect of walk's; what the compiled path does with one stands in neither F-299 nor F-666. A gap in content, small.

## F-308: transfer helpers for seven types

**Established:** On the compiled path the wrapper of a Java method knows only `ZZ32` for `int` and `ZZ64` for `long`. So for `NN32`, `NN64`, `Char`, `ZZ8`, `ZZ16`, `NN8` and `NN16` the code generator puts a type-specific transfer around the call, one for the value going in and one for the value coming out. The type's row in the table of F-666 names both.

**Conditions:** Compiled path only; walk boxes the result by the declared type's name. A transfer returns its argument unchanged, except the one that makes a `Char`, which raises `IntegerOverflow` for a code point out of range. The checker compares types, not the reading of the bits, so a signed helper at an unsigned type is accepted on both paths and answers wrongly (`intLT` at `NN32`: 2^31 < 1 is `true`).

**Consequence:** Nothing in the compiler reports a wrong-signed helper. Whoever binds a helper at one of these types picks the one that reads the bits as the type does, and tests at values where the readings differ. One more type over `int` or `long` needs two transfers.

**Evidence:** Tests of the transfers and of the bindings of each type; the wrong answer was seen in a run on each path before F-298's node; that the rule still takes such a helper is tested in `NativeTypesJUTest`.

**Could not resolve:** nothing.

## F-322: `String` and `FlatString` at a helper's parameter

**Established:** With the one library, on both paths, a helper that takes a Java `String` can be bound at a parameter declared `FlatString`, not at one declared `String`, because a `String` in Fortress may be a joined string that holds no Java `String`. As a result type both work.

**Conditions:** The one library only (so always for walk). `self` in a method of the trait `String` counts as such a parameter. The entry says nothing of the prelude.

**Consequence:** To bind a native over any string, write two overloads: one over `FlatString` that names the helper, one over `String` that flattens the argument and goes on to the first. `match` in `Library/FortressLibrary.fss` is the model.

**Evidence:** Two refusal tests (compiled, walk), one result test, one JUnit test; the refusal of `self` is read in the code.

**Could not resolve:** nothing. That the second overload then calls the first is not written, but follows.

## F-670: the run time names no class of the compiler

**Established:** All that a running compiled program needs lies in `runtimeSystem/`, `compiler/runtimeValues/`, `nativeHelpers/`, `useful/` and `numerics/`. Outside these folders, that code refers to one class of the tree, `repository/ProjectProperties`, for the choice of the library.

**Conditions:** The test reads names in class files, also those inside strings; it does not see a name that is built at run time.

**Consequence:** Do not refer from the class loader or a run-time class to the compiler, the checker or the syntax tree, not even for a constant. A table that both sides need goes into one of the five folders and refers to nothing of the compiler. One slip can load about a thousand classes at the start of a program.

**Evidence:** `RunTimeAloneJUTest`; the thousand classes were counted once, on commit `edd573470` of `main`, for a program that prints one word against the one library (none against the prelude).

**Could not resolve:** nothing.

## F-671: `Stamping.stamp` makes the class of an instance

**Established:** The class of an instance of a generic declaration is made by one function that works on class files alone: template, static parameters, static arguments, and the files of the classes that the template names, which the class loader supplies. It loads no class and needs no class loader.

**Conditions:** It covers only classes that come from a template. The loader itself writes the classes of arrows, tuples and unions, closures of plain functions, and the descriptors of tuples and arrows, each kind in a method of its own. The stack-map frames of the result can depend on what the same JVM wrote earlier, so equal inputs need not give equal bytes.

**Consequence:** Put a new bytecode pass over instances into `Stamping.stamp`, between the `ClassReader` and the `ManglingClassWriter`, and test it there without running a program. If the pass must reach arrows, tuples, unions or plain functions' closures too, change those methods as well. Do not compare the bytes of two stampings without regard to the order in the JVM.

**Evidence:** `StampingJUTest`; the loader's own classes are read in the code.

**Could not resolve:**
- "the descriptors of tuples and arrows": a JVM method descriptor (as "method, descriptor" in F-298) or a run-time object that describes a type (the skill has "a size as a descriptor from `RTTIsize.of`"). Beside "writes the classes of", I take the second. Unclear wording.
- "the closures of plain functions": plain as not generic, or as top-level functions and not function expressions. I take "not generic", since a generic one would have a template. Slight.
- "unions": a concept that I lack. The skill names union types once, in passing, and does not say when a class for one is made. It does not block the entry.

## F-674: `try`, `label` and `atomic` start on an empty operand stack

**Established:** The JVM empties the operand stack when it enters an exception handler, so values pushed earlier (as the first argument of a call whose second is a `try`) would be lost. The code generator keeps a list of the waiting values, moves them into locals before such a block, and puts them back under the block's value.

**Conditions:** It works only for values that the generating code registered, through `CodeGen.above` or `evalBeside` with `STAYS`. If nothing waits, it writes nothing. Each value is stored as one reference, so neither a waiting value nor the block's own value beside one can be unboxed today.

**Consequence:** Whoever writes generator code that leaves a value on the stack while another expression is compiled must register it, or a `try` in that expression fails the verification or stops the compile with "Error trying to close method scope". Work on unboxing has to change `CodeGen.keep` and `onEmptyStack`.

**Evidence:** Two compiled tests and `ArmInLineJUTest`; the one-reference limit is read in the code.

**Could not resolve:** nothing that blocks. `STAYS` is not explained; I take it as the argument that tells `evalBeside` to leave the values on the stack and register them.

## F-675: `Slots` says in which JVM local a parameter lies

**Established:** A `long` or `double` takes two JVM locals, so a parameter's position is not its local's number after one of them. `runtimeSystem/Slots.java` computes the locals from a signature or from a declaration's `Entry`, and writes the load instructions. The code generator and the loader's `forwardingMethod` use it; `createCompilerLocal` counts the generator's own `long` and `double` locals as two.

**Conditions:** Today every Fortress parameter is one reference; the one `long` stands first in the signature of a generic method's finder. Listed places in `OverloadSet`, `InstantiatingClassloader`, `Instantiater` and `FortressMethodAdapter` still count by hand, which is right only as long as each parameter is one reference.

**Consequence:** New code asks `Slots` and does not count. Before a parameter is unboxed to `long` or `double`, all the listed places must be moved to `Slots`.

**Evidence:** `SlotsJUTest`; the list of places is read in the code.

**Could not resolve:**
- "a generic method's finder": a concept that I lack; neither the entry nor the skill says what it is. I guess a method that looks up the instance of a generic method at a call. The entry needs only that its signature starts with a `long`, so it does not block.
- "the `Entry` of a declaration (F-667)": what an `Entry` is stands behind the pointer; I take it as the description of a declaration's JVM method. The skill uses "entry" for a file of the caches. Slight.
- "`Instantiater.callAtTuple`, which writes a method at a tuple's elements": two readings: it writes a method whose parameters are the tuple's elements, or (from the name) a call that passes them. Unclear wording. It does not change what a worker does.

## Across the entries

- Skill against entries: the skill's `compiler.md` and `interpreter.md` ("Natives") still describe another state: the rewrite at the parse by `compiler/BuiltinPrimitiveRewriter.java`, `disambiguate` and `grammar` refusing a misspelt helper, local functions and grammar-importing components not reached, walk taking `String` as `self`. `compiler.md` also still lists the `VerifyError` of a `try`, `label` or `atomic` block as a later argument (R-322), against F-674. A worker who has both reads a contradiction, and nothing in the entries says which is newer. This is no fault of the entries' wording.
- The word "gap" is used for a ledger row in F-666 and F-298, and "open defects" in F-299 for the same kind of thing, R-1807 being named both ways.
