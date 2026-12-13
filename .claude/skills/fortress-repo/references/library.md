# The library

The library is `Library/` and `ProjectFortress/LibraryBuiltin/`, without the compiler's own files there:

- In `Library/`: the interpreter's prelude, `FortressLibrary.fss` and `.fsi`, and its other components. The compiler's `CompilerLibrary`, `CompilerAlgebra` and `CompilerSystem` are not part of it. `FortressAst.fss` and `.fsi` are generated from `ProjectFortress/astgen/Fortress.ast`: edit that file, never these two.
- In `ProjectFortress/LibraryBuiltin/`: `FortressBuiltin`, `NativeArray` and the rest. The compiler's `CompilerBuiltin` is not part of it.
- `LibraryBuiltin/AnyType`, the top type, belongs to both libraries. After an edit to it, also take the compiled path's step (`build-and-caches.md`, "After an edit of the library").
- `Library/incomplete/` is not on the source path (`default_repository/configuration`), so no program can import what it declares. Nothing that the suites or the model program run imports `Library/GeneratorLibrary.fss` either. Before you cite a declaration as the library's way, check that a running program can reach it.

## How loops and reductions call the library

The desugarer, which both paths share, turns these forms into calls of the library:

- `for x <- g do b end` becomes `g.loop(fn x => b)`, a call of the generator's `loop` method. Each further generator nests one more `loop` call inside.
- `while x <- e do b end` becomes `while __whileCond(e, fn x => b) do end`. `if x <- e then ... end` becomes a call of `__cond`.
- A comprehension or a big operator, such as `SUM`, becomes a call of `__bigOperator`, whose argument calls `__generate` on each generator. So does a big operator inside another: no desugaring calls the library's `__bigOperator2`.

These functions work on the library's generators and reductions: `trait Generator` and `trait Reduction` in `FortressLibrary.fsi`, and `RangeInternals.fss` for ranges. `FortressLibrary.fss` also defines `__loop`, but no desugaring calls it. So a failure inside a loop or a reduction is most often in the library's code, and its fix is a library edit.

These calls name library functions, but they give none of them a speed or a proof. Every generator, a program's own included, answers them by the same rule. They are therefore no precedent for a fast path of one library function, which P-190 rules out.

## The curator's decisions on the library

- Scalar ranges are over `ZZ32` only. A range over another integer type is a static error, and walk stops when it builds one. Write a wider counter as a `ZZ32` loop that widens its index.
- `ZZ32` and numerals convert into `RR64` implicitly. `ZZ64` converts into `RR64` only explicitly, by its getter `x.asRR64`.
- A program's own number type takes a numeral through a numeral coercion (`revival-changes.md`, "Numbers"). For example, `value object Byte(b: ZZ32)` declares `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v < 256 }`, with the body `Byte(v)`. With a radix point, the coercion is `coerce[\nat n, nat m, nat r, nat v\](x: RadixPointNumeral[\n, m, r, v\])`. The checker refuses `300` statically: 'The numeral 300 does not meet the where clause of the coercion to Byte.' Walk refuses it when the binding runs. The coercion gives one value for each place where the numeral is written (P-176). Walk computes it at the place's first run. The compiled path computes it when the class loads. Where the place's type names a type parameter, it does so at the place's first run at each instantiation (`compiler.md`, "What the code generator does"). At a program's own number type, the factories `array1` and `array2` give a plain array, not a `Vector` or a `Matrix`.
- For arithmetic that wraps on overflow, use the wrapping operators ∔ `DOTPLUS`, ∸ `DOTMINUS` and ⨰ `DOTTIMES`. Parenthesise every such expression fully, because their precedence is stated only among themselves.
- `SUM` and `PROD` are generic over `AdditiveGroup` and `MultiplicativeRing`. The element type is written before the generators, as in `SUM[\ZZ32\][j <- 0#n] f(j)`. In the library, write it, as its own sites do. For a call without it, the checker takes the reduction's expected type, or else its body's type. `SUM`, `PROD`, `BIG MAX` and `BIG MIN` have a bound that names their parameter. For another reduction, the checker takes its bound, or the expected type where the bound does not fit. Walk runs such a call at its value's declared type, or else at the join of its elements' run-time types. If the join is outside the reduction's bound, each `+` runs at its operands' types. An element that does not convert to the instance stops in `__bigOperator`, "body param 1". The checker gives a call's argument an expected type only where the call fails without one. So as a call's argument, a reduction sums in its body's type on both paths. Write both static arguments of `BIG MIN_MAX`, as `BIG MIN_MAX[\ZZ32, ZZ32\][j <- 0#3] pr(j)`: the checker infers only one (ledger R-1007). An empty `SUM` with no static argument written and no declared type gives the integer 0, and an empty `PROD` the integer 1, whatever the body's type (ledger R-716). Where the static argument, written or taken from that declared type, is not a number type, such as a user group, an empty or filtered `SUM` ends in `CastError` (ledger R-436).
- An indexed type's index parameter is bounded by `Index` (`revival-changes.md`, "Traits and objects"). `Range` excludes `Index`. `Index` extends only `Any`, so a tuple of `Index` types is an `Index` but no `Object`. The empty tuple `()` is no `Index`. A function over `Index` and one over a tuple of `Index` types do not exclude each other. `BoundedRange[\I\]` cannot take the bound, because the open range `(:)` stays a range over `Any` (P-56). So its `atMost(n: I): FullRange[\I\]` has the condition `where { I extends Index }`, which each call must meet (`Library/FortressLibrary.fsi`). A type whose static parameter is a range's index type takes the bound too, as `UniformDistribution[\T extends Index\]` over a `FullRange[\T\]` (`Library/Random.fsi`).
- An array's `fill` takes a value, and its `tabulate` a function of the index: `array[\ZZ32\](4).fill(0)`, `array[\ZZ32\](4).tabulate(fn (i:ZZ32):ZZ32 => 10 i)`. The factories that take a function are `tabulatedArray1` to `tabulatedArray3` and `tabulatedVector`.
- Pairs and triples are ordered by `<`, `<=`, `>`, `>=` and `CMP` only where each element type extends `StandardPartialOrder`. Walk refuses another element type at the call, also where earlier elements decide, as `(1,()) < (2,())`. Where the deciding elements compare `Unordered`, the answer is `false`, or `Unordered` for `CMP`. The checker orders a `List[\E\]` only where `E extends StandardTotalOrder[\E\]` (P-154). So a list of `RR64` has no order there. A list's `=` is element by element. Walk departs in one way: it orders every list (ledger R-774).

## Designing a change

- Put into this library a general declaration that a program had to write for itself. The plainest case is an operation that the library has for one number type, array rank or sibling trait and lacks for another. A declaration of the program's own domain stays in the program. Move a declaration out of the model program only if your brief asks: the move changes model lines.
- Fix a gap in the library, not by a workaround in the program that meets it. Take the design from the library's practice as well as from the specification's text. If the two disagree, do as `specification.md`, "When the text and an implementation disagree", says.
- If a rule of the language or the checker refuses the way that you want, find how the library writes that kind of thing, and do the same. The checker's refusals of this library reach you through your brief, or through a run of the count stage (`compiler.md`): by default, `fortress typecheck` checks against the compiler's prelude.
- When you add a method, make it dotted or functional as its family in the library does. If the family shows no practice, follow the team's unfinished collection design (`Library/incomplete/Collection.fss`): an updater, a getter or a setter, indexing included, is dotted, and every other method is functional.
- A new functional method reserves its name: the phase that binds names then refuses each program that names a variable or a parameter after it.
- A `fail` without a static argument has the result type `Any`. Where it must have a type, write the static argument, as `strToInt` calls `fail[\ZZ32\]`.
- A dotted method shadows a top-level function of the same name (`overloading.tex`, "Principles of Overloading").
- In an api, declare each top-level function and each member of a trait or object at the header that the component gives it. A function's header is its name, its static parameters with their bounds, its modifiers, its `throws` clause, its parameters' modifiers and types, and its return type. A function's parameters' names and a `where` clause do not count, but each static parameter's name counts (ledger R-836). An object's value parameters, as `z` in `object Np(z: ZZ32)`, are the parameters of its constructor, and also its fields. Give them the api's names (the export check, below). In the cases below, change the component's header to the api's, not the api's to the component's. The examples are in `Library/FortressLibrary.fsi` and `.fss`.
  - The member's body already answers the api's type. `RR64`'s `opr |\self/|`, `opr |/self\|` and `truncate` answer `ZZ64`, because their natives answer `ZZ64` (`Library/FortressLibrary.fss:540-547`).
  - The api cannot name the component's type. `Array2`'s and `Array3`'s `bounds` and `zeroIndices` answered types of `RangeInternals`, which depends on this api. They now answer the api's `CompactFullRange` types, which those types extend.
  - The api's type is wider, and the overrides and bodies use only that type. `DelegatedIndexed`'s `generator` answers the api's `Generator[\E\]`, as `FlatString`'s override does.

  In the api, write `abstract` on each member that the component leaves without a body.
- The compiled checker's export check matches each api member with a component member of the same name and header. It matches these members in these ways:
  - A field, as `x: ZZ32` in an api's trait: by a component field of its name, its type and its modifiers other than `var`. Unless the field is `hidden`, the modifier that gives it no getter, a component getter of its name and type matches it too. Where the field is `var` or `settable`, the modifier that gives it a setter, the getter matches it only with a setter of its name.
  - An object's value parameter: by its name, its position in the parameter list, its type and its modifiers other than `var`.
  - A getter written `abstract`, as `abstract getter one(): T`: by a component getter at its header, or by a component field of its name and type that is neither `hidden` nor `private`. A `hidden` field has no getter.
  - Another member written `abstract`: by a component member at the api's header, with a body or without one.

  Each entry of the check's error names a trait or object and only its first member that differs. After you fix that member, check again to see the next. These steps run the check:
  - For a component of a compiled program or test: `fortress compile`.
  - For the one library's `FortressLibrary` component: the count stage (`compiler.md`, "The checker's time").
  - For the other thirteen components that the gate's distance stage checks: that stage. When a rung needs it, the brief gives its command.
  - For any of the fourteen, which `one_library_tests/OneLibraryComponents.test` names in its `tests` key, also `ant testOneLibrary`. Its `OneLibraryComponents.test` compiles them, so it also fails on a declaration that the code generator refuses.
  - For another component of the one library: no step, until the switch-over.
- A new overload can make walk refuse every program at load (`interpreter.md`, "What walk checks").
- Write a new native as a public static method of a class under `nativeHelpers/`, and bind it with `builtinPrimitive("com.sun.fortress.nativeHelpers.Class.method")`. Both paths run it. Give it the Java types that carry the declared types (`interpreter.md`, "Natives"). Write a glue class under `interpreter/glue/prim/`, which only walk runs, only where no Java type carries a declared type, as for the bindings in `Library/Reflect.fss`. A native is an edit of Java: rebuild (`build-and-caches.md`, "Two layers of code"), and test it on both paths (`compiler.md`, "Natives").
- Check microGPT under walk as `interpreter.md`, "The model program", says.

## Editing

A comment after a declaration that ends in an expression or a type becomes part of that declaration's source span. It also becomes part of the unambiguous name made from the span. So a comment-only edit changes the syntax tree. Before you compare parse trees or diagnostics across such an edit, map their positions back to the lines before the edit. Three removed scripts did this: `parse-compare.sh`, `ast-compare.py` and `remap-lines.py`. Print one with `git show ab067d9b6^:explorations/compile-ladder/rung-library-comments/<name>`.
