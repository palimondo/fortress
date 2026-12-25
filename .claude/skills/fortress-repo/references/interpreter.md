# The interpreter (walk)

Most of what walk refuses stands below with its message. So you need not learn the lists: when walk stops and you don't understand why, search this file for words of the message.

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

This is how walk finds the most specific of several overloads that fit a call:

- If they apply without coercion, and one declared domain lies strictly inside the other, it compares the declared domains.
- Otherwise, it compares each declaration's instance at the call. It reads a varargs parameter as expanded to the call's arguments. It reads a function or a dotted method whose only parameter is a tuple as if the tuple's elements were its parameters. In a functional method, a tuple parameter beside `self` stays one parameter. For two dotted methods without static parameters of their own, it compares pairs: each method's receiver type, then its parameter types as one tuple. Where the overloads apply only with coercion, it also takes a declaration whose declared domain lies strictly inside a generic declaration's as the more specific.

A generic function passed as a value takes its instance from the arrow type that receives it: a parameter, a local or top-level variable declared with the type, or an assignment. So `app(half, v)` runs for `half[\nat n\](x: Vector[\RR64,n\]): Vector[\RR64,n\]` and `app(f: Vector[\RR64,3\] -> Vector[\RR64,3\], v: Vector[\RR64,3\])`. Where no arrow type receives it, or the arrow type leaves a static parameter open, the value stays generic. Walk then infers the static arguments at each application. The checker refuses such a program, so a program for both paths cannot rely on it (ledger R-1021). In three cases, walk does not take the instance from the arrow type:

- A field of arrow type declared in an object's body and a declared arrow return type keep the generic value. So for `pick(): Vector[\RR64,3\] -> Vector[\RR64,3\] = half`, `(pick())(w)` runs for a `w: Vector[\RR64,2\]` (ledger R-1176, R-1036).
- For `appT[\T\](f: T -> T, x: T)`, `appT(half, v)` is refused, 'Unification error': `v` fixes `T` by its run-time type. Write the static argument, as `appT(half[\3\], v)` (ledger R-1018).
- A generic function declared inside a block stops at its declaration, whether it is passed or not: 'Missing type T' (ledger R-1020). Declare it at the top level.

Walk chooses a coercion by the value at run time. The specification and the compiled path choose it statically. Walk has no static types, so the curator accepts this until walk runs the checker, after the switch-over (P-59). The expected-failure tests `ProjectFortress/tests/XXXCoercionStaticRungC.fss` and `XXXCoercionStaticNarrowRungC.fss` record the difference.

Walk, like the checker, takes only a `Boolean` as an `if` condition. On any other value, walk stops when the `if` runs: 'If clause did not return boolean'. To test a `Maybe` value `m`, write `if r <- m then ... else ... end`. The `then` branch runs with `r` bound to the value in a `Just`, and the `else` branch runs for `Nothing`. Or test `m.holds`, which is `true` for a `Just`.

A `tryatomic` expression acts as `atomic`, except that it can throw `TryAtomicFailure` and discard the effects of its body (`Specification/basic/expressions/atomic.tex:45-48`). The library's `abort()` aborts the current transaction. Walk runs a `tryatomic` inside an `atomic` block as a nested transaction (`Evaluator.forTryAtomicExpr`). A conflict in its body, or `abort()`, throws `TryAtomicFailure` for that `tryatomic` alone. An exception out of it discards its writes. To count the attempts of such a `tryatomic` in a test, add its successes to its `TryAtomicFailure`s, as `tests/nestedTransactions3.fss` does.

Walk refuses a numeral outside its place's range when the place runs. The message depends on the place: 'Type mismatch binding' at a top-level binding, 'got arg' at a parameter.

Walk departs from the rules of `revival-changes.md`, "Numbers", in these ways, until each fix lands. A test that meets one asserts the answer of the rules, and not the one that walk gives today, as an `XXX` test (`tests-writing.md`, "How a defect is recorded").

- A `nat` or `int` parameter of 2^31 or more, used as a value, is a `ZZ64`. By the rules it is a `ZZ32` that raises `IntegerOverflow` (ledger R-387). `tests/NatBigSizeWalk.fss` still asserts the `ZZ64`.
- A numeral in a call whose other argument is a variable declared `Any` converts by that value's run-time type, not to its default. For `a: Any` that holds a zero `NN32`, `a SEQV 0` is `true`, where the rules' answer is `false` (ledger R-1016). At `=`, this shows only with a numeral that rounds: for `a: Any` that holds the `RR32` nearest 0.1, `a = 0.1` is `true`, where the rules' answer is `false`.
- A number beside a value of a program's own number type can be equal by a coercion. For `m: Number` that holds the `ZZ64` 7, `m = Wide(big(7))` is `true` if `Wide` has a coercion from `ZZ64`, where the rules' answer is `false`.
- Walk does not convert a body to its declared return type by coercion: `r(): Wide = NarrowOf(3)` returns the `NarrowOf` (ledger R-387). Write the value at the declared type. A numeral body converts.
- Walk does not convert a function argument from its arrow type to the parameter's, as `inc: ZZ32 -> ZZ32` passed at `f: ZZ32 -> ZZ64`: 'Unification error' (ledger R-1083). Declare the function at the parameter's arrow type.

## Where a fix of walk belongs

**Mend the code that runs.** Both paths run the same desugaring phases (`compiler/Desugarer.java`, `compiler/desugarer/`), so a desugarer looks like the place for each fault. But switches in `Shell.java`, in the root folder of the Java code, decide which desugarings run. Walk turns off these, which the compiled path runs:

- coercion;
- chained comparisons;
- compound and tuple assignment, and subscripts;
- case expressions, typecase and type ascription;
- the marking of a bodiless declaration as abstract.

Walk evaluates those nodes itself, in `interpreter/evaluator/Evaluator.java` (`forChainExpr`, `forAssignment`, `forCaseExpr`, `forTypecase`, `forAsExpr`). It converts by coercion at dispatch, in `OverloadedFunction.bestMatchWithCoercion`. So a fault of walk on one of these nodes lies in the evaluator. An edit of the desugarer does not reach it, and changes the compiled path instead.

A fault in a desugaring that both paths run, as that of a comprehension, is mended there, for both paths, and tried on both. An edit of the desugaring switches can change both paths. An edit under `interpreter/` changes walk only.

**When walk's choice of a declaration comes to depend on something more, the key of its cache has to hold that too.** Walk keeps each choice in a dispatch cache. If the key lacks something that the choice reads, walk gives one call the answer of another, and no message says so: in one change, a call with 300 would have run the conversion that was kept from a call with 7. The key for a numeral is `Numerals.Keys`. Walk does not keep these choices, because the key does not record their coercion:

- a choice that asked a program's own type for its numeral coercion: that coercion's `where` clause can take one numeral and refuse another;
- a choice that converted a tuple that holds a numeral.

To leave out more calls is no way around the key: walk then chooses anew at each of them. When a change once left out too many calls with a numeral, a demo that takes 70 s was still running after 170 s.

## What walk checks

A library edit that walk refuses stops every program at load. So run one program after such an edit.

**A refusal of two operators shows only on a run with an empty cache.** Where two operators break the Meet Rule or the Return Type Rule, walk refuses them only on the run that analyses their component. A run that finds an entry for the component in the cache loads them (ledger R-342), as the second run of a program loads two of its own operators that the first run refused. Where one of the two is the library's, every run whose cache already holds the library's entries loads them. Deleting the program's own entries does not change that. `COLD_CACHE=1` gives `harness-one.sh` an empty cache. Two declarations that are named by an identifier are checked on every run.

The commands that stop after a phase, and `unparse`, use the compiled path's desugaring switches, and the compiler's prelude unless `FORTRESS_LIBRARY=one` selects the one library (`compiler.md`, "The `fortress` commands"). So by default `fortress typecheck` does not check a walk program. With the variable, it checks the program against walk's library, but after the compiled path's desugarings. `desugar` or `unparse` does not print the tree that walk runs. That tree is the component's entry in `interpreter_cache/` (`SKILL.md`, "The caches").

Before the load, the disambiguator, the phase that binds names, refuses these:

- under walk, a program's own top-level type that has the name of a type of `FortressLibrary`, such as `Index` or `Indexed`: "Type name may refer to: Index, FortressLibrary.Index". Give such a type another name.
- on both paths, a type with a functional and a dotted method of one name, declared in its own body or inherited: it "must not have a functional method declaration and a dotted method declaration with the same name".

At load, walk checks the overload sets, some `comprises` clauses, inherited abstract methods and `override` declarations. It lifts each object expression to the top level as an object, which takes the static parameters of an enclosing generic function, and checks it as an object.

### The messages about two declarations of one name

| Message | What walk found |
|---|---|
| "fails because their parameter lists have the same types" | The declared domains are equal: the No Duplicates Rule. |
| "fails the Return Type Rule" | The more specific declaration's return type does not fit the other's. |
| "fails the Meet Rule" | Neither is more specific, they do not exclude each other, and nothing covers the overlap. |
| "at least one pair of parameters must have excluding types" | The team's check: at one position, the two parameter types neither nest nor exclude, and one of them mentions a static parameter. |
| "are unrelated (neither subtype, excludes, nor equal) and no excluding pair is present" | The same, where neither mentions one. |
| "ambiguity in overlapping rest (...) parameters" | Only one of the two has a varargs parameter, as `v(xs: ZZ32...)` beside `v(p: (ZZ32, ZZ32))`. |
| "at their expansions to 0 arguments" | Two varargs declarations collide where each takes that number of arguments. |
| 'the top-level function is more specific than the functional method' | Such a function stands beside a trait of the same component. If another rule also refuses the pair, that rule's message comes. |

The message names the two declarations in an order that varies from run to run. On one core, the order is fixed for a given library, but a library edit can change it. The harness reads only that an `XXX` test fails. So a test, or a comparison of two runs, rests on the declarations and the refusal, and not on the order.

### By which check walk judges a pair

A pair of which neither is the more specific passes if declarations more specific than both together cover the overlap, with `comprises` clauses read. A generic declaration without a `where` clause covers every type within its bounds. A `comprises` clause speaks of values on both paths (P-60; `revival-changes.md`, "Traits and objects"). So a generic trait need not be listed where every type below it is below a listed type, as `Integral[\I\]` below `AnyIntegral`. And several declarations that together cover a meet serve the Meet Rule.

Walk checks these pairs by the overloading rules of `SKILL.md`, "Fortress as a language", on their declared domains (`revival-changes.md`, "Dispatch and overloading"): the No Duplicates Rule, the Meet Rule and the Return Type Rule.

- Two functions of which at least one is generic. A generic trait's or object's functional method without static parameters of its own counts as generic here.
- A function with static parameters of its own and one parameter of a type parameter's type, beside one without static parameters and with two or more parameters. Walk checks the generic one at the instance where the type parameter is the tuple of the other's parameter types. So it refuses `f[\T\](x: T): Box[\T\]` beside `f(a: ZZ32, b: ZZ32): Box[\ZZ32\]` by the Return Type Rule.
- Two top-level functions without static parameters, one with one parameter, the other with none, or with two or more. Walk takes the one parameter to hold the tuple of the other's parameters, as a call does. The tuple of no parameters is `()`. So it refuses `f(x: Any): String` beside `f(a: ZZ32, b: ZZ32): ZZ32` by the Return Type Rule.
- Two dotted methods of one name that an object, or a trait without static parameters, declares or inherits. Walk reads each method's receiver, the type that declares it, as an extra first parameter:
  - An object's own `m(x: Any)` beside an inherited `m(x: ZZ32)` or `m(a: ZZ32, b: ZZ32)`: walk refuses it by the Meet Rule.
  - A subtrait's `m(xs: ZZ32...)` beside an inherited `m(x: ZZ32, y: ZZ32)`, also in an object below the subtrait: walk loads it, because the varargs method's receiver makes it the more specific at two arguments.
  - `m(xs: ZZ32...)` beside an inherited `m(x: Any)` and an inherited `m(a: ZZ32, b: ZZ32)`: walk loads it, because it covers their overlap.
  - An object's own `m(x: Any): String` beside its own `m(a: ZZ32, b: ZZ32): ZZ32`: walk refuses it by the Return Type Rule. Where the two methods have no static parameters of their own, and one has one parameter and the other more, that parameter holds the tuple, as for functions.
  - A type's own method that leaves out a parameter type: it takes the type from the abstract declaration that it implements, and is not compared at `Any`.

Every other pair gets the team's check, also the instances of an explicit instantiation, and a pair with a varargs parameter, whose lists can differ in length.

**Varargs.** Walk reads a varargs declaration at its expansions, one for each number of arguments that it takes (F-641):

- `f(a: ZZ32, b: Any)`, `f(a: Any, b: ZZ32)` and `f(x: ZZ32...)` load, because the third covers the overlap of the first two.
- Two varargs declarations: walk compares them at their expansions to the fewest arguments that both take, and to one more.
- An object's own `m(x: Any): String` beside its own `m(a: ZZ32, b: ZZ32, xs: ZZ32...): ZZ32`: walk refuses it. Between two top-level functions or two dotted methods, without static parameters, the declaration beside a varargs one can have a single parameter. Walk then also takes that parameter to hold the tuple of each expansion's parameters. It checks the Return Type Rule and, for methods, the Meet Rule, and gives the rule's message.
- A parameter of a tuple type counts here as one parameter for each element, so the pair of `v` in the table gets the team's message.

Walk checks two lists of different lengths in no other case than these.

Walk checks a program's declarations of a name against the library's where the program declares the name two or more times. It also checks a trait's functional operator whose name the program declares only once.

**Exclusion over the whole tuple.** Where a declaration has static parameters, both paths read exclusion over the whole tuple of parameter types (P-152). By the exclusion rule, a value has at most one instance of a given generic type. So where both declarations name the same generic type at a position, a value of both domains makes the two static arguments equal. The domains exclude where these equalities cannot hold together, or where some position excludes at the instance that they force. For two examples, let `P[\T\] excludes { Q[\T\] }`:

- `o[\T\](x: P[\T\], b: Box[\T\])` beside `o[\T\](x: Q[\T\], b: Box[\T\])` is valid.
- `o[\T, U\](x: Q[\U\], b: Box[\T\])` beside the first `o` is refused on both paths, because its exclusion needs a static parameter that the equalities leave free: nothing ties `U` to `T`.

At the instance that the equalities force, walk reads two parameter types that still mention a static parameter as excluding only where no instances of the two can meet. It reads a self-typed trait's `self` as the checker's exclusion test does (`compiler.md`, "The checker's gaps", "Overloads:"). So it loads the library's generic `+` and `-` between an array and a number beside `AdditiveGroup`'s.

**Generic traits and objects.** Walk checks a trait or object with static parameters once, through a stand-in: one type for all its instances, with a symbolic type for each static parameter (`symbolicInstance` in `interpreter/evaluator/BuildEnvironments.java`). Through the stand-in, it does not check two functional methods whose parameter types mention a symbolic type. It makes no stand-in, and so checks nothing through one, for a declaration with an `opr` static parameter, or where its static parameters, `where` clause or `extends` clause raise an error at the symbolic types.

A trait or object with an `opr` static parameter can name a method by it, as `opr OP(self, y: ZZ32): ZZ32` in `trait Baz[\opr OP\]`. If the component does not instantiate `Baz`, `OP` can stand for any operator. Walk then checks the method beside each operator of the same form (infix, prefix or postfix) that the component declares, whatever its name.

### Where walk departs from the rules about overloads

It loads these, which the rules refuse:

- An invalid pair of methods in a generic type of which no object is made, as `which[\T extends Shape\](self, x: T): T` beside `which[\U extends Round\](self, x: U): Round` in the trait `Holds[\S\]`, where `Round` extends `Shape`: the Return Type Rule refuses it (ledger R-1269). So a test of such a pair has to make an object. A refusal at an instance stops the run there, with the rule's message. Walk checks the methods of a generic type so:
  - a generic object's own dotted methods without static parameters: through the stand-in, over every instance;
  - any other two methods of one name in a generic object: at the run's first instance of the object;
  - any two methods of one name in a generic trait: at the load of an object without static parameters that extends the trait, or at the run's first instance of a generic object that extends it.
- An invalid pair of the method of `Baz` above and the component's own `OTIMES`, if the component instantiates the trait, as in `object Qux extends Baz[\OTIMES\]`. Walk refuses the pair only when a call runs `OTIMES` on a `Qux` (ledger R-1642).
- `g[\T\](x: Box[\T\], y: ZZ32)` beside `g(x: Box[\ZZ32\], y: Any)`, which the Meet Rule refuses. The parameter-by-parameter check reads an object type over a static parameter as excluding a type that one of its instances is or extends (ledger R-788).
- A type that extends a self-typed trait `T[\A\]` and is not an `A` (`revival-changes.md`, "Traits and objects"). A call that both `T`'s operator and another declaration fit then runs one of them, without an ambiguity error (ledger R-893). Make each type that extends `T[\A\]` an `A`.
- A top-level function more specific than a functional method of `FortressLibrary`, with or without static parameters, where the program declares the name once. A call that both fit runs the method (ledger R-1425). The checker accepts it too. It refuses such a function beside the program's own trait: '… is more specific than the declaration of the functional method'.
- A function over `Index` beside one over a pair whose element types neither lie below `Index` nor exclude it, which the Meet Rule refuses (ledger R-806).
- A type that provides two functional symbolic operators, such as two `||`, that break the Meet Rule for Functional Methods (`Specification/advanced/overloading.tex`). The checker refuses the pair (ledger R-611). Two that are named by an identifier or by a word, as `MAX`, walk refuses.
- Beside a generic declaration, one without static parameters that writes no return type and whose parameter types are object types, as the number types other than `QQ` are: `pick[\T extends Number\](a: T): ZZ32 = 1` beside `pick(a: NN32) = "two"`. Walk does not judge it by the Return Type Rule (ledger R-1044). Write the return type.
- `f(x: Number): ZZ32` beside `f(x: ZZ64): String`, which the checker refuses. Walk reads two parameter lists as excluding where, in one of them, every parameter at which the two differ is an object type, even an object below the other list's type there (ledger R-697).
- A pair that breaks the Return Type Rule over an arrow type, as `ident[\T\](x: T): T` beside `ident(x: Circle -> Circle): (Circle -> Circle)`: a function of type `Any -> Circle` is also a `Circle -> Circle`, and at that instance the generic one returns `Any -> Circle`. The checker refuses the pair (ledger R-1049).

It refuses these, which the rules accept:

- Two generic functional methods whose declared domains lie one inside the other, in a type without static parameters (ledger R-779).
- A pair whose overlap it finds only through an instance of a supertype, also where a third declaration covers the overlap (ledger R-539).
- Overloads on two instantiations of one generic type, as `g(b: Tg[\3\])` beside `g(b: Tg[\4\])` (ledger R-416).
- A pair that excludes only over the whole tuple, where one declaration has a `where` clause of its own: walk does not read the clause there (ledger R-787).
- A pair of a generic function and a functional method of a trait `T`, where `T` is self-typed only through another self-typed trait that it extends, or where the method has static parameters of its own (ledger R-999, R-1221).
- A pair over a program's own trait that comprises one object, as `pickFirst[\T extends Number\](a: T, b: T): T` beside `pickFirst(a: Mine, b: Mine): Mine`, where `Mine` extends `Number` and comprises one object: walk reads no `comprises` clause for the Return Type Rule.

### What else walk refuses at load

- An overloaded function with one parameter of type `T`, where `T extends Any` is written: `f[\T extends Any\](x: T)`. Leave the bound out: `Any` is the bound then too.
- An extender that a `comprises` clause of the program's main component, the one that the command names, does not allow. Walk does not yet check the library's clauses, another component's clauses or an object expression's clauses. Where a listed type names a bounded type `where`-clause variable, as `NBox[\E\]` in `comprises { NBox[\E\] } where [\E extends Number\]`, walk ignores the variable's bound, and runs `NBox[\String\]` (ledger R-754). In another declaration's bound, it takes a name equal to the variable's as the variable (ledger R-778).
- A trait whose `comprises` clause lists a type at a `where`-clause variable, as `E` in `AnyList`, where a member's declared type names the variable: "Missing type E" (ledger R-755).
- An object or object expression without static parameters that inherits an abstract method and does not define it. On both paths, bodies define it if they are at or below its parameter types and together cover them, with `comprises` clauses read (P-147). Walk also refuses these:
  - where its search for a cover does not settle: at a cycle of `comprises` clauses, at a symbolic type, or beyond 10,000 steps or 4,096 combinations of listed types;
  - a valid object whose one body for the method has a static parameter of its own (ledger R-728).
- A declaration with the modifier `override`, in a trait, object or object expression, that overrides no declaration that its type's immediate supertraits provide:
  - An `override` at an inherited declaration's own parameter types overrides nothing. But at an instance of a generic trait above a declared object, equal parameter types count as overridden.
  - Where both write a return type, the `override`'s must be a subtype of the overridden declaration's.
  - Walk does not read all the bounds of the static parameters in an object expression, which takes them from the function around it, and in a generic trait or object that extends a type under a `where` clause. There, it does not refuse an `override` if the inherited declaration's parameter types mention a static parameter and differ from the `override`'s.
- A binding by `builtinPrimitive` that walk cannot carry ("Natives").

Of the apis that a component exports, walk compares only the type aliases. Both paths compare these before the checker (`library.md`, "The api and its component", gives the messages). A component that leaves out another api member, or declares it at another header, loads and runs under walk. The compiled export check refuses it (ledger R-841).

When walk makes an instance of a generic type, it checks the size conditions of the type's members at that instance (`compiler.md` defines a size condition). A member whose condition fails is missing from the instance, as if it were not declared. A call of such a functional method on the instance fails as when no declaration matches. If the type's own size condition fails, walk refuses to make the instance: "does not meet the where clause of Word: 9 <= 4."

`tests-writing.md`, "A refusal at load", says how a test names a refusal.

## Natives

The library binds each of walk's natives by a declaration whose body is `builtinPrimitive("…")`. The string names one of these:

- A glue class, as `com.sun.fortress.interpreter.glue.prim.X`, in `interpreter/glue/prim/`. A glue class takes walk's `FValue` objects, so the compiled path cannot use it.
- A helper: a public static method of a class under `nativeHelpers/`, as `com.sun.fortress.nativeHelpers.simpleIntArith.<method>`. `interpreter/glue/StaticNativeApp.java` calls it by reflection, with a method's `self` first. The compiled path calls it too (`compiler.md`, "Natives"). Most bindings name a helper. The others name a glue class. F-32 counts both kinds (`records.md`, "Reading the record").

Walk carries each declared type of a helper's binding in one Java type:

| Declared type | Java type | Where |
|---|---|---|
| `ZZ8`, `ZZ16`, `ZZ32`, `NN8`, `NN16`, `NN32`, `Char` | `int` | anywhere |
| `ZZ64`, `NN64` | `long` | anywhere |
| `RR64`; `RR32` | `double`; `float` | anywhere |
| `Boolean` | `boolean` | anywhere |
| `ZZ` | `BigInteger` | anywhere |
| `FlatString` | `String` | anywhere, but as `self` only if it is the library's own |
| `JavaString` | `String` | not as `self` |
| `String` | `String` | as `self` or as the result, and with the trap below |
| `()` | `void` | as the result |
| `JavaBufferedWriter`, `JavaBufferedReader`, the library's writer and reader traits | `FortressBufferedWriter`, `FortressBufferedReader` in `compiler/runtimeValues/`, which the checker reads back as the two traits | anywhere |

`self` is carried by the type that declares the method.

A program can give its own type the name `FlatString` or `JavaString`, since neither is a type of `FortressLibrary`. Walk tells the library's `FlatString` by the component that declares it, so a program's own type of either name carries no `self`. But walk carries a parameter declared at such a type in `String`, by the type's name alone, and does not refuse the binding. The native then receives the name of the type, not the value's text (ledger R-877). Give a program's own type another name.

Walk refuses a helper's binding at load in these cases. The message names the string, and contains the words below, which a `load_exception_contains` key can match:

- The class or the method does not exist: 'not found' or 'names no static method of'.
- The result type, or a parameter type other than `self`'s, is not carried by the table above: 'no Java type carries the declared'.
- The binding is in a method of a type whose `self` walk does not carry, as a program's own object: 'no Java type carries T, the type of self.', with the type's name as T. Match ', the type of self.' to tell it from the refusal above.
- No method of that name, or more than one, has exactly the Java types of the table above, with `self`'s first in a method: 'has no overload that fits the declaration's types', or 'overloads that fit'.

The check has two gaps:

- Walk checks the binding of a dotted method of a generic trait or object only when the program makes an instance, at run time. So a program that makes no instance loads. One that makes an instance stops there with the same message, as an `InterpreterBug` (ledger R-864). So only a program that makes an instance shows whether walk accepts such a binding.
- Walk reads the type that declares the method, not the type of the value. So a program's object that extends `JavaBufferedWriter` loads. A call of its inherited native method then stops with 'No Java FortressBufferedWriter carries' and the object's name (ledger R-928). Extend `WriteStream`, the library's trait of an output stream (`Library/Stream.fsi`), instead.

**The trap of `String`.** A glue class bound over `String`, and a helper bound in a method of `String` as `self`, receive the wrong text for a `CatString`: the name of the type, not its characters (ledger R-846). `||` builds a `CatString` when the joined string is longer than `maxLeafSize`, 32 characters by default. A `||` of string literals folds into one literal, a `FlatString`, so a test that needs a `CatString` joins a literal with a variable. Bind such a native over `FlatString`. Beside it, write an overload over `String` that is a `typecase` on `s.asFlatString`: its `FlatString` arm calls the native, and its `String` arm calls `fail`. `printlnWithThread` has this form (`Library/FortressLibrary.fss:4919-4923`). In a method of `String`, call that overload with `self`.

`x.ilkName` gives the name of the run-time type of `x` as a string. Under walk, `"Hello".ilkName` is `String`, not `FlatString`, and the `ilkName` of a `Ratio` is `QQ` (`interpreter/glue/prim/ObjectPrims.java`; `tests/StringIlkWalk.fss`). That is the rule. The compiled path under the one library gives the same names (`one_library_tests/ObjectIlkAtTraitOneLibrary.fss`).

An `import java` written in a `.fss` file is wired under walk but unfinished, and no test uses it. So bind a native by `builtinPrimitive`. The compiled path's generated `import java` (`compiler.md`, "Natives") is not this one.

A glue class raises a Fortress exception that a `catch` sees by throwing a `FortressError` that holds the exception's object. `ZZ32.overflow()` in `interpreter/glue/prim/ZZ32.java` makes one, and its callers throw it:

    FObject f = (FObject) Driver.getFortressLibrary().getRootValue(WellKnownNames.integerOverflowException);
    return new FortressError(f);

A helper runs on both paths, so it raises an exception as compiled code does: `throw Utility.makeFortressException("DivisionByZero")` (`compiler/runtimeValues/Utility.java`). A message can follow as a second argument, as in `nativeHelpers/runtime.java:53`, which raises `FailCalled`. The string is the exception's simple name, and `compiler/runtimeValues/LibraryNames.java` maps it to the class of the compiled library in use (`compiler.md`, "The compiler's prelude, until the switch-over"). Under walk, no class of a compiled library loads, and `StaticNativeApp` raises the interpreter's library's object of the same name in its place, without the message. So raise from a helper only an exception that both libraries declare as an object, as `DivisionByZero`, `IntegerOverflow` and `FailCalled`. `DIV`, `REM` and `MOD` by zero on `ZZ32`, `ZZ64`, `ZZ`, `NN32` and `NN64` raise `DivisionByZero` in this way, on both paths. So no division, remainder or modulus by zero on these types ends the run. A `catch` sees no other Java exception, so any other Java exception of a native, a glue class's included, ends the run.

## Running a program

    bin/fortress P.fss

**Walk's speed decides nothing, so no work goes into it.** Walk is there to be right, as a debug build is in Swift, and the speed of Fortress is judged on the compiled path (P-29). When a run is slow, it seems natural to time it, to set the old code beside the new, or to make a hot spot faster. No decision rests on that. One thing counts: a program that runs clearly slower than at the last landing shows a fault of a change, and that is found and mended (P-30). The check of the model program at each landing looks for it, so your own work times nothing.

- If the run stops on an error, it prints the error and the Fortress stack under `Context:`. The hint below them names `-debug interpreter`, which shows nothing more. To see the Java stack too, run `bin/fortress -debug stacktrace P.fss`.
- A small program takes about 8 s with cold caches, and about 4 s with warm caches.
- To check a build, run `bin/fortress explorations/claude_demo.fss`. It prints `SUM[i <- 1#100] i = 5050` among its lines, and exits 0. `ProjectFortress/hello.fss` runs only on the compiled path.
- Your setup (`build-and-caches.md`, "Setting up each call") sets `FORTRESS_THREADS`, the size of the pool, to 1 (`SKILL.md`, "Parallelism and mutable state"). If it is unset, the pool has half the CPUs.

**What passes in your shell can die for a user, whose heap is a sixteenth of yours.** So when your change makes large values, or when you write that something fails for lack of memory, run it at the user's heap too. A test of the integers once passed at the two larger heaps, through two rounds of repair. At 256 MB it died, because a shift built a number of 268 MB before it looked whether the result fits.

If `JAVA_FLAGS` is not set, `bin/fortress` uses `-Xmx256m -Xss32m`, but `bin/fortress run` a heap of 1536 MB. Your setup gives a 4 GB heap, and the test harness uses 768 MB. Under walk, a test can pass at two of its three heaps and die at the third. `JAVA_FLAGS="-Xmx256m -Xss32m -Djava.io.tmpdir=$PWD/tmp"` gives a run at 256 MB, the smallest.

## The model program

Three versions of microGPT show what Fortress is meant to look like:

- C4, the flat program: `explorations/run-c4/src/MicroGptFlat.fss`. Its quick check is `MicroGptFlatQuick.fss` beside it.
- The APL program: `explorations/apl/mg/MicroGptApl.fss`, with `MicroGptAplQuick.fss` beside it.
- C5: `explorations/run-c5/fable/src/MicroGpt.fss`, with `explorations/run-c5/fable/check/MicroGptQuick.fss`.

A program's vocabulary is the array operations that it declares outside the library: C4's `FlatArrays.fss` and C5's `explorations/run-c5/fable/lib/`.

**The model's text stays, and the vocabulary is repaired around it (P-87).** A repair once turned a `+` of the model into the call `planeSum(mask, x)`, to pass an overload check. That is not Fortress any more. So when a line of the model would have to change to get past a check or a limit, look first whether the refusal is right at all. Then look for the repair in the vocabulary, or in the library if other programs need it too. If a line does have to change, the curator sees the old and the new one before the change is built, so your report brings them as a decision not taken. The loaders that read the weight files, `FlatData.fss` and `FlatData2.fss`, are no notation: mend them yourself, and report how and why.

**Whoever lands the work checks the model, once, on the tree that lands.** Your own change is shown by your own tests, so you run the check only if your brief asks for it. The quick checks make two passes and compare them with reference values. That shows that the mathematics still holds, and that no change of the library broke it. More passes show the same and take many minutes.

microGPT runs under walk, and on the compiled path against the one library (F-491). The gate runs the three quick checks on the compiled path only. The check of the model under walk is your tree's `explorations/coordinator/tools/mg-run.sh <work-dir> <label> [threads]`. `<work-dir>` is a folder under your tree's `tmp/`, and `threads` sets `FORTRESS_THREADS`, 1 by default. The script runs the three quick checks one after another. Run it detached, as `session.md`, "Long commands", says.

- `MicroGptFlatQuick.fss` compares C4 with the reference values.
- `MicroGptAplQuick.fss` compares the APL program with the reference values.
- `MicroGptQuick.fss` compares C5 with C4, which it runs on the same inputs in the same run, and with the reference values.

Each check starts from an empty private cache and writes `<work-dir>/<name>.txt`. A check passed if its `VERDICT:` line ends with `-- ALL PASS` and its last line starts with `rc=0`. The script exits 0 only if all three checks passed. So nobody has to compare the printed numbers again.

That last line is the check's time line. It gives the check's time and host, then the time line of the same check at the last landing. Whoever lands reads it: each program should run about as fast as at the last landing, and all three in less than two minutes (P-30). Two hosts of one CPU model can differ in speed (the `cloud-container` skill, its machine part), so their ratio shows a regression only roughly. The script gives the ratio only if both lines name the same CPU model and thread count. For a landing that looks slower, set the environment variable `MG_BASE` to the path of a built tree, such as the batch's base build. The script then runs each of that tree's checks just before your own. The run takes about twice as long. Your time line then also gives the base's time on the same host, and the ratio.

The word `full`, for a brief that asks for them, runs the full checks: for C4 and the APL program, `MicroGptFlatCheck.fss` and `MicroGptAplCheck.fss`. C5 has no full check, so the script runs `MicroGptQuick.fss`. The script stops each check after 90 minutes. A full run takes far longer than the quick checks.

The compiled check is `mg-compiled.sh <work-dir> <label> [threads]`, beside `mg-run.sh`. It compiles the three quick checks on the one library and runs them. It takes no `full`. Run it detached too. It writes the same files as `mg-run.sh`, so give it a `<work-dir>` of its own. Its time line also stands beside the last landing's. It has no `step2`, the time of one training step: in so short a run the JVM still warms up, so a step's time tells nothing (F-488).

If you want to compare the check's time with another, give the script a new `<work-dir>` whose parent holds no `onelib-jars`. It uses the compiled one library in `<work-dir>/../onelib-jars`, or else in `<work-dir>/onelib-jars`. If neither holds it, the script first compiles it there, for up to about 8 minutes. It never compiles a finished `onelib-jars` again, but links each check in a copy of it. After an edit of the library, that link compiles again the components that the check uses and that the edit reaches, and after an edit of the compiler every component that the check uses. The verdict is still right, but the time is longer.
