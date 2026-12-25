# The library

The library is `Library/` and `ProjectFortress/LibraryBuiltin/`, without the compiler's own files there:

- In `Library/`: `FortressLibrary.fss` and `.fsi`, the component that every program imports without naming it, and other components. The compiler's `CompilerLibrary`, `CompilerAlgebra` and `CompilerSystem` are not part of it. `FortressAst.fss` and `.fsi` are generated from `ProjectFortress/astgen/Fortress.ast`: edit that file, never these two.
- In `ProjectFortress/LibraryBuiltin/`: `FortressBuiltin`, `NativeArray` and the rest. The compiler's `CompilerBuiltin` is not part of it.
- `LibraryBuiltin/AnyType`, the top type, belongs to both libraries. After an edit to it, also take the compiled path's step (`build-and-caches.md`, "After an edit").
- `Library/incomplete/` is not on the source path (`default_repository/configuration`), so no program can import what it declares. Nothing that the suites or the model program run imports `Library/GeneratorLibrary.fss` either. Both look alive in a search, but they show what the team meant to do, and not what works.

## How loops and reductions call the library

The desugarer, which both paths share, turns these forms into calls of the library:

- `for x <- g do b end` becomes `g.loop(fn x => b)`, a call of the generator's `loop` method. Each further generator nests one more `loop` call inside.
- `while x <- e do b end` becomes `while __whileCond(e, fn x => b) do end`. `if x <- e then ... end` becomes a call of `__cond`.
- A comprehension or a big operator, such as `SUM`, becomes a call of `__bigOperator`, whose argument calls `__generate` on each generator. So does a big operator inside another: no desugaring calls the library's `__bigOperator2`.

These functions work on the library's generators and reductions: `trait Generator` and `trait Reduction` in `FortressLibrary.fsi`, and `RangeInternals.fss` for ranges. `FortressLibrary.fss` also defines `__loop`, but no desugaring calls it. So a failure inside a loop or a reduction is most often in the library's code, and its fix is a library edit.

These calls name library functions, but nothing in the checker, the code generator or the class loader treats those functions specially, and a program's own generator is called through the same methods as the library's. So they are no precedent for code that names one library function to make it faster or to trust it, which P-190 rules out.

## The curator's decisions on the library

- Scalar ranges are over `ZZ32` only. A range over another integer type is a static error, and walk stops when it builds one. Write a wider counter as a `ZZ32` loop that widens its index.
- `ZZ8`, `ZZ16`, `ZZ32`, `NN8`, `NN16`, `RR32` and numerals convert into `RR64` implicitly. `NN32`, `NN64`, `ZZ64`, `ZZ` and `QQ` convert into `RR64` only explicitly, by the getter `x.asRR64`. `NN32` has no coercion, though each of its values is exact in `RR64`. With one, a call on a `ZZ32` and an `NN32` would tie between `ZZ64` and `RR64`.
- The 8- and 16-bit integer types are `ZZ8`, `ZZ16`, `NN8` and `NN16`. Each coerces into each integer type that holds its every value, and into `QQ`, but not into `RR32`. Each of the nine integer types has a checked getter into each of them, as `x.asZZ8`. The four have no low-bits function. Each has one `bitsAs` getter, which keeps the bits at its own width in the type of the other sign, as `x.bitsAsNN8` for a `ZZ8`. At these element types, as at the library's other number types, the factories `array1` and `array2` give a `Vector` and a `Matrix`.
- A program's own number type takes a numeral through a numeral coercion (`revival-changes.md`, "Numbers"). For example, `value object Byte(b: ZZ32)` declares `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v < 256 }`, with the body `Byte(v)`. With a radix point, the coercion is `coerce[\nat n, nat m, nat r, nat v\](x: RadixPointNumeral[\n, m, r, v\])`. The checker refuses `300` statically: 'The numeral 300 does not meet the where clause of the coercion to Byte.' Walk refuses it when the binding runs. The coercion gives one value for each place where the numeral is written (P-176). Walk computes it at the place's first run. The compiled path computes it before `run()` in the program's own component, and at the component's first use in an imported one. Where the place's type names a type parameter, it does so at the place's first run at each instantiation (`compiler.md`, "What the code generator does"). At a program's own number type, the factories `array1` and `array2` give a plain array, not a `Vector` or a `Matrix`.
- For arithmetic that wraps on overflow, use the wrapping operators ∔ `DOTPLUS`, ∸ `DOTMINUS` and ⨰ `DOTTIMES`. Parenthesise every such expression fully, because their precedence is stated only among themselves.
- `SUM` and `PROD` are generic over `AdditiveGroup` and `MultiplicativeRing`. Inside the library, write the element type before the generators, as its own sites do: `SUM[\ZZ32\][j <- 0#n] f(j)`. Where it is left out, the checker takes the reduction's expected type, or else its body's type. That holds for `SUM`, `PROD`, `BIG MAX` and `BIG MIN`, whose bound names their parameter. For another reduction, the checker takes its bound, or the expected type where the bound does not fit. Walk runs a reduction or a comprehension without static arguments at the type declared for its value: a local variable's type, or a top-level or local function's return type. Without one, it uses the join, the least common supertype, of its elements' run-time types. If the join is outside the reduction's bound, each `+` runs at its operands' types. An element that does not convert to the instance stops in `__bigOperator`, "body param 1". The checker gives a call's argument an expected type only where the call fails without one. So as a call's argument, a reduction sums in its body's type on both paths.
- An indexed type's index parameter is bounded by `Index` (`revival-changes.md`, "Traits and objects"). `Range` excludes `Index`. `Index` extends only `Any`, so a tuple of `Index` types is an `Index` but no `Object`. The empty tuple `()` is no `Index`. A function over `Index` and one over a tuple of `Index` types do not exclude each other. `BoundedRange[\I\]` cannot take the bound, because the open range `(:)` stays a range over `Any` (P-56). So its `atMost(n: I): FullRange[\I\]` has the condition `where { I extends Index }`, which each call must meet (`Library/FortressLibrary.fsi`). A type whose static parameter is a range's index type takes the bound too, as `UniformDistribution[\T extends Index\]` over a `FullRange[\T\]` (`Library/Random.fsi`).
- An array's `fill` takes a value, and its `tabulate` a function of the index: `array[\ZZ32\](4).fill(0)`, `array[\ZZ32\](4).tabulate(fn (i:ZZ32):ZZ32 => 10 i)`. The factories that take a function are `tabulatedArray1` to `tabulatedArray3` and `tabulatedVector`.
- Pairs and triples are ordered by `<`, `<=`, `>`, `>=` and `CMP` only where each element type extends `StandardPartialOrder`. Walk refuses another element type at the call, also where earlier elements decide, as `(1,()) < (2,())`. Where the deciding elements compare `Unordered`, the answer is `false`, or `Unordered` for `CMP`. The checker orders a `List[\E\]` only where `E extends StandardTotalOrder[\E\]` (P-154). So a list of `RR64` has no order there. A list's `=` is element by element.

Here the paths fall short today. Nobody decided this:

- The checker infers only one static argument of `BIG MIN_MAX` (ledger R-1007). Write both, as `BIG MIN_MAX[\ZZ32, ZZ32\][j <- 0#3] pr(j)`.
- An empty `SUM` with no static argument written and no declared type gives the integer 0, and an empty `PROD` the integer 1, whatever the body's type (ledger R-716).
- A `SUM` or `PROD` at a type that the program declares, such as its own number type, ends in `CastError` on both paths, with terms or with none. The type is the static argument, written or taken from the value's declared type (ledger R-436).
- Walk orders every list (ledger R-774).

## Designing a change

**Look how the library does this kind of thing, before you design your own.** Most problems of a new piece have been solved in it once, for another type, another rank or a sibling. The specification says what is allowed, and the library shows what the team did with it. The model's diagonal matrix, for example, extends `Matrix` and overrides one method, `mul`, which the library's matrix product calls (P-88). So it gets its own product without a new operator.

The look helps most when a rule of the checker has just refused your idea, since a sibling often has a form that passes. Take it from one of the fourteen components that the checker accepts, which the `tests` key of `one_library_tests/OneLibraryComponents.test` names. Others, such as `Map` and `Set`, still hold forms that it refuses.

The library's practice says how the library is extended. It does not choose between two designs of the team's for the language: there the later decision wins (P-26), and `revival-changes.md` says where that is settled. If the practice and the specification's text disagree, `specification.md`, "When the text and an implementation disagree", covers it.

**Put into the library what the next program will need too.** By P-27, a declaration that a program had to write for itself goes into this library if, on reasonable judgement, it is no extension of the program's own domain. So the question is whether another program would have to write it again, and not whether microGPT needs it. The plainest case is an operation that the library has for one number type, array rank or sibling trait and lacks for another. If it is not what you were sent for, your report names it.

**This library is to serve both paths, and walk sees little of what the checker refuses.** So an edit that runs well under walk is only half tried. The run of the compiled checker belongs to it:

- For any of the fourteen components: `OneLibraryComponents.test`, through `junit.sh` (`tests-running.md`, "Compiled tests"). It compiles them, so it also fails on a declaration that the code generator refuses.
- For the `FortressLibrary` component and the apis that it imports, also the count stage (`compiler.md`, "The count stage"). For all fourteen, the distance stage, which the gate runs.
- For a component of a compiled program or test: `fortress compile`.
- For another component of the one library: no step, until the switch-over.

By default, `fortress typecheck` checks against the compiler's prelude, and so shows nothing about this library.

**A native is for what the language cannot express,** such as arithmetic on machine numbers, input and output, or the clock. It is never there to make code faster that Fortress can express (P-190). Write a new one as a public static method of a class under `nativeHelpers/`, and bind it with `builtinPrimitive("com.sun.fortress.nativeHelpers.Class.method")`. Both paths run it. Give it the Java types that carry the declared types (`interpreter.md`, "Natives"). Write a glue class under `interpreter/glue/prim/`, which only walk runs, only where no Java type carries a declared type, as for the bindings in `Library/Reflect.fss`. A native is an edit of Java: rebuild (`build-and-caches.md`, "After an edit"), and test it on both paths (`compiler.md`, "Natives").

- A new method is dotted or functional as its family in the library is. For a family that shows no practice, follow the team's unfinished collection design (`Library/incomplete/Collection.fss`): an updater, a getter or a setter, indexing included, is dotted, and every other method is functional.
- If the only body of a functional method `f(self, other: T)` stands in a trait, a call never converts its first argument. A conversion reaches a parameter only at exactly its declared type, and the type of `self` there is the trait. Both paths then refuse a call that needs the conversion. If the first argument must convert, declare the method in each type, as each integer type declares its own `DIVREM` (F-421).
- A `fail` without a static argument has the result type `Any`. Where it must have a type, write the static argument, as `strToInt` calls `fail[\ZZ32\]`.
- A dotted method shadows a top-level function of the same name (`overloading.tex`, "Principles of Overloading").
- A new overload can make walk refuse every program at load (`interpreter.md`, "What walk checks").

### The api and its component

**An api is what others read and build on.** So it says what is true of the component, in types that the api itself can name, and promises no more than every override keeps. Where a header of the two differs, ask which side says that. Mostly it is the component's, and the api follows. In these places of `Library/FortressLibrary.fsi` and `.fss` it was the api's, so the component's header had to change:

- What the body answers: `RR64`'s `opr |\self/|`, `opr |/self\|` and `truncate` answer `ZZ64`, because their natives answer `ZZ64` (`Library/FortressLibrary.fss:540-547`).
- What the api can name: `Array2`'s and `Array3`'s `bounds` and `zeroIndices` answered types of `RangeInternals`, which depends on this api. They now answer the api's `CompactFullRange` types, which those types extend.
- What the overrides keep: `DelegatedIndexed`'s `generator` answers the api's `Generator[\E\]`, as `FlatString`'s override does.

A function's header is its name, static parameters with their bounds, modifiers, `throws` clause, `where` clause, parameters' modifiers and types, and return type. A function's parameters' names do not count, but each static parameter's name counts (ledger R-836). In the api, write a trait's or an object's `where` clause, and those of its `extends` entries, as the component writes them. The types of an `extends`, `excludes` or `comprises` clause, and the bounds of a static parameter, match in any order (F-612). An object's value parameters, as `z` in `object Np(z: ZZ32)`, are the parameters of its constructor, and also its fields. In the api, write `abstract` on each member that the component leaves without a body.

The compiled checker's export check wants for each member of the api something in the component that gives a user the same:

| In the api | In the component |
|---|---|
| a field, as `x: ZZ32` in a trait | the accessors that the api's field declares: a getter unless it is `hidden`, and a setter if it is `settable`. Each is written out, or comes from a field of the same name and type. If it declares neither, the component needs such a field. A field with `var` or `:=` has a setter too, so `var x: ZZ32 = 1` meets `settable x: ZZ32`. A field does not count if it is `private`, or if it has a getter or the modifier `settable` and the api's field does not |
| an object's value parameter | the value parameter of its name, its position in the list, its type and its modifiers other than `var` |
| a getter written `abstract`, as `abstract getter one(): T` | a getter at its header, or a field of its name and type that is neither `hidden` nor `private` |
| another member written `abstract` | a member at the api's header, with a body or without one |
| any other member | a member of the same name and header |

Each entry of the check's error names a trait or object and only its first member that differs. After you fix that member, check again to see the next.

Before the checker, walk and `fortress compile` both compare each type alias of an api with the component's alias. Write the component's alias exactly as the api's. The two are compared by their text, without expanding a type alias in it, so `(ZZ32)` does not match `ZZ32`. A component's `type A = B`, with `type B = ZZ32`, does not match an api's `type A = ZZ32`. A missing alias stops the run or the compile with 'Missing declarations'. A different one stops it with 'due to a different declaration of the type alias'.

## Editing

After an edit of a library file, `build-and-caches.md`, "After an edit", gives the step that the compiled path needs.

A comment after a declaration that ends in an expression or a type becomes part of that declaration's source span. It also becomes part of the unambiguous name made from the span. So a comment-only edit changes the syntax tree. Before you compare parse trees or diagnostics across such an edit, map their positions back to the lines before the edit. Three removed scripts did this: `parse-compare.sh`, `ast-compare.py` and `remap-lines.py`. Print one with `git show ab067d9b6^:explorations/compile-ladder/rung-library-comments/<name>`.
