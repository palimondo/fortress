# Cold read of `natives/clean.txt`

Read with `CLAUDE.md`, `fortress-repo/SKILL.md` and its `references/` (not `revival-changes.md`, not `sources.md`). Nothing else was opened. All ten entries are facts.

Each item of "Could not resolve" is marked:

- **wording**: I can read the phrase two ways, or not at all, and the fault is in the sentence;
- **concept**: a term that I lack and that the skill does not give;
- **skill**: the entry is clear, but the skill that every worker holds says otherwise, and the entry does not say so.

## F-666: one rule and one table pick the Java helper of a `builtinPrimitive` binding

**Established:** A Fortress declaration whose body is `builtinPrimitive("...")` is bound to a public static Java method (a helper). Which overload of that method is bound is decided by one function, `NativeTypes.choose`, for walk and for the compiled path. It reads one table, `compiler/NativeTypes.java`, with a list of rows for the prelude and one for the one library. A row pairs a Java type with a Fortress type (name and api), says in which positions the pair holds (`import java`, a binding's parameter, a binding's result), and says how the compiled run time unwraps and wraps the value. A helper fits if every declared argument type and the declared result have such a row with the helper's Java types. The checker, walk's loader, `import java`, the wrapper-class writer, the code generator and `FactsPublisher` all read this table.

**Conditions:**

- Types match by name and api, whatever the static arguments, so a program's own type called `FlatString` matches no row.
- No coercion: a `ZZ32` parameter does not fit a helper's `long`.
- The rule sees types, not meaning: one `int` helper fits both `ZZ32` and `NN32`, so a signed helper can be bound at an unsigned type.
- The paths still differ in two places. The compiled path accepts a helper with a Java `Object` (or `Any`'s interface), and walk does so only where it has an operation of its own for that helper. The compiled path accepts a declared result that is a supertype of the row's type, and walk refuses it (R-1807).
- Four things are refused by both paths in the same words: a string in the `nativeHelpers` package that names no public static method, a declared type with no Java type (varargs among them), no fitting overload, and several fitting overloads with no best one.

**Consequence:** To let a helper take a new type, add a row to the table: every reader then follows. If the compiled path does not represent the type yet, also change the places that F-519 lists, and for walk add the Java type to `carried`, `unbox` and `box` in `StaticNativeApp`. A binding that is accepted is not thereby right: test signed against unsigned oneself.

**Evidence:** The code as read, `NativeTypesJUTest`, and the named tests of three suites. No test holds the refusal of several overloads. Two reports for detail.

**Could not resolve:**

- "the one that takes the least is bound" and "none takes the least" (**wording**). The least what? Fewest parameters, the narrowest Java types, or the most specific declared types. I guess the overload whose parameter types are all at or below those of the others, as Java's most specific method. This is the core of the rule, and nothing else in the entry fixes it.
- "As a result it fits `Any`, or a type parameter, to which the compiled code casts the value" (**wording**). I first read "As a result" as "therefore". Only the cast shows that it means "in the result position, a Java `Object` fits a declared `Any` or type parameter". The opposite reading makes sense up to that point, so it misleads.
- "no check sets the helper against that type" (**wording**, small). I take it as: nothing checks that the helper really answers a value of the declared type parameter. "That type" could also be `Any`, where there would be nothing to check.
- "by one rule" in the title against the two differences (**wording**, small). `Number` over an `int` is taken by one path and refused by the other, and the entry does not say whether `choose` itself has a setting for this or whether a caller decides. A worker who is to repair R-1807 does not learn where the difference lies.
- "the Java interface of `Any`" (**concept**, small). I take it as the Java interface that the compiled path generates for the trait `Any`.
- "the one place that says how it crosses", followed at once by other places that also need the type (**wording**, small). It resolves on a second reading: the row is the one place for the pairing, F-519 and walk's three functions are for the representation.
- **skill**: `compiler.md`, "Natives", says that several methods of the helper's name and number of parameters lead to 'Could not check call to function builtinPrimitive_...' for the seven transfer types, that the types are read by `NamingCzar.fortressTypeForForeignJavaType`, and that a varargs declaration gives 'Variable builtinPrimitive is not defined.' `interpreter.md`, "Natives", says that walk does not refuse a parameter of a program's own type named `FlatString` (R-877). The entry says otherwise on each point. I took the entry as the newer state, but nothing in it says so.

## F-298: a `builtinPrimitive` body is a `NativeOperation` node

**Established:** The first desugaring, before names are bound, turns a body `builtinPrimitive("...")` whose string lies in the package `com.sun.fortress.nativeHelpers` into a syntax-tree node, `NativeOperation`, on both paths. It does so for every kind of declaration, local functions and object expressions' methods too, and in components that import a DSL grammar. The node holds the string and the parameters as arguments, `self` first in a method. In a compile the checker picks the helper by F-666's rule and writes it into the node as a `NativeHelper`, from which the code generator writes the call. Walk picks the helper itself when it loads the declaration.

**Conditions:**

- `typecheck`, `desugar` and `compile` refuse a misspelt helper. `parse`, `api`, `disambiguate` and `grammar` do not.
- A string outside the package, as walk's glue classes, stays an ordinary call of a function `builtinPrimitive`. The prelude has no such function, so the compile stops. The one library has one, with a body that fails, so the compile, the count stage and the distance stage accept it, and the program stops when it runs the call.
- An object expression does not compile at all, so there the node serves walk alone.
- A public method in the helper's class with a Java type that has no row stops the compile after the checker (R-368).

**Consequence:** Look for a binding as a node, not as a call. A clean compile against the one library is no proof that a component has no glue-class binding. Check a helper's spelling with `typecheck` or `compile`, not with `parse`.

**Evidence:** The named tests. The stop at the call against the one library was seen in a run before the node existed, and for today's tree it is read in the code. Reports for the commands and details.

**Could not resolve:**

- "(R-?1)" (**wording**). This is no ledger number. It looks like a placeholder for a row that is not numbered yet. As it stands I cannot look the defect up.
- "A helper beside a public method of a type that no row holds" (**wording**). I read: the helper's class has another public method, whose signature uses a Java type without a row. It can also be read as "a public method that belongs to a type". The word "class" is missing. `compiler.md` also says that package-private and protected methods are wrapped, so "public" may be too narrow.
- "It builds P-58" (**wording**, small, also in F-299). "It" has no clear noun: the fact, the node, or the change behind it. I read "this carries out the curator's decision P-58". Whether the decision is then done, when glue classes are still bound, is not said.
- "A body whose string names a helper ... is a node" against "refuse a misspelt helper" (**wording**, small). A misspelt string names no helper, yet it must become a node to be refused. The limit on the package further down shows that the package decides, and not whether the helper exists.
- **skill**: `compiler.md`, "Natives", says that the compiled path alone rewrites the body, at the parse, in `BuiltinPrimitiveRewriter.java`, that local functions and object expressions are not reached (R-865), that a component with a DSL grammar is not reached, and that `disambiguate` and `grammar` refuse a misspelt helper. The entry contradicts all four. A worker who holds both cannot tell from the entry that the skill's text is out of date.

## F-299: walk loads the helper by the same rule

**Established:** Besides its glue classes, walk can bind a `builtinPrimitive` body to a Java helper. Since walk has no static types, its loader `StaticNativeApp` asks F-666's rule when it makes the closure of the declaration, from the types written in the header. It allows only Java types whose values walk makes itself: the primitives listed, `String`, `BigInteger` and the reader and writer classes, and not `Object`, the interface of `Any` or an array store. For some helpers walk runs an operation of its own and never calls the helper: those listed in `OWN_OPERATIONS`, and all of `arrayOps`. These bindings are checked by the rule all the same.

**Conditions:**

- `self` has the type that declares the method, not the type of the value.
- A refused binding stops the program at load. In a dotted method of a generic trait or object it stops only when the program makes an instance (R-864).
- An exception that a helper raises under a compiled library's class name is raised as the one library's exception of that simple name.
- Open defects: a binding with a contract stops at its first call (R-1806). A declared result wider than the helper's, or none, is refused (R-1807). A program's object that extends the library's `JavaBufferedReader` or `JavaBufferedWriter` loads, and its inherited native stops at the call (R-928).

**Consequence:** A binding that the compiled path accepts can still be refused by walk, so try it on both. Declare the result type at exactly the helper's. Put no contract on a binding. A binding in a generic type needs a program that makes an instance to be tested. A change of a helper in `OWN_OPERATIONS` or in `arrayOps` changes nothing under walk.

**Evidence:** The listed tests in `tests/`, and three reports.

**Could not resolve:**

- "at every row of the table" (**wording**). Two tables are near: `OWN_OPERATIONS`, named in the sentence before, and the table of types of F-666. I decided for F-666's: for these helpers all Java types are allowed, `Object` and the array store too, and not only `carried`. The other reading, "for each helper that `OWN_OPERATIONS` lists", is as natural.
- "Each of them can be the body of a function, a dotted method, a getter or a functional method" (**wording**, small). Is this list complete? F-298 also names operators, coercions, local functions and methods of object expressions. I cannot tell whether an own operation fails in those, or whether they were left out.
- "a declared result wider than the helper's, or none" (**wording**, small). "None" can be a declaration without a result type, or the result `()`. I read the first.
- "the task trace" (**concept**, small). The skill has no such term. F-335 may explain it.
- "the defect" in R-1807 (**wording**, small): F-666 gives the same thing as a difference between the paths. That walk is the one in the wrong shows only here, under "Open defects".
- **skill**: `interpreter.md`, "Natives", gives another picture of the same check: a table with `String` allowed as `self` and `JavaString` as a parameter, and "exactly the Java types of the table above" as the rule. See also F-322.

## F-308: transfer helpers for the seven types carried in `int` and `long`

**Established:** On the compiled path the wrapper classes know a Java `int` only as `ZZ32` and a `long` only as `ZZ64`. Where a binding declares `NN32`, `NN64`, `Char`, `ZZ8`, `ZZ16`, `NN8` or `NN16`, the code generator (`CodeGen.forNativeOperation`) puts a call of a small transfer method around the wrapper, one per type for going in and one for coming out, named in the type's row of `NativeTypes.java`. Walk needs none, as it boxes a result by the declared type's name.

**Conditions:** The compiled path only. A transfer returns its argument unchanged, except the one that makes a `Char`, which raises `IntegerOverflow` for a code point out of range. Neither the checker nor the transfer can see that a helper reads the bits as signed where the type is unsigned. `simpleIntArith.intLT` over `NN32` compiles and says that 2^31 < 1, on both paths.

**Consequence:** Choose the helper that reads the bits as the declared type does, and test it at values where the two readings differ. A new type of this kind needs its two transfers in its row.

**Evidence:** `NativeHelperTransferCompiled`, `NativeHelperOverloadedNN32Compiled`, a JUnit test that the transfers exist, one test for the bindings of each type, and a run on each path for the signed helper.

**Could not resolve:**

- "for the four small types `tests/SmallIntegerTypes`" (**wording**, small). `tests/` is the interpreter's suite, and walk uses no transfers, so it seems to show nothing here. It holds only if the gate's step 7 also runs this program on the compiled path (`gate.md`), which the entry does not say.
- Otherwise clear. It agrees with `compiler.md` except for overloaded helpers: the skill says that no transfer is added for them, and `NativeHelperOverloadedNN32Compiled` shows one (**skill**).

## F-322: `String` is refused and `FlatString` is taken for a Java `String` parameter

**Established:** Against the one library, both paths refuse a binding that has a parameter (or `self`) declared `String` where the helper takes a Java `String`, and accept one declared `FlatString`. A `String` can be a joined string that holds no Java `String`. As a result type both are allowed.

**Conditions:** Against the one library, which walk always uses. It says nothing about the prelude. The case of `self` is read in the code and not tested.

**Consequence:** To bind a helper for any string, write two overloads: one over `FlatString` that names the helper, and one over `String` that flattens its argument and calls the first. `match` in `Library/FortressLibrary.fss` is the model.

**Evidence:** The three named tests, a JUnit test, and a report.

**Could not resolve:**

- The entry itself is clear.
- **skill**: `interpreter.md`, "Natives", says that walk carries a `String` "as `self` or as the result", with a trap at `self`: a joined string arrives as the wrong text (R-846). The entry says that such a binding is now refused. The two cannot both hold, and the entry does not name R-846.

## F-670: the run time names no class of the compiler

**Established:** The code that a compiled program needs while it runs lies in `runtimeSystem/`, `compiler/runtimeValues/`, `nativeHelpers/`, `useful/` and `numerics/`. It refers to no other class of this tree, except `repository/ProjectProperties`, which tells it which library was chosen.

**Conditions:** The test reads the names in the class files, those in string constants too. It cannot see a class name that is put together at run time.

**Consequence:** Never let a class of these folders use a compiler, checker or syntax-tree class, not even for a constant. A table that the compiler and the run time both need goes into one of these folders and itself names nothing of the compiler. The reason is start-up cost: a few string constants from `NamingCzar` once loaded about a thousand syntax-tree classes in a one-word program.

**Evidence:** `RunTimeAloneJUTest`. The count was made once, with the JVM's list of loaded classes, at `edd573470`, against the one library. Against the prelude it was none.

**Could not resolve:** Nothing that blocks. "A single such use is dear" means "costly", which the next sentence shows.

## F-671: `Stamping.stamp` makes the class of an instance

**Established:** The class of an instantiation of a generic declaration is made by one function, `Stamping.stamp`. It gets the template's class file, the static parameters, the static arguments, and access to the class files that the template names. It loads no class and needs no class loader. The class loader supplies the files.

**Conditions:** It covers only classes that come from a template. The loader writes the classes of arrows, tuples and unions, the closures of plain functions, and the descriptors of tuples and arrows itself, each kind by its own method. The stack-map frames of a stamped class can depend on which classes the same JVM wrote before, so the bytes of an instance are not always the same.

**Consequence:** Put a new pass over instances' bytecode into `Stamping.stamp`, and test it there without running a program. If the pass must also reach arrows, tuples, unions, plain closures or descriptors, change the loader's methods too. Be careful with a byte comparison of instances made in different orders.

**Evidence:** `StampingJUTest`. The list of what the loader writes itself is read in the code. One report.

**Could not resolve:**

- "between the reader and the writer" (**wording**, small). I take these as ASM's class reader and class writer. The entry names neither.
- "goes into `Stamping.stamp`" (**wording**, small). It can describe passes that are there or tell a worker where to put a new one. I read the second.
- "the descriptors of tuples and arrows" (**concept**, small). The skill uses "descriptor" both for a JVM method's descriptor and for the run-time object of a size. Here I take run-time type descriptors.
- "classes of ... unions" (**concept**, small). I know no class for a union type, and the skill mentions unions only as types in the checker.

## F-674: `try`, `label` and `atomic` begin with an empty operand stack

**Established:** In compiled code, before a `try`, a `label` or an `atomic` block, the code generator moves the values that wait on the JVM's operand stack into locals, and puts them back under the block's value after it. The JVM empties the stack when it enters an exception handler, so waiting values, such as earlier arguments, would otherwise be lost. `CodeGenMethodVisitor.waiting` is the list of waiting values, and `CodeGen.onEmptyStack` does the move.

**Conditions:** It knows only values that the code generator registered, by `CodeGen.above`, or by handing the expressions to `evalBeside` with `STAYS`. Each waiting value is stored as one reference, so an unboxed value cannot wait. The last is read in the code.

**Consequence:** Whoever writes code in the generator that leaves a value on the stack while another expression is compiled must register it. If not, a `try` in that expression gives a class that the JVM refuses, or the compile stops with "Error trying to close method scope". Work that puts unboxed values on the stack has to extend `CodeGen.keep` first.

**Evidence:** `AtomicBlockLaterArgument`, `TryOperandRungE`, `ArmInLineJUTest`, and a report.

**Could not resolve:**

- "`CodeGen.keep`" (**wording**, small). Its place is not said: I take it as the step of `onEmptyStack` that stores the values into locals.
- "`CodeGen.above`" and "`evalBeside` with `STAYS`" (**wording**, small). What to pass, and when to choose which of the two, is not said. The names lead to the code, so this does not block.
- **skill**: `compiler.md`, "What the compiled path cannot compile yet", still lists an `atomic`, `try` or `label` as a later argument or operand as failing with a `VerifyError` (R-322, R-526). The entry says that this works, and names neither row.

## F-675: `Slots.java` says in which local each parameter lies

**Established:** `runtimeSystem/Slots.java` works out the JVM local of each parameter of a compiled method, given that a `long` and a `double` take two. It is made from a method's signature (`ofStatic`, `ofInstance`) or from a declaration's `Entry` (`Entry.slots()`), and it also writes the load instructions. The code generator and the class loader's `forwardingMethod` use it. `createCompilerLocal` counts the generator's own locals in the same way.

**Conditions:** Today no Fortress parameter is unboxed. The only `long` that matters is the first one in the signature of a generic method's finder. Several methods in `OverloadSet` (`generateCall`, `generateLeafCall`, `armCallsVarargsDeclaration`) and in `InstantiatingClassloader` (`instantiateWrappedArrow`, `instantiateAbstractArrow`, `instantiateConcreteTuple`, `instantiateUnion`) still count by hand, and are right only while every parameter is one reference. This is read in the code.

**Consequence:** Never take a parameter's index as its local: ask `Slots`. Whoever unboxes a parameter must first change the listed methods to use `Slots`.

**Evidence:** `SlotsJUTest`, a report, and the code for the limits.

**Could not resolve:**

- "a generic method's finder" (**concept**). The skill has no such term. I guess the generated method that finds or makes the instance of a generic method at given static arguments. The sentence can be used without knowing it.
- "the `Entry` of a declaration (F-667)" (**concept**, small). The skill defines "entry" as a file in a cache. Here it must be a Java class that describes how a compiled method is called. F-667 is named for it, so it can be looked up.
