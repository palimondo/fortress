# The interpreter (walk)

Walk's code is in `interpreter/`:

- `evaluator/`: the tree walker.
- `env/`: the environments, which map names to values, and the wrappers that load components and apis.
- `rewrite/`: walk's own rewrite of the tree.
- `glue/`: the natives.

## How walk evaluates a program

After the phases (`SKILL.md`, "The phases"), walk rewrites each component in `interpreter/rewrite/`: it gives each reference to a name the lexical depth of its declaration. The evaluator looks up the name by that depth. The compiled path has no such rewrite.

At a call of a generic function, walk infers the static arguments from the run-time types of the arguments (`interpreter/evaluator/EvaluatorBase.java`, `inferAndInstantiateGenericFunction`). Each static parameter gets an interval, from a lower to an upper bound, in a `LatticeIntervalMap` (`useful/`). A type in the domain of an arrow type, such as `T` in `T -> ZZ32`, is contravariant. So its bounds go into the dual map, `LatticeIntervalMapDual`: the same table, with the order reversed. `MakeInferenceSpecific` then makes the inferences more specific, in practice only in the dual map. Walk fixes no static argument by the parameter type of an enclosing call, so `takesBox64(mk())` fails, 'got arg BoxT[\Any\]' (ledger R-705).

Walk infers a dotted generic method's static arguments from the arguments' run-time types too. A trait's generic method called with an argument outside a bound fails with "Cannot unify". A parameter whose bound names the parameter itself, and that stays open, prints as `OPEN`, as in `BoxU[\OPEN\]`. Walk gives the empty type `Bottom` to a type parameter in these cases:

- it has two bounds, neither below the other (ledger R-591);
- an argument bounds it only from above, with a bound that names another static parameter (ledger R-612);
- only the result of a function expression without a return type fixes it (ledger R-587).

Walk chooses among overloads in two ways:

- If they apply without coercion, and one declared domain lies strictly inside the other, it compares the declared domains.
- Otherwise, it compares each declaration's instance at the call. It reads a varargs parameter as expanded to the call's arguments. It reads a declaration whose only parameter is a tuple as if the tuple's elements were its parameters. For two dotted methods without static parameters of their own, it compares pairs: each method's receiver type, then its parameter types as one tuple. Where the overloads apply only with coercion, it also takes a declaration whose declared domain lies strictly inside a generic declaration's as the more specific.

A generic function passed as a value takes its instance from the arrow type that receives it: a parameter, a local or top-level variable declared with the type, or an assignment. So `app(half, v)` runs for `half[\nat n\](x: Vector[\RR64,n\]): Vector[\RR64,n\]` and `app(f: Vector[\RR64,3\] -> Vector[\RR64,3\], v: Vector[\RR64,3\])`. Where no arrow type receives it, or the arrow type leaves a static parameter open, the value stays generic. Walk then infers the static arguments at each application. The checker refuses such a program, so a program for both paths cannot rely on this (ledger R-1021). Walk departs from this in three cases:

- A field of arrow type declared in an object's body and a declared arrow return type keep the generic value. So for `pick(): Vector[\RR64,3\] -> Vector[\RR64,3\] = half`, `(pick())(w)` runs for a `w: Vector[\RR64,2\]` (ledger R-1176, R-1036).
- For `appT[\T\](f: T -> T, x: T)`, `appT(half, v)` is refused, 'Unification error': `v` fixes `T` by its run-time type. Write the static argument, as `appT(half[\3\], v)` (ledger R-1018).
- A generic function declared inside a block stops at its declaration, whether it is passed or not: 'Missing type T' (ledger R-1020). Declare it at the top level.

Walk chooses a coercion by the value at run time. The specification and the compiled path choose it statically. Walk has no static types, so it cannot choose statically. The expected-failure tests `ProjectFortress/tests/XXXCoercionStaticRungC.fss` and `XXXCoercionStaticNarrowRungC.fss` record the difference.

Walk, like the checker, takes only a `Boolean` as an `if` condition. On any other value, walk stops when the `if` runs: 'If clause did not return boolean'. To test a `Maybe` value `m`, write `if r <- m then ... else ... end`. The `then` branch runs with `r` bound to the value in a `Just`, and the `else` branch runs for `Nothing`. Or test `m.holds`, which is `true` for a `Just`.

A `tryatomic` expression acts as `atomic`, except that it can throw `TryAtomicFailure` and discard the effects of its body (`Specification/basic/expressions/atomic.tex:45-48`). The library's `abort()` aborts the current transaction. Walk runs a `tryatomic` inside an `atomic` block as a nested transaction (`Evaluator.forTryAtomicExpr`). A conflict in its body, or `abort()`, throws `TryAtomicFailure` for that `tryatomic` alone. An exception out of it discards its writes. To count the attempts of such a `tryatomic` in a test, add its successes to its `TryAtomicFailure`s, as `tests/nestedTransactions3.fss` does.

Walk refuses a numeral outside its place's range when the place runs. The message depends on the place: 'Type mismatch binding' at a top-level binding, 'got arg' at a parameter.

Walk departs from the rules of `revival-changes.md`, "Numbers", in these ways, until each fix lands. A test that meets one asserts the answer of the rules, and not the one that walk gives today (`tests-writing.md`, "How a defect is recorded").

- A `nat` or `int` parameter of 2^31 or more, used as a value, is a `ZZ64` (ledger R-387).
- A numeral in a call whose other argument is a variable declared `Any` converts by that value's run-time type, not to its default. For `a: Any` that holds a zero `NN32`, `a SEQV 0` is `true`, where the rules' answer is `false` (ledger R-1016). Under walk, `=` departs from the rules in two cases only. One is a numeral that rounds: for `a: Any` that holds the `RR32` nearest 0.1, `a = 0.1` is `true`, where the rules' answer is `false`. The other is a number beside a value of a program's own number type, as `m = Wide(big(7))` for `m: Number` that holds the `ZZ64` 7. It is `true` if `Wide` has a coercion from `ZZ64`, where the rules' answer is `false`.
- Walk does not convert a body to its declared return type by coercion: `r(): Wide = NarrowOf(3)` returns the `NarrowOf` (ledger R-387). Write the value at the declared type. A numeral body converts.
- Walk does not convert a function argument from its arrow type to the parameter's, as `inc: ZZ32 -> ZZ32` passed at `f: ZZ32 -> ZZ64`: 'Unification error' (ledger R-1083). Declare the function at the parameter's arrow type.

## Where a fix of walk belongs

Both paths run the same desugaring phases. Inside them, switches in `Shell.java` decide which desugarings run. Walk turns off these desugarings, which the compiled path runs:

- coercion;
- chained comparisons;
- compound and tuple assignment, and subscripts;
- case expressions, typecase and type ascription;
- the marking of a bodiless declaration as abstract.

Walk evaluates those nodes itself, in `interpreter/evaluator/Evaluator.java` (`forChainExpr`, `forAssignment`, `forCaseExpr`, `forTypecase`, `forAsExpr`). It converts by coercion at dispatch, in `OverloadedFunction.bestMatchWithCoercion`. So a fault of walk on one of these nodes lies in the evaluator, and an edit of the desugarer does not reach it. It changes the compiled path instead.

Walk keeps each choice of a declaration in a dispatch cache. It does not keep these choices, because the cache's key does not record their coercion:

- a choice that asked a program's own type for its numeral coercion: that coercion's `where` clause can take one numeral and refuse another;
- a choice that converted a tuple that holds a numeral.

The cache's key for a numeral is `Numerals.Keys`. It has to tell apart the calls that choose differently.

**An answer that is kept is given only to the same question.** So when walk's choice comes to depend on something more, the key has to hold that too. Otherwise walk gives one call the answer of another, and no message says so: in one change, a call with 300 would have run the kept conversion of 7. If it keeps no answer at all for such calls, it chooses anew each time, and a demo that takes 70 s was still running after 170 s.

An edit of the desugaring switches can change both paths. An edit under `interpreter/` changes walk only.

## What walk checks

The commands that stop after a phase, and `unparse`, use the compiled path's desugaring switches, and the compiler's prelude unless `FORTRESS_LIBRARY=one` selects the one library (`compiler.md`, "The `fortress` commands"). So by default `fortress typecheck` does not check a walk program. With the variable, it checks the program against walk's library, but after the compiled path's desugarings. `desugar` or `unparse` does not print the tree that walk runs. That tree is the component's entry in `interpreter_cache/` (`SKILL.md`, "The caches").

Under walk, the disambiguator, the phase that binds names, refuses a program's own top-level type that has the name of a type of `FortressLibrary`, such as `Index` or `Indexed`: "Type name may refer to: Index, FortressLibrary.Index". Give such a type another name. On both paths, it refuses a type with a functional and a dotted method of one name, declared in its own body or inherited. The message says that a type "must not have a functional method declaration and a dotted method declaration with the same name".

At load, walk checks the overload sets, some `comprises` clauses, inherited abstract methods and `override` declarations. It lifts each object expression to the top level as an object, which takes the static parameters of an enclosing generic function, and checks it as an object. It checks a trait or object with static parameters once, through a stand-in: one type for all its instances, with a symbolic type for each static parameter (`symbolicInstance` in `interpreter/evaluator/BuildEnvironments.java`). Through the stand-in, it does not check two functional methods whose parameter types mention a symbolic type. It makes no stand-in, and so checks nothing through one, for a declaration with an `opr` static parameter, or where its static parameters, `where` clause or `extends` clause raise an error at the symbolic types. A trait or object with an `opr` static parameter can name a method by it, as `opr OP(self, y: ZZ32): ZZ32` in `trait Baz[\opr OP\]`. If the component does not instantiate `Baz`, `OP` can stand for any operator. Walk then checks the method beside each operator of the same form (infix, prefix or postfix) that the component declares, whatever its name. At load, walk refuses:

- two declarations of one name that its parameter-by-parameter check cannot order. It accepts them if declarations more specific than both together cover the overlap, with `comprises` clauses read. A generic declaration without a `where` clause covers every type within its bounds. A `comprises` clause speaks of values on both paths (P-60; `revival-changes.md`, "Traits and objects"). So a generic trait need not be listed where every type below it is below a listed type, as `Integral[\I\]` below `AnyIntegral`. And several declarations that together cover a meet serve the Meet Rule. For every pair of functions of which at least one is generic, walk checks the overloading rules of `SKILL.md`, "Fortress as a language", on their declared domains (`revival-changes.md`, "Dispatch and overloading"): the No Duplicates Rule, the Meet Rule and the Return Type Rule. In this check, a generic trait's or object's functional method without static parameters of its own is generic. So it refuses two whose declared domains are equal. The message names the rule: "fails because their parameter lists have the same types", "fails the Return Type Rule" or "fails the Meet Rule". These rules also reach one pair of lists of different lengths. One is a function with static parameters of its own and one parameter of a type parameter's type, as `f[\T\](x: T)`. The other has no static parameters and two or more parameters. Walk checks the generic one at the instance where `T` is the tuple of the other's parameter types. For example, it refuses `f[\T\](x: T): Box[\T\]` beside `f(a: ZZ32, b: ZZ32): Box[\ZZ32\]`: "fails the Return Type Rule". The rules reach two more such pairs. In them, walk takes the one parameter to hold the tuple of the other's parameters, as a call does. The tuple of no parameters is `()`. One is two top-level functions without static parameters, one with one parameter, the other with none, or with two or more. Walk refuses `f(x: Any): String` beside `f(a: ZZ32, b: ZZ32): ZZ32`: "fails the Return Type Rule". The other is two dotted methods without static parameters of their own, one with one parameter and one with more. Walk refuses an object's own `m(x: Any): String` beside its own `m(a: ZZ32, b: ZZ32): ZZ32`: "fails the Return Type Rule". Walk checks by these rules two dotted methods of one name that an object, or a trait without static parameters, declares or inherits. In this check, the type's own method that leaves out a parameter type takes it from the abstract declaration that it implements. It is not compared at `Any`. It reads each method's receiver, the type that declares it, as an extra first parameter. For this reason, it refuses an object's own `m(x: Any)` beside an inherited `m(x: ZZ32)` or `m(a: ZZ32, b: ZZ32)`: "fails the Meet Rule". It loads a subtrait's `m(xs: ZZ32...)` beside an inherited `m(x: ZZ32, y: ZZ32)`, also in an object below the subtrait. The varargs method's receiver makes it the more specific at two arguments. Walk also loads `m(xs: ZZ32...)` beside an inherited `m(x: Any)` and an inherited `m(a: ZZ32, b: ZZ32)`, because it covers their overlap. Walk keeps the team's check and messages for the pairs below. The team's check looks for a position where the two parameter types neither nest nor exclude. If a parameter type there mentions a static parameter, the message is "at least one pair of parameters must have excluding types". If neither does, it is "are unrelated (neither subtype, excludes, nor equal) and no excluding pair is present". If only one of the pair has a varargs parameter, as `v(xs: ZZ32...)` beside `v(p: (ZZ32, ZZ32))`, the message is "ambiguity in overlapping rest (...) parameters". The pairs:
  - a pair with a varargs parameter, whose lists can differ in length. Walk reads a varargs declaration at its expansions, one for each number of arguments that it takes (F-641). For example, `f(a: ZZ32, b: Any)`, `f(a: Any, b: ZZ32)` and `f(x: ZZ32...)` load, because the third covers the overlap of the first two. Walk compares two varargs declarations at their expansions to the fewest arguments that both take, and to one more. The message gives the count: "at their expansions to 0 arguments". Where the other declaration has one parameter, walk also takes that parameter to hold the tuple of each expansion's parameters. It then checks the Return Type Rule and, for methods, the Meet Rule, and gives the rule's message. Here, a parameter of a tuple type counts as one parameter for each element. The pair of `v` above therefore gets the team's message. Walk does this for two top-level functions or two dotted methods, without static parameters. For example, it refuses an object's own `m(x: Any): String` beside its own `m(a: ZZ32, b: ZZ32, xs: ZZ32...): ZZ32`: "fails the Return Type Rule". Walk checks two lists of different lengths only in this case and in the three pairs above;
  - a pair that is none of these, and not a pair that walk checks by the three rules above;
  - the instances of an explicit instantiation.

  Where a declaration has static parameters, both paths read exclusion over the whole tuple of parameter types (P-152). By the exclusion rule, a value has at most one instance of a given generic type. So where both declarations name the same generic type at a position, a value of both domains makes the two static arguments equal. The domains exclude where these equalities cannot hold together, or where some position excludes at the instance that they force. So `o[\T\](x: P[\T\], b: Box[\T\])` beside `o[\T\](x: Q[\T\], b: Box[\T\])`, with `P[\T\] excludes { Q[\T\] }`, is valid. Both paths refuse a pair whose exclusion needs a static parameter that the equalities leave free, as `o[\T, U\](x: Q[\U\], b: Box[\T\])` beside the first `o`: nothing ties `U` to `T`. Walk reads a self-typed trait's `self` as the checker's exclusion test does (`compiler.md`, "The checker's gaps", "Overloads:"). So it loads the library's generic `+` and `-` between an array and a number beside `AdditiveGroup`'s. In two cases it does not read `self` so, and refuses a valid pair of a generic function and a functional method of `T` (ledger R-999, R-1221):
  - `T` is self-typed only through another self-typed trait that it extends;
  - `T`'s method has static parameters of its own.

  Where it reads exclusion over the whole tuple of parameter types, at the instance that the equalities force, it reads two parameter types that still mention a static parameter as excluding only where no instances of the two can meet. Walk departs from the rules in these cases:
  - Through the stand-in, it checks a generic object's own dotted methods without static parameters over every instance. Beyond that, it checks a generic type's methods of one name against each other only where an object of the type is made. For a generic object, that is the run's first instance of it. For a generic trait, it is the load of an object without static parameters that extends the trait, or the run's first instance of a generic object that extends it. A refusal at an instance stops the run there, with the rule's message. So where no such object is made, an invalid pair loads, as `which[\T extends Shape\](self, x: T): T` beside `which[\U extends Round\](self, x: U): Round` in the trait `Holds[\S\]`, where `Round` extends `Shape`. The Return Type Rule refuses the pair (ledger R-1269).
  - If the component instantiates the trait `Baz` above, as in `object Qux extends Baz[\OTIMES\]`, it loads an invalid pair of `Baz`'s method and the component's own `OTIMES`. Walk refuses the pair only when a call runs `OTIMES` on a `Qux` (ledger R-1642).
  - It refuses two generic functional methods whose declared domains lie one inside the other, in a type without static parameters (ledger R-779).
  - It refuses a pair whose overlap it finds only through an instance of a supertype, also where a third declaration covers the overlap (ledger R-539).
  - It refuses overloads on two instantiations of one generic type, as `g(b: Tg[\3\])` beside `g(b: Tg[\4\])` (ledger R-416).
  - Its parameter-by-parameter check reads an object type over a static parameter as excluding a type that one of its instances is or extends. So it loads `g[\T\](x: Box[\T\], y: ZZ32)` beside `g(x: Box[\ZZ32\], y: Any)`, which the Meet Rule refuses (ledger R-788).
  - It reads no `where` clause when it reads exclusion over the whole tuple. So it refuses such a pair where one declaration has a `where` clause of its own (ledger R-787).
  - It does not refuse a type that extends a self-typed trait `T[\A\]` and is not an `A` (`revival-changes.md`, "Traits and objects"). A call that both `T`'s operator and another declaration fit then runs one of them, without an ambiguity error (ledger R-893). Make each type that extends `T[\A\]` an `A`.
  - Where the program declares the name once, it loads a top-level function more specific than a functional method of `FortressLibrary`, with or without static parameters. A call that both fit runs the method (ledger R-1425). Where the program declares the name two or more times, walk checks the pair (the paragraph below that opens "Walk checks a program's declarations of a name"). Beside a trait of the same component, it refuses such a function: 'the top-level function is more specific than the functional method'. If another rule also refuses the pair, walk gives that rule's message. The checker refuses such a function beside the program's own trait: '… is more specific than the declaration of the functional method'. The checker accepts one beside a functional method of `FortressLibrary`.
  - It loads a function over `Index` beside one over a pair whose element types neither lie below `Index` nor exclude it, which the Meet Rule refuses (ledger R-806).
  - It loads a type that provides two functional symbolic operators, such as two `||`, that break the Meet Rule for Functional Methods (`Specification/advanced/overloading.tex`). The checker refuses the pair (ledger R-611).
  - Beside a generic declaration, it does not judge by the Return Type Rule a declaration without static parameters that writes no return type and whose parameter types are object types, as the number types other than `QQ` are: `pick[\T extends Number\](a: T): ZZ32 = 1` beside `pick(a: NN32) = "two"` loads (ledger R-1044). Write the return type.
  - It reads no `comprises` clause for the Return Type Rule. So it refuses a valid pair over a program's own trait that comprises one object, as `pickFirst[\T extends Number\](a: T, b: T): T` beside `pickFirst(a: Mine, b: Mine): Mine`, where `Mine` extends `Number` and comprises one object.
  - It reads two parameter lists as excluding where, in one of them, every parameter at which the two differ is an object type, even an object below the other list's type there. So `f(x: Number): ZZ32` beside `f(x: ZZ64): String` loads, which the checker refuses (ledger R-697).
  - It loads a pair that breaks the Return Type Rule over an arrow type, as `ident[\T\](x: T): T` beside `ident(x: Circle -> Circle): (Circle -> Circle)`: a function of type `Any -> Circle` is also a `Circle -> Circle`, and at that instance the generic one returns `Any -> Circle`. The checker refuses the pair (ledger R-1049).
- two functional methods that break the Meet Rule for Functional Methods in a type that provides both, where their name is an identifier or an operator named by a word, as `MAX`.
- an overloaded function with one parameter of type `T`, where `T extends Any` is written: `f[\T extends Any\](x: T)`.
- an extender that a `comprises` clause of the program's main component does not allow. Walk does not yet check the library's clauses, another component's clauses or an object expression's clauses. Where a listed type names a bounded type `where`-clause variable, as `NBox[\E\]` in `comprises { NBox[\E\] } where [\E extends Number\]`, walk ignores the variable's bound, and runs `NBox[\String\]` (ledger R-754). In another declaration's bound, it takes a name equal to the variable's as the variable (ledger R-778).
- a trait whose `comprises` clause lists a type at a `where`-clause variable, where a member's declared type names the variable: "Missing type E" (ledger R-755).
- an object or object expression without static parameters that inherits an abstract method and does not define it. On both paths, bodies define it if they are at or below its parameter types and together cover them, with `comprises` clauses read (P-147). Walk also refuses where its search for a cover does not settle: at a cycle of `comprises` clauses, at a symbolic type, or beyond 10,000 steps or 4,096 combinations of listed types. It also refuses a valid object whose one body for the method has a static parameter of its own (ledger R-728).
- a declaration with the modifier `override`, in a trait, object or object expression, that overrides no declaration that its type's immediate supertraits provide. At an instance of a generic trait above a declared object, equal parameter types count as overridden. Where both write a return type, the `override`'s must be a subtype of the overridden declaration's. Otherwise walk refuses the `override`. Walk does not read all the bounds of the static parameters in two cases:
  - an object expression, which takes its static parameters from the function around it;
  - a generic trait or object that extends a type under a `where` clause.

  In these cases, walk does not refuse an `override` if the inherited declaration's parameter types mention a static parameter and differ from the `override`'s.

So a library edit can stop every program at load, if it does one of these:

- adds an overload;
- gives an object a dotted method with wider parameter types than an inherited one of its name, and no `override` or declaration at their meet;
- leaves an inherited abstract method that no bodies cover, covers it only by a body with a static parameter of its own, or covers it by bodies whose cover walk's search cannot settle;
- adds an `override` that overrides nothing, or whose return type is no subtype of the overridden one's;
- gives a member a type that names its trait's `comprises`-clause variable, as `E` in `AnyList`;
- names, in a `builtinPrimitive` string, a helper that walk refuses ("Natives").

Walk checks a program's declarations of a name against the library's where the program declares the name two or more times. It also checks a trait's functional operator whose name the program declares only once. Where walk checks two declarations named by an identifier, it does so on every run. It refuses two operators that break the Meet Rule or the Return Type Rule only on the run that analyses their component. A run that finds an entry for the component in the cache loads them (ledger R-342). For example, the second run of a program loads two of its own operators that the first run refused. Where one of the two is the library's, every run whose cache already holds the library's entries loads them. Deleting the program's own entries does not change that. To see such a refusal, run with an empty cache, as `COLD_CACHE=1` gives `harness-one.sh`.

Walk compares a component with the apis that it exports only at their type aliases. Both paths compare the aliases before the checker (`library.md`, "Designing a change", gives the messages). A component that leaves out an api member other than a type alias, or declares it at another header, loads and runs under walk. The compiled export check refuses it (ledger R-841). `library.md`, "Designing a change", gives the step that runs the check on each component.

When walk makes an instance of a generic type, it checks the size conditions of the type's members at that instance. `compiler.md`, "What the compiled path cannot compile yet", defines a size condition. The instance has no member whose condition fails, as if the member were not declared. A call of such a functional method on the instance fails as when no declaration matches. If the type's own size condition fails, walk refuses to make the instance: "does not meet the where clause of Word: 9 <= 4."

`tests-writing.md` says how a test names a refusal at load.

Walk's overload-ambiguity message names its two declarations in an order that varies from run to run. On one core, the order is fixed for a given library, but a library edit can change it. The harness reads only that an `XXX` test fails. So a test, or a comparison of two runs, rests on the declarations and the refusal, and not on the order.

## Natives

The library binds each of walk's natives by a declaration whose body is `builtinPrimitive("…")`. The string names one of these:

- A glue class, as `com.sun.fortress.interpreter.glue.prim.X`, in `interpreter/glue/prim/`. A glue class takes walk's `FValue` objects, so the compiled path cannot use it.
- A helper: a public static method of a class under `nativeHelpers/`, as `com.sun.fortress.nativeHelpers.simpleIntArith.<method>`. `interpreter/glue/StaticNativeApp.java` calls it by reflection, with a method's `self` first. The compiled path calls it too (`compiler.md`, "Natives"). Most bindings name a helper. The others name a glue class. F-32 counts both kinds (`records.md`, "Reading the record").

Walk carries each declared type of a helper's binding in one Java type:

- `ZZ8`, `ZZ16`, `ZZ32`, `NN8`, `NN16`, `NN32` and `Char` in `int`; `ZZ64` and `NN64` in `long`; `RR64` in `double`; `RR32` in `float`; `Boolean` in `boolean`;
- `FlatString` and `JavaString` in `String`, and `String` too, except as a parameter other than `self`; `ZZ` in `BigInteger`; `()` in `void`; `JavaBufferedWriter` and `JavaBufferedReader`, the library's writer and reader traits, in `compiler/runtimeValues/FortressBufferedWriter` and `FortressBufferedReader`, which the checker reads back as the two traits.

In a method, walk carries `self` by the type that declares the method: a type of the list above, except `JavaString` and `()`, in the same Java type, but `FlatString` only where it is the library's own.

A program can give its own type the name `FlatString` or `JavaString`. Walk tells the library's `FlatString` by the component that declares it, so a program's own type of either name carries no `self`. But walk carries a parameter declared at such a type in `String`, by the type's name alone, and does not refuse the binding. The native then receives the name of the type, not the value's text (ledger R-877). Give a program's own type another name.

Walk refuses a helper's binding at load in these cases. The message names the string, and contains the words below, which a `load_exception_contains` key can match:

- The class or the method does not exist: 'not found' or 'names no static method of'.
- The result type, or a parameter type other than `self`'s, is not carried by the list above: 'no Java type carries the declared'.
- The binding is in a method of a type whose `self` walk does not carry, as a program's own object: 'no Java type carries T, the type of self.', with the type's name as T. Match ', the type of self.' to tell it from the refusal above.
- No method of that name, or more than one, has exactly the Java types of the list above, with `self`'s first in a method: 'has no overload that fits the declaration's types', or 'overloads that fit'.

The check has two gaps:

- Walk checks the binding of a dotted method of a generic trait or object only when the program makes an instance, at run time. So a program that makes no instance loads. One that makes an instance stops there with the same message, as an `InterpreterBug` (ledger R-864). So only a program that makes an instance shows whether walk accepts such a binding.
- Walk reads the type that declares the method, not the type of the value. So a program's object that extends `JavaBufferedWriter` loads. A call of its inherited native method then stops with 'No Java FortressBufferedWriter carries' and the object's name (ledger R-928). Extend `WriteStream`, the library's trait of an output stream (`Library/Stream.fsi`), instead.

A glue class bound over `String`, and a helper bound in a method of `String` as `self`, receive the wrong text for a `CatString`: the name of the type, not its characters (ledger R-846). `||` builds a `CatString` when the joined string is longer than `maxLeafSize`, 32 characters by default. A `||` of string literals folds into one literal, a `FlatString`, so a test that needs a `CatString` joins a literal with a variable. Bind such a native over `FlatString`. Beside it, write an overload over `String` that is a `typecase` on `s.asFlatString`: its `FlatString` arm calls the native, and its `String` arm calls `fail`. `printlnWithThread` has this form (`Library/FortressLibrary.fss:4919-4923`). In a method of `String`, call that overload with `self`.

`x.ilkName` gives the name of the run-time type of `x` as a string. Under walk, `"Hello".ilkName` is `String`, not `FlatString`, and the `ilkName` of a `Ratio` is `QQ` (`interpreter/glue/prim/ObjectPrims.java`; `tests/StringIlkWalk.fss`). That is the rule. The compiled path under the one library gives the same names (`one_library_tests/ObjectIlkAtTraitOneLibrary.fss`).

An `import java` written in a `.fss` file is wired under walk but unfinished, and no test uses it. The compiled path's generated `import java` (`compiler.md`, "Natives") is not this one.

A glue class raises a Fortress exception that a `catch` sees by throwing a `FortressError` that holds the exception's object. `ZZ32.overflow()` in `interpreter/glue/prim/ZZ32.java` makes one, and its callers throw it:

    FObject f = (FObject) Driver.getFortressLibrary().getRootValue(WellKnownNames.integerOverflowException);
    return new FortressError(f);

A helper runs on both paths, so it raises an exception as compiled code does: `throw Utility.makeFortressException("DivisionByZero")` (`compiler/runtimeValues/Utility.java`). A message can follow as a second argument, as in `nativeHelpers/runtime.java:53`, which raises `FailCalled`. The string is the exception's simple name, and `compiler/runtimeValues/LibraryNames.java` maps it to the class of the compiled library in use (`compiler.md`, "The compiler's prelude, until the switch-over"). Under walk, no class of a compiled library loads, and `StaticNativeApp` raises the interpreter's library's object of the same name in its place, without the message. So raise from a helper only an exception that both libraries declare as an object, as `DivisionByZero`, `IntegerOverflow` and `FailCalled`. `DIV`, `REM` and `MOD` by zero on `ZZ32`, `ZZ64`, `ZZ`, `NN32` and `NN64` raise `DivisionByZero` in this way, on both paths. So no division, remainder or modulus by zero on these types ends the run. A `catch` sees no other Java exception, so any other Java exception of a native, a glue class's included, ends the run.

## Running a program

    bin/fortress P.fss

**Walk's speed decides nothing, so no work goes into it.** Walk is there to be right, as a debug build is in Swift, and the speed of Fortress is judged on the compiled path (P-29). When a run is slow, it seems natural to time it, to set the old code beside the new, or to make a hot spot faster. No decision rests on that. Only a change that makes walk several times slower has a fault, and the check of the model program at each landing shows it.

**What passes in your shell can die for a user, whose heap is a sixteenth of yours.** So when your change makes large values, or when you write that something fails for lack of memory, run it at the user's heap too. A test of the integers once passed at the two larger heaps, through two rounds of repair. At 256 MB it died, because a shift built a number of 268 MB before it looked whether the result fits.

- If the run stops on an error, it prints the error and the Fortress stack under `Context:`. The hint below them names `-debug interpreter`, which shows nothing more. To see the Java stack too, run `bin/fortress -debug stacktrace P.fss`.
- If `JAVA_FLAGS` is not set, `bin/fortress` uses `-Xmx256m -Xss32m`. Your setup gives a 4 GB heap, and the test harness uses 768 MB. A test can pass at two of these heaps and die at the third. `JAVA_FLAGS="-Xmx256m -Xss32m -Djava.io.tmpdir=$PWD/tmp"` gives a run at 256 MB, the smallest of the three.
- Your setup sets `FORTRESS_THREADS`, the size of the pool, to 1 (`SKILL.md`, "Parallelism and mutable state"). If it is unset, the pool has half the CPUs.
- A small program takes about 8 s with cold caches, and about 4 s with warm caches.
- To check a build, run `bin/fortress explorations/claude_demo.fss`. It prints `SUM[i <- 1#100] i = 5050` among its lines, and exits 0. `ProjectFortress/hello.fss` runs only on the compiled path.

## The model program

**The model's text is the notation, and everything else fits itself to it (P-87).** The three programs show what Fortress is meant to look like. When a line of one would have to change to get past a check or a limit, look first whether the repair can go into the vocabulary or the library. Once a repair turned a `+` of the model into the call `planeSum(mask, x)`, to pass an overload check. If a line does have to change, the curator sees the old and the new one before the change is built, so your report brings them as a decision not taken. Only the loaders that read the weight files, `FlatData.fss` and `FlatData2.fss`, you mend yourself, and your report says how and why.

**The model is checked once, by whoever lands the work, and so when a brief asks for it.** The quick checks make two passes and compare them with reference values. That shows that the mathematics still holds, and that no change of the library broke it. More passes show the same and take many minutes.

microGPT runs under walk, and on the compiled path against the one library (F-491). The gate runs the three quick checks on the compiled path only. The check of the model under walk is your tree's `explorations/coordinator/tools/mg-run.sh <work-dir> <label> [threads]`. `<work-dir>` is a folder under your tree's `tmp/`, and `threads` sets `FORTRESS_THREADS`, 1 by default. The script runs the three quick checks one after another. Together they can take longer than the Bash tool's 120 s (`session.md`, "The Bash tool and waits"). For the quick checks, give the script's Bash call a `timeout` of 300000 ms.

- `MicroGptFlatQuick.fss` compares C4 with the reference values.
- `MicroGptAplQuick.fss` compares the APL program with the reference values.
- `MicroGptQuick.fss` compares C5 with C4, which it runs on the same inputs in the same run, and with the reference values.

Each check starts from an empty private cache and writes `<work-dir>/<name>.txt`. A check passed if its `VERDICT:` line ends with `-- ALL PASS` and its last line starts with `rc=0`. The script exits 0 only if all three checks passed. So nobody has to compare the printed numbers again.

That last line is the check's time line. It gives the check's time and host, then the time line of the same check at the last landing. Each landing compares the two to check P-30. Two hosts of one CPU model can differ in speed (the `cloud-container` skill, its machine part), so their ratio shows a regression only roughly. The script gives the ratio only if both lines name the same CPU model and thread count. To time your tree beside a built tree, such as the batch's base build, set the environment variable `MG_BASE` to that tree's path. The script then runs each of that tree's checks just before your own. The run takes about twice as long, so run it in the background (`session.md`, "Long commands"). Your time line then also gives the base's time on the same host, and the ratio.

- The word `full`, for a brief that asks for them, runs the full checks: for C4 and the APL program, `MicroGptFlatCheck.fss` and `MicroGptAplCheck.fss`. C5 has no full check, so the script runs `MicroGptQuick.fss`. The script stops each check after 90 minutes. A full run takes far longer than the quick checks: run it as `session.md`, "Long commands", says.

The compiled check is `mg-compiled.sh <work-dir> <label> [threads]`, beside `mg-run.sh`. It compiles the three quick checks on the one library and runs them. It takes no `full`. Run it in the background, as `session.md`, "Long commands", says. It writes the same files and lines as `mg-run.sh`, with a time line beside the last landing's, so give it a `<work-dir>` of its own.

The script uses the compiled one library in `<work-dir>/../onelib-jars`, or else in `<work-dir>/onelib-jars`. If neither holds it, the script first compiles it there, for up to about 8 minutes. It does not compile that folder again. It links each check in a copy of the folder. After you edit the library, that link compiles again the components that the check uses and that the edit reaches. After you edit the compiler, it compiles again every component that the check uses. The verdict is still right, but the check's time is longer. If you compare the check's time with another, give the script a new `<work-dir>` whose parent holds no `onelib-jars`.
