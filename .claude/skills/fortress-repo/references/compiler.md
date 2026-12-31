# The compiled checker, the code generator and the runtime

**count stage**
: Script that runs the compiled checker over the interpreter's library, on the `FortressLibrary` component and the apis that it imports, and prints the errors in a table ("The count stage"). Its total is the checker count.

**distance stage**
: Stage of the gate that runs the compiled checker over fourteen components of the interpreter's library, `FortressLibrary` among them, and their apis. `explorations/coordinator/tools/distance/run.sh <out-file> <scratch>` prints a table of all errors, also of those that a programmer is not shown ("The count stage"), in about 13 to 24 minutes. Its total is the distance. It is 0 as long as the checker accepts all fourteen.

**code-generator wall**
: Construct that the code generator cannot compile yet. It calls `sayWhat` there or throws another `CompilerError`.

**helper**
: Public static Java method of a class under `nativeHelpers/`, bound as the body of a Fortress declaration. Both paths run it ("Natives").

**size condition**
: Comparison of two sizes in a `where` clause, as `b <= 4` in `object Word[\nat b\](bits: ZZ32) where { b <= 4 }`. A size equation is one written with `=`.

**abbreviated type**
: Short form of a type, such as `RR64[3]` for an array type.

This part has long lists of limits, traps and gaps, most with their message or their ledger row. You need not learn them. When a compile, a load or a run stops and you don't understand why, search this file for words of the message before you look into the compiler. A limit that names a library, the prelude or the one library, holds only for a run against that one. The others hold on both.

The code of this area is in these directories:

- `scala_src/typechecker/`: the type checker, in Scala.
- `compiler/`: the disambiguator, the desugarers, overloading, `codegen/`, `NamingCzar` and `OverloadSet`.
- `runtimeSystem/`: `InstantiatingClassloader`, tasks and transactions.

The phases' names in the code are parse, PREDISAMBIGUATEDESUGAR, DISAMBIGUATE, GRAMMAR, PRETYPECHECKDESUGAR, INTEGERLITERALFOLDING, TYPECHECK, DESUGAR, OVERLOADREWRITE and CODEGEN.

## Running

    cd ProjectFortress
    ../bin/fortress compile <path>/P.fss    # `link` if the caches are empty, or you edited a component that P imports
    ../bin/fortress run P [args]

A small program compiles in about 5 s and runs in about 1 s.

- A crash of the checker prints one line and hides the Java stack. To see the stack, put `-debug stacktrace` before the file: `../bin/fortress compile -debug stacktrace <path>/P.fss`.
- Run P only after a compile that exits 0, since a failed one leaves an older P in place (`build-and-caches.md`, "Before you believe a result"). If there is no older P, the run prints "Could not load P".
- microGPT on this path: `mg-compiled.sh` (`interpreter.md`, "The model program").
- Extracting a jar of `bytecode_cache/` with plain `unzip` fails: its class names are too long for file names. List the jar's entries with `unzip -Z1 <jar>`, and read one class with `javap -cp <jar> '<class>'`.
- Each class's `SourceFile` attribute holds the base name of its source file, with no folder. A class holds no tree's path, and you can compare the classes of two trees' jars byte by byte.
- To compare the jars of two folders, run `python3 -I explorations/coordinator/tools/byte-oracle/jarcmp.py DIR_A DIR_B`. It compares each jar, and each loose class file, with the one at the same path in the other folder, entry by entry. In a caches folder, it compares, by component, the jars that the links of `bytecode_cache/` lead to. It prints `same` or `DIFFER` for each jar, the differing classes under it, and a `TOTAL` line. It exits 1 if a jar differs or is in one folder only.

## The `fortress` commands

`Shell.java` dispatches `bin/fortress <command>`.

- To see what an early phase makes of a program, stop after that phase: `parse` (a syntax check), `disambiguate`, `grammar`, `desugar` or `typecheck`.
- `unparse` prints the syntax tree back as Fortress source. Use it to see what a desugaring made.
- `link` compiles what a program needs, the library too, and then the program (`build-and-caches.md`, "The library order"). It is also the `link` step of a compiled `.test` file. `api` writes a component's api. `test` runs a program's `test` declarations under walk.
- The command chooses the library. Walk and `test` call `Shell.useInterpreterLibraries()`. Every other command calls `useCompilerLibraries()`. Each call points `WellKnownNames` and `Types` to its library's names, and sets the desugaring switches. With `FORTRESS_LIBRARY=one`, `useCompilerLibraries()` points them to the one library (`Shell.java:377-388`).

## Before an edit

`records.md`, "The places of a feature", shows where a feature of the language runs, from its section of the specification to the code generator, and what comes before and after each phase.

A `.test` file can pin a whole diagnostic with `compile_err_equals`, its `file:line:column` included. `grep -l 'TEXT' ProjectFortress/*tests/*.test`, with words of the diagnostic as TEXT, lists the files that pin it. A line that you add to or remove from a compiler test program moves the pinned spans below it.

**An answer that is kept is given only to the same question.** The checker keeps some of its answers and gives them again. If the key of a kept answer lacks something that the answer reads, an argument or a state of the checker such as the context, the checker gets faster and accepts a wrong program, or chooses another declaration, and no message shows it. One key did not tell a folded quotient from a folded negative constant, and the program compiled and gave another value. So whenever an answer comes to read something more, look whether the key holds it. For the choice of a declaration for a call, that is `QuestionShape` in `scala_src/typechecker/KeptChoice.scala`, beside `DeclarationChoice.scala`, which makes the choice. A program that holds two calls that differ only in the new thing shows whether it does.

**From the type check on, whoever makes an expression of the syntax tree gives it its type,** since the code generator builds on it. A factory of `ExprFactory` that takes no type, as `makeBlock(span, exprs)`, leaves the type out. A compile that passes does not prove the node right, because `compiler/TreeCheck.java` lets some kinds through (its list `OPEN`). If you add a kind of node whose type must fit the types of its parts, write that rule as a method there, as `forIfOnly` is for `If`. Then a compile stops at a wrong node, before the wrong type becomes a wrong value (F-665).

A new step of the checker is a row in `STAGES` (`compiler/StaticChecker.java`). "The count stage" says what a row names. If the step compares declarations, as the overloading check does, its name goes into `COMPARING` too. Without that, its errors are shown also where they only follow from an earlier one (F-42).

A new `-D` switch of the compiler, the checker or walk goes into one of two lists in `repository/ProjectProperties.java`: `SWITCHES_OF_AN_ENTRY` if it can change what the caches keep, else `OTHER_SWITCHES`. A switch in neither stops the command that reads it (F-589).

## What each path has of its own

After the phases, each path has its own code for these:

- Values: walk's `interpreter/evaluator/values/` (`FInt`, `FFloat`), and the compiled `compiler/runtimeValues/` (`FZZ32`, `FRR64`), payload classes, which hold the JVM value, as `FRR64` holds a `double`. The classes of the number objects of both compiled libraries, the prelude and the one library, extend them, and under the one library so do those of `Boolean`, `Char` and `FlatString`.
- Dispatch: walk searches at run time, in `OverloadedFunction`. The compiled path calls a dispatch method that `OverloadSet` generates. That method chooses among the declarations that the calling component declares or imports: functions and functional methods, generic ones too (F-444).
- Inherited methods, on the compiled path. A compiled class extends the class of the first type in its `extends` clause. One plan, `compiler/codegen/ClassPlan.java`, says which methods the class holds, those of the later supertraits too, and what each runs. So a call through any supertrait runs the declaration that the type provides, also a generic one (F-455).
- The run: `fortress run` starts a second JVM (`bin/run`), which never enters `Shell.java`.

Walk also turns off some desugarings that the compiled path runs (`interpreter.md`, "Where a fix of walk belongs"). So a fix of one of those desugarers changes only the compiled path.

## The compiler's prelude, until the switch-over

The compiled path uses the compiler's own prelude: `LibraryBuiltin/CompilerBuiltin.fss`, `Library/CompilerLibrary.fss` and `Library/CompilerAlgebra.fss`. With `FORTRESS_LIBRARY=one`, it uses the one library in their place. `Library/CompilerSystem.fss` is the compiled path's `System`.

The checker accepts fourteen components of the one library (`library.md`, "Designing a change"). For `FortressLibrary`, the count stage shows this as a total of 0. It refuses other components, among them `Map`, `QuickSort` and `Set` (ledger R-1649, R-1660, R-1466), so a program that uses one of these does not yet run with `FORTRESS_LIBRARY=one`. The switch-over waits for walk's natives: each function that the interpreter's library binds with `builtinPrimitive` (`interpreter.md`, "Natives") must first have a binding that the compiled path runs.

The runtime's classes that name a library's types, as `FValue`, `FException` and `LibraryNames`, come in two sets under the same names: one built from `ProjectFortress/src` into `ProjectFortress/build`, for the prelude, and one built from `ProjectFortress/src-one` into `ProjectFortress/build-one`, for the one library. `ant compileAll` builds both. With the variable, the class path puts the second set first. Two classes of one name have different texts, since each names the types of its own library. So a change that both need is made in both, by hand. `LibraryNames` gives the JVM names of its library's classes, as the class of an exception that a helper raises by its simple name.

**Mend what will last, wherever it stands.** The switch-over deletes the three prelude files and keeps their tests. So a new declaration there, or a repair of what goes with them, is lost work. That is the whole reason to leave the prelude alone. What the one library takes over from it has to be right now, or one test means two things, by the library against which it runs. In detail:

- The three files get no new declaration, with two exceptions (P-37): the prelude's numeral types and coercions follow `revival-changes.md`, "Numbers", and its seven number types are each one `value object`, as in the interpreter's library. It has both already. What the list below names is known, and stays.
- A defect of their own text stays (P-38). But if the one library takes over the design of the piece, the defect is fixed in the prelude's text, so that a test of it means the same under either library.
- A wrong helper of `nativeHelpers/` that the one library binds is fixed in the helper's Java, even if the prelude binds it, and the prelude's text stays: its binding gives the fix. A compiled test that pins the old result changes with it.

Against the prelude, a compiled program meets these limits, which are the prelude's own:

- It declares no `QQ`.
- It declares no `Index`, so a program that names `Index` does not compile.
- It has no array types, only `ZZ32Vector` and `StringVector`. A matrix type at a declared return type, as `RR64[n,n]`, crashes the checker: 'Not in the trait table: CompilerLibrary.Array2' (ledger R-1087).
- Its `for` loops, comprehensions and reductions work over `ZZ32` ranges only. Its reductions give a `ZZ32` or a `String`. The calls written in the prelude do not fork, so a `SUM` runs one body at a time (ledger R-982).
- It declares no `=` over `Any` and none on tuples. Its `===` compares strings, `ZZ32`, `ZZ64`, `RR32` and `RR64` by `=` (ledger R-908).
- It declares no `=/=` at `RR32` and `RR64`, so the checker refuses `r =/= 0` for an `RR64` value `r` (ledger R-1059). Write `NOT (r = 0)`. `c = 0` and `c = d` for `RR32` values `c` and `d` compile, but overflow the stack when they run (ledger R-528).
- Its checked getters are only `asZZ` on each fixed-width type, `asZZ32` on `ZZ32` and `ZZ64`, `asNN32` on `NN32` and `asNN64` on `NN64`.
- It declares no `big`, and only the low-bits functions that change the type (ledger R-349).
- It declares no getter `asRR64`, but a method `asRR64()` on `ZZ32` and `NN32`.
- Its `RR64` converts only an `RR32` and a numeral, and its `RR32` only a numeral. So a `ZZ32` value where an `RR64` is expected is refused (ledger R-442). It declares no `isInfinite`.
- It declares integer powers only at `ZZ32`, `NN32` and `NN64`, with an exponent of the base's type. Its `RR64` power takes an `RR64` or `ZZ32` exponent. At a negative exponent, its `ZZ32` power gives 0 for a base other than 1, -1 and 0, and at the base 0 throws a Java exception that no `catch` sees (ledger R-441, R-523).
- It declares `/` only at `RR64`, so a compiled `7 / 2` is a static error. It declares `DIV` in each integer type.
- Its `nanoTime()` answers an `RR64`, so `DIV` does not apply to it.
- It declares `print`, `println` and `String`'s `||` at `Object`, not `Any` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:37`, `:55`, `:61`). So the checker refuses a generic that prints a value of a type parameter written without a bound, or concatenates it onto a `String`. The message names `Object`, as 'Object->() is not applicable to an argument of type T.' does for `println`. In such a generic, write `T extends Object`. The generic then takes no tuple, function or `()`.
- Its `||` takes the string first only, so `c || s` for a `Character` value `c` is refused (ledger R-965). Put a string first, as `("" || c) || s`.
- Its `String` gives `<`, `=`, `>`, `<=`, `>=` and `=/=` the placeholder body `false`. A string value is a `JavaString`, whose own declarations compare. A call at a type assumption runs the trait's body (below), so `("ab" asif String) < ("cd" asif String)` is `false` (ledger R-1089). Compare strings without an assumption.

## What the compiled path cannot compile yet

**A limit that is not the subject of your work is met in your program.** Write the program in the form that compiles, and don't bend the one library to a limit that goes with the prelude. If your test needs the construct all the same, it names the wall as an `XXX` test (`tests-writing.md`), so that somebody sees the day on which it falls. A second test, of the checker alone, keeps what already works: a `.test` file with the `typecheck` key and no `compile` asserts that the parser and the checker accept the construct, as `parser_tests/WideningCoercionModifier.test` does.

The code generator has no case for `spawn`, an object expression, and an array literal, such as `[1 2 3]`. It refuses these too:

- A varargs parameter, against the prelude: 'Can't compile VarArgs yet: the library in use, CompilerLibrary, declares no ImmutableArray, ...'. Against the one library, it compiles one. But there it refuses these two beside another declaration of the same name and number of parameters. The varargs parameter counts as one. Give the varargs declaration its own name.
  - A varargs method, if some arguments can fit both: 'Can't compile a varargs method beside another of its name with as many parameters yet, …' (ledger R-1086).
  - A generic varargs function: 'Can't compile a varargs declaration with static parameters yet …' (ledger R-1228).
- A function or method with a contract (`requires`, `ensures`, `invariant`). A trait's or object's contract never reaches it: the disambiguator, which both paths run, drops it, and walk does not check one either (ledger R-781).
- A function or method with a modifier other than `getter`, `setter`, `io`, `private`, `abstract`, `test` and `override`, such as a coercion's `widens` in `coerce(x: ZZ32) widens = e`: 'Don't know how to compile this kind of FnDecl.' (ledger R-1255).
- An `override`, if one of the two methods has a varargs parameter that the other lacks or has at another type: 'Can't compile an override of or by a varargs method yet, …' (ledger R-1725).
- A trait or object that extends a generic trait at the static argument `Bottom` or `Self`. At `Any` it compiles. An abbreviated array type there, as in `object O extends Holder[\RR64[3]\]`, compiles against the one library, and a tuple or an arrow type against the prelude.

**Local functions.** It compiles a local function as a closure, also one that calls itself or another local function of its block. It refuses these forms (ledger R-304, R-1203, R-1204):

- a local function with static parameters of its own: 'Can't compile a local function with static parameters of its own yet';
- two local functions of one name in a block: 'Can't compile overloaded local functions yet';
- a local function with the `atomic` modifier: 'Can't compile a local function with this modifier yet'.

**`where` clauses.** It compiles a declaration whose own header or `extends` entry has a `where` clause. It emits nothing for the clause, except that it writes a trait's or object's size conditions into the template, and the class loader checks them. A call of a function or method whose own clause introduces a `where`-clause variable, as `where [\nat n\]{U extends {X[\n\]}}` does, links, but dies at run time with `NoClassDefFoundError` (ledger R-867). `compiler_tests/XXXWhereVariableCallCompiled.test` records it: copy its form for such a call.

**Type assumptions.** At an assumption of a trait, a call runs the trait's body, also where the object overrides it.

A type assumption `e asif T` has the value of `e`, but the call around it chooses its declaration as if `e` were a `T`, a supertype of `e`'s type (`Specification/basic/expressions/type-annotation.tex`). The chosen declaration is the one that the checker chooses at the assumed types. A dotted call's receiver is not one of its arguments. The code generator compiles an assumption in these places, and elsewhere as the value of `e`:

- at a dotted call's receiver, `(r asif T).m(a)`, where every argument is an assumption or `T` has one method `m`;
- at a call of a functional method whose every argument is an assumption;
- at a call of an overloaded function or operator that the call's own component declares. Where only some arguments are assumptions, the call runs the chosen declaration or a more specific one that takes the assumed types. It chooses by the other arguments' run-time types, as walk does.

It stops with 'Can't compile a dispatched call whose arguments are not all type assumptions' in these forms (ledger R-818):

- a call of a functional method with an assumption at some of its arguments but not all;
- `(r asif T).m(a)`, where `T` overloads `m` and an argument is not an assumption;
- `r.m(a asif U)`, where `r` is not an assumption and `r`'s trait overloads `m`. Where `r`'s type is a type parameter, its bound counts as that trait;
- a call of an overloaded function with an assumption at some arguments but not all, where the call can run a functional method of the same name, but not every declaration more specific than the chosen one. An example is `pick(n, b asif Named)` beside an object's `pick(self, y: Named)`.

It also refuses these forms:

- a call of an overloaded function with an assumption at some arguments but not all, where a declaration more specific than the chosen one is generic: 'Can't compile a type assumption at some arguments but not all of a call that a generic declaration can take yet';
- a call of an overloaded function of another component with an assumption at an argument: 'Can't compile a type assumption at a call of an overloaded function of another component yet';
- a generic method on an assumed receiver: 'Can't compile a type assumption at the receiver of a generic method yet';
- a call of an overloaded function whose chosen declaration is generic, with an assumption at an argument: 'Can't compile a type assumption at a call of an overloaded generic function yet';
- `(q asif Tagged[\(ZZ32, ZZ32)\]).stamp((1, 2))`, where `Tagged[\T\]` declares `stamp(x: T)`. The trait's static argument is a tuple type, and a parameter of the method has the type `T`: 'Can't find the body that ...' (ledger R-1801).

## Traps of the compiled path

- If a declaration's only parameter is a tuple, the method's descriptor in a `VerifyError` lists the tuple's elements as its parameters ("What the code generator does", the roles).
- Arguments and operands can run at once, also where one of them has an effect that the other reads. They fork, which is to run as such tasks, where two or more of them are calls, written `f(x)`, of the component's own functions that do work: whose body holds a `while` or `for` loop, a reduction, a comprehension, a recursion, or a call of another such function. A dotted method call and a call of another component's function do not count.
- A parallel `for` over a short range runs its bodies one after another: `tests-writing.md`, "What runs in parallel", says from which length on they run at once.
- 'A defect of the compiler, found in the tree that the type check left' (or 'that the desugaring left'): the phase that the message names, or one before it, wrote a wrong node of the syntax tree. The repair belongs there, and not in the program or the code generator (F-665).
- The checker refuses as unreachable a `typecase` clause at a type that the selector's static type excludes. A number type is an object, so it excludes every trait that it does not extend, as a program's trait `Shape` for `x: ZZ32` (ledger R-1081). Walk accepts such a clause. Which of them is right is the row's open question: write no such clause.
- On the compiled path, two `value` objects with a `var` field, built alike, are not strictly equivalent: `V(1) === V(1)` is `false` (ledger R-112).
- A reference to a generic function with one declaration, as `count[\F extends Object\](b: Box[\F\]): ZZ32`, takes its instance from the arrow type that receives it. Where the receiving type is not an arrow type, as in `p(count)` for `p(x: Any)`, the program compiles and runs. But the specification makes such a reference a static error, and the checker is to refuse it one day (ledger R-1012). So write the static argument there, as `p(count[\ZZ32\])`. The checker refuses a reference to a name with several declarations of which one is generic, unless one without static parameters fits the receiving arrow type (ledger R-1009). Pass a function of one declaration that calls the name.
- Where the initialiser of a top-level variable `b` assigns to a top-level `var a`, a compiled read of `a` before the first read of `b` gives the old value (ledger R-1011). Read `b` before you read `a`.
- In a `typecase` tuple pattern, the checker and walk's load accept a bare name that names no type, beside an element written as `name: Type`, as `y` in `(x: ZZ32, y)` (`revival-changes.md`, "Numbers"; ledger R-1418). The code generator then stops on either library: 'typcase match failure!'. Walk stops when it evaluates the pattern: 'typecase match failure!' (ledger R-964). Both stop in the same way on a tuple of names nested beside a type, as `((a, b), ZZ32)`. Give each element a binder and a type.
- In a `typecase` over a value `x` of a type parameter `X`, as `X extends Shape`, a clause `x': Marked =>` gives its binder `x'` the intersection of `Marked` and `X`. The checker refuses a call on `x'` of a method of `X`'s bound, as `x'.name()` for a method `name` of `Shape` (ledger R-1072). Call it on the selector, as `x.name()`.
- In a trait with a `comprises` clause, the checker refuses a getter of a listed type read on `self`: `self.d` in `trait Q comprises { R }`, `d` a field of `R`, gives '(Q & {R}) has no getter called d' (ledger R-1071). Bind `self` at the listed type first, as `r: R = self`, and read `r.d`.
- A function expression whose type is an intersection dies when its closure is made. Such a type comes from a call typed by the intersection of its candidates' return types, as `fn () => choose(m)`, where `choose` has declarations at two traits that `m`'s type extends, each with its own return type (`compiler_tests/XXXIntersectionClosureResult.fss`): 'Unable to read serialized data for Intersection??' (ledger R-559). Write none in a compiled program.
- A spread argument to a varargs parameter, as `f(1, ys...)`, passes none of the elements of `ys`: walk drops it, and so does the checker with `FORTRESS_LIBRARY=one` (ledger R-1085). Pass the elements as arguments.
- An api and the component that implements it must have the same name. If there is none, the link fails ("Could not find an implementation for API"), and the run dies with `NoClassDefFoundError`.
- The compiled dispatch, `OverloadSet`, ignores contravariance where an arrow type names a static parameter of its declaration (ledger R-851). So a call of `which[\T extends Shape\](f: T -> ZZ32, b: Box[\T\])` can pick another declaration than walk does. The property `fortress.disable.contravariance` is true by default. With it false, the code generator stops at such a declaration.

## The checker's gaps

- Overloads: in its test of whether two domains exclude each other, the checker reads three things in another way than elsewhere (P-157):
  - The meet of a static parameter's declared bounds stands in the parameter's place, where the parameter is a whole parameter type, an element of a tuple or a member of an intersection or union. Inside a static argument, as `T` in `Box[\T\]`, the parameter stays.
  - A `where`-clause constraint on a function's or method's own static parameter counts as its bound (`OverloadingChecker.boundedStaticParameters`).
  - In a method of a self-typed trait `T`, `self` has the intersection type of `T[\X\]` and `X`. When the checker applies the overloading rules elsewhere, it has the type `T[\X\]`. So the library's generic `+` and `-` between an array and a number are valid beside `AdditiveGroup`'s own.

  `interpreter.md`, "What walk checks", gives how both paths read exclusion over the whole tuple of parameter types (P-152).

  Both paths accept `tint[\T extends Red\](x: Box[\T\])` beside `tint[\U extends Blue\](x: Box[\U\])`, where `Red`, `Blue` and `Box` are objects. The pair is valid: `Bottom` is never a static argument (P-48), so `Box[\Bottom\]` lies in neither domain. The checker reads a static parameter whose bounds meet only at `Bottom` as having no instantiation (`compiler_tests/ExclusionExcludingBoundsBox.fss`).
- 'Ambiguous method invocation': the checker refuses a dotted call that several methods fit, where none is the most specific and none overrides the others. If one overrides the others, it chooses that one. Where the overridden method stands in a trait that the component imports, it refuses the call all the same (ledger R-1760).
- The Return Type Rule at a tuple of objects: the checker refuses `ident[\T\](x: T): T` beside `ident(x: (Circle, Circle)): (Circle, Circle)`, `Circle` an object, though the rule accepts the pair (ledger R-1048). So it does with each generic declaration beside one without static parameters whose domain is a tuple of object types. Walk loads and runs the pair.
- '... should be a subtype of the ...': the checker also applies the Return Type Rule where a type or an object expression redeclares an inherited getter or dotted method at the same parameter types. The redeclared return type must be a subtype of the inherited one. Walk does not check such a pair (ledger R-1305). In an object expression, test the rule with a `typecheck` test, as `compiler_tests/XXXObjectExpressionGetterReturnType.test` does.
- A method call through a type variable whose bound is another type variable: the checker refuses `x.n()` with `x: F` in `chained[\H extends Gen, F extends H\]`, where the trait `Gen` declares `n()`: 'No such method F.n.'. Walk runs the call (ledger R-1093). Write `F extends Gen` in place of `F extends H`.
- Inheritance: a trait can declare a generic self-typed trait's method again at the same parameter types. An object can inherit the method along two lines, one through the redeclaring trait. Walk and the compiled path then both run that trait's declaration (`compiler_tests/TraitMethodDiamondRedeclaredGenericCompiled.fss`). The checker refuses a cover of an inherited abstract method by several bodies where the abstract or a covering method has static parameters (ledger R-725).
- A `where` clause's constraint. The checker checks it in these places:
  - of a function or functional method, on its own static parameters: at the call (P-151);
  - of a method, at a dotted call: a candidate is not applicable where the receiver's static argument breaks the method's constraint;
  - of a trait or object: where its type is used, also at a constructor call. Only the checker checks its constraints of the form `T extends SomeTrait`. The compiled code does not.

  Where the clause has a constraint of the form `T extends SomeTrait`, its `where`-clause variables are static parameters of the function's arrow type. The call infers them. Without such a constraint, the checker refuses each call of a function whose parameter type names a `where`-clause variable (ledger R-1756). The checker does not yet check these, and no ledger row holds the first two:
  - at a dotted call, a constraint whose bound names the method's own static parameters or a `where`-clause variable;
  - at a type's use, a constraint whose bound names a `where`-clause variable;
  - at a call of a generic functional method, a static argument against a bound that names its type's static parameter (ledger R-1465). The checker accepts `pick[\String\](b, "s")` for `pick[\U extends T\](self, u: U)` of `object Bx[\T extends Object\]` and `b: Bx[\ZZ32\]`.
- Inference:
  - A type parameter that a call does not fix takes the intersection of its upper bounds, narrowed by the expected type (P-48).
  - `takesBox64(mk())` compiles for `mk[\T\](): BoxT[\T\]`: if the enclosing call fails as written, the checker types a call written as its argument again, against each declaration's parameter type (P-51).
  - '... fits the call's arguments at more than one instance, ...': an overloaded function can be passed at a parameter whose arrow type names a static parameter, as `app2[\T, U\](f: T -> U)`. For `hh(x: ZZ32): ZZ32` beside `hh(x: String): ZZ32`, `app2(hh)` fits at two instances. The checker refuses such a call, and this refusal is the rule (P-181). Walk does not check it. Write the static arguments, as `app2[\String, ZZ32\](hh)`, or give the call an expected type that fixes them.
  - A function expression's untyped parameter takes its type from an expected arrow type. A function expression applied directly to an argument, as `(fn x => x + 1)(3)`, gives its parameter the argument's type.
- A reduction without its static argument, whose bound names its parameter, such as `SUM`: the checker reports a type error in its body as the big operator's refusal, 'is not applicable to an argument of type ()' (ledger R-1015). Write the static argument to read the body's error.
- Imports: `import A.{...}`, with three dots typed as they stand here, is an on-demand import. It imports every name of `A`. The overloading check also reads `A`'s declarations of a name that the component imports by name from another api. The checker then refuses with 'There are multiple declarations of pick' (ledger R-813) in these cases:
  - `import A.{...}` beside `import B.{ pick }`, where both apis declare `pick(x: P)`. Leave the name out of the on-demand import, as `import A.{...} except { pick }`.
  - Two on-demand imports that bring declarations of one name at the same parameter types, as `import A.{...}` beside `import B.{...}`. Leave the name out of one of the two in the same way.
  - A component's own `opr`, function or `assert` with the name and the parameter types of a declaration of the library that every component imports without naming it. Give your own another name.

  `except` does not work for an infix operator, on either path. Where a component lists `-` in `except` and declares its own `-` at the api's parameter types, the code generator stops, and walk runs the component's own `-` (ledger R-814).
- Conditional extension: an `extends` entry with a `where` clause that binds no variable and states only constraints `T extends SomeTrait` (P-151). The type extends the parent only where the constraints hold, as `List[\E\]` extends `LexicographicOrder[\List[\E\],E\] where { E extends StandardTotalOrder[\E\] }`. The condition holds while the checker checks the `extends` entry itself and every member declared in the body. It does not hold for these:
  - an object's value parameters;
  - the other `extends` entries;
  - the static parameters;
  - the declaration's own `where`, `excludes` and `comprises` clauses.

  The checker lets a member that it checked under the condition be called where the condition fails (ledger R-773).
- A `comprises` clause that lists a type at a `where`-clause variable, as `NatParam comprises { N[\n\] } where [\ nat n \]` or `AnyList comprises List[\E\] where [\E\]`: at a call, the checker gives the variable a fresh size or type, equal only to itself.
  - Two values passed in one call get two. A fresh type is bounded by the binding and by the clause's constraints.
  - The variable is in scope in the trait, except in its `extends` and `excludes` clauses.
  - The checker gives no fresh type where it meets the trait as a supertype of another type.
  - `reflect` in `NatReflect.fsi` makes a `NatParam` from a `ZZ32` known only at run time. Passed where `N[\n\]` is expected, it binds `n` at the call.
  - Departures: a fresh type also under a function type's result (ledger R-751), none for an extender that the clause does not list (ledger R-752), and a crash at a call, from outside the trait, of a member whose type names the variable (ledger R-756).
- Sizes: the checker compares sizes by their written form (P-55). It checks a size against its kind, and the runtime carries each size as a descriptor. A static parameter is not known to differ from a numeral, so in `typecase N[\b0\] of N[\0\] => ...` the arm is reachable.

  The checker checks a size condition or equation at a type's use, a coercion, a call and a function used as a value. A constructor call counts as its type's use. At a call, it checks the condition whether the static arguments are inferred or written: it refuses `g[\1\]()` for `g[\nat n\](): ZZ32 where { n > 1 }`, 'is not applicable: its where clause requires 1 > 1.', and also `g[\1\]` passed as an argument.

  A condition stays open on sizes that are not numerals, such as the static parameters of the code around the call:

  | Where | An open condition |
  |---|---|
  | at a call or a coercion | passes only if the `where` clause of an enclosing declaration states the same condition. Inside the methods and coercions of a trait or object, its own `where` clause counts as such a clause |
  | at a type's use | is not checked by the checker, but by the class loader when it makes the class of the instance ("The runtime"), and by walk when it makes the instance |

  The overloading check reads no size condition. In a `where` clause, the ASCII `<=` and `>=` parse, and a size's exponent can be any size in parentheses, as `2^(k-1)`. The checker refuses a size power above the exponent 4096, except of 0, 1 or -1. Walk refuses a negative exponent.

## What the code generator does

- It emits no primitive `double` arithmetic.
- It runs a program's own `coerce` from a numeral once for each numeral in the source text, in the component class's static initializer. The runtime initializes the class of each component that the program uses, an imported one too, before `run()`, in one task (F-348). So a coercion's output comes before the program's first line, and the parallel parts of a coercion's body run one after another there. A coercion that raises there stops the program before `run()`, and no `try` in the program catches it. Where the place's type names a type parameter, the coercion runs instead inside `run()`, the first time that the place is evaluated at each instantiation. A test of a coercion that raises sets `run_exits_nonzero=true` (`tests-writing.md`).
- The class loader rewrites a template's bytes with ASM. Every class file is version 69, the class-file version of JDK 25 (`JVM_BYTECODE_VERSION` in `runtimeSystem/InstantiatingClassloader.java`). ASM computes its stack-map frames with `FortressClassWriter.getCommonSuperClass` in `runtimeSystem/ManglingClassWriter.java`. It answers two classes' common supertype from their class headers, and loads no class (F-521). P-200 is the decision on it. Read it before you change this: the obvious way, ASM's own, was in the tree and loaded a second copy of each library class that it asked about.
  At version 69, a frame that the verifier refuses is a `VerifyError` at load: the JVM does not fall back to its older verifier. To compute frames in a writer of the compiled path, use a `ManglingClassWriter` or its subclass `CodeGenClassWriter` (`compiler/codegen/`). A plain ASM `ClassWriter` with `COMPUTE_FRAMES` loads classes to answer a common supertype. Declare a field `static final` only if `<clinit>` alone writes it. From version 53, the JVM refuses a write from another method: "IllegalAccessError: Update to static final field". If the version is ever raised past 71, the loader also needs a newer ASM: its ASM 9.10.1 refuses version 72 (ledger R-1483).
- **A new kind of place gets a role, and not a flag.** Code that flattens a tuple into JVM values calls `Flatten` (`runtimeSystem/Flatten.java`). A declaration whose only parameter is a tuple takes the tuple's elements as its JVM parameters, and one whose only parameter has the type `()` takes none (F-378). Every other place holds a tuple as one boxed object. Each call that builds a JVM descriptor passes the role of the place that it builds, a value of `Flatten.Role`, such as `PARAMETERS`, `RESULT` or `FIELD`. A boolean parameter is quicker, but then two places decide about one value, and when they disagree the JVM refuses the class (F-561).
- **Say in what form you want the value of an expression that you compile.** Call `CodeGen.compile(e, wanted)`. `Wanted.at(t)` names the type of the variable, parameter, field or result that takes the value. `Wanted.NOTHING` drops the value, as a statement's. `Wanted.ANY` takes it as it comes. The method converts the value, and returns the form in which it left it on the JVM's stack. Add no cast or conversion after it (F-640).
- If you change how a class file spells the name or the descriptor of a member (`ManglingClassWriter`, `CodeGenClassWriter`), change `explorations/coordinator/tools/link-check/LinkCheck.java` too. Its method `stamped` holds that spelling a second time, and `link-check.sh` ("Testing an edit here") would go on judging by the old one.
- The `value` modifier adds the mark interface `ValueObjectMark` to the object's class. The compiled `SEQV` (`nativeHelpers/equality.java`) reads the mark. The modifier does not inline or unbox the fields.
- An array of `RR64` values is to be stored as an unboxed `double[]`. The code generator does not build it yet. The decisions on this storage and on how numbers are unboxed are P-84, P-85, P-190, P-191, P-192 and P-196. It looks like an open engineering question, but most of it is settled there. By P-193, no program can see how a value is stored, and a design that would let one is put to the curator before it lands.

## The runtime

- The class loader is `runtimeSystem/InstantiatingClassloader.java`. The revival has changed it for sizes, and to choose a call's opcode from the class file of the called method's class, without loading that class. It checks the size conditions of a type when it makes the class of an instance. It refuses, with a `java.lang.Error`, an instance whose size is outside its kind or whose type's size condition fails. It also refuses an instance at a size that cannot be computed, such as a power at a negative exponent. For a failed condition, the message says that the instance "does not meet the where clause of its type". A test of it sets `run_exits_nonzero=true`, as `compiler_tests/SizeLoaderConditionCompiled.test` does. Ledger R-408 and R-559 name failures while a class loads. Read them before you dig into a class that does not load.
- A runtime class, in `runtimeSystem/`, `compiler/runtimeValues/` or `nativeHelpers/`, names no class of the compiler, the checker or the syntax tree, not even for a constant. A few string constants once made a program that prints one word load about a thousand classes of the syntax tree. What both sides need stands in one of these folders. `RunTimeAloneJUTest` turns red if a class breaks this, and says which (F-670).
- The compiled code keeps each mutable variable in a cell (`compiler/runtimeValues/MutableFValue.java`), and an object's `var` field in a cell that the object holds. Before each read and write of the cell, the generated code calls `BaseTask.inATransaction()` (`runtimeSystem/`). Inside an `atomic` block, the access goes through the transaction. So the transaction tracks the variables that the block touches. A mutable local that no closure, local function or task names (`VarCodeGen.LocalMutableVar`) needs no such call: inside an `atomic` block that does not enclose its declaration, its access goes to the transaction, and elsewhere to the cell. Only if an `atomic` block in its scope names it does an access outside that block make the call.
- Against the one library, the transaction also tracks each element of an array, by array and index. The array store, `compiler/runtimeValues/FortressArrayStore.java` under the library's traits `JavaArrayStore` and `JavaRR64ArrayStore`, calls the transaction's methods `TXReadSlot` and `TXWriteSlot`. Walk does not run this class. `ArrayStoreJUTest`, beside it, tests it.

## Natives

`import java com.sun.fortress.nativeHelpers.{...}` in a `.fss` file binds static Java methods over plain Java values.

A body `builtinPrimitive("com.sun.fortress.nativeHelpers.Class.method")` binds one such method too, a helper. On both paths, the body is a node of the syntax tree, `NativeOperation`. Its arguments are the declaration's parameters, with `self` first in a method (F-298). Both paths choose the helper by the declared types, over one table, `compiler/NativeTypes.java`. For each of the two libraries, it pairs Fortress types with the Java types that carry them. `interpreter.md`, "Natives", lists the pairs of the one library. The prelude's list has `Character` in place of `Char`, `JavaString` in place of `String` and `FlatString`, and no integer type of 8 or 16 bits. A helper fits if each of its Java types is paired with the declared type. No value is converted: `f(x: ZZ32): ZZ64` over a helper's `long` is refused. On the compiled path, a helper's `Object` parameter takes a value of every type. So several overloads can fit, and then the most specific is bound (F-666). The compile stops in these cases:

- If the string is in that package but names no public static method: 'builtinPrimitive names no static helper: …'.
- If no Java type is paired with a declared type: 'no Java type carries the declared type of parameter …'. A varargs parameter has none.
- If no overload of the helper fits: 'has no overload that fits the declaration's types, …', with the overloads that it has.

A string that names a glue class, or anything else outside that package, stops only a compile against the prelude: 'Variable builtinPrimitive is not defined.' Against the one library, the compile accepts it, and the call stops the run (ledger R-1850).

`desugar`, `typecheck` and `compile` check a binding. `parse`, `api`, `disambiguate` and `grammar` do not, so they accept a misspelt helper.

To test a helper on the compiled path, write a compiled test whose own declarations bind it, as `compiler_tests/NativeHelperBindingCompiled.fss` does. To test a binding of the one library, put the test in `one_library_tests/`, whose tests compile against the one library and run against its jars (`tests-running.md`, "Compiled tests").

The count stage and the distance stage check the bindings of the interpreter's library by the same rule, with two limits:

- A binding of a glue class is accepted at its declared types, as in a compile against the one library.
- The count stage checks only the `FortressLibrary` component's bindings. A binding of another component, as `FortressBuiltin`'s, only the distance stage checks.

**The checker accepts a signed helper for an unsigned type, and the reverse.** So test a binding at values that tell the two readings apart. For `ZZ8` and `ZZ16`, these are the negative ones. For `NN8`, `NN16`, `NN32` and `NN64`, they are at least 2^7, 2^15, 2^31 and 2^63. `compiler_tests/NativeHelperFamilyNN32Compiled.fss` and `tests/NativeHelperFamilyNN32Walk.fss` test at such values, one on each path.

The reason: one Java type carries several Fortress types, `int` seven of them and `long` two. The table only pairs types. It does not say for which of the seven a helper computes. So the checker accepts `simpleIntArith.intLT` for `NN32`'s `<` (F-308).

The compiled path calls a helper through a wrapper. The wrapper generator writes the wrappers of each Java class that an `import java` names or that holds a bound helper. It wraps every method of the class, static or not, the package-private and protected ones too. It skips a method declared `private`, a constructor, a static initializer and a method with a `byte`, `short` or array type that is not in the table. If a wrapped method has another type that is not in the table, the compile stops: 'No Fortress type (yet) for foreign Java type descriptor …' (ledger R-368).

An `import java` reads the types of the public methods too, and refuses the whole class sooner:

- for a type of a package other than the helper's, as `java.util.List<?>`: 'Attempt to import an API not in the repository: java.util';
- for a `byte`, a `short` or an array that is not in the table: 'No Fortress type (yet) …'. For an import, the prelude's list also has `int[]` and `String[]`. The one library's has no Java array.

So give each method of a helper class only Java types of the table, or make it `private`. Against the one library, bind no helper of `nativeHelpers/systemOps`: its `getArgs` answers an `FStringVector`, a class that only the prelude's list has. The checker reads only the method that a binding names, so the count stage and the distance stage accept such a binding. Only a compile stops at it.

## Testing an edit here

**Choose the run that can show the fault which your change can bring.** Some faults pass every test that one runs by habit:

- a signed helper at an unsigned type: only a test at values that the two read differently ("Natives");
- a fault of the array store: `ArrayStoreJUTest`, since walk never runs it;
- a call of a method that is not there: `link-check.sh` (below), since a run finds it only when it comes to the call;
- a race near transactions, top-level mutable state or the class loader's first load: the four-thread atomic runs (`gate.md`);
- a declaration that the checker chose wrongly: the class files (below), since the checker reports nothing.

**A change that is meant to change nothing is shown to have changed nothing.** The suites can't show it, because they look only at what they assert. So compare the outputs whole with those of the code that yours must agree with, once, for your report. The class files show what the code generator writes, and which declaration the checker chose for each call. The count stage's output shows what the checker accepts and what it says. So a tidied checker needs both. Read each difference. In the class files, mend your change, or say in your report why the program does the same. The checker's output holds no noise, so there a difference is a fault of your change.

- For a quick loop on an edit of the checker or the code generator, compile the edited class into a scratch directory, and run the compiler with that directory first on its class path. The hash in an entry's name does not cover such a class (F-589). So the run could take what the built compiler made. Give each run a fresh copy of the caches, without the entries of the components that you compile in it. That is P here, and each import of P that you compile too:

      Q=$PWD/tmp/quick ; export FORTRESS_CACHES=$Q/caches ; CP=$(bin/fortress_classpath | tail -1)
      mkdir -p $Q/classes && javac -nowarn -cp "$CP" -d $Q/classes ProjectFortress/src/com/sun/fortress/<path>/X.java
      rm -rf $Q/caches && cp -a default_repository/caches $Q/caches && rm -f $Q/caches/analyzed_cache/{P,IMPORT}-*
      java $JAVA_FLAGS -Dfile.encoding=UTF-8 -Dfortress.caches=$Q/caches -cp "$Q/classes:$CP" com.sun.fortress.Shell compile P.fss
      bin/fortress run P

  For a Scala file, compile it with `java -cp "$CP" scala.tools.nsc.Main -classpath "$CP" -d $Q/classes -encoding UTF-8 X.scala`.
- `explorations/coordinator/tools/byte-oracle/oracle.sh` shows whether the compiled path's class files stay the same after a change of the checker or the code generator, as in a consolidation. It compiles a fixed set of libraries and programs cold, once with the base build (`worktrees.md`) and once with your tree. Then it compares the class files entry by entry. Its header lists the set. The comparison covers the classes that the code generator writes, and those that the class loader makes while the set's programs run. It covers nothing of walk, and no refusal or message of the checker.

  Each side compiles its own tree's sources, with that tree as `FORTRESS_HOME`. A component of the library reads its api from `FORTRESS_HOME`, so with another tree there, its jar differs although nothing changed. The script sets each side's `FORTRESS_HOME` and empty caches itself.

  Run `explorations/coordinator/tools/byte-oracle/oracle.sh <base build> <your tree> <your tree>/tmp/oracle` detached (`session.md`, "Long commands"). It takes about 15 to 35 minutes. Its exit code gives the result:

  - 0: no class differs. Its `TOTAL` line is the line to cite.
  - 1: a class differs. The `DIFFER` lines name the jars, and the `differs:` lines under them name the classes. `javap -c` shows the code of a class, on each side.
  - 2: an argument is wrong, a step failed, or the negative control failed. In the negative control, the script reads some of your jars with one bit flipped in memory, and checks that the comparison finds each flip. The jars on disk do not change. The message, the step's log under `tmp/oracle/base/` or `tmp/oracle/head/`, or `tmp/oracle/negative-control.txt` says what happened. If the negative control failed, the run shows nothing about your change, and your report says that there is no result.
- A change of the code generator, the class loader or the library can leave calls that the JVM refuses at run time. `link-check.sh` finds them. Fill the caches folder first with `library-build.sh` (`build-and-caches.md`), then run `explorations/coordinator/tools/link-check/link-check.sh <caches folder>` in the built tree. It takes about 10 s and reads every class of the folder's jars, called or not. It lists each call of a method or class that does not exist, and each method that the verifier refuses. It also lists each class that has no body for a method that it must have. `new: none` means that the ledger already holds each finding. `tests-writing.md` says how a new finding that you do not fix is recorded. The script's `README.md` explains the report.

## The count stage

The count stage shows what the checker says of the interpreter's library, after an edit of either.

`explorations/coordinator/tools/checker-count/run.sh <out-file> <scratch>` takes about 80 to 240 seconds. It takes longer under load: 500 to 760 seconds while the gate's suites run on the same machine. So start it detached (`session.md`, "Long commands"). It writes a table to the out-file: the errors of each api, the total, the number of places with errors, and the first crash. It keeps the checker's whole output in `<scratch>/run.txt`, and its caches in `<scratch>`, so a run from the base build leaves the base build as it was. A second run in one `<scratch>` checks only what changed. Its table is whole. For its time or its `run.txt`, and for a profiled or instrumented run, name a new `<scratch>`.

The checker goes on after an error, to the later steps of an api or component, and from the apis to the component. Only an error of the type hierarchy, as a cycle or an unknown type, ends the check of its api or component. `STAGES` in `compiler/StaticChecker.java` lists the steps. For each, it names the earlier steps that must have ended, and those that must have found no error. The checker leaves out an error that another one can have caused (`scala_src/typechecker/FollowUps.scala`; F-42). If it has a cause of its own, it shows once the other is mended.

So the count can rise after a right fix. The distance counts the left-out errors too.

The table's rows tell a clean run from a run that the checker did not finish:

- `#total 0` and `#locations 0`: the checker reached the component and found no error.
- `#stopped`, in place of `#total` and `#locations`: the errors came from a phase before the checker, such as the parse. The checker reported none and did not reach the component. The script exits 1, and the gate reads the table as red.
- `#crash`: the first crash of the checker that the run survived, or `none`.

If the run printed no error total and was not clean, the script writes no table and exits 1.

## The checker's time

This section is for a change of the checker: its Scala under `scala_src/`, or `ProjectFortress/astgen/Fortress.ast` and the generators under `ProjectFortress/src/com/sun/fortress/astgen/`, from which the build generates the checker's syntax tree and `Walker`. The time is that of the count stage.

**Correct first, and then fast, in the same task (P-148).** The checker may become slower when it learns something new. But new checks have made it slower many times over, until the gate ran past its limit and nothing could land. Each time, one more pass made it faster than before. That pass belongs to your task, after every change of the checker. Commit the correct change by itself first, so that the pass has something to be compared with, and can be dropped. Then time the base and the change, one after the other: a time holds only for its machine and its boot, so an older one in your brief does not do. The pass begins with a profile, which shows where the time goes. If it shows nothing to gain, you are done.

**The target is that the checker's own work on any program of the suites takes under a second** (P-212). The start of the JVM and the check of the library do not count, so the time of the count stage does not show whether it is met. A gain counts only if it holds on a library that declares many functions of one name, as the one library does.

**What the change did to the checker's results stands in your report.** Compare the two tables with `diff`, and the two `run.txt` files after you replace each run's own tree path with one word, such as `TREE`. From `base` to `change`, the difference is what your change is for, and nothing beside it: a new error in the interpreter's library is a step back from the switch-over. From `change` to `pass`, there is none. An order in the output, such as the apis' checks, does not vary from run to run, since a node's hash starts from its class name. So an order that moved comes from your change too: keep the old one, or report it.

These outputs do not show which declaration the checker chose for a call. If a pass touched that choice, the class files show whether it stayed the same ("Testing an edit here").

`Walker`, in the generated `ProjectFortress/src/com/sun/fortress/scala_src/nodes/FortressAst.scala`, is split into methods under 8,000 bytes of bytecode. HotSpot does not compile a longer method, and the walker runs on every node. `MethodSizeJUTest` fails if a method of the build grows past the limit, except the methods that its source lists in `listed(...)` entries. Run it alone with `ant testOnly -DtestPattern=MethodSizeJUTest`. If a method of `Walker` fails, lower `WALKER_CASES_PER_METHOD` in `ProjectFortress/src/com/sun/fortress/astgen/ScalaAstGenerator.java`. If another method fails, split it under the limit. A new method joins the list only if nothing in the checker or a compiled run calls it, with its size and what runs it. Your report names it too.

The timing is a smoke test, to catch a slowdown of several times. One run of each tree is enough. A small difference, or one within the noise from run to run, is not a finding (P-148). It needs no second run, and no wait for a quiet machine.

Time each run with the same command, with `N` the run's name: `base` for the base build, `change` for the change, and `pass` for the tree after a second pass that changed code to make the checker faster. Run the base in a call set up for the base build (`build-and-caches.md`), and the change in a call set up for your tree:

       export W=<your tree> N=base ; mkdir -p $W/tmp/count
       time explorations/coordinator/tools/checker-count/run.sh $W/tmp/count/$N.txt $W/tmp/count/$N

`tests-running.md`, "When to run a whole suite", says which tests to run after the last edit of code, the second pass's edits too.

Your report gives what spares the next one these runs: the commit of the correct change, the seconds of each run, the differences between their results, and what the profile showed if you gained nothing.

If a pass reuses an answer that the checker computed earlier, as a memo does, audit the reuse. An audit is one full run in which each reused answer is computed again and the two are compared. The code that does it is a copy of the checker with the comparison built in, in a scratch folder, and never your tree. If any answer differs, the reuse is wrong. Your report gives how many answers were reused, and how many differed.

To find where the time goes, use JFR on the count stage's checker, instrumented copies compiled into a scratch folder ahead of the build on the class path, and the methods over 8,000 bytes that `MethodSizeJUTest` lists in its source, `checkExprMisc` of the checker among them. A profiled or instrumented run is neither a timed run nor a run to compare. Print the commands of two earlier speed probes (`$T`: `SKILL.md`, "The record"):

    $T 'doc:explorations/perf-probes/checker-speed-2/REPORT.md#Decisions, findings' 'doc:explorations/perf-probes/checker-speed/REPORT.md#Decisions, findings'

If you review a change of the checker, look at the times and the tables in its report, since an author easily passes over what is odd in their own numbers. Are they there, and of the commits that the report names? Does the report explain a slowdown, and each difference between the results? Do not measure again what is there: the gate runs the count once more on the merged code. If a time is missing, time both commits, one after the other, since one time alone shows nothing.
