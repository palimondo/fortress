# Cold read 2: the arrays chunk

File read: `explorations/coordinator/overnight-2026-12-04/runs/chunks/arrays/clean.txt`, 27 entries, all facts. The last entry has no number.

Context read: `CLAUDE.md`; `.claude/skills/fortress-repo/SKILL.md`; from `references/`, `library.md`, `compiler.md`, `interpreter.md` and `records.md` in full, and `tests-writing.md`, `specification.md` and `gate.md` searched for terms. Nothing else.

## Problems that recur across entries

1. **"the interpreter's library" and "the one library".** The skill's glossary makes them one library. The entries use both, and F-133 uses both in one entry ("The one library's scalar ranges …"; "In the interpreter's library, a range that …"; "When the compiled checker reads the one library …"). This reads as if the term marks the path: the one library as the compiled path reads it under `FORTRESS_LIBRARY=one`, and the interpreter's library under walk. I cannot tell whether that is meant. Unclear wording. "The library" alone (F-119, F-152, F-157, F-229, F-278) I read as the same library.
2. **Cited entries that I cannot read.** A cold reader cannot follow P-, R- or F- numbers that are not in this file. Most of them carry a gloss. These have only a label, or a gloss that leaves out the content the sentence depends on: P-89 (F-158); P-54's rule after the switch-over (F-90); the workarounds of R-254 (F-154) and R-661 (F-133); F-286 and F-259 (F-83); R-299's "54" (F-157); P-85's "return" (F-229).
3. **"rung", "the rung's review / probe / report".** I take a rung to be a unit of work in the compile ladder, from the `Detail:` paths (`compile-ladder/rung-*`). The skill uses the word once and never defines it. Minor.
4. **"kind(s)" of range** (F-89, F-91: "the compact kinds", "the `ZZ32` kinds", "range kinds"). The word is not defined. I read it as the concrete range types.
5. **"a worker's choice", "judgement", "way 1b", "ways 1, 3 and 6"** (F-92, F-93). This is record jargon. The entry says what was built, but not whether a worker must treat the design as settled or as open until the curator decides.
6. **"a limit, not a defect" / "not a departure"** (F-156, F-230). I read it as a case that the specification does not require to be filled, so it is not a bug. The entries do not say whether a worker may or should fill it.

## Entries

### F-81: every Meet Rule pair in the interpreter's library has a meet declaration
- **Established:** Some types in the interpreter's library provide two methods, their own or inherited, whose domains overlap so that the Meet Rule asks for a declaration on their meet. Every such pair has that declaration. Where the specification forbids a meet, because two functional methods have `self` at different positions, the library uses top-level operators in place of functional methods. `String`'s juxtaposition is three top-level operators, and so are each of `||`, `|||`, `//` and `///`. They replace functional methods that paired `(a:Any, self)` with `(self, b:Any)`.
- **Conditions:** The interpreter's library. The compiled checker checks all such pairs, symbolic operators included.
- **Consequence:** When I add a method to a library type, I must add a meet declaration for each new Meet Rule pair. Where the pair would put `self` at different positions, I must write top-level operators. This is implied, not stated.
- **Evidence:** `tests/LibraryMeetDeclarations.fss`. For the symbolic operators, the distance stage, which finds no error in the library.
- **Could not resolve:**
  - "`String`'s juxtaposition is three top-level operators": the three parameter types are not given for juxtaposition. I assume `(Any, String)`, `(String, String)` and `(String, Any)` by analogy with F-276. Unclear wording.
  - "since it checks every operator, symbolic ones included": this implies something that checks fewer (walk, by `interpreter.md` and R-611), but the entry does not say so. Minor.

### F-82: the range types' meets
- **Established:** The range types of the interpreter's library declare a meet method for each Meet Rule pair that the compiled checker checks, and their declared return types match what their bodies return. The meets include `CAP` (intersection) at each rank, and an abstract `IN` on `FullRange`. With that `IN`, `k IN a#n` or `k IN a:b` type-checks for a numeral `k`. `Indexed`'s three subscripts need no meet, because their index parameter is bounded by `Index`, which the ranges exclude.
- **Conditions:** Only "the pairs that the compiled checker checks".
- **Consequence:** A new range method needs its meets. A numeral `IN` a range is accepted.
- **Evidence:** `tests/RangeDeclarations.fss`.
- **Could not resolve:**
  - "for each of their Meet Rule pairs that the compiled checker checks": this can be read two ways. (a) Every pair, since F-81 says that the checker checks every pair, so the restriction says nothing. (b) Some pairs go unchecked and may lack a meet. Unclear wording.
  - "`Indexed`'s three subscripts": which three subscripts is a library concept that I lack.
  - "need no meet in the ranges": I read this as "the ranges, which are also `Indexed`, need no meet between those subscripts and their own subscripts by a range". The entry does not name the pair that would overlap. Unclear wording.

### F-83: where `String` and the string objects are declared; `left`/`right`; `rangeContains`; the strided subscript
- **Established:** The trait `String` is declared in `FortressLibrary`, and the string objects and their traits in `String.fss` (`CatString`, `SubString` and others) and `FlatString.fss`. The `String` component's api matches its component. `FlatString`'s api states the component's `extends` clause and does not declare `opr ||(a:FlatString, self)`. A string's `left` and `right` return `Just(c)`, of type `Maybe[\Char\]`. `FlatString.rangeContains` is true if the character occurs at any index inside the range, not only at its first occurrence, and `CatString`'s `rangeContains` and `SubString`'s `IN` delegate to it. A library bug (R-609) affects strings, arrays and lists: the implicit strided subscript `[:b:c]` aligns its elements by counting down from `b` in steps of `c`, while the specification starts at the axis's left end.
- **Conditions:** The interpreter's library. The strided-subscript bug holds for strings, arrays and lists alike.
- **Consequence:** Do not rely on `[:b:c]` starting at the left end. The `XXX` test turns red when the bug is fixed.
- **Evidence:** `tests/StringPieces.fss`, which covers `left`, `right` and the later-occurrence case in all three objects. `tests/XXXSubscriptImplicitStridedRange.fss` holds the specification's answer.
- **Could not resolve:**
  - "String's api matches its component": the sentence before names the trait `String`. Here "String" must be the component `String` (`String.fss`/`.fsi`). It can be read both ways. Unclear wording.
  - "(F-286, the api's `abstract` members)" and "(F-259, the `extends Any` rule and `String`'s `||` over `Any`)": these are labels only. I cannot tell why the api leaves out `opr ||(a:FlatString, self)`, or what "the `extends Any` rule" is.
  - "answer `Just(c)`": `c` is not defined. I read `left` and `right` as the string's first and last characters. What they answer for an empty string is not stated. I lack this library concept.
  - "as an array's or a list's": I read it as "arrays and lists behave the same, with the same bug". It can also be read as a comparison only. Minor.
  - The entry holds four subjects, and its title names only the first. A reader who looks for the subscript bug or for `left`/`right` will not find it by the title.

### F-89: ranges of rank 2 and 3 extend `BoundedRange`
- **Established:** In the one library, the left, right and full ranges of rank 2 and 3 are subtypes of `BoundedRange`, through `BoundedRange2D` and `BoundedRange3D`. Those two are the meets of `Range2D` or `Range3D` with `BoundedRange`. The generic range traits declare `CMP`, `FORWARD_CMP` and the compact ranges' size abstract. The `ZZ32` range types of rank 1 to 3 define them. `#0`, `#(0,n)` and `#(0,n,m)` are empty.
- **Conditions:** Ranks 2 and 3 for the subtyping, `ZZ32` for the definitions.
- **Consequence:** A 2-D or 3-D left, right or full range can be used where a `BoundedRange` is expected. A range with a zero count on any axis is empty.
- **Evidence:** `tests/RangeKindBodies.fss` (the comparisons and `#0`), and `tests/RangeDeclarations.fss` (`|#(0,3)|` is 0). `#(0,n,m)` was measured only in a review, with no test.
- **Could not resolve:**
  - "left, right and full ranges": not in the skill. By its name, a left range has one bound, so its being a `BoundedRange` surprises me. I cannot tell what "bounded" means here. A language concept that I lack.
  - `FORWARD_CMP`: not in the skill. A language concept that I lack.
  - "declare `CMP`, `FORWARD_CMP` and the compact kinds' size abstract": the grammar is ambiguous between "declare all three abstract" and "declare the first two, and the size abstract". "compact kinds" is not defined. Unclear wording.
  - Prefix `#` (`#0`, `#(0,n)`): I read it as a range from the default lower bound with the given count. Not in the skill.

### F-90: array declarations written for the compiled checker (and `QQ`'s rounding)
- **Established:** Six declarations of the interpreter's library are written so that the compiled checker accepts them:
  - `__DefaultVector`, `__DefaultMatrix` and `TransposedMatrix` declare the arrays' element bound.
  - `__immutableFactory1` returns an `ImmutableArray1`, and casts its branch for 0-based arrays.
  - `__ImmutableSubArray1` has no `put`.
  - `Matrix.mul` runs its two parallel calls in a `do … also do … end` block typed `()`.
  - `TransposedMatrix`'s `add`, `subtract` and `negate` call `Matrix`'s operators.

  The distance stage finds no error in them. On another subject, `QQ`'s `ceiling` and `truncate` raise `DivisionByZero` at +∞, −∞ and 0/0 until the switch-over.
- **Conditions:** The checker's acceptance comes from the distance stage, and the values are checked under walk. No test covers the element bound. The `QQ` rule holds only until the switch-over.
- **Consequence:** Keep these forms when editing these declarations. Expect `QQ` rounding of an infinity to raise for now.
- **Evidence:** The distance stage. `tests/TransposedMatrixAndFreeze.fss` checks under walk the values of `mul`, `replica`, `freeze`, the sub-array and the transposed arithmetic. `tests/NumberOrderListDeclarations.fss` checks the `QQ` rule.
- **Could not resolve:**
  - The `QQ` sentence is off the title's subject. A reader who looks for `QQ`'s rounding will not find it here.
  - "`QQ` … at +∞, −∞ and 0/0": that `QQ` has infinities and 0/0 is a language concept that I lack.
  - "P-54's rule until the switch-over (P-54 gives the rule after it)": what changes at the switch-over is not stated.
  - "the array family's element bound (F-151, the bound)": this entry does not state the bound. F-152 and F-229 in this file do: `T extends { Number, MultiplicativeRing[\T\] }`.
  - "its two parallel calls": the entry does not say which calls, or why typing the block `()` matters to the checker. Minor.
  - "finds no site in them": I read "site" as an error location. Minor.

### F-91: `narrowToRange` and its checks
- **Established:** `narrowToRange` and its bounds check are declared on each `ZZ32` range type of rank 1 to 3. Each type also declares `narrowToRange` over an `OpenRange`, the meet of its own `narrowToRange` and the generic one over an `OpenRange`. The compiled checker requires that meet. The checks are named by rank, `checkSelection`, `checkSelection2D` and `checkSelection3D`, because walk refuses overloads of one name over two instantiations of `Range` (R-416). At ranks 2 and 3, the check, and so the arrays' subscripts by a range, implement P-52: containment checked corner by corner.
- **Conditions:** `ZZ32`, ranks 1 to 3.
- **Consequence:** Do not overload one name over two instantiations of `Range`, because walk refuses it. Name such functions apart, as here by rank.
- **Evidence:** `tests/RangeNarrowKinds.fss`.
- **Could not resolve:**
  - `narrowToRange`: what it does is not stated. I guess that it fits a possibly open range to this range's bounds, for subscripts. A library concept that I lack.
  - "containment corner by corner": this can be read two ways. (a) A selection is in bounds if its lowest and highest corners lie in the range. (b) Containment is checked one axis at a time. Unclear wording.

### F-92: the order on pairs, triples and comparison values
- **Established:** The one library orders pairs and triples, and the comparison values (`LessThan`, `EqualTo`, `GreaterThan`, `Unordered`), by `<`, `CMP` and `LEXICO`. Each element of a compared tuple is bounded by `StandardPartialOrder`, a bound chosen by a worker. Walk refuses, at the call, a tuple with an element that is not a partial order, as `()`, even when earlier elements already decide. Walk also refuses numbers of two run-time types at one position, because it takes their join. Operands whose declared type fixes the element types convert and compare. `CMP` agrees with `<`. If the deciding elements are unordered, `<` gives `false` and `CMP` gives `Unordered`. With `Unordered` on the right, `LEXICO` gives `LessThan` and `GreaterThan` unchanged and turns `EqualTo` into `Unordered`, as the specification's table says.
- **Conditions:** Pairs and triples only. The refusals are walk's.
- **Consequence:** Compare tuples only of partially ordered elements. Give mixed-number tuples a declared type.
- **Evidence:** `tests/TupleOrder*`, `tests/TupleOrderMixedRefused.fss` and `tests/LexicoUnorderedWalk.fss`. The specification's table, in `comparison.tex`, "Top-level Total Comparison Values".
- **Could not resolve:**
  - "a worker's choice, built at the default of the tuple-comparisons judgement, way 1b": I cannot tell whether the bound is settled for a worker or open.
  - "It refuses numbers of two run-time types at one position (R-1211, walk takes their join; `tests/TupleOrderMixedRefused.fss`)": a ledger row marks a gap, yet a plain test, not an `XXX` test, pins the refusal. I cannot tell whether the refusal is the intended answer or a gap that the test records. Unclear status.
  - `LEXICO`: not in the skill. From the table I read it as "the left value, unless it is `EqualTo`, then the right value". The case of `Unordered` on the left is not stated. A language concept that I lack, partly.
  - "Operands whose declared type fixes their element types … convert and compare": the example shows only one operand, so I cannot tell what it is compared with. Minor.

### F-93: `Generator`'s counted size, `increasing`, index-value pairs
- **Established:** The one library's `Generator` computes a generator's size by counting, by default. A type that defines `|self|` keeps its own. `increasing`, through `RelationalPredicateCondition`, reads neither a size nor an index. `Indexed`'s default index-value pairs keep the value's own indices. Two answers differ from the team's library:
  - `increasing((0#4).reverse)` is now `false`, where it was `true`.
  - The default pairs of a value indexed from 5 start at 5, not at 0.

  A worker chose this design, following the generator-size judgement's ways 1, 3 and 6.
- **Conditions:** The defaults only. Types that define their own versions keep them.
- **Consequence:** Expect these answers, not the team's.
- **Evidence:** `tests/GeneratorSize.fss`, `tests/RelationalPredicateTargets.fss` and `tests/IndexValuePairsDefault.fss`.
- **Could not resolve:**
  - "one for each of the three shapes": "shapes" is not defined. I read the three as size, the relational predicate and index-value pairs, but they could be three shapes of generator. Unclear wording.
  - "worker's choice": the same status question as in F-92.
  - The index-value pairs method is not named. Minor.

### F-276: `||`, `|||`, `//` and `///` as three top-level operators each
- **Established:** In `Library/FortressLibrary.fsi`, each of the four operators is three top-level operators, at `(Any, String)`, `(String, String)` and `(String, Any)`. The `(String, String)` `||` reaches the string objects' own `||` by `typecase`. Under walk, a program's own trait with a functional `||`, `|||`, `//` or `///` that can overlap `String` needs `excludes { String }` or a meet declaration.
- **Conditions:** Walk checks such a pair only when it analyses the library again, that is on an empty cache (R-342). Walk has no meet check for symbolic operators (R-611).
- **Consequence:** In a program's trait with these operators, write `excludes { String }` or the meet. Test with an empty cache.
- **Evidence:** `tests/StringConcatenationFamiliesWalk.fss`, the distance stage and `tests/XXXFunctionalMethodMeetOperator.fss`.
- **Could not resolve:**
  - "needs `excludes { String }` or the meet (R-342 …)", beside "walk's missing meet check of symbolic operators, R-611": this can be read two ways. (a) Walk refuses such a trait on an empty cache, and R-611 is about another pair, two functional methods of one type, as `interpreter.md` says. (b) Nothing under walk refuses it, and "needs" means only that the rules require it. Who refuses, and when, is unclear wording.
  - "the meet": the entry does not say at which parameter types a program writes it. Unclear wording.

### F-249: the route of `String`'s `||` under walk
- **Established:** Under walk, the top-level `opr ||(a:String, b:String)` reaches the string objects' own `||` through its `typecase`, for a program that imports no api. `FortressLibrary`, which imports `FlatString`'s api, reaches `FlatString`'s `||` directly. The objects' own `||` are those of `FlatString` and `EmptyString`, and `Concatenable`'s for `CatString` and `SubString`. `FortressLibrary` sees them only through the apis that it imports. `"ab" || t`, with `t: String = "cd"`, gives a `FlatString` of depth 0. Two literals are folded into one before walk runs.
- **Conditions:** Walk only.
- **Consequence:** Not stated.
- **Evidence:** `tests/StringConcatenationFamiliesWalk.fss`.
- **Could not resolve:**
  - "This holds for a program that imports no api; `FortressLibrary` … reaches `FlatString`'s own `||` directly": the top-level `||` is declared in `FortressLibrary`, so its `typecase` always runs there, and I cannot see what a program's imports change. This can be read two ways. (a) A call written in a program goes through the `typecase`, and a call written inside `FortressLibrary` goes directly. (b) A program that imports some api takes another route. Unclear wording.
  - "imports no api": every program uses the library. I read it as "no explicit `import`". Unclear.
  - "states `Concatenable`'s and `EmptyString`'s `||` with a `String`, an `EmptyString` and a `Char`": I read it as declarations whose other operand is a `String`, an `EmptyString` or a `Char`. The entry does not say on which side. Unclear wording.
  - "depth 0": not defined. I read it as the depth of the concatenation tree, a `FlatString` being a leaf. A concept that I lack, partly.
  - The step behind "So": the entry does not show why seeing the objects through the apis makes the result a `FlatString`.

### F-278: subscripts over a generic index bounded by `Index`
- **Established:** The library's subscripts over a generic index type are a valid overload set at every instance, because the index parameter is bounded by `Index`. `ZZ32` extends `Index` and the ranges exclude it. A tuple of `Index` types is an `Index`, not an `Object`. `()` is not an `Index`. A type that extends only `Index` is an `Object`. The compiled checker names the library's `Index` by its qualified name, so a program's own `Index` is another type to it. Walk refuses a program's top-level type named `Index` or `Indexed`. A program's generic over an indexed type's index parameter must bound it by `Index` for the checker. A numeral at `Index` defaults to `ZZ32`. The entry names two gaps:
  - The checker refuses a tuple expression passed to a function over `Index` (R-805).
  - Walk loads a function over `Index` beside one over a tuple type whose elements neither lie below `Index` nor exclude it, a pair that the checker refuses (R-806).
- **Conditions:** Both paths, except the two gaps.
- **Consequence:**
  - Bound index parameters by `Index`.
  - Name no type `Index` or `Indexed`.
  - On the compiled path, do not pass a tuple expression to a function over `Index`.
  - Do not trust walk's acceptance of the R-806 pair.
- **Evidence:** `tests/TupleIndexBoundWalk.fss`, `tests/TupleIndexExclusionWalk.fss` with its `.test`, and the distance stage for the checker's half.
- **Could not resolve:**
  - "for walk's exclusion, `tests/TupleIndexExclusionWalk.fss` with its `.test`": "walk's exclusion" is not defined. The test may assert a refusal at load, which is what a `.test` beside a walk test usually holds. Or it may pin R-806's missed refusal, but then I would expect an `XXX` name. Unclear wording.
  - "a type that extends only `Index` is an `Object`": I read it as "a program's trait whose only `extends` entry is `Index` is still below `Object`". Minor.

### F-119: the scalar extension
- **Established:** The library's scalar extension is eight generic declarations: `+`, `-`, `MIN` and `MAX`, each between an `Array[\T,I\]` and a scalar `T`, in both orders. `T` is bounded by `Number` together with `AdditiveGroup[\T\]` (for `+` and `-`), `StandardMin[\T\]` (for `MIN`) or `StandardMax[\T\]` (for `MAX`). `I` is bounded by `Index`. A second test imports a fixture that declares two more overloads each of `MINMAX`, `+` and juxtaposition over the library's arrays. Walk checks such overloads against the library only on an empty cache, so a pass shows that they coexist only if the run started from an empty cache.
- **Conditions:** The coexistence claim needs an empty cache.
- **Consequence:** Run `ArrayOperatorsBesideLibrary` with an empty cache (`COLD_CACHE=1`, by `interpreter.md`) before taking its pass as evidence.
- **Evidence:** `tests/ArrayScalarExtension.fss`, `tests/ArrayOperatorsBesideLibrary.fss` and the bounds in `Library/FortressLibrary.fsi`.
- **Could not resolve:**
  - Whether the gate runs `ArrayOperatorsBesideLibrary` on an empty cache is not stated, so I cannot tell whether the gate proves the coexistence. Unclear.
  - The eight declarations' result type is not stated. F-317 hints that the result loses rank and size. Minor.

### F-133: ranges over `ZZ32`, plain, strided and mapped
- **Established:** These are the entry's claims, path by path.
  - **The one library:** scalar ranges are over `ZZ32` only, plain and strided, and a mapped range is indexed by `ZZ32` (P-77).
  - **The interpreter's library:** a range at `ZZ32`'s minimum or maximum has the right size and elements, with no overflow. The exception is a strided range where a difference of its bounds overflows `ZZ32`: walk raises `IntegerOverflow` at construction (R-522).
  - **Strided ranges:** `a:b:c` is typed `Range[\ZZ32\]`, which is not a generator, so the checker refuses `seq(a:b:c)` (R-661). For that reason `SUFFIX_SUM` loops over `seq((0 # (|x| - 1)).reverse)`.
  - **Mapped ranges under walk:** `map` on a full sequential range gives a `SimpleMappedSeqIndexed`, whose `reverse` maps over the range's reverse. `seq(0:6:2).map(fn x => x + 1).reverse.asString` is `mapped(7,5,3,1)`.
  - **The compiled path:** the compiler library has no strided range (R-514), and its range `IN` and `=` always answer `false` (R-479, R-481).
  - **`case` over ranges:** when the checker reads the one library, a `case` with no operator, whose clause values are typed by a type variable bounded by a `Contains` type or a union of them, never matches. It compares by `=` where the specification gives ∈ (R-480). Over the compiler library, the checker picks ∈.
- **Conditions:** Each claim is per path, as listed above.
- **Consequence:**
  - Avoid `seq(a:b:c)` for the checker.
  - Avoid strided ranges near `ZZ32`'s limits under walk.
  - Avoid such a `case` under the one library.
- **Evidence:** `tests/RangeZZ32RungJ.fss`, `RangeBoundsRungO.fss`, `SeqRangeTopRungO.fss`, `RangeEmptyHashRungO.fss`, `RangeDeclarations.fss` and `IntegerOrderNumerals.fss`.
- **Could not resolve:**
  - The switch between "the one library" and "the interpreter's library" inside the entry (recurring problem 1). Unclear wording.
  - "R-661, with its workaround": the workaround is not given here. Perhaps `SUFFIX_SUM`'s form is it.
  - "the full sequential ranges' map": this can be read two ways, as `seq` of a full range or as every sequential range. Unclear wording.
  - "a `Contains` type": a library concept that I lack. I read it as a type that supports ∈. I read "no comparison operator" as `case x of` with no operator after the selector.
  - The entry holds several subjects under a title that names only the first.

### F-230: `IntMap`'s `UPLUS`
- **Established:** `IntMap`'s `UPLUS` throws `KeyOverlap` whenever the two maps share a key, in either order, even when the values are equal. So every `IntMap` comprehension or map expression with a repeated key throws, because `fromCC` builds them with `UPLUS`. `Map`'s comprehension does the same. The specification makes only a repeated key with a different value an error. The team's comments say that any shared key throws, so the case of an equal value is called a limit, not a departure.
- **Conditions:** All `IntMap`s. The case of an equal value is not tested.
- **Consequence:** Write no repeated key in an `IntMap` or `Map` comprehension, even with the same value.
- **Evidence:** `tests/IntMapUplusSingleton`, `IntMapUplusManyEntry` and `IntMapComprehensionRepeatedKey`, with different values. The case of an equal value was observed in a probe only.
- **Could not resolve:**
  - "a limit, not a departure": whether this is to be left as it is or fixed (recurring problem 6).
  - `UPLUS`: not in the skill. I read it as disjoint union ⊎. Inferable.

### F-152: the algebra of `Vector` and `Matrix`
- **Established:** Among the array traits, only `Vector` and `Matrix` have an algebra, `AdditiveGroup`. Their element type must be a `Number` that is a `MultiplicativeRing` of itself. They get `+`, `-`, unary `-` and `zero`, and nothing more, because the api makes them exclude `AnyMultiplicativeRing`. `Array3` has none. `×` is not defined on arrays, by design. Juxtaposition is the inner product, and `pmul` is the elementwise product. Walk accepts, unchecked, a type that extends both `Matrix` and `MultiplicativeRing`, and then its `+` fails. Neither path accepts the specification's `T^n` notation for these types.
- **Conditions:** The interpreter's library.
- **Consequence:**
  - Use juxtaposition or `pmul`, not `×`.
  - Do not write `T^n`.
  - Do not extend both `Matrix` and `MultiplicativeRing`.
- **Evidence:** A reading of `Library/FortressLibrary.fsi`. No test or command is named.
- **Could not resolve:**
  - "`Array3` has no algebra (R-292)": whether this is a gap to fill or a design is not stated.
  - "carrier": not defined. I read it as a type that extends the algebraic traits.
  - "juxtaposition is the inner product": F-154 calls the juxtaposition of two matrices a product. I read "inner product" loosely. Minor.

### F-154: products with shared `nat` sizes
- **Established:** The library's matrix and vector products share `nat` size parameters between their operands, as `m` in `Matrix[\T,n,m\]` by `Matrix[\T,m,p\]`, and in `DOT`. Each product name is overloaded. So under walk a product of mismatched shapes matches no overload and stops the run at dispatch, with an error that no `catch` takes. A non-overloaded sized declaration, as the APL model's `pick`, fails instead with a unification error that names the size. No library product is non-overloaded.
- **Conditions:** Walk. The compiled path is not stated.
- **Consequence:** Under walk, a shape mismatch in a product ends the run, and a `catch` does not help, except by R-254's workaround.
- **Evidence:** Observed under walk for `DOT`, and in a probe of the model's declarations. No test or command is named.
- **Could not resolve:**
  - "a workaround that a `catch` takes" (R-254): the workaround is not given.
  - "where a `try` around a mismatched call caught nothing": this attaches either to the probe only (the unification error) or to both observations. Unclear wording.

### F-156: no reshape, plane, gather, outer product or ravel in the library
- **Established:** The interpreter's library has no reshape, plane, gather, outer product or ravel over arrays. The specification names none of them, so their absence is called a limit. C4's `FlatArrays.fsi` declares its own `view`, `heads`, `plane`, `gather`, `onehot` and `flat`. By `library.md`, such operations belong in the library.
- **Conditions:** The library's apis as searched.
- **Consequence:** Unclear (see below).
- **Evidence:** A search of `Library/*.fsi`. No command is given.
- **Could not resolve:**
  - "their absence is a limit, not a defect" against "Such an operation belongs in the library": I cannot tell whether a worker should add them to the library or leave them. `library.md` also says to move a declaration out of the model program only when a brief asks. Unclear consequence.
  - The two lists do not map onto each other (is `flat` ravel? is `view` reshape? what are `heads` and `onehot`?). Minor.

### F-157: the view idiom and its cost under walk
- **Established:** In the library, an array is a trait with `get` and `put`, and a view is an object that implements that trait over other storage, as `TransposedMatrix` does. Under walk, a `Matrix` subtype that overrides `mul` gets its own product through the library's juxtaposition and `DOT`, which forward to `mul`, with no api line. In walk timings at `b176a4b79`, library views cost more. The row slice `m[i,:]` took five times as long as a six-line user view. A product with a diagonal held in a plain `Matrix` view took 13 times as long as a row-scaling operator at n = 16, and 58 to 63 times as long at n = 64.
- **Conditions:** Walk only, at that commit.
- **Consequence:** Not stated. Perhaps prefer a user view or an override for hot paths.
- **Evidence:** Measurements, with no test.
- **Could not resolve:**
  - "a view of a run-time shape": I read it as a view whose shape is known only at run time. Unclear wording.
  - "It needs no api line": I cannot tell whose api. I read it as "the override need not be declared in an api". Unclear wording.
  - "(R-299, whose 54 its own timings do not give)": opaque without R-299.
  - The skill forbids taking or recording walk timings (`interpreter.md`), so a worker can neither repeat nor extend these, and the entry does not say what to conclude from them.

### F-158: `fill`, `tabulate` and `copy` at the array diamond's meet
- **Established:** `fill` takes a value and `tabulate` a function. Both are defined at the bottom of the array diamond, in `StandardMutableArrayType` and `ImmutableArray1`, and `Vector` and `Matrix` redeclare them at their own type with the same bodies. A method declared only in each leaf leaves the meet to be refused by the Meet Rule, so `copy` is declared on the meet too. The factories that take a function are `tabulatedArray1` to `tabulatedArray3` and `tabulatedVector`.
- **Conditions:** The interpreter's library.
- **Consequence:** Declare a new array method on the meet, not only in the leaves.
- **Evidence:** `tests/TabulateRungA.fss`.
- **Could not resolve:**
  - "the array diamond", "both sides of the diamond", "where the array diamond meets": the shape of the array traits is not in the skill. I cannot tell which traits are the sides, or why two traits, one mutable and one immutable, are both "below both sides". A library concept that I lack.
  - "It builds P-89": not glossed.
  - "Its factories": the antecedent is unclear (`copy`'s? `tabulate`'s?). `library.md` settles it as `tabulate`'s.

### F-229: `array1` and `array2` choose a vector or a matrix by a witness
- **Established:** `array1` and `array2` choose by `typecase` over `__thrower[\X\]`, a never-called function of type `() -> X` for their result type `X`. For each of the eight number types they build a `Vector` or `Matrix` and `cast` it. Any other element type gives a plain array. Since `Array1` and `Array2` are invariant, only an exact type matches. `Number` and `AnyIntegral` give a plain array, because `Number` is not a `MultiplicativeRing` of itself, so `Vector[\Number,n\]` is ill-formed. The specification makes an array of `Number` a vector, a contested case (R-729). Under walk, a type parameter inferred from a `ZZ32`, `ZZ64` or `RR64` value is that type, so such a call gets a vector.

  The entry also gives the reason for the witness: a witness of the element type failed under the old native `Int`, now gone. And it gives the results of probes outside the library:
  - Walk runs the `typecase` without the cast. The checker accepts it only with the cast.
  - Both paths chose the right store with explicit static arguments.
  - A plain `RR64` factory beside the generic one is accepted by the checker and refused by walk. By a reading of the code, walk would still refuse it.

  This bears on array decision A (P-84, P-85).
- **Conditions:** The eight number types. The probes are in the history only.
- **Consequence:** Expect a plain array, not a vector, for element types `Number` and `AnyIntegral`. Write the result type's witness, not the element type's.
- **Evidence:** `tests/ArrayFactoryNumberTypes`, `ArrayFactoryAbstractNumber` and `ArrayInferredElementVectorWalk`. The probes are before `84aef6a4f`, with no test.
- **Could not resolve:**
  - "in `additiveIdentity`'s shape": a library pattern that I cannot see. Unclear without the source.
  - "a type parameter inferred from a `ZZ32`, `ZZ64` or `RR64` value is that type": the entry does not say why only three of the eight, or what an `NN32`, `NN64`, `ZZ`, `QQ` or `RR32` value gives. Unclear.
  - "P-85, its return after the switch-over": the return of the decision to the curator, or of something else? Unclear wording.
  - The history sentence: with `Int` gone, I cannot tell whether a witness of the element type would now work, that is, whether the reason still holds. Unclear consequence.
  - The entry is long, and its consequence for a worker is hard to find among the probe history.

### F-264: casts in `Vector`, `Matrix`, the factories and the column/row subscripts
- **Established:** The interpreter's library uses `cast[\T\](x)` in these places. `cast[\T\](x)` returns `x` if it has type `T`, and raises `CastError` otherwise.
  - **Ten operators:** `+`, binary `-`, unary `-`, `scale` and `pmul`, on `Vector` and on `Matrix`. Each builds its result with the inherited `map` or `ivmap`, through `replica`, which is typed `Array1` or `Array2`, and casts it back.
  - **Three factory branches:** the 0-based branches of `__builtinFactory1`, `__immutableFactory1` and `__builtinFactory2`.
  - **The column and row subscripts:** `Array2`'s `a[:, j]` and `a[i, :]` get an unsized `Array` from the range subscript, and cast it to the sized `Array2` that `Col` or `Row` take.

  Five bodies that build with `fill` or `tabulate` need no cast. The checker accepts all of these. Under walk the casts hold at the eight number types. A `Vector` or `Matrix` whose `replica` returns another kind of array raises `CastError` at the ten operators.
- **Conditions:** The `CastError` case was observed, not tested.
- **Consequence:** A subtype of `Vector` or `Matrix` must make `replica` return the same trait.
- **Evidence:** The distance stage, `tests/VectorMatrixCastsWalk.fss`, and a review's observation.
- **Could not resolve:**
  - "`Col` and `Row`": not defined. I read them as column and row view objects. Minor.
  - Otherwise clear.

### F-279: slices of arrays based above zero, under walk
- **Established:** Under walk, slicing an `Array2` or `Array3` whose lowest index is above 0, or a shifted `Array2`, reads the right elements, as for a 0-based array. The slicing code subtracts the base correctly. Compiled under the one library, a column or row subscript of a shifted `Array2` is refused, because `shift` returns an unsized `Array` (R-1161).
- **Conditions:** Correct under walk. Refused when compiled under the one library.
- **Consequence:** On the compiled path, do not subscript a shifted `Array2` by column or row.
- **Evidence:** `Array2SliceAtNonzeroBase`, `Array3SliceAtNonzeroBase` and `Array2ShiftedSlice`.
- **Could not resolve:**
  - `shift`: I read it as re-basing an array's indices. Not in the skill. Minor.
  - "as `Array1`'s do": the plural's referent is unclear. Minor.
  - Clear otherwise.

### F-284: `Generator22D`'s `rects`
- **Established:** Under walk, `rects` gives each contiguous rectangle of an `Array2` once. `rectsImpl` counts with `DIV`, because `/` on integers gives a rational. The compiled prelude has no `Generator22D`.
- **Conditions:** Walk.
- **Consequence:** Use `DIV` for integer division in the library.
- **Evidence:** `tests/Generator22DRects.fss`, and the specification's operator overview.
- **Could not resolve:** Nothing that blocks. Whether `Generator22D` compiles under the one library is not stated. Minor.

### F-317: the scalar-extension block's comment is the revival's
- **Established:** The comment on the scalar-extension block in `Library/FortressLibrary.fsi` was written by the revival in September 2026 (`c2b4e2c95`, `581356f32`), not by the team. It says that a static checker loses a sized argument's rank and size in the result. The team's own statement on per-type array storage is the message of commit `353818213` (2008-07-28, "Immutable arrays of unboxed RR64").
- **Conditions:** None.
- **Consequence:** Do not cite the comment as the team's intent. For the team's intent on storage, cite `353818213`.
- **Evidence:** `git blame` and `git show`.
- **Could not resolve:**
  - The step from the comment, which is about rank and size in the result, to per-type storage is not explained. Does the comment also claim something about the team's intent on storage? Unclear wording.

### F-170: the specification's ranges are over ℤ32
- **Established:** In the specification, an integer numeral, or a `nat` or `int` parameter, used as an operand of an explicit range (`a` or `n` in `a#n`) converts to ℤ32. An operand of any other integer type is a static error. A wider counter runs over a ℤ32 range and widens each element. The two examples that built `ZZ64` ranges, `Expr.Do.mySum` and `Generators.GeneratorDefn`, are rewritten over ℤ32, and `ant testSpecData`, a gate step, runs both.
- **Conditions:** Explicit ranges.
- **Consequence:** Write ranges over ℤ32, and widen inside the loop.
- **Evidence:** `Specification/basic/expressions/ranges.tex`, "Ranges", and `ant testSpecData`.
- **Could not resolve:** Nothing. I read "explicit range" as a range written with `#` or `:`.

### F-84: unbounded result-only type parameters (`fail` and others)
- **Established:** In the interpreter's library, the type parameters of `fail`, `builtinPrimitive` and `List`'s `BIG <|[\T\]|>` that appear only in the result are unbounded, as the team declared them. P-48 instantiates such a parameter at the intersection of its upper bounds, narrowed by the expected type, so where `()` is expected it is `()`. The compiler's prelude has `fail(s: String): Zilch` instead, a bottom result (`0886e9654`). A review ruled that this form does not bind the one library: the team's later work makes `Bottom` inexpressible in a program and uses P-48's rule, and walk cannot evaluate `Zilch`.
- **Conditions:** The interpreter's library, or the one library.
- **Consequence:** Keep the generic `fail` in the one library, and do not carry `Zilch` over from the prelude.
- **Evidence:** `tests/NumberOrderListDeclarations.fss` under walk; `Documentation/Specification/Prose/Language/types.tick`; `research/extracts/ParkPOPL2019.txt`.
- **Could not resolve:**
  - "By the foundations review's ruling": I cannot tell whether a review's ruling binds like a curator's decision or is a recommendation. Unclear status.

### Unnumbered entry: `MatchFailure` is an unchecked exception
- **Established:** `MatchFailure`, which a `typecase` with no matching clause raises, extends `UncheckedException`, as the specification says. So `catch e UncheckedException` takes it, and `catch e CheckedException` does not.
- **Conditions:** The interpreter's library, checked under walk.
- **Consequence:** Catch a failed `typecase` as an `UncheckedException`.
- **Evidence:** `tests/TypecaseNoMatchUncheckedWalk.fss`, and `Specification/basic/expressions/typecase.tex`.
- **Could not resolve:**
  - The entry has no F- number, so it cannot be cited. I cannot tell whether it is new or lost its number.
  - The compiled path is not stated. Minor.
